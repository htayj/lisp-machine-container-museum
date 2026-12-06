#!/usr/bin/env python3
"""Read evacuated ITS SUDS drawing files (MD format, octal versions 25 and 27)."""

import argparse
import json
from pathlib import Path
import sys

from cadr_qfasl_stream import QfaslError, evacuated_words


END_LIST = 0o400000
HALF_MASK = 0o777777


class DrawingReader:
    def __init__(self, words):
        self.words = words
        self.position = 0
        self.section = "header"

    def peek(self):
        if self.position >= len(self.words):
            raise ValueError(f"unexpected EOF in {self.section} at word {self.position}")
        return self.words[self.position]

    def word(self):
        value = self.peek()
        self.position += 1
        return value

    def fields(self, count):
        return [self.word() for _ in range(count)]

    def sequence(self, end, read_item):
        values = []
        while self.peek() != end:
            values.append(read_item())
        self.word()
        return values

    def packed_string(self):
        # RSTR also carries four 9-bit macro keys per word. Its end test is
        # on the low eight bits of the entire word, not the first zero char.
        words = [self.word()]
        while words[-1] & 0xff:
            words.append(self.word())
        return words

    def text(self):
        chars = (word >> shift & 127 for word in self.packed_string()
                 for shift in (29, 22, 15, 8, 1))
        return "".join(map(chr, chars)).rstrip("\0")

    def property(self):
        return dict(value=self.text(), name=self.text(), style=self.word(),
                    position=self.word(), offset=self.word())

    def local_type(self):
        return dict(name=self.text(), package=self.text() if self.version >= 0o27 else None,
                    flags=self.word(), location_offset=self.word(), text_offset=self.word(),
                    pins=self.sequence(END_LIST, lambda: self.fields(3)),
                    drawing=self.sequence(END_LIST, self.word),
                    properties=self.sequence(0, self.property))

    def body(self):
        position, orientation = self.fields(2)
        location = self.fields(3) if orientation & END_LIST else None
        flags_and_id = self.word()
        return dict(position=position, orientation=orientation & 7, location=location,
                    flags=flags_and_id >> 18, id=flags_and_id & HALF_MASK,
                    type=self.text(), properties=self.sequence(0, self.property))

    def point(self):
        position, identity = self.fields(2)
        neighbors = self.fields(4)  # Down, up, left, right.
        flags_and_pin, text_size = self.fields(2)
        label = dict(size=text_size, offset=self.word(), text=self.text()) if text_size else None
        flags = flags_and_pin >> 18
        return dict(position=position, id=identity, neighbors=neighbors, flags=flags,
                    pin=flags_and_pin & HALF_MASK, label=label,
                    connector=self.fields(2) if flags & 0o1000 else None)

    def read(self):
        self.version = self.word()
        if self.version not in (0o25, 0o27):
            raise ValueError(f"unsupported drawing version {self.version:o} (octal)")
        result = dict(version_octal=format(self.version, "o"), nomenclature=self.text(),
                      board=self.text() if self.version >= 0o26 else None)
        sections = [
            ("used_types", 0, self.text),
            ("libraries", 0, lambda: self.fields(3)),
            ("local_types", 0, self.local_type),
            ("macros", 0, lambda: dict(name=self.text(), key_words=self.packed_string())),
            ("bodies", END_LIST, self.body),
            ("points", END_LIST, self.point),
            ("sets", END_LIST, lambda: dict(center=self.word(), bodies=self.sequence(0, self.word),
                                           points=self.sequence(0, self.word))),
        ]
        for self.section, terminator, read_item in sections:
            result[self.section] = self.sequence(terminator, read_item)

        self.section = "drawing title"
        title = {key: self.text() for key in ("author", "title1", "title2")}
        title["card_location"] = self.word()
        for key in ("revision", "module", "variable", "prefix", "project", "page",
                    "of", "drawing_code", "site1", "site2"):
            title[key] = self.text()
        if self.version >= 0o26:
            title["next_higher"] = self.text()
            signatures = []
            for _ in range(3):
                first = self.word()
                signatures.append([first, *self.fields(2)] if first else [])
            title["signatures"] = signatures
        result["title"] = title
        tail = self.words[self.position:]
        if any(tail) or len(tail) < 16:
            raise ValueError(f"unexpected drawing trailer at word {self.position}")
        result["trailing_zero_words"] = len(tail)
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drawing", type=Path)
    parser.add_argument("--details", action="store_true", help="include record contents in JSON")
    args = parser.parse_args()
    try:
        drawing = DrawingReader(evacuated_words(args.drawing.read_bytes())).read()
    except (OSError, QfaslError, ValueError) as exc:
        parser.exit(1, f"{args.drawing}: {exc}\n")
    if not args.details:
        drawing = {key: len(value) if isinstance(value, list) else value
                   for key, value in drawing.items()}
    json.dump(drawing, sys.stdout, indent=2)
    print()


if __name__ == "__main__":
    main()
