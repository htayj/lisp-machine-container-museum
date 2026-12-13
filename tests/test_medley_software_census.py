"""Offline fixtures, plus an opt-in check of the exact local release and source."""

from collections import Counter
import hashlib
import os
from pathlib import Path
import runpy
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
CENSUS = runpy.run_path(str(ROOT / "scripts/medley-software-census.py"))
RELEASE = os.environ.get("MEDLEY_CENSUS_RELEASE")
SOURCE = os.environ.get("MEDLEY_CENSUS_SOURCE")


class CensusTests(unittest.TestCase):
    def test_unique_primary_areas_and_rule_precedence(self):
        areas = CENSUS["AREAS"]
        self.assertEqual(list(areas), [f"M{i:02d}" for i in range(1, 41)])
        self.assertEqual(len(set(areas.values())), 40)
        owner = CENSUS["owner"]
        self.assertEqual(owner("notecards/patches/GRAPHERPATCH.LCOM")[0], "M13")
        self.assertEqual(owner("medley/clos/macros.dfasl")[0], "M14")
        self.assertEqual(owner("medley/library/vIrTuAlKeYbOaRdS/EDITOR.LcOm"),
                         ("M38", "fallback:medley/library/"))
        self.assertEqual(owner("medley/sources/PROC.LCOM")[0], "M16")
        self.assertEqual(owner("medley/sources/SEDIT-LOCAL.LCOM")[0], "M03")
        with self.assertRaisesRegex(ValueError, "ambiguous primary taxonomy"):
            CENSUS["exact_names"]({"M01": "A", "M02": "a"})
        with self.assertRaisesRegex(ValueError, "unclassified module root"):
            owner("external/UNKNOWN.LCOM")

    def test_dribble_formats_repetitions_and_no_private_prefixes(self):
        data = (b"MACROS bootloaded\r\nloading MACROS\n"
                b"{MEDLEY}<sources>MACROS.LCOM;42\r\n"
                b"{DSK}<personal>tree>medley>notecards>patches>PATCH.LCOM;1\n"
                b"{DSK}<personal>tree>medley>\n{MEDLEY}<rooms>ROOMS.;1\n"
                b"  Loading PDF fonts\n"
                b"Loading binary of MACROS...; trailing text is not a published payload\n"
                b"loading MACROS\nReading IRM graph...OK.DINFO already loaded\n")
        got = CENSUS["parse_dribble"](data)
        self.assertEqual([(e["line"], e["kind"], e["reference"]) for e in got], [
            (1, "bootloaded", "MACROS"), (2, "loading-notice", "MACROS"),
            (3, "file-record", "medley/sources/MACROS.LCOM"),
            (4, "file-record", "notecards/patches/PATCH.LCOM"),
            (6, "file-record", "medley/rooms/ROOMS"),
            (8, "clos-binary-notice", "MACROS"), (9, "loading-notice", "MACROS"),
            (10, "already-loaded-notice", "DINFO"),
        ])
        self.assertNotIn("personal", repr(got))
        self.assertNotIn("published payload", repr(got))

    def test_reject_unrecognized_or_malformed_path_records(self):
        parse = CENSUS["parse_dribble"]
        for bad, message in [
            (b"{DSK}<elsewhere>PATCH.LCOM", "unrecognized absolute"),
            (b"{MEDLEY}<sources>..>PATCH.LCOM;1", "unsupported dribble load path"),
            (b"{medley}<sources>bad space.LCOM;1", "unrecognized dribble load record"),
            (b"Loading binary of INCOMPLETE", "unrecognized dribble load record"),
        ]:
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, message):
                parse(bad)

    def test_source_selectors_do_not_eval_or_scan_arbitrary_load_forms(self):
        parse = CENSUS["source_declarations"]
        self.assertEqual(parse("internal/loadups/LOADUP-FULL", (
            b"\x06\x06(* ;; (LOADUP '(COMMENTED)))\x06\x01\r"
            b"; (LOADUP '(SEMICOLON))\r\n"
            b" (LOADUP '(CHAT\nTEDIT))\n (LOADUP COMPUTED-VALUE)\n")), [
                {"kind": "literal-loadup", "line": 3, "reference": "CHAT", "scope": None},
                {"kind": "literal-loadup", "line": 3, "reference": "TEDIT", "scope": None},
        ])
        self.assertEqual(parse("internal/loadups/LOADUP-APPS",
                               b"    (DOFILESLOAD `((SYSLOAD SOURCE)\n"
                               b'      (\x06\x02FROM\x06\x01 ,(MEDLEYDIR "ROOMS"))\n'
                               b"      ROOMS))\n"), [
            {"kind": "dofilesload-root", "line": 1, "reference": "ROOMS", "scope": "medley/rooms/"},
        ])
        self.assertEqual(parse("clos/defsys.lisp", b"\n(defsystem clos *directory*\n  (\n"
                               b"   (MACROS t t ())\n   (PKG t t ())\n   ))\n"
                               b"(defun not-a-member (x) x)\n"), [
            {"kind": "clos-defsystem-member", "line": 4, "reference": "MACROS", "scope": "medley/clos/"},
            {"kind": "clos-defsystem-member", "line": 5, "reference": "PKG", "scope": "medley/clos/"},
        ])
        self.assertEqual(parse("rooms/ROOMS", b"(IL:FILESLOAD (IL:SYSLOAD) IL:ROOMS-CORE)\n")[0]["reference"],
                         "ROOMS-CORE")
        self.assertEqual(parse("notecards/system/NCCONFIG", b"(RPAQ? NC.CoreFiles '(PATCH))\n"), [
            {"kind": "notecards-core-list", "line": 1, "reference": "PATCH", "scope": "notecards/"},
        ])

    def test_reconciliation_preserves_unknown_and_ambiguous_entries(self):
        paths = ["medley/clos/macros.dfasl", "medley/sources/MACROS.LCOM",
                 "medley/rooms/ROOMS", "medley/rooms/ROOMS.DFASL"]
        records = CENSUS["parse_dribble"](b"MACROS bootloaded\nLoading binary of MACROS...\n"
            b"{MEDLEY}<sources>MACROS.LCOM;1\n{MEDLEY}<rooms>ROOMS.;1\n"
            b"loading UNAVAILABLE\n")
        result = CENSUS["reconcile"]([{"path": p} for p in paths],
                                      {"lisp": {"records": records}}, {})
        self.assertEqual(len(result["modules"]), 3)
        checks = [(e["match"], e["areas"], len(e["module_candidates"]))
                  for e in result["dribbles"]["lisp"]["records"]]
        self.assertEqual(checks, [
            ("basename-candidate", ["M14", "M34"], 2),
            ("scoped-name-candidate", ["M14"], 1),
            ("path", ["M34"], 1), ("noncompiled-path", ["M12"], 0),
            ("no-compiled-match", [], 0),
        ])
        with self.assertRaisesRegex(ValueError, "duplicate module path"):
            CENSUS["reconcile"]([{"path": paths[0]}] * 2, {}, {})

    def test_unpinned_tree_and_post_inventory_change_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "medley").mkdir()
            with self.assertRaisesRegex(ValueError, "differs from the pinned release"):
                CENSUS["pinned_inventory"](root)
            p = "medley/example.dribble"
            before = b"abc"
            (root / p).write_bytes(before)
            files = {p: {"bytes": len(before), "sha256": hashlib.sha256(before).hexdigest()}}
            self.assertEqual(CENSUS["verified_bytes"](root, files, p), before)
            (root / p).write_bytes(b"xyz")
            with self.assertRaisesRegex(ValueError, "file changed after inventory"):
                CENSUS["verified_bytes"](root, files, p)

    @unittest.skipUnless(RELEASE and SOURCE, "set MEDLEY_CENSUS_RELEASE and MEDLEY_CENSUS_SOURCE for the local pin")
    def test_pinned_release_partition_log_joins_and_generated_page(self):
        root = Path(RELEASE)
        result = CENSUS["corpus"](root, Path(SOURCE))
        paths = {p.relative_to(root).as_posix() for p in root.rglob("*") if not p.is_symlink()
                 and p.is_file() and p.suffix.lower() in {".lcom", ".dfasl"}}
        actual = [m["path"] for m in result["modules"]]
        self.assertEqual(len(actual), 786)
        self.assertEqual(sorted(actual), sorted(paths))
        self.assertEqual(Counter(Path(p).suffix.lower() for p in actual), {".lcom": 648, ".dfasl": 138})
        expected = {"lisp": {"bootloaded": 76, "loading-notice": 147, "file-record": 179,
                             "already-loaded-notice": 13},
                    "full": {"loading-notice": 22, "file-record": 55, "already-loaded-notice": 5},
                    "apps": {"file-record": 49, "clos-binary-notice": 38}}
        for profile, counts in expected.items():
            with self.subTest(profile=profile):
                r = result["dribbles"][profile]["records"]
                self.assertEqual(Counter(e["kind"] for e in r), counts)
                self.assertEqual([e["reference"] for e in r if len(e["areas"]) != 1],
                                 ["MACROS", "DLAP"] if profile == "lisp" else [])
                self.assertEqual([e["reference"] for e in r if e["match"] == "noncompiled-path"],
                                 ["medley/rooms/ROOMS"] if profile == "apps" else [])
        self.assertEqual({p: len(v["records"]) for p, v in result["declarations"].items()}, {
            "internal/loadups/LOADUP-LISP": 161, "internal/loadups/LOADUP-FULL": 27,
            "internal/loadups/LOADUP-APPS": 3, "internal/loadups/LOADUP-CLOS": 1,
            "clos/defsys.lisp": 38, "rooms/ROOMS": 14, "greetfiles/MEDLEYDIR-INIT": 1,
            "greetfiles/APPS-INIT": 1, "notecards/system/NOTECARDS": 10,
            "notecards/system/NCCONFIG": 15,
        })
        target = ROOT / "docs/medley/software-census-data.md"
        self.assertEqual(CENSUS["markdown"](result).encode("utf-8"), target.read_bytes())


if __name__ == "__main__":
    unittest.main()
