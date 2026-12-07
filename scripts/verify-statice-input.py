#!/usr/bin/env python3
"""Check tokened Statice 466 guest receipts against the retained loaded maps.

Copy verify-statice-input.lisp into the private /work NFS export and LOAD it
from a disposable Listener. Evaluate VERIFY-STATICE-INPUT with a new guest
output pathname and token for each suite. Pass their host-side paths here.
"""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import sys

KEYBOARD_BITS = range(16)
ROOTS = {"STATICE-BROWSER": (62, 7), "ACCEPT-VALUES": (66, 2),
         "DBFS-OPERATIONS": (58, 19)}
TABLE_ORDER = {
    "STATICE-BROWSER": ["STATICE-BROWSER", "HELP-PROGRAM", "Colon Full Command",
                        "Standard arguments", "Standard scrolling"],
    "ACCEPT-VALUES": ["ACCEPT-VALUES", "Standard scrolling", "Standard arguments"],
    "DBFS-OPERATIONS": ["DBFS-OPERATIONS", "Colon Full Command",
                        "Standard arguments", "Standard scrolling"],
}
KEY = re.compile(r'KEY \(\(".*?" (\d+) (\d+)\)\) (\S+)')
TOKEN = re.compile(r'\s*("(?:[^"\\]|\\.)*"|[()]|[^\s()"]+)')


def normalize(handler):
    package, colon, symbol = handler.upper().replace("::", ":").partition(":")
    package = {"COMMAND-PROCESSOR": "CP", "DYNAMIC-WINDOWS": "DW"}.get(package, package)
    return package + colon + symbol


def read_form(line):
    tokens = iter(TOKEN.findall(line))

    def read(token):
        if token == "(":
            values = []
            for item in tokens:
                if item == ")":
                    return values
                values.append(read(item))
            raise ValueError("missing close parenthesis")
        if token.startswith('"'):
            return re.sub(r"\\(.)", r"\1", token[1:-1])
        if re.fullmatch(r"-?\d+", token):
            return int(token)
        return token

    result = read(next(tokens))
    if next(tokens, None) is not None:
        raise ValueError("extra input after record")
    return result


def retained_maps(paths):
    entries = defaultdict(list)
    tables = defaultdict(list)
    for path in paths:
        root = None
        for line in path.read_text().splitlines():
            if line.startswith("ROOT "):
                root = read_form("(" + line + ")")[1].upper()
                if root == "ACCEPT VALUES":
                    root = "ACCEPT-VALUES"
            elif root in ROOTS and line.startswith("TABLE "):
                tables[root].append(read_form("(" + line + ")")[1])
            elif root in ROOTS and (match := KEY.fullmatch(line)):
                code, bits, handler = match.groups()
                entries[root].append((tables[root][-1], [[int(code), int(bits)]],
                                      normalize(handler)))
    return entries, tables


def require(test, description):
    if not test:
        raise ValueError(description)


def receipt(path, token):
    raw = path.read_bytes()
    records = [read_form(line) for line in raw.decode("ascii").splitlines() if line]
    require(len(records) >= 2, "missing guest records")
    begin, end = records[0], records[-1]
    require(begin[:2] == [":BEGIN", token] and end == [":END", *begin[1:]],
            "missing or mismatched guest completion token")
    suite = begin[2]
    by_kind = defaultdict(list)
    for kind, *record in records[1:-1]:
        by_kind[kind].append(record)
    report = {"suite": suite, "token": token, "bytes": len(raw),
              "sha256": hashlib.sha256(raw).hexdigest()}
    return by_kind, report


def guest_maps(records):
    maps = defaultdict(list)
    tables = defaultdict(list)
    for root, table in records[":TABLE"]:
        tables[root.upper()].append(table)
    for root, owner, keys, handler in records[":MAP"]:
        maps[root.upper()].append((owner, keys, normalize(handler)))
    return dict(maps), dict(tables)


def check_receipt(path, token, baseline):
    by_kind, report = receipt(path, token)
    suite = report["suite"]
    if suite in (":MAPS", ":DISPATCH"):
        menus = defaultdict(dict)
        maps, tables = guest_maps(by_kind)
        require((maps, tables) == baseline and tables == TABLE_ORDER,
                "loaded map or inheritance differs from the baseline")
        require(all(len(keys) == 1 and handler != ":PREFIX"
                    for rows in maps.values() for _, keys, handler in rows),
                "unexpected CP prefix closure")
        for root, level, name, button, bits, _gestures, handler in by_kind[":MENU"]:
            target = (root.upper(), level, name)
            require((button, bits) not in menus[target], f"duplicate pointer case {target}")
            menus[target][button, bits] = handler
        all_gestures = {(button, bits) for button in range(3) for bits in range(32)}
        for target, matrix in menus.items():
            require(set(matrix) == all_gestures, f"incomplete pointer matrix {target}")
            direct = {gesture for gesture, handler in matrix.items() if handler != "NIL"}
            require(direct == {(0, 0), (2, 0)}, f"unexpected direct gestures {target}: {direct}")
        counts = Counter(root for root, _, _ in menus)
        require(counts == {root: value[1] for root, value in ROOTS.items()},
                f"menu target counts differ: {counts}")
        expected_neighbors = {
            (root, key[0][0], bits): ("NIL", "NIL")
            for root, rows in maps.items() for _, key, _ in rows for bits in KEYBOARD_BITS
        }
        for root, rows in maps.items():
            for owner, ((code, bits),), handler in rows:
                expected_neighbors[root, code, bits] = (handler, owner)
        neighbors = {(root.upper(), *key): (normalize(handler), owner)
                     for root, key, handler, owner in by_kind[":NEIGHBOR"]}
        require(neighbors == expected_neighbors and len(neighbors) == len(by_kind[":NEIGHBOR"]),
                "keyboard modifier lookup differs from exact loaded entries")
        require(sum(handler != "NIL" for handler, _ in neighbors.values())
                == sum(map(len, maps.values())), "duplicate effective key")
        report["keyboard_modifier_lookups"] = len(neighbors)
        report.update(map_entries={root: len(rows) for root, rows in maps.items()},
                      menu_gestures=sum(map(len, menus.values())))
        if suite == ":DISPATCH":
            report.update(check_dispatch(by_kind[":CASE"], maps))
    elif suite == ":REGISTERS":
        registers = by_kind[":REGISTER"]
        keys = [[code, 0] for code in range(32, 127)]
        keys.extend([65, bits] for bits in KEYBOARD_BITS if bits)
        require([row[0] for row in registers] == keys, "incomplete register matrix")
        timeouts = []
        for key, stored, save, restore in registers:
            if (stored, save, restore) == ("T", "NIL", "NIL"):
                continue
            if (key[1] and stored == restore == "NIL" and isinstance(save, list)
                    and save[:2] == [":ERROR", "SYS:FATAL-ERROR"]
                    and save[2].startswith("Timeout: body took longer")):
                timeouts.append(key)
                continue
            raise ValueError(f"unexpected register result for {key}: {stored}, {save}, {restore}")
        report["registers_verified"] = len(keys) - len(timeouts)
        report["modified_register_timeouts"] = timeouts
    else:
        raise ValueError(f"unknown suite {suite}")
    return report


def transition(key, mode="NIL", value=1):
    code, _ = key
    sign = (value > 0) - (value < 0)
    if code == 45:
        return [":SIGN", mode, value, ":SIGN", -1]
    if code == 14:
        return [":INFINITY", mode, value, ":INFINITY", sign * 2**40]
    if code == 85:
        return [":CONTROL-U", mode, value, ":CONTROL-U", value * 4]
    digit = code - 48
    next_value = ((-1 if value < 0 else 1) * (10 * abs(value) + digit)
                  if mode == ":DIGITS" else sign * digit)
    return [":DIGIT", mode, value, ":DIGITS", next_value]


def scroll_result(mode, value):
    scroll_mode = {"NIL": ":SCREEN", ":SIGN": ":SCREEN", ":INFINITY": ":END"}.get(mode, ":LINE")
    return ["CP:COM-SCROLL-WINDOW", [scroll_mode, value], ":ACCELERATOR"]


def direct_result(root, key, handler):
    _, name = handler.split(":")
    command = name.removesuffix("-COMMAND-ACCELERATOR")
    arguments = "NIL"
    if name.startswith("SCROLL-WINDOW-"):
        if command.endswith(("-BEGINNING", "-END")):
            arguments = [":" + command.split("-")[-1]]
        else:
            backward = "BACKWARD" in command
            arguments = [":SCREEN", -1 if backward else 1]
            if command.endswith("-X"):
                arguments.append(":X")
            if command.endswith("-TYPEOUT"):
                arguments.extend([":Y", "T"])
        command = "COM-SCROLL-WINDOW"
    elif command.startswith("SCROLL-SEARCH-"):
        command, direction = command.rsplit("-", 1)
        arguments = [":" + direction]
    elif command in ("SAVE-SCROLL-POSITION", "RESTORE-SCROLL-POSITION"):
        pass
    elif root == "STATICE-BROWSER":
        if command == "HELP-KEY":
            return ["DW:COM-HELP", "NIL", ":ACCELERATOR"]
        if command in ("C-N-ACCELERATOR", "C-P-ACCELERATOR"):
            command = "COM-NEXT-CANDIDATE" if key == [78, 1] else "COM-PREVIOUS-CANDIDATE"
            arguments = [1]
        return ["STATICE:" + command, arguments, ":ACCELERATOR"]
    else:
        if command.startswith("COM-"):
            arguments = [1]
        if command.endswith("HIGHLIGHTED-CHOICE"):
            arguments = [":FIXTURE-QUERY", ":EDIT-OLD", "T" if key == [69, 1] else "NIL",
                         ":RESET-TO-NIL", "T" if key == [68, 1] else "NIL"]
            command = "COM-EDIT-ACCEPT-VALUES-QUERY-VALUE"
        return ["DW:" + command, arguments, ":ACCELERATOR"]
    return ["CP:COM-" + command.removeprefix("COM-"), arguments, ":ACCELERATOR"]


def check_dispatch(cases, maps):
    expected = {(root, tuple(keys[0])): (owner, handler)
                for root, rows in maps.items() for owner, keys, handler in rows}
    observed = set()
    outcomes = Counter()
    extra = Counter()
    mixed_prefixes = ((), ((45, 1),), ((50, 2),), ((85, 1),), ((45, 1), (48, 1)),
                      ((45, 1), (50, 1)), ((50, 3), (85, 1)), ((45, 1), (85, 1)),
                      ((45, 1), (50, 1), (85, 1)))
    mixed = {(*prefix, last, (154, 0)) for prefix in mixed_prefixes
             for last in ((45, 1), (50, 2), (85, 1), (14, 3))}
    fixed_extra = {
        (":DISALLOWED", ((50, 1), (62, 2))),
        (":UNBOUND", ((81, 0),)), (":UNBOUND", ((78, 4),)),
        (":SEED", ((81, 0),)), (":RUBOUT", ((135, 0), (154, 0))),
        (":CLEAR", ((130, 0), (154, 0))), (":SCROLL-FALLBACK", ((86, 1), (154, 0))),
    }
    for root, label, keys, trace, result in cases:
        root = root.upper()
        sequence = tuple(map(tuple, keys))
        matches = [[record[1], normalize(record[2]), record[3]]
                   for record in trace if record[0] == ":LOOKUP"]
        reads = [record[1] for record in trace if record[0] == ":READ"]
        command = [normalize(result[0]), *result[1:]]
        if label in (":DIRECT", ":NUMERIC", ":FULL-COMMAND"):
            index = (root, sequence[0])
            require(index in expected and index not in observed, f"unexpected dispatch case {index}")
            owner, handler = expected[index]
            observed.add(index)
            if label == ":FULL-COMMAND":
                expected_result = (["DW:COM-HELP", ["NIL"], ":ACCELERATOR"]
                                   if root == "STATICE-BROWSER"
                                   else ["DARC:COM-HELP", "NIL", ":ACCELERATOR"])
            elif label == ":DIRECT":
                expected_result = direct_result(root, keys[0], handler)
        else:
            require((label, sequence) in fixed_extra or (label == ":MIXED" and sequence in mixed),
                    f"unexpected extra dispatch case {root} {label} {keys}")
            extra[root, label, sequence] += 1
        required_reads = keys[:1] if label == ":FULL-COMMAND" else keys
        require(reads == required_reads, f"{root} {label} {keys} read {reads}")
        require(matches == [[key, binding[1], binding[0]]
                            for key in required_reads
                            for binding in [expected.get((root, tuple(key)), ("NIL", "NIL"))]],
                f"{root} {label} {keys} lookup mismatch: {matches}")
        if label in (":NUMERIC", ":MIXED", ":DISALLOWED"):
            mode, value = "NIL", 1
            transitions = []
            for key in keys[:-1]:
                step = transition(key, mode, value)
                mode, value = step[-2:]
                transitions.append(step)
            args = [record[1:] for record in trace if record[0] == ":ARGUMENT"]
            require(args == transitions, f"{root} {keys} argument transitions: {args}")
            expected_result = ["NIL", "NIL"] if label == ":DISALLOWED" else scroll_result(mode, value)
        elif label == ":UNBOUND":
            expected_result = ["NIL", "NIL"]
        elif label == ":SEED":
            expected_result = [":SEED", [81, 0], ":PROBE"]
        elif label in (":RUBOUT", ":CLEAR", ":SCROLL-FALLBACK"):
            expected_result = scroll_result("NIL", 1)
        require(command == expected_result,
                f"{root} {label} {keys} returned {command}, expected {expected_result}")
        outcomes[label] += 1
    require(observed == set(expected), f"missing dispatch cases: {set(expected) - observed}")
    require(extra == {(root, label, sequence): 1 for root in ROOTS
                      for label, sequence in fixed_extra | {(":MIXED", seq) for seq in mixed}},
            "mixed argument or fallthrough cases differ")
    return {"dispatch": dict(outcomes)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--retained-maps", type=Path, nargs=2,
                        metavar=("BROWSER", "FORM_MAINTENANCE"))
    source.add_argument("--baseline-receipt", nargs=2, metavar=("PATH", "TOKEN"),
                        help="a separate guest :maps receipt captured before the comparison")
    parser.add_argument("--receipt", nargs=2, action="append", required=True,
                        metavar=("PATH", "TOKEN"))
    args = parser.parse_args()
    try:
        baseline_path = None
        if args.retained_maps:
            baseline = tuple(map(dict, retained_maps(args.retained_maps)))
        else:
            path, token = args.baseline_receipt
            baseline_path = Path(path).resolve()
            records, report = receipt(baseline_path, token)
            require(report["suite"] == ":MAPS", "baseline must be a separate :maps receipt")
            baseline = guest_maps(records)
            check_receipt(baseline_path, token, baseline)
        require({root: len(rows) for root, rows in baseline[0].items()}
                == {root: value[0] for root, value in ROOTS.items()},
                "invalid map baseline")
        for path, token in args.receipt:
            require(Path(path).resolve() != baseline_path, "receipt must differ from the baseline")
            print(json.dumps(check_receipt(Path(path), token, baseline), sort_keys=True))
    except (OSError, ValueError, IndexError, StopIteration) as exc:
        print(f"verification failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
