#!/usr/bin/env python3
"""Inspect the structural metadata of a Medley IRM expression hashfile."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import struct
import sys

HEADER_BYTES = 8
BUCKET_BYTES = 4
MAX_FILE_BYTES = 1 << 24
CHUNK_BYTES = 1 << 16
STATES = {0: "free", ord("U"): "used", ord("D"): "deleted"}


class InvalidHelpIndex(ValueError):
    """Outside the selected IRM.HASHFILE structural profile."""


def read_exact(stream, length, description):
    data = stream.read(length)
    if len(data) != length:
        raise InvalidHelpIndex(f"short read of {description}")
    return data


def file_identity(st):
    return st.st_size, st.st_mtime_ns, st.st_ctime_ns


def inspect(path, bucket=None):
    if not stat.S_ISREG(path.stat().st_mode):
        raise InvalidHelpIndex("input must be a regular file")
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NONBLOCK), "rb") as stream:
        before = os.fstat(stream.fileno())
        if not stat.S_ISREG(before.st_mode):
            raise InvalidHelpIndex("input must be a regular file")
        size = before.st_size
        if not HEADER_BYTES + BUCKET_BYTES + 1 <= size <= MAX_FILE_BYTES:
            raise InvalidHelpIndex("file size outside 13 bytes to 16 MiB")
        header = read_exact(stream, HEADER_BYTES, "header")
        live = int.from_bytes(header[:3], "big")
        count = int.from_bytes(header[3:6], "big")
        if header[6] != ord("E"):
            raise InvalidHelpIndex("expected an expression hashfile (type E)")
        if count == 0 or live > count:
            raise InvalidHelpIndex("invalid header bucket or used count")
        data_start = HEADER_BYTES + BUCKET_BYTES * count + 1
        if data_start > size:
            raise InvalidHelpIndex("bucket table and separator extend past end of file")
        if bucket is not None and not 0 <= bucket < count:
            raise InvalidHelpIndex("requested bucket index outside table")
        stream.seek(data_start - 1)
        if read_exact(stream, 1, "table separator") != b"\0":
            raise InvalidHelpIndex("table separator is not zero")

        digest = hashlib.sha256(header)
        stream.seek(HEADER_BYTES)
        states = dict.fromkeys(STATES.values(), 0)
        selected = None
        lo, hi = size, -1
        index = 0
        while index < count:
            entries = min(count - index, CHUNK_BYTES // BUCKET_BYTES)
            chunk = read_exact(stream, entries * BUCKET_BYTES, "bucket table")
            digest.update(chunk)
            for (entry,) in struct.iter_unpack(">I", chunk):
                state = STATES.get(entry >> 24)
                if state is None:
                    raise InvalidHelpIndex(f"bucket {index} has an unknown status byte")
                states[state] += 1
                offset = None
                if state == "used":
                    offset = entry & 0xFFFFFF
                    if not data_start <= offset < size:
                        raise InvalidHelpIndex(f"bucket {index} has a pointer outside the data region")
                    lo, hi = min(lo, offset), max(hi, offset)
                if index == bucket:
                    selected = {"index": index, "state": state, "data_offset": offset}
                index += 1
        if states["used"] != live:
            raise InvalidHelpIndex("header used count does not match the bucket table")

        # Include separator and opaque data region in the digest without reading
        # keys or values as Lisp, following pointers, or emitting payload bytes.
        remaining = size - stream.tell()
        while remaining:
            chunk = read_exact(stream, min(remaining, CHUNK_BYTES), "file identity")
            digest.update(chunk)
            remaining -= len(chunk)
        if file_identity(os.fstat(stream.fileno())) != file_identity(before):
            raise InvalidHelpIndex("input changed during inspection")

    result = {
        "profile": "medley-irm-expression-hashfile",
        "file_bytes": size,
        "sha256": digest.hexdigest(),
        "header_used_count": live,
        "item_length_byte": header[7],
        "bucket_count": count,
        "bucket_states": states,
        "data_offset": data_start,
        "data_bytes": size - data_start,
        "min_used_offset": lo if hi >= 0 else None,
        "max_used_offset": hi if hi >= 0 else None,
    }
    if selected is not None:
        result["selected_bucket"] = selected
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("hashfile", type=Path, help="one uncompressed IRM.HASHFILE")
    parser.add_argument("--bucket", type=int, help="include one zero-based bucket's metadata")
    args = parser.parse_args()
    try:
        report = inspect(args.hashfile, args.bucket)
    except (InvalidHelpIndex, OSError) as exc:
        print(f"{parser.prog}: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
