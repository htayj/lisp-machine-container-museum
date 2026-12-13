"""Unit validation and opt-in Xvfb test of the startup editor lookup inventory."""

import os
from pathlib import Path
import runpy
import unittest
import uuid

ROOT = Path(__file__).resolve().parents[1]
ORACLE = runpy.run_path(str(ROOT / "scripts/medley-editor-bindings.py"))
# Digest of all sorted binding rows, including command extras and raw TEdit forms;
# this intentionally detects substitutions with unchanged map size.
WITNESS = "f40a1293adcc61a031effaa1d00915f4e1aa1e524a8f3470cfd04a77cabd69a4"
COUNTS = {"sedit-direct": 84, "sedit-meta": 1, "sedit-symbol": 28,
          "sedit-syntax": 26, "tedit-function": 106, "tedit-meta": 1}

HEADER = "schema\t1\tcharcodes\t65535"
TRAILER = "end\t1\tcomplete\t65535"
ROWS = [
    "sedit-direct\t0\tNull\t(CL:NULL CL:NIL)",
    "sedit-symbol\t-\tLEFTPAREN\t(SEDIT::TEST CL:T)",
    "sedit-syntax\t40\t(\t(SEDIT::TEST CL:T)",
    "sedit-meta\t-\thash-count\t2",
    "tedit-function\t8\tBackspace\t((CHARDELETE.BACKWARD) IL:TEST)",
    "tedit-function\t42\t*\t(CL:NIL IL:CUSTOM)",
    "tedit-meta\t-\tnamed-count\t1",
]


def dump(rows, trailer=TRAILER):
    return "\n".join([HEADER, *rows, trailer]) + "\n"


class EditorBindingTests(unittest.TestCase):
    def test_order_independent_but_not_handler_independent(self):
        parse = ORACLE["parse_dump"]
        result = parse(dump(ROWS))
        self.assertEqual(result["counts"]["tedit-function"], 2)
        self.assertEqual(result, parse(dump(reversed(ROWS))))
        report = ORACLE["describe_dump"](dump(ROWS).encode("utf-8"))
        self.assertEqual(report["sha256"], result["sha256"])
        self.assertNotEqual(report["sha256"], report["raw_tsv_sha256"])
        changed = dump(ROWS).replace("IL:CUSTOM", "IL:OTHER")
        self.assertNotEqual(result["sha256"], parse(changed)["sha256"])

    def test_does_not_accept_incomplete_or_ambiguous_export(self):
        parse = ORACLE["parse_dump"]
        cases = [
            dump(ROWS, "not a completion marker"),
            dump(ROWS).replace("hash-count\t2", "hash-count\t3"),
            dump(ROWS).replace("named-count\t1", "named-count\t2"),
            dump(ROWS + [ROWS[0]]),
            dump(ROWS).replace("sedit-syntax\t40", "sedit-syntax\t0"),
            dump(ROWS).replace("tedit-function\t42", "tedit-function\t65536"),
            dump(ROWS).replace("tedit-function\t42", "tedit-function\t08"),
        ]
        for data in cases:
            with self.subTest(data=data), self.assertRaises(ValueError):
                parse(data)

    @unittest.skipUnless(os.environ.get("MEDLEY_EDITOR_BINDINGS_LIVE") == "1",
                         "requires pinned Medley release and private Xvfb harness")
    def test_live_tables_match_entire_startup_witness(self):
        result = ORACLE["probe"](f"editor-test-{uuid.uuid4().hex[:12]}")
        self.assertEqual(result["counts"], COUNTS)
        self.assertEqual(result["sha256"], WITNESS)
        stop = result["stop"]
        self.assertEqual(stop["status"], "stopped")
        # This probe uses bounded forced host teardown; no orderly guest logout
        # or trustworthy save is required or inferred. Check host cleanup only.
        self.assertFalse(any(stop["live_processes"].values()))
        self.assertEqual(stop["private_sysout"]["status"], "absent")
        self.assertEqual(stop["base_sysout_after"]["sha256"],
                         ORACLE["EXPECTED_LAUNCH"]["source_sysout_sha256"])


if __name__ == "__main__":
    unittest.main()
