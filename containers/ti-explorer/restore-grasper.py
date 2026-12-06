"""Restore Grasper 3.0 XLD files into a fresh copy of a stopped Explorer state."""

import argparse
import ctypes
import fcntl
import hashlib
import mmap
import os
from pathlib import Path
import re
import shutil
import stat
import struct
import sys
import tempfile
import zipfile

ARCHIVE_SHA256 = "a241fd91946f5da86b7a4041b0b1bbee174450192ac61b14ed88d93c14916fda"
TAPE = "2537115-0001B_grasper_3.0_1987/19021703.tap"
FRAME_BYTES = 512
DISK_BYTES = 112446208
BLOCK_BYTES = 1024
CHUNK_BYTES = 20 * 1024
DISKS = ("c0-d0.dsk", "c0-d1.dsk", "c2-d0.dsk")
PROMS = tuple(f"223648{i}-03" for i in range(7)) + (
    "2238056-5_NUPI", "2238057-5_NUPI", "2236662_SIB", "2236430_ENET", "2243924-2_8MB",
)

# SW-MFG:GRASPER-DIR;<name>.XLD.1 -> (16-bit words, seed, measured chunk mask).
# The prototype counted DEFSYSTEM.LISP between CREATION and DESTRUCT, skipping seed 10.
# A dot is the unchanged seeded sequence. R is the exact observed repeated-word form.
FILES = {
    "ACCESS-MACROS": (3072, 7, "."),
    "BINDING": (8192, 8, "R"),
    "CREATION": (8704, 9, "R"),
    "DESTRUCT": (29952, 11, "RRR"),
    "EDGE": (7936, 12, "R"),
    "EXIST": (43008, 13, "RRRR."),
    "FASD-MIXIN": (3072, 14, "."),
    "GLOBAL": (768, 15, "."),
    "GRASPER-MACROS": (4096, 16, "."),
    "NODE": (7936, 17, "R"),
    "PRINT": (3328, 18, "."),
    "SETS": (20736, 19, "RR."),
    "SPACE": (4608, 20, "."),
    "TOP-LEVEL": (11520, 21, "R."),
    "UNIVERSE": (7936, 22, "R"),
    "UTILITIES": (1792, 23, "."),
    "VALUES": (8448, 24, "R"),
}


def lmfl_groups(tape):
    offset = 0
    group = []
    empty_marks = 0
    while offset + 4 <= len(tape):
        width, = struct.unpack_from("<I", tape, offset)
        offset += 4
        if width == 0:
            if group:
                yield group
                group = []
            else:
                empty_marks += 1
            continue
        if empty_marks or width != FRAME_BYTES or offset + width + 4 > len(tape):
            raise ValueError("unexpected Grasper TAP frame width or file mark")
        end = offset + width
        if struct.unpack_from("<I", tape, end)[0] != FRAME_BYTES:
            raise ValueError("invalid Grasper TAP frame trailer")
        group.append(tape[offset:end])
        offset = end + 4
    if offset != len(tape) or group or empty_marks != 2:
        raise ValueError("incomplete Grasper TAP ending")


def read_xlds(archive):
    with archive.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != ARCHIVE_SHA256:
            raise ValueError("expected the TI 2537115-0001B Grasper 3.0 ZIP")
        stream.seek(0)
        with zipfile.ZipFile(stream) as kit:
            tape = kit.read(TAPE)

    files = {}
    for header, *records in lmfl_groups(tape):
        if not header.startswith(b"LMFL#!C("):
            raise ValueError("expected an LMFL file header")
        if b' :TYPE "XLD" ' not in header:
            continue
        name_match = re.search(rb' :NAME "([A-Z-]+)" ', header)
        name = name_match[1].decode("ascii") if name_match else ""
        if name not in FILES or name in files:
            raise ValueError(f"unexpected or duplicate LMFL XLD member {name!r}")
        words, _, _ = FILES[name]
        fields = (
            b':HOST "SW-MFG"', b':DIRECTORY ("GRASPER-DIR")', b":VERSION 1.",
            b":BYTE-SIZE 16.)", f":LENGTH-IN-BYTES {words}.".encode("ascii"),
        )
        if any(field not in header for field in fields):
            raise ValueError(f"unexpected LMFL path or word count for {name}.XLD")
        # One metadata frame follows the header. The tape then stores the
        # file payload rounded up to a 1 KiB block.
        size = 2 * words
        padded_size = (size + BLOCK_BYTES - 1) // BLOCK_BYTES * BLOCK_BYTES
        if len(records) != 1 + padded_size // FRAME_BYTES:
            raise ValueError(f"incorrect frame count for {name}.XLD")
        files[name] = b"".join(records[1:])[:size]
    if files.keys() != FILES.keys():
        raise ValueError(f"missing LMFL XLD members: {', '.join(sorted(FILES.keys() - files.keys()))}")
    return files


def marker_bytes(words, seed, mask):
    seeded = bytearray()
    for _ in range(words):
        seed = seed * 17 % 32749
        seeded.extend(struct.pack("<H", seed))
    measured = bytearray()
    for offset, form in zip(range(0, len(seeded), CHUNK_BYTES), mask, strict=True):
        chunk = seeded[offset:offset + CHUNK_BYTES]
        if form == "R":
            chunk = b"\x00\x38\x00\x00" + chunk[:4] * (len(chunk) // 4 - 1)
        measured.extend(chunk)
    return bytes(seeded), bytes(measured)


def plan_writes(image, files):
    writes = []
    for name, data in files.items():
        seeded, measured = marker_bytes(*FILES[name])
        starts = set()
        for pattern in {seeded, measured}:
            start = image.find(pattern)
            while start != -1:
                if start % BLOCK_BYTES == 0:
                    starts.add(start)
                    if len(starts) > 1:
                        raise ValueError(f"duplicate aligned markers for {name}.XLD")
                start = image.find(pattern, start + 1)
        if not starts:
            raise ValueError(f"missing complete aligned marker for {name}.XLD")
        writes.append((starts.pop(), data, name))

    writes.sort()
    for (start, data, name), (following, _, next_name) in zip(writes, writes[1:]):
        if start + len(data) > following:
            raise ValueError(f"overlapping markers for {name}.XLD and {next_name}.XLD")
    return writes


def restore(disk, files):
    with disk.open("r+b") as stream, mmap.mmap(stream.fileno(), 0) as image:
        for start, data, _ in plan_writes(image, files):
            image[start:start + len(data)] = data
        image.flush()
        os.fsync(stream.fileno())


def copy_machine(source, target):
    if not source.is_dir() or source.is_symlink():
        raise ValueError("expected a prepared explorer-i directory")
    target.mkdir()
    for name in ("proms", "X1-DISKS"):
        if not (source / name).is_dir() or (source / name).is_symlink():
            raise ValueError(f"expected a prepared {name} directory")
        (target / name).mkdir()
    paths = ["meroko", "NVRAM.BIN", *(f"proms/{name}" for name in PROMS),
             *(f"X1-DISKS/{name}" for name in DISKS)]
    for name in paths:
        src = source / name
        info = src.lstat()
        if not stat.S_ISREG(info.st_mode):
            raise ValueError(f"expected a regular machine file for {name}")
        if name.startswith("X1-DISKS/") and info.st_size != DISK_BYTES:
            raise ValueError(f"unexpected disk size for {name}")
        shutil.copyfile(src, target / name)
    (target / "meroko").chmod(0o700)


def publish(stage, destination):
    # A Linux atomic rename that refuses to replace even an empty directory.
    rename = getattr(ctypes.CDLL(None, use_errno=True), "renameat2", None)
    if rename is None:
        raise ValueError("atomic state publication requires Linux renameat2")
    at_fdcwd, rename_noreplace = -100, 1
    if rename(at_fdcwd, os.fsencode(stage), at_fdcwd, os.fsencode(destination), rename_noreplace):
        error = ctypes.get_errno()
        raise OSError(error, os.strerror(error), destination)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("prepared_state", type=Path)
    parser.add_argument("new_state", type=Path)
    args = parser.parse_args()
    os.umask(0o077)
    source = args.prepared_state.resolve(strict=True)
    destination = args.new_state.parent.resolve(strict=True) / args.new_state.name
    if destination.resolve().is_relative_to(source):
        parser.error("choose a new state directory outside the prepared state")
    if os.path.lexists(destination):
        parser.error("the destination already exists")
    files = read_xlds(args.archive)
    lock_path = source / ".explorer.lock"
    with os.fdopen(os.open(lock_path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)) as lock:
        if not stat.S_ISREG(os.fstat(lock.fileno()).st_mode):
            raise ValueError("expected a regular .explorer.lock in the prepared state")
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            parser.error("stop the prepared Explorer before copying its disks")
        with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
            stage = Path(tmp) / "state"
            stage.mkdir()
            (stage / ".explorer.lock").touch()
            machine = stage / "explorer-i"
            copy_machine(source / "explorer-i", machine)
            restore(machine / "X1-DISKS" / "c0-d1.dsk", files)
            publish(stage, destination)
    print(f"Prepared {destination} with {len(files)} Grasper XLD files")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        sys.exit(str(error))
