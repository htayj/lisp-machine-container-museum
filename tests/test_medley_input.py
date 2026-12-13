import importlib.util
from pathlib import Path
import unittest


spec = importlib.util.spec_from_file_location(
    "inspect_medley_input",
    Path(__file__).resolve().parents[1] / "scripts/inspect-medley-input.py",
)
input_map = importlib.util.module_from_spec(spec)
spec.loader.exec_module(input_map)


class TestGenericXKeyboard(unittest.TestCase):
    def test_replay_uses_every_column_and_adjacent_alternatives(self):
        rules = [
            (False, 30, 1, "first"),  # takes guest 30 via a second column
            (False, 30, 2, "blocked"),
            (False, 31, 2, "fallback"),
            (False, 32, 2, "skip"),  # skip although another physical key matches
            (True, 30, 3, "shared"),  # reusable guest 30
            (False, 33, 2, "later"),  # non-adjacent symbol can be assigned again
        ]
        rows = [[0, 1], [2, 3], [3, 0], [2, 0], [4, 0]]
        self.assertEqual(input_map.effective_map(rules, 8, rows), {
            8: {"medley_key": 30, "matched": "first"},
            9: {"medley_key": 31, "matched": "fallback"},
            10: {"medley_key": 30, "matched": "shared"},
            11: {"medley_key": 33, "matched": "later"},
        })

    def test_parse_header(self):
        source = """static const int generic_X_keymap[] = {
        0, 14, 0x123, /* numeric symbol, comma in comment */
        #ifdef XK_Scroll_Lock
        1, 14, XK_Scroll_Lock,
        #endif
        -1, -1, -1};"""
        self.assertEqual(list(input_map.rules_for(source, {"Scroll_Lock": 0xff14}.get)), [
            (False, 14, 0x123, "0x123"), (True, 14, 0xff14, "XK_Scroll_Lock"),
        ])

    def test_malformed_header_fails(self):
        with self.assertRaises(ValueError):
            list(input_map.rules_for("int generic_X_keymap[] = {0, 14, -1};", {}.get))


if __name__ == "__main__":
    unittest.main()
