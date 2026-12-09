#!/usr/bin/env python3
"""Unit, mutation, and scale tests for scripts/verify-nh-bulk-dump.py."""

from __future__ import annotations

import gzip
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest


REPO_ROOT = Path(__file__).resolve().parent.parent
CHECKER_PATH = REPO_ROOT / "scripts" / "verify-nh-bulk-dump.py"
BULK_SMOKE_SNAPSHOT = REPO_ROOT / "build" / "genera-computer-use" / "nethack-cartulary" / "bulk-smoke.jsonl"
REAL_SNAPSHOT = REPO_ROOT / "build" / "genera-computer-use" / "nethack-cartulary" / "graph.jsonl"


def load_checker():
    spec = importlib.util.spec_from_file_location("verify_nh_bulk_dump", CHECKER_PATH)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def lisp_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def lisp_bool(b: bool) -> str:
    return "T" if b else "NIL"


def synthesize_native_bulk_dump(snapshot_path: Path, out_dump_path: Path, *, reverse_attrs: bool = True) -> None:
    """Synthesize a Statice-466-formatted NH-BULK-GRAPH dump directly from a graph.jsonl snapshot.

    Uses reversed attribute order (matching live Open Genera 8.5 dump-database output)
    to verify order-independent parsing.
    """
    field_size = 700
    raw_bytes = snapshot_path.read_bytes()
    digest = hashlib.sha256(raw_bytes).hexdigest()

    def canonical(val):
        return json.dumps(val, ensure_ascii=True, allow_nan=False, sort_keys=True, separators=(",", ":"))

    def plain(val):
        if val is None:
            return ""
        return "".join(c if 32 <= ord(c) < 127 else canonical(c)[1:-1] for c in val)

    def chunk_str(rec_key, field, value, conts):
        for off in range(field_size, len(value), field_size):
            ckey = f"{rec_key}/{field}/{off // field_size}"
            conts.append((ckey, 0, "continuation", rec_key, field, value[off : off + field_size], 1))
        return value[:field_size], max(1, (len(value) + field_size - 1) // field_size)

    nodes = []
    assertions = []
    records = []

    for ordinal, line in enumerate(raw_bytes.splitlines(), start=1):
        rec = json.loads(line)
        cat = rec["record"]
        ident = rec.get("qid") or rec.get("id") or rec.get("slug") or rec.get("type")
        rkey = f"{cat}:{ident}"
        conts = []
        raw_j, raw_parts = chunk_str(rkey, "json", canonical(rec), conts)
        if cat == "entity":
            nodes.append((ident, ordinal, plain(rec["canonical_name"]), plain(rec["type"]),
                          plain(rec["summary"]), plain(rec["meta_kind"]), rec["is_stub"], raw_j, raw_parts))
        elif cat == "fact":
            obj = rec["object"]
            target = ""
            text = ""
            num = 0
            bval = False
            if set(obj) == {"entity"}:
                vkind = "entity"
                target = obj["entity"]
            elif obj == {"absent": True}:
                vkind = "absent"
            else:
                dt = obj["datatype"]
                lit = obj["literal"]
                if dt == "string":
                    vkind = "text"
                    text = canonical(lit)[1:-1]
                elif dt == "integer":
                    vkind = "integer"
                    num = lit
                elif dt == "boolean":
                    vkind = "boolean"
                    bval = lit
                else:
                    raise ValueError(dt)
            text_head, text_parts = chunk_str(rkey, "text", text, conts)
            anc_head, anc_parts = chunk_str(rkey, "anchors", canonical(rec["anchor_ids"]), conts)
            prop_head, prop_parts = chunk_str(rkey, "properties", canonical(rec.get("properties", {})), conts)
            assertions.append((ident, ordinal, rec["subject"], target, plain(rec["predicate"]),
                               plain(rec["status"]), vkind, text_head, text_parts, num, bval,
                               plain(rec["source_ref"]), anc_head, anc_parts, prop_head, prop_parts,
                               raw_j, raw_parts))
        else:
            owner = rec.get("fact_id", "")
            records.append((rkey, ordinal, cat, owner, "json", raw_j, raw_parts))
        records.extend(conts)

    completed = len(nodes) + len(assertions) + len(records)

    # Allocate RIDs and UIDs
    rid_counter = 6000
    entity_lines = []

    def alloc(dom):
        nonlocal rid_counter
        rid_counter += 1
        return rid_counter, f'(:ENTITY ({lisp_str(dom)} {rid_counter} {33600000 + rid_counter} 1858351845 167772226 NIL))'

    state_rid, state_eline = alloc("NH-IMPORT-STATE")
    entity_lines.append(state_eline)

    node_rids = {}
    for n in nodes:
        r, el = alloc("NH-NODE")
        node_rids[n[0]] = r
        entity_lines.append(el)

    assertion_rids = []
    for _ in assertions:
        r, el = alloc("NH-ASSERTION")
        assertion_rids.append(r)
        entity_lines.append(el)

    record_rids = []
    for _ in records:
        r, el = alloc("NH-RECORD")
        record_rids.append(r)
        entity_lines.append(el)

    node_attrs = [
        ("QID", "STRING", "T", "NIL", "NIL", "NIL", "NIL"),
        ("ORDINAL", "LISP:INTEGER", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("LABEL", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("KIND", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("SUMMARY", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("META-KIND", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("STUB-P", "BOOLEAN", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("CANONICAL-JSON", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("JSON-PARTS", "LISP:INTEGER", "NIL", "NIL", "NIL", "NIL", "NIL"),
    ]
    ass_attrs = [
        ("ID", "STRING", "T", "NIL", "NIL", "NIL", "NIL"),
        ("ORDINAL", "LISP:INTEGER", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("SUBJECT", '"NH-NODE"', "NIL", "NIL", "NIL", "T", "NIL"),
        ("TARGET", '"NH-NODE"', "NIL", "NIL", "NIL", "T", "NIL"),
        ("PREDICATE", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("STATUS", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("VALUE-KIND", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("TEXT-VALUE", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("TEXT-PARTS", "LISP:INTEGER", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("INTEGER-VALUE", "LISP:INTEGER", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("BOOLEAN-VALUE", "BOOLEAN", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("SOURCE-REF", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("ANCHOR-IDS", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("ANCHOR-PARTS", "LISP:INTEGER", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("PROPERTIES", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("PROPERTY-PARTS", "LISP:INTEGER", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("CANONICAL-JSON", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("JSON-PARTS", "LISP:INTEGER", "NIL", "NIL", "NIL", "NIL", "NIL"),
    ]
    rec_attrs = [
        ("KEY", "STRING", "T", "NIL", "NIL", "NIL", "NIL"),
        ("ORDINAL", "LISP:INTEGER", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("KIND", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("OWNER-KEY", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("FIELD", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("TEXT", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("PARTS", "LISP:INTEGER", "NIL", "NIL", "NIL", "NIL", "NIL"),
    ]
    state_attrs = [
        ("NAME", "STRING", "T", "NIL", "NIL", "NIL", "NIL"),
        ("DIGEST", "STRING", "NIL", "NIL", "NIL", "NIL", "NIL"),
        ("COMPLETED", "LISP:INTEGER", "NIL", "NIL", "NIL", "NIL", "NIL"),
    ]

    if reverse_attrs:
        node_attrs = list(reversed(node_attrs))
        ass_attrs = list(reversed(ass_attrs))
        rec_attrs = list(reversed(rec_attrs))
        state_attrs = list(reversed(state_attrs))

    def fmt_rel(name, attrs):
        specs = [f'("%$OF" "{name}" T T NIL NIL NIL)']
        for a in attrs:
            specs.append(f'("{a[0]}" {a[1]} {a[2]} {a[3]} {a[4]} {a[5]} {a[6]})')
        return f'(:RELATION "{name}" 1 NIL ({" ".join(specs)}))'

    opener = gzip.open if out_dump_path.suffix == ".gz" else open
    with opener(out_dump_path, "wt", encoding="ascii", newline="\n") as out:
        out.write('\n(:DOMAIN ("NH-NODE" 1 T ()))\n')
        out.write('(:DOMAIN ("NH-ASSERTION" 1 T ()))\n')
        out.write('(:DOMAIN ("NH-RECORD" 1 T ()))\n')
        out.write('(:DOMAIN ("NH-IMPORT-STATE" 1 T ()))\n')
        out.write("(:COMMIT-DOMAINS)\n")
        out.write('(:RELATION "%%$sdinfo" 1 T (("name" SYMBOL NIL NIL NIL NIL NIL)))\n')
        out.write(fmt_rel("NH-NODE", node_attrs) + "\n")
        out.write(fmt_rel("NH-ASSERTION", ass_attrs) + "\n")
        out.write(fmt_rel("NH-RECORD", rec_attrs) + "\n")
        out.write(fmt_rel("NH-IMPORT-STATE", state_attrs) + "\n")
        out.write('(:RELATION "%%$areas" 1 T (("name" SYMBOL NIL NIL NIL NIL NIL) ("number" LISP:INTEGER NIL NIL NIL NIL NIL)))\n')
        for el in entity_lines:
            out.write(el + "\n")
        out.write('(:RELATION-DATA "%%$sdinfo" NIL (("NH-BULK-GRAPH" "STATICE-USER")))\n')

        for n in nodes:
            qid, ordinal, label, kind, summary, meta_kind, stub, raw_j, raw_parts = n
            fmap = {
                "QID": lisp_str(qid),
                "ORDINAL": str(ordinal),
                "LABEL": lisp_str(label),
                "KIND": lisp_str(kind),
                "SUMMARY": lisp_str(summary),
                "META-KIND": lisp_str(meta_kind),
                "STUB-P": lisp_bool(stub),
                "CANONICAL-JSON": lisp_str(raw_j),
                "JSON-PARTS": str(raw_parts),
            }
            vals = [str(node_rids[qid])] + [fmap[a[0]] for a in node_attrs]
            out.write(f'(:RELATION-DATA "NH-NODE" NIL ({" ".join(vals)}))\n')

        for ar, a in zip(assertion_rids, assertions):
            (aid, ordinal, subj, targ, pred, status, vkind, tval, tparts, num, bval,
             sref, aids, aparts, props, pparts, raw_j, raw_parts) = a
            fmap = {
                "ID": lisp_str(aid),
                "ORDINAL": str(ordinal),
                "SUBJECT": str(node_rids[subj]),
                "TARGET": str(node_rids[targ]) if targ else "0",
                "PREDICATE": lisp_str(pred),
                "STATUS": lisp_str(status),
                "VALUE-KIND": lisp_str(vkind),
                "TEXT-VALUE": lisp_str(tval),
                "TEXT-PARTS": str(tparts),
                "INTEGER-VALUE": str(num),
                "BOOLEAN-VALUE": lisp_bool(bval),
                "SOURCE-REF": lisp_str(sref),
                "ANCHOR-IDS": lisp_str(aids),
                "ANCHOR-PARTS": str(aparts),
                "PROPERTIES": lisp_str(props),
                "PROPERTY-PARTS": str(pparts),
                "CANONICAL-JSON": lisp_str(raw_j),
                "JSON-PARTS": str(raw_parts),
            }
            vals = [str(ar)] + [fmap[x[0]] for x in ass_attrs]
            out.write(f'(:RELATION-DATA "NH-ASSERTION" NIL ({" ".join(vals)}))\n')

        for rr, r in zip(record_rids, records):
            rkey, ordinal, kind, owner, field, text, parts = r
            fmap = {
                "KEY": lisp_str(rkey),
                "ORDINAL": str(ordinal),
                "KIND": lisp_str(kind),
                "OWNER-KEY": lisp_str(owner),
                "FIELD": lisp_str(field),
                "TEXT": lisp_str(text),
                "PARTS": str(parts),
            }
            vals = [str(rr)] + [fmap[x[0]] for x in rec_attrs]
            out.write(f'(:RELATION-DATA "NH-RECORD" NIL ({" ".join(vals)}))\n')

        smap = {
            "NAME": lisp_str("snapshot"),
            "DIGEST": lisp_str(digest),
            "COMPLETED": str(completed),
        }
        svals = [str(state_rid)] + [smap[x[0]] for x in state_attrs]
        out.write(f'(:RELATION-DATA "NH-IMPORT-STATE" NIL ({" ".join(svals)}))\n')
        out.write('(:RELATION-DATA "%%$areas" NIL (("NIL" "LISP") 1))\n')


def write_synthetic_snapshot(path: Path) -> None:
    long_text = ('Long "quoted" \\ text \u2014 ' + ("abcdefghij" * 80))
    long_anchors = [f"anc-{i:04d}" for i in range(90)]
    rows = [
        {"record": "cluster", "id": "nh-test", "prefix": "nh", "layer_kind": "general", "gate_status": "draft", "description": "Test", "version": 1, "last_commit": "c1", "parent_revision": None, "created_at": "2026-12-09T00:00:00Z", "imports": []},
        {"record": "entity", "cluster": "nh-test", "qid": "nh-test#a", "slug": "a", "canonical_name": "Alpha", "type": "monster", "meta_kind": "concept", "summary": "First \u2014 monster", "aliases": ["A1"], "is_stub": False, "created_at": "2026-12-09T00:00:01Z", "created_by": "test"},
        {"record": "entity", "cluster": "nh-test", "qid": "nh-test#b", "slug": "b", "canonical_name": "Beta", "type": "intrinsic", "meta_kind": "concept", "summary": "Second", "aliases": [], "is_stub": True, "created_at": "2026-12-09T00:00:01Z", "created_by": "test"},
        {"record": "fact", "cluster": "nh-test", "id": "f-ent", "subject": "nh-test#a", "predicate": "grants", "object": {"entity": "nh-test#b"}, "status": "active", "confidence": 1.0, "source_ref": "src.c", "asserted_by": "t", "created_at": "2026-12-09T00:00:02Z", "retracted_at": None, "retraction_cause": None, "anchor_ids": long_anchors},
        {"record": "fact", "cluster": "nh-test", "id": "f-txt", "subject": "nh-test#a", "predicate": "statement", "object": {"datatype": "string", "literal": long_text}, "status": "retracted", "confidence": 1.0, "source_ref": "src.c", "asserted_by": "t", "created_at": "2026-12-09T00:00:02Z", "retracted_at": "2026-12-09T01:00:00Z", "retraction_cause": "f-txt", "anchor_ids": []},
        {"record": "fact", "cluster": "nh-test", "id": "f-int", "subject": "nh-test#a", "predicate": "ac", "object": {"datatype": "integer", "literal": -7}, "status": "active", "confidence": 1.0, "source_ref": "src.c", "asserted_by": "t", "created_at": "2026-12-09T00:00:02Z", "retracted_at": None, "retraction_cause": None, "anchor_ids": []},
        {"record": "fact", "cluster": "nh-test", "id": "f-bool", "subject": "nh-test#a", "predicate": "metallic", "object": {"datatype": "boolean", "literal": True}, "status": "active", "confidence": 1.0, "source_ref": "src.c", "asserted_by": "t", "created_at": "2026-12-09T00:00:02Z", "retracted_at": None, "retraction_cause": None, "anchor_ids": []},
        {"record": "fact", "cluster": "nh-test", "id": "f-abs", "subject": "nh-test#b", "predicate": "deals-attack", "object": {"absent": True}, "status": "active", "confidence": 1.0, "source_ref": "src.c", "asserted_by": "t", "created_at": "2026-12-09T00:00:02Z", "retracted_at": None, "retraction_cause": None, "anchor_ids": []},
        {"record": "justification", "id": "j-1", "fact_id": "f-ent", "support": "source", "rule_name": None, "detail": None, "antecedents": [], "created_at": "2026-12-09T00:00:02Z"},
    ]
    with path.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


class TestVerifyNhBulkDump(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.mod = load_checker()

    def test_synthetic_plain_and_gzip_pass(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            snap = tmp_path / "snap.jsonl"
            write_synthetic_snapshot(snap)

            for fname in ("bulk.dump", "bulk.dump.gz"):
                dump_path = tmp_path / fname
                synthesize_native_bulk_dump(snap, dump_path, reverse_attrs=True)
                report = self.mod.verify_nh_bulk_dump(snap, dump_path)
                self.assertEqual(report["status"], "PASS")
                self.assertEqual(report["verified"]["ordinals_reconstructed_exact"], 9)
                self.assertEqual(report["verified"]["subject_rids_verified"], 5)
                self.assertEqual(report["verified"]["target_rids_verified"], 1)
                self.assertEqual(report["verified"]["active_facts"], 4)
                self.assertEqual(report["verified"]["retracted_facts"], 1)
                self.assertGreater(report["dump"]["continuations_reconstructed"], 0)

    def test_mutations_detected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            snap = tmp_path / "snap.jsonl"
            dump_path = tmp_path / "bulk.dump"
            write_synthetic_snapshot(snap)
            synthesize_native_bulk_dump(snap, dump_path, reverse_attrs=True)
            base_text = dump_path.read_text(encoding="ascii")

            # 1. Corrupt target RID on entity-ref assertion (set target RID 6003 -> 0)
            bad = tmp_path / "bad-target.dump"
            bad.write_text(base_text.replace(" 6003 6002 ", " 0 6002 "), encoding="ascii")
            with self.assertRaises(ValueError):
                self.mod.verify_nh_bulk_dump(snap, bad)

            # 2. Corrupt retracted status -> active
            bad2 = tmp_path / "bad-status.dump"
            bad2.write_text(base_text.replace('"retracted" "statement"', '"active" "statement"'), encoding="ascii")
            with self.assertRaises(ValueError):
                self.mod.verify_nh_bulk_dump(snap, bad2)

            # 3. Corrupt continuation chunk content
            bad3 = tmp_path / "bad-cont.dump"
            bad3.write_text(base_text.replace("abcdefghij", "XXXXXXXXXX", 1), encoding="ascii")
            with self.assertRaises(ValueError):
                self.mod.verify_nh_bulk_dump(snap, bad3)

            # 4. Corrupt NH-IMPORT-STATE digest
            bad4 = tmp_path / "bad-digest.dump"
            snap_sha = hashlib.sha256(snap.read_bytes()).hexdigest()
            bad4.write_text(base_text.replace(snap_sha, "0" * 64), encoding="ascii")
            with self.assertRaises(ValueError):
                self.mod.verify_nh_bulk_dump(snap, bad4)

            # 5. Corrupt %%$sdinfo schema name
            bad5 = tmp_path / "bad-sdinfo.dump"
            bad5.write_text(base_text.replace('"NH-BULK-GRAPH"', '"WRONG-SCHEMA"'), encoding="ascii")
            with self.assertRaises(ValueError):
                self.mod.verify_nh_bulk_dump(snap, bad5)

    def test_real_bulk_smoke_snapshot(self) -> None:
        if not BULK_SMOKE_SNAPSHOT.exists():
            self.skipTest("bulk-smoke.jsonl not present locally")
        with tempfile.TemporaryDirectory() as tmp:
            dump_path = Path(tmp) / "bulk-smoke.dump"
            synthesize_native_bulk_dump(BULK_SMOKE_SNAPSHOT, dump_path, reverse_attrs=True)
            report = self.mod.verify_nh_bulk_dump(BULK_SMOKE_SNAPSHOT, dump_path)
            self.assertEqual(report["status"], "PASS")
            self.assertEqual(
                report["verified"]["ordinals_reconstructed_exact"],
                len(BULK_SMOKE_SNAPSHOT.read_bytes().splitlines()),
            )

    def test_real_full_32mb_snapshot_scale(self) -> None:
        if not REAL_SNAPSHOT.exists():
            self.skipTest("Pinned 32MB graph.jsonl not present locally")
        with tempfile.TemporaryDirectory() as tmp:
            dump_path = Path(tmp) / "full-bulk.dump"
            synthesize_native_bulk_dump(REAL_SNAPSHOT, dump_path, reverse_attrs=True)
            report = self.mod.verify_nh_bulk_dump(REAL_SNAPSHOT, dump_path)
            self.assertEqual(report["status"], "PASS")
            self.assertEqual(report["verified"]["ordinals_reconstructed_exact"], 75846)
            self.assertEqual(report["verified"]["subject_rids_verified"], 36201)
            self.assertEqual(report["verified"]["target_rids_verified"], 10065)
            self.assertEqual(report["verified"]["active_facts"], 36175)
            self.assertEqual(
                report["verified"]["active_by_value_kind"],
                {"absent": 968, "boolean": 5398, "entity": 10063, "integer": 6555, "text": 13191},
            )
            self.assertEqual(report["verified"]["retracted_facts"], 26)
            self.assertEqual(
                report["verified"]["retracted_by_value_kind"],
                {"absent": 2, "entity": 2, "text": 22},
            )


if __name__ == "__main__":
    unittest.main()
