"""Private live Rooms oracle: three named rooms, back doors, and placement copies.

RUN_MEDLEY_ROOMS_ROUTES=1 python3 -m unittest discover -s tests \
    -p test_medley_rooms_routes.py -v
Requires the offline release and the private medley-computer-use.py harness.
"""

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
APPS_HASH = "ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7"
GREET_HASH = "4fc7d5834b2e9c19923e6bba038ba7442c4f0e7caf330bfe10b9c15dca0f6933"

# Use native constructors to avoid testing menu placement coordinates again.
# Keep the stock Exec in all rooms explicitly so each post-click observation
# can be made from the same guest REPL without adding any transition hooks.
PROBE = r'''(progn
(defvar *drr-windows* nil)
(defvar *drr-rooms* nil)
(defun drr-window (name x y)
  (let ((window (il:createw (il:createregion x y 130 60) name)))
    (il:openw window)
    window))
(defun drr-door (name x y)
  (rooms::make-door :room-name name :button-type :door :position (cons x y)))
(defun drr-back (x y)
  (rooms::make-back-door :button-type :door :position (cons x y)))
(defun drr-setup ()
  (let* ((original rooms:*current-room*)
         (tty (il:tty.process))
         ;; Guest bottom-origin location inside the stock Exec, not its title.
         (exec (il:whichw (il:createposition 132 375)))
         (amber (rooms:make-room "Amber" :tty-process tty))
         (blue (rooms:make-room "Blue" :tty-process tty))
         (shared (drr-window "Shared sentinel" 625 135))
         (original-only (drr-window "Original sentinel" 800 125))
         (enter (drr-door "Amber" 720 440)))
    (assert exec)
    (setq *drr-rooms* (list original amber blue))
    (rooms::update-placements)
    (dolist (room (list amber blue))
      (rooms::move-placement (rooms:find-placement exec original) original room t))
    (rooms::interactive-copy-placement shared "Amber")
    (rooms::go-to-room-process (list amber))
    (let ((amber-only (drr-window "Amber sentinel" 800 125))
          (onward (drr-door "Blue" 720 440))
          (home (drr-door "Original" 720 325))
          (amber-back (drr-back 930 440)))
      (rooms::go-to-room-process (list blue))
      (let ((blue-only (drr-window "Blue sentinel" 800 125))
            (blue-back (drr-back 930 440)))
        (setq *drr-windows* (list (cons "shared" shared) (cons "original-only" original-only)
                                 (cons "amber-only" amber-only) (cons "blue-only" blue-only)
                                 (cons "enter" enter) (cons "onward" onward) (cons "home" home)
                                 (cons "amber-back" amber-back) (cons "blue-back" blue-back)))))
    (rooms::go-to-room-process (list original))
    nil))
(defun drr-move ()
  (rooms::move-window (cdr (assoc "shared" *drr-windows* :test #'equal)) (cons 635 265)))
(defun drr-rect (r)
  (list (rooms::region-left r) (rooms::region-bottom r)
        (rooms::region-width r) (rooms::region-height r)))
(defun drr-observe (phase)
  (let ((windows (rooms::all-windows)))
    (with-open-file (s (format nil "{UNIX}/state/drr-~A.tsv" phase)
                       :direction :output :if-exists :error)
      (format s "room~C~A~%" #\Tab (rooms:room-name rooms:*current-room*))
      (dolist (entry *drr-windows*)
        (let* ((w (cdr entry)) (visible (member w windows :test #'eq))
               (button (and visible (il:windowprop w 'rooms::button))))
          (format s "~A~C~S~C~A~C~{~A~^,~}~%" (car entry) #\Tab
                  (and visible (drr-rect (rooms::window-region w))) #\Tab
                  (if button (rooms::text-string (rooms::button-text button)) "-") #\Tab
                  (loop for room in *drr-rooms* for p = (rooms:find-placement w room)
                        when (and p (eq w (rooms::placement-window p)))
                          collect (rooms:room-name room)))))
      (format s "complete~%")))
  nil)
)'''


def invoke(*args):
    result = subprocess.run([sys.executable, str(HARNESS), *map(str, args)], cwd=ROOT,
                            text=True, capture_output=True, timeout=35)
    if result.returncode:
        raise RuntimeError(f"{args}: {result.stderr}\n{result.stdout}")
    return json.loads(result.stdout)


@unittest.skipUnless(os.environ.get("RUN_MEDLEY_ROOMS_ROUTES") == "1", "offline Rooms oracle opt-in")
class RoomsRoutesOracle(unittest.TestCase):
    def test_three_room_named_and_back_doors_restore_distinct_placements(self):
        session = f"deep-rooms-{uuid.uuid4().hex[:12]}"
        self.addCleanup(invoke, "stop", session)
        start = invoke("start", session, "--sysout", "apps")
        self.assertEqual(start["sysout_evidence"], "verified-launch-plan")
        self.assertEqual(start["launch_plan"]["source_sysout_sha256"], APPS_HASH)
        self.assertEqual(start["launch_plan"]["greet_sha256"], GREET_HASH)
        guest = ROOT / "build/medley-computer-use" / session / start["generation"] / "guest"
        (guest / "drr-probe.lisp").write_text(PROBE, encoding="ascii")

        def click(x, y):
            invoke("mouse", session, x, y, "--button", 1, "--phase", "down")
            time.sleep(.26)
            invoke("mouse", session, x, y, "--button", 1, "--phase", "up")
            time.sleep(.35)

        def form(source):
            invoke("type", session, source)

        original, amber, blue = "Original", "Amber", "Blue"
        memberships = {
            "shared": f"{original},{amber}", "original-only": original,
            "amber-only": amber, "blue-only": blue, "enter": original,
            "onward": amber, "home": amber, "amber-back": amber, "blue-back": blue,
        }

        def observe(phase, expected_room, visible, shared_at, labels):
            form(f'(drr-observe "{phase}")')
            trace = guest / f"drr-{phase}.tsv"
            rows = []
            for _ in range(100):
                if trace.exists():
                    rows = trace.read_text(encoding="ascii").splitlines()
                    if rows and rows[-1] == "complete":
                        break
                time.sleep(.10)
            shot = invoke("screenshot", session, phase)
            self.assertTrue(rows and rows[-1] == "complete", (session, phase, rows))
            self.assertEqual(rows[0], f"room\t{expected_room}", phase)
            state = {name: (rect, label, rooms) for name, rect, label, rooms in
                     (row.split("\t") for row in rows[1:-1])}
            self.assertEqual(len(state), len(rows) - 2, phase)
            self.assertEqual({key: value[2] for key, value in state.items()}, memberships, phase)
            self.assertEqual({key for key, value in state.items() if value[0] != "NIL"}, visible, phase)
            self.assertEqual(state["shared"][0], shared_at, phase)
            self.assertEqual({key: value[1] for key, value in state.items() if value[1] != "-"}, labels, phase)
            return shot["height"], state

        def use_door(scene, name):
            height, state = scene
            left, bottom, width, tall = map(int, state[name][0].strip("()").split())
            click(left + width // 2, height - 1 - bottom - tall // 2)

        click(1120, 640)  # stock Activate Features → Rooms
        click(132, 445)  # focus stock Exec before loading the fixture
        form('(with-open-file (s "{UNIX}/state/drr-probe.lisp") (eval (read s)))')
        form('(drr-setup)')
        original_set = {"shared", "original-only", "enter"}
        amber_set = {"shared", "amber-only", "onward", "home", "amber-back"}
        blue_set = {"blue-only", "blue-back"}
        old, moved = "(625 135 130 60)", "(635 265 130 60)"
        amber_labels = {"onward": blue, "home": original, "amber-back": original}
        scene = observe("original-start", original, original_set, old, {"enter": amber})
        use_door(scene, "enter")
        observe("amber-first", amber, amber_set, old, amber_labels)
        form('(drr-move)')
        scene = observe("amber-moved", amber, amber_set, moved, amber_labels)
        use_door(scene, "onward")
        scene = observe("blue-first", blue, blue_set, "NIL", {"blue-back": amber})
        use_door(scene, "blue-back")
        scene = observe("amber-back-from-blue", amber, amber_set, moved,
                        {**amber_labels, "amber-back": blue})
        # A back door follows the immediately preceding room, not a stack:
        # Amber's same button now sends us back to Blue, not on to Original.
        use_door(scene, "amber-back")
        scene = observe("blue-again", blue, blue_set, "NIL", {"blue-back": amber})
        use_door(scene, "blue-back")
        scene = observe("amber-again", amber, amber_set, moved,
                        {**amber_labels, "amber-back": blue})
        use_door(scene, "home")
        observe("original-return", original, original_set, old, {"enter": amber})
        form('(il:logout)')
        end = invoke("wait", session, "--timeout", 20)
        self.assertFalse(end["forced_stop"])
        self.assertFalse(end["state_may_be_incomplete"])
        self.assertEqual([end["termination"][p]["returncode"] for p in ("launcher", "xvfb")], [0, 0])


if __name__ == "__main__":
    unittest.main()
