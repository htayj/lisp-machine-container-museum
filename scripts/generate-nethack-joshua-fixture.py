#!/usr/bin/env python3
"""Generate and verify a reusable Symbolics Joshua fixture from a Cartulary graph.jsonl snapshot."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import sys
from typing import Iterable, Sequence


REPOSITORY = Path(__file__).resolve().parents[1]
DEFAULT_GRAPH_PATH = (
    REPOSITORY / "build" / "genera-computer-use" / "nethack-cartulary" / "graph.jsonl"
)
DEFAULT_DRAGON_ROWS_PATH = (
    REPOSITORY
    / "build"
    / "genera-computer-use"
    / "nethack-cartulary"
    / "dragon-rows.lisp"
)
DEFAULT_OUTPUT_PATH = REPOSITORY / "scripts" / "nethack-dragon-joshua.lisp"

DEFAULT_DRAGON_SLUGS: tuple[str, ...] = (
    "attack-cold",
    "attack-fire",
    "class-dragon",
    "cold-resistance",
    "fire-resistance",
    "mat-dragon-hide",
    "red-dragon",
    "red-dragon-scale-mail",
    "red-dragon-scales",
    "reflection",
    "silver-dragon",
    "silver-dragon-scales",
    "slot-suit",
)

PREDICATE_SIGNATURES: dict[str, tuple[str, str]] = {
    "blocks-attack": ("intrinsic", "attack"),
    "conveys-intrinsic": ("monster", "intrinsic"),
    "deals-attack": ("monster", "attack"),
    "equips-in-slot": ("item", "slot"),
    "grants-intrinsic": ("item", "intrinsic"),
    "made-of": ("item", "material"),
    "occupied-by": ("slot", "item"),
    "resistant-to": ("monster", "intrinsic"),
    "supertype": ("entity", "parent"),
}


@dataclass(frozen=True)
class EntityRow:
    qid: str
    slug: str
    canonical_name: str
    entity_type: str
    summary: str


@dataclass(frozen=True)
class FactRow:
    subject_qid: str
    subject_slug: str
    predicate: str
    object_qid: str
    object_slug: str
    source_ref: str


@dataclass(frozen=True)
class InducedSubgraph:
    cluster_id: str
    cluster_version: int | None
    last_commit: str | None
    graph_bytes: int
    graph_sha256: str
    entities: tuple[EntityRow, ...]
    facts: tuple[FactRow, ...]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def normalize_slug(qid_or_slug: str, cluster_id: str = "nethack-5") -> tuple[str, str]:
    if "#" in qid_or_slug:
        cluster, slug = qid_or_slug.split("#", 1)
        return f"{cluster}#{slug}", slug
    return f"{cluster_id}#{qid_or_slug}", qid_or_slug


def lisp_string_escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace('"', '\\"')


def load_induced_subgraph(
    graph_path: Path,
    selected_slugs: Sequence[str] = DEFAULT_DRAGON_SLUGS,
    allowed_predicates: Iterable[str] | None = None,
) -> InducedSubgraph:
    graph_bytes = graph_path.stat().st_size
    graph_sha256 = sha256_file(graph_path)

    cluster_id = "nethack-5"
    cluster_version: int | None = None
    last_commit: str | None = None
    raw_entities: dict[str, EntityRow] = {}
    raw_facts: list[tuple[str, str, str, str]] = []

    with graph_path.open("r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            record = json.loads(line)
            kind = record.get("record")
            if kind == "cluster":
                cluster_id = str(record.get("id") or cluster_id)
                version = record.get("version")
                cluster_version = int(version) if isinstance(version, int) else None
                commit = record.get("last_commit")
                last_commit = str(commit) if commit else None
            elif kind == "entity":
                qid = str(record["qid"])
                slug = str(record["slug"])
                raw_entities[qid] = EntityRow(
                    qid=qid,
                    slug=slug,
                    canonical_name=str(record.get("canonical_name") or slug),
                    entity_type=str(record.get("type") or "concept"),
                    summary=str(record.get("summary") or ""),
                )
            elif kind == "fact" and not record.get("retracted_at"):
                obj = record.get("object")
                if isinstance(obj, dict) and "entity" in obj:
                    raw_facts.append(
                        (
                            str(record["subject"]),
                            str(record["predicate"]),
                            str(obj["entity"]),
                            str(record.get("source_ref") or ""),
                        )
                    )

    target_qids: dict[str, str] = {}
    for item in selected_slugs:
        qid, slug = normalize_slug(item, cluster_id=cluster_id)
        if qid not in raw_entities:
            raise KeyError(f"Requested entity {qid!r} not found in {graph_path.name}")
        target_qids[qid] = slug

    predicate_filter = set(allowed_predicates) if allowed_predicates is not None else None
    entities = tuple(
        sorted((raw_entities[qid] for qid in target_qids), key=lambda row: row.slug)
    )

    seen_edges: set[tuple[str, str, str]] = set()
    facts_list: list[FactRow] = []
    for subj, pred, obj, source_ref in raw_facts:
        if subj not in target_qids or obj not in target_qids:
            continue
        if predicate_filter is not None and pred not in predicate_filter:
            continue
        edge_key = (subj, pred, obj)
        if edge_key in seen_edges:
            continue
        seen_edges.add(edge_key)
        facts_list.append(
            FactRow(
                subject_qid=subj,
                subject_slug=target_qids[subj],
                predicate=pred,
                object_qid=obj,
                object_slug=target_qids[obj],
                source_ref=source_ref,
            )
        )

    return InducedSubgraph(
        cluster_id=cluster_id,
        cluster_version=cluster_version,
        last_commit=last_commit,
        graph_bytes=graph_bytes,
        graph_sha256=graph_sha256,
        entities=entities,
        facts=tuple(facts_list),
    )


def tokenize_simple_sexp(source: str) -> list[str]:
    tokens: list[str] = []
    index = 0
    length = len(source)
    while index < length:
        ch = source[index]
        if ch.isspace():
            index += 1
        elif ch == ";":
            while index < length and source[index] != "\n":
                index += 1
        elif ch in ("(", ")"):
            tokens.append(ch)
            index += 1
        elif ch == '"':
            index += 1
            chars: list[str] = []
            while index < length:
                cur = source[index]
                if cur == "\\" and index + 1 < length:
                    chars.append(source[index + 1])
                    index += 2
                elif cur == '"':
                    index += 1
                    break
                else:
                    chars.append(cur)
                    index += 1
            tokens.append('"' + "".join(chars))
        else:
            start = index
            while index < length and not source[index].isspace() and source[index] not in ("(", ")"):
                index += 1
            tokens.append(source[start:index])
    return tokens


def parse_dragon_rows_lisp(rows_path: Path) -> tuple[set[tuple[str, str, str, str]], set[tuple[str, str, str, str]]]:
    tokens = tokenize_simple_sexp(rows_path.read_text(encoding="utf-8"))
    pos = 0

    def parse_node() -> object:
        nonlocal pos
        tok = tokens[pos]
        pos += 1
        if tok == "(":
            items: list[object] = []
            while tokens[pos] != ")":
                items.append(parse_node())
            pos += 1
            return items
        if tok.startswith('"'):
            return tok[1:]
        return tok

    parsed = parse_node()
    if not isinstance(parsed, list):
        raise ValueError(f"Expected top-level list in {rows_path.name}")

    entities: set[tuple[str, str, str, str]] = set()
    facts: set[tuple[str, str, str, str]] = set()
    for entry in parsed:
        if not isinstance(entry, list) or not entry:
            continue
        tag = entry[0]
        if tag == "entity":
            _, qid, name, etype, summary = entry
            entities.add((str(qid), str(name), str(etype), str(summary)))
        elif tag == "fact":
            _, subj, pred, obj, source_ref = entry
            facts.add((str(subj), str(pred), str(obj), str(source_ref)))
    return entities, facts


def verify_against_dragon_rows(subgraph: InducedSubgraph, rows_path: Path) -> None:
    expected_entities, expected_facts = parse_dragon_rows_lisp(rows_path)
    actual_entities = {
        (e.qid, e.canonical_name, e.entity_type, e.summary) for e in subgraph.entities
    }
    actual_facts = {
        (f.subject_qid, f.predicate, f.object_qid, f.source_ref) for f in subgraph.facts
    }
    if actual_entities != expected_entities:
        missing = expected_entities - actual_entities
        extra = actual_entities - expected_entities
        raise AssertionError(f"Entity mismatch vs {rows_path.name}: missing={missing}, extra={extra}")
    if actual_facts != expected_facts:
        missing = expected_facts - actual_facts
        extra = actual_facts - expected_facts
        raise AssertionError(f"Fact mismatch vs {rows_path.name}: missing={missing}, extra={extra}")


def evaluate_reference_oracle(subgraph: InducedSubgraph) -> dict[str, object]:
    by_pred: dict[str, set[tuple[str, str]]] = {}
    for fact in subgraph.facts:
        by_pred.setdefault(fact.predicate, set()).add(
            (fact.subject_slug, fact.object_slug)
        )

    def derive_forward(active_blocks: set[tuple[str, str]]) -> tuple[
        dict[tuple[str, str], list[tuple[str, str, str]]],
        dict[tuple[str, str], list[tuple[str, str, str]]],
    ]:
        armor_blocks: dict[tuple[str, str], list[tuple[str, str, str]]] = {}
        for armor, intrinsic in sorted(by_pred.get("grants-intrinsic", set())):
            for intr2, attack in sorted(active_blocks):
                if intrinsic == intr2:
                    armor_blocks.setdefault((armor, attack), []).append(
                        (armor, intrinsic, attack)
                    )

        counters_dragon: dict[tuple[str, str], list[tuple[str, str, str]]] = {}
        for armor, slot in sorted(by_pred.get("equips-in-slot", set())):
            if slot != "slot-suit":
                continue
            for (arm2, attack) in sorted(armor_blocks):
                if arm2 != armor:
                    continue
                for dragon, cls in sorted(by_pred.get("supertype", set())):
                    if cls != "class-dragon":
                        continue
                    if (dragon, attack) in by_pred.get("deals-attack", set()):
                        counters_dragon.setdefault((armor, dragon), []).append(
                            (armor, dragon, attack)
                        )
        return armor_blocks, counters_dragon

    base_blocks = set(by_pred.get("blocks-attack", set()))
    armor_blocks, counters_dragon = derive_forward(base_blocks)

    red_counters = sorted(
        armor for (armor, dragon) in counters_dragon if dragon == "red-dragon"
    )
    silver_counters = sorted(
        armor for (armor, dragon) in counters_dragon if dragon == "silver-dragon"
    )
    universal_suits = sorted(set(red_counters) & set(silver_counters))

    edible_self_defense: list[tuple[str, str]] = []
    for dragon, cls in sorted(by_pred.get("supertype", set())):
        if cls != "class-dragon":
            continue
        for dr2, attack in sorted(by_pred.get("deals-attack", set())):
            if dr2 != dragon:
                continue
            for dr3, intrinsic in sorted(by_pred.get("conveys-intrinsic", set())):
                if dr3 == dragon and (intrinsic, attack) in base_blocks:
                    edible_self_defense.append((dragon, attack))

    # Non-monotonic LTMS retraction check: unjustify [blocks-attack reflection attack-cold]
    retracted_blocks = base_blocks - {("reflection", "attack-cold")}
    _, retracted_counters = derive_forward(retracted_blocks)
    retracted_silver_counters = sorted(
        armor for (armor, dragon) in retracted_counters if dragon == "silver-dragon"
    )
    retracted_red_counters = sorted(
        armor for (armor, dragon) in retracted_counters if dragon == "red-dragon"
    )

    return {
        "entity_count": len(subgraph.entities),
        "fact_count": len(subgraph.facts),
        "premise_count": len(subgraph.entities) + len(subgraph.facts),
        "armor_blocks_attack": sorted(armor_blocks.keys()),
        "counters_red_dragon": red_counters,
        "counters_silver_dragon": silver_counters,
        "universal_dragon_armor": universal_suits,
        "edible_dragon_self_defense": sorted(set(edible_self_defense)),
        "negative_controls": {
            "red_scales_block_cold": ("red-dragon-scales", "attack-cold") in armor_blocks,
            "red_scale_mail_blocks_cold": ("red-dragon-scale-mail", "attack-cold") in armor_blocks,
            "red_scales_counter_silver_dragon": ("red-dragon-scales", "silver-dragon") in counters_dragon,
            "silver_dragon_corpse_blocks_cold": any(
                d == "silver-dragon" for (d, _) in edible_self_defense
            ),
        },
        "ltms_retraction": {
            "after_unjustify_reflection_cold_silver_counters": retracted_silver_counters,
            "after_unjustify_reflection_cold_red_counters": retracted_red_counters,
        },
    }


def render_joshua_fixture(subgraph: InducedSubgraph) -> str:
    observed_predicates = sorted({fact.predicate for fact in subgraph.facts})
    lines: list[str] = [
        ";;; -*- Mode: Joshua; Syntax: Joshua; Package: (nethack-joshua :use (joshua scl)); Base: 10; Lowercase: Yes -*-",
        ";;;",
        ";;; NetHack 5.0.0 dragon scale resistance and breath-counter inference fixture for Symbolics Joshua.",
        f";;; Source graph snapshot: Cartulary cluster {subgraph.cluster_id}"
        + (f" version {subgraph.cluster_version}" if subgraph.cluster_version is not None else "")
        + (f" commit {subgraph.last_commit}" if subgraph.last_commit else ""),
        f";;; Pinned graph.jsonl ({subgraph.graph_bytes} bytes) SHA-256: {subgraph.graph_sha256}",
        f";;; Induced subgraph: {len(subgraph.entities)} entities, {len(subgraph.facts)} entity-valued facts ({len(subgraph.entities) + len(subgraph.facts)} premises).",
        "",
        "(defpackage nethack-joshua",
        '  (:nicknames "NHJ")',
        '  (:use "JOSHUA" "SCL"))',
        "",
        '(in-package "NETHACK-JOSHUA")',
        "",
        ";;; 1. Base ontology predicates (LTMS-backed so forward derivations carry",
        ";;;    explicit truth-maintenance clauses for EXPLAIN, GRAPH-TMS-SUPPORT,",
        ";;;    and non-monotonic UNJUSTIFY retraction).",
        "",
        "(define-predicate nh-entity (entity kind label)",
        "  (no-variables-in-data-mixin ltms:ltms-predicate-model))",
        "",
    ]

    for pred in observed_predicates:
        arg1, arg2 = PREDICATE_SIGNATURES.get(pred, ("subject", "object"))
        lines.append(f"(define-predicate {pred} ({arg1} {arg2})")
        lines.append("  (no-variables-in-data-mixin ltms:ltms-predicate-model))")
        lines.append("")

    lines.extend(
        [
            ";;; 2. Derived predicates: two forward RETE + LTMS predicates and two",
            ";;;    demand-driven backward goal-chaining predicates.",
            "",
            "(define-predicate armor-blocks-attack (armor attack)",
            "  (no-variables-in-data-mixin ltms:ltms-predicate-model))",
            "",
            "(define-predicate counters-dragon-breath (armor dragon)",
            "  (no-variables-in-data-mixin ltms:ltms-predicate-model))",
            "",
            "(define-predicate universal-dragon-armor (armor)",
            "  (no-variables-in-data-mixin default-predicate-model))",
            "",
            "(define-predicate corpse-blocks-own-breath (dragon attack)",
            "  (no-variables-in-data-mixin default-predicate-model))",
            "",
            ";;; 3. Forward RETE join rules (populate LTMS justification clauses).",
            "",
            "(defrule armor-intrinsic-defense (:forward)",
            "  IF [and [grants-intrinsic ?armor ?intrinsic]",
            "          [blocks-attack ?intrinsic ?attack]]",
            "  THEN [armor-blocks-attack ?armor ?attack])",
            "",
            "(defrule suit-counters-dragon (:forward)",
            "  IF [and [equips-in-slot ?armor slot-suit]",
            "          [armor-blocks-attack ?armor ?attack]",
            "          [supertype ?dragon class-dragon]",
            "          [deals-attack ?dragon ?attack]]",
            "  THEN [counters-dragon-breath ?armor ?dragon])",
            "",
            ";;; 4. Backward goal-driven rules (derived on ASK, not stored in database).",
            "",
            "(defrule universal-dragon-suit (:backward)",
            "  IF [and [counters-dragon-breath ?armor red-dragon]",
            "          [counters-dragon-breath ?armor silver-dragon]]",
            "  THEN [universal-dragon-armor ?armor])",
            "",
            "(defrule edible-dragon-self-defense (:backward)",
            "  IF [and [supertype ?dragon class-dragon]",
            "          [deals-attack ?dragon ?attack]",
            "          [conveys-intrinsic ?dragon ?intrinsic]",
            "          [blocks-attack ?intrinsic ?attack]]",
            "  THEN [corpse-blocks-own-breath ?dragon ?attack])",
            "",
            ";;; 5. Pinned Cartulary nethack-5 subgraph assertion.",
            "",
            "(defparameter *nethack-dragon-entity-rows*",
            "  '(",
        ]
    )

    for entity in subgraph.entities:
        lines.append(
            f'    ({entity.slug} {entity.entity_type} "{lisp_string_escape(entity.canonical_name)}")'
        )
    lines.extend(
        [
            "    ))",
            "",
            "(defun assert-nethack-dragon-graph (&key (clear-database t))",
            "  (when clear-database",
            "    (clear t nil))",
        ]
    )

    for entity in subgraph.entities:
        lines.append(
            f'  (tell [nh-entity {entity.slug} {entity.entity_type} "{lisp_string_escape(entity.canonical_name)}"] :justification :premise)'
        )
    for fact in subgraph.facts:
        lines.append(
            f"  (tell [{fact.predicate} {fact.subject_slug} {fact.object_slug}] :justification :premise)"
        )

    total_premises = len(subgraph.entities) + len(subgraph.facts)
    lines.extend(
        [
            f"  (list :premises {total_premises}",
            "        :armor-blocks (length (query-armor-blocks-attack))",
            "        :dragon-counters (length (query-counters-dragon))))",
            "",
            ";;; 6. Deterministic query, canonical-lookup, explanation, and negative-control helpers.",
            "",
            "(defun sort-symbol-pairs (pairs)",
            "  (sort (copy-list pairs)",
            "        #'(lambda (a b)",
            "            (or (string-lessp (symbol-name (first a)) (symbol-name (first b)))",
            "                (and (string-equal (symbol-name (first a)) (symbol-name (first b)))",
            "                     (string-lessp (symbol-name (second a)) (symbol-name (second b))))))))",
            "",
            "(defun canonical-belief (pattern)",
            "  (let ((found nil))",
            "    (ask pattern",
            "         #'(lambda (derivation)",
            "             (let ((db-pred (ask-database-predication derivation)))",
            "               (when (predicationp db-pred)",
            "                 (setq found db-pred))))",
            "         :do-backward-rules nil",
            "         :do-questions nil)",
            "    found))",
            "",
            "(defun query-armor-blocks-attack ()",
            "  (let ((acc nil))",
            "    (ask [armor-blocks-attack ?armor ?attack]",
            "         #'(lambda (ignore)",
            "             (ignore ignore)",
            "             (pushnew (list ?armor ?attack) acc :test #'equal)))",
            "    (sort-symbol-pairs acc)))",
            "",
            "(defun query-counters-dragon (&optional dragon)",
            "  (let ((acc nil))",
            "    (ask [counters-dragon-breath ?armor ?dragon]",
            "         #'(lambda (ignore)",
            "             (ignore ignore)",
            "             (if dragon",
            "                 (when (eq ?dragon dragon)",
            "                   (pushnew ?armor acc :test #'eq))",
            "                 (pushnew (list ?armor ?dragon) acc :test #'equal))))",
            "    (if dragon",
            "        (sort acc #'string-lessp :key #'symbol-name)",
            "        (sort-symbol-pairs acc))))",
            "",
            "(defun query-universal-dragon-armor (&key (do-backward-rules t))",
            "  (let ((acc nil))",
            "    (ask [universal-dragon-armor ?armor]",
            "         #'(lambda (ignore)",
            "             (ignore ignore)",
            "             (pushnew ?armor acc :test #'eq))",
            "         :do-backward-rules do-backward-rules)",
            "    (sort acc #'string-lessp :key #'symbol-name)))",
            "",
            "(defun query-edible-dragon-self-defense ()",
            "  (let ((acc nil))",
            "    (ask [corpse-blocks-own-breath ?dragon ?attack]",
            "         #'(lambda (ignore)",
            "             (ignore ignore)",
            "             (pushnew (list ?dragon ?attack) acc :test #'equal)))",
            "    (sort-symbol-pairs acc)))",
            "",
            "(defun belief-holds-p (pattern &key (do-backward-rules t))",
            "  (let ((matched nil))",
            "    (ask pattern",
            "         #'(lambda (ignore)",
            "             (ignore ignore)",
            "             (setq matched t))",
            "         :do-backward-rules do-backward-rules",
            "         :do-questions nil)",
            "    matched))",
            "",
            "(defun justification-tree (predication &optional (depth 3))",
            "  (when (and (predicationp predication) (> depth 0))",
            "    (let ((just (current-justification predication)))",
            "      (if (null just)",
            "          (list (predication-statement predication) :unjustified)",
            "          (multiple-value-bind (mnemonic supportee true-sup false-sup unknown-sup)",
            "              (destructure-justification just)",
            "            (ignore supportee)",
            "            (let ((children (append true-sup false-sup unknown-sup)))",
            "              (if (or (null children) (<= depth 1))",
            "                  (list (predication-statement predication) mnemonic)",
            "                  (list (predication-statement predication)",
            "                        mnemonic",
            "                        (mapcar #'(lambda (child)",
            "                                    (justification-tree child (1- depth)))",
            "                                children)))))))))",
            "",
            "(defun explain-silver-dragon-counter (&optional (depth 3) (stream *standard-output*))",
            "  (let ((belief (canonical-belief [counters-dragon-breath silver-dragon-scales silver-dragon])))",
            "    (when belief",
            "      (explain belief depth stream)",
            "      belief)))",
            "",
            "(defun graph-silver-dragon-support ()",
            "  (let ((belief (canonical-belief [counters-dragon-breath silver-dragon-scales silver-dragon])))",
            "    (when belief",
            "      (graph-tms-support belief)",
            "      belief)))",
            "",
            "(defun verify-nethack-dragon-inference (&optional report-pathname)",
            "  (let* ((load-summary (assert-nethack-dragon-graph :clear-database t))",
            "         (armor-blocks (query-armor-blocks-attack))",
            "         (vs-red (query-counters-dragon 'red-dragon))",
            "         (vs-silver (query-counters-dragon 'silver-dragon))",
            "         (universal-data-only (query-universal-dragon-armor :do-backward-rules nil))",
            "         (universal-backward (query-universal-dragon-armor :do-backward-rules t))",
            "         (edible-defense (query-edible-dragon-self-defense))",
            "         (neg-red-scales-cold (belief-holds-p [armor-blocks-attack red-dragon-scales attack-cold]))",
            "         (neg-red-mail-cold (belief-holds-p [armor-blocks-attack red-dragon-scale-mail attack-cold]))",
            "         (neg-red-scales-silver (belief-holds-p [counters-dragon-breath red-dragon-scales silver-dragon]))",
            "         (neg-silver-corpse (belief-holds-p [corpse-blocks-own-breath silver-dragon attack-cold]))",
            "         (silver-belief (canonical-belief [counters-dragon-breath silver-dragon-scales silver-dragon]))",
            "         (proof-tree (justification-tree silver-belief 3))",
            "         (explanation-text",
            "           (scl:condition-case (err)",
            "               (with-output-to-string (s)",
            "                 (explain-silver-dragon-counter 3 s))",
            "             (error (format nil \"STREAM-EXPLAIN-ERROR: ~A\" err))))",
            "         (refl-cold (canonical-belief [blocks-attack reflection attack-cold]))",
            "         (after-unjustify-silver nil)",
            "         (after-unjustify-red nil)",
            "         (after-unjustify-universal nil)",
            "         (after-retell-silver nil)",
            "         (after-retell-universal nil))",
            "    (unjustify refl-cold)",
            "    (setq after-unjustify-silver (query-counters-dragon 'silver-dragon)",
            "          after-unjustify-red (query-counters-dragon 'red-dragon)",
            "          after-unjustify-universal (query-universal-dragon-armor :do-backward-rules t))",
            "    (tell [blocks-attack reflection attack-cold] :justification :premise)",
            "    (setq after-retell-silver (query-counters-dragon 'silver-dragon)",
            "          after-retell-universal (query-universal-dragon-armor :do-backward-rules t))",
            "    (let* ((ok (and (equal armor-blocks",
            "                           '((red-dragon-scale-mail attack-fire)",
            "                             (red-dragon-scales attack-fire)",
            "                             (silver-dragon-scales attack-cold)",
            "                             (silver-dragon-scales attack-fire)))",
            "                    (equal vs-red '(red-dragon-scale-mail red-dragon-scales silver-dragon-scales))",
            "                    (equal vs-silver '(silver-dragon-scales))",
            "                    (null universal-data-only)",
            "                    (equal universal-backward '(silver-dragon-scales))",
            "                    (equal edible-defense '((red-dragon attack-fire)))",
            "                    (null neg-red-scales-cold)",
            "                    (null neg-red-mail-cold)",
            "                    (null neg-red-scales-silver)",
            "                    (null neg-silver-corpse)",
            "                    (null after-unjustify-silver)",
            "                    (equal after-unjustify-red",
            "                           '(red-dragon-scale-mail red-dragon-scales silver-dragon-scales))",
            "                    (null after-unjustify-universal)",
            "                    (equal after-retell-silver '(silver-dragon-scales))",
            "                    (equal after-retell-universal '(silver-dragon-scales))))",
            "           (report",
            "             (list :status (if ok :pass :fail)",
            "                   :load-summary load-summary",
            "                   :armor-blocks-attack armor-blocks",
            "                   :counters-red-dragon vs-red",
            "                   :counters-silver-dragon vs-silver",
            "                   :universal-data-only universal-data-only",
            "                   :universal-backward universal-backward",
            "                   :edible-self-defense edible-defense",
            "                   :negative-controls",
            "                   (list :red-scales-cold neg-red-scales-cold",
            "                         :red-mail-cold neg-red-mail-cold",
            "                         :red-scales-silver-dragon neg-red-scales-silver",
            "                         :silver-dragon-corpse-cold neg-silver-corpse)",
            "                   :ltms-retraction",
            "                   (list :after-unjustify-silver after-unjustify-silver",
            "                         :after-unjustify-red after-unjustify-red",
            "                         :after-unjustify-universal after-unjustify-universal",
            "                         :after-retell-silver after-retell-silver",
            "                         :after-retell-universal after-retell-universal)",
            "                   :proof-tree proof-tree",
            "                   :explanation explanation-text)))",
            "      (when report-pathname",
            "        (with-open-file (out report-pathname :direction :output :if-exists :new-version)",
            "          (let ((*print-pretty* t)",
            "                (*print-length* nil)",
            "                (*print-level* nil))",
            "            (prin1 report out)",
            "            (terpri out))))",
            "      report)))",
            "",
        ]
    )
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate a Symbolics Joshua NetHack fixture from Cartulary graph.jsonl."
    )
    parser.add_argument(
        "--graph",
        type=Path,
        default=DEFAULT_GRAPH_PATH,
        help="Path to Cartulary graph.jsonl snapshot.",
    )
    parser.add_argument(
        "--verify-rows",
        type=Path,
        default=None,
        help="Optional dragon-rows.lisp S-expression file to cross-check exact entity/fact parity.",
    )
    parser.add_argument(
        "--entity",
        dest="entities",
        action="append",
        default=None,
        help="Entity slug or QID to include in the induced subgraph (repeatable).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="Destination .lisp path for the generated Joshua module.",
    )
    parser.add_argument(
        "--check-oracle",
        action="store_true",
        help="Evaluate and print the reference Python inference oracle as JSON.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    slugs = tuple(args.entities) if args.entities else DEFAULT_DRAGON_SLUGS
    subgraph = load_induced_subgraph(args.graph, selected_slugs=slugs)
    if args.verify_rows is not None:
        verify_against_dragon_rows(subgraph, args.verify_rows)

    rendered = render_joshua_fixture(subgraph)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(rendered, encoding="utf-8")

    if args.check_oracle:
        oracle = evaluate_reference_oracle(subgraph)
        oracle["output_bytes"] = len(rendered.encode("utf-8"))
        oracle["output_sha256"] = hashlib.sha256(rendered.encode("utf-8")).hexdigest()
        oracle["graph_sha256"] = subgraph.graph_sha256
        print(json.dumps(oracle, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
