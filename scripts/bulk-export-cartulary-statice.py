#!/usr/bin/env python3
"""Prepare bounded ASCII Common Lisp data for the live Statice importer."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

FIELD_SIZE = 700
MAX_FIELD_SIZE = 1000
SHARD_SIZE = 2000
FORMAT = "statice-bulk-v1"


def canonical(value):
    return json.dumps(value, ensure_ascii=True, allow_nan=False, sort_keys=True,
                      separators=(",", ":"))


def plain(value):
    if value is None:
        return ""
    if not isinstance(value, str):
        raise ValueError(f"expected text, got {value!r}")
    return "".join(c if 32 <= ord(c) < 127 else canonical(c)[1:-1] for c in value)


def lisp(value):
    if isinstance(value, str):
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
    if isinstance(value, bool):
        return "t" if value else "nil"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, (list, tuple)):
        return "(" + " ".join(map(lisp, value)) + ")"
    raise TypeError(value)


def chunks(record_key, field, value, extra):
    for offset in range(FIELD_SIZE, len(value), FIELD_SIZE):
        key = f"{record_key}/{field}/{offset // FIELD_SIZE}"
        extra.append(("record", key, 0, "continuation", record_key,
                      field, value[offset:offset+FIELD_SIZE], 1))
    return value[:FIELD_SIZE], max(1, (len(value) + FIELD_SIZE - 1) // FIELD_SIZE)


def project(record, ordinal):
    category = record["record"]
    identity = (record.get("qid") or record.get("id") or record.get("slug")
                or record.get("type"))
    if not identity:
        raise ValueError(f"line {ordinal}: {category} has no identity")
    record_key = f"{category}:{identity}"
    extra = []
    raw, raw_parts = chunks(record_key, "json", canonical(record), extra)
    if category == "entity":
        row = ("node", identity, ordinal, plain(record["canonical_name"]),
               plain(record["type"]), plain(record["summary"]),
               plain(record["meta_kind"]), record["is_stub"], raw, raw_parts)
    elif category == "fact":
        obj = record["object"]
        target = text = ""
        number = 0
        boolean = False
        if set(obj) == {"entity"}:
            kind = "entity"
            target = obj["entity"]
        elif obj == {"absent": True}:
            kind = "absent"
        elif set(obj) == {"datatype", "literal"}:
            kind = obj["datatype"]
            value = obj["literal"]
            if kind == "string" and isinstance(value, str):
                kind = "text"
                text = canonical(value)[1:-1]
            elif kind == "integer" and type(value) is int:
                number = value
            elif kind == "boolean" and type(value) is bool:
                boolean = value
            else:
                raise ValueError(f"unsupported literal on line {ordinal}: {obj!r}")
        else:
            raise ValueError(f"unsupported object on line {ordinal}: {obj!r}")
        text, text_parts = chunks(record_key, "text", text, extra)
        anchors, anchor_parts = chunks(record_key, "anchors", canonical(record["anchor_ids"]), extra)
        properties, property_parts = chunks(
            record_key, "properties", canonical(record.get("properties", {})), extra
        )
        row = ("assertion", identity, ordinal, record["subject"], target,
               plain(record["predicate"]), plain(record["status"]), kind,
               text, text_parts, number, boolean, plain(record["source_ref"]),
               anchors, anchor_parts, properties, property_parts, raw, raw_parts)
    else:
        owner = record.get("fact_id", "")
        row = ("record", record_key, ordinal, category, owner, "json", raw, raw_parts)
    return row, extra


def prepare(source, destination):
    raw = source.read_bytes()
    groups = {"entity": [], "fact": [], "metadata": []}
    originals = Counter()
    ids = set()
    entity_ids = set()
    facts = set()
    endpoints = []
    justification_owners = []
    for ordinal, line in enumerate(raw.splitlines(), 1):
        record = json.loads(line)
        category = record["record"]
        originals[category] += 1
        row, extra = project(record, ordinal)
        group = category if category in ("entity", "fact") else "metadata"
        if category == "entity":
            entity_ids.add(record["qid"])
        elif category == "fact":
            endpoints.append((record["id"], record["subject"], (record["object"] or {}).get("entity")))
            facts.add(record["id"])
        elif category == "justification":
            justification_owners.append(record["fact_id"])
        for item in (row, *extra):
            key = item[:2]
            for field in item:
                if isinstance(field, str) and (
                    not field.isascii() or len(field) > MAX_FIELD_SIZE
                ):
                    raise ValueError(f"line {ordinal}: unsupported string field in {key}")
            if key in ids:
                raise ValueError(f"duplicate record: {key}")
            ids.add(key)
            groups[group].append(item)
    for fact, subject, target in endpoints:
        if subject not in entity_ids or (target is not None and target not in entity_ids):
            raise ValueError(f"dangling endpoint in {fact}: {subject}, {target}")
    if missing := set(justification_owners) - facts:
        raise ValueError(f"unknown facts in justifications: {sorted(missing)}")

    destination.mkdir(parents=True, exist_ok=True)
    shards = []
    counts = Counter()
    for rows in groups.values():
        counts.update(row[0] for row in rows)
        for offset in range(0, len(rows), SHARD_SIZE):
            batch = rows[offset:offset + SHARD_SIZE]
            name = f"bulk-data-{len(shards):03d}.lisp"
            path = destination / name
            path.write_text("".join(lisp(row) + "\n" for row in batch), encoding="ascii")
            shards.append((name, len(batch)))
    source_digest = sha256(raw).hexdigest()
    totals = [counts[name] for name in ("node", "assertion", "record")]
    manifest = [FORMAT, source_digest, shards, totals]
    (destination / "bulk-manifest.lisp").write_text(lisp(manifest) + "\n", encoding="ascii")
    (destination / "bulk-metadata.json").write_text(json.dumps({
        "format": FORMAT,
        "input_sha256": source_digest,
        "snapshot_records": dict(originals),
        "persisted_rows": dict(counts),
        "fragments_after_first": sum(totals) - sum(originals.values()),
        "shards": {name: {"rows": count, "sha256": sha256((destination / name).read_bytes()).hexdigest()}
                   for name, count in shards},
    }, indent=2, sort_keys=True) + "\n", encoding="ascii")
    print(f"{sum(totals)} rows in {len(shards)} shards; {sum(originals.values())} source rows")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    prepare(args.snapshot, args.destination)


if __name__ == "__main__":
    main()
