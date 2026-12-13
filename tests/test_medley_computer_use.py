"""Host-side Medley harness tests (no release archive or X server required)."""

import importlib.util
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
            "xvfb_policy": {}, "display": ":197"}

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
        with patch.object(medley, "ARTIFACTS", {"base": (artifact, "0" * 64)}):
            with self.assertRaisesRegex(medley.HarnessError, "digest mismatch"):
                medley.provenance()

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
        self.assertEqual(capture_commands.call_args_list[0].args[0][-1], "png:-")
        self.assertEqual(capture_commands.call_args_list[1].kwargs["data"], path.read_bytes())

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
        provenance = {"artifacts": {name: {"sha256": checksum} for name in medley.ARTIFACTS},
                      "tools": {name: {"sha256": checksum} for name in ("bwrap", "launcher", "launcher_fetch_module")}}
        plan = {name: checksum for name in ("archive_sha256", "source_sysout_sha256", "greet_sha256",
                                            "maiko_sha256", "launcher_sha256", "fetch_sha256")}
        plan.update(source_kind="full", command=["/bin/bwrap"], bwrap={"path": "/bin/bwrap", "sha256": checksum},
                    libraries={"libX11.so.6": {"path": "/lib/libX11.so.6", "sha256": checksum}})
        medley.verify_launch_plan(plan, provenance)
        for override, error in (({"maiko_sha256": "wrong"}, "maiko_sha256"),
                                ({"source_kind": "private-resume"}, "source_kind"),
                                ({"libraries": {}}, "runtime library"),
                                ({"command": ["/other/bwrap"]}, "Bubblewrap identity")):
            with self.subTest(override=override), self.assertRaisesRegex(medley.HarnessError, error):
                medley.verify_launch_plan({**plan, **override}, provenance)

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

    def test_status_missing_supervisor_and_stop_reports_refusal(self):
        medley.write_json(self.run_dir / "run.json", {**self.state, "status": "running", "processes": {
            "supervisor": {"pid": os.getpid(), "start_ticks": -1, "boot_id": medley.BOOT_ID}}})
        self.assertEqual(medley.status(self.run_dir)["observed_status"], "supervisor_missing")
        with self.assertRaisesRegex(medley.HarnessError, "no matching supervisor"):
            medley.stop_run(self.run_dir)


if __name__ == "__main__":
    unittest.main()
