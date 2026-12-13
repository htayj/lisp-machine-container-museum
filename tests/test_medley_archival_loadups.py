"""Opt-in, offline identity and metadata tests for four February 2021 loadups.

Set MEDLEY_ARCHIVAL_LOADUPS_ROOT to the local directory containing the four
uncompressed files. The test never fetches, writes, or executes those files.
"""

import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import unittest

ROOT_ENV = "MEDLEY_ARCHIVAL_LOADUPS_ROOT"
SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "inspect-medley-sysout.py"
# Interlisp/medley 4e5f0beafbeb9a7ec2ebc06a2c763bd41f74dac6:loadups
# Bytes, Git blob SHA-1, raw SHA-256, lversion, minrversion, rversion, file pages.
LOADUPS = {
    "lisp.sysout": (
        8_241_152, "a246472c8eb6f959ae7ce4aca80763638f4c2f4e",
        "6e36d89c5e500cfe8d7b12909349a8c4e21ceb087773c9131c0fd47088868ac4",
        39424, 5682, 12174, 16096,
    ),
    "full.sysout": (
        10_059_776, "c237f85f54725052dcca722de86410a199027008",
        "8325eb809476fef1373f7bb25a4f9cbc991493b54599533c035e211a7004dffe",
        39424, 5682, 12174, 19648,
    ),
    "xlisp.sysout": (
        9_332_736, "cb85ef643c8a986f20966e71142177a62ebef5a4",
        "c1de97c1ba8786d9b80213250b38cea69f01e460c58feed680a4c9c572f6ab82",
        35010, 35010, 12164, 18228,
    ),
    "xfull35.sysout": (
        11_180_032, "5304413d7c4d44654e57ffd080380a3e96c21328",
        "f44bdee7f919f19c0569d832168ddf66a4b089367e1d0e122ffe96b6a8a253de",
        35010, 35010, 12164, 21836,
    ),
}


class ArchivalLoadupTests(unittest.TestCase):
    def assert_identity(self, path, size, expected_oid, expected_sha):
        # This is a format-defined Git blob ID, not a security use of SHA-1.
        blob = hashlib.sha1(f"blob {size}\0".encode("ascii"), usedforsecurity=False)
        raw = hashlib.sha256()
        self.assertTrue(path.is_file(), f"missing or not a regular file: {path.name}")
        with path.open("rb") as stream:
            st = os.fstat(stream.fileno())
            self.assertTrue(stat.S_ISREG(st.st_mode), path.name)
            self.assertEqual(st.st_size, size)
            remaining = size
            while remaining:
                chunk = stream.read(min(remaining, 1 << 20))
                self.assertTrue(chunk, f"short read: {path.name}")
                blob.update(chunk)
                raw.update(chunk)
                remaining -= len(chunk)
            self.assertEqual(len(stream.read(1)), 0, f"file grew: {path.name}")
        self.assertEqual(blob.hexdigest(), expected_oid)
        self.assertEqual(raw.hexdigest(), expected_sha)

    def test_archival_identities_and_metadata(self):
        root = os.environ.get(ROOT_ENV)
        if not root:
            self.skipTest(f"set {ROOT_ENV} to the local four-file directory")
        for name, (size, oid, sha, lversion, minrversion, rversion, pages) in LOADUPS.items():
            with self.subTest(name=name):
                path = Path(root) / name
                self.assert_identity(path, size, oid, sha)
                result = subprocess.run(
                    [sys.executable, str(SCRIPT), str(path.resolve())],
                    capture_output=True, text=True, timeout=15, check=False,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                report = json.loads(result.stdout)
                expected_report = {
                    "profile": "maiko-release-351", "file_bytes": size, "sha256": sha,
                    "page_bytes": 512, "file_pages": pages, "effective_vm_mib": 64,
                }
                expected_ifpage = {
                    "key": 0x15E3, "machinetype": 3, "lversion": lversion,
                    "minrversion": minrversion, "minbversion": 11008, "rversion": rversion,
                    "bversion": 0, "process_size": 64, "storagefullstate": 0,
                    "dllastvmempage": 131071, "nactivepages": pages,
                }
                for key, value in expected_report.items():
                    self.assertEqual(report[key], value, key)
                for key, value in expected_ifpage.items():
                    self.assertEqual(report["ifpage"][key], value, key)


if __name__ == "__main__":
    unittest.main()
