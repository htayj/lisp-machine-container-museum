#!/usr/bin/env python3
"""Index the pinned Medley census's fallback modules without running Lisp or fetching Git objects."""

import argparse
from collections import Counter, defaultdict
from importlib.util import module_from_spec, spec_from_file_location
import gzip
import io
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
from urllib.parse import quote


def load_census():
    path = Path(__file__).resolve().with_name("medley-software-census.py")
    spec = spec_from_file_location("medley_software_census", path)
    module = module_from_spec(spec)
    previous = sys.dont_write_bytecode
    try:
        sys.dont_write_bytecode = True
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = previous
    return module


CENSUS = load_census()
GITHUB = "https://github.com/Interlisp"
NOTE = "notecards/"
RDSYS = "medley/library/RDSYS.LCOM"
DIR_TREE = "medley/lispusers/DIR-TREE.LCOM"
IL_SIM = "medley/lispusers/migration/IL-SIM.LCOM"
COPY_SCRIPT = "scripts/loadups/loadup"
MAX_DECODED = 1024 * 1024


def git(repo, *args, input=None):
    # Disable lazy fetch at both the object layer and the transport layer.
    # No worktree paths, config-derived URLs, checkout filters or replace refs.
    env = {**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_ALLOW_PROTOCOL": ""}
    result = subprocess.run(["git", "--no-replace-objects", "-C", str(repo), *args],
                            input=input, capture_output=True, env=env, check=False)
    if result.returncode:
        raise ValueError(f"local Git read failed ({args[0]}); check that all required pinned objects are present")
    return result.stdout


class Pin:
    def __init__(self, repo, name, revision):
        self.repo, self.name, self.revision = repo, name, revision
        if git(repo, "cat-file", "-t", revision) != b"commit\n":
            raise ValueError(f"{name} pin is not a locally available commit: {revision}")
        self.objects = {}
        for entry in git(repo, "ls-tree", "-rz", revision).split(b"\0"):
            if not entry:
                continue
            meta, path = entry.split(b"\t", 1)
            mode, kind, oid = meta.split()
            if mode in (b"100644", b"100755") and kind == b"blob":
                self.objects[path.decode("utf-8", "surrogateescape")] = oid

    def read(self, paths):
        """Read exact regular blobs, failing if even one required object is unavailable."""
        paths = sorted(set(paths))
        if not paths:
            return {}
        for path in paths:
            if path not in self.objects:
                raise ValueError(f"no regular blob at {self.name}:{self.revision}:{path}")
        data = git(self.repo, "cat-file", "--batch", input=b"".join(self.objects[p] + b"\n" for p in paths))
        stream = io.BytesIO(data)
        out = {}
        for path in paths:
            header = stream.readline().split()
            if len(header) != 3 or header[:2] != [self.objects[path], b"blob"]:
                raise ValueError(f"missing local blob at {self.name}:{self.revision}:{path}")
            length = int(header[2])
            payload = stream.read(length)
            if len(payload) != length or stream.read(1) != b"\n":
                raise ValueError(f"truncated blob at {self.name}:{self.revision}:{path}")
            out[path] = payload
        if stream.read(1):
            raise ValueError("unexpected trailing data from git cat-file")
        return out

    def locator(self, path):
        return {"repository": self.name, "revision": self.revision, "path": path,
                "oid": self.objects[path].decode("ascii"),
                "url": f"{GITHUB}/{self.name}/blob/{self.revision}/{quote(path)}"}


# Only labels and a narrow alphabet of simple identifier tokens may reach the
# output. No string values, definition bodies, user paths, or header prose.
STYLE = re.compile(rb"\x06[\x01-\x06]")
BREAK = re.compile(rb"\r\n|\r|\n")
PREFIX = rb"[ \t]*\([ \t]*(?:(?:IL|CL|XCL)[:\x1e]{1,2})?"
IDENT = rb"[A-Za-z0-9_%!?*+./$<>:=\\-]{1,64}"
DEFINITION = re.compile(PREFIX + rb"(DEFUN|DEFMACRO|DEFINEQ|DEFINE-FUNCTION|DEFVAR|DEFPARAMETER|DEFGLOBAL|DEFSTRUCT|DEFCLASS)"
                        rb"(?=[ \t(]|$)(?:[ \t]+(" + IDENT + rb")(?=[ \t()]|$))?", re.I)
INFO = re.compile(PREFIX + rb"(DEFINE-FILE-INFO|FILECREATED)(?=[ \t(]|$)", re.I)
PRETTY = re.compile(PREFIX + rb"(PRETTYCOMPRINT)[ \t]+(" + IDENT + rb")(?=[ \t()]|$)", re.I)
MODE = re.compile(rb"[ \t]*;+[ \t]*-\*-", re.I)
DOC_TITLE = re.compile(rb"[ \t]*DIR-TREE[ \t]*$", re.I)


def physical_lines(data):
    """Yield (one-based physical line, zero-based raw byte offset, bytes)."""
    offset = 0
    line = 1
    for end in BREAK.finditer(data):
        yield line, offset, data[offset:end.start()]
        offset = end.end()
        line += 1
    if offset < len(data):
        yield line, offset, data[offset:]


def anchors(data, document=False):
    """Select at most two lexical markers; not a Lisp reader or declaration census."""
    found = {}
    for line, offset, raw in physical_lines(data):
        text = STYLE.sub(b"", raw)
        if document:
            if line <= 4 and DOC_TITLE.fullmatch(text):
                return [{"marker": "TEdit title", "line": line, "offset": offset}]
            continue
        # The selectors recognize file headers and line-start forms only. Do not
        # interpret historical editor/style bytes as lines, or scan TEdit prose.
        match = INFO.match(text) if line <= 12 else None
        if match:
            marker, symbol = match[1].decode("ascii").upper(), None
        elif line <= 4 and MODE.match(text):
            marker, symbol = "Lisp mode line", None
        elif match := PRETTY.match(text) or DEFINITION.match(text):
            marker = match[1].decode("ascii").upper()
            symbol = match[2].decode("ascii") if match[2] else None
        else:
            continue
        if marker not in found:
            found[marker] = {"marker": marker, "line": line, "offset": offset,
                             **({"symbol": symbol} if symbol else {})}
    header = next((found[k] for k in ("DEFINE-FILE-INFO", "Lisp mode line", "FILECREATED") if k in found), None)
    declaration = found.get("PRETTYCOMPRINT") or min(
        (v for k, v in found.items() if k.startswith("DEF") and k != "DEFINE-FILE-INFO"),
        key=lambda v: ("symbol" not in v, v["line"]), default=None)
    return [v for v in (header, declaration) if v is not None]


def line_fragments(data):
    # For CR, mixed endings, or binary-looking blobs rely on the raw locator.
    return b"\r" not in data and b"\0" not in data


def source_record(path, data, *, pin=None, git_path=None, bundle=None, kind="source"):
    return {"path": path, "kind": kind, "bytes": len(data), "sha256": CENSUS.sha(data),
            "git": pin.locator(git_path) if pin else None, "bundle_identical": bundle,
            "line_fragments": pin is not None and kind == "source" and line_fragments(data),
            "anchors": anchors(data, document=kind == "document")}


def gzip_source(data):
    with gzip.GzipFile(fileobj=io.BytesIO(data)) as stream:
        decoded = stream.read(MAX_DECODED + 1)
    if len(decoded) > MAX_DECODED:
        raise ValueError("compressed source exceeds the bounded decode limit")
    return decoded


def indexed_evidence(sets):
    out = defaultdict(list)
    for group in sets.values():
        for record in group["records"]:
            for path in record["module_candidates"]:
                out[path].append({"path": group["path"], **record})
    return out


def report(root, source, notecards_source):
    files = CENSUS.pinned_inventory(root)
    lookup = {item["path"]: item for item in files}
    medley = Pin(source, "medley", CENSUS.REVISION)
    note = Pin(notecards_source, "notecards", CENSUS.NOTECARDS)
    transcripts = {}
    for profile in CENSUS.PROFILES:
        path = f"medley/loadups/{profile}.dribble"
        data = CENSUS.verified_bytes(root, lookup, path)
        transcripts[profile] = {"path": path, "bytes": len(data), "sha256": CENSUS.sha(data),
                                "records": CENSUS.parse_dribble(data)}

    candidates = sorted({p.removeprefix("medley/") for m in files if m["kind"] == "compiled-module"
                         and CENSUS.owner(m["path"])[1].startswith("fallback:")
                         for p in m["source_candidates"]})
    no_pin = {"library/rdsys", "lispusers/dir-tree", "lispusers/dir-tree.lisp"}
    if no_pin.intersection(p.casefold() for p in medley.objects):
        raise ValueError("RDSYS or DIR-TREE source absence no longer holds at the Medley pin")
    exceptions = (COPY_SCRIPT, DIR_TREE.removeprefix("medley/"),
                  "lispusers/DIR-TREE.TEDIT", "lispusers/migration/IL-SIM.gz")
    pinned = medley.read([*CENSUS.SOURCE_PATHS, *exceptions,
                         *(p for p in candidates if p in medley.objects)])
    nc = note.read(p.removeprefix(NOTE) for p in CENSUS.NC_PATHS)
    declarations = {}
    for path in (*CENSUS.SOURCE_PATHS, *CENSUS.NC_PATHS):
        if path in CENSUS.NC_PATHS:
            local = path.removeprefix(NOTE)
            data, locator = nc[local], note.locator(local)
            if data != CENSUS.verified_bytes(root, lookup, path):
                raise ValueError(f"bundled declaration disagrees with NoteCards pin: {path}")
        else:
            data, locator = pinned[path], medley.locator(path)
        records = CENSUS.source_declarations(path, data)
        if not records:
            raise ValueError(f"no census declarations recognized at {path}")
        offsets = {line: offset for line, offset, _ in physical_lines(data)}
        declarations[path] = {"path": path, "git": {**locator, "line_fragments": line_fragments(data)},
                              "records": [{**e, "offset": offsets[e["line"]]} for e in records]}
    joined = CENSUS.reconcile(files, transcripts, declarations)
    log_hits = indexed_evidence(joined["dribbles"])
    decl_hits = indexed_evidence(joined["declarations"])
    rows = []
    for m in joined["modules"]:
        if not m["rule"].startswith("fallback:"):
            continue
        path = m["path"]
        sources, companions = [], []
        for sibling in m["source_candidates"]:
            git_path = sibling.removeprefix("medley/")
            if git_path in pinned:
                data = pinned[git_path]
                identical = CENSUS.sha(data) == lookup[sibling]["sha256"]
                sources.append(source_record(sibling, data, pin=medley, git_path=git_path, bundle=identical))
                if not identical:
                    data = CENSUS.verified_bytes(root, lookup, sibling)
                    sources.append(source_record(sibling, data))
            else:
                data = CENSUS.verified_bytes(root, lookup, sibling)
                sources.append(source_record(sibling, data))
        if path == IL_SIM:
            archive = "lispusers/migration/IL-SIM.gz"
            data = pinned[archive]
            if data != CENSUS.verified_bytes(root, lookup, f"medley/{archive}"):
                raise ValueError("compressed IL-SIM source differs between release and Git")
            decoded = gzip_source(data)
            source = source_record(f"medley/{archive}", decoded, pin=medley, git_path=archive,
                                   bundle=True, kind="gzip-source")
            if not source["anchors"]:
                raise ValueError("compressed IL-SIM source lacks expected Lisp markers")
            source["archive"] = {"bytes": len(data), "sha256": CENSUS.sha(data)}
            sources.append(source)
        elif path == DIR_TREE:
            doc = "lispusers/DIR-TREE.TEDIT"
            data = pinned[doc]
            companions.append(source_record(f"medley/{doc}", data, pin=medley, git_path=doc,
                                            bundle=CENSUS.sha(data) == lookup[f"medley/{doc}"]["sha256"], kind="document"))
            local = path.removeprefix("medley/")
            data = pinned[local]
            if CENSUS.sha(data) != m["sha256"] or not data.rstrip().endswith(b"\rNIL"):
                raise ValueError("DIR-TREE compiled stub differs from its expected pinned shape")
            companions.append({**source_record(path, data, pin=medley, git_path=local, bundle=True, kind="compiled"),
                               "anchors": [{"marker": "terminal NIL", "line": line, "offset": offset}
                                           for line, offset, text in physical_lines(data) if text == b"NIL"]})
        elif path == RDSYS:
            copy_lines = [line for line, _, raw in physical_lines(pinned[COPY_SCRIPT])
                          if re.search(rb'/RDSYS(?:\.LCOM)? "\$\{MEDLEYDIR\}/library"', raw)]
            if len(copy_lines) != 2:
                raise ValueError("missing RDSYS packaging anchors")
            companions.append({"kind": "packaging", "git": medley.locator(COPY_SCRIPT), "lines": copy_lines})
        rows.append({**m, "sources": sources, "companions": companions,
                     "dribbles": log_hits[path], "declarations": decl_hits[path]})
    return {"schema_version": 1, "release": CENSUS.RELEASE,
            "release_inventory_sha256": CENSUS.INVENTORY_SHA,
            "source_revision": CENSUS.REVISION, "notecards_revision": CENSUS.NOTECARDS,
            "dribbles": {k: {n: v for n, v in group.items() if n != "records"}
                         for k, group in transcripts.items()},
            "declaration_blobs": {path: group["git"] for path, group in declarations.items()},
            "rows": rows}


def code(value):
    # Unusual Lisp identifiers may contain pipes. HTML entities are literal in
    # backticks; GFM's escaped pipe works inside a table code span instead.
    return "`" + str(value).replace("|", "\\|") + "`"


def link(label, url):
    return f"[{label}]({url})"


def source_cell(entry):
    git_ref = entry["git"]
    label = code(git_ref["path"] if git_ref else entry["path"])
    if git_ref:
        fragment = f"#L{entry['anchors'][0]['line']}" if entry["line_fragments"] and entry["anchors"] else ""
        rendered = link(label, git_ref["url"] + fragment)
    else:
        rendered = label
    status = {"gzip-source": "gzip; decoded locators", "compiled": "compiled only",
              "document": "documentation only"}.get(entry["kind"])
    if git_ref and entry["bundle_identical"] is False:
        status = "pin differs from shipped bytes"
    if not git_ref:
        status = f"release only; {entry['bytes']:,} B; SHA-256 {code(entry['sha256'])}"
    if status:
        rendered += f" ({status})"
    locators = []
    for anchor in entry["anchors"]:
        line = f"L{anchor['line']}"
        symbol = f" {code(anchor['symbol'])}" if "symbol" in anchor else ""
        locators.append(f"{anchor['marker']}{symbol} {line}/b{anchor['offset']}")
    return rendered + ("; " + ", ".join(locators) if locators else "; no marker selected")


LOG_LABELS = {"file-record": "file", "loading-notice": "load", "bootloaded": "boot",
              "already-loaded-notice": "already", "clos-binary-notice": "CLOS binary",
              "clos-source-notice": "CLOS source"}


def log_cell(row):
    locators = []
    for hit in row["dribbles"]:
        profile = PurePosixPath(hit["path"]).stem
        kind = LOG_LABELS[hit["kind"]]
        match = "exact path" if hit["match"] == "path" else hit["match"]
        others = [code(p) for p in hit["module_candidates"] if p != row["path"]]
        also = f"; also {', '.join(others)}" if others else ""
        location = code(f"{profile}:{hit['line']}")
        locators.append(f"{location} {kind} ({match}{also})")
    return "; ".join(locators) or "—"


def decl_cell(row, blobs):
    locators = []
    for hit in row["declarations"]:
        blob = blobs[hit["path"]]
        line = f"L{hit['line']}"
        fragment = f"#{line}" if blob["line_fragments"] else ""
        label = code(f"{PurePosixPath(hit['path']).name}:{line}/b{hit['offset']}")
        locators.append(f"{link(label, blob['url'] + fragment)} {hit['kind']} ({hit['match']})")
    return "; ".join(locators) or "—"


def markdown(index):
    rows = index["rows"]
    with_pin = sum(any(source["git"] for source in r["sources"]) for r in rows)
    with_source = sum(bool(r["sources"]) for r in rows)
    with_log = sum(bool(r["dribbles"]) for r in rows)
    exact = sum(any(e["match"] == "path" for e in r["dribbles"]) for r in rows)
    with_decl = sum(bool(r["declarations"]) for r in rows)
    lines = [
        "---", "type: Release Inventory", "title: Medley fallback module index",
        "description: Per-path source and build-evidence locators for modules assigned by fallback in the pinned Medley software census.",
        "tags: [medley, interlisp, inventory, reproducibility]", "timestamp: 2026-12-13T03:24:00-05:00", "---", "",
        "# Medley fallback module index", "",
        f"Of the **{len(rows)} fallback paths**, there are **{with_pin}** with a pinned Git source candidate,",
        f"**{with_source - with_pin}** with a release-only source candidate, and **{len(rows) - with_source}** without a readable candidate in the checked inputs.",
        f"**{with_log}** paths have a joined dribble record (**{exact}** with an exact compiled path),",
        f"and **{with_decl}** have a selected literal load declaration. The",
        "[software census](software-census-data.md) and its primary areas are unchanged.",
        "This is a static lookup index, not a runtime or UI-substrate audit; see the",
        "[coverage map](coverage.md) for behavioral evidence.", "",
        "## How to read the index", "",
        f"Artifact paths are relative to the extracted `{index['release']}` release.",
        f"The [release inventory](release-inventory.md) is verified against the census digest `{index['release_inventory_sha256']}`.",
        f"Git paths are relative to [Medley `{index['source_revision'][:8]}`]({GITHUB}/medley/tree/{index['source_revision']})",
        f"or [NoteCards `{index['notecards_revision'][:8]}`]({GITHUB}/notecards/tree/{index['notecards_revision']})",
        "(used only for loader declarations; no fallback artifact belongs to the NoteCards subtree).", "",
        "- Ordinary source candidates come from the census's same-directory, case-insensitive",
        "  basename rule for extensionless files and `.LISP`. Their listed Git blobs are checked",
        "  against bundled file hashes. Matching bytes do not identify the compiler input.",
        "  Where two variants survive, both are listed without preference. Cross-directory names",
        "  and files outside these pins are not searched for source identity.",
        "- Source markers are lexical locators, not a full reader or definition inventory. `L`",
        "  is a one-based physical line (CRLF, CR, or LF); `b` is the zero-based byte offset of",
        "  that line's start in the exact blob or release file. GitHub line links are supplementary",
        "  for LF source; use raw bytes when the web viewer cannot render the file. For `IL-SIM.gz`,",
        "  the link is to the compressed blob and the locators refer to the bounded decoded bytes.",
        "- `profile:line` indexes the exact archived dribble named below. `file` is a path record;",
        "  `load`, `boot`, and `already` are loading, bootloaded, and already-loaded notices.",
        "  A name or stem candidate remains tentative even if unique. A dash means no joined",
        "  record under the census selectors; it does not mean the module was never loaded.",
        "  Auxiliary `fuller`, `exports`, and `whereis` logs are outside this index.",
        "- Loader declarations use the same line/byte locators for selected literal form starts.",
        "  These declarations do not establish dependency closure.",
        "  No source marker or log record proves a successful load, image residency, feature",
        "  activation, runtime behavior, or a more specific owner.", "",
        "| Dribble key | Release path | Bytes | SHA-256 |", "| --- | --- | ---: | --- |",
    ]
    for key, entry in index["dribbles"].items():
        lines.append(f"| {code(key)} | {code(entry['path'])} | {entry['bytes']:,} | {code(entry['sha256'])} |")
    lines += ["", "## Source exceptions", "",
              "- `medley/library/RDSYS.LCOM`: the readable candidate is the shipped",
              "  `medley/library/RDSYS`. There is no regular `library/RDSYS` blob at the Medley",
              "  pin. The linked commands copy both files from the loadup work directory; they",
              "  do not identify a checked-in source or show how either file was built.",
              "- `medley/lispusers/DIR-TREE.LCOM`: no extensionless or `.LISP` sibling in the",
              "  release, and no such same-directory source at the Medley pin. The TEdit title",
              "  and the compiled file's terminal `NIL` marker locate companion artifacts, not readable program source.",
              "- `medley/lispusers/migration/IL-SIM.LCOM`: the census excludes `.gz` from its",
              "  sibling rule. This index counts the shipped, pinned `IL-SIM.gz` as a Git source",
              "  candidate because it decodes to Lisp text with file metadata. It does not establish",
              "  that the compiled file was built from that source.", ""]
    areas = Counter(row["area"] for row in rows)
    for area in CENSUS.AREAS:
        if not areas[area]:
            continue
        group = [r for r in rows if r["area"] == area]
        rules = ", ".join(code(k) for k in sorted({r["rule"] for r in group}))
        lines += [f"## {area}: {CENSUS.AREAS[area]}", "", f"{len(group)} paths; census rules: {rules}.", "",
                  "| Compiled release path | Readable source candidates and locators | Dribble evidence | Loader declaration candidates |",
                  "| --- | --- | --- | --- |"]
        for row in group:
            references = [source_cell(e) for e in row["sources"]]
            if not references:
                references.append("No readable candidate")
            for companion in row["companions"]:
                if companion["kind"] == "packaging":
                    refs = [link(f"L{n}", companion["git"]["url"] + f"#L{n}") for n in companion["lines"]]
                    references.append("packaging copy commands " + ", ".join(refs))
                else:
                    references.append(source_cell(companion))
            lines.append(f"| {code(row['path'])} | {'; '.join(references)} | {log_cell(row)} | "
                         f"{decl_cell(row, index['declaration_blobs'])} |")
        lines.append("")
    lines += ["## Regenerate or inspect", "",
              "From this repository's root, with the already extracted release and local Git",
              "repositories containing the required pinned objects (`medley` and `notecards`):", "", "```sh",
              'python3 scripts/medley-module-index.py "$release" --source "$medley" --notecards-source "$notecards" --check',
              'python3 scripts/medley-module-index.py "$release" --source "$medley" --notecards-source "$notecards" --format json',
              'MEDLEY_INDEX_RELEASE="$release" MEDLEY_INDEX_SOURCE="$medley" MEDLEY_INDEX_NOTECARDS="$notecards" \\',
              '  python3 -m unittest discover -s tests -p test_medley_module_index.py',
              "```", "",
              "Omit `--check` to emit this Markdown to standard output. The metadata-only JSON",
              "adds artifact and source hashes, pinned blob IDs, and the underlying evidence",
              "records and their candidate sets. The generator does not fetch, boot a guest,",
              "interpret or evaluate source, or write to any input tree.", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release", type=Path, help="pinned extracted distribution root")
    parser.add_argument("--source", type=Path, required=True, help="local pinned Medley Git repository")
    parser.add_argument("--notecards-source", type=Path, required=True, help="local pinned NoteCards Git repository")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument("--check", action="store_true", help="compare tracked Markdown without writing it")
    args = parser.parse_args()
    if args.check and args.format != "markdown":
        parser.error("--check only supports Markdown")
    try:
        index = report(args.release, args.source, args.notecards_source)
        if args.check:
            target = Path(__file__).resolve().parents[1] / "docs/medley/module-index.md"
            if target.read_bytes() != markdown(index).encode("utf-8"):
                raise ValueError("tracked module index differs from generated Markdown")
        else:
            sys.stdout.write(markdown(index) if args.format == "markdown" else CENSUS.json_text(index))
    except (OSError, EOFError, ValueError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")


if __name__ == "__main__":
    main()
