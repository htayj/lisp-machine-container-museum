"""Opt-in native EDITBM UI oracle for the pinned private full.sysout profile.

    MEDLEY_EDITBM_LIVE=1 python3 -m unittest discover -v -s tests -p test_medley_editbm.py

Requires the verified offline release and medley-computer-use.py prerequisites.
Optional MEDLEY_EDITBM_SESSION must be a fresh deep-graphics-* session name.
"""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import unittest
import uuid


ROOT = Path(__file__).resolve().parents[1]
HARNESS = ROOT / "scripts/medley-computer-use.py"
SESSIONS = ROOT / "build/medley-computer-use"
PROFILE = {
    "archive_sha256": "c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1",
    "source_sysout_sha256": "895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b",
    "greet_sha256": "73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034",
    "maiko_sha256": "f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc",
}

# Coordinates in the transcript are BITMAPBIT coordinates (y=0 first).
# Only initialization writes bits from Lisp; all edits are native pointer input.
FIXTURE = r'''(progn
(defparameter *museum-editbm-input* (il:bitmapcreate 16 8 1))
(il:bitmapbit *museum-editbm-input* 1 2 1)
(il:bitmapbit *museum-editbm-input* 13 6 1)
(defun museum-editbm-raster (bm)
  (with-output-to-string (s)
    (format s "~Dx~Dx~D|" (il:bitmapwidth bm) (il:bitmapheight bm) (il:bitsperpixel bm))
    (dotimes (y (il:bitmapheight bm))
      (unless (zerop y) (write-char #\/ s))
      (dotimes (x (il:bitmapwidth bm))
        (princ (il:bitmapbit bm x y) s)))))
(defun museum-editbm-run (phase)
  (let* ((input *museum-editbm-input*)
         (before (museum-editbm-raster input))
         (outcome (il:nlsetq (il:editbm input)))
         (result (first outcome)))
    (with-open-file (s (format nil "{UNIX}/state/editbm-~A.txt" phase)
                      :direction :output :if-exists :error)
      (format s "before=~A~%outcome=~A~%after=~A~%result=~A~%EDITBM-DONE~%"
              before (cond ((null outcome) "error-exit") ((eq result input) "same-object")
                           ((null result) "normal-nil") (t "other-object"))
              (museum-editbm-raster input)
              (if (il:bitmapp result) (museum-editbm-raster result) "not-a-bitmap")))))
"EDITBM fixture ready")
'''

BLANK = "0000000000000000"
SEED = (BLANK, BLANK, "0100000000000000", BLANK, BLANK, BLANK, "0000000000000100", BLANK)
COMMITTED = (BLANK, BLANK, BLANK, "0011100000000000", "0000100000000000",
             BLANK, "0000000000000100", BLANK)
DISCARDED = (BLANK, BLANK, BLANK, "0011100000000000", "0000100000000000",
             "0000011000000000", BLANK, BLANK)


def describe(rows):
    return "16x8x1|" + "/".join(rows)


@unittest.skipUnless(os.environ.get("MEDLEY_EDITBM_LIVE") == "1", "private native EDITBM opt-in")
class EditBitmapOracle(unittest.TestCase):
    def invoke(self, command, *args):
        proc = subprocess.run([sys.executable, str(HARNESS), command, self.session, *map(str, args)],
                              cwd=ROOT, capture_output=True, text=True, timeout=45, check=False)
        self.assertEqual(proc.returncode, 0, f"{self.session} {command}: {proc.stderr or proc.stdout[-1200:]}")
        return json.loads(proc.stdout)

    def input(self, command, *args):
        self.assertEqual(self.invoke(command, *args)["result"], "dispatched")

    def mouse(self, x, y, button=None, phase="click"):
        args = () if button is None else ("--button", button, "--phase", phase)
        self.input("mouse", x, y, *args)
        # The guest polls button and motion state, not an event per grid cell.
        time.sleep(.2)

    def stroke(self, button, *cells):
        # The fixed placement and pinned grid size give a 16px pitch; guest Y is up.
        points = [(718 + 16 * x, 388 - 16 * y) for x, y in cells]
        self.mouse(*points[0], button, "down")
        for point in points[1:]:
            self.mouse(*point)
        self.mouse(*points[-1], button, "up")

    def open_editor(self, phase):
        self.input("type", f'(museum-editbm-run "{phase}")')
        time.sleep(.5)
        # Move the rubber-band placement box, then hold the placement button.
        self.mouse(705, 400)
        self.mouse(705, 400, 1, "down")
        self.mouse(705, 400, 1, "up")
        self.mouse(970, 410)

    def preview_crop(self, label):
        shot = self.invoke("screenshot", label)
        self.assertEqual((shot["session"], shot["generation"], shot["window"]),
                         (self.session, self.run_state["generation"], self.run_state["window"]))
        png = (self.generation_dir / "captures" / shot["png"]).read_bytes()
        self.assertEqual(hashlib.sha256(png).hexdigest(), shot["png_sha256"])
        # Offline decode of a harness capture, never access to a display or guest file.
        # Sample the actual-size preview, not the stippled magnified edit grid.
        pixels = subprocess.run([self.run_state["provenance"]["tools"]["magick"]["path"], "png:-",
                                 "-crop", "16x8+709+259", "+repage", "-alpha", "off", "-depth", "8", "gray:-"],
                                input=png, capture_output=True, check=True, timeout=10).stdout
        self.assertEqual(len(pixels), 128, label)
        return pixels

    def assert_preview(self, label, rows):
        expected = bytes(0 if bit == "1" else 255 for row in reversed(rows) for bit in row)
        self.assertEqual(self.preview_crop(label), expected, f"{self.session}: {label}")

    def menu_exit(self, phase, y):
        # Middle over the gray field outside both preview and grid: hold, move,
        # then release over the observed OK (y=240) or Abort (y=253) item.
        self.mouse(854, 260, 2, "down")
        self.invoke("screenshot", phase + "-menu")
        self.mouse(913, y)
        self.mouse(913, y, 2, "up")
        self.mouse(970, 410)

    def read_result(self, phase):
        path = self.guest / f"editbm-{phase}.txt"
        deadline = time.monotonic() + 12
        while time.monotonic() < deadline:
            if path.is_file():
                text = path.read_text(encoding="ascii")
                if text.endswith("\nEDITBM-DONE\n"):
                    return text
            time.sleep(.1)
        self.invoke("screenshot", phase + "-no-result")
        self.fail(f"no complete {phase} readback: {self.session}, {self.run_state['generation']}")

    def test_stroke_erase_ok_and_abort(self):
        self.maxDiff = None
        self.session = os.environ.get("MEDLEY_EDITBM_SESSION", "deep-graphics-" + uuid.uuid4().hex[:12])
        self.assertRegex(self.session, r"\Adeep-graphics-[a-zA-Z0-9_-]{1,50}\Z")
        session_dir = SESSIONS / self.session
        session_dir.mkdir(mode=0o700, parents=True, exist_ok=False)
        self.addCleanup(self.invoke, "stop")
        run = self.run_state = self.invoke("start", "--sysout", "full")
        self.assertEqual((run["schema"], run["sysout"], run["sysout_evidence"]),
                         (2, "full", "verified-launch-plan"))
        self.assertEqual({k: run["launch_plan"][k] for k in PROFILE}, PROFILE)
        self.generation_dir = session_dir / run["generation"]
        self.guest = self.generation_dir / "guest"
        with (self.guest / "editbm-fixture.lisp").open("x", encoding="ascii") as stream:
            stream.write(FIXTURE)
        time.sleep(.5)
        self.mouse(156, 300, 1)
        self.mouse(970, 410)
        background = self.preview_crop("boot")
        # Return the pointer to Exec; the bare mouse move does not inject a click.
        self.mouse(156, 300)
        self.input("type", '(with-open-file (s "{UNIX}/state/editbm-fixture.lisp") (eval (read s)))')
        time.sleep(.3)

        self.open_editor("ok")
        self.assert_preview("ok-before", SEED)
        self.stroke(1, (2, 3), (3, 3), (4, 3), (4, 4))
        self.stroke(2, (1, 2))
        self.mouse(970, 410)
        self.assert_preview("ok-edited", COMMITTED)
        self.menu_exit("ok", 240)
        committed = self.read_result("ok")
        self.assertEqual(self.preview_crop("ok-closed"), background)
        self.assertEqual(committed, f"before={describe(SEED)}\noutcome=same-object\n"
                         f"after={describe(COMMITTED)}\nresult={describe(COMMITTED)}\nEDITBM-DONE\n")

        self.mouse(156, 300)
        self.open_editor("abort")
        self.assert_preview("abort-before", COMMITTED)
        self.stroke(1, (5, 5), (6, 5))
        self.stroke(2, (13, 6))
        self.mouse(970, 410)
        self.assert_preview("abort-edited", DISCARDED)
        self.menu_exit("abort", 253)
        aborted = self.read_result("abort")
        self.assertEqual(self.preview_crop("abort-closed"), background)
        self.assertEqual(aborted, f"before={describe(COMMITTED)}\noutcome=error-exit\n"
                         f"after={describe(COMMITTED)}\nresult=not-a-bitmap\nEDITBM-DONE\n")

        self.mouse(156, 300)
        self.input("type", "(il:logout)")
        final = self.invoke("wait", "--timeout", 20)
        self.assertEqual(final["generation"], run["generation"])
        self.assertEqual((final["status"], final["termination_reason"]), ("stopped", "launcher_exited"))
        self.assertEqual([final["termination"][p]["returncode"] for p in ("launcher", "xvfb")], [0, 0])
        self.assertEqual(final["base_sysout_after"]["sha256"], PROFILE["source_sysout_sha256"])
        self.assertEqual(final["guest_exit"], {"kind": "natural_wrapper_exit", "direct_status_observed": False})
        self.assertFalse(any(final["live_processes"].values()))
        self.assertFalse(final["forced_stop"])
        self.assertFalse(final["wrapper_kill_escalated"])
        self.assertFalse(final["state_may_be_incomplete"])
        self.assertIsNone(final["guest_save_verified"])
        self.assertFalse(final["guest_persistence_verified"])
