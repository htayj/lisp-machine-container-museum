#!/usr/bin/env python3
"""Witness native menu dispatch in a fresh Medley full.sysout computer-use session."""

import argparse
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
}
FIXTURES = {"alpha.txt": b"ALPHA\n", "beta.txt": b"BETA\n"}
PROBE = "museum-window-menus.lisp"
SUPPLEMENT = "museum-window-menu-supplement.lisp"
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
            if phase != "supplement" or ctx != "witness" or path != str(len(routes) + 1):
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
    if phase == "supplement":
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


def setup(session, guest):
    (guest / "menu-fixture").mkdir()
    for name, data in FIXTURES.items():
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
        setup(session, guest)
        before = read_dump(guest, "before")
        if supplement:
            result = auxiliary_fixture(session, guest, supplement)
            result["supplement_form_sha256"] = sha256(GUEST_SUPPLEMENT.encode("ascii")).hexdigest()
            captures = {"supplement": capture_record(session, "supplement-complete")}
        else:
            captures = run_gestures(session)
            invoke("type", session, "(progn (museum-unhook) (museum-dump :after))")
            result = read_dump(guest, "after")
        result.update(session=session, generation=started["generation"], before=before,
                      captures=captures, guest_form_sha256=sha256(GUEST.encode("ascii")).hexdigest(),
                      fixtures={name: sha256(data).hexdigest() for name, data in FIXTURES.items()})
    except Exception:
        invoke("screenshot", session, "menu-probe-incomplete")
        raise
    finally:
        stopped = invoke("stop", session)
    result["stop"] = {key: stopped[key] for key in
                      ("status", "termination_reason", "forced_stop", "state_may_be_incomplete")}
    return result


def main():
    args = argparse.ArgumentParser(description=__doc__)
    mode = args.add_mutually_exclusive_group(required=True)
    mode.add_argument("--session", help="unique disposable session name (live)")
    mode.add_argument("--verify-tsv", type=Path, help="validate a saved witness offline")
    args.add_argument("--phase", choices=sorted(EXPECTED_TREE), default="after")
    args.add_argument("--supplement", choices=("base", "chords"),
                      help="run supplemental synthetic cases instead of baseline gestures")
    parsed = args.parse_args()
    if parsed.supplement and not parsed.session:
        args.error("--supplement requires --session")
    result = (probe(parsed.session, parsed.supplement) if parsed.session else
              check_profile(parsed.verify_tsv.read_text(encoding="utf-8"), parsed.phase))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
