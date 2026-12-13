import hashlib
import importlib.util
import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "inspect-medley-font.py"
SPEC = importlib.util.spec_from_file_location("inspect_medley_font", SCRIPT)
FONT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(FONT)
RELEASE_ROOT = os.environ.get("MEDLEY_CATALOG_RELEASE")
RELEASE_REPORT_SHA256 = "c7305067f2bb893d6aaa6cf435ebbf1441507585ddbd943511047d7f0197229a"


def i32(value):
    return struct.pack(">i", value)


def item(label, tag, data):
    return label + b" " + bytes([tag]) + data + b"\n"


def printed(label, text):
    return item(label, 0, text)


def small(label, value):
    return item(label, 1, struct.pack(">H", value))


def header(maximum=3, version=2, extra=b""):
    lead = (b"Medley font\n" + printed(b"VERSION", b'"%d"' % version) + printed(b"DATE", b'"invented"') +
            printed(b"OTHERFONTPROPS", b"NIL") + small(b"MAXCHARSET", maximum))
    tail = (printed(b"FONTDEVICE", b"DISPLAY") + printed(b"FONTFAMILY", b"FIXTURE") +
            small(b"MAXCHARSET", maximum) + small(b"FONTSIZE", 12) +
            small(b"\\SFAscent" if version == 1 else b"FONTASCENT", 8) +
            item(b"ROTATION", 5, i32(-90)) + extra + printed(b"STOP", b"T") + b"CHARSET LOCATIONS\n")
    return lead, tail, len(lead) + 4 + len(tail)


def direct(number, stored=None):
    # Word-aligned rows: 17 one-bit pixels occupy four bytes, even though
    # three would suffice without alignment. Delimiter-like bytes are raw.
    raster = b"\nCS \x00XYZ"
    nested = printed(b"SYMBOL", b"SYNTHETIC-ONLY") + printed(b"STOP", b"T")
    widths = item(b"WIDTHS", 3, i32(2) + b"\x00\x01\x00\x02")
    leftkern = item(b"LEFTKERN", 6, i32(2) + b"\x00\x00" + small(b"0", 0) + small(b"1", 1))
    return (printed(b"CS", b'"%d"' % number) + item(b"CSINFOPROPS", 8, nested) + widths + leftkern +
            item(b"BITMAP", 2, struct.pack(">HHH", 17, 2, 1) + raster) +
            small(b"CHARSETNO", number if stored is None else stored) +
            item(b"SLUGCHARBITS", 12, i32(9) + b"\xff\x00") + printed(b"STOP", b"T"))


def vector_fixture():
    lead, tail, offset = header()
    local = direct(0)
    indirect = printed(b"CS", b'"1"') + printed(b"ICS", b"(UNRESOLVED 5 (MEDIUM REGULAR REGULAR))")
    index = b"".join(i32(x) for x in (offset + 16, offset + 16 + len(local), -1, 0))
    return lead + i32(offset) + tail + index + local + indirect


def cli(paths):
    return subprocess.run([sys.executable, SCRIPT, *paths], capture_output=True, timeout=20)


class FontReaderTests(unittest.TestCase):
    def test_vector_walks_all_record_kinds_without_exporting_payload(self):
        result = FONT.Reader(vector_fixture()).read()
        self.assertEqual(result["format_version"], 2)
        self.assertEqual(result["font"], {"family": "FIXTURE", "size": 12, "ascent": 8, "rotation": -90})
        self.assertEqual(result["charsets"], {
            "layout": "vector", "slots": 4, "slug": 1, "uninstantiated": 1,
            "direct": [0], "indirect": [1], "bitmaps": 1, "bitmap_raster_bytes": 8,
            "max_bitmap_width": 17, "max_bitmap_height": 2,
        })
        self.assertEqual(result["stored_charsetno_mismatches"], [])
        for private in ("SYNTHETIC-ONLY", "UNRESOLVED", "invented", "XYZ"):
            self.assertNotIn(private, json.dumps(result))

    def test_single_v1_handles_metric_alias_and_distinguishes_remainder_flags(self):
        lead, tail, offset = header(version=1)
        for flag, slugs in ((1, 3), (2, 0)):
            report = FONT.Reader(lead + i32(-offset) + tail + i32(3) + bytes([flag]) + direct(3, 65535)).read()
            self.assertEqual(report["format_version"], 1)
            self.assertEqual(report["font"]["ascent"], 8)
            self.assertEqual(report["charsets"]["layout"], "single")
            self.assertEqual(report["charsets"]["direct"], [3])
            self.assertEqual(report["charsets"]["slug"], slugs)
            self.assertEqual(report["charsets"]["uninstantiated"], 3 - slugs)
            self.assertEqual(report["stored_charsetno_mismatches"], [{"dispatch": 3, "stored": 65535}])

    def test_uniform_negative_markers_are_not_charset_records(self):
        lead, tail, offset = header(maximum=7)
        for marker, slug in ((-1, 8), (-2, 0)):
            report = FONT.Reader(lead + i32(-offset) + tail + i32(marker)).read()
            self.assertEqual(report["charsets"]["layout"], "uniform")
            self.assertEqual(report["charsets"]["slug"], slug)
            self.assertEqual(report["charsets"]["uninstantiated"], 8 - slug)
            self.assertEqual(report["charsets"]["bitmaps"], 0)

    def test_invalid_offsets_tags_geometry_and_limits_fail_closed(self):
        data = vector_fixture()
        lead, _, offset = header()
        bad = (
            (data[:len(lead)] + i32(0) + data[len(lead) + 4:], "pointer is out of bounds"),
            (data[:len(lead)] + i32(offset + 1) + data[len(lead) + 4:], "section boundary"),
            (data[:offset + 4] + i32(offset + 16) + data[offset + 8:], "charset offset"),
            (data[:offset + 8] + i32(-2) + data[offset + 12:], "negative vector entry"),
            (data.replace(b'CS \x00"1"', b'CS \x00"0"'), "charset identifier"),
            (data.replace(b"BITMAP \x02", b"BITMAP \x07"), "unsupported item type 7"),
            (data.replace(b"BITMAP \x02\x00\x11\x00\x02\x00\x01", b"BITMAP \x02\x00\x11\x00\x02\x00\x08"), "one-bit"),
            (data.replace(b"WIDTHS \x03\x00\x00\x00\x02", b"WIDTHS \x03\xff\xff\xff\xff"), "negative word"),
            (data.replace(b'MAXCHARSET \x01\x00\x03', b'MAXCHARSET \x01\x10\x00', 1), "slot limit"),
            (data.replace(b'VERSION \x00"2"', b'VERSION \x00"9"'), "unsupported font format version"),
            (data.replace(b'"invented"', b"x" * 4097), "overlong PRINT"),
        )
        for damaged, match in bad:
            with self.subTest(message=match), self.assertRaisesRegex(FONT.FormatError, match):
                FONT.Reader(damaged).read()
        for length in range(len(data)):
            with self.subTest(length=length), self.assertRaises(FONT.FormatError):
                FONT.Reader(data[:length]).read()

    def test_cli_includes_file_identity_and_rejects_bad_batch(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            regular = root / "synthetic.font"
            data = vector_fixture()
            regular.write_bytes(data)
            result = cli([regular])
            self.assertEqual(result.returncode, 0, result.stderr.decode())
            self.assertNotIn(os.fsencode(root), result.stdout)
            report = json.loads(result.stdout)
            self.assertEqual(report["schema_version"], 1)
            self.assertEqual(report["fonts"][0]["filename"], regular.name)
            self.assertEqual(report["fonts"][0]["bytes"], len(data))
            self.assertEqual(report["fonts"][0]["sha256"], hashlib.sha256(data).hexdigest())
            link = root / "alias.font"
            link.symlink_to(regular)
            fifo = root / "fifo.font"
            os.mkfifo(fifo)
            oversized = root / "large.font"
            with oversized.open("wb") as stream:
                stream.truncate(FONT.MAX_FILE_BYTES + 1)
            for invalid in (link, fifo, oversized):
                with self.subTest(path=invalid):
                    result = cli([regular, invalid])
                    self.assertEqual(result.returncode, 1)
                    self.assertEqual(result.stdout, b"")

    @unittest.skipUnless(RELEASE_ROOT, "set MEDLEY_CATALOG_RELEASE to the pinned extracted tree")
    def test_every_pinned_release_display_font(self):
        root = Path(RELEASE_ROOT) / "medley/fonts/medleydisplayfonts"
        result = cli(sorted(root.glob("*.MEDLEYDISPLAYFONT"), reverse=True))
        self.assertEqual(result.returncode, 0, result.stderr.decode())
        reports = json.loads(result.stdout)["fonts"]
        self.assertEqual(len(reports), 310)
        self.assertEqual(sum(len(r["charsets"]["indirect"]) for r in reports), 4455)
        self.assertEqual(sum(r["charsets"]["bitmaps"] for r in reports), 2050)
        self.assertEqual(hashlib.sha256(result.stdout).hexdigest(), RELEASE_REPORT_SHA256)


if __name__ == "__main__":
    unittest.main()
