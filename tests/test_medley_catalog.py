import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "catalog-medley.py"
RELEASE_ENV = "MEDLEY_CATALOG_RELEASE"
# This test is opt-in: do not fetch media or require it for routine test runs.
RELEASE_REPORT_SHA256 = "87ef168ef1e1e7613455b7146cca08d8834a7eecc10170bea4050b15373a4ddd"


def run_catalog(root):
    return subprocess.run([sys.executable, SCRIPT, root], capture_output=True, timeout=20)


class CatalogTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "release"
        (self.root / "medley").mkdir(parents=True)

    def write_file(self, relative, data=b"synthetic file"):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path

    def report(self):
        result = run_catalog(self.root)
        self.assertEqual(result.returncode, 0, result.stderr.decode())
        return result.stdout, json.loads(result.stdout)

    def test_classification_paths_source_candidates_and_inert_hashes(self):
        files = {
            "medley/library/FILEBROWSER.LCOM": (b"\x00\xff\x10", "compiled-module"),
            "medley/library/fileBrowser": (b"arbitrary synthetic bytes", "extensionless-source-candidate"),
            "medley/library/FileBrowser.TEdit": (b"manual", "documentation"),
            "medley/library/tedit/TEDIT.LCOM": (b"compiled", "compiled-module"),
            "medley/lispusers/SHARED.DFASL": (b"compiled in a different directory", "compiled-module"),
            "medley/library/SHARED": (b"not a same-directory match", "other"),
            "medley/clos/MODULE.lisp": (b"explicit lisp suffix", "lisp-source"),
            "medley/clos/MODULE.dfasl": (b"compiled", "compiled-module"),
            "medley/fonts/one.MedleyDisplayFont": (b"not really a font", "display-font"),
            "medley/docs/dinfo/IRM.HASHFILE": (b"index", "documentation"),
            "medley/loadups/whereis.hash": (b"other index", "loadup-companion"),
            "medley/loadups/lisp.sysout": (b"not really a sysout", "sysout"),
            "medley/internal/loadups/starter.SYSOUT": (b"opaque", "sysout"),
            "notecards/notefiles/Example.NOTEFILE": (b"something else", "other"),
            "maiko/linux.x86_64/lde": (b"#!/bin/sh\nexit 99\n", "other"),
        }
        for path, (data, _) in files.items():
            self.write_file(path, data)
        (self.root / "maiko/linux.x86_64/lde").chmod(0o755)
        raw, report = self.report()
        got = {f["path"]: f for f in report["files"]}
        self.assertEqual(list(got), sorted(files))
        self.assertEqual(report["schema_version"], 1)
        self.assertEqual(report["summary"]["regular_files"], len(files))
        self.assertEqual(report["summary"]["regular_file_bytes"], sum(len(data) for data, _ in files.values()))
        self.assertEqual(report["summary"]["compiled_with_source_candidates"], 2)
        for path, (data, kind) in files.items():
            with self.subTest(path=path):
                self.assertEqual(got[path]["kind"], kind)
                self.assertEqual(got[path]["bytes"], len(data))
                self.assertEqual(got[path]["sha256"], hashlib.sha256(data).hexdigest())
        self.assertEqual(got["medley/library/FILEBROWSER.LCOM"]["source_candidates"],
                         ["medley/library/fileBrowser"])
        self.assertEqual(got["medley/clos/MODULE.dfasl"]["source_candidates"], ["medley/clos/MODULE.lisp"])
        self.assertEqual(got["medley/lispusers/SHARED.DFASL"]["source_candidates"], [])
        self.assertEqual(report["waypoints"]["filebrowser"], [p for p in sorted(files) if "filebrowser" in p.lower()])
        self.assertEqual(report["waypoints"]["tedit"], ["medley/library/tedit/TEDIT.LCOM"])
        self.assertEqual(report["waypoints"]["notecards"], ["notecards/notefiles/Example.NOTEFILE"])
        self.assertEqual(report["waypoints"]["sedit"], [])
        self.assertNotIn(str(self.root).encode(), raw)
        # Same tree under a different name and with different mtimes yields identical bytes.
        os.utime(self.root / "medley/library/fileBrowser", (1, 1))
        self.root = self.root.rename(self.root.with_name("relocated"))
        self.assertEqual(self.report()[0], raw)

    def test_symlinks_are_reported_but_not_followed(self):
        outside = self.root.parent / "outside"
        outside.mkdir()
        (outside / "do-not-read").write_bytes(b"nope")
        self.write_file("medley/real")
        for name, target in (("out", "../../outside"), ("dangling", "missing"),
                             ("alias", "real"), ("cycle", ".")):
            (self.root / "medley" / name).symlink_to(target)
        _, report = self.report()
        self.assertEqual([f["path"] for f in report["files"]], ["medley/real"])
        self.assertEqual(report["summary"]["symlinks"], 4)
        self.assertEqual(report["symlinks"], [
            {"path": "medley/alias", "target": "real"},
            {"path": "medley/cycle", "target": "."},
            {"path": "medley/dangling", "target": "missing"},
            {"path": "medley/out", "target": "../../outside"},
        ])

    def test_fifo_fails_without_emitting_partial_report(self):
        self.write_file("medley/regular")
        os.mkfifo(self.root / "medley/pipe")
        result = run_catalog(self.root)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, b"")
        self.assertIn(b"unsupported non-regular entry: medley/pipe", result.stderr)

    def test_wrong_root_or_medley_symlink_is_rejected(self):
        result = run_catalog(self.root.parent)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, b"")
        (self.root / "medley").rename(self.root.parent / "outside")
        (self.root / "medley").symlink_to("../outside")
        result = run_catalog(self.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn(b"expected a real medley/ directory", result.stderr)

    @unittest.skipUnless(os.environ.get(RELEASE_ENV), f"set {RELEASE_ENV} to the pinned extracted tree")
    def test_pinned_linux_x86_64_archive_tree(self):
        self.root = Path(os.environ[RELEASE_ENV])
        raw, report = self.report()
        self.assertEqual(report["summary"]["files_by_top_level"], {"maiko": 7, "medley": 2727, "notecards": 225})
        self.assertEqual(report["summary"]["symlinks"], 7)
        self.assertEqual(hashlib.sha256(raw).hexdigest(), RELEASE_REPORT_SHA256)


if __name__ == "__main__":
    unittest.main()
