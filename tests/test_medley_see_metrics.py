"""Opt-in FileBrowser See comparison: fresh stock Full vs private Courier metrics.

RUN_MEDLEY_SEE_METRICS=1 python3 -m unittest discover -v \
    -s tests -p test_medley_see_metrics.py
Requires the verified offline release and private Xvfb harness tools on PATH.
MEDLEY_SEE_METRICS_SOURCE may override the local public Medley source checkout.
"""

import hashlib
import os
from pathlib import Path
import subprocess
import time
import unittest
import uuid

from test_medley_filebrowser_operations import FULL, GREET, MAIKO, invoke
from test_medley_hardcopy import METRICS, METRICS_SHA, read_bounded


ROOT = Path(__file__).resolve().parents[1]
AREA = ROOT / "build/medley-computer-use"
ASCII = b"MUSEUM: read-only witness\nSecond ASCII line.\n"
FILE = "{DSK}<state>see-input>witness.txt;1"
# Narrow RGB8 samples of fixed guest text, excluding clocks, caret, and the
# printed DEFAULTFONT object address. Guest rows below also gate the result.
BITMAPS = {
    "stock-error": ("169x11+443+215", "45f0200c75e605aafa98579002483cba9194c63906c00e9de39b56fad40f2ed1"),
    "placement": ("275x31+8+7", "3aa8ec1ac7783c4729366504ee8b2216e228f0123cb24e641f25a768d066c5f3"),
    "viewer": ("255x48+407+630", "0855e7e2154084110acbb2fd24b58609f3f97028bbb3fd24a4400dc5aa2d224a"),
    "readonly": ("198x13+407+613", "04fa4b1fea2f1d0fde7854acf0959a06b5777f6b784e01b8593b2d591ad0c29e"),
}
VIEWER_ROWS = sorted([
    'window\tnew\t"See ' + FILE + '"\t(406 120 514 50)\tT',
    'window\tnew\tNIL\t(406 170 514 22)\tNIL',
    'attached\tNIL\t(406 170 514 22)',
    'text\tT\t' + FILE + '\t' + ' '.join(map(str, ASCII.replace(b'\n', b'\r'))),
])

# Read only native windows and document state; no direct call to See/TEdit and
# no replacement of handlers, default fonts, or TEDIT.FONTDEVICES.
PROBE = r'''(progn
(defparameter *see-browser*
  (il:filebrowser "{DSK}/state/see-input/*" nil (list 440 220 600 370)))
(defparameter *see-dirs* (il::fontdeviceprop 'il::postscript 'il::fontdirectories))
(defparameter *see-windows* nil)
(defun see-scope (enable)
  (il::fontdeviceprop 'il::postscript 'il::fontdirectories
     (if enable (list "{UNIX}/state/see-metrics/") *see-dirs*)))
(defun see-state (phase)
  (let* ((windows (il::openwindows))
         (b (il:windowprop *see-browser* 'il::filebrowser)))
    (when (string= phase "before") (setf *see-windows* (copy-list windows)))
    (with-open-file (s (format nil "{UNIX}/state/see-~A.tsv" phase)
                     :direction :output :if-exists :error)
      (format s "devices~C~S~%" #\Tab il::tedit.fontdevices)
      (let ((dirs (il::fontdeviceprop 'il::postscript 'il::fontdirectories)))
        (format s "dirs~C~A~%" #\Tab
                (cond ((equal dirs *see-dirs*) "original")
                      ((equal dirs '("{UNIX}/state/see-metrics/")) "private")
                      (t "unexpected"))))
      (dolist (item (il::fb.selectedfiles b t))
        (format s "selected~C~A~%" #\Tab (il::fb.fetchfilename item)))
      (dolist (w windows)
        (let ((ts (il::textstream w t)))
          (format s "window~C~A~C~S~C~S~C~A~%" #\Tab
                  (if (member w *see-windows* :test #'eq) "baseline" "new") #\Tab
                  (il:windowprop w 'il::title) #\Tab (il:windowprop w 'il::region) #\Tab
                  (not (null ts)))
          (when (and ts (not (member w *see-windows* :test #'eq)))
            (dolist (a (il::allattachedwindows w))
              (unless (eq a w)
                (format s "attached~C~S~C~S~%" #\Tab (il:windowprop a 'il::title)
                        #\Tab (il:windowprop a 'il::region))))
            (format s "text~C~A~C~A~C~{~D~^ ~}~%" #\Tab
                    (il::gettextprop ts 'il::readonly) #\Tab
                    (il::gettextprop ts 'il::filename) #\Tab
                    (loop for i from 1 to (il::tedit.nchars ts)
                          collect (il::tedit.nthcharcode ts i))))))
      (dolist (w *see-windows*)
        (unless (member w windows :test #'eq)
          (format s "lost~C~S~%" #\Tab (il:windowprop w 'il::title))))
      (write-line "complete" s))))
:see-ready)
'''


@unittest.skipUnless(os.environ.get("RUN_MEDLEY_SEE_METRICS") == "1",
                     "private FileBrowser See oracle opt-in")
class SeeMetricsOracle(unittest.TestCase):
    def test_stock_see_with_and_without_pinned_metrics(self):
        source = Path(os.environ.get("MEDLEY_SEE_METRICS_SOURCE", ROOT / "build/research/med-src/medley"))
        metrics = read_bounded(source / "fonts/medleypostscriptfonts" / METRICS, 6675)
        self.assertEqual((len(metrics), hashlib.sha256(metrics).hexdigest()), (6675, METRICS_SHA))
        suffix = uuid.uuid4().hex[:12]
        for role in ("control", "metrics"):
            session = f"deep-filing-{role}-{suffix}"
            with self.subTest(session=session):
                self.compare_arm(session, metrics if role == "metrics" else None)

    def compare_arm(self, session, metrics):
        session_path = AREA / session
        AREA.mkdir(parents=True, exist_ok=True)
        session_path.mkdir(mode=0o700)  # Do not reuse or stop anyone else's session.
        self.addCleanup(lambda: invoke("stop", session) if (session_path / "current").is_file() else None)
        start = invoke("start", session, "--sysout", "full")
        self.assertEqual(start["sysout_evidence"], "verified-launch-plan")
        plan = start["launch_plan"]
        self.assertEqual((plan["source_sysout_sha256"], plan["greet_sha256"], plan["maiko_sha256"]),
                         (FULL, GREET, MAIKO))
        self.assertEqual(plan["archive_sha256"],
                         "c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1")
        self.assertEqual(start["window"]["title"], "Medley")
        self.assertEqual(start["window"]["geometry"],
                         {"width": 1222, "height": 822, "x": 0, "y": 0, "screen": 0})
        run = session_path / start["generation"]
        guest = run / "guest"
        fixture = guest / "see-input" / "witness.txt"
        fixture.parent.mkdir(mode=0o700)
        fixture.write_bytes(ASCII)
        if metrics is not None:
            fonts = guest / "see-metrics"
            fonts.mkdir(mode=0o700)
            (fonts / METRICS).write_bytes(metrics)
        (guest / "see-probe.lisp").write_text(PROBE, encoding="ascii")

        def press(x, y):
            invoke("mouse", session, x, y, "--button", 1, "--phase", "down")
            time.sleep(.20)
            invoke("mouse", session, x, y, "--button", 1, "--phase", "up")
            time.sleep(.30)

        def type_text(text):
            invoke("type", session, text)

        def snap(label):
            shot = invoke("screenshot", session, label)
            self.assertEqual((shot["generation"], shot["window"]), (start["generation"], start["window"]))
            png = run / "captures" / Path(shot["png"]).name
            self.assertEqual(hashlib.sha256(png.read_bytes()).hexdigest(), shot["png_sha256"])
            if label in BITMAPS:
                geometry, digest = BITMAPS[label]
                rgb = subprocess.check_output(
                    [start["provenance"]["tools"]["magick"]["path"], str(png),
                     "-crop", geometry, "+repage", "-depth", "8", "RGB:-"], timeout=5)
                self.assertEqual(hashlib.sha256(rgb).hexdigest(), digest, label)

        def state(phase, dirs="original", viewer=False):
            press(325, 420)  # Focus Exec, outside the browser and viewer.
            type_text(f'(see-state "{phase}")')
            path = guest / f"see-{phase}.tsv"
            deadline = time.monotonic() + 10
            while time.monotonic() < deadline:
                if path.is_file():
                    data = read_bounded(path, 8192).decode("ascii")
                    if data.endswith("complete\n"):
                        header = ["devices\t(IL:DISPLAY IL:PDF)", f"dirs\t{dirs}", f"selected\t{FILE}"]
                        rows = data.splitlines()
                        self.assertEqual(rows[:3], header, phase)
                        baseline = sorted(r for r in rows[3:-1] if r.startswith("window\tbaseline\t"))
                        delta = sorted(r for r in rows[3:-1] if not r.startswith("window\tbaseline\t"))
                        self.assertEqual(delta, VIEWER_ROWS if viewer else [], phase)
                        return baseline
                time.sleep(.10)
            snap(f"missing-{phase}")
            self.fail(f"Missing complete {phase} probe in {session}")

        time.sleep(1)
        press(325, 420)
        type_text('(with-open-file (s "{UNIX}/state/see-probe.lisp") (eval (read s)))')
        time.sleep(.75)
        press(580, 312)  # Single synthetic ASCII row.
        snap("selected")
        before = state("before")
        if metrics is not None:
            type_text("(see-scope t)")
            self.assertEqual(state("scoped", dirs="private"), before)
        press(994, 340)  # Actual native See button in both fresh boots.
        if metrics is None:
            snap("stock-error")
            self.assertEqual(state("after"), before)
        else:
            snap("placement")
            # Let Medley track the placement outline before accepting it.
            invoke("mouse", session, 920, 679)
            time.sleep(.30)
            press(920, 679)
            snap("viewer")
            self.assertEqual(state("after", dirs="private", viewer=True), before)
            type_text("(see-scope nil)")
            self.assertEqual(state("restored", viewer=True), before)
            press(491, 654)  # Focus the first line of the viewer, then try inserting x.
            invoke("key", session, "x")
            snap("readonly")
            self.assertEqual(state("readonly", viewer=True), before)
        type_text("(il:logout)")
        final = invoke("wait", session, "--timeout", 20)
        self.assertEqual((final["status"], final["termination_reason"]), ("stopped", "launcher_exited"))
        self.assertFalse(final["forced_stop"])
        self.assertFalse(final["state_may_be_incomplete"])
        self.assertEqual(final["generation"], start["generation"])
        self.assertEqual(final["base_sysout_after"]["sha256"], FULL)
        self.assertEqual([final["termination"][p]["returncode"] for p in ("launcher", "xvfb")], [0, 0])
        self.assertEqual({p.name: read_bounded(p, len(ASCII)) for p in fixture.parent.iterdir()},
                         {fixture.name: ASCII})
