#!/usr/bin/env python3
"""Read on-disk Medley display-font metadata, without extracting font assets."""

import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import struct
import sys


MAX_FILE_BYTES = 16 * 1024 * 1024
MAX_INPUTS = 512
MAX_CHARSETS = 4096
MAX_ITEMS = 65_536
MAX_PRINT_BYTES = 4096
MAX_NESTING = 12
LABEL = re.compile(rb"[A-Za-z0-9\\][A-Za-z0-9_\\.$&+*-]{0,63} ")
ATOM = re.compile(rb"[A-Za-z0-9][A-Za-z0-9_.$&+*-]{0,63}")
PRINT = 0
SMALLP = 1
BITMAP = 2
WORDBLOCK = 3
FIXP = 5
ILPOINTERARRAY = 6
CONTAINERS = {8, 9, 10}  # ALIST, PLIST, LIST
BITVECTOR = 12


class FormatError(ValueError):
    pass


class Reader:
    def __init__(self, data):
        self.data = data
        self.pos = 0
        self.end = len(data)
        self.types = Counter()
        self.items = 0
        self.charsetno_mismatches = []

    def fail(self, message):
        raise FormatError(f"offset 0x{self.pos:x}: {message}")

    def advance(self, count):
        start = self.pos
        if count < 0 or count > self.end - start:
            self.fail("truncated field or charset record")
        self.pos += count
        return start

    def expect(self, value):
        if not self.data.startswith(value, self.pos, self.end):
            self.fail(f"expected {value!r}")
        self.advance(len(value))

    def number(self, fmt):
        return struct.unpack_from(fmt, self.data, self.advance(struct.calcsize(fmt)))[0]

    def item(self, expected=None, depth=0):
        self.items += 1
        if depth > MAX_NESTING or self.items > MAX_ITEMS:
            self.fail("item nesting or count limit exceeded")
        label = LABEL.match(self.data, self.pos, self.end)
        if label is None:
            self.fail("invalid or overlong item label")
        self.pos = label.end()
        label = label[0][:-1]
        if expected is not None and label != expected:
            self.fail(f"expected item {expected!r}")
        tag = self.number(">B")
        self.types[tag] += 1
        value = None
        if tag == PRINT:
            newline = self.data.find(b"\n", self.pos, min(self.end, self.pos + MAX_PRINT_BYTES + 1))
            if newline < 0:
                self.fail("unterminated or overlong PRINT item")
            # Lexical framing only. Never interpret Lisp read macros or lists.
            value = self.data[self.pos:newline]
            if not value or not all(32 <= byte <= 126 for byte in value):
                self.fail("unsupported PRINT value framing")
            self.pos = newline
        elif tag == SMALLP:
            value = self.number(">H")
        elif tag == FIXP:
            value = self.number(">i")
        elif tag == BITMAP:
            width = self.number(">H")
            height = self.number(">H")
            bits_per_pixel = self.number(">H")
            if bits_per_pixel != 1:
                self.fail("only the one-bit display-font bitmap profile is supported")
            size = ((width + 15) // 16) * 2 * height
            self.advance(size)
            value = {"width": width, "height": height, "raster_bytes": size}
        elif tag in {WORDBLOCK, BITVECTOR}:
            count = self.number(">i")
            if count < 0:
                self.fail("negative word or bit count")
            self.advance(count * 2 if tag == WORDBLOCK else (count + 7) // 8)
        elif tag == ILPOINTERARRAY:
            count = self.number(">i")
            origin = self.number(">B")
            all_fixed = self.number(">B")
            if not 0 <= count <= MAX_ITEMS or origin not in {0, 1} or all_fixed not in {0, 1}:
                self.fail("unsupported pointer-array framing")
            if all_fixed:
                self.advance(count * 4)
            else:
                for index in range(origin, origin + count):
                    self.item(str(index).encode("ascii"), depth=depth + 1)
        elif tag in CONTAINERS:
            while self.item(depth=depth + 1)[0] != b"STOP":
                pass
        else:
            self.fail(f"unsupported item type {tag}")
        self.expect(b"\n")
        return label, tag, value

    def properties(self, first=None):
        properties = {}
        item = first if first is not None else self.item()
        while item[0] != b"STOP":
            label, tag, value = item
            if label in properties:
                self.fail("duplicate property")
            properties[label] = (tag, value)
            item = self.item()
        if item != (b"STOP", PRINT, b"T"):
            self.fail("invalid property terminator")
        return properties

    def numeric(self, key, tagged):
        tag, value = tagged
        if tag not in {SMALLP, FIXP}:
            self.fail(f"expected numeric property {key!r}")
        return value

    def atom(self, key, tagged):
        tag, value = tagged
        if tag != PRINT or ATOM.fullmatch(value) is None:
            self.fail(f"expected simple atom for property {key!r}")
        return value.decode("ascii")

    def charset(self, number, offset, end):
        self.pos, self.end = offset, end
        _, tag, literal = self.item(b"CS")
        if tag != PRINT or re.fullmatch(rb'"[0-9]{1,4}"', literal) is None:
            self.fail("expected quoted decimal charset identifier")
        if int(literal[1:-1]) != number:
            self.fail("charset identifier does not match dispatch table")
        first = self.item()
        bitmap = None
        if first[0] == b"ICS":
            if first[1] != PRINT:
                self.fail("expected PRINT in indirect charset record")
            storage = "indirect"
        else:
            properties = self.properties(first)
            if b"CHARSETNO" in properties:
                stored = self.numeric(b"CHARSETNO", properties[b"CHARSETNO"])
                # The upstream reader overwrites this property with the requested charset.
                if stored != number:
                    self.charsetno_mismatches.append({"dispatch": number, "stored": stored})
            if b"BITMAP" in properties:
                tag, bitmap = properties[b"BITMAP"]
                if tag != BITMAP:
                    self.fail("unexpected BITMAP property type")
            storage = "direct"
        if self.pos != self.end:
            self.fail("trailing bytes in charset record")
        return number, storage, bitmap

    def dispatch(self, pointer, maximum):
        records = []
        slots = maximum + 1
        if pointer < 0:
            number = self.number(">i")
            if number in {-1, -2}:
                layout = "uniform"
                slugs = slots if number == -1 else 0
                if self.pos != self.end:
                    self.fail("trailing bytes after uniform charset marker")
            else:
                layout = "single"
                flag = self.number(">B")
                if not 0 <= number <= maximum or flag not in {1, 2}:
                    self.fail("invalid single-charset marker or remainder flag")
                slugs = maximum if flag == 1 else 0
                records.append(self.charset(number, self.pos, self.end))
        else:
            layout = "vector"
            offsets = [self.number(">i") for _ in range(slots)]
            slugs = offsets.count(-1)
            if any(offset < -1 for offset in offsets):
                self.fail("invalid negative vector entry")
            locations = sorted((offset, number) for number, offset in enumerate(offsets) if offset > 0)
            boundaries = [offset for offset, _ in locations] + [self.end]
            if boundaries[0] != self.pos or any(a >= b for a, b in zip(boundaries, boundaries[1:])):
                self.fail("invalid, duplicate or unaccounted-for charset offset")
            for (start, number), end in zip(locations, boundaries[1:]):
                records.append(self.charset(number, start, end))
        bitmaps = [bitmap for _, _, bitmap in records if bitmap is not None]
        return {
            "layout": layout,
            "slots": slots,
            "slug": slugs,
            "uninstantiated": slots - slugs - len(records),
            "direct": sorted(n for n, storage, _ in records if storage == "direct"),
            "indirect": sorted(n for n, storage, _ in records if storage == "indirect"),
            "bitmaps": len(bitmaps),
            "bitmap_raster_bytes": sum(b["raster_bytes"] for b in bitmaps),
            "max_bitmap_width": max((b["width"] for b in bitmaps), default=0),
            "max_bitmap_height": max((b["height"] for b in bitmaps), default=0),
        }

    def read(self):
        self.expect(b"Medley font\n")
        _, tag, version = self.item(b"VERSION")
        if tag != PRINT or version not in {b'"1"', b'"2"'}:
            self.fail("unsupported font format version")
        self.item(b"DATE")
        self.item(b"OTHERFONTPROPS")
        _, tag, maximum = self.item(b"MAXCHARSET")
        maximum = self.numeric(b"MAXCHARSET", (tag, maximum))
        if not 0 <= maximum < MAX_CHARSETS:
            self.fail("charset slot limit exceeded")
        pointer = self.number(">i")
        if not self.pos < abs(pointer) < self.end:
            self.fail("charset section pointer is out of bounds")
        font = self.properties()
        self.expect(b"CHARSET LOCATIONS\n")
        if abs(pointer) != self.pos:
            self.fail("charset pointer does not match section boundary")
        if font.get(b"FONTDEVICE") != (PRINT, b"DISPLAY"):
            self.fail("expected DISPLAY font device")
        if b"MAXCHARSET" not in font or self.numeric(b"MAXCHARSET", font[b"MAXCHARSET"]) != maximum:
            self.fail("descriptor MAXCHARSET does not match header")
        metadata = {}
        for name, labels in {
            "size": (b"FONTSIZE",), "rotation": (b"ROTATION",),
            "ascent": (b"FONTASCENT", b"\\SFAscent"),
            "descent": (b"FONTDESCENT", b"\\SFDescent"),
            "height": (b"FONTHEIGHT", b"\\SFHeight"),
        }.items():
            present = [label for label in labels if label in font]
            if len(present) > 1:
                self.fail("conflicting font metric aliases")
            if present:
                metadata[name] = self.numeric(present[0], font[present[0]])
        for name, key in (("family", b"FONTFAMILY"), ("encoding", b"FONTCHARENCODING")):
            if key in font:
                metadata[name] = self.atom(key, font[key])
        return {
            "format_version": int(version[1:-1]),
            "font": metadata,
            "charset_section_offset": abs(pointer),
            "charsets": self.dispatch(pointer, maximum),
            "stored_charsetno_mismatches": self.charsetno_mismatches,
            "item_types": dict(self.types),
        }


def inspect(path):
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as stream:
        before = os.fstat(fd)
        if not stat.S_ISREG(before.st_mode) or before.st_size > MAX_FILE_BYTES:
            raise FormatError("expected a regular file no larger than 16 MiB")
        data = stream.read(MAX_FILE_BYTES + 1)
        after = os.fstat(fd)
        if (len(data) > MAX_FILE_BYTES or len(data) != before.st_size or
                (after.st_size, after.st_mtime_ns, after.st_ctime_ns) !=
                (before.st_size, before.st_mtime_ns, before.st_ctime_ns)):
            raise FormatError("file size or metadata changed during read")
    return {
        "filename": Path(path).name,
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        **Reader(data).read(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fonts", metavar="FONT", nargs="+", help="extracted font file(s); JSON to stdout")
    args = parser.parse_args()
    if len(args.fonts) > MAX_INPUTS:
        parser.error(f"at most {MAX_INPUTS} fonts per invocation")
    fonts = []
    for path in sorted(args.fonts):
        try:
            fonts.append(inspect(path))
        except (OSError, FormatError) as error:
            parser.exit(1, f"{parser.prog}: {Path(path).name!r}: {error}\n")
    json.dump({"schema_version": 1, "fonts": fonts}, sys.stdout, sort_keys=True, indent=2)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
