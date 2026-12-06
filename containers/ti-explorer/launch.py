"""First boot constructs a private Explorer I from two operator-supplied archives."""
import argparse
import fcntl
import hashlib
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tarfile
import tempfile
import time
import zipfile

STATE = Path("/state")
MACHINE = STATE / "explorer-i"
MODULES = "meroko nubus raven_cpu nupi mem8 sib enet localbus sdl".split()
SOURCE = "meroko-20060610.tar.gz"
DISKS = "X1-DISKS-20060610.tar.gz"


def unpack(archive, digest, prefix, names, destination):
    with (Path("/media") / archive).open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != digest:
            raise ValueError(f"unexpected SHA-256 for {archive}")
        stream.seek(0)
        wanted = set(names)
        with tarfile.open(fileobj=stream, mode="r|gz") as bundle:
            for item in bundle:
                name = item.name.removeprefix(prefix)
                if item.name != prefix + name or name not in wanted:
                    continue
                if not item.isfile():
                    raise ValueError(f"expected regular member {item.name}")
                target = destination / name
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("xb") as out:
                    shutil.copyfileobj(bundle.extractfile(item), out)
                wanted.remove(name)
                if not wanted:
                    break
        if wanted:
            raise ValueError(f"missing archive members: {sorted(wanted)}")


def install_release_41(work):
    archive = Path("/media/2537110-0001E_bootable_4.1_1988.zip")
    with archive.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if digest != "87edb817009161993b37540478c14d802b8885947f4d78ce31e257a592a8e723":
            raise ValueError("unexpected SHA-256 for the bootable Release 4.1 cartridge")
        with zipfile.ZipFile(stream) as kit:
            tape = kit.read("2537110-0001E_bootable_4.1_1988/19021914.tap")
    # One LABL volume, 51,032 framed 512-byte records and three tape marks.
    record_length = (512).to_bytes(4, "little")
    volume = bytearray()
    for pos in range(0, 51032 * 520, 520):
        if tape[pos:pos + 4] != record_length or tape[pos + 516:pos + 520] != record_length:
            raise ValueError("invalid Release 4.1 tape framing")
        volume.extend(tape[pos + 4:pos + 516])
    if tape[51032 * 520:] != bytes(12):
        raise ValueError("invalid Release 4.1 end of tape")
    # Pinned tape LOD1 occupies the rest of the volume starting at block 812.
    world = volume[812 * 1024:]
    if hashlib.sha256(world).hexdigest() != "99164a9181351af1a3016503443396f0b74aa73010c7ec21fa538e69c9be2573":
        raise ValueError("unexpected Release 4.1 load band")
    with (work / "X1-DISKS/c0-d0.dsk").open("r+b") as disk:
        # The verified, freshly unpacked Meroko disk has a 45,000-block LOD1.
        disk.seek(3407 * 1024)
        disk.write(world)
        disk.write(bytes(45000 * 1024 - len(world)))
    (work / "release-4.1").touch()


def prepare(release_41=False):
    if MACHINE.is_dir():
        if release_41 and not (MACHINE / "release-4.1").is_file():
            sys.exit("use a fresh state directory for the Release 4.1 cartridge")
        return
    with tempfile.TemporaryDirectory(dir=STATE) as scratch:
        work = Path(scratch) / "machine"
        work.mkdir()
        src = [m + ".c" for m in MODULES]
        headers = [m + ".h" for m in MODULES if m != "sdl"] + ["raven_rom.h"]
        proms = [f"223648{i}-03" for i in range(7)] + [
            "2238056-5_NUPI", "2238057-5_NUPI", "2236662_SIB",
            "2236430_ENET", "2243924-2_8MB"]
        unpack(SOURCE, "a34269d9e12a05cd662d2605c1e5188eba3af5a27eb3dafabac5c51a4d092c98",
               "svn/", src + headers + ["proms/" + p for p in proms] + ["NVRAM.BIN"], work)
        subprocess.run(["patch", "-p1", "-i", "/opt/explorer/meroko.patch"], cwd=work, check=True)
        subprocess.run(["gcc", "-O2", "-std=gnu89", "-fcommon", "-DDISPLAY_SDL",
                        "-DFB_WIDTH=1024", "-DFB_HEIGHT=864", *src, "-o", "meroko",
                        "-lncurses", "-lSDL", "-lpthread"], cwd=work, check=True)
        unpack(DISKS, "2fa4a8566094dc9a57b8bc98a278b755fe29d69fad1cf301314c4bb0e4652a9a",
               "X1-DISKS/", ["c0-d0.dsk", "c0-d1.dsk", "c2-d0.dsk"], work / "X1-DISKS")
        if release_41:
            install_release_41(work)
        for name in src + headers:
            (work / name).unlink()
        work.rename(MACHINE)


def launch():
    os.umask(0o077)
    lock = (STATE / ".explorer.lock").open("a")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        sys.exit("Explorer state is already in use")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release-4.1", dest="release_41", action="store_true",
                        help="initialize a fresh machine with the Release 4.1 cartridge world")
    prepare(parser.parse_args().release_41)
    os.environ.update(DISPLAY=":1", SDL_AUDIODRIVER="dummy", SDL_VIDEODRIVER="x11", HOME="/tmp")
    socket = STATE / "display.sock"
    socket.unlink(missing_ok=True)
    children = []
    def stop(signum, frame):
        raise SystemExit(128 + signum)
    signal.signal(signal.SIGTERM, stop)
    try:
        children.append(subprocess.Popen(["Xtigervnc", ":1", "-geometry", "1024x864",
                         "-depth", "24", "-nolisten", "tcp", "-rfbport", "-1",
                         "-rfbunixpath", str(socket), "-SecurityTypes", "None"]))
        for _ in range(100):
            if children[0].poll() is not None:
                sys.exit("Private display exited during startup")
            if subprocess.run(["xdpyinfo"], stdout=subprocess.DEVNULL,
                              stderr=subprocess.DEVNULL).returncode == 0:
                break
            time.sleep(0.1)
        else:
            sys.exit("Timed out waiting for the private display")
        print("Explorer I display is available on /state/display.sock", flush=True)
        children.append(subprocess.Popen(["stdbuf", "-oL", "./meroko", "-n"], cwd=MACHINE))
        while all(p.poll() is None for p in children):
            time.sleep(0.5)
        return next(p.returncode for p in children if p.returncode is not None)
    finally:
        for p in reversed(children):
            p.terminate()
            try:
                p.wait(timeout=5)
            except subprocess.TimeoutExpired:
                p.kill()
                p.wait()
        socket.unlink(missing_ok=True)


if __name__ == "__main__":
    sys.exit(launch())
