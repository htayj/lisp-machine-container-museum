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


EXPECTED_NATIVE_MENUS = {
    "closed-operations": (13, "5259da7e10648583aad6981c0c2e3858fe62dc70ac70d8e3531b58bc88411e00"),
    "open-operations": (6, "110d8d1f77726bc3e1474ceaf38e0d12d58eef7c9659e0662cf35408768f426f"),
    "card-type-picker": (10, "bd3733d14ed1346023c360d494a7f0e4532ad7dd05f3614e4ac98b166a5a44e7"),
    "special-card-picker": (4, "8f5015c7a2a21e2b27c8b6a70715cb203c8cc8c74209c0fcff1f67d83d2fee91"),
    "browser-patterns": (4, "f6dad6bc7767109606051b9e552c6d6af74ed6be1d3717cbb4d12a9c44a251e5"),
    "browser-body-right": (25, "cac34e68221fbccbb3e4a77e662627aa7907d5da2d577d99d8bc797daf8c5966"),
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
    (mad-row s "end" "0" :complete phase)))

(defvar *mad-events* nil)
(defvar mad-original)
(defvar mad-room-window)
(defun mad-record (phase rows)
  (with-open-file (s (format nil "{UNIX}/state/mad-~A.tsv" phase)
                     :direction :output :if-exists :error)
    (loop for (label value) in rows for i from 1 do (mad-row s phase i label value))
    (mad-row s "end" "0" :complete phase)))
(defun mad-room-event (tag room)
  (push (list tag (rooms:room-name room)
              (rooms:room-name rooms:*current-room*)
              (not (null (member mad-room-window (rooms::all-windows))))
              (not (null (rooms:find-placement mad-room-window mad-original))))
        *mad-events*))
(defun mad-room-probe ()
  (let* ((mad-original rooms:*current-room*)
         (mad-room-window (il:createw (il:createregion 150 470 120 80) "Desktop sentinel"))
         (target (rooms:make-room "Trace target"))
         (original-tty (il:tty.process))
         (fault nil) (exit-fault nil) (entry-fault nil) (busy nil) (round-trip nil)
         (*mad-events* nil)
         (rooms:*room-exit-functions*
           (cons #'(lambda (room) (mad-room-event :exit room)
                   (when (eq fault :exit) (throw 'mad-hook-fault :exit)))
                 rooms:*room-exit-functions*))
         (rooms:*room-entry-functions*
           (cons #'(lambda (room) (mad-room-event :entry room)
                   (when (eq fault :entry) (throw 'mad-hook-fault :entry)))
                 rooms:*room-entry-functions*)))
    (declare (special mad-original mad-room-window))
    (il:openw mad-room-window)
    ;; The caller owns the actual monitor; the native async worker must not enter.
    (il:obtain.monitorlock rooms::*monitor-lock*)
    (unwind-protect
        (progn (il:process.result (rooms:go-to-room target) t)
               (setq busy (list (eq mad-original rooms:*current-room*) (null *mad-events*))))
      (il:release.monitorlock rooms::*monitor-lock*))
    ;; Catch a synthetic nonlocal exit outside the real worker, not inside the hook.
    (setq fault :exit)
    (catch 'mad-hook-fault (rooms::go-to-room-process (list target)))
    (setq exit-fault (list (eq mad-original rooms:*current-room*)
                           (not (null (member mad-room-window (rooms::all-windows))))))
    (setq fault :entry)
    (catch 'mad-hook-fault (rooms::go-to-room-process (list target)))
    (setq entry-fault (list (eq target rooms:*current-room*)
                            (not (null (member mad-room-window (rooms::all-windows))))))
    (setq fault nil)
    (let ((placement (rooms:find-placement mad-room-window mad-original)))
      (rooms::go-to-room-process (list mad-original :no-update t))
      (setq round-trip (list (eq mad-original rooms:*current-room*)
                             (eq placement (rooms:find-placement mad-room-window mad-original))
                             (not (null (member mad-room-window (rooms::all-windows))))
                             (eq original-tty (il:tty.process)))))
    (il:closew mad-room-window)
    (mad-record "room-order" (append (list (list :busy busy) (list :exit-fault exit-fault)
                                           (list :entry-fault entry-fault) (list :retry round-trip))
                                     (loop for (tag . state) in (nreverse *mad-events*)
                                           collect (list tag state))))))

(defvar *mad-door-events* nil)
(defun mad-door-exit (room)
  (push (rooms:room-name room) *mad-door-events*))
(defun mad-door-watch ()
  (setq *mad-door-events* nil)
  (push 'mad-door-exit rooms:*room-exit-functions*))
(defun mad-door-finish ()
  (setq rooms:*room-exit-functions* (remove 'mad-door-exit rooms:*room-exit-functions*))
  (mad-record "door-transitions"
    (list (list :departed (reverse *mad-door-events*))
          (list :arrived (rooms:room-name rooms:*current-room*)))))

(defvar *mad-button-actions* 0)
(defvar *mad-button-states* nil)
(defvar *mad-button-window* nil)
(defun mad-button-event (w)
  (push (list (not (null (il:mousestate il:middle)))
              (not (null (rooms::copy-key-down-p)))
              (not (null (rooms::edit-key-down-p))))
        *mad-button-states*)
  (rooms::bw-buttoneventfn w))
(defun mad-make-button ()
  (setq *mad-button-actions* 0 *mad-button-states* nil)
  (setq *mad-button-window*
        (rooms::make-button-window
          (rooms::make-button :text "Scratch gesture" :type :door
                              :action '(incf *mad-button-actions*))
          (il:createposition 750 355)))
  (il:windowprop *mad-button-window* 'il::buttoneventfn 'mad-button-event))
(defun mad-button-results (phase)
  (mad-record phase (list (list :actions *mad-button-actions*)
                          (list :states (reverse *mad-button-states*)))))

(defvar *mad-activation* nil)
(defun mad-activation (phase)
  (let* ((docs (loop for w in (il::openwindows)
                     when (eq (il:windowprop w 'il::|Apps.BUTTON|) 'il::doc) collect w))
         (features (loop for w in (il::openwindows)
                         when (eq (il:windowprop w 'il::|Apps.BUTTON|) 'il::feature)
                         collect (il::button-label w)))
         (menu (loop for x in il::|BackgroundMenuCommands|
                     when (member (car x) '("Rooms" il::|NoteCards|) :test #'equal) collect (car x)))
         (icon (when (boundp 'il::|NC.NoteCardsIconWindow|) il::|NC.NoteCardsIconWindow|))
         (browser (and icon (il:windowprop icon 'il::|FileBrowserWins|))))
    (mad-record phase (list (list :flags (list il:|Apps.RoomsActivated| il:|Apps.NotecardsActivated|))
                            (list :features features) (list :docs (length docs)) (list :menu menu)
                            (list :browser-count (length browser))
                            (list :same-docs (and *mad-activation* (null (set-exclusive-or docs (first *mad-activation*)))))
                            (list :same-room (and *mad-activation* (eq (second *mad-activation*) rooms:*current-room*)))
                            (list :same-icon (and icon (eq icon (third *mad-activation*))))
                            (list :same-browser (and browser (equal browser (fourth *mad-activation*))))))
    (setq *mad-activation* (list docs rooms:*current-room* icon browser))))
(defvar *mad-original-infilep* nil)
(defvar *mad-misses* 0)
(defun mad-missing-file (name &rest args)
  (if (and (stringp name) (search "notecards>system>NOTECARDS" name :test #'char-equal))
      (progn (incf *mad-misses*) nil)
      (apply *mad-original-infilep* name args)))
(defun mad-activate-repeats ()
  (let ((*mad-original-infilep* (symbol-function 'il:infilep)) (*mad-misses* 0))
    (unwind-protect
        (progn
          (setf (symbol-function 'il:infilep) #'mad-missing-file)
          (let ((result (il::|Apps.SetUpNOTECARDSDIRECTORIES|)))
            (mad-record "missing-directory" (list (list :setup result) (list :misses *mad-misses*)))))
      (setf (symbol-function 'il:infilep) *mad-original-infilep*)))
  (il:|Apps.ActivateRooms|)
  (il:|Apps.InitNotecards|)
  (mad-activation "repeat"))

(defvar *mad-fail* nil)
(defvar *mad-card* nil)
(defvar *mad-menu-fn* nil)
(defvar *mad-observed* nil)
(defun mad-observe-menu (menu &rest args)
  (when (eq (il::typename menu) 'il::menu)
    (push menu *mad-observed*))
  (apply *mad-menu-fn* menu args))
(defun mad-menus-start ()
  (setq *mad-menu-fn* (symbol-function 'il:menu) *mad-observed* nil)
  (setf (symbol-function 'il:menu) #'mad-observe-menu)
  nil)
(defun mad-menus-end (phase)
  (setf (symbol-function 'il:menu) *mad-menu-fn*)
  (with-open-file (s (format nil "{UNIX}/state/mad-~A.tsv" phase)
                     :direction :output :if-exists :error)
    (loop for menu in (reverse *mad-observed*) for i from 1
          do (mad-menu s (format nil "menu-~D" i) menu))
    (mad-row s "end" "0" :complete phase)))
(defun mad-count-cards (phase nf)
  (mad-record phase (list (list :cards (length (il::|NCP.AllCards| nf)))
                          (list :open (not (null (il::|NC.NoteFileOpenP| nf)))))))
(defun mad-utility-callback (nf item)
  (declare (ignore nf item))
  nil)
(defun mad-add-utility (nf)
  (il::|NC.NoteFileProp| nf 'il::|NoteFileIconMiddleButtonItems|
                       '(("Scratch utility" mad-utility-callback))))
(defvar *mad-promptprint* nil)
(defvar *mad-read-only-object* nil)
(defvar *mad-rejected-keys* 0)
(defun mad-observe-prompt (stream message &rest args)
  (when (and (equal message "Text is read only--aborted")
             (eq (il::textobj stream t) *mad-read-only-object*))
    (incf *mad-rejected-keys*))
  (apply *mad-promptprint* stream message args))
(defun mad-arm-read-only (w)
  (setq *mad-promptprint* (symbol-function 'il::tedit.promptprint)
        *mad-read-only-object* (il::textobj (il:textstream w) t)
        *mad-rejected-keys* 0)
  (setf (symbol-function 'il::tedit.promptprint) #'mad-observe-prompt)
  (il::|NC.MakeTEditReadOnly| w))
(defun mad-text (phase w &optional rejected)
  (let* ((stream (il:textstream w)) (pos (il:getfileptr stream))
         (contents (unwind-protect
                       (progn (il:setfileptr stream 0)
                              (coerce (loop repeat (il:geteofptr stream)
                                            collect (code-char (il:bin stream))) 'string))
                     (il:setfileptr stream pos))))
    (mad-record phase (append (list (list :read-only (il:textprop stream 'il::txtreadonly))
                                    (list :text contents))
                              (when rejected (list (list :rejected rejected)))))))
(defun mad-disarm-read-only (w)
  (setf (symbol-function 'il::tedit.promptprint) *mad-promptprint*)
  (mad-text "text-read-only" w *mad-rejected-keys*))
(defun mad-make (card &rest args)
  (setq *mad-card* card)
  (push :make *mad-events*)
  (if *mad-fail* (il::error!)
      (apply #'il::|NC.MakeTEditCard| card args)))
(defun mad-edit (card &rest args)
  (push (list :edit (eq card *mad-card*)) *mad-events*)
  (if *mad-fail* (il::error!)
      (apply #'il::|NC.BringUpTEditCard| card (subseq args 0 2))))
(defvar *mad-obtain* nil)
(defvar *mad-release* nil)
(defun mad-obtain (card part)
  (let ((result (funcall *mad-obtain* card part)))
    (push (list :obtain part (not (null result))) *mad-events*)
    result))
(defun mad-release (card part)
  (push (list :release part) *mad-events*)
  (funcall *mad-release* card part))
(defun mad-card-faults (nf)
  (let ((type 'il::|Desktop Scratch Text|)
        (*mad-events* nil) (*mad-fail* t) (*mad-card* nil)
        (region (il:createregion 650 410 310 190)))
    (il::|NC.AddCardType| type 'il:|Text|
      '((il::|MakeFn| mad-make) (il::|EditFn| mad-edit)) nil nil nil nil t)
    (let* ((failed (il:|NC.MakeNoteCard| type nf "Failure" nil nil nil nil region))
           (make-result (list (null failed) (il:fetch (il::|Card| il::|Status|) il:of *mad-card*)
                              (not (null (il::|NC.ActiveCardP| *mad-card*))))))
      (setq *mad-fail* nil)
      (let ((w (il:|NC.MakeNoteCard| type nf "Retry target" nil nil nil nil region)))
        (il::|NC.CheckpointNoteFile| nf)
        (il::|NC.QuitCard| w t t)
        (setq *mad-fail* t)
        (let* ((*mad-obtain* (il:fetch (il::|NoteFile| il::|ObtainWritePermissionFn|) il:of nf))
               (*mad-release* (il:fetch (il::|NoteFile| il::|ReleaseWritePermissionFn|) il:of nf))
               (edit (unwind-protect
                         (progn
                           (il:replace (il::|NoteFile| il::|ObtainWritePermissionFn|) il:of nf il:with 'mad-obtain)
                           (il:replace (il::|NoteFile| il::|ReleaseWritePermissionFn|) il:of nf il:with 'mad-release)
                           (il:|NC.EditNoteCard| *mad-card* nil region))
                       (il:replace (il::|NoteFile| il::|ObtainWritePermissionFn|) il:of nf il:with *mad-obtain*)
                       (il:replace (il::|NoteFile| il::|ReleaseWritePermissionFn|) il:of nf il:with *mad-release*)))
               (edit-result (list (null edit) (il:fetch (il::|Card| il::|Status|) il:of *mad-card*)
                                  (not (null (il::|NCP.CardWindow| *mad-card*))))))
          (setq *mad-fail* nil)
          (let ((retry (il:|NC.EditNoteCard| *mad-card* nil region)))
            (mad-record "card-faults"
              (list (list :failed-make make-result) (list :failed-edit edit-result)
                    (list :retry (and (il::windowp retry)
                                 (eq *mad-card* (il:windowprop retry 'il::|NoteCardObject|))))
                    (list :calls (reverse *mad-events*)))))))))))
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

        def stroke(x, y, button=1, release=None):
            mouse(x, y, button, "down")
            time.sleep(.25)
            mouse(*(release or (x, y)), button, "up")
            time.sleep(.35)

        press = stroke

        def form(source):
            invoke("type", session, source)
            time.sleep(.4)

        def dump(phase, extra=""):
            form(f'(mad-dump "{phase}" {extra})')
            # The exhaustive card readtable scan can outlast the ordinary
            # trace budget on a loaded host. Compare only completed evidence.
            data = self.trace(session, guest, phase, timeout=45 if phase == "cards" else 12)
            self.assertEqual(projection(data), EXPECTED_TREES[phase], phase)
            return set(data.splitlines())

        def menu_witness(label, trigger):
            press(325, 420)
            form('(mad-menus-start)')
            trigger()
            time.sleep(.4)
            snap(label)
            press(1020, 740)  # outside the popup, never select a mutating leaf
            press(325, 420)
            form(f'(mad-menus-end "{label}")')
            rows = self.trace(session, guest, label).splitlines(keepends=True)[:-1]
            if label in EXPECTED_NATIVE_MENUS:
                self.assertEqual((len(rows), hashlib.sha256("".join(rows).encode("ascii")).hexdigest()),
                                 EXPECTED_NATIVE_MENUS[label], rows)
            return rows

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
        menu_witness("closed-operations", lambda: stroke(870, 211, 1))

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
        form('(mad-count-cards "before-cancel" nf)')
        stroke(830, 230, release=(1020, 350))
        press(325, 420)
        form('(mad-count-cards "after-off-item" nf)')
        menu_witness("card-type-picker", lambda: stroke(830, 230, 2))
        menu_witness("special-card-picker", lambda: stroke(918, 230, 2))
        menu_witness("open-operations", lambda: stroke(870, 211, 1))
        menu_witness("browser-patterns", lambda: form('(il::|NC.FileBrowserMenu| il::|NC.NoteCardsIconWindow|)'))
        noted = menu_witness("noticed-open-files", lambda: form(
            "(il::|NC.NoticedNoteFileNamesMenu| t 'il::open nil nil)"))
        self.assertEqual([row.split("\t")[2] for row in noted],
                         [':MENU', ':OBJECT', ':OBJECT', '"-- Other NoteFile --"'])
        self.assertIn('>DESKTOP.NOTEFILE;1|', noted[1])
        self.assertIn('>desktop.notefile;1|', noted[2])
        form('(mad-add-utility nf)')
        utilities = menu_witness("notefile-utilities", lambda: stroke(870, 211, 2))
        self.assertEqual([row.split("\t")[2] for row in utilities],
                         [':MENU', '|Full File Name|', '|File Capacity|', '"Scratch utility"'])
        form('(mad-count-cards "after-cancel" nf)')
        for label in ("before-cancel", "after-off-item", "after-cancel"):
            self.check_rows(session, guest, label, (':CARDS\t5', ':OPEN\tT'))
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
        menu_witness("browser-body-right", lambda: stroke(899, 550, 3))
        outside = menu_witness("browser-title-right", lambda: stroke(900, 460, 3))
        self.assertTrue(any('\t|Move|\t' in row for row in outside), outside)
        self.assertFalse(any('Editor Menu' in row for row in outside), outside)
        form('(mad-text "text-write" tw)')
        self.check_rows(session, guest, "text-write", (':READ-ONLY\tNIL', ':TEXT\t"Desktop probe text."'))
        form('(mad-arm-read-only tw)')
        press(672, 230)
        # A rejected character flashes the prompt before the editor yields.
        # One character suffices to test rejection without queuing aborts.
        invoke("type", session, "X")
        time.sleep(1)
        snap("text-read-only")
        press(325, 420)
        press(325, 420)
        form('(mad-disarm-read-only tw)')
        self.check_rows(session, guest, "text-read-only", (
            ':READ-ONLY\tT', ':TEXT\t"Desktop probe text."', ':REJECTED\t1',
        ))
        form('(il:|NC.CheckpointNoteFile| nf)')
        form('(progn (il:|NC.CloseNoteFile| nf nil t) (il:logout))')
        self.assertGreater((guest / "notefiles/desktop.notefile").stat().st_size, 0)
        self.check_logout(session)

    def test_card_fault_releases_only_edit_permissions(self):
        session, guest = self.start_session("-fault")

        def form(source):
            invoke("type", session, source)
            time.sleep(.4)

        def press(x, y):
            invoke("mouse", session, x, y, "--button", 1, "--phase", "down")
            time.sleep(.25)
            invoke("mouse", session, x, y, "--button", 1, "--phase", "up")
            time.sleep(.4)

        invoke("screenshot", session, "fault-start")
        press(1122, 589)
        press(325, 420)
        form('(with-open-file (s "{UNIX}/state/mad-probe.lisp") (eval (read s)))')
        form('(setq nf (il:|NC.CreateNoteFile| "{DSK}<state>notefiles>fault.notefile" nil nil nil nil nil nil t nil t))')
        form('(mad-card-faults nf)')
        self.check_rows(session, guest, "card-faults", (
            ':FAILED-MAKE\t(T DELETED NIL)', ':FAILED-EDIT\t(T ACTIVE NIL)',
            ':RETRY\tT', ':CALLS\t(:MAKE :MAKE (:OBTAIN SUBSTANCE T) (:OBTAIN TOLINKS T) '
            '(:OBTAIN GLOBALTOLINKS T) (:OBTAIN PROPLIST T) (:EDIT T) (:RELEASE SUBSTANCE) '
            '(:RELEASE TOLINKS) (:RELEASE GLOBALTOLINKS) (:RELEASE PROPLIST) (:EDIT T))',
        ))
        invoke("screenshot", session, "card-fault-retry")
        press(325, 420)
        form('(progn (il:|NC.CloseNoteFile| nf nil t) (il:logout))')
        self.check_logout(session)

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
        rooms = self.trace(session, guest, "rooms")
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
        data = self.trace(session, guest, "return")
        self.assertEqual(data.splitlines()[0], 'phase\t0\t"return"\t(NIL T "Original")')
        self.assertEqual(projection(data), EXPECTED_TREES["rooms"])
        form('(mad-door-watch)')
        form('(rooms:go-to-room doorway-room)')
        submenu(408)  # child menu anchors on last selection this time
        snap("door-choice")
        press(944, 375)
        snap("door-types")
        press(1007, 162)
        press(750, 438)
        snap("door-installed")
        stroke(790, 398, 1, "down")
        stroke(920, 430, 1, "up")
        snap("door-cancelled")
        press(790, 398)
        snap("door-return")
        press(132, 445)
        form('(mad-dump "door-return")')
        data = self.trace(session, guest, "door-return")
        self.assertEqual(data.splitlines()[0], 'phase\t0\t"door-return"\t(NIL T "Original")')
        self.assertEqual(projection(data), EXPECTED_TREES["rooms"])
        form('(mad-door-finish)')
        self.check_rows(session, guest, "door-transitions", (
            ':DEPARTED\t("Original" "Desktop room")', ':ARRIVED\t"Original"',
        ))
        form('(mad-room-probe)')
        self.check_rows(session, guest, "room-order", (
            ':BUSY\t(T T)', ':EXIT-FAULT\t(T T)', ':ENTRY-FAULT\t(T NIL)',
            ':RETRY\t(T T T T)', ':EXIT\t("Original" "Original" T NIL)',
            ':EXIT\t("Original" "Original" T NIL)',
            ':ENTRY\t("Trace target" "Original" NIL T)',
            ':EXIT\t("Trace target" "Trace target" NIL T)',
            ':ENTRY\t("Original" "Trace target" NIL T)',
        ))
        snap("room-order-retry")
        form('(mad-make-button)')
        snap("scratch-button")
        stroke(785, 398, 2, "down")
        stroke(785, 398, 2, "up")
        press(132, 445)
        form('(mad-button-results "plain-middle")')
        self.check_rows(session, guest, "plain-middle", (
            ':ACTIONS\t1', ':STATES\t((T NIL NIL))',
        ))
        press(785, 398)
        press(132, 445)
        form('(mad-button-results "plain-left")')
        self.check_rows(session, guest, "plain-left", (
            ':ACTIONS\t2', ':STATES\t((T NIL NIL) (NIL NIL NIL))',
        ))
        invoke("gesture", session, 785, 398, "--key", "Shift_L", "--button", 1, "--hold", .25)
        press(132, 445)
        form('(mad-button-results "shift-left")')
        self.check_rows(session, guest, "shift-left", (
            ':ACTIONS\t3', ':STATES\t((T NIL NIL) (NIL NIL NIL) (NIL T NIL))',
        ))
        form('(il:closew *mad-button-window*)')
        form('(mad-activation "rooms-first")')
        self.check_rows(session, guest, "rooms-first", (
            ':FLAGS\t(T NIL)', ':FEATURES\t("NOTECARDS")', ':DOCS\t5', ':MENU\t("Rooms")',
            ':BROWSER-COUNT\t0', ':SAME-DOCS\tNIL', ':SAME-ROOM\tNIL',
            ':SAME-ICON\tNIL', ':SAME-BROWSER\tNIL',
        ))
        press(1122, 589)
        snap("both-activated")
        press(132, 445)
        form('(mad-activation "both")')
        self.check_rows(session, guest, "both", (
            ':FLAGS\t(T T)', ':FEATURES\tNIL', ':DOCS\t5', ':MENU\t("Rooms" |NoteCards|)',
            ':BROWSER-COUNT\t1', ':SAME-DOCS\tT', ':SAME-ROOM\tT',
            ':SAME-ICON\tNIL', ':SAME-BROWSER\tNIL',
        ))
        form('(mad-activate-repeats)')
        self.check_rows(session, guest, "missing-directory", (':SETUP\tNIL', ':MISSES\t6'))
        self.check_rows(session, guest, "repeat", (
            ':FLAGS\t(T T)', ':FEATURES\tNIL', ':DOCS\t5', ':MENU\t("Rooms" |NoteCards|)',
            ':BROWSER-COUNT\t2', ':SAME-DOCS\tT', ':SAME-ROOM\tT',
            ':SAME-ICON\tT', ':SAME-BROWSER\tNIL',
        ))
        form('(il:logout)')
        self.check_logout(session)

    def check_logout(self, session):
        record = invoke("wait", session, "--timeout", 15)
        self.assertFalse(record["forced_stop"])
        self.assertFalse(record["state_may_be_incomplete"])
        self.assertEqual(record["base_sysout_after"]["sha256"], BASE_HASH)
        self.assertEqual([record["termination"][name]["returncode"] for name in ("launcher", "xvfb")], [0, 0])

    def trace(self, session, guest, phase, timeout=12):
        path = guest / f"mad-{phase}.tsv"
        end = f'end\t0\t:COMPLETE\t"{phase}"\n'
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if path.exists():
                data = path.read_text(encoding="ascii")
                if data.endswith(end):
                    return data
            time.sleep(.2)
        invoke("screenshot", session, f"failed-{phase}")
        self.fail(f"missing/partial guest trace: {phase}")

    def check_rows(self, session, guest, phase, expected):
        self.assertEqual(self.trace(session, guest, phase),
                         "".join(f"{phase}\t{i}\t{row}\n" for i, row in enumerate(expected, 1))
                         + f'end\t0\t:COMPLETE\t"{phase}"\n')

    @staticmethod
    def finish(session):
        # stop is idempotent on an already-finalized generation.
        invoke("stop", session)


if __name__ == "__main__":
    unittest.main()
