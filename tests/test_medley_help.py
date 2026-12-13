"""Synthetic hashfile fixtures; no Medley docs or runtime are needed."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/inspect-medley-help.py"


def fixture(*, used=1, count=3, kind=b"E", separator=b"\x00", pointer=21,
            final_status=b"\x00"):
    # Header (8), three 4-byte buckets, separator (1), opaque data.
    return b"".join((
        used.to_bytes(3, "big"), count.to_bytes(3, "big"), kind, b"\x06",
        b"U", pointer.to_bytes(3, "big"), b"D\xff\xff\xff", final_status,
        b"\x00\x00\x00", separator, b"NOT-FOR-OUTPUT (UNRECOGNIZED [)\xff",
    ))


class HelpTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "IRM.HASHFILE"

    def cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), str(self.path), *args],
                              capture_output=True, text=True, timeout=5, check=False)

    def report(self, data, *args):
        self.path.write_bytes(data)
        result = self.cli(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertNotIn("NOT-FOR-OUTPUT", result.stdout)
        self.assertEqual(self.path.read_bytes(), data)
        return json.loads(result.stdout)

    def rejects(self, data, message, *args):
        self.path.write_bytes(data)
        result = self.cli(*args)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(result.stdout, "")
        self.assertIn(message, result.stderr)
        self.assertEqual(self.path.read_bytes(), data)

    def test_valid_summary_used_and_deleted(self):
        data = fixture()
        got = self.report(data, "--bucket=0")
        self.assertEqual(got, {
            "profile": "medley-irm-expression-hashfile", "file_bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(), "header_used_count": 1,
            "item_length_byte": 6, "bucket_count": 3,
            "bucket_states": {"free": 1, "deleted": 1, "used": 1},
            "data_offset": 21, "data_bytes": len(data) - 21,
            "min_used_offset": 21, "max_used_offset": 21,
            "selected_bucket": {"index": 0, "state": "used", "data_offset": 21},
        })
        got = self.report(data, "--bucket=1")["selected_bucket"]
        self.assertEqual(got, {"index": 1, "state": "deleted", "data_offset": None})

    def test_empty_and_multibyte_layout(self):
        count = 16641  # Cross the read-chunk boundary and require 3-byte fields.
        data_start = 9 + 4 * count
        data = (b"\0\0\1" + count.to_bytes(3, "big") + b"E\x00"
                + b"\0" * (4 * (count - 1)) + b"U" + data_start.to_bytes(3, "big")
                + b"\0" + b"\xff")
        got = self.report(data, f"--bucket={count - 1}")
        self.assertEqual(got["bucket_states"], {"free": count - 1, "used": 1, "deleted": 0})
        self.assertEqual(got["selected_bucket"]["data_offset"], data_start)
        self.assertEqual(got["sha256"], hashlib.sha256(data).hexdigest())
        got = self.report(b"\0\0\0\0\0\1E\0" + b"\0" * 5)
        self.assertEqual(got["data_bytes"], 0)
        self.assertIsNone(got["min_used_offset"])
        self.assertIsNone(got["max_used_offset"])
        self.assertNotIn("selected_bucket", got)

    def test_header_status_and_pointer_bounds(self):
        cases = (
            (fixture()[:12], "file size"),
            (fixture(kind=b"T"), "type E"),
            (fixture(used=0, count=0), "header bucket"),
            (fixture(used=4), "header bucket"),
            (fixture(count=10000), "end of file"),
            (fixture(used=2), "does not match"),
            (fixture(separator=b"!"), "separator is not zero"),
            (fixture(final_status=b"F"), "unknown status byte"),
            (fixture(pointer=20), "pointer outside"),
            (fixture(pointer=len(fixture())), "pointer outside"),
        )
        for data, message in cases:
            with self.subTest(message=message):
                self.rejects(data, message)
        self.rejects(fixture(), "bucket index outside", "--bucket=3")
        self.rejects(fixture(), "bucket index outside", "--bucket=-1")

    def test_nonregular_and_outside_size_cap(self):
        os.mkfifo(self.path)
        result = self.cli()
        self.assertEqual(result.returncode, 1)
        self.assertIn("regular file", result.stderr)
        self.path.unlink()
        with self.path.open("wb") as stream:
            stream.truncate((1 << 24) + 1)
        result = self.cli()
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertIn("16 MiB", result.stderr)


if __name__ == "__main__":
    unittest.main()
