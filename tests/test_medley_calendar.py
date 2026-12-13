"""Opt-in M39 CALENDAR month grid and in-place navigation oracle.

RUN_MEDLEY_CALENDAR=1 python3 -m unittest discover -v -s tests -p test_medley_calendar.py
Requires the pinned local release and the private Medley Xvfb harness tools.
"""

import calendar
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
AREA = ROOT / "build/medley-computer-use"
PACKAGE = "medley-261130-635f9f8f_260319-9259716e"
RELEASE = ROOT / "build/research/medley-dist" / PACKAGE
MODULE = RELEASE / "medley/lispusers/CALENDAR.LCOM"
MODULE_SHA = "6700826e4ef547ddc14a0abdc0f8a66ff48bd9d7118b9971a55d512cd23357a2"
BASE_SHA = "895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b"
GREET_SHA = "73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034"

# Native window crops (no Exec or desktop) from the calibrated 1222x822 client.
# Verify the view and its controls before issuing any navigation click.
CROP = "504x417+632+296"
NEXT = (1083, 674)
PREVIOUS = (1015, 674)
PIXELS = {
    "feb-2000": "1f649d1acfdaa4d7bad99099f2f8072e5e30b97ac30b0d7d224c27a116acb423",
    "march-2000": "70d7e206831002f6c02749e763c6b099274efb01700b839e5b4f5058d28e59a9",
    "feb-2000-return": "42338b35988f5b2d500a31866f3de239b3abfcfd65b27236d12f0570f69a04a7",
    "feb-1900": "2b6fbac6c130f1eb41ad1542f4b5578b490d716d4b017569384f5cfc0734f3a0",
}

# No reminder actions. Read the exact native menu cells and window identity;
# do not execute any callback found in the records.
PROBE = r'''(progn
(defvar *mc-window* nil)
(defvar *mc-return* nil)
(defun mc-cold ()
  (with-open-file (s "{UNIX}/state/mc-cold.txt" :direction :output :if-exists :error)
    (format s "~S~%" (fboundp 'il::calendar))))
(defun mc-open (year)
  (setf *mc-return* (il::calendar 2 nil year))
  (setf *mc-window* (car il::calmonthlst)))
(defun mc-frame (phase)
  (let* ((w (car il::calmonthlst))
         (m (car (il:windowprop w 'il::menu)))
         (items (il:fetch (il::menu il::items) il:of m)))
    (with-open-file (s (format nil "{UNIX}/state/mc-~A.txt" phase)
                       :direction :output :if-exists :error)
      (format s "window ~S ~S ~D~%" (not (null (il::openwp w)))
              (eq w *mc-window*) (length il::calmonthlst))
      (format s "month ~D ~D return ~S~%" (il:windowprop w 'il::month\#)
              (il:windowprop w 'il::year\#) *mc-return*)
      (format s "version ~A~%" il::calendarversion)
      (format s "columns ~D~%" (il:fetch (il::menu il::menucolumns) il:of m))
      (loop for item in items for index from 0 do
        (cond ((>= index 38)
               (format s "control ~D ~A~%" index (car (last item))))
              ((numberp (car item))
               (format s "day ~D ~D ~D ~D~%" index (first item) (second item) (fourth item)))
              ((and (symbolp (car item)) (string= (symbol-name (car item)) " "))
               (format s "blank ~D~%" index))
              (t (error "Unexpected date-grid cell ~D" index))))
      (format s "complete~%"))))
(defun mc-close ()
  (il::closew *mc-window*)
  (with-open-file (s "{UNIX}/state/mc-closed.txt" :direction :output :if-exists :error)
    (format s "~S ~S~%" (not (null (il::openwp *mc-window*))) il::calmonthlst))))
'''


def digest(data):
    return hashlib.sha256(data).hexdigest()


@unittest.skipUnless(os.environ.get("RUN_MEDLEY_CALENDAR") == "1", "private Calendar oracle opt-in")
class CalendarOracle(unittest.TestCase):
    def invoke(self, action, *args):
        run = subprocess.run([sys.executable, str(HARNESS), action, self.session, *map(str, args)],
                             cwd=ROOT, text=True, capture_output=True, timeout=45)
        self.assertEqual(run.returncode, 0, f"{action} {self.session}: {run.stderr or run.stdout[-900:]}")
        record = json.loads(run.stdout)
        if action in ("type", "mouse"):
            self.assertEqual(record["result"], "dispatched")
        return record

    def stop_if_started(self):
        if (self.session_dir / "current").is_file():
            self.invoke("stop")

    def click(self, x, y):
        self.invoke("mouse", x, y, "--button", 1, "--phase", "down")
        time.sleep(.30)
        self.invoke("mouse", x, y, "--button", 1, "--phase", "up")
        time.sleep(.4)

    def form(self, source):
        self.invoke("type", source)
        time.sleep(.35)

    def await_output(self, name, tail="complete\n"):
        path = self.guest / f"mc-{name}.txt"
        deadline = time.monotonic() + 12
        while time.monotonic() < deadline:
            if path.is_file():
                text = path.read_text(encoding="ascii")
                if text.endswith(tail):
                    return text.splitlines()
            time.sleep(.2)
        self.invoke("screenshot", f"failed-{name}")
        self.fail(f"{self.session}: no complete {path.name}")

    def pixels(self, phase):
        record = self.invoke("screenshot", phase)
        self.assertEqual((record["session"], record["generation"]), (self.session, self.generation))
        self.assertEqual((record["width"], record["height"]), (1222, 822))
        png = (self.session_dir / self.generation / "captures" / record["png"]).read_bytes()
        self.assertEqual(digest(png), record["png_sha256"])
        rgb = subprocess.check_output([self.magick, "png:-", "-crop", CROP, "+repage", "-alpha", "off",
                                       "-depth", "8", "rgb:-"], input=png, timeout=10)
        return digest(rgb)

    def month(self, phase, year, month, start, count):
        actual = self.pixels(phase)
        self.assertEqual(actual, PIXELS[phase], f"{self.session}: {phase} native month crop")
        self.click(150, 300)  # Visible Exec area above the month window.
        self.form(f'(mc-frame "{phase}")')
        expected = ["window T T 1", f"month {month} {year} return 2",
                    "version Calendar  Version 2.1", "columns 7"]
        expected.extend(f"day {i} {i - start + 1} {month} {year}" if start <= i < start + count
                        else f"blank {i}" for i in range(38))
        expected.extend(f"control {i} {name}" for i, name in enumerate(("OUCH", "OPTIONS", "PREV", "NEXT"), 38))
        self.assertEqual(self.await_output(phase), [*expected, "complete"])
        return actual

    def test_calendar_february_grid_and_left_month_navigation(self):
        self.assertEqual(digest(MODULE.read_bytes()), MODULE_SHA)
        self.session = f"idx-calendar-{uuid.uuid4().hex[:12]}"
        AREA.mkdir(parents=True, exist_ok=True)
        self.session_dir = AREA / self.session
        self.session_dir.mkdir(mode=0o700)
        self.addCleanup(self.stop_if_started)
        run = self.invoke("start", "--sysout", "full")
        self.generation = run["generation"]
        self.guest = self.session_dir / self.generation / "guest"
        self.magick = run["provenance"]["tools"]["magick"]["path"]
        print(f"\nCalendar: {self.session}/{self.generation}", flush=True)
        self.assertEqual(run["sysout_evidence"], "verified-launch-plan")
        self.assertEqual(run["launch_plan"]["release"], PACKAGE)
        self.assertEqual(run["launch_plan"]["source_sysout_sha256"], BASE_SHA)
        self.assertEqual(run["launch_plan"]["greet_sha256"], GREET_SHA)
        (self.guest / "mc-probe.lisp").write_text(PROBE, encoding="ascii")
        self.click(150, 300)
        self.form('(with-open-file (s "{UNIX}/state/mc-probe.lisp") (eval (read s)))')
        self.form('(mc-cold)')
        self.assertEqual(self.await_output("cold", "\n"), ["NIL"])
        self.form('(il:load "{MEDLEY}/lispusers/CALENDAR.LCOM")')
        # Use the documented reminder-directory variable to bypass its first
        # call prompt. This is a private guest directory; no reminder is loaded.
        self.form('(setq il::caldefaulthost&dir "{DSK}<state>")')
        # Documented placement preference; preserve stock size and avoid Exec overlap.
        self.form("(setq il::calmonthdefaultregion '(630 85 500 400))")
        self.form('(mc-open 2000)')
        leap = self.month("feb-2000", 2000, 2, 2, 29)
        self.click(*NEXT)
        march = self.month("march-2000", 2000, 3, 3, 31)
        self.assertNotEqual(march, leap)
        self.click(*PREVIOUS)
        self.month("feb-2000-return", 2000, 2, 2, 29)
        self.form('(mc-close)')
        self.assertEqual(self.await_output("closed", "\n"), ["NIL NIL"])
        self.form('(mc-open 1900)')
        # DAYSIN gets the century exception right; DAYOF's installed month
        # layout is one column earlier than the proleptic Gregorian reference.
        self.assertEqual((calendar.weekday(1900, 2, 1) + 1) % 7, 4)
        common = self.month("feb-1900", 1900, 2, 3, 28)
        self.assertNotEqual(common, leap)
        self.form('(il:logout)')
        final = self.invoke("wait", "--timeout", 20)
        self.assertEqual((final["status"], final["termination_reason"]), ("stopped", "launcher_exited"))
        self.assertEqual([final["termination"][name]["returncode"] for name in ("launcher", "xvfb")], [0, 0])
        self.assertFalse(final["forced_stop"])
        self.assertFalse(final["state_may_be_incomplete"])
        self.assertEqual(final["base_sysout_after"]["sha256"], BASE_SHA)
        self.assertEqual(digest(MODULE.read_bytes()), MODULE_SHA)
