"""Offline validation and optional replay of a disposable Medley guest export."""

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "medley-bindings.py"
spec = importlib.util.spec_from_file_location("medley_bindings", SCRIPT)
bindings = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bindings)


def structural_fixture():
    """Synthetic envelope for parser tests, not evidence of actual guest data."""
    lines = ["MEDLEY-EXEC-BINDINGS 1", 'PROFILE "XCL-USER" "XCL"', "FLAGS (T NIL)",
             "RESTORE (516 530)", "MODIFIERS 256", "INTERRUPTS NIL", "WINDOW (NIL)",
             "MENU (IL:TEST)", "COMMAND-TABLES 1", 'COMMANDS ("TEST")']
    lines.extend(f"KEY {i} NIL (IGNORE . IGNORE) (IGNORE . IGNORE)" for i in range(112))
    lines.append("ENDKEY 112")
    for c in range(256):
        upper = c - 32 if 97 <= c <= 122 else c
        digit = str(c - 48) if 48 <= c <= 57 else "NIL"
        lines.append(f"EDIT {c} {upper} {digit}")
    lines.extend(["SYNTAX 0 127 (IL:NONE IL:OTHER)", "SYNTAX 128 65535 (IL:NONE IL:OTHER)",
                  "CODE DO.EDIT.COMMAND", "frame name: IL:DO.EDIT.COMMAND", "----",
                  "CODE TTYIN1", "frame name: IL:TTYIN1", "----", "END MEDLEY-EXEC-BINDINGS"])
    return "\n".join(lines) + "\n"


class ParserTest(unittest.TestCase):
    def setUp(self):
        self.fixture = structural_fixture()

    def parse(self, text):
        with patch.object(bindings, "edit_selector", return_value=["synthetic"]), \
                patch.object(bindings, "plain_selector", return_value={}):
            return bindings.parse_export(text)

    def test_nonexecuting_envelope_check(self):
        result = self.parse(self.fixture)
        self.assertEqual(len(result["guest_key_actions"]), 112)
        self.assertEqual(result["syntax_runs"][-1][:2], [128, 65535])
        self.assertEqual(result["commands"], ['("TEST")'])

    def test_fail_closed_on_partial_or_placeholder(self):
        first_key = self.fixture.index("KEY 1 ")
        edit_rows = self.fixture.index("EDIT 0 ")
        variants = {
            "premature ENDKEY": self.fixture[:first_key] + "ENDKEY 1\n" + self.fixture[edit_rows:],
            "false ENDKEY count": self.fixture.replace("ENDKEY 112", "ENDKEY 999"),
            "duplicate key": self.fixture.replace("KEY 5 ", "KEY 4 "),
            "bogus transition": self.fixture.replace("KEY 6 NIL (IGNORE . IGNORE) (IGNORE . IGNORE)",
                                                     "KEY 6 filler"),
            "wrong profile": self.fixture.replace('"XCL-USER"', '"IL"'),
            "flags placeholder": self.fixture.replace("FLAGS (T NIL)", "FLAGS bogus"),
            "name placeholder": self.fixture.replace('COMMANDS ("TEST")', "COMMANDS bogus"),
            "invalid syntax tuple": self.fixture.replace("(IL:NONE IL:OTHER)", "(dummy)"),
            "missing syntax row": self.fixture.replace("SYNTAX 0 127 (IL:NONE IL:OTHER)\n", ""),
            "overlap": self.fixture.replace("SYNTAX 128", "SYNTAX 127"),
            "partial last run": self.fixture.replace("65535", "65534"),
            "reordered edit": self.fixture.replace("EDIT 42 42", "EDIT 41 42"),
            "shifted normalization": self.fixture.replace("EDIT 97 65", "EDIT 97 97"),
            "incomplete": self.fixture.removesuffix("END MEDLEY-EXEC-BINDINGS\n"),
        }
        for defect, candidate in variants.items():
            with self.subTest(defect=defect), self.assertRaises(ValueError):
                self.parse(candidate)


class SelectorTest(unittest.TestCase):
    SLICE = """frame name: IL:DO.EDIT.COMMAND
----
 195: 100 COPY
 196: 108 13 SIC       13
 198: 240 EQ
 199: 178 41 FJUMPX-> 1620
 201: 191 POP
1620: 191 POP
"""

    def test_conditional_and_default(self):
        walk = bindings.selector(self.SLICE, "DO.EDIT.COMMAND", 195, bindings.EDIT_BODIES,
                                 r"IVAR\s+IL:CHAR")
        self.assertEqual(walk(13), "return-or-restore")
        self.assertEqual(walk(14), "default")

    def test_missing_instructions_or_unexpected_branch(self):
        for damaged in (self.SLICE.replace(" 198: 240 EQ\n", ""),
                        self.SLICE.replace("-> 1620", "-> 195"),
                        self.SLICE.removesuffix("1620: 191 POP\n"),
                        self.SLICE.replace("COPY", "FN1")):
            with self.subTest(damaged=damaged), self.assertRaises(ValueError):
                bindings.selector(damaged, "DO.EDIT.COMMAND", 195, bindings.EDIT_BODIES,
                                  r"IVAR\s+IL:CHAR")(14)

    def test_source_expectation_is_independent_of_branch_table(self):
        damaged = self.SLICE.replace("SIC       13", "SIC       14")
        with self.assertRaisesRegex(ValueError, "edit code 13"):
            bindings.edit_selector(damaged, [(13, 13, None)])


class SequencesTest(unittest.TestCase):
    def test_plan_has_ordered_queue_and_record(self):
        plan = bindings.sequence_plan()
        self.assertEqual([case["case"] for case in plan], list(bindings.SEQUENCES))
        for index, case in enumerate(plan):
            name = case["case"]
            codes, _ = bindings.SEQUENCES[name]
            self.assertLessEqual(len(codes), 32)
            self.assertIn(r"#'il::|\\PUTSYSBUF|", case["queue"])
            self.assertIn("'(" + " ".join(map(str, codes)) + ")", case["queue"])
            self.assertIn(":if-exists :error" if index == 0 else ":if-exists :append", case["record"])
            self.assertIn(f'"{name} ~s~%" *', case["record"])

    def test_check_sequences_rejects_truncation_reordering_and_wrong_values(self):
        valid = [f"{name} {value}" for name, (_, value) in bindings.SEQUENCES.items()]
        bindings.check_sequences("\n".join(valid) + "\n")
        for damaged in (valid[:-1], valid + [valid[0]], list(reversed(valid)),
                        [valid[0].replace('"abcXd"', '"abcdX"')] + valid[1:]):
            with self.subTest(damaged=damaged), self.assertRaises(ValueError):
                bindings.check_sequences("\n".join(damaged) + "\n")

    @unittest.skipUnless(os.environ.get("MEDLEY_EXEC_SEQUENCES_EXPORT"), "needs private sequence export")
    def test_live_sequences(self):
        path = Path(os.environ["MEDLEY_EXEC_SEQUENCES_EXPORT"])
        checked = subprocess.run([sys.executable, str(SCRIPT), "check-sequences", str(path)],
                                 check=True, capture_output=True, text=True)
        self.assertEqual(checked.stdout, f"{len(bindings.SEQUENCES)} logical sequences matched\n")


@unittest.skipUnless(os.environ.get("MEDLEY_EXEC_BINDINGS_EXPORT"), "needs private guest export")
class LiveExportTest(unittest.TestCase):
    def test_pinned_export(self):
        path = Path(os.environ["MEDLEY_EXEC_BINDINGS_EXPORT"])
        checked = subprocess.run([sys.executable, str(SCRIPT), "check", str(path)],
                                 check=True, capture_output=True)
        self.assertEqual(hashlib.sha256(checked.stdout).hexdigest(), bindings.REFERENCE_SHA256)
        data = json.loads(checked.stdout)
        self.assertEqual(len(data["edit"]), 256)
        self.assertEqual(data["edit"][ord("s")], "search-target")
        self.assertEqual(data["edit"][ord("5")], "numeric-prefix")
        self.assertEqual(data["edit"][ord("?")], "beep")
        self.assertEqual(data["plain_special"][str(ord("?"))], "question")
        self.assertEqual(data["syntax_runs"][-1][1], 65535)


if __name__ == "__main__":
    unittest.main()
