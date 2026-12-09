#!/usr/bin/env python3
"""Generate compact full-corpus Joshua 237 data and SIMH .tap tape from Cartulary graph.jsonl.

Filters out all retracted facts (recording all retracted fact IDs for negative-control
verification in Joshua), emits strictly 7-bit printable ASCII typed rows for
scripts/nethack-full-joshua-loader.lisp, and optionally packages the loader + data into
a multi-member V7 TAR wrapped in a SIMH .tap tape for an isolated XL1200 Genera 8.3 guest.
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import io
import json
from pathlib import Path
import struct
import tarfile
from typing import Any


REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_LOADER = REPO_ROOT / "scripts" / "nethack-full-joshua-loader.lisp"

ASCII_REPLACEMENTS = {
    "\u2014": "--",
    "\u2013": "-",
    "\u2018": "'",
    "\u2019": "'",
    "\u201c": '"',
    "\u201d": '"',
    "\u2026": "...",
    "\u00a0": " ",
    "\r": " ",
    "\n": " ",
    "\t": " ",
}


def normalize_ascii(text: str, counts: collections.Counter[str]) -> str:
    if text.isascii() and all(32 <= ord(c) <= 126 for c in text):
        return text
    out = []
    for ch in text:
        code = ord(ch)
        if 32 <= code <= 126:
            out.append(ch)
        elif ch in ASCII_REPLACEMENTS:
            rep = ASCII_REPLACEMENTS[ch]
            counts[f"U+{code:04X}->{rep}"] += 1
            out.append(rep)
        else:
            esc = f"\\u{code:04X}"
            counts[f"U+{code:04X}->{esc}"] += 1
            out.append(esc)
    res = "".join(out)
    assert res.isascii() and all(32 <= ord(c) <= 126 for c in res)
    return res


def lisp_str(text: str) -> str:
    assert text.isascii()
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def make_v7_tar_multi(members: list[tuple[str, bytes]], block_group: int = 10240) -> bytes:
    """Create a multi-member V7 TAR archive padded to 10,240-byte tape block group."""
    body = bytearray()
    for name, payload in members:
        header = bytearray(512)
        fields = [
            (0, name),
            (100, "0000644"),
            (108, "0000000"),
            (116, "0000000"),
            (124, f"{len(payload):011o}"),
            (136, "00000000000"),
            (148, "        "),
        ]
        for offset, text in fields:
            raw = text.encode("ascii")
            header[offset : offset + len(raw)] = raw
        checksum = sum(header)
        chk = f"{checksum:06o}".encode("ascii")
        header[148 : 148 + len(chk)] = chk
        header[154:156] = b"\0 "
        pad_512 = (-len(payload)) % 512
        body.extend(header)
        body.extend(payload)
        body.extend(bytes(pad_512))
    body.extend(bytes(1024))  # two zero 512-byte EOF blocks
    rec_pad = (-len(body)) % block_group
    body.extend(bytes(rec_pad))
    tar_bytes = bytes(body)

    with tarfile.open(fileobj=io.BytesIO(tar_bytes), mode="r:") as tf:
        extracted_names = tf.getnames()
        assert extracted_names == [m[0] for m in members]
        for (expected_name, expected_payload), member in zip(members, tf.getmembers()):
            assert member.name == expected_name
            assert tf.extractfile(member).read() == expected_payload
    return tar_bytes


def wrap_simh_tap(tar_bytes: bytes, record_size: int = 10240) -> bytes:
    assert len(tar_bytes) % record_size == 0
    out = bytearray()
    rec_hdr = struct.pack("<I", record_size)
    for start in range(0, len(tar_bytes), record_size):
        out.extend(rec_hdr)
        out.extend(tar_bytes[start : start + record_size])
        out.extend(rec_hdr)
    out.extend(struct.pack("<II", 0, 0xFFFFFFFF))
    return bytes(out)


def generate_joshua_full(
    snapshot_path: Path,
    output_dir: Path,
    *,
    loader_path: Path = DEFAULT_LOADER,
    data_filename: str = "nh-full-facts.data",
    tap_filename: str | None = "nethack-full-joshua.tap",
    max_active_facts: int | None = None,
) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    norm_counts: collections.Counter[str] = collections.Counter()

    cluster_id = "nethack-5"
    cluster_version = 0
    entities_by_qid: dict[str, dict[str, Any]] = {}
    active_facts: list[dict[str, Any]] = []
    retracted_ids: list[str] = []

    with snapshot_path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            rec = obj["record"]
            if rec == "cluster":
                cluster_id = str(obj["id"])
                cluster_version = int(obj["version"])
            elif rec == "entity":
                entities_by_qid[obj["qid"]] = obj
            elif rec == "fact":
                if obj["status"] == "active" and obj.get("retracted_at") is None:
                    active_facts.append(obj)
                else:
                    retracted_ids.append(str(obj["id"]))

    entities = sorted(entities_by_qid.values(), key=lambda e: e["slug"])
    qid_to_slug = {e["qid"]: e["slug"] for e in entities}

    active_facts.sort(key=lambda x: (qid_to_slug[x["subject"]], x["predicate"], x["id"]))
    if max_active_facts is not None:
        active_facts = active_facts[:max_active_facts]
    retracted_ids.sort()

    kind_counts: collections.Counter[str] = collections.Counter()
    bool_true = 0
    bool_false = 0
    rows: list[str] = []

    for e in entities:
        slug = e["slug"]
        etype = e["type"]
        label = normalize_ascii(str(e["canonical_name"]), norm_counts)
        rows.append(f"(:e {slug} {etype} {lisp_str(label)})")

    for fact in active_facts:
        fid = normalize_ascii(str(fact["id"]), norm_counts)
        subj = qid_to_slug[fact["subject"]]
        pred = fact["predicate"]
        obj = fact["object"]
        if "entity" in obj:
            targ = qid_to_slug[obj["entity"]]
            rows.append(f"(:r {subj} {pred} {targ} {lisp_str(fid)})")
            kind_counts["ref"] += 1
        elif obj == {"absent": True}:
            rows.append(f"(:a {subj} {pred} {lisp_str(fid)})")
            kind_counts["absent"] += 1
        elif "literal" in obj:
            dt = obj["datatype"]
            val = obj["literal"]
            if dt == "string":
                sval = normalize_ascii(str(val), norm_counts)
                rows.append(f"(:s {subj} {pred} {lisp_str(sval)} {lisp_str(fid)})")
                kind_counts["string"] += 1
            elif dt == "integer":
                assert isinstance(val, int) and not isinstance(val, bool)
                rows.append(f"(:i {subj} {pred} {val} {lisp_str(fid)})")
                kind_counts["integer"] += 1
            elif dt == "boolean":
                assert isinstance(val, bool)
                if val:
                    bool_true += 1
                else:
                    bool_false += 1
                rows.append(f"(:b {subj} {pred} {'T' if val else 'NIL'} {lisp_str(fid)})")
                kind_counts["boolean"] += 1
            else:
                raise ValueError(f"Unsupported datatype {dt!r} on fact {fid}")
        else:
            raise ValueError(f"Unsupported fact object {obj!r} on fact {fid}")

    retracted_list_str = " ".join(lisp_str(rid) for rid in retracted_ids)
    manifest_line = (
        f'(:manifest :cluster {lisp_str(cluster_id)} :version {cluster_version} '
        f':entities {len(entities)} :active-facts {len(active_facts)} '
        f':retracted-filtered {len(retracted_ids)} '
        f':ref {kind_counts["ref"]} :string {kind_counts["string"]} '
        f':integer {kind_counts["integer"]} :boolean {kind_counts["boolean"]} '
        f':absent {kind_counts["absent"]} '
        f':retracted-ids ({retracted_list_str}))'
    )

    data_path = output_dir / data_filename
    with data_path.open("w", encoding="ascii", newline="\n") as out:
        out.write(manifest_line + "\n")
        for r in rows:
            out.write(r + "\n")

    artifacts: dict[str, Any] = {
        "loader_lisp": {
            "filename": loader_path.name,
            "bytes": loader_path.stat().st_size,
            "sha256": sha256_file(loader_path),
        },
        "data_file": {
            "filename": data_path.name,
            "bytes": data_path.stat().st_size,
            "sha256": sha256_file(data_path),
        },
    }

    if tap_filename:
        loader_bytes = loader_path.read_bytes()
        data_bytes = data_path.read_bytes()
        tar_bytes = make_v7_tar_multi([
            (loader_path.name, loader_bytes),
            (data_path.name, data_bytes),
        ])
        tap_bytes = wrap_simh_tap(tar_bytes)
        tap_path = output_dir / tap_filename
        tap_path.write_bytes(tap_bytes)
        artifacts["simh_tap"] = {
            "filename": tap_path.name,
            "bytes": tap_path.stat().st_size,
            "sha256": sha256_file(tap_path),
            "tar_members": [loader_path.name, data_path.name],
        }

    manifest = {
        "source_snapshot": {
            "filename": snapshot_path.name,
            "bytes": snapshot_path.stat().st_size,
            "sha256": sha256_file(snapshot_path),
        },
        "cluster": cluster_id,
        "version": cluster_version,
        "counts": {
            "entities": len(entities),
            "active_facts": len(active_facts),
            "retracted_filtered": len(retracted_ids),
            "ref": kind_counts["ref"],
            "string": kind_counts["string"],
            "integer": kind_counts["integer"],
            "boolean": kind_counts["boolean"],
            "boolean_true": bool_true,
            "boolean_false": bool_false,
            "absent": kind_counts["absent"],
        },
        "character_normalization": dict(sorted(norm_counts.items())),
        "artifacts": artifacts,
    }
    (output_dir / "joshua-full-manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return manifest


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("snapshot", type=Path, help="Input graph.jsonl snapshot")
    p.add_argument("output_dir", type=Path, help="Private output directory under build/")
    p.add_argument("--loader", type=Path, default=DEFAULT_LOADER, help="Joshua loader Lisp source")
    p.add_argument("--data-filename", default="nh-full-facts.data")
    p.add_argument("--tap-filename", default="nethack-full-joshua.tap")
    p.add_argument("--no-tap", action="store_true")
    p.add_argument("--max-active-facts", type=int, default=None)
    return p.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    m = generate_joshua_full(
        args.snapshot,
        args.output_dir,
        loader_path=args.loader,
        data_filename=args.data_filename,
        tap_filename=None if args.no_tap else args.tap_filename,
        max_active_facts=args.max_active_facts,
    )
    print(json.dumps(m["counts"], indent=2, sort_keys=True))
    print(json.dumps(m["artifacts"], indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
