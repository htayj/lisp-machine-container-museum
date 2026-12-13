"""Offline unit tests and opt-in checks against the exact local Medley inputs."""
from collections import Counter
import gzip
import importlib.util
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/medley-module-index.py"
PAGE = ROOT / "docs/medley/module-index.md"
SPEC = importlib.util.spec_from_file_location("medley_module_index", SCRIPT)
INDEX = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(INDEX)


class LexicalTests(unittest.TestCase):
    def test_anchors_preserve_raw_offsets_and_do_not_expose_payloads(self):
        raw = (b'\x06\x01(IL:FILECREATED "private-host-path")\r\n'
               b'; (DEFUN IGNORE-COMMENT ())\r'
               b'(IL:PRETTYCOMPRINT \x06\x02SomeCOMS\x06\x01)\n'
               b'(DEFUN SECONDARY () "secret")\r')
        self.assertEqual(INDEX.anchors(raw), [
            {"marker": "FILECREATED", "line": 1, "offset": 0},
            {"marker": "PRETTYCOMPRINT", "symbol": "SomeCOMS", "line": 3,
             "offset": raw.index(b"(IL:PRETTYCOMPRINT")},
        ])
        mode = b';;; -*- Private-Setting: hidden -*-\r\r(DEFUN FOO () 1)\r'
        self.assertEqual(INDEX.anchors(mode), [
            {"marker": "Lisp mode line", "line": 1, "offset": 0},
            {"marker": "DEFUN", "symbol": "FOO", "line": 3, "offset": mode.index(b"(DEFUN")},
        ])
        self.assertEqual(INDEX.anchors(b'\rDIR-TREE\r\r(DEFUN IN-A-DOCUMENT)\x00', document=True),
                         [{"marker": "TEdit title", "line": 2, "offset": 1}])
        self.assertEqual(INDEX.anchors(b'plain text\nNIL\n'), [])

    def test_gzip_decode_is_bounded(self):
        self.assertEqual(INDEX.gzip_source(gzip.compress(b"source")), b"source")
        with patch.object(INDEX, "MAX_DECODED", 5):
            with self.assertRaisesRegex(ValueError, "bounded decode"):
                INDEX.gzip_source(gzip.compress(b"source"))

    def test_raw_git_disables_lazy_fetch_transports_and_replace_refs(self):
        with patch.object(INDEX.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, b"ok", b"")) as run:
            self.assertEqual(INDEX.git(Path("repo"), "ls-tree", "rev"), b"ok")
            self.assertIn("--no-replace-objects", run.call_args.args[0])
            self.assertEqual(run.call_args.kwargs["env"]["GIT_NO_LAZY_FETCH"], "1")
            self.assertEqual(run.call_args.kwargs["env"]["GIT_ALLOW_PROTOCOL"], "")

    def test_missing_blob_fails_instead_of_reporting_source_miss(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            INDEX.git(repo, "init", "-q")
            (repo / "SAMPLE").write_bytes(b"(DEFUN SAMPLE () NIL)\n")
            INDEX.git(repo, "-c", "core.autocrlf=false", "add", "SAMPLE")
            tree = INDEX.git(repo, "write-tree").strip().decode()
            rev = INDEX.git(repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                            "commit-tree", tree, input=b"fixture\n").strip().decode()
            pin = INDEX.Pin(repo, "medley", rev)
            self.assertEqual(pin.read(["SAMPLE"])["SAMPLE"], b"(DEFUN SAMPLE () NIL)\n")
            (repo / "SAMPLE").write_bytes(b"checkout changes are not source evidence")
            self.assertEqual(pin.read(["SAMPLE"])["SAMPLE"], b"(DEFUN SAMPLE () NIL)\n")
            oid = pin.locator("SAMPLE")["oid"]
            (repo / ".git/objects" / oid[:2] / oid[2:]).unlink()
            with self.assertRaisesRegex(ValueError, "missing local blob.*SAMPLE"):
                pin.read(["SAMPLE"])

    def test_candidate_reverse_index_preserves_all_occurrences_and_ambiguity(self):
        record = {"line": 7, "kind": "loading-notice", "reference": "FOO", "match": "basename-candidate",
                  "module_candidates": ["first/FOO.LCOM", "second/FOO.LCOM"]}
        path = "medley/loadups/lisp.dribble"
        hits = INDEX.indexed_evidence({"lisp": {"path": path, "records": [record, {**record, "line": 9}]}})
        self.assertEqual(hits["first/FOO.LCOM"], hits["second/FOO.LCOM"])
        self.assertEqual([x["line"] for x in hits["first/FOO.LCOM"]], [7, 9])
        cell = INDEX.log_cell({"path": "first/FOO.LCOM", "dribbles": hits["first/FOO.LCOM"]})
        self.assertIn("`lisp:7` load (basename-candidate; also `second/FOO.LCOM`)", cell)

    def test_declaration_fragments_require_lf_compatible_blob(self):
        path = "fixtures/SAMPLE"
        row = {"declarations": [{"path": path, "line": 3, "offset": 5,
                                 "kind": "literal-loadup", "match": "basename-candidate"}]}
        url = "https://example.invalid/blob/pin/fixtures/SAMPLE"
        for raw, fragment in ((b"a\n b\nc\n", "#L3"), (b"a\r b\nc\n", "")):
            with self.subTest(raw=raw):
                blobs = {path: {"url": url, "line_fragments": INDEX.line_fragments(raw)}}
                self.assertIn(f"[`SAMPLE:L3/b5`]({url}{fragment})", INDEX.decl_cell(row, blobs))


class PinnedIndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        values = [os.environ.get(f"MEDLEY_INDEX_{key}") for key in ("RELEASE", "SOURCE", "NOTECARDS")]
        if not any(values):
            raise unittest.SkipTest("set MEDLEY_INDEX_RELEASE, MEDLEY_INDEX_SOURCE, and MEDLEY_INDEX_NOTECARDS")
        if not all(values):
            raise ValueError("all three local input paths are required for the pinned check")
        cls.release, cls.source, cls.notecards = map(Path, values)
        cls.index = INDEX.report(cls.release, cls.source, cls.notecards)
        cls.rows = {row["path"]: row for row in cls.index["rows"]}

    def test_exact_fallback_projection_and_unchanged_rules(self):
        census = INDEX.CENSUS
        files = census.pinned_inventory(self.release)
        classified = census.reconcile(files, {}, {})["modules"]
        fallback = {m["path"]: m for m in classified if m["rule"].startswith("fallback:")}
        self.assertEqual(len(self.rows), len(self.index["rows"]))
        self.assertEqual(list(self.rows), sorted(fallback))
        self.assertEqual(len(self.rows), 388)
        self.assertEqual(Counter(r["area"] for r in self.rows.values()),
                         {"M34": 142, "M38": 19, "M39": 204, "M40": 23})
        for path, m in fallback.items():
            self.assertEqual({key: self.rows[path][key] for key in m}, m)

    def test_exact_source_exceptions_and_both_variants(self):
        for name in ("lispusers/UNIFIER", "lispusers/logic/LOGIC"):
            row = self.rows[f"medley/{name}.LCOM"]
            self.assertEqual([r["git"]["path"] for r in row["sources"]], [name, name + ".LISP"])
        self.assertEqual([k for k, v in self.rows.items() if not v["sources"]], [INDEX.DIR_TREE])
        row = self.rows[INDEX.DIR_TREE]
        self.assertEqual([r["kind"] for r in row["companions"]], ["document", "compiled"])
        self.assertEqual(row["companions"][0]["anchors"], [{"marker": "TEdit title", "line": 2, "offset": 1}])
        self.assertEqual(row["companions"][1]["anchors"], [{"marker": "terminal NIL", "line": 3, "offset": 136}])
        row = self.rows[INDEX.IL_SIM]["sources"][0]
        self.assertEqual(row["kind"], "gzip-source")
        self.assertEqual(row["git"]["path"], "lispusers/migration/IL-SIM.gz")
        self.assertEqual(row["bytes"], 88532)
        self.assertEqual(row["archive"]["bytes"], 20079)
        self.assertFalse(row["line_fragments"])
        row = self.rows[INDEX.RDSYS]
        self.assertEqual(row["sources"][0]["path"], "medley/library/RDSYS")
        self.assertIsNone(row["sources"][0]["git"])
        self.assertEqual(row["companions"][0]["lines"], [440, 442])

    def test_source_coverage_and_raw_locators(self):
        sources = [s for r in self.rows.values() for s in r["sources"]]
        self.assertEqual(len(sources), 389)
        self.assertEqual(sum(any(s["git"] for s in r["sources"]) for r in self.rows.values()), 386)
        self.assertTrue(all(src["anchors"] for src in sources))
        pin = INDEX.Pin(self.source, "medley", INDEX.CENSUS.REVISION)
        blobs = pin.read(s["git"]["path"] for s in sources if s["git"])
        for source in sources:
            with self.subTest(path=source["path"]):
                shipped = (self.release / source["path"]).read_bytes()
                if source["git"]:
                    self.assertEqual(blobs[source["git"]["path"]], shipped)
                    self.assertTrue(source["bundle_identical"])
                raw = gzip.decompress(shipped) if source["kind"] == "gzip-source" else shipped
                self.assertEqual(source["sha256"], INDEX.CENSUS.sha(raw))
                for anchor in source["anchors"]:
                    prior = raw[:anchor["offset"]].replace(b"\r\n", b"\n").replace(b"\r", b"\n")
                    self.assertEqual(prior.count(b"\n") + 1, anchor["line"])
                    self.assertTrue(not prior or prior.endswith(b"\n"))

    def test_transcript_alignment_and_declarations(self):
        logs = self.index["dribbles"]
        records = {r["path"]: {e["line"]: e for e in INDEX.CENSUS.parse_dribble((self.release / r["path"]).read_bytes())}
                   for r in logs.values()}
        self.assertEqual(sum(bool(r["dribbles"]) for r in self.rows.values()), 132)
        self.assertEqual(Counter(h["match"] for row in self.rows.values() for h in row["dribbles"]),
                         {"path": 75, "basename-candidate": 130})
        for row in self.rows.values():
            for hit in row["dribbles"]:
                self.assertIn(row["path"], hit["module_candidates"])
                record = records[hit["path"]][hit["line"]]
                self.assertEqual({key: hit[key] for key in record}, record)
                if hit["match"] == "path":
                    self.assertEqual(hit["reference"].casefold(), row["path"].casefold())
        self.assertEqual(sum(bool(row["declarations"]) for row in self.rows.values()), 71)
        stylesheet = self.rows["medley/lispusers/STYLESHEET.LCOM"]
        self.assertIn({"path": "notecards/system/NOTECARDS", "line": 225, "offset": 9176,
                       "kind": "filesload-list", "reference": "STYLESHEET", "scope": "medley/lispusers/",
                       "match": "scoped-name-candidate", "module_candidates": [stylesheet["path"]], "areas": ["M39"]},
                      stylesheet["declarations"])
        blobs = self.index["declaration_blobs"]
        note = blobs["notecards/system/NOTECARDS"]
        self.assertFalse(note["line_fragments"])
        self.assertIn(f"[`NOTECARDS:L225/b9176`]({note['url']})", INDEX.decl_cell(stylesheet, blobs))

    def test_markdown_is_byte_for_byte_regenerable(self):
        self.assertEqual(INDEX.markdown(self.index).encode("utf-8"), PAGE.read_bytes())


if __name__ == "__main__":
    unittest.main()
