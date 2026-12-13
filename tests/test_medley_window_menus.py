"""Offline tests for the native-menu witness transport and snapshot gate."""

from pathlib import Path
import runpy
import unittest
from unittest.mock import patch

PROBE = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts/medley-window-menus.py"))
parse = PROBE["parse_dump"]
check = PROBE["check_profile"]

FIXTURE = """schema	medley-menu	1	:START	:AFTER
menu	popup-1	0	NIL	(2 NIL NIL)
item	popup-1	1	First	(ONE :ARROW)
item	popup-1	1.1	Child	(CHILD NIL)
item	popup-1	1.2	Other	(OTHER NIL)
item	popup-1	2	Second	(TWO NIL)
result	popup-1	0	:RETURNED	NIL
end	medley-menu	1	:COMPLETE	1
"""


class MenuWitnessTests(unittest.TestCase):
    def test_ordered_tree_and_canonical_newlines(self):
        expected = parse(FIXTURE)
        self.assertEqual(expected["menus"], {"popup-1": 2})
        self.assertEqual(expected["items"], 4)
        self.assertEqual(expected["popups"], 1)
        self.assertEqual(parse(FIXTURE.replace("\n", "\r\n")), expected)

    def test_reject_missing_or_wrong_phase_and_trace(self):
        for sample in (FIXTURE.replace(":AFTER", ":BEFORE"),
                       FIXTURE[:FIXTURE.index("end\t")],
                       FIXTURE.replace(":COMPLETE\t1", ":COMPLETE\t0"),
                       FIXTURE.replace("result\tpopup-1", "result\tpopup-2"),
                       FIXTURE.splitlines()[0] + "\nend\tmedley-menu\t1\t:COMPLETE\t0\n"):
            with self.subTest(sample=sample), self.assertRaises(ValueError):
                parse(sample)

    def test_reject_illegal_tree(self):
        for sample in (FIXTURE.replace("1.2\tOther", "1.1\tOther"),
                       FIXTURE.replace("1.1\tChild", "1.3\tChild"),
                       FIXTURE.replace("ONE :ARROW", "ONE NIL"),
                       FIXTURE.replace("\nitem\tpopup-1\t1.1\tChild\t(CHILD NIL)\n"
                                       "item\tpopup-1\t1.2\tOther\t(OTHER NIL)", ""),
                       FIXTURE.replace("(2 NIL NIL)", "(3 NIL NIL)")):
            with self.subTest(sample=sample), self.assertRaises(ValueError):
                parse(sample)

    def test_pinned_digest_rejects_shape_consistent_leaf_loss_and_action_change(self):
        expected = parse(FIXTURE)
        without_leaf = FIXTURE.replace("item\tpopup-1\t1.2\tOther\t(OTHER NIL)\n", "")
        changed_action = FIXTURE.replace("(CHILD NIL)", "(OTHER NIL)")
        with patch.dict(check.__globals__["EXPECTED_TREE"], {"after": expected["sha256"]}):
            self.assertEqual(check(FIXTURE, "after"), expected)
            for sample in (without_leaf, changed_action):
                parse(sample)  # Shape checks alone cannot detect these changes.
                with self.assertRaisesRegex(ValueError, "differs from pinned witness"):
                    check(sample, "after")

    def test_supplement_routes_require_order_and_match_mode(self):
        sample = FIXTURE.replace(":AFTER", ":SUPPLEMENT").replace(
            "end\tmedley-menu", "route\twitness\t1\t:GRAPH-COPY\t(T 2)\n"
            "route\twitness\t2\t:GRAPH-COPY\t(T 0)\nend\tmedley-menu")
        expected = parse(sample, "supplement")
        self.assertEqual(expected["routes"], [[":GRAPH-COPY", "(T 2)"], [":GRAPH-COPY", "(T 0)"]])
        with self.assertRaisesRegex(ValueError, "invalid supplement route"):
            parse(sample.replace("witness\t2", "witness\t3"), "supplement")
        with patch.dict(check.__globals__["EXPECTED_TREE"], {"supplement-chords": expected["sha256"]}):
            self.assertEqual(check(sample, "supplement-chords"), expected)
            with self.assertRaisesRegex(ValueError, "differs from pinned witness"):
                check(sample, "supplement-base")
            with self.assertRaisesRegex(ValueError, "differs from pinned witness"):
                check(sample.replace("(T 2)", "(T 0)"), "supplement-chords")


if __name__ == "__main__":
    unittest.main()
