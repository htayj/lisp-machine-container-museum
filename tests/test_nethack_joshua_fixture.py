from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest


REPOSITORY = Path(__file__).resolve().parents[1]
GENERATOR_PATH = REPOSITORY / "scripts" / "generate-nethack-joshua-fixture.py"
SPEC = importlib.util.spec_from_file_location(
    "generate_nethack_joshua_fixture", GENERATOR_PATH
)
assert SPEC and SPEC.loader
GENERATOR = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = GENERATOR
SPEC.loader.exec_module(GENERATOR)


def _synthetic_dragon_jsonl() -> str:
    records = [
        {
            "record": "cluster",
            "id": "nethack-5",
            "version": 532,
            "last_commit": "01a25c64-da82-7235-af7f-2a52e975f3a1",
        },
        {
            "record": "entity",
            "qid": "nethack-5#attack-cold",
            "slug": "attack-cold",
            "canonical_name": "Cold Attack",
            "type": "attack-type",
            "summary": "Frost attack.",
        },
        {
            "record": "entity",
            "qid": "nethack-5#attack-fire",
            "slug": "attack-fire",
            "canonical_name": "Fire Attack",
            "type": "attack-type",
            "summary": "Flame attack.",
        },
        {
            "record": "entity",
            "qid": "nethack-5#class-dragon",
            "slug": "class-dragon",
            "canonical_name": "Dragon Class",
            "type": "monster-class",
            "summary": "Winged dragon class.",
        },
        {
            "record": "entity",
            "qid": "nethack-5#cold-resistance",
            "slug": "cold-resistance",
            "canonical_name": "Cold Resistance",
            "type": "intrinsic",
            "summary": "Immunity to cold.",
        },
        {
            "record": "entity",
            "qid": "nethack-5#fire-resistance",
            "slug": "fire-resistance",
            "canonical_name": "Fire Resistance",
            "type": "intrinsic",
            "summary": "Immunity to fire.",
        },
        {
            "record": "entity",
            "qid": "nethack-5#mat-dragon-hide",
            "slug": "mat-dragon-hide",
            "canonical_name": "Dragon Hide (Material)",
            "type": "material",
            "summary": "Dragon hide material.",
        },
        {
            "record": "entity",
            "qid": "nethack-5#red-dragon",
            "slug": "red-dragon",
            "canonical_name": "Red Dragon",
            "type": "monster",
            "summary": "Fire-breathing dragon.",
        },
        {
            "record": "entity",
            "qid": "nethack-5#red-dragon-scale-mail",
            "slug": "red-dragon-scale-mail",
            "canonical_name": "Red Dragon Scale Mail",
            "type": "item",
            "summary": "Armor granting fire resistance.",
        },
        {
            "record": "entity",
            "qid": "nethack-5#red-dragon-scales",
            "slug": "red-dragon-scales",
            "canonical_name": "Red Dragon Scales",
            "type": "item",
            "summary": "Scales granting fire resistance.",
        },
        {
            "record": "entity",
            "qid": "nethack-5#reflection",
            "slug": "reflection",
            "canonical_name": "Reflection",
            "type": "intrinsic",
            "summary": "Reflects rays and breath.",
        },
        {
            "record": "entity",
            "qid": "nethack-5#silver-dragon",
            "slug": "silver-dragon",
            "canonical_name": "Silver Dragon",
            "type": "monster",
            "summary": "Cold-breathing dragon.",
        },
        {
            "record": "entity",
            "qid": "nethack-5#silver-dragon-scales",
            "slug": "silver-dragon-scales",
            "canonical_name": "Silver Dragon Scales",
            "type": "item",
            "summary": "Scales granting reflection.",
        },
        {
            "record": "entity",
            "qid": "nethack-5#slot-suit",
            "slug": "slot-suit",
            "canonical_name": "Body Armor (Suit) Equipment Slot",
            "type": "equipment-slot",
            "summary": "Body armor slot.",
        },
        {
            "record": "entity",
            "qid": "nethack-5#acid-blob",
            "slug": "acid-blob",
            "canonical_name": "Acid Blob",
            "type": "monster",
            "summary": "Out-of-subgraph distractor entity.",
        },
    ]

    edges = [
        ("fire-resistance", "blocks-attack", "attack-fire"),
        ("cold-resistance", "blocks-attack", "attack-cold"),
        ("reflection", "blocks-attack", "attack-fire"),
        ("reflection", "blocks-attack", "attack-cold"),
        ("red-dragon", "supertype", "class-dragon"),
        ("red-dragon", "deals-attack", "attack-fire"),
        ("red-dragon", "resistant-to", "fire-resistance"),
        ("red-dragon", "conveys-intrinsic", "fire-resistance"),
        ("silver-dragon", "supertype", "class-dragon"),
        ("silver-dragon", "deals-attack", "attack-cold"),
        ("silver-dragon", "resistant-to", "cold-resistance"),
        ("red-dragon-scale-mail", "made-of", "mat-dragon-hide"),
        ("red-dragon-scale-mail", "grants-intrinsic", "fire-resistance"),
        ("silver-dragon-scales", "made-of", "mat-dragon-hide"),
        ("silver-dragon-scales", "grants-intrinsic", "reflection"),
        ("red-dragon-scales", "made-of", "mat-dragon-hide"),
        ("red-dragon-scales", "grants-intrinsic", "fire-resistance"),
        ("slot-suit", "occupied-by", "red-dragon-scale-mail"),
        ("slot-suit", "occupied-by", "red-dragon-scales"),
        ("slot-suit", "occupied-by", "silver-dragon-scales"),
        ("red-dragon-scale-mail", "equips-in-slot", "slot-suit"),
        ("red-dragon-scales", "equips-in-slot", "slot-suit"),
        ("silver-dragon-scales", "equips-in-slot", "slot-suit"),
        # Out-of-subgraph edge and retracted edge must be excluded:
        ("acid-blob", "deals-attack", "attack-fire"),
    ]
    for subj, pred, obj in edges:
        records.append(
            {
                "record": "fact",
                "subject": f"nethack-5#{subj}",
                "predicate": pred,
                "object": {"entity": f"nethack-5#{obj}"},
                "source_ref": "test:nethack-5",
            }
        )
    records.append(
        {
            "record": "fact",
            "subject": "nethack-5#red-dragon-scales",
            "predicate": "grants-intrinsic",
            "object": {"entity": "nethack-5#cold-resistance"},
            "retracted_at": "2026-12-09T00:00:00Z",
            "source_ref": "test:retracted",
        }
    )
    return "\n".join(json.dumps(r) for r in records) + "\n"


class NetHackJoshuaFixtureTests(unittest.TestCase):
    def test_synthetic_induced_subgraph_and_reference_oracle(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            graph_path = Path(tmp) / "graph.jsonl"
            graph_path.write_text(_synthetic_dragon_jsonl(), encoding="utf-8")

            subgraph = GENERATOR.load_induced_subgraph(graph_path)
            self.assertEqual(len(subgraph.entities), 13)
            self.assertEqual(len(subgraph.facts), 23)

            oracle = GENERATOR.evaluate_reference_oracle(subgraph)
            self.assertEqual(oracle["premise_count"], 36)
            self.assertEqual(
                oracle["armor_blocks_attack"],
                [
                    ("red-dragon-scale-mail", "attack-fire"),
                    ("red-dragon-scales", "attack-fire"),
                    ("silver-dragon-scales", "attack-cold"),
                    ("silver-dragon-scales", "attack-fire"),
                ],
            )
            self.assertEqual(
                oracle["counters_red_dragon"],
                [
                    "red-dragon-scale-mail",
                    "red-dragon-scales",
                    "silver-dragon-scales",
                ],
            )
            self.assertEqual(
                oracle["counters_silver_dragon"], ["silver-dragon-scales"]
            )
            self.assertEqual(
                oracle["universal_dragon_armor"], ["silver-dragon-scales"]
            )
            self.assertEqual(
                oracle["edible_dragon_self_defense"], [("red-dragon", "attack-fire")]
            )
            for flag in oracle["negative_controls"].values():
                self.assertFalse(flag)
            self.assertEqual(
                oracle["ltms_retraction"][
                    "after_unjustify_reflection_cold_silver_counters"
                ],
                [],
            )
            self.assertEqual(
                oracle["ltms_retraction"][
                    "after_unjustify_reflection_cold_red_counters"
                ],
                [
                    "red-dragon-scale-mail",
                    "red-dragon-scales",
                    "silver-dragon-scales",
                ],
            )

            rendered = GENERATOR.render_joshua_fixture(subgraph)
            self.assertIn("Mode: Joshua; Syntax: Joshua", rendered)
            self.assertIn("ltms:ltms-predicate-model", rendered)
            self.assertIn("(defrule armor-intrinsic-defense (:forward)", rendered)
            self.assertIn("(defrule suit-counters-dragon (:forward)", rendered)
            self.assertIn("(defrule universal-dragon-suit (:backward)", rendered)
            self.assertIn("(defrule edible-dragon-self-defense (:backward)", rendered)
            self.assertIn("(unjustify refl-cold)", rendered)

    def test_tracked_fixture_structure_and_optional_pinned_graph_parity(self) -> None:
        fixture_path = GENERATOR.DEFAULT_OUTPUT_PATH
        self.assertTrue(fixture_path.is_file())
        tracked_text = fixture_path.read_text(encoding="utf-8")
        for marker in (
            "(defpackage nethack-joshua",
            "(define-predicate grants-intrinsic (item intrinsic)",
            "(define-predicate blocks-attack (intrinsic attack)",
            "(define-predicate counters-dragon-breath (armor dragon)",
            "(defun assert-nethack-dragon-graph",
            "(defun justification-tree",
            "(defun explain-silver-dragon-counter",
            "(defun graph-silver-dragon-support",
            "(defun verify-nethack-dragon-inference",
        ):
            self.assertIn(marker, tracked_text)

        if GENERATOR.DEFAULT_GRAPH_PATH.is_file():
            subgraph = GENERATOR.load_induced_subgraph(GENERATOR.DEFAULT_GRAPH_PATH)
            if GENERATOR.DEFAULT_DRAGON_ROWS_PATH.is_file():
                GENERATOR.verify_against_dragon_rows(
                    subgraph, GENERATOR.DEFAULT_DRAGON_ROWS_PATH
                )
            self.assertEqual(GENERATOR.render_joshua_fixture(subgraph), tracked_text)

    def test_optional_local_xl1200_guest_receipt_and_crops(self) -> None:
        session_dir = (
            REPOSITORY
            / "build"
            / "genera-computer-use"
            / "xl-nethack-joshua-20261209"
        )
        provenance_path = session_dir / "provenance.json"
        if not provenance_path.is_file():
            self.skipTest("Private XL1200 session receipt not present in this checkout")

        prov = json.loads(provenance_path.read_text(encoding="utf-8"))
        self.assertEqual(prov["emulator_exit_code"], "0")
        self.assertEqual(
            prov["boot0_post_run"]["sha256"],
            "75b2f2daf0a483092b18cfe73c275899c13338006ebea989cd3b0beb81117758",
        )
        fep_report = (session_dir / "fep-nh-joshua.txt").read_text(encoding="utf-8")
        self.assertIn("(:STATUS :PASS", fep_report)
        self.assertIn("SUIT-COUNTERS-DRAGON", fep_report)
        self.assertIn("ARMOR-INTRINSIC-DEFENSE", fep_report)

        self.assertGreaterEqual(len(prov["crops"]), 1)
        for crop_entry in prov["crops"]:
            crop_meta = crop_entry["crop"]
            crop_file = session_dir / crop_meta["filename"]
            self.assertTrue(crop_file.is_file())
            self.assertEqual(crop_meta["extra_chunks"], [])
            self.assertEqual(
                GENERATOR.sha256_file(crop_file), crop_meta["png_sha256"]
            )


if __name__ == "__main__":
    unittest.main()
