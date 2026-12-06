"""Restore the two example files into a new copy of a prepared Explorer state."""
import argparse
import fcntl
import hashlib
import mmap
import os
from pathlib import Path
import shutil
import struct
import sys
import tempfile
import zipfile

ARCHIVE_HASH = "a8f9bf0c619a7a877b957775cba3d3391b58b2d4627b4431cdf635b50e0d12dd"
TAPE = "2537113-0001B_NLMenu_3.0_1987/19021913.tap"
# LMFL lengths and decoded file identities from the 3.0 distribution.
FILES = {
    "GRAMMAR": (8447, 7, "6d7d44d437a4702ba9db5ef45def4c1fc3cda15b8fdf27d37c5006575a298bba"),
    "LEXICON": (7353, 11, "96880803d167cba4ed9cb14a6e8acf6e4aceeb3cc202731f8a8b1ed431c14f20"),
}


def read_examples(archive):
    with archive.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != ARCHIVE_HASH:
            raise ValueError("expected TI 2537113-0001B NLMenu 3.0 ZIP")
        with zipfile.ZipFile(stream) as kit:
            tape = kit.read(TAPE)
    pos = 0
    group = []
    files = {}
    while pos < len(tape):
        length, = struct.unpack_from("<I", tape, pos)
        pos += 4
        if length == 0:
            if group and b':NAME "PARTS-AND-SUPPLIERS"' in group[0]:
                for kind, (size, _, digest) in FILES.items():
                    if f':TYPE "{kind}"'.encode() in group[0]:
                        data = b"".join(group[2:])[:size]
                        if hashlib.sha256(data).hexdigest() != digest:
                            raise ValueError(f"incorrect {kind} contents")
                        files[kind] = data
            group.clear()
            continue
        if length == 0xffffffff:
            break
        group.append(tape[pos:pos + length])
        pos += length + length % 2
        if struct.unpack_from("<I", tape, pos)[0] != length:
            raise ValueError("invalid tape record trailer")
        pos += 4
    if files.keys() != FILES.keys():
        raise ValueError("missing example file")
    return files


def restore(disk, files):
    with disk.open("r+b") as stream, mmap.mmap(stream.fileno(), 0) as image:
        writes = []
        for kind, data in files.items():
            size, seed, _ = FILES[kind]
            marker = bytearray()
            for _ in range(size):
                seed = (seed * 17) % 32749
                marker.append(65 + seed % 26)
            start = image.find(marker)
            if start < 0 or image.find(marker, start + 1) >= 0:
                raise ValueError(f"expected one intact {kind} placeholder in FIL1")
            writes.append((start, data))
        writes.sort()
        if writes[0][0] + len(writes[0][1]) > writes[1][0]:
            raise ValueError("overlapping placeholders")
        for start, data in writes:
            image[start:start + len(data)] = data
        image.flush()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("prepared_state", type=Path)
    parser.add_argument("new_state", type=Path)
    args = parser.parse_args()
    os.umask(0o077)
    files = read_examples(args.archive)
    source = args.prepared_state.resolve()
    destination = args.new_state.resolve()
    if destination.is_relative_to(source):
        parser.error("choose a new state directory outside the prepared state")
    if destination.exists():
        parser.error("the destination already exists")
    with (source / ".explorer.lock").open("r") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            parser.error("stop the prepared Explorer before copying its disks")
        with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
            machine = Path(tmp) / "explorer-i"
            shutil.copytree(source / "explorer-i", machine)
            restore(machine / "X1-DISKS" / "c0-d1.dsk", files)
            destination.mkdir(mode=0o700)
            with (destination / ".explorer.lock").open("a") as output_lock:
                fcntl.flock(output_lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                machine.rename(destination / "explorer-i")
    print(f"Prepared {destination} with the NLMenu example")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        sys.exit(str(error))
