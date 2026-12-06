from hashlib import sha256
from pathlib import Path
import runpy
import unittest


ROOT = Path(__file__).resolve().parents[1]
inspect_drawing = runpy.run_path(str(ROOT / "scripts/inspect-genera-drawing-bin.py"))["inspect_drawing"]
CAPTURE = ROOT / "build/genera-computer-use/graphic-format-roundtrip/application-media/work/empty.bin"


def words(*values):
    return b"".join(value.to_bytes(2, "little") for value in values)


def string(text):
    raw = text.encode("ascii")
    return words(0x2000 + len(raw)) + raw + bytes(len(raw) % 2)


def symbol(name, prefix=None):
    if prefix is None:
        return words(0xf016) + string(name)
    return words(0xf017) + string(prefix) + string(name)


def synthetic():
    # Independent fixture with inline strings and a negative translation.
    key = words(0xf017, 0xa002) + string("GRAPHIC-EDITOR") + symbol("INTERNAL", "SI")
    quote = words(0xa002) + symbol("QUOTE")
    return b"".join([
        words(0xf013, 5, 0xf012, 0xa006), symbol("PACKAGE", ""), string("GRAPHIC-EDITOR"),
        key, string("DRAWING-FILE-VERSION"), words(3), key, string("DRAWINGS-IN-FILE"),
        words(0xa001), string("demo"), words(0xf023), symbol("*THE-DRAWINGS*"),
        words(0xa001, 0xf015, 0xf010, 0xa007), symbol("REMAKE-DRAWING"), quote, string("demo"),
        quote, words(0xf029, 0x5001, 1), symbol("LEADER-LIST", ""), words(0xa001, 0, 1),
        symbol("NIL"), symbol("VIEW-TRANSFORM", ""), quote, words(0xa006, 1, 0, 0, 1, 0xfff, 0),
        symbol("SKETCH-P", ""), quote, symbol("T"), words(0xf011),
    ])


class DrawingBinTests(unittest.TestCase):
    def test_supported_profile(self):
        result = inspect_drawing(synthetic())
        self.assertEqual(result, dict(bin_version=5, drawing_file_version=3, drawings=[dict(drawing_name="demo",
                                      entity_count=0, entity_capacity=1, entities=[],
                                      view_transform=[1, 0, 0, 1, -1, 0], sketch_p=True)]))

    def test_all_truncations(self):
        data = synthetic()
        for length in range(len(data)):
            with self.subTest(length=length), self.assertRaises(ValueError):
                inspect_drawing(data[:length])

    def test_rejects_unsupported_records(self):
        data = synthetic()
        for before, after in [
            (words(0xf013, 5), words(0xf013, 4)),
            (words(3, 0xf017), words(2, 0xf017)),
            (symbol("QUOTE"), words(0x1fff)),  # absent table slot
            (symbol("QUOTE"), words(0x1000)),  # list tail in symbol position
            (symbol("QUOTE"), words(0x1008)),  # string in symbol position
            (b"REMAKE-DRAWING", b"REMAKE-ENTITY!"),
            (words(0xf029, 0x5001, 1), words(0xf029, 0x5001, 0xfff)),
            (words(0xa001, 0, 1), words(0xa001, 1, 1)),
            (words(0xa001, 0, 1), words(0xa001, 0, 2)),
            (symbol("NIL"), words(0xf010)),
            (b"VIEW-TRANSFORM", b"VIEW-TRANSFORX"),
            (symbol("T"), symbol("OTHER")),
            (words(0xf011), words(0xf011, 0)),
            (string("demo"), string("other")),  # only the attribute changes
        ]:
            with self.subTest(before=before, after=after), self.assertRaises(ValueError):
                inspect_drawing(data.replace(before, after, 1))

    def test_oversize(self):
        with self.assertRaisesRegex(ValueError, "inspection limit"):
            inspect_drawing(bytes(65537))

    @unittest.skipUnless(CAPTURE.exists(), "requires local Graphic Editor round-trip media")
    def test_captured_empty_drawing(self):
        data = CAPTURE.read_bytes()
        self.assertEqual(sha256(data).hexdigest(),
                         "97bceaf569ce21f73136e03f571901cef98412654512ffd00da8e91b0db051c5")
        self.assertEqual(inspect_drawing(data),
                         dict(bin_version=5, drawing_file_version=3, drawings=[dict(drawing_name="MUSEUM-LINE",
                              entity_count=0, entity_capacity=100, entities=[],
                              view_transform=[1, 0, 0, 1, 0, 0], sketch_p=True)]))

    @unittest.skipUnless(CAPTURE.with_name("pair.bin").exists(), "requires local Graphic Editor pair")
    def test_captured_pair(self):
        data = CAPTURE.with_name("pair.bin").read_bytes()
        self.assertEqual(sha256(data).hexdigest(),
                         "5cec64b76a743028d146f1b8e7bb16bbe79ce418bdba8b0ae78d3464c74431c8")
        first, second = inspect_drawing(data)["drawings"]
        self.assertEqual((first["drawing_name"], first["entity_count"], first["entity_capacity"],
                          first["view_transform"], first["sketch_p"]),
                         ("FIRST", 2, 100, [1, 0, 0, 1, 17, 0], True))
        self.assertEqual(second, dict(drawing_name="SECOND", entity_count=0, entity_capacity=100,
                                      entities=[], view_transform=[1, 0, 0, 1, 0, 0], sketch_p=False))
        outer, last = first["entities"]
        nested, = outer["entities"]
        inner, = nested["entities"]
        for group in (outer, nested):
            self.assertEqual(group["type"], "GROUP-ENTITY")
            self.assertIsNone(group["name"])
            self.assertEqual(group["outline_drawing_options"], {"opaque": True})
            self.assertEqual(group["inside_drawing_options"], {"opaque": True, "gray_level": 0.25})
        for line, expected in [(inner, ("INNER", 4, 9, 37, 58)), (last, ("LAST", -8, 7, 23, -2))]:
            self.assertEqual(line["type"], "LINE-ENTITY")
            self.assertEqual(tuple(line[k] for k in ("name", "x1", "y1", "x2", "y2")), expected)
            self.assertEqual(line["outline_drawing_options"], {"opaque": True})
            self.assertEqual(line["inside_drawing_options"], {"opaque": True})
            self.assertIsNone(line["arrow_parameters"])

    def test_synthetic_line_and_depth_limit(self):
        quote = words(0xa002) + symbol("QUOTE")
        def field(key, value):
            return symbol(key, "") + quote + value
        opaque = words(0xa002) + symbol("OPAQUE", "") + symbol("T")
        common = (field("NAME", symbol("NIL")) + field("OUTLINE-DRAWING-OPTIONS", opaque)
                  + field("INSIDE-DRAWING-OPTIONS", opaque))
        line = (words(0xf015, 0xf010, 0xa012) + symbol("REMAKE-ENTITY")
                + quote + symbol("LINE-ENTITY") + common
                + b"".join(field(key, words(1)) for key in ("X1", "Y1", "X2", "Y2"))
                + field("ARROW-PARAMETERS", symbol("NIL")))
        group = (words(0xf015, 0xf010, 0xa00a) + symbol("REMAKE-ENTITY")
                 + quote + symbol("GROUP-ENTITY") + common + field("ENTITIES", words(0xa001)))
        def with_entity(entity):
            return synthetic().replace(words(0xa001, 0, 1) + symbol("NIL"),
                                       words(0xa001, 1, 1) + entity)
        drawing, = inspect_drawing(with_entity(group + line))["drawings"]
        child, = drawing["entities"][0]["entities"]
        self.assertEqual((child["type"], child["x2"]), ("LINE-ENTITY", 1))
        with self.assertRaisesRegex(ValueError, "group depth"):
            inspect_drawing(with_entity(group * 33 + line))
        with self.assertRaisesRegex(ValueError, "unsupported entity"):
            inspect_drawing(with_entity(line.replace(b"LINE-ENTITY", b"OVAL-ENTITY")))


if __name__ == "__main__":
    unittest.main()
