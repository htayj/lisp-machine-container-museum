#!/usr/bin/env python3
"""Encode the unchanged input rows in bounded LZ4 blocks for VLM transport."""

import argparse
import base64
import ctypes
from hashlib import sha256
import json
from pathlib import Path
import shutil


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--liblz4", required=True)
    args = parser.parse_args()
    lz4 = ctypes.CDLL(args.liblz4)
    lz4.LZ4_compressBound.argtypes = [ctypes.c_int]
    lz4.LZ4_compress_default.argtypes = [
        ctypes.c_char_p, ctypes.c_char_p, ctypes.c_int, ctypes.c_int
    ]
    lz4.LZ4_decompress_safe.argtypes = lz4.LZ4_compress_default.argtypes
    args.destination.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((args.source / "bulk-metadata.json").read_text())
    shutil.copyfile(args.source / "bulk-manifest.lisp", args.destination / "bulk-manifest.lisp")
    receipt = {}
    for name, identity in manifest["shards"].items():
        source = (args.source / name).read_bytes()
        assert sha256(source).hexdigest() == identity["sha256"]
        lines = source.splitlines(keepends=True)
        assert len(lines) == identity["rows"]
        path = args.destination / name
        with path.open("wb") as stream:
            stream.write(b":bulk-packed-lz4\n")
            for offset in range(0, len(lines), 64):
                block = b"".join(lines[offset:offset + 64])
                target = ctypes.create_string_buffer(lz4.LZ4_compressBound(len(block)))
                nbytes = lz4.LZ4_compress_default(block, target, len(block), len(target))
                if nbytes <= 0:
                    raise RuntimeError(f"compression failed for {name} at row {offset}")
                encoded = target.raw[:nbytes]
                restored = ctypes.create_string_buffer(len(block))
                assert lz4.LZ4_decompress_safe(encoded, restored, nbytes, len(block)) == len(block)
                assert restored.raw == block
                stream.write(b'(%d "%s")\n' % (len(block), base64.b64encode(encoded)))
        packed = path.read_bytes()
        receipt[name] = {
            "rows": len(lines), "raw_bytes": len(source),
            "raw_sha256": identity["sha256"], "packed_bytes": len(packed),
            "packed_sha256": sha256(packed).hexdigest(),
        }
    (args.destination / "bulk-pack-receipt.json").write_text(
        json.dumps(receipt, indent=2, sort_keys=True) + "\n"
    )
    raw = sum(r["raw_bytes"] for r in receipt.values())
    encoded = sum(r["packed_bytes"] for r in receipt.values())
    print(f"Transport bytes {raw:,} -> {encoded:,}")


if __name__ == "__main__":
    main()
