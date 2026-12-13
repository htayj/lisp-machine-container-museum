"""Opt-in native DInfo Find! regression for the pinned private full.sysout.

    MEDLEY_HELP_FIND_LIVE=1 python3 -m unittest discover -v -s tests -p test_medley_help_find.py

Requires the verified offline release and medley-computer-use.py prerequisites.
Optional MEDLEY_HELP_FIND_SESSION names a fresh bind-help-* session.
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
SESSIONS = ROOT / "build/medley-computer-use"
PROFILE = {
    "archive_sha256": "c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1",
    "source_sysout_sha256": "895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b",
    "greet_sha256": "73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034",
    "maiko_sha256": "f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc",
}

# No trailing newline: the final "ab" occupies cells 26 and 27, inclusive.
NODE = b"a__b / ab / A__B / a*b / ab"

# Open a data-only, synthetic DInfo graph whose sole node names our private
# text file. No stock manual, HelpSys lookup, callback, or external handler.
# TEdit's user-facing selection accessors are read-only here. Match-span
# controls run *after* the UI trace so their stream I/O cannot affect it.
FIXTURE = r'''(progn
(defparameter *bind-find-window* (il:createw (il:createregion 621 163 510 380) "Synthetic Find" nil t))
(il:writefile '(il::topnodeid il::museum-node il::nodelst
                ((il::museum-node il::museum-node "{UNIX}/state/find-node.txt" nil nil nil nil nil nil)))
              "{UNIX}/state/synthetic.dinfograph")
(il::dinfo "{UNIX}/state/synthetic.dinfograph" *bind-find-window*)
(defun bind-find-report (tag)
  (let* ((stream (il:textstream *bind-find-window*))
         (selection (il::tedit.getsel stream)))
    (with-open-file (s (format nil "{UNIX}/state/find-~A.out" tag) :direction :output :if-exists :error)
      (format s "~D ~D ~D~%END~%" (il::tedit.selprop selection 'il::ch#)
              (il::tedit.selprop selection 'il::dch) (il::tedit.getpoint stream)))))
(defun bind-find-spans ()
  (let ((stream (il:textstream *bind-find-window*)))
    (with-open-file (s "{UNIX}/state/find-spans.out" :direction :output :if-exists :error)
      (dolist (control '(("a*b" 1) ("a*b" 4) ("a*b" 11) ("a*b" 23) ("a*b" 28)
                         ("A*B" 4) ("a'*b" 16) ("a'*b" 1) ("*a*b*" 1)))
        (format s "~S~%" (il::tedit.find stream (first control) (second control) nil t)))
      (write-line "END" s))))
"Synthetic DInfo ready")
'''

# None means Middle to repeat without typing. Expected tuple is (CH#, DCH,
# insertion point), not the match pair returned by TEDIT.FIND.
STEPS = (
    ("long", "a*b", (1, 3, 4)),        # a__b matches four; select three
    ("short", None, (8, 3, 11)),       # ab matches two; select three with following space
    ("lowercase", None, (20, 3, 23)),  # skip the uppercase A__B, match a*b literally here
    ("eof", None, (26, 2, 28)),        # ab at EOF clips selection length to two
    ("miss", None, (1, 0, 1)),         # no wrap on the same invocation
    ("restart", None, (1, 3, 4)),      # next repeat uses the reset caret
    ("uppercase", "A*B", (13, 3, 16)),
    ("literal-star", "a'*b", (20, 4, 24)),
    ("reset", "zz-nohit", (1, 0, 1)),
    ("edge-stars", "*a*b*", (1, 5, 6)),
)
SPANS = "(1 4)\n(8 2)\n(20 3)\n(26 2)\nNIL\n(13 4)\n(20 3)\n(20 3)\n(1 4)\nEND\n"


@unittest.skipUnless(os.environ.get("MEDLEY_HELP_FIND_LIVE") == "1", "private native Find! opt-in")
class FindOracle(unittest.TestCase):
    def invoke(self, command, *args):
        proc = subprocess.run([sys.executable, str(HARNESS), command, self.session, *map(str, args)],
                              cwd=ROOT, capture_output=True, text=True, timeout=45, check=False)
        self.assertEqual(proc.returncode, 0, f"{self.session} {command}: {proc.stderr or proc.stdout[-1000:]}")
        return json.loads(proc.stdout)

    def input(self, command, *args):
        self.assertEqual(self.invoke(command, *args)["result"], "dispatched")
        time.sleep(.25)

    def click(self, x, y, button):
        for phase in ("down", "up"):
            self.input("mouse", x, y, "--button", button, "--phase", phase)

    def read_result(self, tag):
        dest = self.guest / f"find-{tag}.out"
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline:
            if dest.is_file():
                data = dest.read_text(encoding="ascii")
                if data.endswith("\nEND\n"):
                    return data
            time.sleep(.1)
        self.invoke("screenshot", f"failed-{tag}")
        self.fail(f"{self.session}: no complete {tag} transcript")

    def selection(self, tag):
        self.click(210, 305, 1)
        self.input("type", f'(bind-find-report "{tag}")')
        return self.read_result(tag)

    def test_wildcard_selection(self):
        self.session = os.environ.get("MEDLEY_HELP_FIND_SESSION", "bind-help-" + uuid.uuid4().hex[:12])
        self.assertRegex(self.session, r"\Abind-help-[a-zA-Z0-9_-]{1,54}\Z")
        session_dir = SESSIONS / self.session
        session_dir.mkdir(mode=0o700, parents=True, exist_ok=False)
        self.addCleanup(self.invoke, "stop")
        run = self.invoke("start", "--sysout", "full")
        self.assertEqual((run["schema"], run["sysout"], run["sysout_evidence"]),
                         (2, "full", "verified-launch-plan"))
        self.assertEqual({k: run["launch_plan"][k] for k in PROFILE}, PROFILE)
        self.assertEqual(run["window"]["geometry"], dict(x=0, y=0, width=1222, height=822, screen=0))
        self.guest = session_dir / run["generation"] / "guest"
        (self.guest / "find-node.txt").write_bytes(NODE)
        (self.guest / "find-fixture.lisp").write_text(FIXTURE, encoding="ascii")
        time.sleep(.5)
        self.click(210, 305, 1)
        self.input("type", '(with-open-file (s "{UNIX}/state/find-fixture.lisp") (eval (read s)))')
        self.assertEqual(self.selection("initial"), "1 0 1\nEND\n")

        # Stop on the first mismatch: later steps depend on the current caret.
        for tag, pattern, expected in STEPS:
            self.click(639, 245, 1 if pattern is not None else 2)
            if pattern is not None:
                self.input("type", pattern)
                self.input("key", "Return")
            self.invoke("screenshot", tag)
            self.assertEqual(self.selection(tag), "%d %d %d\nEND\n" % expected, tag)

        self.input("type", "(bind-find-spans)")
        self.assertEqual(self.read_result("spans"), SPANS)
        self.assertEqual((self.guest / "find-node.txt").read_bytes(), NODE)
        self.input("type", "(il:logout)")
        final = self.invoke("wait", "--timeout", 20)
        self.assertEqual(final["generation"], run["generation"])
        self.assertEqual((final["status"], final["termination_reason"]), ("stopped", "launcher_exited"))
        self.assertEqual([final["termination"][p]["returncode"] for p in ("launcher", "xvfb")], [0, 0])
        self.assertEqual(final["base_sysout_after"]["sha256"], PROFILE["source_sysout_sha256"])
        self.assertFalse(any(final["live_processes"].values()))
        self.assertFalse(final["forced_stop"])
        self.assertFalse(final["wrapper_kill_escalated"])
        self.assertFalse(final["state_may_be_incomplete"])
        self.assertIsNone(final["guest_save_verified"])
        self.assertFalse(final["guest_persistence_verified"])
