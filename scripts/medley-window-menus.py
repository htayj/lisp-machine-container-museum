#!/usr/bin/env python3
"""Witness native menu dispatch in a fresh Medley full.sysout computer-use session."""

import argparse
from contextlib import suppress
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
HARNESS = ROOT / "scripts/medley-computer-use.py"
SESSIONS = ROOT / "build/medley-computer-use"
EXPECTED_SYSOUT = "895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b"
EXPECTED_LDEX = "f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc"
EXPECTED_TREE = {
    "before": "1ba0464187662d75225781faeffb120b91f9331bc58897c85041bbca1ce3b207",
    "after": "342f54a73fb61e1bd82cc58ecf967181ac57b8c023d3fd573b021827c7cfed61",
    "supplement-base": "a2cbe49f09bef990cdac440cc788505642b7645d5498c86fe02fd3c30b07029f",
    "supplement-chords": "e36014afe003e5af2e510ea05112b41435edde5844f4976e113dedeec0968e23",
    "live": "05ae16461aa71032ff55aee8650b964fdbaac3ea0988ebeb2a87d4fead3e25aa",
}
FIXTURES = {"alpha.txt": b"ALPHA\n", "beta.txt": b"BETA\n"}
LIVE_FIXTURES = {**FIXTURES, "beta.txt": b"BETA\n" * 600}
PROBE = "museum-window-menus.lisp"
SUPPLEMENT = "museum-window-menu-supplement.lisp"
LIVE = "museum-window-menu-live.lisp"
LIVE_DUMP = "museum-window-menu-live.tsv"
LIVE_READY = "museum-window-menu-live.ready"
SUPPLEMENT_DUMP = "museum-window-menu-supplement.tsv"
DUMPS = {phase: f"museum-window-menus-{phase.upper()}.tsv" for phase in ("before", "after")}
EVAL = f'(with-open-file (s "{{UNIX}}/state/{PROBE}") (eval (read s)))'

# Print an opaque marker for function objects or executable lambda bodies. Read
# menu records and window properties; do not evaluate any enumerated action.
GUEST = r'''(progn
(defparameter *museum-popup* nil)
(defparameter *museum-selection* nil)
(defparameter *museum-reader* *readtable*)
(defparameter *museum-original-menu* (symbol-function 'il::menu))
(defparameter *museum-original-selected* (symbol-function 'il::doselecteditem))
(defun museum-action (value)
  (cond ((or (symbolp value) (numberp value) (stringp value)) value)
        ((and (consp value) (member (car value) '(lambda il::lambda il::nlambda))) :lambda)
        ((consp value) (cons (museum-action (car value)) (museum-action (cdr value))))
        ((functionp value) :function)
        (t :object)))
(defun museum-row (out kind context path label value)
  (let ((*package* (find-package "INTERLISP")) (*readtable* *museum-reader*) (*print-base* 10)
        (*print-radix* nil) (*print-pretty* nil) (*print-level* nil) (*print-length* nil))
    (format out "~A~C~A~C~A~C~S~C~S~%" kind #\Tab context #\Tab path #\Tab label #\Tab value)))
(defun museum-window-state (out name win)
  (dolist (prop '(il::buttoneventfn il::rightbuttonfn il::dowindowcomfn
                  il::copybuttoneventfn il::windowentryfn il::process
                  il::passtomaincoms il::propcommandfn il::valuecommandfn il::titlecommandfn))
    (museum-row out "property" name (symbol-name prop) prop
      (museum-action (il:windowprop win prop)))))
(defun museum-menu (out context menu)
  (let ((items (il:fetch (il::menu il::items) il:of menu)))
    (when (il:fetch (il::menu il::subitemfn) il:of menu)
      (error "Unknown submenu provider; not running it"))
    (museum-row out "menu" context "0" (il:fetch (il::menu il::title) il:of menu)
      (list (length items)
            (museum-action (il:fetch (il::menu il::whenselectedfn) il:of menu))
            (museum-action (il:fetch (il::menu il::subitemfn) il:of menu))))
    (labels ((walk (entries parent)
               (loop for item in entries for n from 1
                     for path = (format nil "~A~D" parent n)
                     for sub = (il::|\\MENUSUBITEMS| menu item)
                     do (museum-row out "item" context path (il::|\\MENUITEMLABEL| item)
                          (list (museum-action (if (consp (cdr-safe item)) (cadr item) item))
                                (cond ((eq (car sub) 'il::popup) :popup) (sub :arrow))))
                        (when sub (walk (if (eq (car sub) 'il::popup) (cdr sub) sub)
                                        (concatenate 'string path "."))))))
      (walk items ""))))
(defun cdr-safe (x) (and (consp x) (cdr x)))
(defun museum-dump (phase)
  (with-open-file (out (format nil "{UNIX}/state/museum-window-menus-~A.tsv" phase)
                       :direction :output :if-exists :error)
    (museum-row out "schema" "medley-menu" "1" :start phase)
    (dolist (pair (list (cons "plain" *museum-plain*) (cons "files" *museum-files*)
                        (cons "inspector" *museum-inspector*) (cons "graph" *museum-graph*)))
      (museum-window-state out (car pair) (cdr pair)))
    (let ((browser (il:windowprop *museum-files* 'il::filebrowser)))
      (loop for win in (il::allattachedwindows *museum-files*)
            for i from 1
            for name = (format nil "files-attach-~D" i)
            do (museum-window-state out name win)
               (loop for menu in (il:windowprop win 'il::menu) for j from 1
                     do (museum-menu out (format nil "~A-~D" name j) menu)))
      (when (eq phase :after)
        (museum-menu out "files-sort-built" (il::fb.get.sort.menu browser)))
      (museum-row out "state" "files" "selected-count" :count
        (length (il::fb.selectedfiles browser t))))
    (museum-menu out "copy-background-built"
      (il:create il::menu il::items il:_ il::|BackgroundCopyMenuCommands|))
    (dolist (sym '(il::|BackgroundMenu| il::|WindowMenu| il::|BackgroundCopyMenu|
                   il::|ItemWCommandMenu| il::|SetPropertyMenu| il::editgraphmenu))
      (when (and (boundp sym) (eq (il::typename (symbol-value sym)) 'il::menu))
        (museum-menu out (symbol-name sym) (symbol-value sym))))
    (dolist (sym '(il::|BackgroundMenuCommands| il::|WindowMenuCommands|
                   il::|BackgroundCopyMenuCommands| il::backgroundbuttoneventfn
                   il::backgroundcopybuttoneventfn il::backgroundcopyrightbuttoneventfn))
      (museum-row out "global" "desktop" (symbol-name sym) sym
        (cond ((not (boundp sym)) :unbound) ((consp (symbol-value sym)) (length (symbol-value sym)))
              (t (museum-action (symbol-value sym))))))
    (dolist (event (reverse *museum-popup*)) (write-string event out))
    (loop for (button label action) in (reverse *museum-selection*) for i from 1
          do (museum-row out "selection" "dispatch" i label (list button action)))
    (museum-row out "end" "medley-menu" "1" :complete (length *museum-popup*))))
(defparameter *museum-plain* (il:createw (il:createregion 565 615 325 125) "Museum plain window"))
(defparameter *museum-files* (il:filebrowser "{DSK}/state/menu-fixture/*" nil (list 475 265 630 285)))
(defparameter *museum-inspector* (il::inspect/alist (list (list :alpha 11) (list :beta 22))
                            (il:createw (il:createregion 465 55 245 160) "Museum inspector") nil))
(defparameter *museum-graph* (il:createw (il:createregion 780 55 280 160) "Museum graph"))
(il:showgraph (il:layoutsexpr '(root (left leaf) right)) *museum-graph* nil nil t t)
(defun museum-popup-witness (&rest args)
  (let ((results (multiple-value-list (apply *museum-original-menu* args))))
    (when (eq (il::typename (car args)) 'il::menu)
      (let ((name (format nil "popup-~D" (1+ (length *museum-popup*)))))
        (push (with-output-to-string (out)
                (museum-menu out name (car args))
                (museum-row out "result" name "0" :returned (museum-action (car results))))
              *museum-popup*)))
    (values-list results)))
(defun museum-selected-witness (menu item button)
  (push (list button (il::|\\MENUITEMLABEL| item)
              (museum-action (if (consp (cdr-safe item)) (cadr item) item)))
        *museum-selection*)
  (funcall *museum-original-selected* menu item button))
(defun museum-unhook ()
  (setf (symbol-function 'il::menu) *museum-original-menu*
        (symbol-function 'il::doselecteditem) *museum-original-selected*))
(setf (symbol-function 'il::menu) (symbol-function 'museum-popup-witness)
      (symbol-function 'il::doselecteditem) (symbol-function 'museum-selected-witness))
(museum-dump :before))
'''


# Intercept existing system popups at entry rather than executing any actions.
# Constructor reachability does not imply the intercepted popup was drawn.
GUEST_SUPPLEMENT = r'''(progn
(museum-unhook)
(defparameter *museum-aux-log* nil)
(defparameter *museum-aux-format* nil)
(defparameter *museum-aux-extra-menu* nil)
(defparameter *museum-aux-command* nil)
(defparameter *museum-aux-child* nil)
(defparameter *museum-aux-original-track* (symbol-function 'il::tracknode))
(defparameter *museum-aux-original-graph-copy* (symbol-function 'il::graphercopybuttoneventfn))
(defun museum-aux-record (&rest entry) (push entry *museum-aux-log*) nil)
(defun museum-aux-track (window)
  (museum-aux-record :track-node (eq window *museum-graph*)))
(defun museum-aux-graph-copy (window)
  (museum-aux-record :graph-copy (eq window *museum-graph*) il::lastmousebuttons))
(defun museum-aux-plain-copy (window)
  (museum-aux-record :plain-copy (eq window *museum-plain*) il::lastmousebuttons))
(defun museum-aux-error (window)
  (when (= il::lastmousebuttons 4)
    (museum-aux-record :before-error (eq window *museum-plain*))
    (il::error!)))
(defun museum-aux-recovery (window)
  (when (= il::lastmousebuttons 4)
    (museum-aux-record :after-error (eq window *museum-plain*))))
(defun museum-aux-item (item menu button)
  (declare (ignore menu))
  (museum-aux-record :selected (car item) button)
  :action-return)
(defun museum-aux-menu (&rest args)
  (let ((m (car args)))
    (cond (*museum-aux-format*
           (push (cons *museum-aux-format* m) *museum-aux-extra-menu*) nil)
          (*museum-aux-command*)
          ((eq m il::|BackgroundCopyMenu|) (museum-aux-record :background-copy))
          ((eq m il::|BackgroundMenu|) (museum-aux-record :background))
          ((eq m il::|WindowMenu|) (museum-aux-record :window-menu))
          ((eq m il::editgraphmenu) (museum-aux-record :graph-menu))
          (t (museum-aux-record :unclassified-menu)))))
(defun museum-aux-count (label)
  (museum-aux-record label
    (length (il::fb.selectedfiles (il:windowprop *museum-files* 'il::filebrowser) t))))
(defun museum-aux-target (window)
  (museum-aux-record :attached-target
    (cond ((eq window *museum-plain*) :central)
          ((eq window *museum-aux-child*) :child)
          (t :other))))
(defun museum-aux-targets ()
  (let ((*museum-aux-command* '(museum-aux-target il::window)))
    (setf *museum-aux-child* (il:createw (il:createregion 899 640 70 35) "Target scratch"))
    (il::attachwindow *museum-aux-child* *museum-plain* 'il::right 'il::top)
    (il:windowprop *museum-aux-child* 'il::passtomaincoms t)
    (il::doattachedwindowcom *museum-aux-child*)
    (il:windowprop *museum-aux-child* 'il::passtomaincoms nil)
    (il::doattachedwindowcom *museum-aux-child*)))
(defun museum-aux-finish ()
  (museum-aux-targets)
  (setf (symbol-function 'il::menu) *museum-original-menu*
        (symbol-function 'il::tracknode) *museum-aux-original-track*
        (symbol-function 'il::graphercopybuttoneventfn) *museum-aux-original-graph-copy*)
  (il:windowprop *museum-plain* 'il::buttoneventfn 'il::totopw)
  (il:windowprop *museum-plain* 'il::copybuttoneventfn nil)
  (with-open-file (out "{UNIX}/state/museum-window-menu-supplement.tsv"
                       :direction :output :if-exists :error)
    (museum-row out "schema" "medley-menu" "1" :start :supplement)
    (museum-menu out "ps-orientation" il::|\\POSTSCRIPT.ORIENTATION.OPTIONS.MENU|)
    (dolist (pair (reverse *museum-aux-extra-menu*)) (museum-menu out (car pair) (cdr pair)))
    (loop for entry in (reverse *museum-aux-log*) for n from 1
          do (museum-row out "route" "witness" n (car entry) (cdr entry)))
    (museum-row out "end" "medley-menu" "1" :complete 0)))
(setf (symbol-function 'il::menu) (symbol-function 'museum-aux-menu)
      (symbol-function 'il::tracknode) (symbol-function 'museum-aux-track)
      (symbol-function 'il::graphercopybuttoneventfn) (symbol-function 'museum-aux-graph-copy))
(il:windowprop *museum-plain* 'il::copybuttoneventfn 'museum-aux-plain-copy)
(il:windowprop *museum-plain* 'il::buttoneventfn 'museum-aux-error)
(let ((*museum-aux-format* "inspector-format-alist"))
  (il::select.list.inspector (list (list :alpha 11) (list :beta 22))))
(let ((*museum-aux-format* "inspector-format-plist"))
  (il::select.list.inspector (list 'alpha 11 'beta 22)))
(let ((m (il:create il::menu il::whenselectedfn il:_ 'museum-aux-item)))
  (museum-aux-record :dummy-result
    (il::doselecteditem m '("Dummy" il::*dummyitem*) 'il::left))
  (museum-aux-record :normal-result
    (il::doselecteditem m '("Ordinary" :payload) 'il::left)))
(museum-aux-count :initial-selection))
'''


# Delegate to the resident popup, selectors and command bodies. Synthetic callbacks
# isolate the key-state and fault discriminators without touching system commands.
GUEST_LIVE = r'''(progn
(museum-unhook)
(defparameter *museum-live-log* nil)
(defparameter *museum-live-fault* nil)
(defparameter *museum-live-position* nil)
(defparameter *museum-live-armed* nil)
(defparameter *museum-live-last-image* nil)
(defparameter *museum-live-child* nil)
(defparameter *museum-live-target-menu* nil)
(defparameter *museum-live-old-window-menu* il::|WindowMenu|)
(defparameter *museum-live-old-synonyms* il::*attached-window-command-synonyms*)
(defun museum-live-log (name &rest values) (push (cons name values) *museum-live-log*) nil)
(defun museum-live-open (menu)
  (let ((w (il:fetch (il::menu il::image) il:of menu)))
    (and (il::windowp w) (not (null (il::openwp w))))))
(defun museum-live-mods ()
  (list (not (null (il::keydownp 'il::copy))) (not (null (il::keydownp 'il::lshift)))
        (not (null (il::keydownp 'il::rshift)))))
(defun museum-live-copy (window)
  (when (= il::lastmousebuttons 4)
    (apply #'museum-live-log :copy-hook (eq window *museum-plain*) (museum-live-mods))))
(defun museum-live-return-menu (&rest args)
  (declare (special il::|\\POSTSCRIPT.ORIENTATION.OPTIONS.MENU| il::|BackgroundMenu|
                    il::|BackgroundCopyMenu|))
  (let* ((m (car args))
         (title (il:fetch (il::menu il::title) il:of m))
         (name (cond ((eq m il::|BackgroundCopyMenu|) :background-copy)
                     ((eq m il::|BackgroundMenu|) :background)
                     ((eq m *museum-live-fault*) :fault-menu)
                     ((eq m *museum-live-target-menu*) :target-menu)
                     ((eq m il::|\\POSTSCRIPT.ORIENTATION.OPTIONS.MENU|) :orientation)
                     (t (or title :popup))))
         (outcome :unwound))
    (apply #'museum-live-log :enter name (museum-live-mods))
    (unwind-protect
        (multiple-value-prog1 (apply *museum-original-menu* args) (setf outcome :returned))
      (museum-live-log outcome name (museum-live-open m)))))
(defun museum-live-selected (menu item button)
  (declare (special il::|BackgroundMenu| il::|\\POSTSCRIPT.ORIENTATION.OPTIONS.MENU|))
  (let ((label (il::|\\MENUITEMLABEL| item))
        (action (and (consp item) (cadr item)))
        (dispatch (il:fetch (il::menu il::whenselectedfn) il:of menu)))
    ;; Abort on an unexpected executable form or callback before delegation.
    (unless (cond
              ((eq dispatch 'il::fb.menu.whenselectedfn)
               (and (eq label 'il::|Sort|) (eq action 'il::fb.sortcommand)))
              (dispatch nil)
              ((eq menu il::|BackgroundMenu|)
               (and (equal label "PS Orientation")
                    (equal action '(quote (il::setq il::postscript.prefer.landscape
                                              (il::menu il::|\\POSTSCRIPT.ORIENTATION.OPTIONS.MENU|))))))
              ((eq menu il::|\\POSTSCRIPT.ORIENTATION.OPTIONS.MENU|)
               (and (equal label "Landscape") (eq action t)))
              ((eq menu *museum-live-fault*)
               (and (equal label "Synthetic action") (eq action :safe)))
              ((eq menu *museum-live-target-menu*)
               (and (equal label "Synthetic target") (equal action '(quote museum-live-alias))))
              ;; The Sort chooser and its submenu use the default selector and literal data.
              ((eq label 'il::size) (equal action '(quote il::size)))
              ((equal label "Increasing version") (equal action '(quote (il::name t)))))
      (museum-live-log :unexpected-selection label (museum-action action) dispatch)
      (il::error!))
    (let ((result (funcall *museum-original-selected* menu item button)))
      (museum-live-log :selected label button (museum-action result))
      result)))
(defun museum-live-held (item menu button)
  (declare (ignore item))
  (setf *museum-live-last-image* (il:fetch (il::menu il::image) il:of menu))
  (museum-live-log :held *museum-live-position* (museum-live-open menu) button)
  (ecase *museum-live-position*
    (:error (cl:error "Synthetic menu error"))
    (:unwind (il::error!))
    (:reset (il::reset))
    (:recover nil)))
(defun museum-live-button (window)
  (when (and *museum-live-armed* (= il::lastmousebuttons 4))
    ;; A restarted mouse process can sample the same still-held press again.
    ;; Arm each injected fault once; do not specify native repeat behavior here.
    (setf *museum-live-armed* nil)
    (museum-live-log :before-callback (eq window *museum-plain*) *museum-live-position*)
    (setf *museum-live-last-image* nil)
    (unwind-protect (il::menu *museum-live-fault*)
      (museum-live-log :callback-cleanup (museum-live-open *museum-live-fault*)
                       (not (null (il:fetch (il::menu il::image) il:of *museum-live-fault*)))
                       (and *museum-live-last-image*
                            (not (null (il::openwp *museum-live-last-image*))))))
    (museum-live-log :after-callback)))
(defun museum-live-sort-state ()
  (let* ((b (il:fb.tablebrowser (il:windowprop *museum-files* 'il::filebrowser)))
         (name (il::fb.fetchfilename (il::tb.nth.item b 1))))
    (museum-live-log :sort-first (cond ((search "alpha.txt" name :test #'char-equal) :alpha)
                                      ((search "beta.txt" name :test #'char-equal) :beta)
                                      (t :unexpected)))))
(defun museum-live-alias (window)
  (museum-live-log :target (cond ((eq window *museum-plain*) :central)
                                 ((eq window *museum-live-child*) :child)
                                 (t :other))))
(defun museum-live-attachment ()
  (setf *museum-live-child* (il:createw (il:createregion 899 640 70 40) "Target scratch")
        *museum-live-target-menu* (il:create il::menu
          il::items il:_ '(("Synthetic target" 'museum-live-alias)) il::title il:_ "Museum target")
        il::|WindowMenu| *museum-live-target-menu*
        il::*attached-window-command-synonyms*
        (acons 'museum-live-alias 'museum-live-canonical *museum-live-old-synonyms*))
  (il::attachwindow *museum-live-child* *museum-plain* 'il::right 'il::top)
  (il:windowprop *museum-live-child* 'il::passtomaincoms '(museum-live-canonical)))
(defun museum-live-finish ()
  (museum-unhook)
  (setf il::|WindowMenu| *museum-live-old-window-menu*
        il::*attached-window-command-synonyms* *museum-live-old-synonyms*)
  (il:windowprop *museum-plain* 'il::buttoneventfn 'il::totopw)
  (il:windowprop *museum-plain* 'il::copybuttoneventfn nil)
  (with-open-file (out "{UNIX}/state/museum-window-menu-live.tsv"
                       :direction :output :if-exists :error)
    (museum-row out "schema" "medley-menu" "1" :start :live)
    (museum-menu out "ps-orientation" il::|\\POSTSCRIPT.ORIENTATION.OPTIONS.MENU|)
    (loop for entry in (reverse *museum-live-log*) for n from 1
          do (museum-row out "route" "witness" n (car entry) (cdr entry)))
    (museum-row out "end" "medley-menu" "1" :complete 0)))
(dolist (name '(museum-live-log museum-live-open museum-live-mods museum-live-copy
                museum-live-return-menu museum-live-selected museum-live-held museum-live-button))
  (compile name))
(setf *museum-live-fault* (il:create il::menu il::items il:_ '(("Synthetic action" :safe))
                            il::title il:_ "Museum fault" il::whenheldfn il:_ 'museum-live-held))
(setf (symbol-function 'il::menu) (symbol-function 'museum-live-return-menu)
      (symbol-function 'il::doselecteditem) (symbol-function 'museum-live-selected))
(il:windowprop *museum-plain* 'il::copybuttoneventfn 'museum-live-copy)
(museum-live-sort-state)
(with-open-file (out "{UNIX}/state/museum-window-menu-live.ready"
                     :direction :output :if-exists :error)
  (write-line "ready" out))
:ready)
'''


def invoke(*args):
    out = subprocess.run([sys.executable, str(HARNESS), *map(str, args)], cwd=ROOT,
                         check=True, capture_output=True, text=True, timeout=100)
    return json.loads(out.stdout)


def parse_dump(data, phase="after"):
    """Check the transport and ordered tree shape; never evaluate guest output."""
    rows = [tuple(line.split("\t")) for line in data.splitlines()]
    if not rows or any(len(row) != 5 or not all(row) for row in rows):
        raise ValueError("expected five nonempty fields per row")
    if rows[0] != ("schema", "medley-menu", "1", ":START", f":{phase.upper()}"):
        raise ValueError("wrong menu dump schema")
    if rows[-1][:4] != ("end", "medley-menu", "1", ":COMPLETE"):
        raise ValueError("menu dump did not finish")
    roots, items, keys, item_values = {}, {}, set(), {}
    routes = []
    kinds = {"property", "menu", "item", "result", "global", "state", "selection", "route"}
    for row in rows[1:-1]:
        kind, ctx, path, label, value = row
        if kind not in kinds or row[:3] in keys:
            raise ValueError(f"unknown or duplicate row: {row[:3]}")
        keys.add(row[:3])
        if kind == "route":
            if phase not in {"supplement", "live"} or ctx != "witness" or path != str(len(routes) + 1):
                raise ValueError(f"invalid supplement route: {ctx}/{path}")
            routes.append([label, value])
        if kind == "menu":
            if not value.startswith("(") or path != "0":
                raise ValueError(f"invalid root: {ctx}")
            roots[ctx] = int(value[1:].split(" ", 1)[0])
        if kind == "item":
            chain = path.split(".")
            if ctx not in roots or any(not p.isascii() or not p.isdecimal()
                                       or p.startswith("0") for p in chain):
                raise ValueError(f"invalid path: {ctx}/{path}")
            parent = ".".join(chain[:-1])
            if parent and not item_values.get((ctx, parent), "").endswith((":ARROW)", ":POPUP)")):
                raise ValueError(f"missing submenu parent: {ctx}/{path}")
            item_values[ctx, path] = value
            group = items.setdefault((ctx, parent), [])
            if int(chain[-1]) != len(group) + 1:
                raise ValueError(f"unordered siblings: {ctx}/{path}")
            group.append(label)
    if any(len(items.get((ctx, ""), [])) != count for ctx, count in roots.items()):
        raise ValueError("menu root count mismatch")
    if not roots:
        raise ValueError("missing menu roots")
    if any((ctx, path) not in items for (ctx, path), value in item_values.items()
           if value.endswith((":ARROW)", ":POPUP)"))):
        raise ValueError("submenu header with no leaves")
    popup_count = int(rows[-1][4])
    result_roots = {ctx for kind, ctx, *_ in rows if kind == "result"}
    if result_roots != {f"popup-{n}" for n in range(1, popup_count + 1)} or not result_roots <= roots.keys():
        raise ValueError("popup trace count mismatch")
    normal = "\n".join("\t".join(row) for row in rows) + "\n"
    result = {"sha256": sha256(normal.encode()).hexdigest(), "menus": roots,
              "items": sum(map(len, items.values())), "popups": popup_count}
    if phase in {"supplement", "live"}:
        result["routes"] = routes
    return result


def check_profile(data, phase):
    envelope = "supplement" if phase.startswith("supplement-") else phase
    result = parse_dump(data, envelope)
    if result["sha256"] != EXPECTED_TREE[phase]:
        raise ValueError(f"{phase} menu dump differs from pinned witness: {result['sha256']}")
    return result


def mouse(session, x, y, button, phase):
    invoke("mouse", session, x, y, "--button", button, "--phase", phase)
    time.sleep(0.2)


def read_dump(guest, phase):
    deadline = time.monotonic() + 20
    while time.monotonic() < deadline:
        path = guest / DUMPS[phase]
        if path.is_file():
            data = path.read_text(encoding="utf-8")
            if data.strip().split("\n")[-1].startswith("end\t"):
                return check_profile(data, phase)
        time.sleep(0.15)
    raise TimeoutError("guest did not complete menu dump; inspect private captures")


def setup(session, guest, fixtures=FIXTURES):
    (guest / "menu-fixture").mkdir()
    for name, data in fixtures.items():
        (guest / "menu-fixture" / name).write_bytes(data)
    with (guest / PROBE).open("x", encoding="ascii") as file:
        file.write(GUEST)
    invoke("type", session, EVAL)


def capture_record(session, label):
    row = invoke("screenshot", session, label)
    return {key: row[key] for key in ("png", "png_sha256", "pixel_sha256", "window")}


def run_gestures(session):
    """Pinned fixture coordinates (relative to the harness's Medley X window)."""
    captures = {}

    def capture(label):
        captures[label] = capture_record(session, label)

    def hold(label, x, y, button, *, dismiss=True):
        mouse(session, x, y, button, "down")
        capture(label)
        if dismiss:
            # Sample the cursor outside before release. Moving and releasing in a
            # single XTEST action can select the previous item on the Lisp side.
            invoke("mouse", session, 1138, 543)
            time.sleep(0.3)
            mouse(session, 1138, 543, button, "up")
        else:
            mouse(session, x, y, button, "up")

    hold("background-middle", 730, 205, 2, dismiss=False)
    hold("background", 730, 205, 3)
    hold("plain", 660, 65, 3)
    hold("inspector-title", 525, 594, 2)
    hold("inspector-unselected", 543, 640, 2, dismiss=False)
    hold("inspector-select-key", 495, 609, 1, dismiss=False)
    hold("inspector-property", 543, 640, 2)
    hold("inspector-select-value", 535, 609, 1, dismiss=False)
    hold("inspector-value-list", 543, 640, 2)
    hold("inspector-inherited", 525, 594, 3)
    hold("graph-edit", 935, 664, 3)
    hold("graph-inherited", 845, 594, 3)
    hold("files-title", 681, 300, 3)
    hold("files-attachment-title", 1060, 300, 3)
    hold("files-first-row", 523, 354, 1, dismiss=False)
    hold("files-extend-row", 523, 367, 3, dismiss=False)
    mouse(session, 1055, 470, 1, "down")
    mouse(session, 1055, 470, 1, "up")
    capture("files-sort")
    mouse(session, 1077, 424, 1, "down")
    invoke("mouse", session, 1173, 424)
    time.sleep(0.3)
    capture("files-sort-name-submenu")
    invoke("mouse", session, 1150, 552)
    time.sleep(0.3)
    mouse(session, 1150, 552, 1, "up")
    # A release outside a process menu can leave it accepting a new press.
    mouse(session, 1150, 552, 1, "down")
    mouse(session, 1150, 552, 1, "up")
    mouse(session, 190, 168, 1, "down")
    mouse(session, 190, 168, 1, "up")
    return captures


def auxiliary_fixture(session, guest, mode):
    with (guest / SUPPLEMENT).open("x", encoding="ascii") as file:
        file.write(GUEST_SUPPLEMENT)
    invoke("type", session, EVAL.replace(PROBE, SUPPLEMENT))
    time.sleep(0.35)

    def eval_in_exec(command):
        mouse(session, 190, 168, 1, "down")
        mouse(session, 190, 168, 1, "up")
        invoke("type", session, command)
        time.sleep(0.35)

    def stroke(x, y, button):
        mouse(session, x, y, button, "down")
        mouse(session, x, y, button, "up")

    def modified(x, y, modifier, button):
        invoke("gesture", session, x, y, "--key", modifier,
               "--button", button, "--hold", "0.25")
        time.sleep(0.3)

    stroke(650, 115, 1)
    eval_in_exec("(il:windowprop *museum-plain* 'il::buttoneventfn 'museum-aux-recovery)")
    stroke(650, 115, 1)
    if mode == "chords":
        stroke(730, 205, 3)
        modified(730, 205, "Shift_L", 3)
        modified(650, 115, "Shift_L", 1)
        modified(650, 115, "Shift_L", 3)
        stroke(935, 664, 3)
        modified(935, 664, "Control_L", 3)
        modified(845, 594, "Control_L", 3)
        modified(935, 664, "Shift_L", 3)
        # Choose a part of each row not covered when Exec is raised to dump counts.
        stroke(590, 354, 1)
        eval_in_exec("(museum-aux-count :after-left)")
        modified(590, 354, "Control_L", 1)
        eval_in_exec("(museum-aux-count :after-control-left)")
        stroke(590, 354, 1)
        eval_in_exec("(museum-aux-count :before-control-middle)")
        modified(590, 354, "Control_L", 2)
        eval_in_exec("(museum-aux-count :after-control-middle)")
        stroke(590, 354, 1)
        eval_in_exec("(museum-aux-count :before-control-right)")
        modified(590, 367, "Control_L", 3)
        eval_in_exec("(museum-aux-count :after-control-right)")
    eval_in_exec("(museum-aux-finish)")
    path = guest / SUPPLEMENT_DUMP
    read_deadline = time.monotonic() + 10
    while time.monotonic() < read_deadline:
        if path.is_file():
            data = path.read_text(encoding="utf-8")
            if data.strip().split("\n")[-1].startswith("end\t"):
                return check_profile(data, f"supplement-{mode}")
        time.sleep(0.15)
    raise TimeoutError("guest did not finish supplemental menu probe")


def live_fixture(session, guest):
    captures = {}

    def capture(label):
        captures[label] = capture_record(session, label)

    def move(x, y):
        invoke("mouse", session, x, y)
        time.sleep(0.3)

    def stroke(x, y, button=1):
        mouse(session, x, y, button, "down")
        mouse(session, x, y, button, "up")

    def eval_in_exec(form):
        stroke(190, 168)
        invoke("type", session, form)
        time.sleep(0.35)

    def orientation():
        mouse(session, 730, 205, 3, "down")
        move(774, 107)
        mouse(session, 774, 107, 3, "up")

    with (guest / LIVE).open("x", encoding="ascii") as file:
        file.write(GUEST_LIVE)
    invoke("type", session, EVAL.replace(PROBE, LIVE))
    ready = guest / LIVE_READY
    deadline = time.monotonic() + 10
    while not (ready.is_file() and ready.read_text(encoding="ascii").strip() == "ready"):
        if time.monotonic() >= deadline:
            raise TimeoutError("guest did not arm the live menu probe")
        time.sleep(0.15)
    for key in ("Shift_R", "Shift_L", "Insert"):
        invoke("gesture", session, 650, 115, "--key", key, "--button", 1, "--hold", "0.25")
        invoke("gesture", session, 730, 205, "--key", key, "--button", 3,
               "--hold", "0.25", "--point", 680, 205)
    orientation()
    capture("orientation-open")
    move(830, 87)
    stroke(830, 87)
    eval_in_exec("(progn (museum-live-log :orientation-pref il::postscript.prefer.landscape) "
                 "(setf il::|BackgroundMenu| nil))")
    orientation()
    move(939, 206)
    stroke(939, 206)
    capture("orientation-cancelled")
    eval_in_exec("(museum-live-log :orientation-pref il::postscript.prefer.landscape)")
    stroke(1055, 470)
    mouse(session, 1077, 424, 1, "down")
    move(1173, 424)
    capture("sort-version-leaves")
    move(1156, 428)
    mouse(session, 1156, 428, 1, "up")
    eval_in_exec("(museum-live-sort-state)")
    stroke(1055, 470)
    move(1077, 437)
    stroke(1077, 437)
    eval_in_exec("(museum-live-sort-state)")
    for fault in ("error", "unwind", "reset"):
        eval_in_exec(f"(progn (setf *museum-live-position* :{fault} *museum-live-armed* t) "
                     "(il:windowprop *museum-plain* 'il::buttoneventfn 'museum-live-button))")
        mouse(session, 650, 115, 1, "down")
        move(680, 109)
        capture(f"menu-{fault}-held")
        time.sleep(1.5)
        mouse(session, 680, 109, 1, "up")
        if fault == "error":
            capture("menu-error-debugger")
            stroke(305, 558)
            invoke("type", session, "^")
            invoke("key", session, "Return")
            time.sleep(0.5)
        capture(f"menu-{fault}-after")
    eval_in_exec("(setf *museum-live-position* :recover *museum-live-armed* t)")
    mouse(session, 650, 115, 1, "down")
    move(680, 109)
    mouse(session, 680, 109, 1, "up")
    eval_in_exec("(museum-live-attachment)")
    for label in ("canonical-match", "raw-symbol-miss"):
        mouse(session, 930, 85, 3, "down")
        move(954, 79)
        capture(label)
        mouse(session, 954, 79, 3, "up")
        if label == "canonical-match":
            eval_in_exec("(il:windowprop *museum-live-child* 'il::passtomaincoms '(museum-live-alias))")
    eval_in_exec("(museum-live-finish)")
    path = guest / LIVE_DUMP
    deadline = time.monotonic() + 10
    while time.monotonic() < deadline:
        if path.is_file():
            data = path.read_text(encoding="utf-8")
            if data.strip().split("\n")[-1].startswith("end\t"):
                return check_profile(data, "live"), captures
        time.sleep(0.15)
    raise TimeoutError("guest did not finish live menu probe")


def probe(session, supplement=None):
    started = invoke("start", session, "--sysout", "full")
    try:
        if (started["launch_plan"]["source_sysout_sha256"] != EXPECTED_SYSOUT
                or started["provenance"]["artifacts"]["maiko_ldex"]["sha256"] != EXPECTED_LDEX):
            raise ValueError("unexpected full.sysout or Maiko artifact")
        if any(started["window"]["geometry"][key] != size
               for key, size in (("width", 1222), ("height", 822))):
            raise ValueError("gesture coordinates require a 1222 x 822 Medley window")
        guest = SESSIONS / session / started["generation"] / "guest"
        fixtures = LIVE_FIXTURES if supplement == "live" else FIXTURES
        setup(session, guest, fixtures)
        before = read_dump(guest, "before")
        if supplement == "live":
            result, captures = live_fixture(session, guest)
            result["live_form_sha256"] = sha256(GUEST_LIVE.encode("ascii")).hexdigest()
        elif supplement:
            result = auxiliary_fixture(session, guest, supplement)
            result["supplement_form_sha256"] = sha256(GUEST_SUPPLEMENT.encode("ascii")).hexdigest()
            captures = {"supplement": capture_record(session, "supplement-complete")}
        else:
            captures = run_gestures(session)
            invoke("type", session, "(progn (museum-unhook) (museum-dump :after))")
            result = read_dump(guest, "after")
        result.update(session=session, generation=started["generation"], before=before,
                      captures=captures, guest_form_sha256=sha256(GUEST.encode("ascii")).hexdigest(),
                      fixtures={name: sha256(data).hexdigest() for name, data in fixtures.items()})
        if supplement == "live":
            invoke("type", session, "(il:logout)")
            invoke("wait", session, "--timeout", 15)
    except Exception:
        with suppress(Exception):
            invoke("screenshot", session, "menu-probe-incomplete")
        raise
    finally:
        stopped = invoke("stop", session)
    result["stop"] = {key: stopped[key] for key in
                      ("status", "termination_reason", "forced_stop", "state_may_be_incomplete")}
    if supplement == "live":
        result["stop"].update(base_sysout_after=stopped["base_sysout_after"],
                              private_sysout=stopped["private_sysout"],
                              live_processes=stopped["live_processes"])
        if (stopped["status"] != "stopped" or stopped["forced_stop"]
                or stopped["state_may_be_incomplete"] or any(stopped["live_processes"].values())
                or stopped["base_sysout_after"]["sha256"] != EXPECTED_SYSOUT
                or stopped["private_sysout"]["status"] != "present"):
            raise ValueError("live menu probe did not finish with a clean disposable guest exit")
    return result


def main():
    args = argparse.ArgumentParser(description=__doc__)
    mode = args.add_mutually_exclusive_group(required=True)
    mode.add_argument("--session", help="unique disposable session name (live)")
    mode.add_argument("--verify-tsv", type=Path, help="validate a saved witness offline")
    args.add_argument("--phase", choices=sorted(EXPECTED_TREE), default="after")
    args.add_argument("--supplement", choices=("base", "chords", "live"),
                      help="run a supplemental witness instead of baseline gestures")
    parsed = args.parse_args()
    if parsed.supplement and not parsed.session:
        args.error("--supplement requires --session")
    result = (probe(parsed.session, parsed.supplement) if parsed.session else
              check_profile(parsed.verify_tsv.read_text(encoding="utf-8"), parsed.phase))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
