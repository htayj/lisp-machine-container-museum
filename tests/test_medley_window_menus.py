"""Offline transport/snapshot checks and opt-in guest menu conformance."""

import os
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch
from uuid import uuid4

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


    def test_live_phase_cannot_be_replayed_as_constructor_supplement(self):
        data = FIXTURE.replace(":AFTER", ":LIVE").replace(
            "end\tmedley-menu", "route\twitness\t1\t:ORIENTATION-PREF\t(T)\n"
            "route\twitness\t2\t:ORIENTATION-PREF\t(NIL)\nend\tmedley-menu")
        live = parse(data, "live")
        self.assertEqual(live["routes"], [[":ORIENTATION-PREF", "(T)"],
                                         [":ORIENTATION-PREF", "(NIL)"]])
        with patch.dict(check.__globals__["EXPECTED_TREE"], {"live": live["sha256"]}):
            self.assertEqual(check(data, "live"), live)
            with self.assertRaisesRegex(ValueError, "wrong menu dump schema"):
                check(data, "supplement-base")
            with self.assertRaisesRegex(ValueError, "differs from pinned witness"):
                check(data.replace("(NIL)", "(T)"), "live")

    @unittest.skipUnless(os.environ.get("MEDLEY_WINDOW_MENUS_LIVE") == "1",
                         "requires the pinned private Medley Xvfb harness")
    def test_live_modifier_secondary_error(self):
        session = f"med-window-menus-qa-{uuid4().hex[:12]}"
        result = PROBE["probe"](session, "live")
        routes = result["routes"]
        for label, values in {
            ":COPY-HOOK": ["(T NIL T T)", "(T NIL T NIL)", "(T T NIL NIL)"],
            ":ORIENTATION-PREF": ["(T)", "(NIL)"],
            ":SORT-FIRST": ["(:ALPHA)", "(:ALPHA)", "(:BETA)"],
            ":TARGET": ["(:CENTRAL)", "(:CHILD)"],
        }.items():
            with self.subTest(route=label):
                self.assertEqual([value for kind, value in routes if kind == label], values)
        self.assertEqual(result["before"]["sha256"], PROBE["EXPECTED_TREE"]["before"])
        self.assertEqual(result["sha256"], PROBE["EXPECTED_TREE"]["live"])
        self.assertIn("menu-error-debugger", result["captures"])
        self.assertFalse(result["stop"]["forced_stop"])
        self.assertEqual(result["stop"]["private_sysout"]["status"], "present")


if __name__ == "__main__":
    unittest.main()
