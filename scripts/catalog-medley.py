#!/usr/bin/env python3
"""Inventory a quiescent, extracted Medley full release without loading it."""

import argparse
from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import PurePosixPath
import stat
import sys


COMPILED = {".lcom", ".dfasl"}
SOURCE = {".lisp"}
DOCUMENT = {".tedit", ".ted", ".pdf", ".md"}

# Curated path waypoints, not a loader manifest, component boundary, or list of
# supported applications. A trailing slash means a whole directory subtree.
WAYPOINTS = {
    "chat": ("medley/library/CHAT", "medley/library/UNIXCHAT"),
    "clos": ("medley/clos/",),
    "dinfo": ("medley/lispusers/DINFO", "medley/docs/dinfo/"),
    "filebrowser": ("medley/library/FILEBROWSER",),
    "grapher": ("medley/library/GRAPHER",),
    "helpsys": ("medley/lispusers/HELPSYS",),
    "inspector": ("medley/sources/INSPECT",),
    "lafite": ("medley/library/lafite/",),
    "masterscope": ("medley/library/MASTERSCOPE",),
    "notecards": ("notecards/",),
    "rooms": ("medley/rooms/",),
    "sedit": ("medley/sources/SEDIT", "medley/library/SEDIT-COMMONLISP"),
    "sketch": ("medley/library/LOAD-SKETCH", "medley/library/sketch/"),
    "tedit": ("medley/library/tedit/",),
}


def fingerprint(info):
    return (info.st_dev, info.st_ino, info.st_mode, info.st_size,
            info.st_mtime_ns, info.st_ctime_ns)


def hash_regular(dir_fd, name, expected, relative):
    # Do not follow a substituted link or block opening a substituted FIFO.
    fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=dir_fd)
    with os.fdopen(fd, "rb") as stream:
        if fingerprint(os.fstat(fd)) != fingerprint(expected):
            raise ValueError(f"entry changed during scan: {relative}")
        digest = hashlib.sha256()
        size = 0
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            size += len(block)
            digest.update(block)
        if size != expected.st_size or fingerprint(os.fstat(fd)) != fingerprint(expected):
            raise ValueError(f"file changed during scan: {relative}")
    return {"path": relative, "bytes": size, "sha256": digest.hexdigest()}


def raise_walk_error(error):
    raise error


def scan(root):
    files, links = [], []
    root_fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        # Catch accidentally passing the enclosing download dir or medley/ itself.
        if not stat.S_ISDIR(os.stat("medley", dir_fd=root_fd, follow_symlinks=False).st_mode):
            raise ValueError("expected a real medley/ directory inside the release root")
        for directory, dirs, names, fd in os.fwalk(dir_fd=root_fd, onerror=raise_walk_error):
            for name in dirs + names:
                relative = (PurePosixPath(directory) / name).as_posix()
                info = os.stat(name, dir_fd=fd, follow_symlinks=False)
                if stat.S_ISLNK(info.st_mode):
                    links.append({"path": relative, "target": os.readlink(name, dir_fd=fd)})
                elif stat.S_ISREG(info.st_mode):
                    files.append(hash_regular(fd, name, info, relative))
                elif not stat.S_ISDIR(info.st_mode):
                    raise ValueError(f"unsupported non-regular entry: {relative}")
    finally:
        os.close(root_fd)
    return sorted(files, key=lambda item: item["path"]), sorted(links, key=lambda item: item["path"])


def module_key(path):
    # Preserve directory identity and the original spelling in records. Only
    # the match of the *basename* is case-insensitive (NoteCards mixes case).
    return path.parent, path.stem.casefold()


def classify(path, extension, is_source_candidate):
    parts = path.parts
    if extension == ".sysout":
        return "sysout"
    if parts[:2] == ("medley", "loadups"):
        return "loadup-companion"
    if extension == ".medleydisplayfont":
        return "display-font"
    if extension in COMPILED:
        return "compiled-module"
    if extension in SOURCE:
        return "lisp-source"
    if extension in DOCUMENT or "docs" in parts[:-1]:
        return "documentation"
    if is_source_candidate:
        return "extensionless-source-candidate"
    return "other"


def matches(path, extension, rule):
    rule = rule.casefold()
    if rule.endswith("/"):
        return path.as_posix().casefold().startswith(rule)
    if extension in COMPILED | SOURCE | DOCUMENT:
        path = path.with_suffix("")
    return path.as_posix().casefold() == rule


def inventory(root):
    files, symlinks = scan(root)
    compiled_keys = set()
    sources = defaultdict(list)
    for file in files:
        path = PurePosixPath(file["path"])
        extension = path.suffix.lower()
        if extension in COMPILED:
            compiled_keys.add(module_key(path))
        elif extension in SOURCE or (not extension and not path.name.startswith(".")):
            sources[module_key(path)].append(file["path"])

    counts, sizes, areas = Counter(), Counter(), Counter()
    waypoints = {name: [] for name in WAYPOINTS}
    for file in files:
        path = PurePosixPath(file["path"])
        extension = path.suffix.lower()
        key = module_key(path)
        kind = classify(path, extension, not extension and key in compiled_keys)
        file.update(kind=kind, extension=extension)
        if kind == "compiled-module":
            file["source_candidates"] = sources.get(key, [])
        counts[kind] += 1
        sizes[kind] += file["bytes"]
        areas[path.parts[0]] += 1
        for name, rules in WAYPOINTS.items():
            if any(matches(path, extension, rule) for rule in rules):
                waypoints[name].append(file["path"])

    return {
        "schema_version": 1,
        "summary": {
            "regular_files": len(files),
            "regular_file_bytes": sum(sizes.values()),
            "symlinks": len(symlinks),
            "files_by_kind": {kind: {"files": counts[kind], "bytes": sizes[kind]} for kind in counts},
            "files_by_top_level": dict(areas),
            "compiled_with_source_candidates": sum(bool(f.get("source_candidates")) for f in files),
        },
        "waypoints": waypoints,
        "files": files,
        "symlinks": symlinks,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", help="extracted release directory containing medley/")
    args = parser.parse_args()
    try:
        report = inventory(args.root)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")
    # ASCII escapes preserve POSIX filenames represented with surrogateescape.
    json.dump(report, sys.stdout, ensure_ascii=True, sort_keys=True, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
