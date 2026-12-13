#!/usr/bin/env python3
"""Report bounded metadata for a Maiko RELEASE=351 sysout, without loading it."""

import argparse
from array import array
import hashlib
import json
import os
from pathlib import Path
import stat
import struct
import sys

PAGE_BYTES = 512
MIB = 1024 * 1024
MAX_FILE_BYTES = 256 * MIB
IFPAGE_VP = 0x1400
FPTOVP_VP = 0x200
MIN_LVERSION = MAX_MINBVERSION = 35010

# Canonical on-disk offsets, relative to the start of disk page 1.
IFPAGE_FIELDS = {
    "currentfxp": (0, "H"),
    "lversion": (16, "H"),
    "minrversion": (18, "H"),
    "minbversion": (20, "H"),
    "rversion": (22, "H"),
    "bversion": (24, "H"),
    "machinetype": (26, "H"),
    "key": (30, "H"),
    "storagefullstate": (92, "H"),
    "fptovpstart": (118, "H"),
    "dllastvmempage": (160, "I"),
    "nactivepages": (164, "i"),
    "ndirtypages": (168, "i"),
    "process_size": (172, "I"),
}


class InvalidSysout(ValueError):
    """A file or option outside the inspector's selected profile."""


def read_exact(stream, size, description):
    data = stream.read(size)
    if len(data) != size:
        raise InvalidSysout(f"short read of {description}")
    return data


def snapshot_key(st):
    return st.st_size, st.st_mtime_ns, st.st_ctime_ns


def inspect(path, vm_mib=0):
    if vm_mib != 0 and not 8 <= vm_mib <= 256:
        raise InvalidSysout("explicit VM size must be 0 or 8–256 MiB")
    if not stat.S_ISREG(path.stat().st_mode):
        raise InvalidSysout("input must be a regular file")
    # Recheck the open descriptor; O_NONBLOCK also avoids waiting for a FIFO
    # if the path is replaced between stat and open.
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NONBLOCK), "rb") as stream:
        before = os.fstat(stream.fileno())
        if not stat.S_ISREG(before.st_mode):
            raise InvalidSysout("input must be a regular file")
        size = before.st_size
        if not 2 * PAGE_BYTES <= size <= MAX_FILE_BYTES:
            raise InvalidSysout("file size must be 1024 bytes to 256 MiB")
        if size % PAGE_BYTES:
            raise InvalidSysout("file size must be a multiple of 512 bytes")
        pages = size // PAGE_BYTES

        stream.seek(PAGE_BYTES)
        header = read_exact(stream, 176, "IFPAGE")
        fields = {
            name: struct.unpack_from(">" + kind, header, offset)[0]
            for name, (offset, kind) in IFPAGE_FIELDS.items()
        }
        if fields["key"] != 0x15E3:
            raise InvalidSysout("IFPAGE key is not 0x15e3 in canonical byte order")
        if fields["lversion"] < MIN_LVERSION:
            raise InvalidSysout("Lisp version is below 35010")
        if fields["minbversion"] > MAX_MINBVERSION:
            raise InvalidSysout("minimum emulator version exceeds 35010")
        if fields["nactivepages"] != pages:
            raise InvalidSysout("IFPAGE nactivepages does not match the file page count")

        saved_mib = fields["process_size"]
        effective_mib = vm_mib or saved_mib or 64
        if fields["storagefullstate"] in (3, 4) and saved_mib != effective_mib:
            raise InvalidSysout("cannot resize VM with secondary storage already in use")
        if not 8 <= effective_mib <= 256:
            raise InvalidSysout("effective VM size is outside 8–256 MiB")
        virtual_pages = effective_mib * (MIB // PAGE_BYTES)

        start = fields["fptovpstart"]
        offset = (start - 1) * PAGE_BYTES + 4
        if start == 0 or offset + 4 * pages > size:
            raise InvalidSysout("FPTOVP table is outside the file")
        stream.seek(offset)
        mapping = read_exact(stream, 4 * pages, "FPTOVP")

        winners = array("i", [-1]) * virtual_pages
        skips = duplicates = 0
        low, high = virtual_pages, -1
        for fp, (vp,) in enumerate(struct.iter_unpack(">I", mapping)):
            if vp >> 16 == 0xFFFF:
                skips += 1
                continue
            if vp >= virtual_pages:
                raise InvalidSysout(f"FPTOVP file page {fp} targets VM page {vp} outside capacity")
            duplicates += winners[vp] != -1
            winners[vp] = fp
            low, high = min(low, vp), max(high, vp)

        # Stream the identity of the entire input. Neither payload bytes nor
        # a materialized VM image are emitted. Never read beyond the size cap.
        stream.seek(0)
        digest = hashlib.sha256()
        remaining = size
        while remaining:
            chunk = read_exact(stream, min(remaining, MIB), "file identity")
            digest.update(chunk)
            remaining -= len(chunk)
        if snapshot_key(os.fstat(stream.fileno())) != snapshot_key(before):
            raise InvalidSysout("input changed during inspection")

    return {
        "profile": "maiko-release-351",
        "file_bytes": size,
        "sha256": digest.hexdigest(),
        "page_bytes": PAGE_BYTES,
        "file_pages": pages,
        "ifpage": fields,
        "effective_vm_mib": effective_mib,
        "vm_pages": virtual_pages,
        "fptovp": {
            "entry_offset_bytes": offset,
            "entry_count": pages,
            "skipped_entries": skips,
            "mapped_entries": pages - skips,
            "duplicate_writes": duplicates,
            "unique_virtual_pages": pages - skips - duplicates,
            "min_virtual_page": low if high >= 0 else None,
            "max_virtual_page": high if high >= 0 else None,
            "ifpage_virtual_page_source": winners[IFPAGE_VP] if winners[IFPAGE_VP] >= 0 else None,
            "fptovp_virtual_page_source": winners[FPTOVP_VP] if winners[FPTOVP_VP] >= 0 else None,
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sysout", type=Path, help="one uncompressed sysout file")
    parser.add_argument("--vm-mib", type=int, default=0, help="VM capacity: 0 (auto) or 8–256 MiB")
    args = parser.parse_args()
    try:
        report = inspect(args.sysout, args.vm_mib)
    except (InvalidSysout, OSError) as exc:
        print(f"{parser.prog}: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
