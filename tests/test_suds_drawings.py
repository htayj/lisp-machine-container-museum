import os
from pathlib import Path
import runpy
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from cadr_qfasl_stream import evacuated_words

DrawingReader = runpy.run_path(str(ROOT / "scripts/inspect-cadr-suds.py"))["DrawingReader"]


class DrawingTests(unittest.TestCase):
    def test_packed_macro_uses_low_byte_terminator(self):
        # A zero 7-bit field inside a 9-bit macro is not a word terminator.
        reader = DrawingReader([0o130117125124, 0o12000000000, 7])
        self.assertEqual(reader.packed_string(), [0o130117125124, 0o12000000000])
        self.assertEqual(reader.word(), 7)

    def test_truncated_field_names_section_and_word(self):
        with self.assertRaisesRegex(ValueError, "EOF in header at word 1"):
            DrawingReader([0o27]).read()

    @unittest.skipUnless(os.environ.get("MIT_CADR_SYSTEM46_SRC"), "needs pinned System 46 files")
    def test_corpus_boundaries(self):
        source = Path(os.environ["MIT_CADR_SYSTEM46_SRC"])
        files = sorted(source.rglob("*.drw"))
        self.assertEqual(len(files), 324)
        for path in files:
            with self.subTest(path=path):
                reader = DrawingReader(evacuated_words(path.read_bytes()))
                if path.relative_to(source).as_posix() == "cadr/amem0.drw":
                    with self.assertRaisesRegex(ValueError, "EOF in points at word 1024"):
                        reader.read()
                    continue
                drawing = reader.read()
                if path.name == "fig1.drw":
                    self.assertEqual(drawing["title"]["title1"], "PROCESSOR DATA PATHS")
                    self.assertEqual((len(drawing["bodies"]), len(drawing["points"])), (17, 56))
                if path.name == "busses.drw":
                    self.assertEqual(drawing["version_octal"], "25")
                    self.assertEqual(drawing["title"]["title1"], "DETAIL MAP FOR GROUND PLANE")
