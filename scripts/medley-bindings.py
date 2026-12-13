#!/usr/bin/env python3
"""Startup XCL Exec binding oracle: emit a guest form or validate its local export.

Run UI exclusively through medley-computer-use.py; this tool neither opens an
X connection nor evaluates downloaded/guest-supplied code.
"""

import argparse
import hashlib
import json
from pathlib import Path
import re


REFERENCE_SHA256 = "d497af150cc395e1d4da885b7ad708f5e758c391e82c51b3fe6ee9e3ff2e4a3a"
KEY_COUNT = 112

# One form, to be read with the active XCL readtable (not CL:LOAD's file defaults).
GUEST_FORM = r'''
(let ((*print-pretty* nil) (*print-circle* t) (*print-level* 5) (*print-length* 40)
      (term (il::|\\GTTERMTABLE| nil t)))
  (with-open-file (s "{UNIX}/state/exec-bindings.out" :direction :output :if-exists :error)
    (format s "MEDLEY-EXEC-BINDINGS 1~%")
    (format s "PROFILE ~s ~s~%" (package-name *package*) (il:readtableprop *readtable* 'il:name))
    (format s "FLAGS ~s~%" (list il::*edit-input-with-ttyin* il::editprefixchar
                                il::ttyinreadmacros il::keyboard.application-specific-keyactions
                                il::ttyincompleteflg il::?activateflg il::showparenflg
                                (il::getraise term)))
    (format s "RESTORE ~s~%" il::ttyin.restore.buf.codes)
    (format s "MODIFIERS ~d~%" (il::charcode "Meta,0"))
    (format s "INTERRUPTS ~s~%"
            (mapcar #'(lambda (c) (cons c (il::getinterrupt c nil))) (il::getinterrupt t nil)))
    (format s "WINDOW ~s~%" (let ((w (il::wfromds (il::ttydisplaystream))))
               (mapcar #'(lambda (p) (il::windowprop w p))
                '(il::title il::rightbuttonfn il::buttoneventfn il::windowentryfn
                  il::dowindowcomfn il::closefn il::shrinkfn))))
    (format s "MENU ~s~%" (mapcar #'car il::|WindowMenuCommands|))
    (force-output s)
    (let ((tables il::*this-exec-commands*))
      (format s "COMMAND-TABLES ~d~%" (length tables))
      (dolist (table tables)
        (let (names)
          (maphash #'(lambda (name entry) (declare (ignore entry)) (push name names)) table)
          (format s "COMMANDS ~s~%" (sort names #'string<)))))
    (do ((k 0 (1+ k))) ((not (il::keynumberp k)) (format s "ENDKEY ~d~%" k))
      (format s "KEY ~d ~s ~s ~s~%" k (il::|\\KEYNUMBERTONAME| k) (il::keyaction k)
              (il::keyaction k nil il::|\\COMMANDKEYACTION|)))
    (force-output s)
    (dotimes (c 256)
      (format s "EDIT ~d ~d ~s~%" c (il::u-casecode c) (il::editnumberp c)))
    (force-output s)
    (let ((start 0) (last nil))
      (dotimes (c 65536)
        (let ((value (list (il::getsyntax c term) (il::getsyntax c *readtable*))))
          (unless (equal value last)
            (when last (format s "SYNTAX ~d ~d ~s~%" start (1- c) last))
            (setq last value start c))))
      (format s "SYNTAX ~d 65535 ~s~%" start last))
    (dolist (name '(il::do.edit.command il::ttyin1))
      (let ((fn (symbol-function name)))
        (unless (il::ccodep fn) (error "Expected resident compiled routine: ~s" name))
        (format s "CODE ~a~%" (symbol-name name))
        (disassemble fn :radix 10 :output s)))
    (format s "END MEDLEY-EXEC-BINDINGS~%"))
  :oracle-done)
'''.lstrip()

# Entry addresses of the selected case bodies in the pinned full.sysout. Do
# not extrapolate to arbitrary compiler output. All other instructions in the
# selector slice must be recognized, and the exhaustive result checked below.
EDIT_BODIES = {
    201: "return-or-restore", 251: "right", 252: "right", 317: "left", 318: "left",
    377: "word-left", 406: "word-right", 443: "line-end", 470: "line-start",
    492: "buffer-start", 509: "buffer-end", 531: "down", 590: "up", 652: "delete-forward",
    692: "search-target", 713: "repeat-search", 745: "lowercase", 759: "uppercase",
    775: "capitalize", 791: "copy-previous-line", 852: "expression-end", 886: "expression-start",
    915: "delete-word-backward", 932: "delete-word-forward", 1134: "delete-line", 1135: "delete-line",
    1163: "userexec", 1188: "finish-at-1000", 1257: "fill", 1272: "negative-prefix",
    1287: "infinity-prefix", 1334: "refresh", 1335: "refresh", 1393: "transpose",
    1526: "open-line", 1545: "completion-dictionary", 1613: "prettyprint", 1620: "default",
}
EDIT_GROUPS = {
    "return-or-restore": (13,), "right": (32, 62), "left": (1, 8, 60, 127),
    "word-left": (40,), "word-right": (41,), "line-end": (9,), "line-start": (12,),
    "buffer-start": (123,), "buffer-end": (125,), "down": (10,), "up": (94,),
    "delete-forward": (75,), "search-target": (66, 83, 90), "repeat-search": (65,),
    "lowercase": (76,), "uppercase": (85,), "capitalize": (67,), "copy-previous-line": (71,),
    "expression-end": (93,), "expression-start": (91,), "delete-word-backward": (23,),
    "delete-word-forward": (68,), "delete-line": (17, 21), "userexec": (25,),
    "finish-at-1000": (70,), "fill": (74,), "negative-prefix": (45,), "infinity-prefix": (27,),
    "refresh": (18, 78), "transpose": (84,), "open-line": (79,),
    "completion-dictionary": (95,), "prettyprint": (80,),
}
EDIT_EXPECTED = {code: body for body, codes in EDIT_GROUPS.items() for code in codes}
INSTRUCTION = re.compile(r"^\s*(\d+):\s+(?:\d+\s+)+(.+?)\s*$")


PLAIN_BODIES = {1170: "completion", 1300: "insert-and-indent", 1322: "tab",
                1348: "space", 1391: "question", 1408: "return", 1903: "balance",
                1945: "quote-control", 2038: "control-z", 2128: "control-y",
                2224: "ignore", 2301: "delete-char", 2302: "delete-char",
                2319: "delete-line", 2320: "delete-line", 2331: "delete-word",
                2338: "ordinary-or-restore"}
PLAIN_EXPECTED = {27: "completion", 34: "insert-and-indent", 42: "insert-and-indent", 9: "tab",
                  32: "space", 63: "question", 13: "return", 24: "balance", 22: "quote-control",
                  26: "control-z", 25: "control-y", 0: "ignore", 1: "delete-char", 8: "delete-char",
                  127: "delete-char", 17: "delete-line", 21: "delete-line", 23: "delete-word"}


def selector(disassembly, name, entry, bodies, reload_pattern):
    """Replay only a pinned compare/branch slice, never operation bodies."""
    if f"frame name: IL:{name}" not in disassembly or "----" not in disassembly:
        raise ValueError(f"not the resident {name} routine")
    body = disassembly.split("----", 1)[-1]
    ops = {int(m[1]): m[2] for line in body.splitlines() if (m := INSTRUCTION.match(line))}
    ordered = sorted(ops)
    successor = dict(zip(ordered, ordered[1:]))

    def walk(char):
        pc = entry
        literal = None
        test = None
        seen = set()
        while pc not in bodies:
            if pc in seen or pc not in ops:
                raise ValueError(f"missing or circular selector instruction at {pc}")
            seen.add(pc)
            op = ops[pc]
            nxt = successor.get(pc)
            if (match := re.fullmatch(r"(?:SIC\s+|')([0-9]+)", op)):
                literal = int(match[1])
            elif op == "EQ" and literal is not None:
                test, literal = char == literal, None
            elif (match := re.fullmatch(r"([TF]?JUMP(?:X{0,2}))->\s*(\d+)", op)):
                cond = match[1][0]
                if cond in "TF" and test is None:
                    raise ValueError(f"unpaired conditional at {pc}")
                if cond == "J" or test == (cond == "T"):
                    nxt = int(match[2])
                test = None
            elif op not in {"COPY", "POP"} and not re.fullmatch(reload_pattern, op):
                raise ValueError(f"unexpected selector instruction at {pc}: {op}")
            pc = nxt
        if pc not in ops:
            raise ValueError(f"missing selector sink at {pc}")
        return bodies[pc]

    return walk


def edit_selector(disassembly, normalized):
    walk = selector(disassembly, "DO.EDIT.COMMAND", 195, EDIT_BODIES, r"IVAR\s+IL:CHAR")
    result = []
    for code, upper, digit in normalized:
        observed = walk(upper)
        expected = EDIT_EXPECTED.get(upper, "default")
        if observed != expected:
            raise ValueError(f"edit code {code}: resident {observed}, expected {expected}")
        result.append(observed if observed != "default" else "numeric-prefix" if digit is not None else "beep")
    return result


def plain_selector(disassembly):
    walk = selector(disassembly, "TTYIN1", 1163, PLAIN_BODIES, r"PVAR\s+\[pvar1\]")
    # This selector has only equality tests against literal codes. All other codes
    # have the same path; still verify the full domain against the source-derived map.
    special = {}
    for c in range(65536):
        observed = walk(c)
        if observed != PLAIN_EXPECTED.get(c, "ordinary-or-restore"):
            raise ValueError(f"plain code {c}: unexpected resident selector {observed}")
        if observed != "ordinary-or-restore":
            special[str(c)] = observed
    return special


def parse_export(text):
    """Validate range coverage, ordering and completion; values are inert text."""
    head, separator, code = text.partition("\nCODE DO.EDIT.COMMAND\n")
    edit, separator2, read = code.partition("\nCODE TTYIN1\n")
    if not separator or not separator2 or not read.endswith("\nEND MEDLEY-EXEC-BINDINGS\n"):
        raise ValueError("incomplete guest export")
    if "frame name: IL:TTYIN1" not in read:
        raise ValueError("not the resident reader routine")
    lines = iter(head.splitlines())
    if next(lines, None) != "MEDLEY-EXEC-BINDINGS 1":
        raise ValueError("wrong export version")

    def row(kind):
        prefix = kind + " "
        line = next(lines, "")
        if not line.startswith(prefix) or len(line) == len(prefix):
            raise ValueError(f"expected {kind} row")
        return line[len(prefix):]

    metadata = {name.lower(): row(name) for name in
                ("PROFILE", "FLAGS", "RESTORE", "MODIFIERS", "INTERRUPTS", "WINDOW", "MENU")}
    if metadata["profile"] != '"XCL-USER" "XCL"':
        raise ValueError("not the startup XCL profile")
    for name in ("flags", "restore", "interrupts", "window", "menu"):
        if not re.fullmatch(r"(?:NIL|\(.+\))", metadata[name]):
            raise ValueError(f"malformed {name} metadata")
    if not re.fullmatch(r"\d+", metadata["modifiers"]):
        raise ValueError("malformed modifier marker")
    count = int(row("COMMAND-TABLES"))
    if not 1 <= count <= 16:
        raise ValueError("unexpected command table count")
    commands = [row("COMMANDS") for _ in range(count)]
    if any(not re.fullmatch(r'\("[^"\n]+"(?: "[^"\n]+")*\)', names) for names in commands):
        raise ValueError("malformed command names")
    keys = []
    for k in range(KEY_COUNT):
        contents = row(f"KEY {k}")
        if not re.fullmatch(r"(?:NIL|\(.+\)) \(.+\) \(.+\)", contents):
            raise ValueError(f"malformed key row {k}")
        keys.append(contents)
    if row("ENDKEY") != str(KEY_COUNT):
        raise ValueError("wrong ENDKEY count")
    normalized = []
    for c in range(256):
        match = re.fullmatch(r"(\d+) (\d+) (NIL|[0-9])", row("EDIT"))
        if not match or int(match[1]) != c:
            raise ValueError(f"invalid edit row {c}")
        upper = int(match[2])
        digit = None if match[3] == "NIL" else int(match[3])
        if upper != (c - 32 if 97 <= c <= 122 else c) or digit != (c - 48 if 48 <= c <= 57 else None):
            raise ValueError(f"unexpected edit normalization for {c}")
        normalized.append((c, upper, digit))
    syntax = []
    end = -1
    for line in lines:
        match = re.fullmatch(
            r"SYNTAX (\d+) (\d+) (\(IL:(?:NONE|EOL|CHARDELETE|WORDDELETE|WORDSEPR|LINEDELETE|"
            r"RETYPE|CNTRLV) (?:IL:[A-Z-]+|\(IL:(?:MACRO|INFIX|SPLICE) .+\))\))", line)
        if not match or int(match[1]) != end + 1 or not end < int(match[2]) <= 65535:
            raise ValueError(f"invalid syntax run after {end}")
        end = int(match[2])
        syntax.append([int(match[1]), end, match[3]])
    if end != 65535:
        raise ValueError("syntax does not cover the 16-bit character space")
    return {**metadata, "commands": commands, "guest_key_actions": keys, "syntax_runs": syntax,
            "edit": edit_selector(edit, normalized), "plain_special": plain_selector(read)}


# These probes type only synthetic text into a fresh guest. Queue injection is
# downstream of Maiko and the interrupt layer; the X harness still submits the
# outer Exec forms. Keep cases short enough to fit in the guest typeahead ring.
SEQUENCES = {
    "negative": ((34, 97, 98, 99, 100, 301, 62, 88, 381, 34, 13), '"abcXd"'),
    "two-digit": ((34, *map(ord, "abcdefghijklmnop"), 305, 50, 316, 88, 381, 34, 13),
                  '"abcdXefghijklmnop"'),
    "edit-escape": ((34, 97, 98, 99, 100, 283, 316, 318, 88, 381, 34, 13), '"Xabcd"'),
    "back-search": ((34, *map(ord, "abXcXd"), 322, 120, 33, 381, 34, 13), '"abXc!Xd"'),
    "forward-zap": ((34, *map(ord, "abXcXd"), 379, 318, 346, 120, 381, 34, 13), '"XcXd"'),
    "repeat-search": ((34, *map(ord, "abXcXd"), 379, 339, 120, 321, 33, 381, 34, 13), '"abXc!Xd"'),
    "wide-edit-fallback": ((34, 97, 306, 1025, 98, 34, 13), '"ab"'),
    "retype-forward": ((34, 97, 18, 120, 98, 34, 13), '"axb"'),
    "retype-twice": ((34, 97, 18, 18, 98, 34, 13), '"ab"'),
    "balance": ((*map(ord, "(1+ 6"), 24), "7"),
    "multiline": ((*map(ord, "(1+"), 13, *map(ord, " 8)")), "9"),
}


def sequence_plan():
    cases = []
    for index, (name, (codes, _)) in enumerate(SEQUENCES.items()):
        initializer = ":error" if index == 0 else ":append"
        wire = " ".join(map(str, codes))
        cases.append({"case": name,
                      "queue": rf"(progn (every #'il::|\\PUTSYSBUF| '({wire})))",
                      "record": f'(with-open-file (s "{{UNIX}}/state/exec-sequences.out" '
                                f':direction :output :if-exists {initializer}) '
                                f'(format s "{name} ~s~%" *))'})
    return cases


def check_sequences(text):
    lines = text.splitlines()
    if len(lines) != len(SEQUENCES):
        raise ValueError(f"sequence row count {len(lines)}; expected {len(SEQUENCES)}")
    for line, (name, (_, expected)) in zip(lines, SEQUENCES.items()):
        if line != f"{name} {expected}":
            raise ValueError(f"sequence {name}: expected {expected}; got {line!r}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("probe", help="emit the single Lisp form to exec-bindings.lisp")
    sub.add_parser("sequence-plan", help="emit the ordered safe logical input fixtures as JSON")
    sequences = sub.add_parser("check-sequences", help="check closed synthetic guest results")
    sequences.add_argument("file", type=Path)
    dump = sub.add_parser("check", help="validate against the pinned startup export; emit canonical JSON")
    dump.add_argument("file", type=Path)
    dump.add_argument("--structural-only", action="store_true",
                      help="validate domains/selectors but allow a changed binding payload")
    args = parser.parse_args()
    if args.command == "probe":
        print(GUEST_FORM, end="")
        return
    if args.command == "sequence-plan":
        print(json.dumps(sequence_plan(), indent=2))
        return
    try:
        if args.command == "check-sequences":
            check_sequences(args.file.read_text(encoding="ascii"))
            print(f"{len(SEQUENCES)} logical sequences matched")
            return
        data = parse_export(args.file.read_text(encoding="ascii"))
        canonical = json.dumps(data, indent=2, sort_keys=True) + "\n"
        digest = hashlib.sha256(canonical.encode("ascii")).hexdigest()
        if not args.structural_only and digest != REFERENCE_SHA256:
            raise ValueError(f"canonical fingerprint mismatch: {digest} (expected {REFERENCE_SHA256})")
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(canonical, end="")


if __name__ == "__main__":
    main()
