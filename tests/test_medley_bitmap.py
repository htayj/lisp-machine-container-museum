"""Opt-in native monochrome bitmap oracle through the pinned private Xvfb harness.

    MEDLEY_BITMAP_LIVE=1 python3 -m unittest discover -v -s tests -p test_medley_bitmap.py

Requires the verified packaged release and harness prerequisites. Optional
MEDLEY_BITMAP_SESSION names a new, disposable session in the ignored run tree.
"""

import hashlib
import json
import os
from pathlib import Path
import re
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

# The only graphics objects touched are tiny fresh one-bit rasters and streams
# explicitly directed at those rasters. Row strings run left to right, y=0 first.
FIXTURE = r'''(progn
(defun museum-bm-make (&rest rows)
  (let ((b (il:bitmapcreate (length (first rows)) (length rows))))
    (loop for row in rows for y from 0 do
      (loop for c across row for x from 0 do
        (il:bitmapbit b x y (if (char= c #\1) 1 0))))
    b))
(defun museum-bm-rows (b)
  (with-output-to-string (s)
    (dotimes (y (il:bitmapheight b))
      (when (> y 0) (write-char #\/ s))
      (dotimes (x (il:bitmapwidth b))
        (princ (il:bitmapbit b x y) s)))))
(with-open-file (s "{UNIX}/state/bitmap-result.tsv" :direction :output :if-exists :error)
  (flet ((emit (key &rest values)
           (format s "~A~C~{~A~^|~}~%" key #\Tab values)))
    (let ((b (il:bitmapcreate 17 2)))
      (emit "new" (eq (il:bitmapp b) b) (il:bitmapwidth b) (il:bitmapheight b)
            (il:bitsperpixel b) (museum-bm-rows b))
      (emit "write" (il:bitmapbit b 0 0 1) (il:bitmapbit b 15 0 1)
            (il:bitmapbit b 16 0 1) (il:bitmapbit b 0 1 1)
            (il:bitmapbit b 16 1 'marker) (il:bitmapbit b 0 0 nil)
            (il:bitmapbit b 0 0 0) (il:bitmapbit b 0 0))
      (emit "bounds" (il:bitmapbit b -1 0 1) (il:bitmapbit b 17 0 1)
            (il:bitmapbit b 0 -1 1) (il:bitmapbit b 0 2 1)
            (museum-bm-rows b))
      (let ((copy (il:bitmapcopy b)))
        (emit "copy" (eq b copy) (il:bitmapwidth copy) (il:bitmapheight copy)
              (il:bitsperpixel copy) (museum-bm-rows copy)
              (il:bitmapbit copy 16 0 0) (il:bitmapbit b 16 0))))
    (let ((zero-w (il:bitmapcreate 0 2 1)) (zero-h (il:bitmapcreate 2 0 1)))
      (emit "empty" (il:bitmapwidth zero-w) (il:bitmapheight zero-w)
            (il:bitmapbit zero-w 0 0 1) (il:bitmapwidth zero-h)
            (il:bitmapheight zero-h) (il:bitmapbit zero-h 0 0 1)))
    (emit "dimensions-error" (null (il:nlsetq (il:bitmapcreate -1 2)))
          (null (il:nlsetq (il:bitmapcreate 2 -1))))
    (let ((b (il:bitmapcreate 2 1)))
      (emit "nonbinary-write" (il:bitmapbit b 0 0 -1) (il:bitmapbit b 1 0 2)
            (museum-bm-rows b)))
    (dolist (source-type '(il:input il:invert))
      (dolist (op '(il:replace il:paint il:invert il:erase))
        (let ((a (museum-bm-make "0011")) (b (museum-bm-make "0101")))
          (emit (format nil "~(~A-~A~)" source-type op)
                (il:bitblt a nil nil b nil nil nil nil source-type op)
                (museum-bm-rows b) (museum-bm-rows a)))))
    (let ((a (museum-bm-make "01010" "11001" "10110" "01100"))
          (b (il:bitmapcreate 5 4)))
      (emit "clip-negative-source" (il:bitblt a -1 -1 b 0 0)
            (museum-bm-rows b))
      (setq b (il:bitmapcreate 5 4))
      (emit "clip-negative-destination"
            (il:bitblt a 0 0 b -1 -1 6 5 nil nil nil (il:createregion 1 0 3 2))
            (museum-bm-rows b))
      (setq b (il:bitmapcreate 5 4))
      (emit "clip-oversize" (il:bitblt a 3 2 b 4 3 5 4) (museum-bm-rows b))
      (emit "empty-transfer" (il:bitblt a 0 0 b 0 0 0 4)
            (il:bitblt a 0 0 b 0 0 4 -1) (il:bitblt a 5 0 b 0 0)
            (il:bitblt a 0 0 b 5 0) (il:bitblt a 0 0 b 0 0 5 4 nil nil nil (il:createregion 5 0 1 1))
            (museum-bm-rows b)))
    (let ((b (il:bitmapcreate 2 1)))
      (emit "nonempty-unchanged" (il:bitblt (il:bitmapcreate 2 1) 0 0 b 0 0 2 1 'il:input 'il:paint)
            (museum-bm-rows b)))
    (let ((original (museum-bm-make "101100101001110101" "010011010110001010"
                                    "111001011000101100" "001110010011010011")))
      (dolist (case '( ("overlap-right" 0 0 1 0 17 1 il:replace)
                       ("overlap-left" 1 0 0 0 17 1 il:replace)
                       ("overlap-up" 0 0 0 1 18 3 il:replace)
                       ("overlap-down" 0 1 0 0 18 3 il:replace)
                       ("overlap-xor" 0 0 1 0 17 1 il:invert)))
        (destructuring-bind (key sx sy dx dy w h op) case
          (let ((b (il:bitmapcopy original)))
            (emit key (il:bitblt b sx sy b dx dy w h 'il:input op) (museum-bm-rows b))))))
    (let ((a (il:bitmapcreate 7 5)) (b (il:bitmapcreate 7 5)))
      (emit "texture" (il:bltshade #x8421 a 1 1 5 4 nil (il:createregion 2 0 5 4))
            (il:bitblt nil nil nil b 1 1 5 4 'il:texture nil #x8421 (il:createregion 2 0 5 4))
            (museum-bm-rows a) (museum-bm-rows b))
      (emit "texture-clear" (il:bltshade nil a 2 1 1 3) (museum-bm-rows a)))
    (let ((b (il:bitmapcreate 4 3)))
      (emit "texture-default-extent" (il:bltshade #xffff b 1 1) (museum-bm-rows b)))
    (let* ((b (il:bitmapcreate 7 6)) (d (il:dspcreate b)))
      (il:dspclippingregion (il:createregion 1 1 5 4) d)
      (il:drawline -1 1 7 1 nil nil d)
      (emit "line-horizontal" (il:dspxposition nil d) (il:dspyposition nil d) (museum-bm-rows b))
      (il:drawline 5 5 5 0 1 'il:paint d)
      (emit "line-vertical" (museum-bm-rows b))
      (il:drawline 5 5 5 0 1 'il:erase d)
      (emit "line-erase" (museum-bm-rows b))
      (il:drawline 1 1 1 1 1 'il:invert d)
      (il:drawline 2 5 4 5 1 'il:replace d)
      (emit "line-point-and-outside" (il:dspxposition nil d) (il:dspyposition nil d) (museum-bm-rows b))
      (emit "line-error" (null (il:nlsetq (il:drawline 2 2 4 2 1 'invalid-op d)))
            (il:dspxposition nil d) (il:dspyposition nil d) (museum-bm-rows b))
      (il:drawline 1 2 2 2 1 'il:replace d)
      (emit "line-after-error" (il:dspxposition nil d) (il:dspyposition nil d) (museum-bm-rows b)))
    (let* ((b (il:bitmapcreate 7 5)) (d (il:dspcreate b)))
      (il:drawline 0 0 6 3 1 'il:replace d)
      (emit "line-tie" (museum-bm-rows b))
      (il:drawline 6 3 0 0 1 'il:invert d)
      (emit "line-reverse" (museum-bm-rows b))
      (il:dspclippingregion (il:createregion 1 1 5 3) d)
      (il:drawline 0 0 6 3 1 'il:replace d)
      (emit "line-tie-clipped" (museum-bm-rows b)))
    (let* ((b (il:bitmapcreate 5 7)) (d (il:dspcreate b)))
      (il:drawline 0 6 3 0 1 'il:paint d)
      (emit "line-steep-down" (museum-bm-rows b)))
    (let* ((b (il:bitmapcreate 5 4)) (d (il:dspcreate b)) (brush (museum-bm-make "1")))
      (il:dspxoffset 1 d)
      (il:dspyoffset 1 d)
      (il:moveto 0 0 d)
      (il:drawpoint 1 1 brush d 'il:paint)
      (emit "drawpoint" (il:dspxposition nil d) (il:dspyposition nil d) (museum-bm-rows b))
      (il:drawpoint 1 1 brush d 'il:invert)
      (emit "drawpoint-invert" (museum-bm-rows b))
      (il:drawline 0 0 2 0 1 'il:replace d)
      (emit "line-offset" (il:dspxposition nil d) (il:dspyposition nil d) (museum-bm-rows b)))
    (let* ((b (museum-bm-make "1000" "0000" "0000")) (d (il:dspcreate b))
           (brush (museum-bm-make "01" "10")))
      (emit "drawpoint-replace" (il:drawpoint 0 0 brush d 'il:replace) (museum-bm-rows b))
      (emit "drawpoint-clip" (il:drawpoint -1 2 brush d 'il:replace) (museum-bm-rows b))
      (emit "drawpoint-outside" (il:drawpoint 4 2 brush d 'il:replace) (museum-bm-rows b)))
    (format s "BITMAP-DONE~%")))
)
'''

# Independent comparison target: full logical raster and scalar observations,
# not a checksum of the fixture, its source, or the desktop window.
EXPECTED = {
    "new": "T|17|2|1|00000000000000000/00000000000000000",
    "write": "0|0|0|0|0|1|1|0",
    "bounds": "0|0|0|0|00000000000000011/10000000000000001",
    "copy": "NIL|17|2|1|00000000000000011/10000000000000001|1|1",
    "empty": "0|2|0|2|0|0",
    "dimensions-error": "T|T",
    "nonbinary-write": "0|0|11",
    "input-replace": "T|0011|0011",
    "input-paint": "T|0111|0011",
    "input-invert": "T|0110|0011",
    "input-erase": "T|0100|0011",
    "invert-replace": "T|1100|0011",
    "invert-paint": "T|1101|0011",
    "invert-invert": "T|1001|0011",
    "invert-erase": "T|0001|0011",
    "clip-negative-source": "T|00000/00101/01100/01011",
    "clip-negative-destination": "T|00010/01100/00000/00000",
    "clip-oversize": "T|00000/00000/00000/00001",
    "empty-transfer": "NIL|NIL|NIL|NIL|NIL|00000/00000/00000/00001",
    "nonempty-unchanged": "T|00",
    "overlap-right": "T|110110010100111010/010011010110001010/111001011000101100/001110010011010011",
    "overlap-left": "T|011001010011101011/010011010110001010/111001011000101100/001110010011010011",
    "overlap-up": "T|101100101001110101/101100101001110101/010011010110001010/111001011000101100",
    "overlap-down": "T|010011010110001010/111001011000101100/001110010011010011/001110010011010011",
    "overlap-xor": "T|111010111101001111/010011010110001010/111001011000101100/001110010011010011",
    "texture": "T|T|0000000/0010000/0001000/0000100/0000000|0000000/0010000/0001000/0000100/0000000",
    "texture-clear": "T|0000000/0000000/0001000/0000100/0000000",
    "texture-default-extent": "T|0000/0111/0111",
    "line-horizontal": "7|1|0000000/0111110/0000000/0000000/0000000/0000000",
    "line-vertical": "0000000/0111110/0000010/0000010/0000010/0000000",
    "line-erase": "0000000/0111100/0000000/0000000/0000000/0000000",
    "line-point-and-outside": "4|5|0000000/0011100/0000000/0000000/0000000/0000000",
    "line-error": "T|4|5|0000000/0011100/0000000/0000000/0000000/0000000",
    "line-after-error": "2|2|0000000/0011100/0110000/0000000/0000000/0000000",
    "line-tie": "1000000/0110000/0001100/0000011/0000000",
    "line-reverse": "0000000/0000000/0000000/0000000/0000000",
    "line-tie-clipped": "0000000/0110000/0001100/0000010/0000000",
    "line-steep-down": "00010/00010/00100/00100/01000/01000/10000",
    "drawpoint": "0|0|00000/00000/00100/00000",
    "drawpoint-invert": "00000/00000/00000/00000",
    "line-offset": "2|0|00000/01110/00000/00000",
    "drawpoint-replace": "NIL|1100/1000/0000",
    "drawpoint-clip": "NIL|1100/1000/1000",
    "drawpoint-outside": "NIL|1100/1000/1000",
}


def parse_result(text):
    lines = text.split("\n")
    if lines[-2:] != ["BITMAP-DONE", ""]:
        raise ValueError("missing terminal record")
    rows = {}
    for line in lines[:-2]:
        key, sep, value = line.partition("\t")
        if not sep or not re.fullmatch(r"[a-z][a-z0-9-]*", key) or not value or "\t" in value or key in rows:
            raise ValueError("malformed or duplicate bitmap record")
        rows[key] = value
    return rows


class BitmapTranscriptTests(unittest.TestCase):
    def test_parser_requires_complete_unique_records(self):
        end = "BITMAP-DONE\n"
        self.assertEqual(parse_result("test\tT|10\n" + end), {"test": "T|10"})
        for bad in ("test\tT|10\n", "test\tT\ntest\tNIL\n" + end,
                    "test\tT\tNIL\n" + end, "test\t\n" + end, "test T\n" + end,
                    "test\tT\n" + end + "extra\n"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                parse_result(bad)


@unittest.skipUnless(os.environ.get("MEDLEY_BITMAP_LIVE") == "1", "private native bitmap oracle opt-in")
class BitmapOracle(unittest.TestCase):
    def invoke(self, command, *args):
        proc = subprocess.run([sys.executable, str(HARNESS), command, self.session, *map(str, args)],
                              cwd=ROOT, capture_output=True, text=True, timeout=45, check=False)
        self.assertEqual(proc.returncode, 0, f"{self.session} {command}: {proc.stderr or proc.stdout[-1200:]}")
        return json.loads(proc.stdout)

    def test_native_bitmap_drawing(self):
        self.session = os.environ.get("MEDLEY_BITMAP_SESSION", "med-bitmap-" + uuid.uuid4().hex[:12])
        self.assertRegex(self.session, r"\A[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}\Z")
        session = SESSIONS / self.session
        session.mkdir(mode=0o700, parents=True, exist_ok=False)
        self.addCleanup(self.invoke, "stop")
        harness_sha = hashlib.sha256(HARNESS.read_bytes()).hexdigest()
        run = self.invoke("start", "--sysout", "full")
        self.assertEqual((run["schema"], run["sysout"], run["sysout_evidence"]),
                         (2, "full", "verified-launch-plan"))
        self.assertEqual({k: run["launch_plan"][k] for k in PROFILE}, PROFILE)
        self.assertEqual(run["provenance"]["tools"]["harness"]["sha256"], harness_sha)
        guest = session / run["generation"] / "guest"
        with (guest / "bitmap-probe.lisp").open("x", encoding="ascii") as stream:
            stream.write(FIXTURE)
        self.assertEqual(self.invoke("mouse", 156, 300, "--button", 1)["result"], "dispatched")
        self.assertEqual(self.invoke("type", '(with-open-file (s "{UNIX}/state/bitmap-probe.lisp") '
                                     '(eval (read s)))')["result"], "dispatched")
        result = guest / "bitmap-result.tsv"
        deadline = time.monotonic() + 16
        while time.monotonic() < deadline:
            if result.is_file():
                text = result.read_text(encoding="ascii")
                if text.endswith("\nBITMAP-DONE\n"):
                    break
            time.sleep(.1)
        else:
            self.invoke("screenshot", "bitmap-oracle-failure")
            self.fail(f"no complete bitmap result: {self.session}, {run['generation']}")
        # Quit even when the completed transcript does not match expectations.
        self.assertEqual(self.invoke("type", "(il:logout)")["result"], "dispatched")
        final = self.invoke("wait", "--timeout", 20)
        self.assertEqual(final["generation"], run["generation"])
        self.assertEqual((final["status"], final["termination_reason"]), ("stopped", "launcher_exited"))
        self.assertEqual(final["guest_exit"], {"kind": "natural_wrapper_exit", "direct_status_observed": False})
        self.assertEqual([final["termination"][p]["returncode"] for p in ("launcher", "xvfb")], [0, 0])
        self.assertEqual(final["base_sysout_after"]["sha256"], PROFILE["source_sysout_sha256"])
        self.assertFalse(final["forced_stop"])
        self.assertFalse(final["wrapper_kill_escalated"])
        self.assertFalse(final["state_may_be_incomplete"])
        self.assertIsNone(final["guest_save_verified"])
        self.assertFalse(final["guest_persistence_verified"])
        self.assertEqual(hashlib.sha256(HARNESS.read_bytes()).hexdigest(), harness_sha)
        self.maxDiff = None
        self.assertEqual(parse_result(text), EXPECTED)
