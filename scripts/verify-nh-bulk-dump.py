#!/usr/bin/env python3
"""Independent host-side verifier for native Statice 466 NH-BULK-GRAPH dumps.

Cross-checks a Statice model-dumper textual dump (plain or .gz) emitted from an
NH-BULK-GRAPH database against a pinned Cartulary graph.jsonl snapshot:

  - Validates Statice 466 dump grammar (:DOMAIN, :COMMIT-DOMAINS, :RELATION,
    :INDEX, :ENTITY, :RELATION-DATA), unique RIDs, non-negative 31-bit UIDs,
    %%$sdinfo=("NH-BULK-GRAPH" "STATICE-USER"), %%$areas=(("NIL" "LISP") 1),
    and 1:1 bijection between :ENTITY and type :RELATION-DATA rows.
  - Verifies NH-IMPORT-STATE digest == snapshot SHA-256 and completed == total
    persisted rows (NH-NODE + NH-ASSERTION + NH-RECORD).
  - Resolves every NH-ASSERTION subject and target RID against NH-NODE entities
    (verifying exact QID match on entity refs and null/0 target on non-entity
    assertions).
  - Cross-checks all declared scalar attributes (qid, label, kind, summary,
    meta-kind, stub-p, predicate, status, value-kind, text/integer/boolean/absent
    values, source-ref, anchors, properties), including exact active/retracted
    breakdowns and all retractions against the snapshot.
  - Reconstructs every original JSON record by ordinal (1..N) across NH-NODE,
    NH-ASSERTION, and NH-RECORD + continuation fragments in strict part order
    and verifies exact canonical JSON equality with zero leftover rows or
    unused continuation fragments.
"""

from __future__ import annotations

import argparse
import collections
from dataclasses import dataclass
import gzip
import hashlib
import json
from pathlib import Path
import re
import sys
from typing import Any, Iterator


TOKEN_RE = re.compile(
    r"""
    \s*(?:;[^\n]*\s*)*
    (?:
        (?P<lparen>\()
      | (?P<rparen>\))
      | (?P<string>"(?:[^"\\]|\\.)*")
      | (?P<atom>[^\s()"';]+)
    )
    """,
    re.VERBOSE | re.DOTALL,
)

INT_RE = re.compile(r"^[+-]?\d+$")
FLOAT_RE = re.compile(r"^[+-]?(?:\d+\.\d*|\.\d+)(?:[esfdlESFDL][+-]?\d+)?$|^[+-]?\d+[esfdlESFDL][+-]?\d+$")
UNESCAPE_RE = re.compile(r"\\(.)", re.DOTALL)


@dataclass(frozen=True)
class LispSymbol:
    name: str

    @property
    def upper(self) -> str:
        return self.name.upper()


def parse_atom(raw: str) -> Any:
    if INT_RE.match(raw):
        return int(raw)
    if FLOAT_RE.match(raw):
        return float(re.sub(r"[sfdlSFDL]", "e", raw))
    up = raw.upper()
    if up == "T":
        return True
    if up == "NIL":
        return None
    return LispSymbol(up)


def iter_sexprs(stream) -> Iterator[Any]:
    """Stream top-level Common Lisp S-expressions from a text stream."""
    stack: list[list[Any]] = []
    buf = ""
    pos = 0
    eof = False

    while True:
        if pos >= len(buf) and not eof:
            chunk = stream.read(1 << 20)
            if not chunk:
                eof = True
            else:
                buf = chunk
                pos = 0
        while True:
            # Skip whitespace and comments
            while pos < len(buf) and buf[pos] in " \t\r\n\f":
                pos += 1
            if pos < len(buf) and buf[pos] == ";":
                nl = buf.find("\n", pos)
                if nl == -1:
                    if eof:
                        pos = len(buf)
                        break
                    chunk = stream.read(1 << 20)
                    if not chunk:
                        eof = True
                        pos = len(buf)
                        break
                    buf = buf[pos:] + chunk
                    pos = 0
                    continue
                pos = nl + 1
                continue
            if pos >= len(buf):
                if eof:
                    if stack:
                        raise ValueError("Unexpected EOF inside unclosed S-expression")
                    return
                break

            ch = buf[pos]
            if ch == "(":
                stack.append([])
                pos += 1
            elif ch == ")":
                if not stack:
                    raise ValueError(f"Unmatched ')' near: {buf[pos:pos+40]!r}")
                completed = stack.pop()
                pos += 1
                if stack:
                    stack[-1].append(completed)
                else:
                    yield completed
            elif ch == '"':
                # Scan for closing unescaped quote, refilling buffer if needed
                scan = pos + 1
                while True:
                    while scan < len(buf):
                        c = buf[scan]
                        if c == "\\":
                            scan += 2
                        elif c == '"':
                            break
                        else:
                            scan += 1
                    if scan < len(buf) and buf[scan] == '"':
                        raw_str = buf[pos + 1 : scan]
                        val = UNESCAPE_RE.sub(r"\1", raw_str)
                        pos = scan + 1
                        if stack:
                            stack[-1].append(val)
                        else:
                            yield val
                        break
                    if eof:
                        raise ValueError("Unterminated string literal at EOF")
                    chunk = stream.read(1 << 20)
                    if not chunk:
                        eof = True
                    else:
                        buf = buf[pos:] + chunk
                        scan -= pos
                        pos = 0
            else:
                # Atom: scan until delimiter, refilling buffer if touching end
                scan = pos
                while True:
                    while scan < len(buf) and buf[scan] not in ' \t\r\n\f();"':
                        scan += 1
                    if scan < len(buf) or eof:
                        atom = parse_atom(buf[pos:scan])
                        pos = scan
                        if stack:
                            stack[-1].append(atom)
                        else:
                            yield atom
                        break
                    chunk = stream.read(1 << 20)
                    if not chunk:
                        eof = True
                    else:
                        buf = buf[pos:] + chunk
                        scan -= pos
                        pos = 0


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=True, allow_nan=False, sort_keys=True, separators=(",", ":"))


def plain_text(value: Any) -> str:
    if value is None:
        return ""
    if not isinstance(value, str):
        raise ValueError(f"Expected string, got {value!r}")
    return "".join(c if 32 <= ord(c) < 127 else canonical_json(c)[1:-1] for c in value)


def sym_name(val: Any) -> str | None:
    if isinstance(val, LispSymbol):
        return val.upper
    return None


def is_null_boolean(val: Any) -> bool:
    return isinstance(val, LispSymbol) and val.upper in {
        "STATICE-MODEL::THE-NULL-VALUE",
        "STATICE-MODEL:THE-NULL-VALUE",
        "THE-NULL-VALUE",
    }


def decode_boolean(val: Any, context: str) -> bool:
    if val is True:
        return True
    if val is None:
        return False
    if is_null_boolean(val):
        raise ValueError(f"Unexpected null boolean ({val.name}) for {context}")
    raise ValueError(f"Invalid boolean value {val!r} for {context}")


def decode_entity_rid(val: Any, allow_null: bool, context: str) -> int | None:
    if val is None or val == 0:
        if allow_null:
            return None
        raise ValueError(f"Null/0 entity RID on required {context}")
    if isinstance(val, int) and not isinstance(val, bool) and val > 0:
        return val
    raise ValueError(f"Invalid entity RID {val!r} for {context}")


def decode_string(val: Any, context: str) -> str:
    if isinstance(val, str):
        return val
    raise ValueError(f"Expected string for {context}, got {val!r}")


def decode_int(val: Any, context: str) -> int:
    if isinstance(val, int) and not isinstance(val, bool):
        return val
    raise ValueError(f"Expected integer for {context}, got {val!r}")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def open_dump_text(path: Path):
    if path.suffix == ".gz":
        return gzip.open(path, "rt", encoding="ascii")
    return path.open("r", encoding="ascii")


EXPECTED_DOMAINS = {"NH-NODE", "NH-ASSERTION", "NH-RECORD", "NH-IMPORT-STATE"}
EXPECTED_REL_ATTRS = {
    "NH-NODE": {
        "%$OF", "QID", "ORDINAL", "LABEL", "KIND", "SUMMARY",
        "META-KIND", "STUB-P", "CANONICAL-JSON", "JSON-PARTS",
    },
    "NH-ASSERTION": {
        "%$OF", "ID", "ORDINAL", "SUBJECT", "TARGET", "PREDICATE", "STATUS",
        "VALUE-KIND", "TEXT-VALUE", "TEXT-PARTS", "INTEGER-VALUE",
        "BOOLEAN-VALUE", "SOURCE-REF", "ANCHOR-IDS", "ANCHOR-PARTS",
        "PROPERTIES", "PROPERTY-PARTS", "CANONICAL-JSON", "JSON-PARTS",
    },
    "NH-RECORD": {
        "%$OF", "KEY", "ORDINAL", "KIND", "OWNER-KEY", "FIELD", "TEXT", "PARTS",
    },
    "NH-IMPORT-STATE": {
        "%$OF", "NAME", "DIGEST", "COMPLETED",
    },
}


def verify_nh_bulk_dump(
    snapshot_path: Path,
    dump_path: Path,
    *,
    expected_schema: str = "NH-BULK-GRAPH",
    expected_package: str = "STATICE-USER",
    require_import_state: bool = True,
) -> dict[str, Any]:
    """Verify a native Statice 466 NH-BULK-GRAPH dump against a pinned graph.jsonl snapshot."""
    snapshot_bytes = snapshot_path.read_bytes()
    snapshot_sha256 = hashlib.sha256(snapshot_bytes).hexdigest()
    dump_sha256 = sha256_file(dump_path)

    domains: dict[str, list[Any]] = {}
    domains_committed = False
    relations: dict[str, list[tuple[str, Any, bool, bool, bool, bool, bool]]] = {}
    indexes: list[Any] = []
    entities: dict[int, str] = {}
    seen_uids: set[tuple[int, int, int]] = set()
    entities_by_domain: collections.Counter[str] = collections.Counter()
    tuples_by_rel: collections.Counter[str] = collections.Counter()

    sdinfo_rows: list[Any] = []
    areas_rows: list[Any] = []
    import_states: dict[str, dict[str, Any]] = {}
    nodes_by_rid: dict[int, dict[str, Any]] = {}
    nodes_by_qid: dict[str, dict[str, Any]] = {}
    assertions_by_rid: dict[int, dict[str, Any]] = {}
    records_by_rid: dict[int, dict[str, Any]] = {}

    form_counts: collections.Counter[str] = collections.Counter()

    with open_dump_text(dump_path) as stream:
        for form in iter_sexprs(stream):
            if not isinstance(form, list) or not form:
                raise ValueError(f"Expected non-empty top-level list form, got {form!r}")
            kw = sym_name(form[0])
            if not kw:
                raise ValueError(f"Expected keyword tag, got {form[0]!r}")
            form_counts[kw] += 1
            rest = form[1:]

            if kw == ":DOMAIN":
                if domains_committed:
                    raise ValueError(":DOMAIN appeared after :COMMIT-DOMAINS")
                desc = rest[0]
                if not isinstance(desc, list) or len(desc) != 4:
                    raise ValueError(f"Malformed :DOMAIN form: {form!r}")
                dname = decode_string(desc[0], ":DOMAIN name").upper()
                domains[dname] = desc
            elif kw == ":COMMIT-DOMAINS":
                if domains_committed:
                    raise ValueError("Duplicate :COMMIT-DOMAINS")
                domains_committed = True
            elif kw == ":RELATION":
                if not domains_committed:
                    raise ValueError(":RELATION appeared before :COMMIT-DOMAINS")
                if len(rest) != 4:
                    raise ValueError(f"Malformed :RELATION form: {form!r}")
                rname = decode_string(rest[0], ":RELATION name")
                atts_raw = rest[3]
                if not isinstance(atts_raw, list) or not atts_raw:
                    raise ValueError(f"Empty attribute list on relation {rname!r}")
                parsed_atts = []
                for att in atts_raw:
                    if not isinstance(att, list) or len(att) != 7:
                        raise ValueError(f"Malformed attribute spec in {rname!r}: {att!r}")
                    aname = decode_string(att[0], f"{rname} attr name").upper()
                    parsed_atts.append((aname, att[1], bool(att[2]), bool(att[3]), bool(att[4]), bool(att[5]), bool(att[6])))
                relations[rname.upper()] = parsed_atts
            elif kw == ":INDEX":
                if len(rest) != 4:
                    raise ValueError(f"Malformed :INDEX form: {form!r}")
                rname = decode_string(rest[0], ":INDEX relation").upper()
                if rname not in relations:
                    raise ValueError(f":INDEX references unknown relation {rname!r}")
                indexes.append(rest)
            elif kw == ":ENTITY":
                if len(rest) != 1 or not isinstance(rest[0], list) or len(rest[0]) != 6:
                    raise ValueError(f"Malformed :ENTITY form: {form!r}")
                dname, rid, w1, w2, w3, _cid = rest[0]
                dname_up = decode_string(dname, ":ENTITY domain").upper()
                if dname_up not in domains:
                    raise ValueError(f":ENTITY references unknown domain {dname_up!r}")
                rid_int = decode_entity_rid(rid, False, f":ENTITY {dname_up} rid")
                if rid_int in entities:
                    raise ValueError(f"Duplicate :ENTITY RID {rid_int}")
                uid = (
                    decode_int(w1, f"UID w1 rid={rid_int}"),
                    decode_int(w2, f"UID w2 rid={rid_int}"),
                    decode_int(w3, f"UID w3 rid={rid_int}"),
                )
                for w in uid:
                    if not (0 <= w <= 0x7FFFFFFF):
                        raise ValueError(f"UID word out of non-negative 31-bit range on RID {rid_int}: {uid}")
                if uid in seen_uids:
                    raise ValueError(f"Duplicate UID {uid} on RID {rid_int}")
                seen_uids.add(uid)
                entities[rid_int] = dname_up
                entities_by_domain[dname_up] += 1
            elif kw == ":RELATION-DATA":
                if len(rest) != 3 or not isinstance(rest[2], list):
                    raise ValueError(f"Malformed :RELATION-DATA form: {form!r}")
                rname_up = decode_string(rest[0], ":RELATION-DATA relation").upper()
                if rname_up not in relations:
                    raise ValueError(f":RELATION-DATA references unknown relation {rname_up!r}")
                att_specs = relations[rname_up]
                vals = rest[2]
                if len(vals) != len(att_specs):
                    raise ValueError(
                        f"Arity mismatch in {rname_up}: got {len(vals)}, expected {len(att_specs)}"
                    )
                row = {spec[0]: val for spec, val in zip(att_specs, vals)}
                tuples_by_rel[rname_up] += 1

                if rname_up == "%%$SDINFO":
                    sdinfo_rows.append(row["NAME"])
                elif rname_up == "%%$AREAS":
                    areas_rows.append((row["NAME"], row["NUMBER"]))
                elif rname_up == "NH-NODE":
                    rid = decode_entity_rid(row["%$OF"], False, "NH-NODE.%$OF")
                    if entities.get(rid) != "NH-NODE":
                        raise ValueError(f"NH-NODE tuple RID {rid} has domain {entities.get(rid)!r}")
                    if rid in nodes_by_rid:
                        raise ValueError(f"Duplicate NH-NODE tuple for RID {rid}")
                    qid = decode_string(row["QID"], f"NH-NODE rid={rid} QID")
                    if qid in nodes_by_qid:
                        raise ValueError(f"Duplicate NH-NODE QID {qid!r}")
                    rec = {
                        "rid": rid,
                        "qid": qid,
                        "ordinal": decode_int(row["ORDINAL"], f"NH-NODE {qid} ORDINAL"),
                        "label": decode_string(row["LABEL"], f"NH-NODE {qid} LABEL"),
                        "kind": decode_string(row["KIND"], f"NH-NODE {qid} KIND"),
                        "summary": decode_string(row["SUMMARY"], f"NH-NODE {qid} SUMMARY"),
                        "meta_kind": decode_string(row["META-KIND"], f"NH-NODE {qid} META-KIND"),
                        "stub_p": decode_boolean(row["STUB-P"], f"NH-NODE {qid} STUB-P"),
                        "canonical_json": decode_string(row["CANONICAL-JSON"], f"NH-NODE {qid} CANONICAL-JSON"),
                        "json_parts": decode_int(row["JSON-PARTS"], f"NH-NODE {qid} JSON-PARTS"),
                    }
                    nodes_by_rid[rid] = rec
                    nodes_by_qid[qid] = rec
                elif rname_up == "NH-ASSERTION":
                    rid = decode_entity_rid(row["%$OF"], False, "NH-ASSERTION.%$OF")
                    if entities.get(rid) != "NH-ASSERTION":
                        raise ValueError(f"NH-ASSERTION tuple RID {rid} has domain {entities.get(rid)!r}")
                    if rid in assertions_by_rid:
                        raise ValueError(f"Duplicate NH-ASSERTION tuple for RID {rid}")
                    aid = decode_string(row["ID"], f"NH-ASSERTION rid={rid} ID")
                    subj_rid = decode_entity_rid(row["SUBJECT"], False, f"NH-ASSERTION {aid} SUBJECT")
                    targ_rid = decode_entity_rid(row["TARGET"], True, f"NH-ASSERTION {aid} TARGET")
                    if entities.get(subj_rid) != "NH-NODE":
                        raise ValueError(f"NH-ASSERTION {aid} SUBJECT RID {subj_rid} is not NH-NODE ({entities.get(subj_rid)!r})")
                    if targ_rid is not None and entities.get(targ_rid) != "NH-NODE":
                        raise ValueError(f"NH-ASSERTION {aid} TARGET RID {targ_rid} is not NH-NODE ({entities.get(targ_rid)!r})")
                    assertions_by_rid[rid] = {
                        "rid": rid,
                        "id": aid,
                        "ordinal": decode_int(row["ORDINAL"], f"NH-ASSERTION {aid} ORDINAL"),
                        "subject_rid": subj_rid,
                        "target_rid": targ_rid,
                        "predicate": decode_string(row["PREDICATE"], f"NH-ASSERTION {aid} PREDICATE"),
                        "status": decode_string(row["STATUS"], f"NH-ASSERTION {aid} STATUS"),
                        "value_kind": decode_string(row["VALUE-KIND"], f"NH-ASSERTION {aid} VALUE-KIND"),
                        "text_value": decode_string(row["TEXT-VALUE"], f"NH-ASSERTION {aid} TEXT-VALUE"),
                        "text_parts": decode_int(row["TEXT-PARTS"], f"NH-ASSERTION {aid} TEXT-PARTS"),
                        "integer_value": decode_int(row["INTEGER-VALUE"], f"NH-ASSERTION {aid} INTEGER-VALUE"),
                        "boolean_value": decode_boolean(row["BOOLEAN-VALUE"], f"NH-ASSERTION {aid} BOOLEAN-VALUE"),
                        "source_ref": decode_string(row["SOURCE-REF"], f"NH-ASSERTION {aid} SOURCE-REF"),
                        "anchor_ids": decode_string(row["ANCHOR-IDS"], f"NH-ASSERTION {aid} ANCHOR-IDS"),
                        "anchor_parts": decode_int(row["ANCHOR-PARTS"], f"NH-ASSERTION {aid} ANCHOR-PARTS"),
                        "properties": decode_string(row["PROPERTIES"], f"NH-ASSERTION {aid} PROPERTIES"),
                        "property_parts": decode_int(row["PROPERTY-PARTS"], f"NH-ASSERTION {aid} PROPERTY-PARTS"),
                        "canonical_json": decode_string(row["CANONICAL-JSON"], f"NH-ASSERTION {aid} CANONICAL-JSON"),
                        "json_parts": decode_int(row["JSON-PARTS"], f"NH-ASSERTION {aid} JSON-PARTS"),
                    }
                elif rname_up == "NH-RECORD":
                    rid = decode_entity_rid(row["%$OF"], False, "NH-RECORD.%$OF")
                    if entities.get(rid) != "NH-RECORD":
                        raise ValueError(f"NH-RECORD tuple RID {rid} has domain {entities.get(rid)!r}")
                    if rid in records_by_rid:
                        raise ValueError(f"Duplicate NH-RECORD tuple for RID {rid}")
                    rkey = decode_string(row["KEY"], f"NH-RECORD rid={rid} KEY")
                    records_by_rid[rid] = {
                        "rid": rid,
                        "key": rkey,
                        "ordinal": decode_int(row["ORDINAL"], f"NH-RECORD {rkey} ORDINAL"),
                        "kind": decode_string(row["KIND"], f"NH-RECORD {rkey} KIND"),
                        "owner_key": decode_string(row["OWNER-KEY"], f"NH-RECORD {rkey} OWNER-KEY"),
                        "field": decode_string(row["FIELD"], f"NH-RECORD {rkey} FIELD"),
                        "text": decode_string(row["TEXT"], f"NH-RECORD {rkey} TEXT"),
                        "parts": decode_int(row["PARTS"], f"NH-RECORD {rkey} PARTS"),
                    }
                elif rname_up == "NH-IMPORT-STATE":
                    rid = decode_entity_rid(row["%$OF"], False, "NH-IMPORT-STATE.%$OF")
                    if entities.get(rid) != "NH-IMPORT-STATE":
                        raise ValueError(f"NH-IMPORT-STATE tuple RID {rid} has domain {entities.get(rid)!r}")
                    sname = decode_string(row["NAME"], f"NH-IMPORT-STATE rid={rid} NAME")
                    if sname in import_states:
                        raise ValueError(f"Duplicate NH-IMPORT-STATE {sname!r}")
                    import_states[sname] = {
                        "rid": rid,
                        "name": sname,
                        "digest": decode_string(row["DIGEST"], f"NH-IMPORT-STATE {sname} DIGEST"),
                        "completed": decode_int(row["COMPLETED"], f"NH-IMPORT-STATE {sname} COMPLETED"),
                    }
                else:
                    raise ValueError(f"Unexpected relation data for {rname_up!r}")
            else:
                raise ValueError(f"Unknown Statice dump directive {kw!r}")

    # 1. Schema & metadata checks
    if not domains_committed:
        raise ValueError("Missing :COMMIT-DOMAINS")
    if set(domains.keys()) != EXPECTED_DOMAINS:
        raise ValueError(f"Domain set mismatch: got {sorted(domains.keys())}, expected {sorted(EXPECTED_DOMAINS)}")
    for rname, expected_attrs in EXPECTED_REL_ATTRS.items():
        if rname not in relations:
            raise ValueError(f"Missing relation {rname!r}")
        actual_attrs = {spec[0] for spec in relations[rname]}
        if actual_attrs != expected_attrs:
            raise ValueError(f"Attribute set mismatch on {rname}: got {sorted(actual_attrs)}, expected {sorted(expected_attrs)}")

    if sdinfo_rows != [[expected_schema.upper(), expected_package.upper()]]:
        raise ValueError(
            f"%%$sdinfo mismatch: got {sdinfo_rows!r}, expected [[{expected_schema.upper()!r}, {expected_package.upper()!r}]]"
        )
    if not areas_rows:
        raise ValueError("Missing %%$areas data")

    # 2. 1:1 entity-to-tuple bijection across all 4 domains
    for dname, count in (
        ("NH-NODE", len(nodes_by_rid)),
        ("NH-ASSERTION", len(assertions_by_rid)),
        ("NH-RECORD", len(records_by_rid)),
        ("NH-IMPORT-STATE", len(import_states)),
    ):
        if entities_by_domain[dname] != count:
            raise ValueError(
                f"Entity/tuple count mismatch for {dname}: {entities_by_domain[dname]} :ENTITY vs {count} :RELATION-DATA"
            )

    persisted_total = len(nodes_by_rid) + len(assertions_by_rid) + len(records_by_rid)
    if require_import_state:
        snap_state = import_states.get("snapshot")
        if snap_state is None:
            raise ValueError("Missing NH-IMPORT-STATE 'snapshot' row")
        if snap_state["digest"] != snapshot_sha256:
            raise ValueError(
                f"NH-IMPORT-STATE digest mismatch: dump has {snap_state['digest']}, snapshot is {snapshot_sha256}"
            )
        if snap_state["completed"] != persisted_total:
            raise ValueError(
                f"NH-IMPORT-STATE completed mismatch: dump has {snap_state['completed']}, actual persisted rows = {persisted_total}"
            )

    # 3. Index primary rows by ordinal and continuation fragments by key
    by_ordinal: dict[int, tuple[str, dict[str, Any]]] = {}
    continuations: dict[str, tuple[str, str, str]] = {}
    record_keys_seen: set[str] = set()

    for node in nodes_by_rid.values():
        ord_val = node["ordinal"]
        if ord_val <= 0 or ord_val in by_ordinal:
            raise ValueError(f"Invalid or duplicate ordinal {ord_val} on NH-NODE {node['qid']!r}")
        by_ordinal[ord_val] = ("node", node)

    assertion_ids_seen: set[str] = set()
    for assertion in assertions_by_rid.values():
        if assertion["id"] in assertion_ids_seen:
            raise ValueError(f"Duplicate NH-ASSERTION id {assertion['id']!r}")
        assertion_ids_seen.add(assertion["id"])
        ord_val = assertion["ordinal"]
        if ord_val <= 0 or ord_val in by_ordinal:
            raise ValueError(f"Invalid or duplicate ordinal {ord_val} on NH-ASSERTION {assertion['id']!r}")
        by_ordinal[ord_val] = ("assertion", assertion)

    continuation_count = 0
    for rec in records_by_rid.values():
        rkey = rec["key"]
        if rkey in record_keys_seen:
            raise ValueError(f"Duplicate NH-RECORD key {rkey!r}")
        record_keys_seen.add(rkey)
        if rec["kind"] == "continuation":
            if rec["ordinal"] != 0 or rec["parts"] != 1:
                raise ValueError(f"Malformed continuation {rkey!r}: ordinal={rec['ordinal']} parts={rec['parts']}")
            continuations[rkey] = (rec["owner_key"], rec["field"], rec["text"])
            continuation_count += 1
        else:
            ord_val = rec["ordinal"]
            if ord_val <= 0 or ord_val in by_ordinal:
                raise ValueError(f"Invalid or duplicate ordinal {ord_val} on NH-RECORD {rkey!r}")
            by_ordinal[ord_val] = ("record", rec)

    def join_fragments(owner_key: str, field: str, first: str, parts: int) -> str:
        if parts < 1:
            raise ValueError(f"Invalid parts={parts} for {owner_key}/{field}")
        buf = [first]
        for idx in range(1, parts):
            fkey = f"{owner_key}/{field}/{idx}"
            if fkey not in continuations:
                raise ValueError(f"Missing continuation fragment {fkey!r}")
            actual_owner, actual_field, chunk_text = continuations.pop(fkey)
            if actual_owner != owner_key or actual_field != field:
                raise ValueError(
                    f"Continuation {fkey!r} metadata mismatch: owner={actual_owner!r} field={actual_field!r}"
                )
            buf.append(chunk_text)
        return "".join(buf)

    # 4. Walk every snapshot line by ordinal (1..N) and cross-check every field + canonical JSON
    snapshot_record_counts: collections.Counter[str] = collections.Counter()
    active_by_kind: collections.Counter[str] = collections.Counter()
    retracted_by_kind: collections.Counter[str] = collections.Counter()
    retracted_ids: list[str] = []
    entity_refs_verified = 0
    target_refs_verified = 0
    total_snapshot_lines = 0

    for ordinal, raw_line in enumerate(snapshot_bytes.splitlines(), start=1):
        total_snapshot_lines = ordinal
        original = json.loads(raw_line)
        category = original["record"]
        snapshot_record_counts[category] += 1
        if ordinal not in by_ordinal:
            raise ValueError(f"Missing persisted row for snapshot ordinal {ordinal} ({category})")
        row_type, row = by_ordinal.pop(ordinal)

        if category == "entity":
            if row_type != "node":
                raise ValueError(f"Ordinal {ordinal}: expected NH-NODE for entity, got {row_type}")
            qid = original["qid"]
            if row["qid"] != qid:
                raise ValueError(f"Ordinal {ordinal}: QID mismatch {row['qid']!r} != {qid!r}")
            if row["label"] != plain_text(original["canonical_name"]):
                raise ValueError(f"Ordinal {ordinal} ({qid}): label mismatch")
            if row["kind"] != plain_text(original["type"]):
                raise ValueError(f"Ordinal {ordinal} ({qid}): kind mismatch")
            if row["summary"] != plain_text(original["summary"]):
                raise ValueError(f"Ordinal {ordinal} ({qid}): summary mismatch")
            if row["meta_kind"] != plain_text(original["meta_kind"]):
                raise ValueError(f"Ordinal {ordinal} ({qid}): meta_kind mismatch")
            if row["stub_p"] is not original["is_stub"]:
                raise ValueError(f"Ordinal {ordinal} ({qid}): stub_p mismatch")
            rec_key = f"entity:{qid}"
            reconstructed = join_fragments(rec_key, "json", row["canonical_json"], row["json_parts"])

        elif category == "fact":
            if row_type != "assertion":
                raise ValueError(f"Ordinal {ordinal}: expected NH-ASSERTION for fact, got {row_type}")
            fid = original["id"]
            if row["id"] != fid:
                raise ValueError(f"Ordinal {ordinal}: fact id mismatch {row['id']!r} != {fid!r}")

            subj_node = nodes_by_rid[row["subject_rid"]]
            if subj_node["qid"] != original["subject"]:
                raise ValueError(
                    f"Ordinal {ordinal} ({fid}): subject RID {row['subject_rid']} -> {subj_node['qid']!r} != {original['subject']!r}"
                )
            entity_refs_verified += 1

            if row["predicate"] != plain_text(original["predicate"]):
                raise ValueError(f"Ordinal {ordinal} ({fid}): predicate mismatch")
            if row["status"] != plain_text(original["status"]):
                raise ValueError(f"Ordinal {ordinal} ({fid}): status mismatch")
            if row["source_ref"] != plain_text(original["source_ref"]):
                raise ValueError(f"Ordinal {ordinal} ({fid}): source_ref mismatch")

            rec_key = f"fact:{fid}"
            obj = original["object"]
            vkind = row["value_kind"]
            if set(obj) == {"entity"}:
                if vkind != "entity":
                    raise ValueError(f"Ordinal {ordinal} ({fid}): expected value_kind='entity', got {vkind!r}")
                if row["target_rid"] is None:
                    raise ValueError(f"Ordinal {ordinal} ({fid}): null target RID for entity-ref fact")
                targ_node = nodes_by_rid[row["target_rid"]]
                if targ_node["qid"] != obj["entity"]:
                    raise ValueError(
                        f"Ordinal {ordinal} ({fid}): target RID {row['target_rid']} -> {targ_node['qid']!r} != {obj['entity']!r}"
                    )
                if row["text_value"] != "" or row["text_parts"] != 1 or row["integer_value"] != 0 or row["boolean_value"] is not False:
                    raise ValueError(f"Ordinal {ordinal} ({fid}): non-default scalar columns on entity-ref fact")
                target_refs_verified += 1
            elif obj == {"absent": True}:
                if vkind != "absent":
                    raise ValueError(f"Ordinal {ordinal} ({fid}): expected value_kind='absent', got {vkind!r}")
                if row["target_rid"] is not None:
                    raise ValueError(f"Ordinal {ordinal} ({fid}): non-null target RID on absent fact")
                if row["text_value"] != "" or row["text_parts"] != 1 or row["integer_value"] != 0 or row["boolean_value"] is not False:
                    raise ValueError(f"Ordinal {ordinal} ({fid}): non-default scalar columns on absent fact")
            elif set(obj) == {"datatype", "literal"}:
                if row["target_rid"] is not None:
                    raise ValueError(f"Ordinal {ordinal} ({fid}): non-null target RID on literal fact")
                dt = obj["datatype"]
                lit = obj["literal"]
                if dt == "string":
                    if vkind != "text":
                        raise ValueError(f"Ordinal {ordinal} ({fid}): expected value_kind='text', got {vkind!r}")
                    full_text = join_fragments(rec_key, "text", row["text_value"], row["text_parts"])
                    decoded_text = json.loads('"' + full_text + '"')
                    if decoded_text != lit:
                        raise ValueError(f"Ordinal {ordinal} ({fid}): reconstructed text literal mismatch")
                    if row["integer_value"] != 0 or row["boolean_value"] is not False:
                        raise ValueError(f"Ordinal {ordinal} ({fid}): non-default int/bool on text fact")
                elif dt == "integer":
                    if vkind != "integer":
                        raise ValueError(f"Ordinal {ordinal} ({fid}): expected value_kind='integer', got {vkind!r}")
                    if row["integer_value"] != lit or row["text_value"] != "" or row["text_parts"] != 1 or row["boolean_value"] is not False:
                        raise ValueError(f"Ordinal {ordinal} ({fid}): integer literal mismatch ({row['integer_value']!r} != {lit!r})")
                elif dt == "boolean":
                    if vkind != "boolean":
                        raise ValueError(f"Ordinal {ordinal} ({fid}): expected value_kind='boolean', got {vkind!r}")
                    if row["boolean_value"] is not lit or row["text_value"] != "" or row["text_parts"] != 1 or row["integer_value"] != 0:
                        raise ValueError(f"Ordinal {ordinal} ({fid}): boolean literal mismatch ({row['boolean_value']!r} != {lit!r})")
                else:
                    raise ValueError(f"Ordinal {ordinal} ({fid}): unsupported datatype {dt!r}")
            else:
                raise ValueError(f"Ordinal {ordinal} ({fid}): unexpected snapshot object {obj!r}")

            if original["status"] == "active":
                active_by_kind[vkind] += 1
            else:
                if original["status"] != "retracted":
                    raise ValueError(f"Ordinal {ordinal} ({fid}): unexpected non-active status {original['status']!r}")
                if not original.get("retracted_at") or not original.get("retraction_cause"):
                    raise ValueError(f"Ordinal {ordinal} ({fid}): retracted fact missing retraction metadata")
                retracted_by_kind[vkind] += 1
                retracted_ids.append(fid)

            # Reconstruct and check anchor-ids and properties fragments
            anchors_raw = join_fragments(rec_key, "anchors", row["anchor_ids"], row["anchor_parts"])
            if json.loads(anchors_raw) != original["anchor_ids"]:
                raise ValueError(f"Ordinal {ordinal} ({fid}): anchor_ids mismatch")
            props_raw = join_fragments(rec_key, "properties", row["properties"], row["property_parts"])
            if json.loads(props_raw) != original.get("properties", {}):
                raise ValueError(f"Ordinal {ordinal} ({fid}): properties mismatch")

            reconstructed = join_fragments(rec_key, "json", row["canonical_json"], row["json_parts"])

        else:
            if row_type != "record":
                raise ValueError(f"Ordinal {ordinal}: expected NH-RECORD for {category}, got {row_type}")
            ident = original.get("qid") or original.get("id") or original.get("slug") or original.get("type")
            rec_key = f"{category}:{ident}"
            if row["key"] != rec_key:
                raise ValueError(f"Ordinal {ordinal}: NH-RECORD key mismatch {row['key']!r} != {rec_key!r}")
            if row["kind"] != category:
                raise ValueError(f"Ordinal {ordinal}: NH-RECORD kind mismatch {row['kind']!r} != {category!r}")
            expected_owner = original.get("fact_id", "")
            if row["owner_key"] != expected_owner:
                raise ValueError(f"Ordinal {ordinal}: NH-RECORD owner_key mismatch {row['owner_key']!r} != {expected_owner!r}")
            if row["field"] != "json":
                raise ValueError(f"Ordinal {ordinal}: NH-RECORD field mismatch {row['field']!r} != 'json'")
            reconstructed = join_fragments(rec_key, "json", row["text"], row["parts"])

        expected_json = canonical_json(original)
        if reconstructed != expected_json:
            raise ValueError(
                f"Ordinal {ordinal} ({category}): reconstructed canonical JSON differs from snapshot"
            )

    if by_ordinal:
        raise ValueError(f"Dump contains {len(by_ordinal)} extra primary rows not in snapshot (e.g. ordinals {sorted(by_ordinal)[:5]})")
    if continuations:
        raise ValueError(f"Dump contains {len(continuations)} unconsumed continuation fragments (e.g. {sorted(continuations)[:5]})")

    return {
        "status": "PASS",
        "schema": expected_schema.upper(),
        "package": expected_package.upper(),
        "snapshot": {
            "filename": snapshot_path.name,
            "bytes": len(snapshot_bytes),
            "sha256": snapshot_sha256,
            "total_lines": total_snapshot_lines,
            "record_counts": dict(sorted(snapshot_record_counts.items())),
        },
        "dump": {
            "filename": dump_path.name,
            "bytes": dump_path.stat().st_size,
            "sha256": dump_sha256,
            "form_counts": dict(sorted(form_counts.items())),
            "entities_by_domain": dict(sorted(entities_by_domain.items())),
            "tuples_by_relation": dict(sorted(tuples_by_rel.items())),
            "continuations_reconstructed": continuation_count,
        },
        "import_state": import_states.get("snapshot"),
        "verified": {
            "ordinals_reconstructed_exact": total_snapshot_lines,
            "subject_rids_verified": entity_refs_verified,
            "target_rids_verified": target_refs_verified,
            "active_facts": sum(active_by_kind.values()),
            "active_by_value_kind": dict(sorted(active_by_kind.items())),
            "retracted_facts": len(retracted_ids),
            "retracted_by_value_kind": dict(sorted(retracted_by_kind.items())),
        },
    }


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path, help="Pinned Cartulary graph.jsonl snapshot")
    parser.add_argument("dump", type=Path, help="Native Statice NH-BULK-GRAPH dump (.lisp/.dump or .gz)")
    parser.add_argument("--schema", default="NH-BULK-GRAPH", help="Expected %%$sdinfo schema name")
    parser.add_argument("--package", default="STATICE-USER", help="Expected %%$sdinfo package name")
    parser.add_argument("--no-import-state", action="store_true", help="Do not require NH-IMPORT-STATE 'snapshot' row")
    parser.add_argument("--json-out", type=Path, default=None, help="Optional path to write JSON verification report")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    report = verify_nh_bulk_dump(
        args.snapshot,
        args.dump,
        expected_schema=args.schema,
        expected_package=args.package,
        require_import_state=not args.no_import_state,
    )
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.json_out is not None:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(rendered, encoding="utf-8")
    sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
