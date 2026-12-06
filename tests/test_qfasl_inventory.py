import runpy
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
inventory = runpy.run_path(str(SCRIPTS / "inventory-cadr-qfasl.py"))
Reader = inventory["Reader"]
QfaslError = inventory["QfaslError"]


def header(opcode, length=0):
    return 0x8000 | (length << 6) | opcode


def read(*units, profile="system46"):
    return Reader([*inventory["MAGIC"], *units], profile).inventory()


class QfaslInventoryTests(unittest.TestCase):
    def test_count_nested_forms_and_skip_instruction_words(self):
        result = read(header(11, 3), 1, 1, 3, header(6, 1), 0, 0,
                      header(22), header(20), header(49), header(3, 1), 0, header(22))
        self.assertEqual(result["operations"], {
            "END-OF-FILE": 1, "EVAL1": 1, "FIXED": 1, "FRAME": 1, "SYMBOL": 1})

    def test_slot_37_requires_later_profile(self):
        units = (header(37, 1), 65, header(22))
        with self.assertRaisesRegex(QfaslError, "unsupported UNUSED"):
            read(*units)
        self.assertEqual(read(*units, profile="system303")["operations"]["CHARACTER"], 1)

    def test_requires_complete_stream_and_known_shapes(self):
        for units in [(header(3, 255), 2, 1), (header(22), 2), (header(51),),
                      (header(4, 1), 1, header(22)), (header(1, 1), 0, header(22)),
                      (header(11, 3), 1, 0, 2)]:
            with self.subTest(units=units), self.assertRaises(QfaslError):
                read(*units)
