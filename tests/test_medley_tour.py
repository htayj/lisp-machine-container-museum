import hashlib
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location(
    "medley_tour", Path(__file__).resolve().parents[1] / "scripts" / "medley-tour.py"
)
tour = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(tour)


class TourTests(unittest.TestCase):
    def test_popup_moves_before_down_and_before_release(self):
        events = []
        subject = tour.Tour("med-tour-test", "fake", call=lambda *args: events.append(args),
                            pause=lambda seconds: events.append(("pause", seconds)))
        subject.capture = lambda label: events.append(("capture", label))
        subject.menu((10, 20), 3, "popup", (30, 40))
        self.assertEqual(events, [
            ("mouse", "med-tour-test", 10, 20), ("pause", 0.4),
            ("mouse", "med-tour-test", 10, 20, "--button", 3, "--phase", "down"), ("pause", 0.45),
            ("capture", "popup"),
            ("mouse", "med-tour-test", 30, 40), ("pause", 0.4),
            ("mouse", "med-tour-test", 30, 40, "--button", 3, "--phase", "up"), ("pause", 0.45),
        ])

    def test_bad_menu_capture_prevents_selection(self):
        events = []

        def call(action, *args):
            events.append((action, *args))
            return {"png": "fake.png", "png_sha256": "p", "pixel_sha256": "q", "captured_at": "t",
                    "actions": [], "generation": "fake", "window": {"geometry": tour.GEOMETRY}}

        subject = tour.Tour("med-tour-test", "fake", call=call, pause=lambda _: None)
        with patch.object(tour, "crop_digest", return_value="wrong"):
            with self.assertRaisesRegex(RuntimeError, "visual checkpoint"):
                subject.menu((10, 20), 3, "05-browser-close-menu", (30, 40))
        self.assertEqual([event[0] for event in events], ["mouse", "mouse"] + ["screenshot"] * 3)
        self.assertTrue(all(not item["checkpoint"]["matched"] for item in subject.captures))

    def test_private_document_read_rejects_links_nonregular_and_large_input(self):
        with tempfile.TemporaryDirectory() as name:
            guest = Path(name) / "guest"
            guest.mkdir(mode=0o700)
            leaf = guest / tour.DOC
            leaf.write_bytes(b"fixture")
            self.assertEqual(tour.read_doc(guest), b"fixture")
            os.link(leaf, guest / "other")
            with self.assertRaisesRegex(RuntimeError, "unsafe"):
                tour.read_doc(guest)
            leaf.unlink()
            leaf.symlink_to(guest / "other")
            with self.assertRaises(OSError):
                tour.read_doc(guest)
            leaf.unlink()
            os.mkfifo(leaf)
            with self.assertRaisesRegex(RuntimeError, "unsafe"):
                tour.read_doc(guest)
            leaf.unlink()
            leaf.write_bytes(b"x" * 20_000)
            with self.assertRaisesRegex(RuntimeError, "large"):
                tour.read_doc(guest)

    def test_startup_or_profile_failure_stops_only_new_session(self):
        with tempfile.TemporaryDirectory() as name:
            sessions = Path(name) / "new" / "sessions"
            for failed_start in (False, True):
                session = f"med-tour-test-{int(failed_start)}"
                events = []

                def call(action, arg, *args):
                    self.assertEqual(arg, session)
                    events.append(action)
                    if action == "start":
                        (sessions / session / "current").write_text("fake\n")
                        if failed_start:
                            raise KeyboardInterrupt("SIGTERM")
                        return {"generation": "fake", "launch_plan": {}}
                    if action == "stop":
                        return {"forced_stop": True}
                    raise RuntimeError("no running window")

                with (patch.object(tour, "SESSIONS", sessions),
                      patch.object(tour, "invoke", side_effect=call),
                      patch.object(tour.Tour, "capture", side_effect=RuntimeError("no running window"))):
                    result = tour.run(session)
                    self.assertIn("error", result)
                    self.assertTrue(result["final"]["forced_stop"])
                    self.assertEqual(events, ["start", "stop"])
                    with self.assertRaises(FileExistsError):
                        tour.run(session)
                    self.assertEqual(events, ["start", "stop"])

    def test_private_fixture_never_overwrites_existing_leaves_or_links(self):
        with tempfile.TemporaryDirectory() as name:
            path = Path(name)
            (path / "beta.txt").symlink_to("unrelated")
            with tour.open_private_dir(path) as directory:
                tour.Tour.fixture_file(directory, "alpha.txt")
                with self.assertRaises(FileExistsError):
                    tour.Tour.fixture_file(directory, "alpha.txt")
                with self.assertRaises(FileExistsError):
                    tour.Tour.fixture_file(directory, "beta.txt")
            self.assertEqual((path / "alpha.txt").read_bytes(), tour.FILES["alpha.txt"])
            self.assertFalse((path / "unrelated").exists())

    def test_harness_end_requires_present_save_and_clean_unforced_exit(self):
        record = {"session": "med-tour-test", "generation": "one", "status": "stopped",
                  "termination_reason": "launcher_exited", "forced_stop": False,
                  "state_may_be_incomplete": False, "private_sysout": {"status": "present"},
                  "termination": {"launcher": {"returncode": 0}}, "live_processes": {"launcher": False},
                  "base_sysout_after": {"sha256": tour.PROFILE["source_sysout_sha256"]}}
        tour.verify_logout(record, "med-tour-test", "one")
        for changes in ({"generation": "wrong"}, {"status": "failed"},
                        {"forced_stop": True}, {"state_may_be_incomplete": True},
                        {"private_sysout": {"status": "absent"}}, {"live_processes": {"launcher": True}},
                        {"termination": {"launcher": {"returncode": 1}}},
                        {"base_sysout_after": {"sha256": "different"}}):
            with self.subTest(changes=changes), self.assertRaisesRegex(RuntimeError, "no clean logout"):
                tour.verify_logout({**record, **changes}, "med-tour-test", "one")

    def test_optional_live_tour(self):
        session = os.environ.get("MEDLEY_TOUR_LIVE_SESSION")
        if not session:
            self.skipTest("set MEDLEY_TOUR_LIVE_SESSION to an unused med-tour-* name for the pinned replay")
        result = tour.run(session)
        self.assertEqual(result.get("stage"), "complete", json.dumps(result.get("error")))
        self.assertFalse(result["resume_exercised"])
        self.assertEqual(result["tedit_document"]["bytes"], 1246)
        self.assertEqual(result["driver"], tour.identity(Path(tour.__file__)))
        used = {item["png"][5:-4] for item in result["captures"] if item.get("checkpoint", {}).get("matched")}
        self.assertEqual(used, set(tour.CHECKPOINTS))
        run_dir = tour.SESSIONS / session / result["generation"]
        self.assertEqual(result["actions.jsonl"]["sha256"], hashlib.sha256((run_dir / "actions.jsonl").read_bytes()).hexdigest())
        self.assertEqual([record["arguments"][-1] for record in map(json.loads, (run_dir / "actions.jsonl").read_bytes().splitlines())
                          if record["event"] == "intent"][-1], "(IL:LOGOUT)")


if __name__ == "__main__":
    unittest.main()
