"""First boot constructs a private Explorer I from two operator-supplied archives."""
import argparse
from dataclasses import dataclass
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


@dataclass(frozen=True)
class Cartridge:
    filename: str
    archive_sha256: str
    member: str
    records: int
    world_sha256: str


CARTRIDGES = {
    "4.1": Cartridge(
        "2537110-0001E_bootable_4.1_1988.zip",
        "87edb817009161993b37540478c14d802b8885947f4d78ce31e257a592a8e723",
        "19021914.tap", 51032,
        "99164a9181351af1a3016503443396f0b74aa73010c7ec21fa538e69c9be2573"),
    "6.0": Cartridge(
        "2537110-0001F_bootable_6.0_1989.zip",
        "6e0b4e9e6b56197308ac65cd9f3048718e6f23b22860b312065ae5154f0c3f67",
        "19021920.tap", 53336,
        "5b50e25495d48190dd0254b8e088c5c67c200ba6b9b0c65a4d2accf02cf5248d"),
}


def install_cartridge(work, release):
    cartridge = CARTRIDGES[release]
    archive = Path("/media") / cartridge.filename
    with archive.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if digest != cartridge.archive_sha256:
            raise ValueError(f"unexpected SHA-256 for {archive.name}")
        with zipfile.ZipFile(stream) as kit:
            tape = kit.read(f"{archive.stem}/{cartridge.member}")
    framed_size = cartridge.records * 520
    record_length = (512).to_bytes(4, "little")
    volume = bytearray()
    for pos in range(0, framed_size, 520):
        if tape[pos:pos + 4] != record_length or tape[pos + 516:pos + 520] != record_length:
            raise ValueError("invalid cartridge tape framing")
        volume.extend(tape[pos + 4:pos + 516])
    if tape[framed_size:] != bytes(12):
        raise ValueError("invalid cartridge end of tape")
    # Pinned tape LOD1 occupies the rest of the volume starting at block 812.
    world = volume[812 * 1024:]
    if hashlib.sha256(world).hexdigest() != cartridge.world_sha256:
        raise ValueError("unexpected cartridge load band")
    with (work / "X1-DISKS/c0-d0.dsk").open("r+b") as disk:
        if release == "6.0":
            # The original disk has 534. Install 602 and the matching label comments.
            disk.seek(2807 * 1024)
            disk.write(volume[212 * 1024:512 * 1024])
            for source_entry, disk_entry in ((4, 12), (6, 14)):
                comments_offset = 2 * 1024 + 64 + 16
                start = comments_offset + source_entry * 48
                disk.seek(comments_offset + disk_entry * 48)
                disk.write(volume[start:start + 32])
        # The verified, freshly unpacked Meroko disk has a 45,000-block LOD1.
        disk.seek(3407 * 1024)
        disk.write(world)
        disk.write(bytes(45000 * 1024 - len(world)))
    (work / f"release-{release}").touch()


def prepare(release=None):
    if MACHINE.is_dir():
        if release and not (MACHINE / f"release-{release}").is_file():
            sys.exit(f"use a fresh state directory for the Release {release} cartridge")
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
        if release == "6.0":
            subprocess.run(["patch", "-p1", "-i", "/opt/explorer/release-6.patch"], cwd=work, check=True)
        subprocess.run(["gcc", "-O2", "-std=gnu89", "-fcommon", "-DDISPLAY_SDL",
                        "-DFB_WIDTH=1024", "-DFB_HEIGHT=864", *src, "-o", "meroko",
                        "-lncurses", "-lSDL", "-lpthread"], cwd=work, check=True)
        unpack(DISKS, "2fa4a8566094dc9a57b8bc98a278b755fe29d69fad1cf301314c4bb0e4652a9a",
               "X1-DISKS/", ["c0-d0.dsk", "c0-d1.dsk", "c2-d0.dsk"], work / "X1-DISKS")
        if release:
            install_cartridge(work, release)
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
    profiles = parser.add_mutually_exclusive_group()
    for version in CARTRIDGES:
        profiles.add_argument(f"--release-{version}", dest="release", action="store_const",
                              const=version, help=f"initialize the Release {version} cartridge world")
    prepare(parser.parse_args().release)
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
