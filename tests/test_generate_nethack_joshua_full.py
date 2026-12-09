#!/usr/bin/env python3
"""Tests for scripts/generate-nethack-joshua-full.py and scripts/nethack-full-joshua-loader.lisp."""

from __future__ import annotations

import importlib.util
import io
import json
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tarfile
import tempfile
import unittest


REPO_ROOT = Path(__file__).resolve().parent.parent
GEN_PATH = REPO_ROOT / "scripts" / "generate-nethack-joshua-full.py"
LOADER_PATH = REPO_ROOT / "scripts" / "nethack-full-joshua-loader.lisp"
REAL_SNAPSHOT = REPO_ROOT / "build" / "genera-computer-use" / "nethack-cartulary" / "graph.jsonl"


def load_gen():
    spec = importlib.util.spec_from_file_location("generate_nethack_joshua_full", GEN_PATH)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def unwrap_simh_tap(tap_bytes: bytes) -> bytes:
    pos = 0
    chunks = []
    while pos < len(tap_bytes):
        (hdr,) = struct.unpack_from("<I", tap_bytes, pos)
        pos += 4
        if hdr == 0 or hdr == 0xFFFFFFFF:
            break
        chunks.append(tap_bytes[pos : pos + hdr])
        pos += hdr
        (trl,) = struct.unpack_from("<I", tap_bytes, pos)
        pos += 4
        assert trl == hdr
    return b"".join(chunks)


class TestGenerateNethackJoshuaFull(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.mod = load_gen()
        cls.has_sbcl = shutil.which("sbcl") is not None

    def test_synthetic_filters_retracted_and_builds_valid_tap(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            snap = tmp_path / "snap.jsonl"
            rows = [
                {"record": "cluster", "id": "nh-test", "version": 42},
                {"record": "entity", "qid": "nh-test#a", "slug": "a", "type": "monster", "canonical_name": "Alpha \u2014 One"},
                {"record": "entity", "qid": "nh-test#b", "slug": "b", "type": "intrinsic", "canonical_name": "Beta"},
                {"record": "fact", "id": "f1", "subject": "nh-test#a", "predicate": "grants-intrinsic", "object": {"entity": "nh-test#b"}, "status": "active", "retracted_at": None},
                {"record": "fact", "id": "f2", "subject": "nh-test#a", "predicate": "note", "object": {"datatype": "string", "literal": 'hi "q" \\ \u2014 end'}, "status": "active", "retracted_at": None},
                {"record": "fact", "id": "f3", "subject": "nh-test#a", "predicate": "ac", "object": {"datatype": "integer", "literal": -5}, "status": "active", "retracted_at": None},
                {"record": "fact", "id": "f4", "subject": "nh-test#a", "predicate": "flag", "object": {"datatype": "boolean", "literal": False}, "status": "active", "retracted_at": None},
                {"record": "fact", "id": "f5", "subject": "nh-test#a", "predicate": "deals-attack", "object": {"absent": True}, "status": "active", "retracted_at": None},
                {"record": "fact", "id": "f-ret", "subject": "nh-test#a", "predicate": "note", "object": {"datatype": "string", "literal": "retracted"}, "status": "retracted", "retracted_at": "2026-12-09T20:00:00Z"},
            ]
            snap.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")

            out = tmp_path / "out"
            m = self.mod.generate_joshua_full(snap, out)
            self.assertEqual(m["counts"]["entities"], 2)
            self.assertEqual(m["counts"]["active_facts"], 5)
            self.assertEqual(m["counts"]["retracted_filtered"], 1)
            self.assertEqual(m["counts"]["ref"], 1)
            self.assertEqual(m["counts"]["string"], 1)
            self.assertEqual(m["counts"]["integer"], 1)
            self.assertEqual(m["counts"]["boolean"], 1)
            self.assertEqual(m["counts"]["absent"], 1)

            data_bytes = (out / "nh-full-facts.data").read_bytes()
            self.assertTrue(all(b == 10 or 32 <= b <= 126 for b in data_bytes))
            self.assertIn(b':retracted-ids ("f-ret")', data_bytes)
            # Retracted fact must not appear as an asserted row
            self.assertNotIn(b'(:s a note "retracted"', data_bytes)

            # Verify SIMH .tap -> V7 TAR extracts both members byte-identically
            tar_bytes = unwrap_simh_tap((out / "nethack-full-joshua.tap").read_bytes())
            with tarfile.open(fileobj=io.BytesIO(tar_bytes), mode="r:") as tf:
                self.assertEqual(tf.getnames(), [LOADER_PATH.name, "nh-full-facts.data"])
                self.assertEqual(tf.extractfile(LOADER_PATH.name).read(), LOADER_PATH.read_bytes())
                self.assertEqual(tf.extractfile("nh-full-facts.data").read(), data_bytes)

    def test_real_snapshot_counts_and_sbcl_read(self) -> None:
        if not REAL_SNAPSHOT.exists():
            self.skipTest("Pinned graph.jsonl not present locally")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            m = self.mod.generate_joshua_full(REAL_SNAPSHOT, out, tap_filename=None)
            self.assertEqual(
                m["counts"],
                {
                    "absent": 968,
                    "active_facts": 36175,
                    "boolean": 5398,
                    "boolean_false": 3366,
                    "boolean_true": 2032,
                    "entities": 1764,
                    "integer": 6555,
                    "ref": 10063,
                    "retracted_filtered": 26,
                    "string": 13191,
                },
            )
            if self.has_sbcl:
                script = r'''
(let ((*read-eval* nil) (e 0) (f 0) (m nil))
  (with-open-file (in (second sb-ext:*posix-argv*) :direction :input)
    (loop for form = (read in nil :eof) until (eq form :eof) do
      (ecase (first form)
        (:manifest (setq m (rest form)))
        (:e (incf e))
        ((:r :s :i :b :a) (incf f)))))
  (assert (= e 1764))
  (assert (= f 36175))
  (assert (= (length (getf m :retracted-ids)) 26))
  (format t "JOSHUA_DATA_OK e=~D f=~D ret=~D~%" e f (length (getf m :retracted-ids))))
'''
                res = subprocess.run(
                    ["sbcl", "--script", "/dev/stdin", str(out / "nh-full-facts.data")],
                    input=script,
                    text=True,
                    capture_output=True,
                    check=True,
                )
                self.assertIn("JOSHUA_DATA_OK e=1764 f=36175 ret=26", res.stdout)


if __name__ == "__main__":
    unittest.main()
