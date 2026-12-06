#!/usr/bin/env python3
"""Inspect Graphic Editor v3 line and group drawings in the released BIN v5 encoding.

Wire evidence: l-bin defs 97, dump 186 and load 310. Drawing schema:
graphic-editor/interim-file-format 19. The grammar below consumes FORM and
SETQ as delimiters. Names, including constructor names, are plain data.
"""

import argparse
import json
import struct
from pathlib import Path


MAX_BYTES = 64 * 1024
FORM, EOF, ATTRIBUTES, VERSION = range(0xF010, 0xF014)
STORE, SYMBOL, PACKAGE_SYMBOL = range(0xF015, 0xF018)
SETQ = 0xF023
INITIALIZED_ARRAY = 0xF029


class Reader:
    def __init__(self, data):
        self.data = data
        self.pos = 0
        # Only atoms and validated, fixed-size option lists can be fetched.
        self.table = []

    def fail(self, message):
        raise ValueError(f"byte {self.pos}: {message}")

    def take(self, n):
        end = self.pos + n
        if end > len(self.data):
            self.fail("truncated record")
        result = self.data[self.pos:end]
        self.pos = end
        return result

    def word(self):
        return int.from_bytes(self.take(2), "little")

    def peek(self):
        op = self.word()
        self.pos -= 2
        return op

    def expect(self, word):
        actual = self.word()
        if actual != word:
            self.fail(f"expected {word:#06x}, found {actual:#06x}")

    def reserve(self):
        self.table.append(None)
        return len(self.table) - 1

    def sequence(self, length=None):
        op = self.word()
        count = op & 0x7ff
        if op >> 11 != 0x14 or (length is not None and count != length):
            self.fail("unsupported list encoding or length")
        if count > (len(self.data) - self.pos) // 2:
            self.fail("list length exceeds remaining input")
        # INITIALIZE-LIST reserves one slot per tail before reading any item.
        self.table.extend([None] * count)
        return count

    def fetch(self, op):
        index = op & 0xFFF
        if index >= len(self.table) or self.table[index] is None:
            self.fail(f"unsupported or missing table entry {index}")
        return self.table[index]

    def string(self):
        op = self.word()
        if op >> 12 == 1:
            value = self.fetch(op)
            if not isinstance(value, str):
                self.fail("expected string reference")
            return value
        if op >> 12 != 2:
            self.fail("expected immediate string")
        length = op & 0xFFF
        raw = self.take(length)
        if length % 2 and self.take(1) != b'\0':
            self.fail("unsupported string padding")
        if any(c < 32 or c > 126 for c in raw):
            self.fail("unsupported string character")
        value = raw.decode("ascii")
        self.table.append(value)
        return value

    def read_symbol(self):
        op = self.word()
        if op >> 12 == 1:
            value = self.fetch(op)
        else:
            index = self.reserve()
            if op == PACKAGE_SYMBOL:
                prefix = self.string()
            elif op == SYMBOL:
                prefix = None
            else:
                self.fail("expected symbol")
            value = (prefix, self.string())
            self.table[index] = value
        return value

    def symbol(self, name, package=None):
        if self.read_symbol() != (package, name):
            self.fail(f"expected symbol {name!r} with prefix {package!r}")

    def attribute_key(self, name):
        # The writer spells these internal keys with a two-part prefix.
        self.expect(PACKAGE_SYMBOL)
        self.reserve()
        self.sequence(2)
        if self.string() != "GRAPHIC-EDITOR":
            self.fail("unexpected attribute package")
        self.symbol("INTERNAL", "SI")
        if self.string() != name:
            self.fail(f"expected {name}")

    def integer(self):
        value = self.word()
        if value >= 0x1000:
            self.fail("expected immediate integer")
        return value - 4096 if value >= 2048 else value

    def quote(self):
        self.sequence(2)
        self.symbol("QUOTE")


    def keyword_value(self, name):
        self.symbol(name, "")
        self.quote()

    def boolean(self):
        value = self.read_symbol()
        if value not in ((None, "T"), (None, "NIL")):
            self.fail("expected T or NIL")
        return value == (None, "T")

    def options(self):
        if self.peek() >> 12 == 1:
            options = self.fetch(self.word())
            if not isinstance(options, dict):
                self.fail("expected drawing options reference")
            return options
        index = len(self.table)
        count = self.sequence()
        options = {}
        if count == 4:
            self.symbol("GRAY-LEVEL", "")
            self.expect(0xf033)
            bits = (self.word() << 16) | self.word()
            gray, = struct.unpack(">f", bits.to_bytes(4, "big"))
            if not 0 <= gray <= 1:
                self.fail("unsupported gray level")
            options["gray_level"] = gray
        elif count != 2:
            self.fail("unsupported drawing options")
        self.symbol("OPAQUE", "")
        options["opaque"] = self.boolean()
        self.table[index] = options
        return options

    def constructor(self):
        self.expect(STORE)
        self.reserve()
        self.expect(FORM)
        return self.sequence()

    def entity(self, depth):
        if depth > 32:
            self.fail("group depth exceeds inspection limit")
        arity = self.constructor()
        self.symbol("REMAKE-ENTITY")
        self.quote()
        flavor = self.read_symbol()
        if (flavor, arity) not in (((None, "GROUP-ENTITY"), 10), ((None, "LINE-ENTITY"), 18)):
            self.fail("unsupported entity type or constructor arity")
        self.keyword_value("NAME")
        op = self.peek()
        if op >> 12 == 2 or (op >> 12 == 1 and isinstance(self.fetch(op), str)):
            name = self.string()
        else:
            self.symbol("NIL")
            name = None
        item = dict(type=flavor[1], name=name)
        self.keyword_value("OUTLINE-DRAWING-OPTIONS")
        item["outline_drawing_options"] = self.options()
        self.keyword_value("INSIDE-DRAWING-OPTIONS")
        item["inside_drawing_options"] = self.options()
        if flavor[1] == "GROUP-ENTITY":
            self.keyword_value("ENTITIES")
            item["entities"] = [self.entity(depth + 1) for _ in range(self.sequence())]
        else:
            for key in ("X1", "Y1", "X2", "Y2"):
                self.keyword_value(key)
                item[key.lower()] = self.integer()
            self.keyword_value("ARROW-PARAMETERS")
            self.symbol("NIL")
            item["arrow_parameters"] = None
        return item


def inspect_drawing(data):
    if len(data) > MAX_BYTES:
        raise ValueError("file exceeds inspection limit")
    r = Reader(data)
    r.expect(VERSION)
    r.expect(5)
    r.expect(ATTRIBUTES)
    r.sequence(6)
    r.symbol("PACKAGE", "")
    if r.string() != "GRAPHIC-EDITOR":
        r.fail("expected GRAPHIC-EDITOR package")

    r.attribute_key("DRAWING-FILE-VERSION")
    r.expect(3)
    r.attribute_key("DRAWINGS-IN-FILE")
    names = [r.string() for _ in range(r.sequence())]
    if not names:
        r.fail("expected at least one drawing")
    r.expect(SETQ)
    r.symbol("*THE-DRAWINGS*")
    r.sequence(len(names))
    drawings = [read_drawing(r, name) for name in names]
    r.expect(EOF)
    if r.pos != len(data):
        r.fail("trailing data")
    return dict(bin_version=5, drawing_file_version=3, drawings=drawings)


def read_drawing(r, name):
    if r.constructor() != 7:
        r.fail("unsupported drawing constructor arity")
    r.symbol("REMAKE-DRAWING")
    r.quote()
    if r.string() != name:
        r.fail("drawing name disagrees with attributes")
    r.quote()
    r.expect(INITIALIZED_ARRAY)
    r.expect(0x5001)  # Vector with one option.
    r.reserve()
    capacity = r.integer()
    if capacity < 0:
        r.fail("negative vector dimension")
    r.symbol("LEADER-LIST", "")
    r.sequence(1)
    count = r.integer()
    if not 0 <= count <= capacity:
        r.fail("fill pointer outside vector")
    if r.integer() != capacity:
        r.fail("vector initializer length disagrees with dimension")
    entities = [r.entity(0) for _ in range(count)]
    for _ in range(capacity - count):
        r.symbol("NIL")

    r.symbol("VIEW-TRANSFORM", "")
    r.quote()
    r.sequence(6)
    transform = [r.integer() for _ in range(6)]
    r.symbol("SKETCH-P", "")
    r.quote()
    return dict(drawing_name=name, entity_count=count, entity_capacity=capacity,
                entities=entities, view_transform=transform, sketch_p=r.boolean())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    args = parser.parse_args()
    try:
        with args.drawing.open("rb") as stream:
            result = inspect_drawing(stream.read(MAX_BYTES + 1))
    except (ValueError, OSError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
