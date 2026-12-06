#!/usr/bin/env python3
"""Write a source-linked CSV of research questions and TODO references at a Git revision."""

import argparse
import csv
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
REGISTER = "docs/open-research-questions.md"
MARKER = re.compile(r"\bTODO(?:[-_][\w-]+)?s?\b|\bFIXME\b", re.I)
QUESTION = re.compile(r"\bopen questions?\b|^\s*[-*+]\s+\[ \]", re.I | re.M)
OPEN_STATE = re.compile(
    r"\b(?:remains?|still) (?:unverified|unknown|untested|unresolved|unobserved|unclear|open|outstanding)\b",
    re.I,
)
SECTION = re.compile(
    r"\b(?:open questions?|unknowns?|unresolved|outstanding|blockers?|gaps?|"
    r"follow[- ]up|next (?:evidence|research|probes?)|closure probes?|"
    r"(?:runtime|screenshot|implementation) obligations?|"
    r"still (?:open|missing|requires?)|remains? to verify|future verification|"
    r"todo(?:s|[-_][\w-]+)?|screenshot boundaries for the remaining applications|"
    r"open (?:probes?|evidence|oracles?|issues?)|remaining (?:runtime work|visual oracles?))\b",
    re.I,
)
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
LIST_ITEM = re.compile(r"^\s*(?:[-*+] |\d+[.)] )")
SEPARATOR = re.compile(r"^\s*\|?[\s:|-]+\|?\s*$")
FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def blocks(source):
    """Keep wrapped paragraphs and list continuations together, with one row per table row."""
    headings = []
    lines = []
    first = 0
    fence = ""
    frontmatter = source.startswith("---\n")
    for number, line in enumerate(source.splitlines() + [""], start=1):
        if frontmatter:
            if MARKER.search(line):
                yield number, number, headings.copy(), "metadata", line.strip()
            if number > 1 and line == "---":
                frontmatter = False
            continue
        if fence:
            if MARKER.search(line):
                yield number, number, headings.copy(), "literal", line.strip()
            if re.fullmatch(r"\s*" + fence[0] + "{" + str(len(fence)) + r",}\s*", line):
                fence = ""
            continue
        heading = HEADING.match(line)
        marker = FENCE.match(line)
        table = line.lstrip().startswith("|")
        if not line.strip() or marker or heading or table or LIST_ITEM.match(line):
            if lines:
                yield first, number - 1, headings.copy(), "passage", " ".join(lines)
                lines = []
        if marker:
            fence = marker[1]
        elif heading:
            level = len(heading[1])
            headings = [entry for entry in headings if entry[0] < level]
            headings.append((level, heading[2]))
            yield number, number, headings.copy(), "heading", heading[2]
        elif table:
            if not SEPARATOR.match(line):
                yield number, number, headings.copy(), "table", line.strip()
        elif line.strip():
            if not lines:
                first = number
            lines.append(line.strip())


def records(revision):
    files = git("ls-tree", "-r", "--name-only", "-z", revision, "docs").decode().split("\0")
    for path in sorted(files):
        if not path.endswith(".md") or path == REGISTER:
            continue
        source = git("show", f"{revision}:{path}").decode()
        for start, end, headings, kind, passage in blocks(source):
            labels = list(dict.fromkeys(m.group() for m in MARKER.finditer(passage)))
            in_section = any(SECTION.search(title) for _, title in headings)
            if labels:
                basis = "explicit marker"
            elif QUESTION.search(passage) and kind != "heading":
                basis = "question marker"
            elif OPEN_STATE.search(passage) and kind != "heading":
                basis = "stated uncertainty"
            elif in_section and kind != "heading":
                basis = "section context"
            elif in_section and kind == "heading" and SECTION.search(passage):
                basis = "section heading"
            else:
                continue
            address = f"https://github.com/htayj/lisp-machine-container-museum/blob/{revision}/{quote(path)}#L{start}"
            if end != start:
                address += f"-L{end}"
            yield [path, start, end, headings[-1][1] if headings else "", basis,
                   " ".join(labels), passage, address]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision", help="commit whose authored Markdown pages should be inspected")
    args = parser.parse_args()
    revision = git("rev-parse", "--verify", "--end-of-options", args.revision + "^{commit}").decode().strip()
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["page", "first_line", "last_line", "section", "basis", "markers", "passage", "source"])
    writer.writerows(records(revision))


if __name__ == "__main__":
    main()
