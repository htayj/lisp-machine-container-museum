#!/usr/bin/env python3
"""Check paired blocks and two extent starts in the pinned populated 466 store."""

import argparse
import hashlib
import struct
from pathlib import Path

BLOCK_BYTES = 8192


def read_fixture(path, size, digest):
    if path.stat().st_size != size:
        raise ValueError(f"{path.name}: unexpected size")
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"{path.name}: fixture digest mismatch")
    return data


def check_pair(data, block, kind):
    offset = block * BLOCK_BYTES
    first = data[offset : offset + BLOCK_BYTES]
    second = data[offset + BLOCK_BYTES : offset + 2 * BLOCK_BYTES]
    for number, copy in enumerate((first, second), start=block):
        tag, = struct.unpack_from("<I", copy)
        if tag != (kind << 28) | number:
            raise ValueError(f"unexpected type or block number at {number}")
    if first[4:] != second[4:]:
        raise ValueError(f"copies differ beyond the address at block {block}")
    return first


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runtime", type=Path)
    root = parser.parse_args().runtime
    directory = read_fixture(root / "statice-directory.ufd5", 32768,
                             "87e6dfa430df47baef59a378ca6b7e4f887130c921e390ac6723bcde783ffc66")
    store = read_fixture(root / "statice-data.file", 16777216,
                         "2af3184dedc7011a610ae22329d1a8c2b407f8cc3da2342c32f37effd331b7b8")
    check_pair(directory, 0, 15)
    check_pair(directory, 2, 0)
    for block, extent in ((254, (256, 5)), (510, (512, 128))):
        header = check_pair(store, block, 14)
        if struct.unpack_from("<II", header, 32) != extent:
            raise ValueError(f"unexpected extent at block {block}")
    print("Verified four block pairs and two extent descriptors in the Statice 466 fixture.")


if __name__ == "__main__":
    main()
