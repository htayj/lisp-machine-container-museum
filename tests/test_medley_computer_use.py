"""Host-side Medley harness tests (no release archive or X server required)."""

import importlib.util
import io
import json
import os
from pathlib import Path
import signal
import struct
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/medley-computer-use.py"
SPEC = importlib.util.spec_from_file_location("medley_computer_use", SCRIPT)
medley = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(medley)


class HarnessTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.run_dir = Path(self.directory.name)
        self.window = {"id": 2097153, "title": "Medley", "geometry": {"width": 2, "height": 1}}
        self.state = {"session": "witness", "generation": "000001-0123456789ab", "provenance": {
            "tools": {name: {"path": f"/{name}"} for name in medley.TOOLS}},
            "xvfb_policy": {}, "display": ":197", "sysout": "full", "sysout_evidence": "verified-launch-plan"}

    def test_session_validation_and_owner_only_mode(self):
        with patch.object(medley, "STATE_ROOT", self.run_dir / "root"):
            for value in (".", "a/b", "..", "-x", "/tmp/p", "é"):
                with self.assertRaises(medley.argparse.ArgumentTypeError):
                    with medley.session_lock(value, create=True):
                        self.fail("accepted unsafe name")
            with medley.session_lock("witness-a_1", create=True) as session:
                self.assertEqual(session.stat().st_mode & 0o777, 0o700)
            (medley.STATE_ROOT / "link").symlink_to(session, target_is_directory=True)
            with self.assertRaisesRegex(medley.HarnessError, "symlink"):
                with medley.session_lock("link", create=True):
                    self.fail("accepted symlink")
            session.chmod(0o755)
            with self.assertRaisesRegex(medley.HarnessError, "owner-only"):
                with medley.session_lock(session.name):
                    self.fail("accepted public directory")

    def test_provenance_refuses_changed_artifact_before_launch(self):
        artifact = self.run_dir / "fake.sysout"
        artifact.write_bytes(b"modified")
        with patch.object(medley, "artifact_pins", return_value={"base": (artifact, "0" * 64)}):
            with self.assertRaisesRegex(medley.HarnessError, "digest mismatch"):
                medley.provenance("apps")

    def test_profile_pins_and_cli_default(self):
        parser = medley.parser()
        default = parser.parse_args(["start", "witness"])
        self.assertEqual(default.sysout, "full")
        self.assertIsNone(default.memory_mib)
        self.assertEqual(parser.parse_args(["start", "witness", "--memory-mib", "256"]).memory_mib, "256")
        for extra in (["--resume"], *(["--memory-mib", v] for v in ("64", "0256", "+256", "256.0"))):
            with self.subTest(extra=extra), patch.object(sys, "stderr", io.StringIO()), self.assertRaises(SystemExit):
                parser.parse_args(["start", "witness", *extra])
        for name in ("apps", "lisp"):
            with self.subTest(sysout=name), patch.object(sys, "stderr", io.StringIO()), patch.object(
                    medley, "session_lock", side_effect=AssertionError("opened a session")):
                self.assertEqual(medley.main(["start", "witness", "--sysout", name, "--memory-mib", "256"]), 1)
        for name, greet in (("full", "MEDLEYDIR-INIT.LCOM"), ("lisp", "MEDLEYDIR-INIT.LCOM"),
                            ("apps", "APPS-INIT.LCOM")):
            with self.subTest(name=name):
                self.assertEqual(parser.parse_args(["start", "witness", "--sysout", name]).sysout, name)
                pins = medley.artifact_pins(name)
                self.assertEqual(pins["base_sysout"][0].name, f"{name}.sysout")
                self.assertEqual(pins["greet_file"][0].name, greet)
        self.assertEqual(len({medley.artifact_pins(name)["base_sysout"][1] for name in medley.release.SYSOUTS}), 3)

    def test_memory_profiles_cannot_share_a_session_name(self):
        for prior, request in ((None, 256), (256, None)):
            with self.subTest(prior=prior), patch.object(medley.subprocess, "Popen") as spawn:
                session = self.run_dir / f"fixture-{prior}"
                previous = session / "000001-0123456789ab"
                previous.mkdir(parents=True, mode=0o700)
                (session / "current").write_text(previous.name + "\n")
                original = {"status": "stopped", **({"memory_mib": prior} if prior is not None else {})}
                medley.write_json(previous / "run.json", original)
                before = list(session.iterdir())
                with self.assertRaisesRegex(medley.HarnessError, "different memory profile"):
                    medley.start(session, 1, "full", memory_mib=request)
                spawn.assert_not_called()
                self.assertEqual(list(session.iterdir()), before)
                self.assertEqual((session / "current").read_text(), previous.name + "\n")
                self.assertEqual(medley.read_json(previous / "run.json"), original)

    def test_start_records_request_and_same_profile_still_gets_a_new_generation(self):
        def simulate_supervisor(*args, cwd, **kwargs):
            state_file = cwd / "run.json"
            initial = medley.read_json(state_file)
            self.assertEqual(initial["status"], "starting")
            self.assertEqual(initial["sysout_evidence"], "requested")
            if capacity is None:
                self.assertNotIn("memory_mib", initial)
                self.assertNotIn("memory_evidence", initial)
            else:
                self.assertEqual(initial["memory_mib"], 256)
                self.assertEqual(initial["memory_evidence"], "requested")
            medley.write_json(state_file, {**initial, "status": "running"})

        def read_fake_status(run):
            return {**medley.read_json(run / "run.json"), "live_processes": {}}

        for capacity in (None, 256):
            session = medley.private_dir(self.run_dir / f"fixture-{capacity}", create=True)
            with self.subTest(capacity=capacity), patch.object(medley.subprocess, "Popen",
                                                             side_effect=simulate_supervisor), patch.object(
                                                                 medley, "status", side_effect=read_fake_status):
                first = medley.start(session, 1, "full", memory_mib=capacity)
                previous = session / first["generation"]
                medley.write_json(previous / "run.json", {**first, "status": "stopped"})
                second = medley.start(session, 1, "full", memory_mib=capacity)
                self.assertTrue(second["generation"].startswith("000002-"))
                self.assertFalse((session / second["generation"] / "guest").exists())

    def test_doctor_checks_all_profiles_without_starting_processes(self):
        with patch.object(medley, "measure_artifacts", side_effect=lambda name, _: name), patch.object(
                medley, "measure_tools", return_value={"Xvfb": {}}), patch.object(
                medley.shutil, "which", return_value="/bin/ldd"), patch.object(
                medley.os, "uname", return_value=type("Host", (), {"sysname": "Linux", "machine": "x86_64"})), patch.object(
                medley.subprocess, "Popen", side_effect=AssertionError("doctor started a process")):
            report = medley.doctor()
        self.assertEqual(report["profiles"], {name: name for name in medley.release.SYSOUTS})
        self.assertEqual(report["default_sysout"], "full")

    def test_xvfb_rejects_mit_shm_or_missing_xtest_or_public_access(self):
        for extensions, reject_no_cookie, error in (
            (b"\n    MIT-SHM\n    XTEST\n", True, "MIT-SHM"),
            (b"\n    OTHER\n", True, "XTEST"),
            (b"\n    XTEST\n", False, "without the cookie"),
        ):
            with self.subTest(error=error):
                rd, wr = os.pipe()
                os.write(wr, b"197\n")
                os.close(wr)
                with patch.object(medley, "exited", return_value=False), patch.object(medley, "command",
                      side_effect=[subprocess.CompletedProcess([], 0, extensions),
                                   subprocess.CompletedProcess([], int(reject_no_cookie), b"")]):
                    with self.assertRaisesRegex(medley.HarnessError, error):
                        medley.verify_xvfb(self.run_dir, self.state, object(), rd, 197)

    def test_reject_unowned_xvfb_ready_display(self):
        rd, wr = os.pipe()
        os.write(wr, b"198\n")
        os.close(wr)
        with self.assertRaisesRegex(medley.HarnessError, "selected display"):
            medley.verify_xvfb(self.run_dir, self.state, object(), rd, 197)

    def test_failed_dispatch_preserves_linked_intent_before_xtest(self):
        def xdo(_run, _state, *args):
            events = medley.actions(self.run_dir)
            self.assertEqual([event["event"] for event in events], ["intent"])
            self.assertEqual(events[0]["arguments"], ["key", "bogus"])
            if args[0] == "key":
                raise medley.HarnessError("could not dispatch keysym")

        with patch.object(medley, "xdo", side_effect=xdo):
            with self.assertRaisesRegex(medley.HarnessError, "dispatch keysym"):
                medley.dispatch(self.run_dir, self.state, self.window, "key", ["key", "bogus"])
        intent, outcome = medley.actions(self.run_dir)
        self.assertEqual(outcome["intent_sequence"], intent["sequence"])
        self.assertEqual(outcome["result"], "failed_or_partial")

    def test_warning_from_xdotool_is_not_delivery_even_when_exit_zero(self):
        result = subprocess.CompletedProcess([], 0, b"", b"unknown keysym")
        with patch.object(medley, "command", return_value=result):
            with self.assertRaisesRegex(medley.HarnessError, "unknown keysym"):
                medley.xdo(self.run_dir, self.state, "key", "bogus")

    def drag_plan(self, *options):
        args = medley.parser().parse_args([
            "gesture", "witness", "0", "0", "--key", "Shift_L", "--button", "3",
            "--hold", "0.25", "--point", "1", "0", "--point", "0", "0", *options,
        ])
        return medley.gesture_plan(self.window, args.x, args.y, args.key, args.button, args.point, args.hold,
                                   args.post_release_hold)

    def test_gesture_orders_focus_press_drag_and_independent_releases(self):
        plan = self.drag_plan()
        move0 = ["mousemove", "--window", str(self.window["id"]), "0", "0"]
        move1 = ["mousemove", "--window", str(self.window["id"]), "1", "0"]
        self.assertEqual(plan, [move0, ["keydown", "Shift_L"],
                               ["mousedown", "3", "sleep", "0.25", *move1, *move0],
                               ["mouseup", "3"], ["keyup", "Shift_L"]])
        dispatched = []

        def xdo(_run, _state, *args):
            intent, = medley.actions(self.run_dir)
            self.assertEqual((intent["event"], intent["action"], intent["arguments"]), ("intent", "gesture", plan))
            dispatched.append(list(args))

        with patch.object(medley, "xdo", side_effect=xdo):
            result = medley.dispatch_gesture(self.run_dir, self.state, self.window, plan)
        self.assertEqual(dispatched, [["windowfocus", "--sync", self.window["id"]], *plan])
        intent, outcome = medley.actions(self.run_dir)
        self.assertEqual(result, outcome)
        self.assertEqual((intent["sequence"], outcome["intent_sequence"], outcome["sequence"]), (1, 1, 2))
        self.assertEqual(outcome["result"], "dispatched")
        self.assertEqual(outcome["releases"], [{"arguments": argv, "result": "dispatched"} for argv in plan[-2:]])

    def test_post_release_hold_orders_and_journals_one_gesture(self):
        default = self.drag_plan()
        self.assertEqual(self.drag_plan("--post-release-hold", "0"), default)
        plan = self.drag_plan("--post-release-hold", "0.5")
        self.assertEqual(plan, [*default[:-1], ["sleep", "0.5"], default[-1]])
        issued = []

        def dwell(seconds):
            intent, = medley.actions(self.run_dir)
            self.assertEqual(intent["arguments"], plan)
            self.assertEqual(intent["input_harness"], medley.identity(SCRIPT))
            issued.append(["sleep", str(seconds)])

        with (patch.object(medley, "session_lock"), patch.object(medley, "current_run", return_value=self.run_dir),
              patch.object(medley, "running", return_value={**self.state, "window": self.window}),
              patch.object(medley, "window_details", return_value=self.window), patch.object(sys, "stdout"),
              patch.object(medley, "xdo", side_effect=lambda run, state, *args: issued.append(list(args))),
              patch.object(medley.time, "sleep", side_effect=dwell)):
            self.assertEqual(medley.main([
                "gesture", "witness", "0", "0", "--key", "Shift_L", "--button", "3", "--hold", "0.25",
                "--point", "1", "0", "--point", "0", "0", "--post-release-hold", "0.5",
            ]), 0)
        self.assertEqual(issued, [["windowfocus", "--sync", self.window["id"]], *plan])
        intent, outcome = medley.actions(self.run_dir)
        self.assertEqual(outcome["intent_sequence"], intent["sequence"])
        self.assertEqual(outcome["result"], "dispatched")
        self.assertEqual([r["arguments"] for r in outcome["releases"]], default[-2:])

    def test_post_release_hold_skips_emergency_releases_and_retries(self):
        plan = self.drag_plan("--post-release-hold", "0.25")
        for stage in ("mousedown", "mouseup", "signal-at-up", "keyup"):
            with self.subTest(stage=stage):
                (self.run_dir / "actions.jsonl").unlink(missing_ok=True)
                issued = []

                def xdo(run, state, *args):
                    issued.append(args[0])
                    if stage == "signal-at-up" and args[0] == "mouseup":
                        os.kill(os.getpid(), signal.SIGINT)
                    if stage == args[0] and issued.count(stage) == 1:
                        raise medley.HarnessError("dispatch failed")

                with patch.object(medley, "xdo", side_effect=xdo), patch.object(medley.time, "sleep") as sleep:
                    with self.assertRaises(medley.HarnessError):
                        medley.dispatch_gesture(self.run_dir, self.state, self.window, plan)
                self.assertEqual(sleep.call_count, int(stage == "keyup"))
                retries = [stage] if stage in ("mouseup", "keyup") else []
                self.assertEqual(issued[4:], ["mouseup", "keyup", *retries])
                self.assertEqual(medley.actions(self.run_dir)[-1]["result"], "failed_or_partial")

    def test_post_release_hold_interruption_still_releases_key(self):
        plan = self.drag_plan("--post-release-hold", "0.25")
        original = signal.getsignal(signal.SIGTERM)
        for interrupt, error in ((lambda seconds: os.kill(os.getpid(), signal.SIGTERM), medley.HarnessError),
                                 (OSError("sleep failed"), OSError)):
            with self.subTest(error=error):
                (self.run_dir / "actions.jsonl").unlink(missing_ok=True)
                with patch.object(medley, "xdo") as xdo, patch.object(medley.time, "sleep", side_effect=interrupt):
                    with self.assertRaises(error):
                        medley.dispatch_gesture(self.run_dir, self.state, self.window, plan)
                self.assertIs(signal.getsignal(signal.SIGTERM), original)
                self.assertEqual([call.args[2] for call in xdo.call_args_list[-2:]], ["mouseup", "keyup"])
                _, outcome = medley.actions(self.run_dir)
                self.assertEqual(outcome["result"], "failed_or_partial")
                if error is medley.HarnessError:
                    self.assertEqual(outcome["interrupted_by"], "SIGTERM")

    def test_failed_post_release_hold_still_retries_failed_keyup(self):
        plan = self.drag_plan("--post-release-hold", "0.25")
        issued = []

        def xdo(run, state, *args):
            issued.append(args[0])
            if args[0] == "keyup" and issued.count("keyup") == 1:
                raise medley.HarnessError("ambiguous keyup")

        with patch.object(medley, "xdo", side_effect=xdo), patch.object(medley.time, "sleep", side_effect=OSError):
            with self.assertRaisesRegex(medley.HarnessError, "retry dispatched"):
                medley.dispatch_gesture(self.run_dir, self.state, self.window, plan)
        self.assertEqual(issued[4:], ["mouseup", "keyup", "keyup"])
        _, outcome = medley.actions(self.run_dir)
        self.assertEqual(outcome["result"], "failed_or_partial")
        self.assertEqual([r["result"] for r in outcome["releases"]],
                         ["dispatched", "failed_or_partial", "dispatched"])

    def test_gesture_bounds_and_unmodified_existing_mouse_api(self):
        parser = medley.parser()
        argv = ["gesture", "witness", "0", "0", "--key", "Control_L", "--button", "3"]
        args = parser.parse_args(argv)
        plain = medley.gesture_plan(self.window, args.x, args.y, args.key, args.button, args.point, args.hold)
        self.assertEqual(plain[2], ["mousedown", "3"])
        self.assertEqual(parser.parse_args(["mouse", "witness", "0", "0", "--phase", "down"]).phase, "down")
        for invalid in (["--hold", "nan"], ["--hold", "inf"], ["--hold", "-1"], ["--hold", "2.01"],
                        ["--post-release-hold", "nan"], ["--post-release-hold", "inf"],
                        ["--post-release-hold", "-0.01"], ["--post-release-hold", "0.5001"],
                        ["--key", "Control_L+Shift_L"], ["--key", "Caps_Lock"], ["--button", "6"]):
            with self.subTest(invalid=invalid), patch.object(sys, "stderr"):
                with self.assertRaises(SystemExit):
                    parser.parse_args(argv + invalid)
        for x, y, points, error in ((-1, 0, [], "outside"), (0, 0, [(2, 0)], "outside"),
                                    (0, 0, [(1, 0)] * (medley.MAX_GESTURE_POINTS + 1), "at most")):
            with self.assertRaisesRegex(medley.HarnessError, error):
                medley.gesture_plan(self.window, x, y, "Control_L", 3, points, 0)
        self.assertEqual(medley.actions(self.run_dir), [])

    def test_gesture_attempts_releases_after_ambiguous_press_failures(self):
        plan = self.drag_plan()
        for fail_at, releases in (("windowfocus", []), ("mousemove", []), ("keydown", [plan[-1]]),
                                  ("mousedown", plan[-2:])):
            with self.subTest(fail_at=fail_at):
                (self.run_dir / "actions.jsonl").unlink(missing_ok=True)

                def xdo(_run, _state, *args):
                    if args[0] == fail_at:
                        raise subprocess.TimeoutExpired(args, 5)

                with patch.object(medley, "xdo", side_effect=xdo) as dispatch:
                    with self.assertRaises(subprocess.TimeoutExpired):
                        medley.dispatch_gesture(self.run_dir, self.state, self.window, plan)
                issued = [list(call.args[2:]) for call in dispatch.call_args_list]
                self.assertEqual([argv for argv in issued if argv[0] in {"mouseup", "keyup"}], releases)
                intent, outcome = medley.actions(self.run_dir)
                self.assertEqual(outcome["intent_sequence"], intent["sequence"])
                self.assertEqual(outcome["result"], "failed_or_partial")

    def test_gesture_retries_releases_without_skipping_keyup_and_reports_uncertainty(self):
        plan = self.drag_plan()
        for retry_fails in (False, True):
            with self.subTest(retry_fails=retry_fails):
                (self.run_dir / "actions.jsonl").unlink(missing_ok=True)
                attempted = []

                def xdo(_run, _state, *args):
                    if args[0] == "mousedown":
                        raise KeyboardInterrupt
                    if args[0] in {"mouseup", "keyup"}:
                        attempted.append(args[0])
                    if args[0] == "mouseup" and (attempted.count("mouseup") == 1 or retry_fails):
                        raise medley.HarnessError("could not release button")

                expected_error = "unconfirmed.*stop this session" if retry_fails else "retry dispatched"
                with patch.object(medley, "xdo", side_effect=xdo):
                    with self.assertRaisesRegex(medley.HarnessError, expected_error):
                        medley.dispatch_gesture(self.run_dir, self.state, self.window, plan)
                self.assertEqual(attempted, ["mouseup", "keyup", "mouseup"])
                _, outcome = medley.actions(self.run_dir)
                self.assertEqual(outcome["result"], "failed_or_partial")
                self.assertEqual(outcome["stroke_error"], "KeyboardInterrupt")
                self.assertEqual(outcome["releases"][0]["error"], "could not release button")
                self.assertEqual([attempt["result"] for attempt in outcome["releases"]],
                                 ["failed_or_partial", "dispatched", "failed_or_partial" if retry_fails else "dispatched"])

    def test_gesture_defers_real_signals_through_cleanup_and_restores_handlers(self):
        plan = self.drag_plan()
        for signum, stage, expected in ((signal.SIGTERM, "keydown", ["keyup"]),
                                       (signal.SIGHUP, "mousedown", ["mouseup", "keyup"]),
                                       (signal.SIGINT, "mouseup", ["mouseup", "keyup"])):
            with self.subTest(signal=signum):
                (self.run_dir / "actions.jsonl").unlink(missing_ok=True)
                original = signal.getsignal(signum)

                def xdo(_run, _state, *args):
                    if args[0] == stage:
                        os.kill(os.getpid(), signum)

                with patch.object(medley, "xdo", side_effect=xdo):
                    with self.assertRaisesRegex(medley.HarnessError, f"interrupted by {signum.name}"):
                        medley.dispatch_gesture(self.run_dir, self.state, self.window, plan)
                self.assertIs(signal.getsignal(signum), original)
                intent, outcome = medley.actions(self.run_dir)
                self.assertEqual(outcome["intent_sequence"], intent["sequence"])
                self.assertEqual(outcome["result"], "failed_or_partial")
                self.assertEqual(outcome["interrupted_by"], signum.name)
                self.assertEqual([attempt["arguments"][0] for attempt in outcome["releases"]], expected)
                self.assertTrue(all(attempt["result"] == "dispatched" for attempt in outcome["releases"]))

    def fake_capture(self, width, height, pixels):
        png = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR" + struct.pack(">II", width, height) + b"\0" * 9
        result = [subprocess.CompletedProcess([], 0, payload, b"") for payload in (png, pixels)]
        return patch.object(medley, "command", side_effect=result)

    def test_capture_joins_ordered_actions_to_unique_image(self):
        with patch.object(medley, "xdo"):
            medley.dispatch(self.run_dir, self.state, self.window, "key", ["key", "Return"])
        with self.fake_capture(2, 1, b"\1\2\3\4\5\6") as capture_commands:
            evidence = medley.capture(self.run_dir, self.state, self.window, "arithmetic")
        path = Path(evidence["local_path"])
        self.assertTrue(path.exists())
        self.assertEqual(evidence["png_sha256"], medley.identity(path)["sha256"])
        self.assertEqual(json.loads(path.with_suffix(".json").read_bytes())["actions"][1]["result"], "dispatched")
        self.assertEqual(evidence["window"]["id"], self.window["id"])
        self.assertNotIn("launcher_preflight", evidence)
        self.assertNotIn("memory_mib", evidence)
        self.assertNotIn("memory_evidence", evidence)
        self.assertEqual(capture_commands.call_args_list[0].args[0][-1], "png:-")
        self.assertEqual(capture_commands.call_args_list[1].kwargs["data"], path.read_bytes())

    def test_expanded_capture_joins_memory_profile(self):
        plan = {"memory_mib": 256, "command": ["ldex", "-m", "256"]}
        state = {**self.state, "memory_mib": 256, "memory_evidence": "verified-launch-plan", "launch_plan": plan}
        with self.fake_capture(2, 1, b"\1\2\3\4\5\6"):
            evidence = medley.capture(self.run_dir, state, self.window, "expanded")
        metadata = medley.read_json(Path(evidence["local_path"]).with_suffix(".json"))
        self.assertEqual(metadata["memory_mib"], 256)
        self.assertEqual(metadata["memory_evidence"], "verified-launch-plan")
        self.assertEqual(metadata["launch_plan"], plan)

    def test_capture_failure_leaves_no_destination(self):
        for width, pixels, message in ((3, b"\0" * 9, "dimensions"), (2, b"\0" * 5, "pixel count")):
            with self.subTest(message=message), self.fake_capture(width, 1, pixels):
                with self.assertRaisesRegex(medley.HarnessError, message):
                    medley.capture(self.run_dir, self.state, self.window, "bad")
        self.assertEqual(list((self.run_dir / "captures").iterdir()), [])

    def test_private_sysout_does_not_follow_symlink_or_wait_on_fifo(self):
        self.assertEqual(medley.private_sysout(self.run_dir), {"status": "absent"})
        (self.run_dir / "guest").mkdir()
        path = self.run_dir / "guest/lisp.virtualmem"
        path.symlink_to("/etc/passwd")
        self.assertEqual(medley.private_sysout(self.run_dir)["status"], "unreadable")
        path.unlink()
        os.mkfifo(path)
        self.assertEqual(medley.private_sysout(self.run_dir)["status"], "not_private_regular_file")
        path.unlink()
        path.write_bytes(b"private sysout")
        self.assertEqual(medley.private_sysout(self.run_dir)["sha256"], medley.identity(path)["sha256"])

    def test_termination_records_forced_signal_only_after_ignored_term(self):
        argv = [sys.executable, "-c", "import signal; signal.signal(signal.SIGTERM, signal.SIG_IGN); "
                "print('ready', flush=True); signal.pause()"]
        with subprocess.Popen(argv, stdout=subprocess.PIPE, start_new_session=True) as child:
            try:
                self.assertEqual(child.stdout.readline(), b"ready\n")
                with patch.object(medley.os, "killpg", side_effect=AssertionError("signalled guest group")):
                    result = medley.terminate(child, grace=0.05)
                self.assertEqual(result, {"started": True, "live_at_cleanup": True, "term_sent": True,
                                          "forced_kill": True, "returncode": -signal.SIGKILL})
            finally:
                if child.poll() is None:
                    child.kill()

    def test_stale_supervisor_never_signalled(self):
        real = medley.process_record(os.getpid())
        with patch.object(medley.signal, "pidfd_send_signal") as send:
            self.assertFalse(medley.signal_exact({**real, "start_ticks": real["start_ticks"] + 1}, signal.SIGTERM))
            self.assertFalse(medley.signal_exact({**real, "boot_id": "wrong-boot"}, signal.SIGTERM))
            send.assert_not_called()

    def test_launch_plan_fd_requires_selected_release_and_nonempty_bounded_json(self):
        with tempfile.TemporaryFile() as stream:
            fd = stream.fileno()
            with self.assertRaisesRegex(medley.HarnessError, "bounded execution plan"):
                medley.read_launch_plan(fd)
            os.write(fd, b'{"release":"wrong"}')
            with self.assertRaisesRegex(medley.HarnessError, "wrong release"):
                medley.read_launch_plan(fd)
            os.ftruncate(fd, 0)
            plan = {"release": medley.RELEASE, "libraries": {"libX11.so.6": {"sha256": "example"}}}
            os.pwrite(fd, json.dumps(plan).encode(), 0)
            self.assertEqual(medley.read_launch_plan(fd), plan)

    def test_execution_plan_must_match_measured_inputs_and_identify_libraries(self):
        checksum = "e" * 64
        base = medley.release.DIST / medley.RELEASE
        guest = medley.GUEST_RELEASE
        wrapper = str(self.run_dir / "bwrap")
        for name in medley.release.SYSOUTS:
            pins = medley.artifact_pins(name)
            members = medley.profile_members(name)
            provenance = {"sysout": name, "artifacts": {k: {"sha256": v[1]} for k, v in pins.items()},
                          "tools": {k: {"path": wrapper, "sha256": checksum}
                                    for k in ("bwrap", "launcher", "launcher_fetch_module")}}
            greet = str(guest / members["greet_file"])
            libs = {lib: {"path": f"/lib/{lib}", "sha256": checksum}
                    for lib in (medley.LOADER, "libc.so.6", "libX11.so.6", "libbsd.so.0")}
            before_fd, after_fd, command = medley.launch_command_sections(self.run_dir, ":197", base, members, libs)
            argv = [wrapper, *before_fd, "3", *after_fd, "--", *command]
            plan = {"release": medley.RELEASE, "archive": medley.release.ARCHIVE,
                    "archive_sha256": pins["release_archive"][1], "source_kind": name,
                    "source_sysout": str(pins["base_sysout"][0]), "source_sysout_sha256": pins["base_sysout"][1],
                    "greet_file": str(pins["greet_file"][0]), "greet_sha256": pins["greet_file"][1],
                    "maiko": str(pins["maiko_ldex"][0]), "maiko_sha256": pins["maiko_ldex"][1],
                    "launcher_sha256": checksum, "fetch_sha256": checksum, "command": argv,
                    "bwrap": {"path": wrapper, "sha256": checksum}, "libraries": libs}
            medley.verify_launch_plan(plan, provenance, self.run_dir, ":197")
            boundary = argv.index("--")
            with self.assertRaisesRegex(medley.HarnessError, "Maiko invocation"):
                medley.verify_launch_plan({**plan, "command": [*argv, "-m", "256"]},
                                          provenance, self.run_dir, ":197")
            with self.assertRaisesRegex(medley.HarnessError, "memory_mib"):
                medley.verify_launch_plan({**plan, "memory_mib": None}, provenance, self.run_dir, ":197")
            if name == "full":
                expanded = {**plan, "memory_mib": 256, "command": [*argv, "-m", "256"]}
                medley.verify_launch_plan(expanded, provenance, self.run_dir, ":197", memory_mib=256)
                cases = ((plan, "memory_mib"), ({**expanded, "memory_mib": "256"}, "memory_mib"),
                         ({**expanded, "memory_mib": 128}, "memory_mib"),
                         ({**expanded, "memory_mib": 256.0}, "memory_mib"),
                         ({**expanded, "command": argv}, "Maiko invocation"),
                         ({**expanded, "command": [*argv, "-m", "0256"]}, "Maiko invocation"),
                         ({**expanded, "command": [*argv, "-m", "128"]}, "Maiko invocation"),
                         ({**expanded, "command": [*expanded["command"], "-m", "256"]}, "Maiko invocation"),
                         ({**expanded, "command": [*argv[:-2], "-m", "256", *argv[-2:]]}, "Maiko invocation"),
                         ({**expanded, "command": [*argv[:boundary], "-m", "256", *argv[boundary:]]},
                          "sandbox mounts and environment"))
                for candidate, error in cases:
                    with self.subTest(error=error), self.assertRaisesRegex(medley.HarnessError, error):
                        medley.verify_launch_plan(candidate, provenance, self.run_dir, ":197", memory_mib=256)
                with self.assertRaisesRegex(medley.HarnessError, "memory_mib"):
                    medley.verify_launch_plan(expanded, provenance, self.run_dir, ":197")
            else:
                with self.assertRaisesRegex(medley.HarnessError, "fresh full"):
                    medley.verify_launch_plan(plan, provenance, self.run_dir, ":197", memory_mib=256)
            source_index = boundary + 6
            for override, error in (({"maiko_sha256": "wrong"}, "maiko_sha256"),
                                    ({"greet_sha256": "wrong"}, "greet_sha256"),
                                    ({"source_kind": "private-resume"}, "source_kind"),
                                    ({"libraries": {}}, "runtime library"),
                                    ({"command": ["/other/bwrap"]}, "Bubblewrap identity"),
                                    ({"command": [*argv[:source_index], "/state/lisp.virtualmem", *argv[source_index + 1:]]}, "Maiko invocation"),
                                    ({"command": [*argv, "-sysout", str(guest / "medley/loadups/full.sysout")]}, "Maiko invocation"),
                                    ({"command": ["/wrong" if a == greet else a for a in argv]}, "sandbox mounts and environment"),
                                    ({"command": [*argv[:boundary], "--ro-bind", "/wrong.LCOM", greet, *argv[boundary:]]}, "sandbox mounts and environment"),
                                    ({"command": [*argv[:boundary], "--clearenv", *argv[boundary:]]}, "sandbox mounts and environment"),
                                    ({"command": [*argv[:4], "--setenv", "LDEINIT", greet, *argv[4:]]}, "sandbox mounts and environment")):
                with self.subTest(name=name, override=override), self.assertRaisesRegex(medley.HarnessError, error):
                    medley.verify_launch_plan({**plan, **override}, provenance, self.run_dir, ":197")

    def test_final_status_keeps_wrapper_signals_distinct_from_guest_logout(self):
        for reason, was_live, code, term, escalated, output, expected in (
            ("launcher_exited", False, 0, False, False, "present", ("stopped", False, False)),
            ("launcher_exited", False, 0, False, False, "absent", ("stopped", False, True)),
            ("launcher_exited", False, 1, False, False, "absent", ("failed", False, True)),
            ("stop_requested", True, -15, True, False, "absent", ("stopped", True, True)),
            ("stop_requested", True, 0, True, False, "present", ("stopped", True, True)),
            ("stop_requested", True, -9, True, True, "absent", ("stopped", True, True)),
            ("xvfb_exited", True, -15, True, False, "absent", ("failed", True, True)),
        ):
            with self.subTest(reason=reason, code=code, output=output):
                result = medley.final_status(reason, {"launcher": {"started": True, "live_at_cleanup": was_live,
                    "returncode": code, "term_sent": term, "forced_kill": escalated}, "xvfb": {}}, {"status": output})
                self.assertEqual((result["status"], result["forced_stop"], result["state_may_be_incomplete"]), expected)
                self.assertEqual(result["wrapper_kill_escalated"], escalated)
                self.assertFalse(result["guest_exit"]["direct_status_observed"])
                self.assertIsNone(result["guest_save_verified"])

    def test_stop_is_idempotent_for_final_state_with_no_live_process(self):
        state = {**self.state, "status": "stopped", "processes": {}, "forced_stop": True}
        medley.write_json(self.run_dir / "run.json", state)
        with patch.object(medley, "signal_exact", side_effect=AssertionError("signalled stopped session")):
            self.assertEqual(medley.stop_run(self.run_dir), medley.stop_run(self.run_dir))

    def test_capture_allocates_after_orphaned_image_and_sidecar(self):
        root = medley.private_dir(self.run_dir / "captures", create=True)
        sidecar = root / "0007-existing.json"
        sidecar.write_bytes(b"retained")
        with self.fake_capture(2, 1, b"\0" * 6), patch.object(medley, "write_json", side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                medley.capture(self.run_dir, self.state, self.window, "existing")
        orphan = root / "0008-existing.png"
        orphan_data = orphan.read_bytes()
        self.assertFalse(orphan.with_suffix(".json").exists())
        # A new capture with the same label must leave both orphans unchanged.
        with self.fake_capture(2, 1, b"\1" * 6):
            evidence = medley.capture(self.run_dir, self.state, self.window, "existing")
        self.assertEqual(evidence["png"], "0009-existing.png")
        self.assertEqual(sidecar.read_bytes(), b"retained")
        self.assertEqual(orphan.read_bytes(), orphan_data)

    def test_startup_failure_is_reported_and_xvfb_cleaned(self):
        medley.write_json(self.run_dir / "run.json", {**self.state, "status": "starting"})
        self.addCleanup(signal.signal, signal.SIGTERM, signal.getsignal(signal.SIGTERM))
        child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(10)"], start_new_session=True)
        try:
            with patch.object(medley, "provenance", return_value=self.state["provenance"]), patch.object(
                  medley, "prepare_xvfb", return_value=(child, -1, 197)), patch.object(
                  medley, "verify_xvfb", side_effect=medley.HarnessError("bad auth")):
                self.assertEqual(medley.supervise(self.run_dir), 1)
            status = medley.status(self.run_dir)
            self.assertEqual(status["status"], "failed")
            self.assertEqual(status["error"], {"phase": "xvfb", "message": "bad auth", "type": "HarnessError"})
            self.assertEqual(status["termination_reason"], "startup_failed")
            self.assertTrue(status["termination"]["xvfb"]["term_sent"])
            self.assertFalse(status["termination"]["launcher"]["started"])
        finally:
            if child.poll() is None:
                child.kill()
                child.wait()

    def test_unexpected_supervision_error_cannot_be_a_successful_stop(self):
        medley.write_json(self.run_dir / "run.json", {**self.state, "status": "starting"})
        self.addCleanup(signal.signal, signal.SIGTERM, signal.getsignal(signal.SIGTERM))
        with patch.object(medley, "provenance", side_effect=RuntimeError("unexpected failure")):
            self.assertEqual(medley.supervise(self.run_dir), 1)
        self.assertEqual(medley.status(self.run_dir)["status"], "failed")
        self.assertEqual(medley.status(self.run_dir)["error"]["type"], "RuntimeError")

    def test_legacy_status_labels_inference_without_rewriting_historical_record(self):
        for record, expected in (({}, ("full", "legacy-default-inferred")),
                                 ({"launcher_preflight": {"source_kind": "full"}}, ("full", "legacy-launcher-preflight")),
                                 ({"launch_plan": {"source_kind": "apps"}}, ("apps", "legacy-launch-plan")),
                                 ({"launch_plan": {"source_kind": "private-resume"}}, (None, "legacy-launch-plan"))):
            path = self.run_dir / "run.json"
            original = {"status": "stopped", **record}
            medley.write_json(path, original)
            state = medley.status(self.run_dir)
            self.assertEqual((state["sysout"], state["sysout_evidence"]), expected)
            self.assertEqual(medley.read_json(path), original)

    def test_passive_wait_never_signals_and_requires_final_process_state(self):
        stopped = {"status": "stopped", "live_processes": {"supervisor": False}}
        with patch.object(medley, "signal_exact", side_effect=AssertionError("wait attempted signal")), patch.object(
                medley, "status", side_effect=[{**stopped, "live_processes": {"supervisor": True}}, stopped]), patch.object(
                medley.time, "sleep"):
            self.assertEqual(medley.wait_run(self.run_dir, 1), stopped)
        orphaned = {"status": "running", "observed_status": "supervisor_missing", "live_processes": {}}
        with patch.object(medley, "status", return_value=orphaned):
            with self.assertRaisesRegex(medley.HarnessError, "supervisor missing"):
                medley.wait_run(self.run_dir, 1)

    def test_status_missing_supervisor_and_stop_reports_refusal(self):
        medley.write_json(self.run_dir / "run.json", {**self.state, "status": "running", "processes": {
            "supervisor": {"pid": os.getpid(), "start_ticks": -1, "boot_id": medley.BOOT_ID}}})
        self.assertEqual(medley.status(self.run_dir)["observed_status"], "supervisor_missing")
        with self.assertRaisesRegex(medley.HarnessError, "no matching supervisor"):
            medley.stop_run(self.run_dir)


if __name__ == "__main__":
    unittest.main()
