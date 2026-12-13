"""Synthetic-only regression tests; no release files or emulator required."""

import hashlib
import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/inspect-medley-sysout.py"


def fixture(*, vps=(0xFFFF1234, 0x1400, 0x200, 0x1400, 0xFFFF),
            version=35010, minimum=35010, saved=0, state=0, start=3,
            nactive=5, key=0x15E3):
    # Independent disk offsets; FPTOVP starts on zero-based file page 2,
    # whose leading cell is not an entry for file page 0.
    data = bytearray(2560)
    struct.pack_into(">H", data, 512, 0x1234)
    struct.pack_into(">6H", data, 528, version, 0x1122, minimum, 0x3344, 0x5566, 3)
    struct.pack_into(">H", data, 542, key)
    struct.pack_into(">H", data, 604, state)
    struct.pack_into(">H", data, 630, start)
    struct.pack_into(">IiiI", data, 672, 0x11223344, nactive, -2, saved)
    struct.pack_into(">6I", data, 1024, 0xABCDEF01, *vps)
    # Uninterpreted payload; even a payload on page zero is not a file magic.
    data[:8] = b"SENTINEL"
    return bytes(data)


class SysoutTests(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.path = Path(scratch.name) / "fixture.sysout"

    def cli(self, *options):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *options, str(self.path)],
            capture_output=True, text=True, timeout=5, check=False,
        )

    def report(self, data, *options):
        self.path.write_bytes(data)
        got = self.cli(*options)
        self.assertEqual(got.returncode, 0, got.stderr)
        self.assertEqual(got.stderr, "")
        self.assertNotIn("SENTINEL", got.stdout)
        self.assertEqual(self.path.read_bytes(), data)
        return json.loads(got.stdout)

    def rejects(self, data, message, *options):
        self.path.write_bytes(data)
        got = self.cli(*options)
        self.assertEqual(got.returncode, 1, got.stderr)
        self.assertEqual(got.stdout, "")
        self.assertIn(message, got.stderr)
        self.assertEqual(self.path.read_bytes(), data)

    def test_format_sentinel_high_half_and_last_write_wins(self):
        data = fixture()
        got = self.report(data)
        self.assertEqual(got["sha256"], hashlib.sha256(data).hexdigest())
        self.assertEqual(got["file_bytes"], 2560)
        self.assertEqual(got["file_pages"], 5)
        self.assertEqual(got["vm_pages"], 131072)
        self.assertEqual(got["effective_vm_mib"], 64)
        self.assertEqual(got["ifpage"], {
            "bversion": 0x5566, "currentfxp": 0x1234, "dllastvmempage": 0x11223344,
            "fptovpstart": 3, "key": 0x15E3, "lversion": 35010,
            "machinetype": 3, "minbversion": 35010, "minrversion": 0x1122,
            "nactivepages": 5, "ndirtypages": -2, "process_size": 0,
            "rversion": 0x3344, "storagefullstate": 0,
        })
        self.assertEqual(got["fptovp"], {
            "entry_offset_bytes": 1028, "entry_count": 5, "skipped_entries": 1,
            "mapped_entries": 4, "duplicate_writes": 1, "unique_virtual_pages": 3,
            "min_virtual_page": 0x200, "max_virtual_page": 0xFFFF,
            "ifpage_virtual_page_source": 3, "fptovp_virtual_page_source": 2,
        })

    def test_table_crosses_boundary_before_last_duplicate(self):
        # 127 entries fit after the leading cell; index 127 is on the next page.
        data = bytearray(fixture(nactive=130).ljust(130 * 512, b"\0"))
        entries = [0xFFFF1234] * 130
        entries[1], entries[2] = 0x1400, 0x200
        entries[126], entries[127], entries[129] = 0x1400, 0x200, 0x1400
        struct.pack_into(">130I", data, 1028, *entries)
        got = self.report(bytes(data))["fptovp"]
        self.assertEqual(got["entry_count"], 130)
        self.assertEqual(got["mapped_entries"], 5)
        self.assertEqual(got["duplicate_writes"], 3)
        self.assertEqual(got["ifpage_virtual_page_source"], 129)
        self.assertEqual(got["fptovp_virtual_page_source"], 127)

    def test_all_skips_do_not_claim_bootability(self):
        got = self.report(fixture(vps=(0xFFFFFFFF,) * 5))["fptovp"]
        self.assertEqual(got["unique_virtual_pages"], 0)
        for key in ("min_virtual_page", "max_virtual_page", "fptovp_virtual_page_source",
                    "ifpage_virtual_page_source"):
            self.assertIsNone(got[key])

    def test_file_size_key_and_table_validation(self):
        cases = (
            (fixture()[:600], "file size must be 1024"),
            (fixture() + b"\x00", "multiple of 512"),
            (fixture(key=0xE315), "canonical byte order"),
            (fixture(nactive=4), "nactivepages"),
            (fixture(nactive=-5), "nactivepages"),
            (fixture(start=0), "table is outside"),
            (fixture(start=6), "table is outside"),
            (fixture(start=65535), "table is outside"),
        )
        for data, message in cases:
            with self.subTest(message=message):
                self.rejects(data, message)
        # On a 129-page file, a map starting in the last page runs past EOF.
        data = fixture(start=129, nactive=129).ljust(129 * 512, b"\0")
        self.rejects(data, "table is outside")

    def test_version_comparisons_are_asymmetric_not_equality(self):
        self.report(fixture(version=39424, minimum=11008))
        self.rejects(fixture(version=35009), "Lisp version is below")
        self.rejects(fixture(minimum=35011), "minimum emulator version exceeds")

    def test_vm_capacity_bounds_and_selection(self):
        pages = (0, 1, 2, 3, 16383)
        self.assertEqual(self.report(fixture(vps=pages, saved=8))["effective_vm_mib"], 8)
        self.assertEqual(self.report(fixture(vps=pages, saved=32), "--vm-mib=8")["vm_pages"], 16384)
        self.rejects(fixture(vps=(0, 1, 2, 3, 16384), saved=8), "outside capacity")
        self.rejects(fixture(vps=(0, 1, 2, 3, 0x10000), saved=8), "outside capacity")
        self.rejects(fixture(saved=257), "effective VM size")
        self.rejects(fixture(), "explicit VM size", "--vm-mib=257")
        self.rejects(fixture(), "explicit VM size", "--vm-mib=7")
        self.assertEqual(self.report(fixture(), "--vm-mib=256")["vm_pages"], 524288)

    def test_secondary_space_prevents_resize(self):
        for state in (3, 4):
            with self.subTest(state=state):
                self.report(fixture(saved=64, state=state), "--vm-mib=64")
                self.rejects(fixture(saved=64, state=state), "secondary storage", "--vm-mib=128")
                self.rejects(fixture(saved=0, state=state), "secondary storage")
        self.report(fixture(saved=64, state=2), "--vm-mib=128")

    def test_rejects_fifo_and_oversized_sparse_file(self):
        os.mkfifo(self.path)
        got = self.cli()
        self.assertEqual(got.returncode, 1)
        self.assertIn("regular file", got.stderr)
        self.path.unlink()
        with self.path.open("wb") as out:
            out.truncate(256 * 1024 * 1024 + 512)
        got = self.cli()
        self.assertEqual(got.returncode, 1)
        self.assertIn("256 MiB", got.stderr)
        self.assertEqual(got.stdout, "")


if __name__ == "__main__":
    unittest.main()
