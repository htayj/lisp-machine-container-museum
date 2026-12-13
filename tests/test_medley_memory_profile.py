"""Opt-in default versus 256 MiB fresh Full launch and public Exec smoke.

RUN_MEDLEY_MEMORY_PROFILE=1 python3 -m unittest discover -v \
    -s tests -p test_medley_memory_profile.py
Requires the verified offline Full release and private Xvfb tools on PATH.
"""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import time
import unittest
import uuid

from test_medley_filebrowser_operations import FULL, GREET, MAIKO, ROOT, invoke
from test_medley_hardcopy import read_bounded


AREA = ROOT / "build/medley-computer-use"
ARCHIVE = "c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1"
DEFAULT_MAIKO = [
    "/runtime/ld-linux-x86-64.so.2", "--inhibit-cache", "--library-path", "/runtime",
    "/opt/medley-release/maiko/linux.x86_64/ldex", "/opt/medley-release/medley/loadups/full.sysout",
    "-NF", "-id", "museum", "-title", "Medley", "-g", "1200x800", "-sc", "1200x800",
]
FORM = ('(let ((n (+ 19 23))) (with-open-file (s "{UNIX}/state/profiles-256-result.txt"'
        ' :direction :output :if-exists :error) (format s "~D~%" n)) n)')
RESULT = b"42\n"
# Static RGB8 crop of the printed Exec result, excluding the subsequent prompt
# and caret. It guards the live witness, not pixel compatibility of the profile.
RESULT_RGB = "ca6557d71636acd4819a56b0a2687fa0f9ed1cb1d7d491b7588c4b657e51939f"


@unittest.skipUnless(os.environ.get("RUN_MEDLEY_MEMORY_PROFILE") == "1",
                     "private Medley memory-profile smoke opt-in")
class MemoryProfileOracle(unittest.TestCase):
    def test_fresh_full_default_and_256(self):
        suffix = uuid.uuid4().hex[:12]
        for role, expanded in (("default", False), ("explicit", True)):
            session = f"profiles-256-{role}-{suffix}"
            with self.subTest(session=session):
                self.check_arm(session, expanded)

    def check_arm(self, session, expanded):
        path = AREA / session
        AREA.mkdir(parents=True, exist_ok=True)
        path.mkdir(mode=0o700)  # Never take over or clean up an existing session.
        try:
            flags = ("--memory-mib", "256") if expanded else ()
            start = invoke("start", session, "--sysout", "full", *flags)
            generation = path / start["generation"]
            plan = start["launch_plan"]
            self.assertEqual((start["status"], start["sysout_evidence"]), ("running", "verified-launch-plan"))
            self.assertEqual((start["sysout"], plan["source_kind"]), ("full", "full"))
            self.assertEqual((plan["archive_sha256"], plan["source_sysout_sha256"],
                              plan["greet_sha256"], plan["maiko_sha256"]), (ARCHIVE, FULL, GREET, MAIKO))
            argv = plan["command"]
            self.assertEqual(argv.count("--"), 1)
            self.assertEqual(argv[argv.index("--") + 1:], DEFAULT_MAIKO + (["-m", "256"] if expanded else []))
            self.assertNotIn("--resume", start["launcher_argv"])
            self.assertEqual(start["launcher_argv"].count("--memory-mib"), int(expanded))
            if expanded:
                self.assertEqual(start["launcher_argv"][-2:], list(flags))
                self.assertEqual(plan["memory_mib"], 256)
            else:
                self.assertNotIn("memory_mib", plan)
            self.assertEqual(start["window"]["title"], "Medley")
            self.assertEqual(start["window"]["geometry"],
                             {"width": 1222, "height": 822, "x": 0, "y": 0, "screen": 0})
            self.assertEqual(start["xvfb_policy"], {"connection_without_cookie_rejected": True,
                                                    "mit_shm_advertised": False, "screen": "1280x960x24",
                                                    "tcp_listening_requested": False, "xtest_advertised": True})

            time.sleep(1)
            invoke("mouse", session, 325, 420, "--button", 1, "--phase", "down")
            time.sleep(.2)
            invoke("mouse", session, 325, 420, "--button", 1, "--phase", "up")
            time.sleep(.3)
            invoke("type", session, FORM)
            marker = generation / "guest/profiles-256-result.txt"
            deadline = time.monotonic() + 8
            while time.monotonic() < deadline:
                if marker.is_file() and read_bounded(marker, len(RESULT)) == RESULT:
                    break
                time.sleep(.1)
            capture = invoke("screenshot", session, "public-exec-result")
            self.assertTrue(marker.is_file(), "public Exec evaluation left no result marker")
            self.assertEqual(read_bounded(marker, len(RESULT)), RESULT)
            png = generation / "captures" / Path(capture["png"]).name
            self.assertEqual(hashlib.sha256(png.read_bytes()).hexdigest(), capture["png_sha256"])
            rgb = subprocess.check_output([start["provenance"]["tools"]["magick"]["path"], str(png),
                                           "-crop", "20x11+10+319", "+repage", "-depth", "8", "RGB:-"], timeout=5)
            self.assertEqual(hashlib.sha256(rgb).hexdigest(), RESULT_RGB, "expected 42 printed in Exec")
            sidecar = json.loads(png.with_suffix(".json").read_bytes())
            self.assertEqual(sidecar["window"], start["window"])
            self.assertEqual(sidecar["launch_plan"], plan)

            invoke("type", session, "(il:logout)")
            end = invoke("wait", session, "--timeout", 20)
            self.assertEqual((end["status"], end["termination_reason"]), ("stopped", "launcher_exited"))
            self.assertEqual(end["guest_exit"], {"kind": "natural_wrapper_exit", "direct_status_observed": False})
            self.assertFalse(any(end["live_processes"].values()))
            self.assertFalse(end["forced_stop"])
            self.assertFalse(end["wrapper_kill_escalated"])
            self.assertFalse(end["state_may_be_incomplete"])
            self.assertEqual([end["termination"][p]["returncode"] for p in ("launcher", "xvfb")], [0, 0])
            self.assertEqual(end["base_sysout_after"]["sha256"], FULL)
            self.assertEqual(read_bounded(marker, len(RESULT)), RESULT)
            final = json.loads((generation / "run.json").read_bytes())
            self.assertEqual(final["launch_plan"], plan)
            for record in (start, sidecar, final):
                self.assertEqual(record["generation"], generation.name)
                if expanded:
                    self.assertEqual(record["memory_mib"], 256)
                    self.assertEqual(record["memory_evidence"], "verified-launch-plan")
                else:
                    self.assertNotIn("memory_mib", record)
                    self.assertNotIn("memory_evidence", record)
        finally:
            if (path / "current").is_file():
                invoke("stop", session)
