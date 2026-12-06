#!/usr/bin/env python3
"""Count framed CADR loader operations without constructing or loading Lisp objects."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import struct

from cadr_qfasl_stream import QfaslError, evacuated_words, qfasl_nibbles


MAGIC = (0o143150, 0o71660)
MAX_BYTES = 4 * 1024 * 1024
SYSTEM46 = """ERR NOOP INDEX SYMBOL LIST TEMP-LIST FIXED FLOAT ARRAY EVAL MOVE
FRAME UNUSED7 ARRAY-PUSH STOREIN-SYMBOL-VALUE STOREIN-FUNCTION-CELL
STOREIN-PROPERTY-CELL FETCH-SYMBOL-VALUE FETCH-FUNCTION-CELL FETCH-PROPERTY-CELL
APPLY END-OF-WHACK END-OF-FILE SOAK FUNCTION-HEADER FUNCTION-END
MAKE-MICRO-CODE-ENTRY SAVE-ENTRY-POINT MICRO-CODE-SYMBOL MICRO-TO-MICRO-LINK
MISC-ENTRY QUOTE-POINTER S-V-CELL FUNCELL CONST-PAGE SET-PARAMETER INITIALIZE-ARRAY
UNUSED UNUSED1 UNUSED2 UNUSED3 UNUSED4 UNUSED5 UNUSED6 STRING STOREIN-ARRAY-LEADER
INITIALIZE-NUMERIC-ARRAY REMOTE-VARIABLE PACKAGE-SYMBOL EVAL1 FILE-PROPERTY-LIST
REL-FILE""".split()
SYSTEM303 = SYSTEM46.copy()
SYSTEM303[12] = "LIST-COMPONENT"
SYSTEM303[26:31] = ["NULL-ARRAY-ELEMENT", "NEW-FLOAT", "UNUSED10", "UNUSED11", "UNUSED12"]
SYSTEM303[37] = "CHARACTER"
SYSTEM303.extend(["RATIONAL", "COMPLEX", "LARGE-INDEX", "STOREIN-SYMBOL-CELL"])
PROFILES = {"system46": SYSTEM46, "system303": SYSTEM303}

# (direct 16-bit operands, nested groups), in stream order.
SHAPES = {}
for names, shape in [
    ("NOOP END-OF-WHACK END-OF-FILE FUNCTION-END SAVE-ENTRY-POINT", (0, 0)),
    ("INDEX EVAL MICRO-CODE-SYMBOL CONST-PAGE", (1, 0)),
    ("MOVE LARGE-INDEX", (2, 0)),
    ("STOREIN-ARRAY-LEADER", (3, 0)),
    ("STOREIN-SYMBOL-VALUE STOREIN-FUNCTION-CELL STOREIN-PROPERTY-CELL", (1, 1)),
    ("STOREIN-SYMBOL-CELL", (1, 2)),
    ("FETCH-SYMBOL-VALUE FETCH-FUNCTION-CELL FETCH-PROPERTY-CELL FILE-PROPERTY-LIST "
     "EVAL1 QUOTE-POINTER S-V-CELL FUNCELL MICRO-TO-MICRO-LINK", (0, 1)),
    ("ARRAY-PUSH FUNCTION-HEADER RATIONAL COMPLEX SET-PARAMETER", (0, 2)),
]:
    SHAPES.update(dict.fromkeys(names.split(), shape))


class Reader:
    def __init__(self, words, profile):
        self.words = words
        self.names = PROFILES[profile]
        self.position = 0
        self.counts = Counter()

    def take(self, count=1):
        start = self.position
        if count > len(self.words) - start:
            raise QfaslError(f"truncated at unit {start}, need {count} units")
        self.position += count
        return start

    def word(self):
        return self.words[self.take()]

    def group(self, depth=0, array_element=False):
        start = self.position
        header = self.word()
        opcode = header & 63
        if depth > 128 or not header & 0x8000 or opcode >= len(self.names):
            raise QfaslError(f"invalid header or nesting at unit {start}")
        name = self.names[opcode]
        self.counts[name] += 1
        length = (header >> 6) & 255
        if length == 255:
            length = self.word()
        flag = bool(header & 0x4000)

        def expect(n):
            if length != n:
                raise QfaslError(f"{name} at unit {start}: expected length {n}, got {length}")

        def children(n):
            for _ in range(n):
                self.group(depth + 1)

        if name in SHAPES:
            raw, nested = SHAPES[name]
            expect(raw)
            if depth and name in ("END-OF-FILE", "END-OF-WHACK"):
                raise QfaslError(f"nested terminator at unit {start}")
            self.take(raw)
            children(nested)
        elif name in ("STRING", "SYMBOL", "CHARACTER", "FIXED", "FLOAT", "NEW-FLOAT"):
            if name == "FLOAT":
                expect(2 if flag else 3)
            pos = self.take(length)
            if name == "FIXED" and length <= 2:
                value = 0
                for word in self.words[pos:self.position]:
                    value = (value << 16) | word
                return -value if flag else value
        elif name in ("LIST", "TEMP-LIST", "LIST-COMPONENT", "SOAK", "APPLY"):
            expect(1)
            children(self.word() + int(name in ("SOAK", "APPLY")))
        elif name == "PACKAGE-SYMBOL":
            count = self.word() if length == 1 else length
            children(2 if self.names is SYSTEM303 and count == 0o402 else count)
        elif name == "ARRAY":
            expect(0)
            children(6 + int(flag))
        elif name == "FRAME":
            expect(3)
            boxed, unboxed, units = self.word(), self.word(), self.word()
            if not boxed or units != boxed + 2 * unboxed:
                raise QfaslError(f"inconsistent frame sizes at unit {start}")
            for _ in range(boxed):
                children(1)
                self.take()
            self.take(2 * unboxed)
        elif name in ("INITIALIZE-ARRAY", "INITIALIZE-NUMERIC-ARRAY"):
            # CVPTS writes a redundant direct count of one before its nested INDEX.
            cvpts_shape = (self.names is SYSTEM46 and name == "INITIALIZE-NUMERIC-ARRAY"
                           and self.words[self.position:self.position + 1] == [0x8042])
            if length != 1 or not cvpts_shape:
                expect(0)
            children(1)
            count = self.group(depth + 1)
            if count is None or count < 0:
                raise QfaslError(f"{name} at unit {start}: requires a literal nonnegative count")
            if name == "INITIALIZE-NUMERIC-ARRAY":
                self.take(count)
            else:
                for _ in range(count):
                    self.group(depth + 1, array_element=True)
        elif name == "NULL-ARRAY-ELEMENT" and array_element:
            expect(0)
        elif name == "MAKE-MICRO-CODE-ENTRY":
            expect(1)
            children(2)
            self.take()
        else:
            raise QfaslError(f"unsupported {name} at unit {start}")
        return None

    def inventory(self):
        if tuple(self.words[:2]) != MAGIC:
            raise QfaslError("missing QFASL magic")
        self.position = 2
        while True:
            start = self.position
            self.group()
            if self.words[start] & 63 == 22:
                break
        tail = self.words[self.position:]
        if len(tail) > 1 or any(tail):
            raise QfaslError(f"unexpected data after END-OF-FILE at unit {self.position}")
        return {"operations": dict(sorted(self.counts.items())), "end_unit": self.position,
                "padding_units": len(tail)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--profile", choices=PROFILES,
                        help="restrict inspection to one release's opcode table")
    args = parser.parse_args()
    try:
        with args.file.open("rb") as stream:
            raw = stream.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise QfaslError("input exceeds the 4 MiB inventory limit")
        if raw.startswith(struct.pack("<HH", *MAGIC)):
            transport = "little-endian-16"
            if len(raw) % 2:
                raise QfaslError("partial 16-bit unit")
            words = [unit for unit, in struct.iter_unpack("<H", raw)]
        else:
            transport = "ITS-evacuated"
            words = qfasl_nibbles(evacuated_words(raw))
    except (OSError, QfaslError) as error:
        parser.exit(1, f"{args.file.name}: {error}\n")
    profiles = [args.profile] if args.profile else PROFILES
    complete, stopped = {}, {}
    for profile in profiles:
        try:
            complete[profile] = Reader(words, profile).inventory()
        except QfaslError as error:
            stopped[profile] = str(error)
    print(json.dumps({"sha256": hashlib.sha256(raw).hexdigest(), "transport": transport,
                      "complete": complete, "stopped": stopped}, indent=2))
    return 0 if complete else 1


if __name__ == "__main__":
    raise SystemExit(main())
