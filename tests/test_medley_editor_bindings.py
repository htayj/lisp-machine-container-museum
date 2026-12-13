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
REPLAY_WITNESS = "5f6782ce49ed8016e4e6b5c502887e272e4f1d7eb02c82b34af9367ae61a43fa"
MENU_WITNESS = "87dc66209707f93bff6d1fe61688cbca3dcc3c7ee8c48dd35d916ebab958e724"
MENU_COUNTS = {"sedit-help": 33, "sedit-attached": 20, "tedit-title": 20, "tedit-buttons": 12,
               "tedit-expanded": 33, "tedit-character": 31, "tedit-paragraph": 31,
               "tedit-page": 124}
PROMPT_DURING = '(NIL NIL T T QUIET T "prompt body" T)'
PROMPT_WITH_TTY = ' T NIL NIL NIL T "prompt body" T)'
PROMPT_CODES = {"default-tab": "(116 97 98 98 101 100 9)",
                "default-escape": "(97 108 112 104 97 27)",
                "default-ctrl-x": "(98 101 116 97)",
                "custom-semicolon": "(115 97 119 59)"}
LIVE = unittest.skipUnless(os.environ.get("MEDLEY_EDITOR_BINDINGS_LIVE") == "1",
                           "requires pinned Medley release and private Xvfb harness")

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

    def test_replay_validator_detects_wrong_branch_and_missing_default(self):
        sample = ("tedit\t8\thandled\ntedit-unbound\t65536\t65535\n"
                  "direct\t1\t1\nsyntax\t2\tSEPRCHAR\n"
                  "shadow\t65536\t40\ndefault\t65536\t40\n"
                  "default\t65538\t40\nqueued\t65540\tEXTERNAL\nsyntax\t65541\tLEFTPAREN\n"
                  "sedit-defaults\t65536\t65534\nend\t65536\tcomplete\n").encode()
        parse = ORACLE["describe_replay"]
        self.assertEqual(parse(sample)["routes"]["syntax"], {2: "SEPRCHAR"})
        for old, new in ((b"default\t65538", b"syntax\t65538"),
                         (b"\t65534", b"\t65533"),
                         (b"syntax\t2\t", b"syntax\t1\t")):
            with self.subTest(old=old), self.assertRaises(ValueError):
                parse(sample.replace(old, new))

    def test_menu_validator_requires_parent_and_unique_paths(self):
        sample = "".join(f"{family}\t1\t(:SYNTHETIC)\n" for family in MENU_COUNTS)
        sample += "tedit-title\t1.1\t(:CHILD)\nend\t0\t(:COMPLETE)\n"
        parse = ORACLE["describe_menus"]
        self.assertEqual(parse(sample.encode())["counts"]["tedit-title"], 2)
        for index in ("2.1", "1"):
            with self.subTest(index=index), self.assertRaises(ValueError):
                parse(sample.replace("1.1", index).encode())

    def live_fixture(self, probe_name):
        result = ORACLE[probe_name](f"editor-test-{uuid.uuid4().hex[:12]}")
        stop = result["stop"]
        self.assertEqual(stop["status"], "stopped")
        # This probe uses bounded forced host teardown; no orderly guest logout
        # or trustworthy save is required or inferred. Check host cleanup only.
        self.assertFalse(any(stop["live_processes"].values()))
        self.assertEqual(stop["private_sysout"]["status"], "absent")
        self.assertEqual(stop["base_sysout_after"]["sha256"],
                         ORACLE["EXPECTED_LAUNCH"]["source_sysout_sha256"])
        return result

    @LIVE
    def test_live_tables_match_entire_startup_witness(self):
        result = self.live_fixture("probe")
        self.assertEqual(result["counts"], COUNTS)
        self.assertEqual(result["sha256"], WITNESS)

    @LIVE
    def test_live_prompt_keys_tty_restoration_and_dirty_finish(self):
        records = self.live_fixture("probe_prompts")["records"]
        self.assertEqual(records["fixture-ready"], "(NIL" + PROMPT_WITH_TTY)
        for case, codes in PROMPT_CODES.items():
            with self.subTest(case=case):
                self.assertEqual(records[f"{case}-during"], PROMPT_DURING)
                self.assertEqual(records[f"{case}-after"], f"({codes}" + PROMPT_WITH_TTY)
        for choice in ("right", "left"):
            self.assertEqual(records[f"quit-{choice}-waiting"], "(NIL" + PROMPT_WITH_TTY)
        self.assertEqual(records["quit-right-after"], r"(DON\'T" + PROMPT_WITH_TTY)
        self.assertEqual(records["quit-left-after"], '(T NIL NIL NIL NIL T "prompt body" NIL)')

    @LIVE
    def test_live_sedit_rejected_abort_then_undo_and_completion(self):
        result = self.live_fixture("probe_abort")
        self.assertEqual(result["records"], {
            "sedit-confirm-1-before": "(:WAITING (17 41 23) T T)",
            "sedit-confirm-1-after": "(NIL (17 41 23) T T)",
            "sedit-confirm-2-before": "(:WAITING (17 41 23) T T)",
            "sedit-confirm-2-after": "(T (17 41 23) T T)",
        })
        self.assertEqual(result["completion"], "(:ABORT (17 23) NIL NIL)")

    @LIVE
    def test_live_controlled_dispatch_over_full_domain(self):
        result = self.live_fixture("probe_replay")
        self.assertEqual(result["sha256"], REPLAY_WITNESS)
        self.assertEqual({family: len(codes) for family, codes in result["routes"].items()},
                         {"direct": 84, "syntax": 26, "tedit": 106})
        self.assertEqual(result["unbound"], {"sedit-defaults": 65426, "tedit-unbound": 65430})

    @LIVE
    def test_live_menu_records_and_subobjects(self):
        result = self.live_fixture("probe_menus")
        self.assertEqual(result["counts"], MENU_COUNTS)
        self.assertEqual(result["sha256"], MENU_WITNESS)
        self.assertEqual(result["button_codes"], [578, 610])


if __name__ == "__main__":
    unittest.main()
