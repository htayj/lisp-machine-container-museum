#!/usr/bin/env python3
"""Export a Cartulary graph.jsonl snapshot to Statice-native Open Genera artifacts.

Generates:
  1. A self-contained Open Genera Statice 466 Lisp schema file
     (define-schema + define-entity-type + print-object + batched native dump
     loader + database verification helper; Statice 460 untested).
  2. A native Statice textual dump file conformant with released Statice 466
     statice-model:dump-database / statice-model:restore-database
     (:DOMAIN, :COMMIT-DOMAINS, :RELATION, :INDEX, :ENTITY, :RELATION-DATA),
     including %%$sdinfo and %%$areas functional-database metadata relations.
  3. Optional simple ASCII batch rows (("entity" ...) / ("fact" ...)) in
     <=N-row top-level forms for focused or full-corpus compatibility loaders.
  4. A machine-readable manifest.json with exact counts, optional-history
     accounting, character-normalization counts, and SHA-256 digests.
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import math
from pathlib import Path
import sys
from typing import Any


# Canonical schema specification: single source of truth shared between the
# emitted Lisp define-schema/define-entity-type forms and the emitted Statice
# native :DOMAIN / :RELATION / :INDEX / :ENTITY / :RELATION-DATA dump records.
#
# Each attribute tuple:
#   (slot_name, type_spec, options_dict)
# where type_spec is either a primitive ("STRING", "INTEGER", "BOOLEAN",
# "SINGLE-FLOAT", "SYMBOL"), an entity type name (e.g. "NH-ENTITY"), or
# ("SET-OF", elem_type_spec).
PRIMITIVE_DUMP_TYPES = {
    "STRING": "STRING",
    "INTEGER": "LISP:INTEGER",
    "BOOLEAN": "SCL:BOOLEAN",
    "SINGLE-FLOAT": "LISP:SINGLE-FLOAT",
    "DOUBLE-FLOAT": "LISP:DOUBLE-FLOAT",
    "SYMBOL": "SYMBOL",
}

ENTITY_TYPE_SPECS: list[dict[str, Any]] = [
    {
        "name": "NH-CLUSTER",
        "parents": [],
        "doc": "Cartulary cluster metadata record.",
        "attrs": [
            ("CLUSTER-ID", "STRING", {"unique": True, "no_nulls": True, "cached": True, "inverse_exact": "NH-CLUSTER-NAMED", "inverse_index_exact": True}),
            ("PREFIX", "STRING", {"no_nulls": True}),
            ("LAYER-KIND", "STRING", {"no_nulls": True}),
            ("GATE-STATUS", "STRING", {"no_nulls": True}),
            ("DESCRIPTION", "STRING", {}),
            ("VERSION", "INTEGER", {"no_nulls": True}),
            ("LAST-COMMIT", "STRING", {}),
            ("PARENT-REVISION", "STRING", {}),
            ("CREATED-AT", "STRING", {"no_nulls": True}),
            ("IMPORTS", ("SET-OF", "STRING"), {}),
        ],
    },
    {
        "name": "NH-SCHEMA-CARD",
        "parents": [],
        "doc": "Cartulary schema-card type definition and hierarchy.",
        "attrs": [
            ("TYPE-SLUG", "STRING", {"unique": True, "no_nulls": True, "cached": True, "inverse_exact": "NH-SCHEMA-CARD-NAMED", "inverse_index_exact": True}),
            ("CLUSTER", "NH-CLUSTER", {"no_nulls": True, "inverse": "NH-CLUSTER-SCHEMA-CARDS", "inverse_index": True}),
            ("META-KIND", "STRING", {"no_nulls": True, "inverse_index": True}),
            ("PARENT-CARD", "NH-SCHEMA-CARD", {"inverse": "NH-SCHEMA-CARD-CHILDREN", "inverse_index": True}),
            ("UPDATED-AT", "STRING", {"no_nulls": True}),
            ("EXPECTED-PREDICATES", ("SET-OF", "STRING"), {"index": True}),
        ],
    },
    {
        "name": "NH-PREDICATE-DEF",
        "parents": [],
        "doc": "Cartulary predicate definition, covering both declared predicate-defs and undeclared used predicates.",
        "attrs": [
            ("SLUG", "STRING", {"unique": True, "no_nulls": True, "cached": True, "inverse_exact": "NH-PREDICATE-NAMED", "inverse_index_exact": True}),
            ("CLUSTER", "NH-CLUSTER", {"no_nulls": True, "inverse": "NH-CLUSTER-PREDICATES", "inverse_index": True}),
            ("DECLARED-P", "BOOLEAN", {"no_nulls": True}),
            ("VALUE-KIND", "STRING", {}),
            ("CARDINALITY", "STRING", {}),
            ("DESCRIPTION", "STRING", {}),
            ("INVERSE-SLUG", "STRING", {}),
        ],
    },
    {
        "name": "NH-SOURCE-ANCHOR",
        "parents": [],
        "doc": "Cartulary source-anchor provenance target.",
        "attrs": [
            ("ANCHOR-ID", "STRING", {"unique": True, "no_nulls": True, "inverse_exact": "NH-ANCHOR-BY-ID", "inverse_index_exact": True}),
            ("ANCHOR-KEY", "STRING", {"unique": True, "no_nulls": True, "cached": True, "inverse_exact": "NH-ANCHOR-NAMED", "inverse_index_exact": True}),
            ("CLUSTER", "NH-CLUSTER", {"no_nulls": True}),
            ("KIND", "STRING", {"no_nulls": True, "inverse_index": True}),
            ("LOCATOR", "STRING", {"no_nulls": True}),
            ("TITLE", "STRING", {"no_nulls": True}),
            ("COVERAGE-STATUS", "STRING", {"no_nulls": True, "inverse_index": True}),
            ("SCOPE-RATIONALE", "STRING", {}),
        ],
    },
    {
        "name": "NH-ANCHOR-BATCH",
        "parents": [],
        "doc": "Deduplicated anchor set shared across facts from one source-cataloging batch.",
        "attrs": [
            ("BATCH-KEY", "STRING", {"unique": True, "no_nulls": True, "cached": True, "inverse_exact": "NH-ANCHOR-BATCH-NAMED", "inverse_index_exact": True}),
            ("ANCHOR-COUNT", "INTEGER", {"no_nulls": True}),
            ("ANCHORS", ("SET-OF", "NH-SOURCE-ANCHOR"), {"index": True, "inverse": "NH-ANCHOR-BATCHES", "inverse_index": True}),
        ],
    },
    {
        "name": "NH-ENTITY",
        "parents": [],
        "doc": "Domain entity in the Cartulary ontology with aliases, schema-card link, and non-unique canonical name.",
        "attrs": [
            ("QID", "STRING", {"unique": True, "no_nulls": True, "cached": True, "inverse_exact": "NH-ENTITY-BY-QID", "inverse_index_exact": True}),
            ("SLUG", "STRING", {"unique": True, "no_nulls": True, "inverse_exact": "NH-ENTITY-BY-SLUG", "inverse_index_exact": True}),
            ("CLUSTER", "NH-CLUSTER", {"no_nulls": True}),
            ("CANONICAL-NAME", "STRING", {"no_nulls": True, "cached": True, "inverse": "NH-ENTITIES-NAMED", "inverse_index": True}),
            ("ENTITY-TYPE", "STRING", {"no_nulls": True, "cached": True, "inverse_index": True}),
            ("SCHEMA-CARD", "NH-SCHEMA-CARD", {"no_nulls": True, "inverse": "NH-SCHEMA-CARD-ENTITIES", "inverse_index": True}),
            ("META-KIND", "STRING", {"no_nulls": True, "inverse_index": True}),
            ("SUMMARY", "STRING", {"no_nulls": True}),
            ("ALIASES", ("SET-OF", "STRING"), {"index": True}),
            ("IS-STUB", "BOOLEAN", {"no_nulls": True}),
            ("CREATED-AT", "STRING", {"no_nulls": True}),
            ("CREATED-BY", "STRING", {"no_nulls": True}),
        ],
    },
    {
        "name": "NH-FACT",
        "parents": [],
        "doc": "Ontology fact with real entity references, native typed literals, explicit absence flag, provenance, retraction history, and optional inline justification.",
        "attrs": [
            ("FACT-ID", "STRING", {"unique": True, "no_nulls": True, "inverse_exact": "NH-FACT-BY-ID", "inverse_index_exact": True}),
            ("CLUSTER", "NH-CLUSTER", {"no_nulls": True}),
            ("SUBJECT", "NH-ENTITY", {"no_nulls": True, "inverse": "NH-ENTITY-FACTS", "inverse_index": True}),
            ("PREDICATE", "STRING", {"no_nulls": True, "cached": True}),
            ("PREDICATE-DEF", "NH-PREDICATE-DEF", {"no_nulls": True, "inverse": "NH-PREDICATE-FACTS", "inverse_index": True}),
            ("OBJECT-KIND", "STRING", {"no_nulls": True, "cached": True}),
            ("OBJECT-ENTITY", "NH-ENTITY", {"inverse": "NH-ENTITY-INCOMING-FACTS", "inverse_index": True}),
            ("OBJECT-STRING", "STRING", {}),
            ("OBJECT-INTEGER", "INTEGER", {}),
            ("OBJECT-BOOLEAN", "BOOLEAN", {}),
            ("OBJECT-ABSENT", "BOOLEAN", {"no_nulls": True}),
            ("OBJECT-DATATYPE", "STRING", {}),
            ("OBJECT-DISPLAY", "STRING", {"no_nulls": True, "cached": True}),
            ("STATUS", "STRING", {"no_nulls": True}),
            ("CONFIDENCE", "SINGLE-FLOAT", {"no_nulls": True}),
            ("SOURCE-REF", "STRING", {"no_nulls": True}),
            ("ASSERTED-BY", "STRING", {"no_nulls": True}),
            ("CREATED-AT", "STRING", {"no_nulls": True}),
            ("RETRACTED-AT", "STRING", {}),
            ("RETRACTION-CAUSE", "STRING", {}),
            ("ANCHOR-BATCH", "NH-ANCHOR-BATCH", {"inverse": "NH-ANCHOR-BATCH-FACTS", "inverse_index": True}),
            ("JUSTIFICATION-ID", "STRING", {}),
            ("JUSTIFICATION-SUPPORT", "STRING", {}),
        ],
    },
    {
        "name": "NH-JUSTIFICATION",
        "parents": [],
        "doc": "Full JTMS justification entity used when justifications are materialized as entities or carry antecedents/rules/details.",
        "attrs": [
            ("JUSTIFICATION-ID", "STRING", {"unique": True, "no_nulls": True, "inverse_exact": "NH-JUSTIFICATION-BY-ID", "inverse_index_exact": True}),
            ("FACT", "NH-FACT", {"no_nulls": True, "inverse": "NH-FACT-JUSTIFICATIONS", "inverse_index": True}),
            ("SUPPORT", "STRING", {"no_nulls": True}),
            ("RULE-NAME", "STRING", {}),
            ("DETAIL", "STRING", {}),
            ("CREATED-AT", "STRING", {"no_nulls": True}),
            ("ANTECEDENTS", ("SET-OF", "NH-FACT"), {"index": True}),
        ],
    },
]

ENTITY_TYPE_NAMES = {spec["name"] for spec in ENTITY_TYPE_SPECS}


class AsciiNormalizer:
    """Deterministic UTF-8 -> printable 7-bit ASCII normalizer with accounting."""

    REPLACEMENTS = {
        "\u2014": "--",   # em dash
        "\u2013": "-",    # en dash
        "\u2018": "'",    # left single quote
        "\u2019": "'",    # right single quote
        "\u201c": '"',    # left double quote
        "\u201d": '"',    # right double quote
        "\u2026": "...",  # ellipsis
        "\u00a0": " ",    # non-breaking space
        "\u00d7": "x",    # multiplication sign
        "\u2264": "<=",   # less-than or equal
        "\u2265": ">=",   # greater-than or equal
        "\u2192": "->",   # right arrow
        "\u00b1": "+/-",  # plus-minus
        "\r": " ",
        "\n": " ",
        "\t": " ",
    }

    def __init__(self) -> None:
        self.char_counts: collections.Counter[str] = collections.Counter()
        self.records_touched: int = 0

    def normalize(self, text: str | None) -> str | None:
        if text is None:
            return None
        if text.isascii() and all(32 <= ord(ch) <= 126 for ch in text):
            return text
        out: list[str] = []
        changed = False
        for ch in text:
            code = ord(ch)
            if 32 <= code <= 126:
                out.append(ch)
            elif ch in self.REPLACEMENTS:
                key = f"U+{code:04X}->{self.REPLACEMENTS[ch]}"
                self.char_counts[key] += 1
                out.append(self.REPLACEMENTS[ch])
                changed = True
            else:
                esc = f"\\u{code:04X}"
                key = f"U+{code:04X}->{esc}"
                self.char_counts[key] += 1
                out.append(esc)
                changed = True
        if changed:
            self.records_touched += 1
        result = "".join(out)
        assert result.isascii() and all(32 <= ord(c) <= 126 for c in result)
        return result


def lisp_string(text: str) -> str:
    """Format a strictly ASCII Python string as a Common Lisp double-quoted literal."""
    assert text.isascii(), f"Non-ASCII string reached lisp_string: {text!r}"
    escaped = text.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def lisp_single_float(val: float) -> str:
    """Format a finite float as a Common Lisp single-float literal."""
    if not math.isfinite(val):
        raise ValueError(f"Non-finite float not supported: {val!r}")
    s = repr(float(val))
    if "e" in s or "E" in s:
        s = s.replace("e", "f").replace("E", "f")
    else:
        if "." not in s:
            s += ".0"
        s += "f0"
    return s


def lisp_value(val: Any, attr_type: str) -> str:
    """Format a value according to Statice 466 model-dumper / datatypes.lisp conventions."""
    if attr_type in ENTITY_TYPE_NAMES:
        if val is None or val == 0:
            return "0"
        assert isinstance(val, int) and val > 0
        return str(val)
    if attr_type == "BOOLEAN":
        if val is None:
            return "STATICE-MODEL::THE-NULL-VALUE"
        assert isinstance(val, bool)
        return "T" if val else "NIL"
    if attr_type == "STRING":
        if val is None:
            return "NIL"
        assert isinstance(val, str)
        return lisp_string(val)
    if attr_type == "INTEGER":
        if val is None:
            return "NIL"
        assert isinstance(val, int) and not isinstance(val, bool)
        return str(val)
    if attr_type == "SINGLE-FLOAT":
        if val is None:
            return "NIL"
        return lisp_single_float(float(val))
    if attr_type == "SYMBOL":
        if val is None:
            return "NIL"
        assert isinstance(val, tuple) and len(val) == 2
        return f"({lisp_string(val[0])} {lisp_string(val[1])})"
    raise ValueError(f"Unsupported attribute type: {attr_type!r}")


def deterministic_uid(namespace_key: str) -> tuple[int, int, int]:
    """Derive 3 deterministic positive 31-bit Statice UID words (matching VLM non-negative UID rule)."""
    digest = hashlib.sha256(namespace_key.encode("utf-8")).digest()
    w1 = (int.from_bytes(digest[0:4], "big") & 0x7FFFFFFF) or 1
    w2 = (int.from_bytes(digest[4:8], "big") & 0x7FFFFFFF) or 1
    w3 = (int.from_bytes(digest[8:12], "big") & 0x7FFFFFFF) or 1
    return (w1, w2, w3)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def load_graph_jsonl(path: Path) -> dict[str, list[dict[str, Any]]]:
    records: dict[str, list[dict[str, Any]]] = collections.defaultdict(list)
    with path.open("r", encoding="utf-8") as f:
        for lineno, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            rec = obj.get("record")
            if not rec:
                raise ValueError(f"{path}:{lineno}: missing 'record' field")
            records[rec].append(obj)
    return records


def select_subset(
    records: dict[str, list[dict[str, Any]]],
    max_entities: int,
    seed_qids: list[str] | None = None,
) -> dict[str, list[dict[str, Any]]]:
    """Select a referentially closed representative subset of entities and their facts/metadata."""
    all_entities = sorted(records["entity"], key=lambda e: e["qid"])
    by_qid = {e["qid"]: e for e in all_entities}
    chosen: list[dict[str, Any]] = []
    chosen_qids: set[str] = set()

    if seed_qids:
        for qid in seed_qids:
            if qid in by_qid and qid not in chosen_qids:
                chosen.append(by_qid[qid])
                chosen_qids.add(qid)

    # Round-robin across entity types so representative subsets cover every
    # type and include duplicate canonical_name pairs, retracted facts, etc.
    by_type: dict[str, list[dict[str, Any]]] = collections.defaultdict(list)
    for e in all_entities:
        by_type[e["type"]].append(e)
    type_names = sorted(by_type.keys())
    idx = 0
    while len(chosen) < max_entities:
        progressed = False
        for tname in type_names:
            bucket = by_type[tname]
            if idx < len(bucket):
                ent = bucket[idx]
                if ent["qid"] not in chosen_qids:
                    chosen.append(ent)
                    chosen_qids.add(ent["qid"])
                    if len(chosen) >= max_entities:
                        break
                progressed = True
        if not progressed:
            break
        idx += 1

    # Keep facts whose subject is chosen and (if entity-ref) whose target is also chosen.
    kept_facts = []
    for f in records["fact"]:
        if f["subject"] not in chosen_qids:
            continue
        obj = f["object"]
        if "entity" in obj and obj["entity"] not in chosen_qids:
            continue
        kept_facts.append(f)

    kept_fact_ids = {f["id"] for f in kept_facts}
    kept_justs = [j for j in records.get("justification", []) if j["fact_id"] in kept_fact_ids]

    kept_anchor_ids: set[str] = set()
    for f in kept_facts:
        kept_anchor_ids.update(f.get("anchor_ids") or [])
    kept_anchors = [a for a in records.get("source-anchor", []) if a["id"] in kept_anchor_ids]
    # Also retain up to 2 out-of-scope anchors if present so coverage_status variety is preserved.
    if len(kept_anchors) == len(kept_anchor_ids):
        for a in sorted(records.get("source-anchor", []), key=lambda x: x["anchor_key"]):
            if a["coverage_status"] != "cataloged" and a["id"] not in kept_anchor_ids:
                kept_anchors.append(a)
                kept_anchor_ids.add(a["id"])
                if sum(1 for x in kept_anchors if x["coverage_status"] != "cataloged") >= 2:
                    break

    return {
        "cluster": list(records["cluster"]),
        "schema-card": list(records["schema-card"]),
        "predicate-def": list(records.get("predicate-def", [])),
        "source-anchor": kept_anchors,
        "entity": chosen,
        "fact": kept_facts,
        "justification": kept_justs,
    }


def render_schema_lisp(package_name: str, schema_name: str) -> str:
    """Emit self-contained Open Genera Statice 466 Lisp schema + batched native loader + verifier."""
    pkg = package_name.upper()
    sch = schema_name.upper()
    type_names_str = " ".join(spec["name"].lower() for spec in ENTITY_TYPE_SPECS)

    lines: list[str] = [
        ";;; -*- Mode: LISP; Syntax: Common-lisp; Package: USER; Base: 10; Lowercase: Yes -*-",
        ";;; Auto-generated Statice-native schema, batched native dump loader, and verifier",
        f";;; Package: {pkg}   Schema: {sch}",
        ";;; Target: Open Genera 8.5 (Statice 466); Statice 460 untested.",
        "",
        "(eval-when (compile load eval)",
        f'  (unless (find-package "{pkg}")',
        f'    (make-package "{pkg}" :use \'("FUTURE-COMMON-LISP" "STATICE")))',
        f'  (import \'scl:boolean "{pkg}"))',
        "",
        f'(in-package "{pkg}")',
        "",
        f"(define-schema {sch.lower()} ({type_names_str}))",
        "",
    ]

    for spec in ENTITY_TYPE_SPECS:
        tname = spec["name"].lower()
        parents = " ".join(p.lower() for p in spec["parents"])
        lines.append(f"(define-entity-type {tname} ({parents})")
        lines.append("  (")
        for slot_name, type_spec, opts in spec["attrs"]:
            if isinstance(type_spec, tuple) and type_spec[0] == "SET-OF":
                t_str = f"(set-of {type_spec[1].lower()})"
            else:
                t_str = type_spec.lower()
            opt_parts: list[str] = []
            if opts.get("unique"):
                opt_parts.append(":unique t")
            if opts.get("no_nulls"):
                opt_parts.append(":no-nulls t")
            if opts.get("cached"):
                opt_parts.append(":cached t")
            if opts.get("index"):
                opt_parts.append(":index t")
            if opts.get("inverse"):
                opt_parts.append(f":inverse {opts['inverse'].lower()}")
            if opts.get("inverse_exact"):
                opt_parts.append(f":inverse-exact {opts['inverse_exact'].lower()}")
            if opts.get("inverse_index"):
                opt_parts.append(":inverse-index t")
            if opts.get("inverse_index_exact"):
                opt_parts.append(":inverse-index-exact t")
            suffix = (" " + " ".join(opt_parts)) if opt_parts else ""
            lines.append(f"   ({slot_name.lower()} {t_str}{suffix})")
        lines.append("  )")
        lines.append(f'  (:documentation {lisp_string(spec["doc"])}))')
        lines.append("")

    # Browser-friendly print-object methods guarded against outside-transaction printing.
    lines.extend([
        ";;; Human-readable print-object methods for Statice Browser and Listener display.",
        "(defmethod print-object ((obj nh-cluster) stream)",
        "  (if *print-escape*",
        "      (sys:printing-random-object (obj stream :typep)",
        "        (princ (or (ignore-errors (nh-cluster-cluster-id obj)) \"?\") stream))",
        "      (princ (or (ignore-errors (nh-cluster-cluster-id obj)) \"<nh-cluster>\") stream)))",
        "",
        "(defmethod print-object ((obj nh-schema-card) stream)",
        "  (if *print-escape*",
        "      (sys:printing-random-object (obj stream :typep)",
        "        (princ (or (ignore-errors (nh-schema-card-type-slug obj)) \"?\") stream))",
        "      (princ (or (ignore-errors (nh-schema-card-type-slug obj)) \"<nh-schema-card>\") stream)))",
        "",
        "(defmethod print-object ((obj nh-predicate-def) stream)",
        "  (if *print-escape*",
        "      (sys:printing-random-object (obj stream :typep)",
        "        (princ (or (ignore-errors (nh-predicate-def-slug obj)) \"?\") stream))",
        "      (princ (or (ignore-errors (nh-predicate-def-slug obj)) \"<nh-predicate-def>\") stream)))",
        "",
        "(defmethod print-object ((obj nh-source-anchor) stream)",
        "  (if *print-escape*",
        "      (sys:printing-random-object (obj stream :typep)",
        "        (princ (or (ignore-errors (nh-source-anchor-anchor-key obj)) \"?\") stream))",
        "      (princ (or (ignore-errors (nh-source-anchor-anchor-key obj)) \"<nh-source-anchor>\") stream)))",
        "",
        "(defmethod print-object ((obj nh-anchor-batch) stream)",
        "  (if *print-escape*",
        "      (sys:printing-random-object (obj stream :typep)",
        "        (princ (or (ignore-errors (nh-anchor-batch-batch-key obj)) \"?\") stream))",
        "      (princ (or (ignore-errors (nh-anchor-batch-batch-key obj)) \"<nh-anchor-batch>\") stream)))",
        "",
        "(defmethod print-object ((obj nh-entity) stream)",
        "  (if *print-escape*",
        "      (sys:printing-random-object (obj stream :typep)",
        "        (princ (or (ignore-errors (nh-entity-qid obj)) \"?\") stream))",
        "      (let ((name (ignore-errors (nh-entity-canonical-name obj)))",
        "            (etype (ignore-errors (nh-entity-entity-type obj))))",
        "        (if (and name etype)",
        "            (format stream \"~A (~A)\" name etype)",
        "            (princ (or name (ignore-errors (nh-entity-qid obj)) \"<nh-entity>\") stream)))))",
        "",
        "(defmethod print-object ((obj nh-fact) stream)",
        "  (if *print-escape*",
        "      (sys:printing-random-object (obj stream :typep)",
        "        (princ (or (ignore-errors (nh-fact-predicate obj)) \"?\") stream))",
        "      (let ((pred (ignore-errors (nh-fact-predicate obj)))",
        "            (disp (ignore-errors (nh-fact-object-display obj))))",
        "        (if (and pred disp)",
        "            (format stream \"~A -> ~A\" pred disp)",
        "            (princ (or pred \"<nh-fact>\") stream)))))",
        "",
        ";;; Batched native Statice dump loader.",
        ";;; Reads the exact same textual format as STATICE-MODEL:RESTORE-DATABASE",
        ";;; (:DOMAIN, :COMMIT-DOMAINS, :RELATION, :INDEX, :ENTITY, :RELATION-DATA),",
        ";;; batching :ENTITY and :RELATION-DATA forms in chunks of BATCH-SIZE per",
        ";;; transaction so full-corpus imports commit in hundreds instead of ~85,000",
        ";;; DBFS transactions. The resulting DB is bit-compatible with stock Statice",
        ";;; tools, Statice Browser, and stock STATICE-MODEL:DUMP-DATABASE / RESTORE-DATABASE.",
        "(defun load-native-dump-batched (portal dump-file",
        "                                 &key data-only (if-exists :error)",
        "                                      (batch-size 250) (progress-every 2000))",
        "  (let ((domain-count 0)",
        "        (relation-count 0)",
        "        (index-count 0)",
        "        (entity-count 0)",
        "        (tuple-count 0)",
        "        (tx-count 0))",
        "    (statice-model:with-database (db portal",
        "                                     :create-p (not data-only)",
        "                                     :if-exists if-exists",
        "                                     :flavor 'statice::functional-database)",
        "      (when db",
        "      (with-open-file (stream dump-file :direction :input :if-does-not-exist :error)",
        "        (scl:with-standard-io-environment",
        "          (let ((non-committed-domains nil)",
        "                (committed-domains nil)",
        "                (cached-relations (make-hash-table :test #'equalp))",
        "                (cached-entities (make-hash-table))",
        "                (cached-att-values (make-hash-table :test #'equalp))",
        "                (cluster-table (make-hash-table))",
        "                (pending-entities nil)",
        "                (pending-tuples nil))",
        "            (labels ((flush-entities ()",
        "                       (when pending-entities",
        "                         (let ((batch (nreverse pending-entities)))",
        "                           (setq pending-entities nil)",
        "                           (statice-model:with-transaction ()",
        "                             (incf tx-count)",
        "                             (dolist (desc batch)",
        "                               (let* ((domain (cdr (assoc (first desc) committed-domains",
        "                                                          :test #'string-equal)))",
        "                                      (rid (second desc))",
        "                                      (uid-1 (third desc))",
        "                                      (uid-2 (fourth desc))",
        "                                      (uid-3 (fifth desc))",
        "                                      (cid (sixth desc))",
        "                                      (cluster (when cid (or (gethash cid cluster-table) t)))",
        "                                      (eh (statice-model::recreate-entity",
        "                                           domain uid-1 uid-2 uid-3 :cluster cluster)))",
        "                                 (when (eq cluster t)",
        "                                   (setf (gethash cid cluster-table) eh))",
        "                                 (setf (gethash rid cached-entities) eh)",
        "                                 (incf entity-count)))))",
        "                         (when (and progress-every (plusp progress-every)",
        "                                    (zerop (mod entity-count progress-every)))",
        "                           (format t \"~&[nh-graph] entities=~D tx=~D~%\" entity-count tx-count))))",
        "                     (flush-tuples ()",
        "                       (when pending-tuples",
        "                         (let ((batch (nreverse pending-tuples)))",
        "                           (setq pending-tuples nil)",
        "                           (statice-model:with-transaction ()",
        "                             (incf tx-count)",
        "                             (dolist (item batch)",
        "                               (let* ((relation-name (first item))",
        "                                      (cid (second item))",
        "                                      (cluster (when cid (or (gethash cid cluster-table) t)))",
        "                                      (new-att-values (third item))",
        "                                      (relation-and-atts (gethash relation-name cached-relations))",
        "                                      (relation-handle (first relation-and-atts))",
        "                                      (att-value-list (gethash relation-name cached-att-values))",
        "                                      (null-value-attributes nil))",
        "                                 (unless att-value-list",
        "                                   (let ((new-list (make-list (* 2 (1- (length relation-and-atts))))))",
        "                                     (loop for att on new-list by #'cddr",
        "                                           for pair in (rest relation-and-atts) do",
        "                                       (setf (car att) (cdr pair)))",
        "                                     (setf (gethash relation-name cached-att-values)",
        "                                           (setq att-value-list new-list))))",
        "                                 (loop for value-slot on (rest att-value-list) by #'cddr",
        "                                       for att-slot in att-value-list by #'cddr",
        "                                       for att-value in new-att-values do",
        "                                   (multiple-value-bind (value value-null-p)",
        "                                       (statice-model::unformat-data",
        "                                        (statice-model::attribute-handle-type att-slot)",
        "                                        att-value cached-entities)",
        "                                     (when value-null-p",
        "                                       (push att-slot null-value-attributes))",
        "                                     (setf (car value-slot) value)))",
        "                                 (let ((rship (apply #'statice-model:make-clustered-tuple",
        "                                                     relation-handle cluster att-value-list)))",
        "                                   (when (eq cluster t)",
        "                                     (setf (gethash cid cluster-table) rship))",
        "                                   (dolist (attribute null-value-attributes)",
        "                                     (statice-model:set-to-null-value rship attribute)))",
        "                                 (incf tuple-count)))))",
        "                         (when (and progress-every (plusp progress-every)",
        "                                    (zerop (mod tuple-count progress-every)))",
        "                           (format t \"~&[nh-graph] tuples=~D tx=~D~%\" tuple-count tx-count)))))",
        "              (loop for form = (read stream nil nil)",
        "                    while form do",
        "                (let ((kw (first form))",
        "                      (rest (rest form)))",
        "                  (ecase kw",
        "                    (:domain",
        "                      (incf domain-count)",
        "                      (if data-only",
        "                          (statice-model:with-transaction ()",
        "                            (incf tx-count)",
        "                            (let ((dname (caar rest)))",
        "                              (push (cons dname (statice-model:get-domain dname)) committed-domains)))",
        "                          (push (first rest) non-committed-domains)))",
        "                    (:commit-domains",
        "                      (unless data-only",
        "                        (statice-model:with-transaction ()",
        "                          (incf tx-count)",
        "                          (loop while non-committed-domains do",
        "                            (let ((did-something nil)",
        "                                  (remaining nil))",
        "                              (dolist (entry non-committed-domains)",
        "                                (let ((dname (first entry))",
        "                                      (area (second entry))",
        "                                      (bset (third entry))",
        "                                      (parents (fourth entry)))",
        "                                  (if (every (lambda (p) (assoc p committed-domains :test #'string-equal)) parents)",
        "                                      (let ((phandles (mapcar (lambda (p)",
        "                                                                (cdr (assoc p committed-domains :test #'string-equal)))",
        "                                                              parents)))",
        "                                        (push (cons dname (statice-model:make-domain",
        "                                                           dname phandles :area area :domain-index-p bset))",
        "                                              committed-domains)",
        "                                        (setq did-something t))",
        "                                      (push entry remaining))))",
        "                              (setq non-committed-domains (nreverse remaining))",
        "                              (unless did-something",
        "                                (error \"Stopped dead committing domains\")))))))",
        "                    (:relation",
        "                      (incf relation-count)",
        "                      (statice-model:with-transaction ()",
        "                        (incf tx-count)",
        "                        (if data-only",
        "                            (let* ((rname (first rest))",
        "                                   (rel (statice-model:get-relation rname))",
        "                                   (ahandles (loop for (aname) in (fourth rest)",
        "                                                   collect (cons aname (statice-model:get-attribute rel aname)))))",
        "                              (setf (gethash rname cached-relations) (cons rel ahandles)))",
        "                            (let* ((rname (first rest))",
        "                                   (rarea (second rest))",
        "                                   (ridx (third rest))",
        "                                   (rel (statice-model:make-relation rname :area rarea :relation-index-p ridx))",
        "                                   (ahandles",
        "                                     (loop for (aname atype unique-p surrogate-p group-idx-p del-null no-nulls)",
        "                                               in (fourth rest)",
        "                                           for ah = (statice-model:make-attribute",
        "                                                     rel aname",
        "                                                     (if (stringp atype)",
        "                                                         (cdr (assoc atype committed-domains :test #'string-equal))",
        "                                                         atype)",
        "                                                     :unique-p unique-p",
        "                                                     :surrogate-p surrogate-p",
        "                                                     :delete-nullifies del-null",
        "                                                     :no-nulls no-nulls)",
        "                                           collect (cons aname ah)",
        "                                           when group-idx-p do (statice-model:make-group-index ah))))",
        "                              (setf (gethash rname cached-relations) (cons rel ahandles))))))",
        "                    (:index",
        "                      (incf index-count)",
        "                      (unless data-only",
        "                        (statice-model:with-transaction ()",
        "                          (incf tx-count)",
        "                          (let* ((rname (first rest))",
        "                                 (ahandles (cdr (gethash rname cached-relations)))",
        "                                 (unique-p (second rest))",
        "                                 (case-sens (third rest))",
        "                                 (atts (mapcar (lambda (a) (cdr (assoc a ahandles :test #'string-equal)))",
        "                                               (fourth rest))))",
        "                            (statice-model:make-index atts :unique-p unique-p :case-sensitive case-sens)))))",
        "                    (:entity",
        "                      (push (first rest) pending-entities)",
        "                      (when (>= (length pending-entities) batch-size)",
        "                        (flush-entities)))",
        "                    (:relation-data",
        "                      (flush-entities)",
        "                      (push rest pending-tuples)",
        "                      (when (>= (length pending-tuples) batch-size)",
        "                        (flush-tuples))))))",
        "              (flush-entities)",
        "              (flush-tuples)))))))",
        "    (statice-model:terminate-database portal)",
        "    (list :domains domain-count",
        "          :relations relation-count",
        "          :indexes index-count",
        "          :entities entity-count",
        "          :relation-data tuple-count",
        "          :transactions tx-count)))",
        "",
        ";;; High-level Statice verification helper.",
        "(defun verify-nethack-database (portal)",
        "  (with-database (db portal)",
        "    (when db",
        "      (with-transaction ()",
        "        (let ((n-clusters (count-entities* 'nh-cluster))",
        "              (n-cards (count-entities* 'nh-schema-card))",
        "              (n-preds (count-entities* 'nh-predicate-def))",
        "              (n-preds-declared 0)",
        "              (n-preds-undeclared 0)",
        "              (n-anchors (count-entities* 'nh-source-anchor))",
        "              (n-batches (count-entities* 'nh-anchor-batch))",
        "              (n-batch-links 0)",
        "              (n-entities (count-entities* 'nh-entity))",
        "              (n-aliases 0)",
        "              (n-facts (count-entities* 'nh-fact))",
        "              (n-justs (count-entities* 'nh-justification))",
        "              (active-entity-ref 0)",
        "              (active-string 0)",
        "              (active-integer 0)",
        "              (active-boolean 0)",
        "              (active-absent 0)",
        "              (retracted-total 0))",
        "          (for-each ((p nh-predicate-def))",
        "            (if (nh-predicate-def-declared-p p)",
        "                (incf n-preds-declared)",
        "                (incf n-preds-undeclared)))",
        "          (for-each ((b nh-anchor-batch))",
        "            (for-each ((a (nh-anchor-batch-anchors b)))",
        "              (when a (incf n-batch-links))))",
        "          (for-each ((e nh-entity))",
        "            (for-each ((al (nh-entity-aliases e)))",
        "              (when al (incf n-aliases))))",
        "          (for-each ((f nh-fact))",
        "            (if (string= (nh-fact-status f) \"active\")",
        "                (let ((k (nh-fact-object-kind f)))",
        "                  (cond ((string= k \"entity\") (incf active-entity-ref))",
        "                        ((string= k \"literal:string\") (incf active-string))",
        "                        ((string= k \"literal:integer\") (incf active-integer))",
        "                        ((string= k \"literal:boolean\") (incf active-boolean))",
        "                        ((string= k \"absent\") (incf active-absent))))",
        "                (incf retracted-total)))",
        "          (list :clusters n-clusters",
        "                :schema-cards n-cards",
        "                :predicate-defs n-preds",
        "                :predicates-declared n-preds-declared",
        "                :predicates-undeclared n-preds-undeclared",
        "                :source-anchors n-anchors",
        "                :anchor-batches n-batches",
        "                :anchor-batch-links n-batch-links",
        "                :entities n-entities",
        "                :aliases n-aliases",
        "                :facts n-facts",
        "                :justifications-as-entities n-justs",
        "                :active-entity-ref active-entity-ref",
        "                :active-string active-string",
        "                :active-integer active-integer",
        "                :active-boolean active-boolean",
        "                :active-absent active-absent",
        "                :retracted-total retracted-total))))))",
        "",
        "(export '(load-native-dump-batched verify-nethack-database))",
        "",
    ])

    return "\n".join(lines)


def emit_schema_dump_forms(package_name: str, schema_name: str) -> tuple[list[str], list[str], list[str]]:
    """Produce (:DOMAIN ...), (:COMMIT-DOMAINS), (:RELATION ...), and (:INDEX ...) dump forms."""
    domains: list[str] = []
    relations: list[str] = []
    indexes: list[str] = []

    # Domains
    for spec in ENTITY_TYPE_SPECS:
        parents_str = " ".join(lisp_string(p) for p in spec["parents"])
        domains.append(f'(:DOMAIN ({lisp_string(spec["name"])} 1 T ({parents_str})))')
    domains.append("(:COMMIT-DOMAINS)")

    # Functional-database metadata relations (matches make-database-from-sd and live 466 dump-database)
    relations.append('(:RELATION "%%$sdinfo" 1 T (("name" SYMBOL NIL NIL NIL NIL NIL)))')
    relations.append('(:RELATION "%%$areas" 1 T (("name" SYMBOL NIL NIL NIL NIL NIL) ("number" LISP:INTEGER NIL NIL NIL NIL NIL)))')

    # Entity type relations and binary set-of relations
    for spec in ENTITY_TYPE_SPECS:
        tname = spec["name"]
        type_rel_atts = [f'("%$OF" {lisp_string(tname)} T T NIL NIL NIL)']
        binary_rels: list[str] = []
        for slot_name, type_spec, opts in spec["attrs"]:
            if isinstance(type_spec, tuple) and type_spec[0] == "SET-OF":
                elem_type = type_spec[1]
                is_domain = elem_type in ENTITY_TYPE_NAMES
                rel_name = f"%${tname}-{slot_name}"
                of_group_idx = "T" if opts.get("index") else "NIL"
                is_unique = "T" if opts.get("unique") else "NIL"
                is_group_idx = "T" if (is_domain and opts.get("inverse_index")) else "NIL"
                elem_dump_type = lisp_string(elem_type) if is_domain else PRIMITIVE_DUMP_TYPES[elem_type]
                binary_rels.append(
                    f'(:RELATION {lisp_string(rel_name)} 1 T '
                    f'(("OF" {lisp_string(tname)} NIL NIL {of_group_idx} NIL NIL) '
                    f'("IS" {elem_dump_type} {is_unique} NIL {is_group_idx} NIL T)))'
                )
                if not is_domain and opts.get("inverse_index"):
                    indexes.append(f'(:INDEX {lisp_string(rel_name)} {is_unique} NIL ("IS"))')
                if not is_domain and opts.get("inverse_index_exact"):
                    indexes.append(f'(:INDEX {lisp_string(rel_name)} {is_unique} T ("IS"))')
            else:
                is_domain = type_spec in ENTITY_TYPE_NAMES
                att_dump_type = lisp_string(type_spec) if is_domain else PRIMITIVE_DUMP_TYPES[type_spec]
                unique_p = "T" if opts.get("unique") else "NIL"
                group_idx_p = "T" if (is_domain and opts.get("inverse_index")) else "NIL"
                del_null_p = "T" if is_domain else "NIL"
                no_nulls_p = "T" if opts.get("no_nulls") else "NIL"
                type_rel_atts.append(
                    f"({lisp_string(slot_name)} {att_dump_type} {unique_p} NIL {group_idx_p} {del_null_p} {no_nulls_p})"
                )
                if not is_domain and opts.get("inverse_index"):
                    indexes.append(f'(:INDEX {lisp_string(tname)} {unique_p} NIL ({lisp_string(slot_name)}))')
                if not is_domain and opts.get("inverse_index_exact"):
                    indexes.append(f'(:INDEX {lisp_string(tname)} {unique_p} T ({lisp_string(slot_name)}))')
        relations.append(f'(:RELATION {lisp_string(tname)} 1 NIL ({" ".join(type_rel_atts)}))')
        relations.extend(binary_rels)

    return domains, relations, indexes


def truncate_display(text: str, limit: int = 96) -> str:
    if len(text) <= limit:
        return text
    return text[: limit - 3] + "..."


def format_fact_object_display(fact_obj: dict[str, Any], norm: AsciiNormalizer) -> tuple[str, dict[str, Any]]:
    """Decode Cartulary fact.object into typed Statice fields + concise Browser display string."""
    if "entity" in fact_obj:
        target_qid = norm.normalize(fact_obj["entity"])
        return "entity", {
            "object_entity_qid": target_qid,
            "object_string": None,
            "object_integer": None,
            "object_boolean": None,
            "object_absent": False,
            "object_datatype": None,
            "object_display": target_qid,
            "object_full_text": target_qid,
        }
    if "absent" in fact_obj:
        if fact_obj["absent"] is not True:
            raise ValueError(f"Unexpected absent payload: {fact_obj!r}")
        return "absent", {
            "object_entity_qid": None,
            "object_string": None,
            "object_integer": None,
            "object_boolean": None,
            "object_absent": True,
            "object_datatype": None,
            "object_display": "<absent>",
            "object_full_text": "<absent>",
        }
    if "literal" in fact_obj:
        dt = fact_obj.get("datatype")
        val = fact_obj["literal"]
        if dt == "string":
            s = norm.normalize(str(val))
            return "literal:string", {
                "object_entity_qid": None,
                "object_string": s,
                "object_integer": None,
                "object_boolean": None,
                "object_absent": False,
                "object_datatype": "string",
                "object_display": truncate_display(s),
                "object_full_text": s,
            }
        if dt == "integer":
            if not isinstance(val, int) or isinstance(val, bool):
                raise ValueError(f"Non-integer value for integer datatype: {fact_obj!r}")
            return "literal:integer", {
                "object_entity_qid": None,
                "object_string": None,
                "object_integer": val,
                "object_boolean": None,
                "object_absent": False,
                "object_datatype": "integer",
                "object_display": str(val),
                "object_full_text": f"integer:{val}",
            }
        if dt == "boolean":
            if not isinstance(val, bool):
                raise ValueError(f"Non-boolean value for boolean datatype: {fact_obj!r}")
            btext = "true" if val else "false"
            return "literal:boolean", {
                "object_entity_qid": None,
                "object_string": None,
                "object_integer": None,
                "object_boolean": val,
                "object_absent": False,
                "object_datatype": "boolean",
                "object_display": btext,
                "object_full_text": f"boolean:{btext}",
            }
        # Fallback for any future float/other literal datatype
        s = norm.normalize(str(val))
        dt_norm = norm.normalize(str(dt))
        return f"literal:{dt}", {
            "object_entity_qid": None,
            "object_string": s,
            "object_integer": None,
            "object_boolean": None,
            "object_absent": False,
            "object_datatype": dt_norm,
            "object_display": truncate_display(s),
            "object_full_text": f"{dt_norm}:{s}",
        }
    raise ValueError(f"Unknown Cartulary fact object shape: {fact_obj!r}")


def export_cartulary_to_statice(
    input_path: Path,
    output_dir: Path,
    *,
    package_name: str = "NH-GRAPH",
    schema_name: str = "NETHACK-ONTOLOGY",
    dump_name: str = "nethack-ontology-full.dump",
    schema_filename: str = "nethack-ontology-schema.lisp",
    manifest_filename: str = "manifest.json",
    include_retracted: bool = True,
    justifications_mode: str = "auto",
    max_entities: int | None = None,
    seed_qids: list[str] | None = None,
    simple_batches_path: Path | None = None,
    simple_batch_size: int = 100,
) -> dict[str, Any]:
    """Run full export and return the generated manifest dictionary."""
    if justifications_mode not in {"auto", "inline", "entity", "omit"}:
        raise ValueError(f"Invalid justifications_mode: {justifications_mode!r}")

    output_dir.mkdir(parents=True, exist_ok=True)
    raw_records = load_graph_jsonl(input_path)
    source_record_counts = {k: len(v) for k, v in sorted(raw_records.items())}

    if max_entities is not None:
        records = select_subset(raw_records, max_entities=max_entities, seed_qids=seed_qids)
    else:
        records = raw_records

    norm = AsciiNormalizer()
    pkg = package_name.upper()
    sch = schema_name.upper()

    # 1. Validate & sort clusters
    clusters = sorted(records["cluster"], key=lambda c: c["id"])
    if not clusters:
        raise ValueError("Input graph.jsonl has no cluster record")
    cluster_by_id = {c["id"]: c for c in clusters}

    # 2. Validate & sort schema-cards
    schema_cards = sorted(records["schema-card"], key=lambda s: s["type"])
    schema_card_by_type = {s["type"]: s for s in schema_cards}

    # 3. Validate & sort facts (applying include_retracted filter honestly)
    all_facts_before_filter = records["fact"]
    facts_active_all = [f for f in all_facts_before_filter if f["status"] == "active"]
    facts_retracted_all = [f for f in all_facts_before_filter if f["status"] != "active"]
    if include_retracted:
        facts = sorted(all_facts_before_filter, key=lambda f: (f["subject"], f["predicate"], f["id"]))
        retracted_excluded = 0
    else:
        facts = sorted(facts_active_all, key=lambda f: (f["subject"], f["predicate"], f["id"]))
        retracted_excluded = len(facts_retracted_all)

    kept_fact_ids = {f["id"] for f in facts}

    # 4. Build predicate-def catalog: union of declared predicate-defs + all undeclared used predicates
    declared_pdefs = {p["slug"]: p for p in records.get("predicate-def", [])}
    used_pred_slugs = {f["predicate"] for f in facts}
    all_pred_slugs = sorted(set(declared_pdefs.keys()) | used_pred_slugs)
    default_cluster_id = clusters[0]["id"]

    # 5. Sort source-anchors and build deduplicated anchor-batches
    source_anchors = sorted(records.get("source-anchor", []), key=lambda a: (a["anchor_key"], a["id"]))
    anchor_by_id = {a["id"]: a for a in source_anchors}

    raw_fact_anchor_links = 0
    batch_tuple_to_key: dict[tuple[str, ...], str] = {}
    batch_key_to_anchors: dict[str, tuple[str, ...]] = {}
    fact_to_batch_key: dict[str, str | None] = {}
    for f in facts:
        aids = f.get("anchor_ids") or []
        if not aids:
            fact_to_batch_key[f["id"]] = None
            continue
        raw_fact_anchor_links += len(aids)
        for aid in aids:
            if aid not in anchor_by_id:
                raise ValueError(f"Fact {f['id']} references unknown anchor_id {aid}")
        dedup_sorted = tuple(sorted(set(aids)))
        bkey = batch_tuple_to_key.get(dedup_sorted)
        if bkey is None:
            bhash = hashlib.sha256("|".join(dedup_sorted).encode("utf-8")).hexdigest()[:12]
            bkey = f"batch-{len(batch_tuple_to_key) + 1:03d}-{len(dedup_sorted)}-{bhash}"
            batch_tuple_to_key[dedup_sorted] = bkey
            batch_key_to_anchors[bkey] = dedup_sorted
        fact_to_batch_key[f["id"]] = bkey

    # 6. Sort domain entities and verify integrity
    entities = sorted(records["entity"], key=lambda e: e["qid"])
    entity_by_qid = {e["qid"]: e for e in entities}
    for e in entities:
        if e["type"] not in schema_card_by_type:
            raise ValueError(f"Entity {e['qid']} references unknown schema-card type {e['type']!r}")
        if e["cluster"] not in cluster_by_id:
            raise ValueError(f"Entity {e['qid']} references unknown cluster {e['cluster']!r}")

    for f in facts:
        if f["subject"] not in entity_by_qid:
            raise ValueError(f"Fact {f['id']} references unknown subject {f['subject']!r}")
        if "entity" in f["object"] and f["object"]["entity"] not in entity_by_qid:
            raise ValueError(f"Fact {f['id']} references unknown object entity {f['object']['entity']!r}")

    # 7. Analyze justifications honestly
    justs_by_fact: dict[str, list[dict[str, Any]]] = collections.defaultdict(list)
    justs_excluded_by_fact_filter = 0
    for j in records.get("justification", []):
        if j["fact_id"] in kept_fact_ids:
            justs_by_fact[j["fact_id"]].append(j)
        else:
            justs_excluded_by_fact_filter += 1

    fact_inline_just: dict[str, tuple[str | None, str | None]] = {}
    entity_justifications: list[dict[str, Any]] = []
    justs_inlined = 0
    justs_omitted = 0

    for f in facts:
        fid = f["id"]
        jlist = sorted(justs_by_fact.get(fid, []), key=lambda j: j["id"])
        if justifications_mode == "omit":
            fact_inline_just[fid] = (None, None)
            justs_omitted += len(jlist)
            continue
        if justifications_mode == "entity":
            fact_inline_just[fid] = (None, None)
            entity_justifications.extend(jlist)
            continue
        # auto or inline
        is_simple_one_to_one = (
            len(jlist) == 1
            and not jlist[0].get("antecedents")
            and jlist[0].get("rule_name") is None
            and jlist[0].get("detail") is None
            and jlist[0].get("created_at") == f["created_at"]
        )
        if is_simple_one_to_one:
            fact_inline_just[fid] = (
                norm.normalize(jlist[0]["id"]),
                norm.normalize(jlist[0]["support"]),
            )
            justs_inlined += 1
        elif justifications_mode == "inline":
            if not jlist:
                fact_inline_just[fid] = (None, None)
            else:
                raise ValueError(
                    f"Fact {fid} has non-trivial justifications ({len(jlist)}) incompatible with "
                    f"--justifications inline; use 'auto' or 'entity'"
                )
        else:
            # auto mode: materialize any non-trivial justifications as NH-JUSTIFICATION entities
            fact_inline_just[fid] = (None, None)
            entity_justifications.extend(jlist)

    # 8. Allocate deterministic RIDs and UIDs for every Statice entity
    next_rid = 1000
    used_uids: set[tuple[int, int, int]] = set()
    entity_forms: list[str] = []

    def alloc_entity(domain: str, canonical_key: str) -> int:
        nonlocal next_rid
        rid = next_rid
        next_rid += 1
        uid = deterministic_uid(f"{sch}|{domain}|{canonical_key}")
        while uid in used_uids:
            uid = (uid[0], uid[1], ((uid[2] + 1) & 0x7FFFFFFF) or 1)
        used_uids.add(uid)
        entity_forms.append(
            f"(:ENTITY ({lisp_string(domain)} {rid} {uid[0]} {uid[1]} {uid[2]} NIL))"
        )
        return rid

    cluster_rids: dict[str, int] = {}
    for c in clusters:
        cluster_rids[c["id"]] = alloc_entity("NH-CLUSTER", c["id"])

    card_rids: dict[str, int] = {}
    for sc in schema_cards:
        card_rids[sc["type"]] = alloc_entity("NH-SCHEMA-CARD", sc["type"])

    pred_rids: dict[str, int] = {}
    for slug in all_pred_slugs:
        pred_rids[slug] = alloc_entity("NH-PREDICATE-DEF", slug)

    anchor_rids: dict[str, int] = {}
    for a in source_anchors:
        anchor_rids[a["id"]] = alloc_entity("NH-SOURCE-ANCHOR", a["id"])

    batch_rids: dict[str, int] = {}
    for bkey in sorted(batch_key_to_anchors.keys()):
        batch_rids[bkey] = alloc_entity("NH-ANCHOR-BATCH", bkey)

    ent_rids: dict[str, int] = {}
    for e in entities:
        ent_rids[e["qid"]] = alloc_entity("NH-ENTITY", e["qid"])

    fact_rids: dict[str, int] = {}
    for f in facts:
        fact_rids[f["id"]] = alloc_entity("NH-FACT", f["id"])

    just_rids: dict[str, int] = {}
    for j in entity_justifications:
        just_rids[j["id"]] = alloc_entity("NH-JUSTIFICATION", j["id"])

    # 9. Emit :RELATION-DATA forms (metadata first, then type relations & binary set-of relations)
    data_forms: list[str] = []
    data_forms.append(
        f'(:RELATION-DATA "%%$sdinfo" NIL (({lisp_string(sch)} {lisp_string(pkg)})))'
    )
    data_forms.append('(:RELATION-DATA "%%$areas" NIL (("NIL" "LISP") 1))')

    # NH-CLUSTER
    cluster_import_tuples = 0
    for c in clusters:
        rid = cluster_rids[c["id"]]
        vals = [
            lisp_value(rid, "NH-CLUSTER"),
            lisp_value(norm.normalize(c["id"]), "STRING"),
            lisp_value(norm.normalize(c["prefix"]), "STRING"),
            lisp_value(norm.normalize(c["layer_kind"]), "STRING"),
            lisp_value(norm.normalize(c["gate_status"]), "STRING"),
            lisp_value(norm.normalize(c.get("description")), "STRING"),
            lisp_value(int(c["version"]), "INTEGER"),
            lisp_value(norm.normalize(c.get("last_commit")), "STRING"),
            lisp_value(norm.normalize(c.get("parent_revision")), "STRING"),
            lisp_value(norm.normalize(c["created_at"]), "STRING"),
        ]
        data_forms.append(f'(:RELATION-DATA "NH-CLUSTER" NIL ({" ".join(vals)}))')
        for imp in sorted(set(c.get("imports") or [])):
            data_forms.append(
                f'(:RELATION-DATA "%$NH-CLUSTER-IMPORTS" NIL ({rid} {lisp_value(norm.normalize(imp), "STRING")}))'
            )
            cluster_import_tuples += 1

    # NH-SCHEMA-CARD
    expected_pred_tuples = 0
    for sc in schema_cards:
        rid = card_rids[sc["type"]]
        parent_type = sc.get("parent_type")
        parent_rid = card_rids[parent_type] if parent_type else 0
        vals = [
            lisp_value(rid, "NH-SCHEMA-CARD"),
            lisp_value(norm.normalize(sc["type"]), "STRING"),
            lisp_value(cluster_rids[sc["cluster"]], "NH-CLUSTER"),
            lisp_value(norm.normalize(sc["meta_kind"]), "STRING"),
            lisp_value(parent_rid, "NH-SCHEMA-CARD"),
            lisp_value(norm.normalize(sc["updated_at"]), "STRING"),
        ]
        data_forms.append(f'(:RELATION-DATA "NH-SCHEMA-CARD" NIL ({" ".join(vals)}))')
        for ep in sorted(set(sc.get("expected_predicates") or [])):
            data_forms.append(
                f'(:RELATION-DATA "%$NH-SCHEMA-CARD-EXPECTED-PREDICATES" NIL ({rid} {lisp_value(norm.normalize(ep), "STRING")}))'
            )
            expected_pred_tuples += 1

    # NH-PREDICATE-DEF (declared + undeclared used)
    preds_declared_count = 0
    preds_undeclared_count = 0
    for slug in all_pred_slugs:
        rid = pred_rids[slug]
        pdef = declared_pdefs.get(slug)
        if pdef is not None:
            preds_declared_count += 1
            declared_p = True
            cid = pdef["cluster"]
            vkind = norm.normalize(pdef.get("value_kind"))
            card = norm.normalize(pdef.get("cardinality"))
            desc = norm.normalize(pdef.get("description"))
            inv = norm.normalize(pdef.get("inverse"))
        else:
            preds_undeclared_count += 1
            declared_p = False
            cid = default_cluster_id
            vkind = None
            card = None
            desc = None
            inv = None
        vals = [
            lisp_value(rid, "NH-PREDICATE-DEF"),
            lisp_value(norm.normalize(slug), "STRING"),
            lisp_value(cluster_rids[cid], "NH-CLUSTER"),
            lisp_value(declared_p, "BOOLEAN"),
            lisp_value(vkind, "STRING"),
            lisp_value(card, "STRING"),
            lisp_value(desc, "STRING"),
            lisp_value(inv, "STRING"),
        ]
        data_forms.append(f'(:RELATION-DATA "NH-PREDICATE-DEF" NIL ({" ".join(vals)}))')

    # NH-SOURCE-ANCHOR
    for a in source_anchors:
        rid = anchor_rids[a["id"]]
        vals = [
            lisp_value(rid, "NH-SOURCE-ANCHOR"),
            lisp_value(norm.normalize(a["id"]), "STRING"),
            lisp_value(norm.normalize(a["anchor_key"]), "STRING"),
            lisp_value(cluster_rids[a["cluster"]], "NH-CLUSTER"),
            lisp_value(norm.normalize(a["kind"]), "STRING"),
            lisp_value(norm.normalize(a["locator"]), "STRING"),
            lisp_value(norm.normalize(a["title"]), "STRING"),
            lisp_value(norm.normalize(a["coverage_status"]), "STRING"),
            lisp_value(norm.normalize(a.get("scope_rationale")), "STRING"),
        ]
        data_forms.append(f'(:RELATION-DATA "NH-SOURCE-ANCHOR" NIL ({" ".join(vals)}))')

    # NH-ANCHOR-BATCH
    anchor_batch_link_tuples = 0
    for bkey in sorted(batch_key_to_anchors.keys()):
        rid = batch_rids[bkey]
        aids = batch_key_to_anchors[bkey]
        vals = [
            lisp_value(rid, "NH-ANCHOR-BATCH"),
            lisp_value(norm.normalize(bkey), "STRING"),
            lisp_value(len(aids), "INTEGER"),
        ]
        data_forms.append(f'(:RELATION-DATA "NH-ANCHOR-BATCH" NIL ({" ".join(vals)}))')
        for aid in aids:
            data_forms.append(
                f'(:RELATION-DATA "%$NH-ANCHOR-BATCH-ANCHORS" NIL ({rid} {anchor_rids[aid]}))'
            )
            anchor_batch_link_tuples += 1

    # NH-ENTITY
    alias_tuples = 0
    canonical_name_counter: collections.Counter[str] = collections.Counter()
    for e in entities:
        rid = ent_rids[e["qid"]]
        cname = norm.normalize(e["canonical_name"])
        canonical_name_counter[cname] += 1
        vals = [
            lisp_value(rid, "NH-ENTITY"),
            lisp_value(norm.normalize(e["qid"]), "STRING"),
            lisp_value(norm.normalize(e["slug"]), "STRING"),
            lisp_value(cluster_rids[e["cluster"]], "NH-CLUSTER"),
            lisp_value(cname, "STRING"),
            lisp_value(norm.normalize(e["type"]), "STRING"),
            lisp_value(card_rids[e["type"]], "NH-SCHEMA-CARD"),
            lisp_value(norm.normalize(e["meta_kind"]), "STRING"),
            lisp_value(norm.normalize(e["summary"]), "STRING"),
            lisp_value(bool(e["is_stub"]), "BOOLEAN"),
            lisp_value(norm.normalize(e["created_at"]), "STRING"),
            lisp_value(norm.normalize(e["created_by"]), "STRING"),
        ]
        data_forms.append(f'(:RELATION-DATA "NH-ENTITY" NIL ({" ".join(vals)}))')
        seen_aliases: set[str] = set()
        for alias in e.get("aliases") or []:
            na = norm.normalize(alias)
            if na not in seen_aliases:
                seen_aliases.add(na)
                data_forms.append(
                    f'(:RELATION-DATA "%$NH-ENTITY-ALIASES" NIL ({rid} {lisp_value(na, "STRING")}))'
                )
                alias_tuples += 1

    # NH-FACT
    fact_breakdown: dict[str, collections.Counter[str]] = {
        "active": collections.Counter(),
        "retracted": collections.Counter(),
    }
    for f in facts:
        rid = fact_rids[f["id"]]
        okind, odata = format_fact_object_display(f["object"], norm)
        status_bucket = "active" if f["status"] == "active" else "retracted"
        fact_breakdown[status_bucket][okind] += 1
        obj_ent_rid = ent_rids[odata["object_entity_qid"]] if odata["object_entity_qid"] else 0
        bkey = fact_to_batch_key[f["id"]]
        batch_rid = batch_rids[bkey] if bkey else 0
        jid, jsup = fact_inline_just[f["id"]]
        vals = [
            lisp_value(rid, "NH-FACT"),
            lisp_value(norm.normalize(f["id"]), "STRING"),
            lisp_value(cluster_rids[f["cluster"]], "NH-CLUSTER"),
            lisp_value(ent_rids[f["subject"]], "NH-ENTITY"),
            lisp_value(norm.normalize(f["predicate"]), "STRING"),
            lisp_value(pred_rids[f["predicate"]], "NH-PREDICATE-DEF"),
            lisp_value(okind, "STRING"),
            lisp_value(obj_ent_rid, "NH-ENTITY"),
            lisp_value(odata["object_string"], "STRING"),
            lisp_value(odata["object_integer"], "INTEGER"),
            lisp_value(odata["object_boolean"], "BOOLEAN"),
            lisp_value(odata["object_absent"], "BOOLEAN"),
            lisp_value(odata["object_datatype"], "STRING"),
            lisp_value(odata["object_display"], "STRING"),
            lisp_value(norm.normalize(f["status"]), "STRING"),
            lisp_value(float(f["confidence"]), "SINGLE-FLOAT"),
            lisp_value(norm.normalize(f["source_ref"]), "STRING"),
            lisp_value(norm.normalize(f["asserted_by"]), "STRING"),
            lisp_value(norm.normalize(f["created_at"]), "STRING"),
            lisp_value(norm.normalize(f.get("retracted_at")), "STRING"),
            lisp_value(norm.normalize(f.get("retraction_cause")), "STRING"),
            lisp_value(batch_rid, "NH-ANCHOR-BATCH"),
            lisp_value(jid, "STRING"),
            lisp_value(jsup, "STRING"),
        ]
        data_forms.append(f'(:RELATION-DATA "NH-FACT" NIL ({" ".join(vals)}))')

    # NH-JUSTIFICATION (when materialized as entities)
    just_antecedent_tuples = 0
    for j in entity_justifications:
        rid = just_rids[j["id"]]
        vals = [
            lisp_value(rid, "NH-JUSTIFICATION"),
            lisp_value(norm.normalize(j["id"]), "STRING"),
            lisp_value(fact_rids[j["fact_id"]], "NH-FACT"),
            lisp_value(norm.normalize(j["support"]), "STRING"),
            lisp_value(norm.normalize(j.get("rule_name")), "STRING"),
            lisp_value(norm.normalize(j.get("detail")), "STRING"),
            lisp_value(norm.normalize(j["created_at"]), "STRING"),
        ]
        data_forms.append(f'(:RELATION-DATA "NH-JUSTIFICATION" NIL ({" ".join(vals)}))')
        for ant_fid in sorted(set(j.get("antecedents") or [])):
            if ant_fid not in fact_rids:
                raise ValueError(f"Justification {j['id']} references unknown antecedent fact {ant_fid}")
            data_forms.append(
                f'(:RELATION-DATA "%$NH-JUSTIFICATION-ANTECEDENTS" NIL ({rid} {fact_rids[ant_fid]}))'
            )
            just_antecedent_tuples += 1

    # 10. Write schema Lisp file
    schema_path = output_dir / schema_filename
    schema_text = render_schema_lisp(pkg, sch)
    schema_path.write_text(schema_text, encoding="ascii")

    # 11. Write native Statice dump file
    domains, relations, indexes = emit_schema_dump_forms(pkg, sch)
    dump_path = output_dir / dump_name
    with dump_path.open("w", encoding="ascii", newline="\n") as out:
        for section in (domains, relations, indexes, entity_forms, data_forms):
            for line in section:
                out.write(line)
                out.write("\n")

    # 12. Optional simple ASCII batch file (Sol / nh-statice-live compatible format)
    simple_batches_info = None
    if simple_batches_path is not None:
        simple_norm = AsciiNormalizer()
        simple_batches_path.parent.mkdir(parents=True, exist_ok=True)
        ent_rows = [
            f'("entity" {lisp_string(simple_norm.normalize(e["qid"]))} '
            f'{lisp_string(simple_norm.normalize(e["canonical_name"]))} '
            f'{lisp_string(simple_norm.normalize(e["type"]))} '
            f'{lisp_string(simple_norm.normalize(e["summary"]))})'
            for e in entities
        ]
        fact_rows = []
        for f in facts:
            _okind, odata = format_fact_object_display(f["object"], simple_norm)
            obj_text = odata["object_full_text"]
            prov = simple_norm.normalize(f["source_ref"])
            if f["status"] != "active":
                prov = f"[status={simple_norm.normalize(f['status'])}] {prov}"
            fact_rows.append(
                f'("fact" {lisp_string(simple_norm.normalize(f["subject"]))} '
                f'{lisp_string(simple_norm.normalize(f["predicate"]))} '
                f'{lisp_string(obj_text)} '
                f'{lisp_string(prov)})'
            )

        batch_count = 0
        with simple_batches_path.open("w", encoding="ascii", newline="\n") as bout:
            for rows in (ent_rows, fact_rows):
                for i in range(0, len(rows), simple_batch_size):
                    chunk = rows[i : i + simple_batch_size]
                    bout.write("(")
                    bout.write("\n ".join(chunk))
                    bout.write(")\n")
                    batch_count += 1

        simple_batches_info = {
            "filename": simple_batches_path.name,
            "bytes": simple_batches_path.stat().st_size,
            "sha256": sha256_file(simple_batches_path),
            "batch_size": simple_batch_size,
            "batch_count": batch_count,
            "entity_rows": len(ent_rows),
            "fact_rows": len(fact_rows),
        }

    # 13. Build and write manifest.json
    dup_canonical_names = {k: v for k, v in canonical_name_counter.items() if v > 1}
    manifest: dict[str, Any] = {
        "manifest_version": 2,
        "format": "statice-466-model-dumper",
        "target_release": "statice-466",
        "untested_releases": ["statice-460"],
        "package": pkg,
        "schema_name": sch,
        "source_snapshot": {
            "filename": input_path.name,
            "bytes": input_path.stat().st_size,
            "sha256": sha256_file(input_path),
            "record_counts": source_record_counts,
        },
        "selection": {
            "mode": "subset" if max_entities is not None else "full",
            "max_entities": max_entities,
            "include_retracted": include_retracted,
            "justifications_mode": justifications_mode,
        },
        "exported_counts": {
            "clusters": len(clusters),
            "schema_cards": len(schema_cards),
            "predicate_defs_total": len(all_pred_slugs),
            "predicate_defs_declared": preds_declared_count,
            "predicate_defs_undeclared_used": preds_undeclared_count,
            "source_anchors": len(source_anchors),
            "anchor_batches": len(batch_key_to_anchors),
            "anchor_batch_links": anchor_batch_link_tuples,
            "raw_fact_anchor_links_deduplicated": raw_fact_anchor_links,
            "entities": len(entities),
            "entity_aliases": alias_tuples,
            "duplicate_canonical_name_groups": len(dup_canonical_names),
            "duplicate_canonical_name_entities": sum(dup_canonical_names.values()),
            "facts_total": len(facts),
            "facts_active": sum(fact_breakdown["active"].values()),
            "facts_active_by_kind": dict(sorted(fact_breakdown["active"].items())),
            "facts_retracted": sum(fact_breakdown["retracted"].values()),
            "facts_retracted_by_kind": dict(sorted(fact_breakdown["retracted"].items())),
            "cluster_imports": cluster_import_tuples,
            "schema_card_expected_predicates": expected_pred_tuples,
            "justifications_as_entities": len(entity_justifications),
            "justification_antecedents": just_antecedent_tuples,
        },
        "optional_history_accounting": {
            "retracted_facts_in_source": len(facts_retracted_all),
            "retracted_facts_exported": sum(fact_breakdown["retracted"].values()),
            "retracted_facts_excluded": retracted_excluded,
            "justifications_in_source_for_exported_facts": sum(len(justs_by_fact.get(f["id"], [])) for f in facts),
            "justifications_inlined_losslessly_on_facts": justs_inlined,
            "justifications_materialized_as_entities": len(entity_justifications),
            "justifications_omitted": justs_omitted,
            "justifications_excluded_with_filtered_facts": justs_excluded_by_fact_filter,
        },
        "character_normalization": {
            "target_encoding": "7-bit printable ASCII (0x20..0x7E)",
            "records_touched": norm.records_touched,
            "replacements": dict(sorted(norm.char_counts.items())),
        },
        "statice_dump_forms": {
            "domain_forms": len(domains) - 1,
            "commit_domains_forms": 1,
            "relation_forms": len(relations),
            "index_forms": len(indexes),
            "entity_forms": len(entity_forms),
            "relation_data_forms": len(data_forms),
            "total_top_level_forms": len(domains) + len(relations) + len(indexes) + len(entity_forms) + len(data_forms),
        },
        "artifacts": {
            "schema_lisp": {
                "filename": schema_path.name,
                "bytes": schema_path.stat().st_size,
                "sha256": sha256_file(schema_path),
            },
            "statice_dump": {
                "filename": dump_path.name,
                "bytes": dump_path.stat().st_size,
                "sha256": sha256_file(dump_path),
                "under_15mb_lmfs_note": dump_path.stat().st_size < 15 * 1024 * 1024,
            },
        },
    }
    if simple_batches_info is not None:
        manifest["artifacts"]["simple_batches"] = simple_batches_info

    manifest_path = output_dir / manifest_filename
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return manifest


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Input Cartulary graph.jsonl path")
    parser.add_argument("output_dir", type=Path, help="Output directory (keep bulk outputs under ignored build/)")
    parser.add_argument("--package", default="NH-GRAPH", help="Target Lisp package name (default: NH-GRAPH)")
    parser.add_argument("--schema-name", default="NETHACK-ONTOLOGY", help="Target Statice schema name")
    parser.add_argument("--dump-name", default="nethack-ontology-full.dump", help="Output native Statice dump filename")
    parser.add_argument("--schema-filename", default="nethack-ontology-schema.lisp", help="Output Lisp schema filename")
    parser.add_argument("--manifest-filename", default="manifest.json", help="Output manifest JSON filename")
    parser.add_argument("--active-only", action="store_true", help="Exclude retracted facts (default includes all history)")
    parser.add_argument(
        "--justifications",
        choices=("auto", "inline", "entity", "omit"),
        default="auto",
        help="How to represent Cartulary justification records (default: auto)",
    )
    parser.add_argument("--max-entities", type=int, default=None, help="Optional representative subset entity limit")
    parser.add_argument("--seed-qid", action="append", default=None, help="Seed entity QID to force-include in subset")
    parser.add_argument("--emit-simple-batches", type=Path, default=None, help="Also emit Sol-compatible ASCII <=N-row batch file")
    parser.add_argument("--simple-batch-size", type=int, default=100, help="Max rows per batch for --emit-simple-batches")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    manifest = export_cartulary_to_statice(
        args.input,
        args.output_dir,
        package_name=args.package,
        schema_name=args.schema_name,
        dump_name=args.dump_name,
        schema_filename=args.schema_filename,
        manifest_filename=args.manifest_filename,
        include_retracted=not args.active_only,
        justifications_mode=args.justifications,
        max_entities=args.max_entities,
        seed_qids=args.seed_qid,
        simple_batches_path=args.emit_simple_batches,
        simple_batch_size=args.simple_batch_size,
    )
    print(json.dumps(manifest["artifacts"], indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
