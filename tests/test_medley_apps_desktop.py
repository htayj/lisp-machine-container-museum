"""Opt-in, private Xvfb oracle for the stock Medley apps desktop.

Run with RUN_MEDLEY_APPS_DESKTOP=1 python3 -m unittest discover \
    -s tests -p test_medley_apps_desktop.py
Requires the offline verified release and tools for medley-computer-use.py.
No shipped NoteFile is opened; all mutations are confined to one generation.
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
BASE_HASH = "ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7"
GREET_HASH = "4fc7d5834b2e9c19923e6bba038ba7442c4f0e7caf330bfe10b9c15dca0f6933"
# Ordered descriptor projection (not functions, Help prose, or graph geometry).
TREE_GROUPS = frozenset((
    "BackgroundMenuCommands", "WindowMenuCommands", "IconWindowMenuCommands",
    "NC.CardOpsItems", "NC.NoteFileOpsItems", "NC.OtherOpsItems", "NC.FileBrowserMenuItems",
    "NC.NoteFileIconOperationsMenuItems", "room", "button", "nc-icon-1", "nc-icon-2", "nc-icon-3",
    "nc-files-1-attach-3-1", "nc-files-sort", "notefile-controls", "text-title-left",
    "text-title-middle", "browser-title-left", "browser-title-middle", "text-charcodes",
))
EXPECTED_TREES = {
    "before": (166, "a0c28a4ddbfce028a3ed9af76b7346c38414777c36b3b8d209c19bb0a329dd9d"),
    "nc-active": (211, "d9d69ee7bfc0cb2a7c07c2ccb38da6e02d7be8e61c2f8e0be3f10866fbb8c41b"),
    "closed": (214, "2bb484a011bf39dac90f680196c0ade6577597c0a458886a99a793b3ff3b96f2"),
    "opened": (214, "f04b7842d20da8e47ca8ba1f44a0d6eb609c334cb2d64c620fa466c9bf218567"),
    "cards": (283, "e6570e921f7235a5247d2a41368f0d026f8279870a7141027b93cfddf7885231"),
    "rooms": (198, "af529c7b8ddd165cfd0c69a5585489c35df84f230a7230fe3c6a46853527156f"),
}


def projection(data):
    rows = [line for line in data.splitlines(keepends=True) if line.split("\t", 1)[0] in TREE_GROUPS]
    return len(rows), hashlib.sha256("".join(rows).encode("ascii")).hexdigest()

# Inspect materialized menu records and application registries. Never evaluate
# any menu action, submenu provider, or function encountered in these records.
PROBE = r'''(progn
(defun mad-value (x &optional (depth 0))
  (cond ((>= depth 18) :truncated)
        ((or (symbolp x) (stringp x) (numberp x)) x)
        ((functionp x) :function)
        ((and (consp x) (member (car x) '(lambda il::lambda il::nlambda))) :lambda)
        ((consp x) (cons (mad-value (car x) (1+ depth)) (mad-value (cdr x) (1+ depth))))
        (t :object)))
(defun mad-row (s group path label value)
  (let ((*package* (find-package "INTERLISP")) (*print-pretty* nil)
        (*print-length* nil) (*print-level* nil) (*print-base* 10))
    (format s "~A~C~A~C~S~C~S~%" group #\Tab path #\Tab (mad-value label) #\Tab (mad-value value))))
(defun mad-tree (s group items &optional menu (parent ""))
  (loop for item in items for i from 1 for path = (format nil "~A~D" parent i)
        for subs = (if menu (il::|\\MENUSUBITEMS| menu item)
                       (and (consp item) (cdr (assoc 'il::subitems (cdddr item)))))
        do (mad-row s group path (if (consp item) (car item) item)
                    (list (if (consp item) (cadr item) item)
                          (cond ((eq (car subs) 'il::popup) :popup) (subs :arrow))))
           (when subs (mad-tree s group (if (eq (car subs) 'il::popup) (cdr subs) subs)
                                menu (concatenate 'string path ".")))))
(defun mad-menu (s group m)
  (when (eq (il::typename m) 'il::menu)
    (mad-row s group "0" :menu
             (list (il:fetch (il::menu il::title) il:of m)
                   (il:fetch (il::menu il::whenselectedfn) il:of m)
                   (il:fetch (il::menu il::subitemfn) il:of m)))
    (unless (il:fetch (il::menu il::subitemfn) il:of m)
      (mad-tree s group (il:fetch (il::menu il::items) il:of m) m))))
(defun mad-window (s group w)
  (when (il::windowp w)
    (dolist (prop '(il::buttoneventfn il::rightbuttonfn il::copybuttoneventfn
                    il::dowindowcomfn il::windowentryfn il::passtomaincoms
                    il::tedit il::graph))
      (mad-row s group "0" prop (il:windowprop w prop)))
    (mad-menu s (concatenate 'string group "-title-left")
              (il:windowprop w 'il::|TitleBarLeftButtonMenu|))
    (mad-menu s (concatenate 'string group "-title-middle")
              (il:windowprop w 'il::|TitleBarMiddleButtonMenu|))
    (mad-menu s (concatenate 'string group "-tedit-menu") (il:windowprop w 'il::tedit.menu))
    (loop for m in (il:windowprop w 'il::menu) for i from 1
          do (mad-menu s (format nil "~A-~D" group i) m))))
(defun mad-dump (phase &optional nf text browser door)
  (with-open-file (s (format nil "{UNIX}/state/mad-~A.tsv" phase)
                     :direction :output :if-exists :error)
    (mad-row s "phase" "0" phase
             (list il:|Apps.NotecardsActivated| il:|Apps.RoomsActivated|
                   (and rooms:*current-room* (rooms::room-name rooms:*current-room*))))
    (dolist (v '(il::|BackgroundMenuCommands| il::|WindowMenuCommands| il::|IconWindowMenuCommands|
                 il::|NC.CardOpsItems| il::|NC.NoteFileOpsItems| il::|NC.OtherOpsItems|
                 il::|NC.FileBrowserMenuItems| il::|NC.NoteFileIconOperationsMenuItems|))
      (mad-tree s (symbol-name v) (symbol-value v)))
    (mad-row s "room" "0" :button-types
             (sort (loop for k being the hash-keys of rooms::*button-types* collect k) #'string-lessp))
    (dolist (w (il::openwindows))
      (let ((kind (il:windowprop w 'il::|Apps.BUTTON|)))
        (when kind
          (mad-row s "button" "0" kind
                   (list (il::button-label w) (il:windowprop w 'il::buttoneventfn)
                         (il:windowprop w 'il::rightbuttonfn))))))
    (when (and (boundp 'il::|NC.NoteCardsIconWindow|) (il::windowp il::|NC.NoteCardsIconWindow|))
      (let ((icon il::|NC.NoteCardsIconWindow|))
        (mad-window s "nc-icon" icon)
        (loop for w in (il:windowprop icon 'il::|FileBrowserWins|) for i from 1
              do (mad-window s (format nil "nc-files-~D" i) w)
                 (let ((fb (il:windowprop w 'il::filebrowser)))
                   (mad-row s "nc-files-selected" i :count (length (il::fb.selectedfiles fb t)))
                   (mad-menu s "nc-files-sort" (il::fb.get.sort.menu fb)))
                 (loop for a in (il::allattachedwindows w) for j from 1
                       do (mad-window s (format nil "nc-files-~D-attach-~D" i j) a)))))
    (when nf
      (unless (stringp nf)
        (mad-row s "notefile" "0" :open (not (null (il::|NC.NoteFileOpenP| nf)))))
      (let ((m (il::|NC.GetNoteFileMenu| nf)))
        (mad-menu s "notefile-controls" m)
        (when m (mad-window s "notefile-window" (il::wfrommenu m)))))
    (mad-window s "text" text)
    (when text
      (let* ((stream (il:textstream text))
             (rt (il:textprop stream 'il:readtable))
             (default il::tedit.readtable))
        (mad-row s "text-charcodes" "0" :deltas
                 (loop for code from 0 to 65535
                       for actual = (il:tedit.getfunction code rt)
                       for base = (il:tedit.getfunction code default)
                       unless (equal actual base) collect code))))
    (mad-window s "browser" browser)
    (mad-window s "door" door)
    (mad-row s "end" "0" :complete phase))))
'''


def invoke(*args):
    p = subprocess.run([sys.executable, str(HARNESS), *map(str, args)],
                       cwd=ROOT, text=True, capture_output=True, timeout=35)
    if p.returncode:
        raise RuntimeError(f"{args}: {p.stderr}\n{p.stdout}")
    return json.loads(p.stdout)


@unittest.skipUnless(os.environ.get("RUN_MEDLEY_APPS_DESKTOP") == "1", "offline apps oracle opt-in")
class AppsDesktopOracle(unittest.TestCase):
    def start_session(self, suffix=""):
        prefix = os.environ.get("MEDLEY_APPS_SESSION", f"med-apps-desktop-{uuid.uuid4().hex[:12]}")
        session = prefix + suffix
        start = invoke("start", session, "--sysout", "apps")
        self.addCleanup(self.finish, session)
        self.assertEqual(start["sysout_evidence"], "verified-launch-plan")
        self.assertEqual(start["launch_plan"]["source_sysout_sha256"], BASE_HASH)
        self.assertEqual(start["launch_plan"]["greet_sha256"], GREET_HASH)
        guest = ROOT / "build/medley-computer-use" / session / start["generation"] / "guest"
        (guest / "notefiles").mkdir()
        (guest / "mad-probe.lisp").write_text(PROBE, encoding="ascii")
        return session, guest

    def test_stock_desktop_dispatch(self):
        session, guest = self.start_session()

        def snap(label):
            return invoke("screenshot", session, label)

        def mouse(x, y, button=1, phase="click"):
            invoke("mouse", session, x, y, "--button", button, "--phase", phase)

        def press(x, y):
            mouse(x, y, phase="down")
            time.sleep(.25)
            mouse(x, y, phase="up")
            time.sleep(.35)

        def form(source):
            invoke("type", session, source)
            time.sleep(.4)

        def dump(phase, extra=""):
            form(f'(mad-dump "{phase}" {extra})')
            path = guest / f"mad-{phase}.tsv"
            for _ in range(40):
                if path.exists():
                    data = path.read_text(encoding="ascii")
                    if data.endswith(f':COMPLETE\t"{phase}"\n'):
                        self.assertEqual(projection(data), EXPECTED_TREES[phase], phase)
                        return set(data.splitlines())
                time.sleep(.2)
            snap(f"failed-{phase}")
            self.fail(f"missing/partial guest dump: {phase}")

        snap("startup")
        press(325, 420)
        form('(with-open-file (s "{UNIX}/state/mad-probe.lisp") (eval (read s)))')
        before = dump("before")
        self.assertIn('phase\t0\t"before"\t(NIL NIL NIL)', before)
        self.assertIn('BackgroundMenuCommands\t12\t"CLOS Browse Class"\t'
                      '((CLOS-BROWSER:BROWSE-CLASS) :ARROW)', before)
        self.assertFalse(any(line.startswith('nc-icon\t') for line in before))

        press(1122, 589)
        snap("notecards-active")
        press(325, 420)
        active = dump("nc-active")
        self.assertIn('phase\t0\t"nc-active"\t(T NIL NIL)', active)
        self.assertIn('nc-icon\t0\tBUTTONEVENTFN\t|NC.NoteCardsIconButtonEventFn|', active)

        # Create a closed file via the actual NoteFile menu. Press-and-hold the icon,
        # move to the primary Create row, and release to select it.
        mouse(675, 66, phase="down")
        time.sleep(.35)
        snap("notefile-ops")
        mouse(730, 104, phase="up")
        time.sleep(.35)
        filename = "{DSK}<state>notefiles>desktop.notefile"
        invoke("type", session, filename)
        invoke("key", session, "Return")
        time.sleep(2)
        press(783, 240)
        snap("notefile-closed")
        self.assertGreater((guest / "notefiles/desktop.notefile").stat().st_size, 0)
        press(325, 420)
        closed = dump("closed", f'"{filename}"')
        self.assertIn('notefile-controls\t1\t|New Cards|\t(NIL NIL)', closed)
        self.assertIn('notefile-controls\t0\t:MENU\t("desktop;1" NILL NIL)', closed)

        # Recompute, select the new row, then invoke FB Commands / Open.
        press(540, 675)
        press(78, 581)
        press(548, 545)
        time.sleep(1)
        snap("notefile-toc-placement")
        press(700, 765)
        time.sleep(.8)
        press(325, 420)
        form(f'(setq nf (il::|NC.NoteFileFromFileName| (il::u-case (il::mkatom (il::fullname "{filename}")))))')
        opened = dump("opened", "nf")
        self.assertIn('notefile\t0\t:OPEN\tT', opened)
        self.assertIn('nc-files-selected\t1\t:COUNT\t1', opened)
        # Card creation uses programmatic type-specific arguments and placement;
        # Text keyboard insertion then traverses the ordinary native editor.

        form('(setq tw (il:|NC.MakeNoteCard| (quote il:|Text|) nf "Desktop root" nil nil nil nil (il:createregion 650 410 310 190)))')
        press(672, 230)
        invoke("type", session, "Desktop probe text.")
        press(325, 420)
        form('(setq rc (il:windowprop tw (quote il:|NoteCardObject|)))')
        form('(setq bw (il:|NC.MakeNoteCard| (quote il:|Browser|) nf "Desktop browser" nil (list (quote il:rootcards) (list rc) (quote il:depth) 1) nil nil (il:createregion 650 100 340 245)))')
        snap("card-dispatch")
        press(325, 420)
        cards = dump("cards", "nf tw bw")
        self.assertIn('text\t0\tCOPYBUTTONEVENTFN\t|NC.CopyButtonEventFn|', cards)
        self.assertIn('browser\t0\tCOPYBUTTONEVENTFN\t|NC.CopyButtonEventFn|', cards)
        self.assertIn('text-charcodes\t0\t:DELTAS\tNIL', cards)
        form('(il:|NC.CheckpointNoteFile| nf)')
        form('(progn (il:|NC.CloseNoteFile| nf nil t) (il:logout))')
        self.assertGreater((guest / "notefiles/desktop.notefile").stat().st_size, 0)
        record = invoke("wait", session, "--timeout", 15)
        self.assertFalse(record["forced_stop"])
        self.assertFalse(record["state_may_be_incomplete"])

    def test_rooms_menu_switch_and_door_are_distinct(self):
        session, guest = self.start_session("-rooms")

        def stroke(x, y, button, phase):
            invoke("mouse", session, x, y, "--button", button, "--phase", phase)
            time.sleep(.27)

        def press(x, y):
            stroke(x, y, 1, "down")
            stroke(x, y, 1, "up")

        def form(source):
            invoke("type", session, source)
            time.sleep(.45)

        def snap(label):
            invoke("screenshot", session, label)

        def submenu(y):
            # XTEST reinjects down at the new position while the button is held;
            # settle at the intended leaf before releasing at the same point.
            for x, row in ((720, 320), (849, 312), (865, 312), (906, y)):
                stroke(x, row, 3, "down")
            stroke(906, y, 3, "up")

        press(1120, 640)
        snap("rooms-active")
        press(132, 445)
        form('(with-open-file (s "{UNIX}/state/mad-probe.lisp") (eval (read s)))')
        form('(mad-dump "rooms")')
        rooms = (guest / "mad-rooms.tsv").read_text(encoding="ascii")
        self.assertEqual(projection(rooms), EXPECTED_TREES["rooms"])
        self.assertEqual(rooms.splitlines()[0], 'phase\t0\t"rooms"\t(NIL T "Original")')
        form('(setq doorway-room (rooms:make-room "Desktop room"))')
        form('(rooms:go-to-room doorway-room)')
        snap("changed-room")
        submenu(226)
        snap("goto-choice")
        press(944, 193)
        snap("goto-result")
        press(132, 445)
        # This form can be accepted in the original Exec only if Go to Room
        # switched without a door. Save guest state as a second witness.
        form('(mad-dump "return")')
        data = (guest / "mad-return.tsv").read_text(encoding="ascii")
        self.assertEqual(data.splitlines()[0], 'phase\t0\t"return"\t(NIL T "Original")')
        self.assertEqual(projection(data), EXPECTED_TREES["rooms"])
        form('(rooms:go-to-room doorway-room)')
        submenu(408)  # child menu anchors on last selection this time
        snap("door-choice")
        press(944, 375)
        snap("door-types")
        press(1007, 162)
        press(750, 438)
        snap("door-installed")
        press(790, 398)
        snap("door-return")
        press(132, 445)
        form('(mad-dump "door-return")')
        data = (guest / "mad-door-return.tsv").read_text(encoding="ascii")
        self.assertEqual(data.splitlines()[0], 'phase\t0\t"door-return"\t(NIL T "Original")')
        self.assertEqual(projection(data), EXPECTED_TREES["rooms"])
        form('(il:logout)')
        record = invoke("wait", session, "--timeout", 15)
        self.assertFalse(record["forced_stop"])
        self.assertFalse(record["state_may_be_incomplete"])

    @staticmethod
    def finish(session):
        # stop is idempotent on an already-finalized generation.
        invoke("stop", session)


if __name__ == "__main__":
    unittest.main()
