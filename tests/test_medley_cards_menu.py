"""Opt-in native NoteCards read-only submenu and generated Sort oracle.

RUN_MEDLEY_CARDS_MENU=1 python3 -m unittest discover -s tests \
    -p test_medley_cards_menu.py -v
Requires the pinned local Medley release and private Xvfb harness tools.
"""

import json
import os
from pathlib import Path
import subprocess
import sys
import time
import unittest
import uuid


ROOT = next(p for p in Path(__file__).resolve().parents if (p / "scripts/medley-computer-use.py").is_file())
HARNESS = ROOT / "scripts/medley-computer-use.py"
APPS_HASH = "ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7"
GREET_HASH = "4fc7d5834b2e9c19923e6bba038ba7442c4f0e7caf330bfe10b9c15dca0f6933"
NOTE = '"{DSK}<state>notefiles>scratch.notefile"'

# No callbacks are replaced and no native menu action is called by the probe.
# Inspect card/window identity and descriptors from the native Sort generator.
PROBE = r'''(progn
(defvar *cm-note* nil)
(defvar *cm-first-sort* nil)
(defun cm-nf ()
  (or *cm-note*
      (setq *cm-note* (il::|NC.NoteFileFromFileName|
                         (il::u-case (il::mkatom (il::fullname
                           "{DSK}<state>notefiles>scratch.notefile")))))))
(defun cm-card-state (phase)
  (let* ((nf (cm-nf)) (cards (il:|NCP.AllCards| nf)))
    (with-open-file (s (format nil "{UNIX}/state/cm-~A.txt" phase)
                       :direction :output :if-exists :error)
      (format s "mode ~A ~A~%count ~D~%" (not (null (il::|NC.NoteFileOpenP| nf)))
              (not (null (il::|NC.ReadOnlyNoteFileP| nf))) (length cards))
      (dolist (card cards)
        (let ((w (il::|NC.FetchWindow| card)))
          (when (and w (il::openwp w))
            (format s "editor ~A ~A ~A ~A~%" (il:|NC.RetrieveTitle| card)
                    (eq card (il:windowprop w 'il:|NoteCardObject|))
                    (not (null (il::|NC.ReadOnlyCardP| card)))
                    (not (null (il:textprop (il:textstream w) 'il::txtreadonly)))))))
      (format s "complete~%"))))
(defun cm-tree (s menu items &optional (path ""))
  (loop for item in items for i from 1 for key = (format nil "~A~D" path i)
        do (format s "~A ~A ~S~%" key (car item) (cadr item))
           (let ((children (il::|\\MENUSUBITEMS| menu item)))
             (when children (cm-tree s menu children (concatenate 'string key "."))))))
(defun cm-sort-state (phase)
  (let* ((window (first (il:windowprop il::|NC.NoteCardsIconWindow| 'il::|FileBrowserWins|)))
         (browser (il:windowprop window 'il::filebrowser))
         (menu (il::fb.get.sort.menu browser))
         (*package* (find-package "INTERLISP")))
    (assert menu)
    (with-open-file (s (format nil "{UNIX}/state/cm-~A.txt" phase)
                       :direction :output :if-exists :error)
      (format s "same-menu ~A~%" (eq menu *cm-first-sort*))
      (unless *cm-first-sort* (setq *cm-first-sort* menu))
      (cm-tree s menu (il:fetch (il::menu il::items) il:of menu))
      (format s "complete~%"))))
(defun cm-close ()
  (il:|NC.CloseNoteFile| (cm-nf) nil t)
  (with-open-file (s "{UNIX}/state/cm-closed.txt" :direction :output :if-exists :error)
    (format s "~A~%complete~%" (not (null (il::|NC.NoteFileOpenP| (cm-nf))))))))
'''


def invoke(*args):
    result = subprocess.run([sys.executable, str(HARNESS), *map(str, args)], cwd=ROOT,
                            text=True, capture_output=True, timeout=40)
    if result.returncode:
        raise RuntimeError(f"{args}: {result.stderr}\n{result.stdout}")
    return json.loads(result.stdout)


@unittest.skipUnless(os.environ.get("RUN_MEDLEY_CARDS_MENU") == "1", "private Xvfb oracle opt-in")
class NoteCardsMenuOracle(unittest.TestCase):
    @staticmethod
    def stop_boot(session):
        if (ROOT / "build/medley-computer-use" / session / "current").is_file():
            invoke("stop", session)

    def boot(self, role, original=None):
        self.session = f"bind-cards-{uuid.uuid4().hex[:12]}-{role}"
        self.addCleanup(self.stop_boot, self.session)
        start = invoke("start", self.session, "--sysout", "apps")
        print(f"\nCards menu {role}: {self.session}/{start['generation']}", flush=True)
        self.assertEqual(start["sysout_evidence"], "verified-launch-plan")
        self.assertEqual(start["launch_plan"]["source_sysout_sha256"], APPS_HASH)
        self.assertEqual(start["launch_plan"]["greet_sha256"], GREET_HASH)
        self.guest = ROOT / "build/medley-computer-use" / self.session / start["generation"] / "guest"
        note_dir = self.guest / "notefiles"
        note_dir.mkdir()  # Before activation; no shipped NoteFiles copied.
        note = note_dir / "scratch.notefile"
        if original is not None:
            with note.open("xb") as stream:
                stream.write(original)
        self.press(1122, 589)
        self.focus()
        return note

    def mouse(self, x, y, button, phase, delay=.27):
        invoke("mouse", self.session, x, y, "--button", button, "--phase", phase)
        time.sleep(delay)

    def press(self, x, y, button=1):
        self.mouse(x, y, button, "down")
        self.mouse(x, y, button, "up", .35)

    def focus(self):
        self.press(325, 420)

    def capture(self, label):
        invoke("screenshot", self.session, label)

    def form(self, source):
        invoke("type", self.session, source)
        time.sleep(.4)

    def output(self, phase):
        deadline = time.monotonic() + 12
        while time.monotonic() < deadline:
            path = self.guest / f"cm-{phase}.txt"
            if path.is_file():
                rows = path.read_text(encoding="ascii").splitlines()
                if rows and rows[-1] == "complete":
                    return rows[:-1]
            time.sleep(.1)
        self.capture(f"failed-{phase}")
        self.fail(f"No complete observation {phase!r} in {self.session}")

    def natural_end(self):
        state = invoke("wait", self.session, "--timeout", 20)
        self.assertFalse(state["forced_stop"])
        self.assertFalse(state["state_may_be_incomplete"])
        self.assertEqual([state["termination"][p]["returncode"] for p in ("launcher", "xvfb")], [0, 0])
        self.assertEqual(state["base_sysout_after"]["sha256"], APPS_HASH)

    def cascade(self, row, leaf, label):
        for x, y in ((548, row), (595, row), (620, row), leaf):
            self.mouse(x, y, 1, "down")
        self.capture(label)
        self.mouse(*leaf, 1, "up", .6)

    def sort_tree(self, phase):
        self.press(546, 688)
        self.capture(phase)
        self.press(1019, 732)  # Dismiss, execute no Sort item.
        self.focus()
        self.form(f'(cm-sort-state "{phase}")')
        return self.output(phase)

    def test_read_only_open_controls_and_sort_column_regeneration(self):
        author = self.boot("author")
        self.form(f'(setq nf (il:|NC.CreateNoteFile| {NOTE} nil nil nil nil nil nil t nil t))')
        self.form('(progn (il:|NC.CloseNoteFile| nf nil t) (il:logout))')
        self.natural_end()
        original = author.read_bytes()
        self.assertTrue(original)
        reader = self.boot("reader", original)
        initial_files = {f.name: f.read_bytes() for f in reader.parent.iterdir()}
        self.assertEqual(initial_files, {reader.name: original})
        (self.guest / "cm-probe.lisp").write_text(PROBE, encoding="ascii")
        self.form('(with-open-file (s "{UNIX}/state/cm-probe.lisp") (eval (read s)))')

        self.press(78, 581)  # select the only row
        self.cascade(545, (650, 549), "read-only-leaf")
        self.capture("control-placement")
        self.press(783, 240)
        self.capture("toc-placement")
        self.press(700, 765)
        self.capture("toc-first-open")
        self.focus()  # dismiss any card-state prompt outside it
        self.focus()
        self.form('(cm-card-state "opened")')
        initial = ["mode T T", "count 5", "editor Table of Contents T T T"]
        self.assertCountEqual(self.output("opened"), initial)

        self.mouse(830, 230, 1, "down", .2)
        self.capture("new-cards-refused")
        self.mouse(830, 230, 1, "up", 1.1)
        self.focus()
        self.form('(cm-card-state "refused")')
        self.assertCountEqual(self.output("refused"), initial)

        self.mouse(921, 230, 2, "down")
        self.mouse(930, 257, 2, "down")
        self.capture("special-orphans-selected")
        self.mouse(930, 257, 2, "up")
        self.press(660, 500)
        self.capture("orphans-before-revert")
        self.press(721, 493)  # native Revert, not Save Changes
        self.focus()
        self.form('(cm-card-state "orphans")')
        self.assertCountEqual(self.output("orphans"), initial + ["editor Orphans T T T"])

        expected_before = ["same-menu NIL", "1 Name (QUOTE NAME)", "1.1 Decreasing version (QUOTE NAME)",
                           "1.2 Increasing version (QUOTE (NAME T))", "2 SIZE (QUOTE SIZE)",
                           "2.1 Decreasing (QUOTE SIZE)", "2.2 Increasing (QUOTE (SIZE T))",
                           "3 WRITEDATE (QUOTE WRITEDATE)", "3.1 Newer first (QUOTE WRITEDATE)",
                           "3.2 Older first (QUOTE (WRITEDATE T))", "4 AUTHOR (QUOTE AUTHOR)"]
        self.assertEqual(self.sort_tree("sort-before"), expected_before)
        self.cascade(675, (640, 680), "new-info-leaf")
        self.capture("info-options")
        self.press(328, 719)  # add Created
        self.press(433, 732)  # remove Author
        self.focus()
        self.form('(cm-sort-state "pending-columns")')
        self.assertEqual(self.output("pending-columns"), ["same-menu T", *expected_before[1:]])
        self.press(540, 675)  # primary Recompute applies the New Info choices
        expected_after = [*expected_before[:7], "3 CREATIONDATE (QUOTE CREATIONDATE)",
                          "3.1 Newer first (QUOTE CREATIONDATE)", "3.2 Older first (QUOTE (CREATIONDATE T))",
                          "4 WRITEDATE (QUOTE WRITEDATE)", "4.1 Newer first (QUOTE WRITEDATE)",
                          "4.2 Older first (QUOTE (WRITEDATE T))"]
        self.assertEqual(self.sort_tree("sort-after"), expected_after)
        self.form('(progn (cm-close) (il:logout))')
        self.natural_end()
        self.assertEqual(self.output("closed"), ["NIL"])
        self.assertEqual({f.name: f.read_bytes() for f in reader.parent.iterdir()}, initial_files)
        self.assertEqual(author.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
