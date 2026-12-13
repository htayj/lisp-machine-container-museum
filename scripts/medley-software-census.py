#!/usr/bin/env python3
"""Reconcile the pinned Medley release modules, loadup logs, and source declarations."""

import argparse
from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import runpy
import stat
import subprocess
import sys


RELEASE = "medley-261130-635f9f8f_260319-9259716e"
REVISION = "635f9f8fa16766529d24b1d09987369b2bdfcc57"
NOTECARDS = "3596e769bc9f8682f865d2bdec99fbd1cb5438b3"
INVENTORY_SHA = "87ef168ef1e1e7613455b7146cca08d8834a7eecc10170bea4050b15373a4ddd"
PROFILES = ("lisp", "full", "apps")
COMPILED = {".lcom", ".dfasl"}
# Stable primary ownership, not mutually exclusive software dependencies.
# M01–M26 match the application atlas; M27–M33 match its last seven rows.
AREAS = {
    "M01": "Exec and dialect profiles", "M02": "Desktop and window menus",
    "M03": "SEdit", "M04": "TEdit", "M05": "DEdit", "M06": "HelpSys and DInfo",
    "M07": "Inspector and Describe", "M08": "FileBrowser", "M09": "Grapher",
    "M10": "MasterScope", "M11": "File Package and file utilities",
    "M12": "Rooms", "M13": "NoteCards", "M14": "CLOS and class browser",
    "M15": "BUTTONS", "M16": "PSW and processes", "M17": "Debugger and backtrace",
    "M18": "Trace, Break, Advise and Stepper", "M19": "Spy and Breakdown",
    "M20": "DWIM, CLISP, history and undo", "M21": "Session lifecycle and memory management",
    "M22": "Bitmap editor, Paint and Snap", "M23": "Sketch", "M24": "Chat and terminal clients",
    "M25": "Lafite", "M26": "Hardcopy and printing", "M27": "Sysout, loadup and greetings",
    "M28": "Host file interfaces", "M29": "Display fonts", "M30": "Maiko VM and URaid",
    "M31": "External LOOPS", "M32": "Grammar Writer's Workbench",
    "M33": "Physical D-machines and period releases", "M34": "Lisp runtime and language substrate",
    "M35": "Compiler, FASL and code generation", "M36": "Display, graphics and character support",
    "M37": "Network protocols and remote device substrate", "M38": "General bundled libraries",
    "M39": "LispUsers contributions", "M40": "Internal and documentation tooling",
}
NAMES = {
    "M01": "CMLEXEC EXEC-COMMANDS DEXEC PROFILE TEXEC TTYIN",
    "M02": "ATTACHEDWINDOW BACKGROUND-YIELD CLIPBOARD FREEMENU ICONW LOGOW MENU MODERNIZE WINDOW WINDOWICON WINDOWOBJ WINDOWSCROLL WHO-LINE WHEELSCROLL",
    "M03": "SEDIT EDITINTERFACE", "M04": "TEDIT HRULE IMAGEOBJ",
    "M05": "DEDIT DEDITPP", "M06": "HELPSYS DINFO",
    "M07": "CMLARRAYINSPECTOR DESCRIBE INSPECT INSPECT-CLOSURE TWODINSPECTOR",
    "M08": "FILEBROWSER TABLEBROWSER", "M09": "GRAPHER GRAPHZOOM",
    "M10": "MSANALYZE MSCOMMON MSPARSE MASTERSCOPE MSX",
    "M11": "FILEPKG LOADFNS WHERE-IS WHEREIS CASH-FILE COMPARE COPYFILES FILE-UPDATE PRETTYFILEINDEX",
    "M15": "BUTTONS", "M16": "PROC COROUTINE", "M17": "DEBUGGER DEBUGEDIT IL-ERROR-STUFF STACKFNS",
    "M18": "BREAK-AND-TRACE CMLSTEP ADVISE", "M19": "SPY BRKDWN",
    "M20": "HIST UNDO CMLUNDO SPELL DWIM WTFIX CLISP DWIMIFY CLISPIFY",
    "M21": "IDLER GAINSPACE VMEM", "M22": "EDITBITMAP PAINTW",
    "M23": "LOAD-SKETCH SKETCH", "M24": "CHAT CHATDECLS TEDIT-CHAT CHATTERMINAL DMCHAT NSCHAT TTYCHAT UNIXCOMM UNIXCHAT UNIXTELNET VT100KP VTCHAT",
    "M25": "LAFITE", "M26": "DOSPRINT HARDCOPY INTERPRESS NSPRINT PDFSTREAM POSTSCRIPTSTREAM UNIXPRINT",
    "M27": "MAIKOLOADUPFNS MEDLEYDIR MAKEINIT",
    "M28": "DSK UFS UFSCALLC FILEIO THINFILES LOCALFILE CMLPATHNAME CMLFILESYS PSEUDOHOSTS",
    "M29": "ACFONT FONT FONTPROFILE FONT-DEBUG IMPORTFONTS MCCSFONTS MEDLEYFONTFORMAT",
    "M30": "URaid TELERAID LLFAULT LLINTERP LLCODE MAIKOETHER LLGC",
    "M35": "ACODE BYTECOMPILER COMPILE COMPILER-PACKAGE CMLCOMPILE D-ASSEM D-ASSEM-PACKAGE DLAP FASDUMP FASL-PACKAGE FASL-SUPPORT FASL-DEBUG FASLOAD MACHINEINDEPENDENT XCL-COMPILER",
    "M36": "ADISPLAY BIGBITMAPS CHARCODETABLES COLOR HLDISPLAY JAPANESE LLCOLOR LLDISPLAY MAIKOBITBLT MAIKOCOLOR SCALEBITMAP UNICODE-TABLES UNICODE-FORMATS XXFILL XXGEOM",
    "M37": "10MBDECLS 10MBDRIVER AUTHENTICATION BSP CLEARINGHOUSE COURIER DPUPFTP ETHERRECORDS LEAF LLETHER LLNS LLNSDECLS NSFILING NSMAINTAIN PUP REMOTEVMEM SPP TRSERVER",
}


def exact_names(groups):
    result = {}
    for area, names in groups.items():
        for name in names.upper().split():
            if name in result:
                raise ValueError(f"ambiguous primary taxonomy selector: {name}")
            result[name] = area
    return result


EXACT = exact_names(NAMES)
PATH_RULES = {
    "notecards/": "M13", "medley/rooms/": "M12", "medley/clos/": "M14",
    "medley/library/lafite/": "M25", "medley/library/sketch/": "M23",
    "medley/library/tedit/": "M04", "medley/greetfiles/": "M27",
    "medley/internal/loadups/": "M27",
}
PREFIX_RULES = {"SEDIT-": "M03", "TEDIT-": "M04", "LOADUP-": "M27", "XCLC-": "M35"}
PATH_FALLBACKS = {
    "medley/sources/": "M34", "medley/library/": "M38", "medley/lispusers/": "M39",
    "medley/internal/": "M40", "medley/doctools/": "M40",
}


def owner(path):
    """Return an area and auditable rule. Unknown roots fail instead of disappearing."""
    key = path.lower()
    for prefix, area in PATH_RULES.items():
        if key.startswith(prefix):
            return area, f"subtree:{prefix}"
    name = PurePosixPath(path).stem.upper()
    if name in EXACT:
        return EXACT[name], f"name:{name}"
    for prefix, area in PREFIX_RULES.items():
        if name.startswith(prefix):
            return area, f"family:{prefix}"
    for prefix, area in PATH_FALLBACKS.items():
        if key.startswith(prefix):
            return area, f"fallback:{prefix}"
    raise ValueError(f"unclassified module root: {path}")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def json_text(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, indent=2) + "\n"


def pinned_inventory(root):
    inventory = runpy.run_path(str(Path(__file__).with_name("catalog-medley.py")))["inventory"](root)
    if sha(json_text(inventory).encode("ascii")) != INVENTORY_SHA:
        raise ValueError("extracted tree differs from the pinned release inventory")
    return inventory["files"]


def verified_bytes(root, files, path):
    # Only used after the tree inventory; recheck file kind and content before parsing.
    fd = os.open(root / path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise ValueError(f"expected regular census input: {path}")
        data = stream.read(files[path]["bytes"] + 1)
    if len(data) != files[path]["bytes"] or sha(data) != files[path]["sha256"]:
        raise ValueError(f"file changed after inventory: {path}")
    return data


TOKEN = r"[A-Za-z0-9_+*?!$%/\-]+"
LOG_BARE = re.compile(rf"loading ({TOKEN})", re.I)
LOG_BOOT = re.compile(rf"({TOKEN}) bootloaded", re.I)
# DInfo's notice follows a diagnostic on the same physical line in full.dribble.
LOG_ALREADY = re.compile(rf"(?:Reading IRM graph\.\.\.OK\.)?({TOKEN}) already loaded", re.I)
LOG_CLOS = re.compile(rf"Loading (binary|source) of ({TOKEN})\.\.\.(?:;.*)?", re.I)
LOG_PATH = re.compile(r"\{(MEDLEY|DSK)\}<([^\s{}]+?)(?:;[0-9]+)?", re.I)


def path_reference(host, guest):
    """Discard build-host path prefixes; keep release-relative paths only."""
    parts = guest.split(">")
    if not parts[-1]:
        return None  # Directory banner, not a module record.
    if host.upper() == "MEDLEY":
        parts.insert(0, "medley")
    else:
        roots = [i for i, s in enumerate(parts[:-1]) if s.lower() in {"medley", "notecards"}]
        if not roots:
            raise ValueError("unrecognized absolute dribble load path")
        parts = parts[roots[-1]:]
    parts[-1] = parts[-1].removesuffix(".")  # Interlisp empty extension.
    if any(s in {"", ".", ".."} or not re.fullmatch(r"[\w.\-]+", s, re.ASCII) for s in parts):
        raise ValueError("unsupported dribble load path component")
    return "/".join(parts)


def parse_dribble(data):
    """Select every recognized module record, preserving occurrences and line numbers."""
    out = []
    for number, raw in enumerate(data.decode("latin-1").splitlines(), 1):
        line = raw.strip()
        if match := LOG_BOOT.fullmatch(line):
            kind, reference = "bootloaded", match[1].upper()
        elif match := LOG_ALREADY.fullmatch(line):
            kind, reference = "already-loaded-notice", match[1].upper()
        elif match := LOG_CLOS.fullmatch(line):
            kind, reference = f"clos-{match[1].lower()}-notice", match[2].upper()
        elif match := LOG_BARE.fullmatch(line):
            kind, reference = "loading-notice", match[1].upper()
        elif match := LOG_PATH.fullmatch(line):
            reference = path_reference(*match.groups())
            if reference is None:
                continue
            kind = "file-record"
        elif line.upper().startswith(("{MEDLEY}<", "{DSK}<", "LOADING BINARY OF ", "LOADING SOURCE OF ")):
            raise ValueError(f"unrecognized dribble load record at line {number}")
        else:
            continue  # timestamps, COMS printouts, warnings, font batches, etc.
        out.append({"line": number, "kind": kind, "reference": reference})
    return out


# Lexical selectors for the pinned source, not a general Medley reader. Strip
# known TEdit style codes/comments, keep physical line numbers, and select the
# known literal forms. No general string/comment state or reader macros are
# interpreted. Each declaration points to its selector's form start.
STYLED_COMMENT = re.compile(r"\x06\x06\(\*[^\x06]*\x06\x01")
STYLE = re.compile(r"\x06[\x01-\x06]")
LITERAL_LOADUP = re.compile(rf"^[ \t]*\(LOADUP\s+'\((\s*{TOKEN}(?:\s+{TOKEN})*\s*)\)\)", re.M | re.I)
FILESLOAD = re.compile(rf"^\(FILESLOAD\s+(?:\(SYSLOAD([^()]*)\)\s+)?({TOKEN}(?:\s+{TOKEN})*)\s*\)", re.M | re.I)
CLOS_ENTRY = re.compile(rf"^[ \t]+\(({TOKEN})[ \t]", re.M)
ROOMS_FILES = re.compile(rf"^\(IL:FILESLOAD\s+\(IL:SYSLOAD\)\s+((?:IL:{TOKEN}\s*)+)\)", re.M)
NC_CORE = re.compile(rf"^\(RPAQ\?\s+NC\.CoreFiles\s+'\((\s*{TOKEN}(?:\s+{TOKEN})*\s*)\)\)", re.M | re.I)


def clean_source(data):
    text = data.decode("latin-1").replace("\r\n", "\n").replace("\r", "\n")
    return STYLE.sub("", STYLED_COMMENT.sub(lambda m: "\n" * m[0].count("\n"), text))


def source_declarations(path, data):
    """Read explicitly enumerated declaration surfaces; never evaluate a form."""
    text = clean_source(data)
    out = []

    def add(kind, offset, names, scope=None):
        line = 1 + text.count("\n", 0, offset)
        out.extend({"line": line, "kind": kind, "reference": name.upper(), "scope": scope}
                   for name in names)

    if path in {"internal/loadups/LOADUP-LISP", "internal/loadups/LOADUP-FULL"}:
        for m in LITERAL_LOADUP.finditer(text):
            add("literal-loadup", m.start(), m[1].split())
    if path.endswith(("/LOADUP-APPS", "/LOADUP-CLOS")):
        modules = {"ROOMS": "medley/rooms/", "NOTECARDS": "notecards/system/",
                   "BUTTONS": "medley/lispusers/", "DEFSYS": "medley/clos/"}
        for m in re.finditer(r"\(DOFILESLOAD\s+[`']\(\(SYSLOAD[^\n]*\n(?:[^\n]*\n){0,2}?\s+(ROOMS|NOTECARDS|BUTTONS|DEFSYS)[\])]+", text):
            add("dofilesload-root", m.start(), [m[1]], modules[m[1]])
    if path == "clos/defsys.lisp":
        start = text.index("\n(defsystem clos")
        stop = text.index("\n   ))", start)
        for m in CLOS_ENTRY.finditer(text, start, stop):
            add("clos-defsystem-member", m.start(1), [m[1]], "medley/clos/")
    if path in {"internal/loadups/LOADUP-LISP", "greetfiles/APPS-INIT",
                "greetfiles/MEDLEYDIR-INIT", "notecards/system/NOTECARDS"}:
        for m in FILESLOAD.finditer(text):
            scope = None
            if m[1]:
                scope = {"FROM VALUEOF NOTECARDSDIRECTORIES": "notecards/",
                         "FROM VALUEOF LISPUSERSDIRECTORIES": "medley/lispusers/"}.get(m[1].strip().upper())
            add("filesload-list", m.start(), m[2].split(), scope)
    if path == "rooms/ROOMS":
        for m in ROOMS_FILES.finditer(text):
            add("rooms-filesload-list", m.start(), [n.removeprefix("IL:") for n in m[1].split()], "medley/rooms/")
    if path == "notecards/system/NCCONFIG":
        for m in NC_CORE.finditer(text):
            # The core list includes modules shipped under patches/, not just system/.
            add("notecards-core-list", m.start(), m[1].split(), "notecards/")
    return sorted(out, key=lambda row: row["line"])


SOURCE_PATHS = (
    "internal/loadups/LOADUP-LISP", "internal/loadups/LOADUP-FULL",
    "internal/loadups/LOADUP-APPS", "internal/loadups/LOADUP-CLOS", "clos/defsys.lisp",
    "rooms/ROOMS", "greetfiles/MEDLEYDIR-INIT", "greetfiles/APPS-INIT",
)
NC_PATHS = ("notecards/system/NOTECARDS", "notecards/system/NCCONFIG")


def git_bytes(src, path):
    proc = subprocess.run(["git", "-C", str(src), "show", f"{REVISION}:{path}"],
                          capture_output=True, check=False)
    if proc.returncode:
        raise ValueError(f"missing pinned Medley Git object {REVISION}:{path}")
    return proc.stdout


def reconcile(files, transcripts, declarations):
    modules = {}
    by_name = defaultdict(list)
    by_path = defaultdict(list)
    by_stem = defaultdict(list)
    on_disk = defaultdict(list)
    for item in sorted(files, key=lambda f: f["path"]):
        path = item["path"]
        key = PurePosixPath(path)
        on_disk[path.casefold()].append(path)
        if key.suffix.lower() not in COMPILED:
            continue
        area, rule = owner(path)
        if path in modules:
            raise ValueError(f"duplicate module path: {path}")
        modules[path] = {**item, "area": area, "rule": rule}
        by_name[key.stem.upper()].append(path)
        by_path[path.casefold()].append(path)
        by_stem[key.with_suffix("").as_posix().casefold()].append(path)

    def join(event):
        ref = event["reference"]
        kind = event["kind"]
        match = []
        evidence = "no-compiled-match"
        if kind == "file-record":
            match = by_path[ref.casefold()]
            if match:
                evidence = "path"
            elif ref.casefold() in on_disk:
                evidence = "noncompiled-path"
            elif not PurePosixPath(ref).suffix and ref.casefold() in by_stem:
                match, evidence = by_stem[ref.casefold()], "path-stem-candidate"
        else:
            scope = "medley/clos/" if kind.startswith("clos-") and kind.endswith("-notice") else event.get("scope")
            match = [p for p in by_name[ref] if scope is None or p.startswith(scope)]
            if match:
                evidence = "scoped-name-candidate" if scope else "basename-candidate"
        areas = sorted({modules[p]["area"] for p in match})
        if not areas and kind == "file-record" and evidence == "noncompiled-path":
            areas = [owner(ref)[0]]
        return {**event, "match": evidence, "module_candidates": match, "areas": areas}

    return {
        "modules": list(modules.values()),
        "dribbles": {k: {**v, "records": [join(e) for e in v["records"]]}
                     for k, v in transcripts.items()},
        "declarations": {k: {**v, "records": [join(e) for e in v["records"]]}
                         for k, v in declarations.items()},
    }


def corpus(root, src):
    files = pinned_inventory(root)
    lookup = {item["path"]: item for item in files}
    transcripts = {}
    for profile in PROFILES:
        path = f"medley/loadups/{profile}.dribble"
        data = verified_bytes(root, lookup, path)
        transcripts[profile] = {"path": path, "bytes": len(data), "sha256": sha(data),
                                "records": parse_dribble(data)}
    declarations = {}
    for path in (*SOURCE_PATHS, *NC_PATHS):
        data = verified_bytes(root, lookup, path) if path in NC_PATHS else git_bytes(src, path)
        records = source_declarations(path, data)
        if not records:
            raise ValueError(f"no declarations recognized in selected source: {path}")
        declarations[path] = {"bytes": len(data), "sha256": sha(data), "records": records}
    return {"schema_version": 1, "release": RELEASE, "source_revision": REVISION,
            "notecards_revision": NOTECARDS, "release_inventory_sha256": INVENTORY_SHA,
            "areas": AREAS, **reconcile(files, transcripts, declarations)}


def markdown(report):
    modules = report["modules"]
    dribbles = report["dribbles"]
    sources = report["declarations"]
    counts = Counter(m["area"] for m in modules)
    fallback = Counter(m["area"] for m in modules if m["rule"].startswith("fallback:"))

    def hits(entries):
        return Counter(area for e in entries for area in e["areas"] if len(e["areas"]) == 1)

    log_hits = [hits(dribbles[p]["records"]) for p in PROFILES]
    src_hits = hits(e for f in sources.values() for e in f["records"])
    lines = [
        "---", "type: Release Inventory", "title: Pinned Medley software census data",
        "description: Generated area rollup and reconciliation of compiled modules, loadup records, and selected literal source declarations.",
        "tags: [medley, interlisp, inventory, reproducibility]", "timestamp: 2026-12-13T00:44:00-05:00", "---", "",
        "# Pinned Medley software census data", "",
        f"All **{len(modules)} regular `.LCOM`/`.DFASL` paths** in `{report['release']}` are",
        "assigned exactly one primary area. This is artifact ownership, not an application count",
        "or a dependency graph. The three build dribbles and selected source declarations",
        "are counted independently; neither establishes startup activation, load success,",
        "UI substrate, or use. See [software profiles](software.md) for runtime evidence.", "",
        "## Area rollup", "",
        "Dribble columns count occurrences uniquely attributed to the area, not unique modules",
        "or cumulative sysout contents. A name-only match is a candidate even when only one",
        "module with that name remains. `Fallback` counts artifacts grouped only by directory.", "",
        "| ID | Area | Module paths | Fallback | `lisp` log | `full` log | `apps` log | Source targets |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for area, title in AREAS.items():
        values = [counts[area], fallback[area], *(h[area] for h in log_hits), src_hits[area]]
        lines.append(f"| {area} | {title} | " + " | ".join(map(str, values)) + " |")
    lines += ["", "## Input reconciliation", "",
              "A path record is stronger evidence than a load notice, but neither is a live",
              "function probe. `bootloaded`, `already loaded`, and CLOS notices are named",
              "records, retained separately from exact compiled paths. An extensionless file",
              "record can document a source load without claiming the compiled sibling was used.", "",
              "| Stage | Compiled paths | Noncompiled paths | Loading | Already loaded | Bootloaded | CLOS notices |",
              "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for profile in PROFILES:
        records = dribbles[profile]["records"]
        kinds = Counter(e["kind"] for e in records)
        values = [sum(e["match"] == "path" for e in records),
                  sum(e["match"] == "noncompiled-path" for e in records), kinds["loading-notice"],
                  kinds["already-loaded-notice"], kinds["bootloaded"],
                  kinds["clos-binary-notice"] + kinds["clos-source-notice"]]
        lines.append(f"| `{profile}` | " + " | ".join(map(str, values)) + " |")
    lines += ["", "| Input | Bytes | SHA-256 | Records | One area | Multiple areas | No area |",
              "| --- | ---: | --- | ---: | ---: | ---: | ---: |"]
    for path, f in [(dribbles[p]["path"], dribbles[p]) for p in PROFILES] + list(sources.items()):
        r = f["records"]
        attributed = [sum(len(e["areas"]) == 1 for e in r), sum(len(e["areas"]) > 1 for e in r),
                      sum(not e["areas"] for e in r)]
        lines.append(f"| `{path}` | {f['bytes']} | `{f['sha256']}` | {len(r)} | " +
                     " | ".join(map(str, attributed)) + " |")
    lines += ["", "Entries with multiple or no area remain in the JSON with their line number,",
              "selector kind, and candidate paths. The `lisp` name notices for `MACROS` and `DLAP`",
              "have both base Lisp and CLOS candidates; the separate literal file records identify",
              "their paths. A file record joins on its release-relative path when possible. Build-host path",
              "prefixes are dropped. Auxiliary `exports`, `fuller`, and `whereis` dribbles, font batch",
              "messages, non-module log text, and declarations outside the listed source selectors",
              "are not part of this census. Literal declarations include `LOADUP` lists, selected",
              "`DOFILESLOAD` roots and `FILESLOAD` lists, CLOS `DEFSYSTEM` members, Rooms loader",
              "references, and NoteCards core-list references. Dynamic loader forms, transitive dependency",
              "closure and the live registries are not inferred. See the generator for exact selectors.", "",
              "## Regenerate or inspect", "",
              f"The [release inventory](release-inventory.md) is verified by its schema-1 JSON",
              f"digest `{report['release_inventory_sha256']}`. Source selectors read exact Medley Git",
              f"objects at `{report['source_revision']}`, not checkout edits. NoteCards source comes",
              f"from the verified bundled tree (`{report['notecards_revision']}`).", "",
              "With an already extracted pinned release (`release`) and a local Medley Git",
              "repository containing the pin (`source`), run from the repository root:", "", "```sh",
              'python3 scripts/medley-software-census.py "$release" --source "$source" --check',
              'python3 scripts/medley-software-census.py "$release" --source "$source" --format json',
              'MEDLEY_CENSUS_RELEASE="$release" MEDLEY_CENSUS_SOURCE="$source" \\',
              '  python3 -m unittest discover -s tests -p test_medley_software_census.py',
              "```", "",
              "`--format markdown` re-emits this page. The JSON is a metadata-only audit trail;",
              "keep full generated reports local. The generator is offline and never boots a guest.", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release", type=Path, help="pinned extracted distribution root, containing medley/")
    parser.add_argument("--source", required=True, type=Path, help="local Medley Git repository containing the pinned commit")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument("--check", action="store_true", help="verify the tracked Markdown without writing it")
    args = parser.parse_args()
    if args.check and args.format != "markdown":
        parser.error("--check applies to the generated Markdown")
    try:
        report = corpus(args.release, args.source)
        if args.check:
            target = Path(__file__).resolve().parents[1] / "docs/medley/software-census-data.md"
            if target.read_bytes() != markdown(report).encode("utf-8"):
                raise ValueError("tracked census data differs from generated Markdown")
        elif args.format == "markdown":
            sys.stdout.write(markdown(report))
        else:
            sys.stdout.write(json_text(report))
    except (OSError, ValueError) as e:
        parser.exit(1, f"{parser.prog}: {e}\n")


if __name__ == "__main__":
    main()
