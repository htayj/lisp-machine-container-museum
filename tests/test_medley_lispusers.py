"""Opt-in M39 Date Format Editor oracle against the packaged full.sysout."""

import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import time
import unittest
import uuid


ROOT = Path(__file__).resolve().parents[1]
HARNESS = ROOT / "scripts/medley-computer-use.py"
PACKAGE = "medley-261130-635f9f8f_260319-9259716e"
RELEASE = ROOT / "build/research/medley-dist" / PACKAGE
FULL_HASH = "895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b"
COMPILED = "medley/lispusers/DATEFORMAT-EDITOR.LCOM"
COMPILED_HASH = "fb375e51290f3a8bf550ddf6c685c245a785a07a205f3a288ef74f23c6b8606c"
# RGB8 hashes of the editor and its own prompt strip (no Exec or desktop).
# Visually checked in session date-format-t160-a, generation 000001-7c4a946d94e8.
ORIGINAL = "a08697c5e7374b7583c1c845a98c4798d87036f9c7119602f33d29463e152add"
EDITED = "f748a98f841aaa53e5969b6ae094ab4bb3d5de2c1fbd5b4caf43e37927294766"


@unittest.skipUnless(os.environ.get("MEDLEY_LISPUSERS_LIVE") == "1",
                     "set MEDLEY_LISPUSERS_LIVE=1 for the pinned private Xvfb oracle")
class DateFormatEditorOracle(unittest.TestCase):
    def invoke(self, command, *args):
        result = subprocess.run([sys.executable, str(HARNESS), command, self.session, *map(str, args)],
                                cwd=ROOT, text=True, capture_output=True, timeout=55, check=False)
        self.assertEqual(result.returncode, 0, f"{command} {self.session}: {result.stderr or result.stdout[-900:]}")
        return json.loads(result.stdout)

    def dispatch(self, command, *args):
        self.assertEqual(self.invoke(command, *args)["result"], "dispatched")

    def editor_pixels(self, label):
        shot = self.invoke("screenshot", label)
        self.assertEqual((shot["session"], shot["generation"]), (self.session, self.generation))
        self.assertEqual((shot["width"], shot["height"]), (1222, 822))
        pixels = subprocess.run(["magick", str(shot["local_path"]), "-crop", "280x249+240+32",
                                 "+repage", "-depth", "8", "rgb:-"],
                                capture_output=True, check=True, timeout=10).stdout
        self.assertEqual(len(pixels), 280 * 249 * 3)
        return hashlib.sha256(pixels).hexdigest()

    def select(self, x, y):
        # Very fast clicks can escape the guest's polling loop. Hold explicitly.
        self.dispatch("mouse", x, y, "--button", 1, "--phase", "down")
        time.sleep(.35)
        self.dispatch("mouse", x, y, "--button", 1, "--phase", "up")
        time.sleep(.2)

    def test_preview_format_roundtrip_and_abort(self):
        self.assertEqual(hashlib.sha256((RELEASE / COMPILED).read_bytes()).hexdigest(), COMPILED_HASH)
        self.session = f"med-dateformat-{uuid.uuid4().hex[:12]}"
        self.addCleanup(self.invoke, "stop")
        run = self.invoke("start", "--sysout", "full")
        self.generation = run["generation"]
        self.assertEqual(run["sysout_evidence"], "verified-launch-plan")
        self.assertEqual(run["launch_plan"]["release"], PACKAGE)
        self.assertEqual(run["launch_plan"]["source_sysout_sha256"], FULL_HASH)
        self.assertEqual(run["launch_plan"]["archive_sha256"],
                         "c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1")
        self.assertFalse(run["xvfb_policy"]["mit_shm_advertised"])

        self.dispatch("mouse", 240, 280, "--button", 1)
        self.dispatch("type", '(setq *museum-cold* (fboundp \'il::edit-dateformat))')
        self.dispatch("type", '(il:load "{MEDLEY}/lispusers/DATEFORMAT-EDITOR.LCOM")')
        self.dispatch("type", '(setq *museum-date-format* (il::edit-dateformat nil))')
        self.assertEqual(self.editor_pixels("editor-open"), ORIGINAL)
        for x, y in ((437, 126), (330, 159), (420, 174), (453, 254)):
            self.select(x, y)  # slashes, long year, numeric month, no time
        self.assertEqual(self.editor_pixels("preview"), EDITED)
        self.select(256, 78)  # Quit
        self.assertNotEqual(self.editor_pixels("quit"), EDITED)

        self.dispatch("mouse", 240, 280, "--button", 1)
        self.dispatch("type", '(setq *museum-date-text* (il:gdate (il:idate "14-Feb-2000 12:34:56") *museum-date-format*))')
        self.dispatch("type", '(setq *museum-aborted* (il::edit-dateformat *museum-date-format*))')
        self.assertEqual(self.editor_pixels("reopen"), EDITED)
        self.select(301, 78)  # Abort
        self.assertNotEqual(self.editor_pixels("abort"), EDITED)

        guest = ROOT / "build/medley-computer-use" / self.session / self.generation / "guest"
        witness = guest / "date-format-result.out"
        self.assertFalse(witness.exists())
        self.dispatch("type", '(with-open-file (s "{UNIX}/state/date-format-result.out" :direction :output :if-exists :error) ')
        self.dispatch("type", '(format s "~s~%~s~%~s~%~s~%END~%" *museum-cold* *museum-date-format* *museum-date-text* *museum-aborted*))')
        self.dispatch("type", "(il:logout nil)")
        final = self.invoke("wait", "--timeout", 20)
        self.assertEqual((final["status"], final["termination_reason"]), ("stopped", "launcher_exited"))
        self.assertEqual(final["guest_exit"], {"kind": "natural_wrapper_exit", "direct_status_observed": False})
        self.assertEqual([final["termination"][p]["returncode"] for p in ("launcher", "xvfb")], [0, 0])
        self.assertFalse(final["forced_stop"])
        self.assertFalse(final["state_may_be_incomplete"])
        self.assertEqual(final["base_sysout_after"]["sha256"], FULL_HASH)
        info = witness.lstat()
        self.assertTrue(stat.S_ISREG(info.st_mode))
        self.assertLess(info.st_size, 1024)
        self.assertEqual(witness.read_text(encoding="ascii").splitlines(), [
            "NIL", "(IL:DATEFORMAT IL:NO.TIME IL:SLASHES IL:NUMBER.OF.MONTH IL:YEAR.LONG)",
            '"14/02/2000"', "NIL", "END",
        ])


if __name__ == "__main__":
    unittest.main()
