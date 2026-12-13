"""Opt-in, offline guest oracles for pinned Medley HelpSys/DInfo.

RUN_MEDLEY_HELP_DISPATCH=1 python3 -m unittest discover -s tests \
    -p test_medley_help_dispatch.py -v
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
SESSIONS = ROOT / "build/medley-computer-use"
ARTIFACTS = {
    "full": ("895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b",
             "73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034"),
    "apps": ("ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7",
             "4fc7d5834b2e9c19923e6bba038ba7442c4f0e7caf330bfe10b9c15dca0f6933"),
}

COLD = ('(T T T "{MEDLEY}<docs>dinfo>" ("Interlisp-D Reference Manual") '
        '1 ((IL:ENTRY) IL:|exec-man| :EVAL))')
COMPACT = ('(("Top" (QUOTE IL:|Top|)) ("Parent" (QUOTE IL:|Parent|)) '
           '("Previous" (QUOTE IL:|Previous|)) ("Next " (QUOTE IL:|Next|)) '
           '("Find" (QUOTE IL:|Find|)) ("Lookup" (QUOTE IL:|Lookup|)) '
           '("Expanded Menu" (QUOTE IL:|FreeMenu|)))')
EXPANDED = (
    ("IL:|Node:|", "DISPLAY", "NILL"),
    ("IL:|Moving Bits Between Bitmaps With BITBLT|", "DISPLAY", "NILL"),
    ("IL:|Top!|", "MOMENTARY", "DINFO.FMENU.HANDLER"),
    ('"IRM Top"', "DISPLAY", "NILL"),
    ("IL:|Parent!|", "MOMENTARY", "DINFO.FMENU.HANDLER"),
    ("IL:|Graphics Output Operations|", "DISPLAY", "NILL"),
    ("IL:|Previous!|", "MOMENTARY", "DINFO.FMENU.HANDLER"),
    ("IL:|Current Position of an Image Stream|", "DISPLAY", "NILL"),
    ("IL:|Next!|", "MOMENTARY", "DINFO.FMENU.HANDLER"),
    ("IL:|Drawing Lines|", "DISPLAY", "NILL"),
    ("IL:|Display:|", "DISPLAY", "NILL"),
    ("IL:|Graph|", "TOGGLE", "DINFO.TOGGLE.GRAPH"),
    ("IL:|Menu|", "TOGGLE", "DINFO.TOGGLE.MENU"),
    ("IL:|Text|", "TOGGLE", "DINFO.TOGGLE.TEXT"),
    ("IL:|History|", "TOGGLE", "DINFO.TOGGLE.HISTORY"),
    ("IL:|Find!|", "MOMENTARY", "DINFO.FMENU.HANDLER"),
    ("IL:|Lookup!|", "MOMENTARY", "DINFO.FMENU.HANDLER"),
)
MISS = "zzzmuseumzzznosuchtopiczzz"
STRING_ROUTES = '((:CLHS "bitblt") (:REPO "bitblt") (:DOCS "bitblt"))'

# Synthetic state only; never save any TEdit manual text. Do NOT invoke an
# unguarded generic route: even a string that hits the IRM may invoke CLHS.
PROBE = r'''
(progn
  (defvar *mh-calls* nil)
  (defun mh-log (route args)
    (push (cons route args) *mh-calls*)
    nil)
  (defun mh-clhs (&rest a) (mh-log :clhs a))
  (defun mh-repo (&rest a) (mh-log :repo a))
  (defun mh-docs (&rest a) (mh-log :docs a))
  (defun mh-install-guards ()
    (setf (symbol-function 'il::clhs.lookup) #'mh-clhs
          (symbol-function 'il::repo.lookup) #'mh-repo
          (symbol-function 'il::docs.lookup) #'mh-docs)
    (unless (and (eq (symbol-function 'il::clhs.lookup) #'mh-clhs)
                 (eq (symbol-function 'il::repo.lookup) #'mh-repo)
                 (eq (symbol-function 'il::docs.lookup) #'mh-docs))
      (error "Offline HelpSys guard not installed"))
    (mh-dump "guarded" :guarded))
  ;; DINFO's macro templates are not installed by the selected compiled image.
  ;; These read-only descriptors are slot offsets from its pinned DINFO source.
  (defun mh-graph-slot (offset)
    (and il::irm.dinfograph
         (il::fetchfield (list 'il::dinfograph offset 'il::pointer) il::irm.dinfograph)))
  (defun mh-state ()
    (let* ((n (mh-graph-slot 6))
           (w (mh-graph-slot 28))
           (stream (and w (il::windowprop w 'il::textstream))))
      (list (car n) (mh-graph-slot 48) (mh-graph-slot 50)
            (not (null (mh-graph-slot 32)))
            (and stream (il::tedit.selprop (il::tedit.getsel stream) 'il::ch#))
            (and stream (il::tedit.selprop (il::tedit.getsel stream) 'il::dch)))))
  (defun mh-dump (phase value)
    (with-open-file (s (format nil "{UNIX}/state/~a.out" phase)
                       :direction :output :if-exists :supersede :if-does-not-exist :create)
      (let ((*package* (find-package "XCL-USER")))
        (prin1 value s) (terpri s) (write-line "END" s))))
  (defun mh-cold ()
    (mh-dump "cold" (list (not (null (fboundp 'il::helpsys)))
                          (not (null (fboundp 'il::dinfo)))
                          (not (null (fboundp 'il::xhelpsys)))
                          (string il::irm.host&dir)
                          (mapcar #'car il::dinfo.graphs)
                          (count 'il::|DInfo| il::|BackgroundMenuCommands| :key #'car)
                          (il::find-exec-command "man" (list il::*exec-command-table*)))))
  (defun mh-report (phase) (mh-dump phase (list (mh-state) (reverse *mh-calls*))))
  (defun mh-fmenu ()
    (let ((w (mh-graph-slot 32)) (popup (mh-graph-slot 26)))
      (mh-dump "compact" (mapcar #'(lambda (item) (list (car item) (cadr item)))
                               (il:fetch (il::menu il::items) il:of popup)))
      (mh-dump "items" (mapcar #'(lambda (item)
                                 (list (il::fm.itemprop item 'il::label)
                                       (il::fm.itemprop item 'il::type)
                                       (il::fm.itemprop item 'il::selectedfn)))
                               (il::windowprop w 'il::fm.items)))
      (mh-dump "fmenu" (list (il::windowprop w 'il::region)
                          (mapcar #'(lambda (name)
                                      (let ((item (il::fm.getitem name nil w)))
                                        (list name (and item (il::fm.itemprop item 'il::region)))))
                                  '(il::|Find!| il::|Lookup!|)))))))
'''


def invoke(*args):
    result = subprocess.run([sys.executable, str(HARNESS), *map(str, args)],
                            cwd=ROOT, text=True, capture_output=True, timeout=45)
    if result.returncode:
        raise RuntimeError(f"{args}: {result.stderr}\n{result.stdout}")
    return json.loads(result.stdout)


class HelpSession:
    def __init__(self, test, profile):
        self.session = f"med-help-{profile}-{uuid.uuid4().hex[:12]}"
        self.exec_at = (210, 304) if profile == "full" else (325, 420)
        test.addCleanup(invoke, "stop", self.session)
        start = invoke("start", self.session, "--sysout", profile)
        test.assertEqual(start["sysout_evidence"], "verified-launch-plan")
        base, greet = ARTIFACTS[profile]
        self.base = Path(start["launch_plan"]["source_sysout"])
        self.base_hash = base
        test.assertEqual(start["launch_plan"]["source_sysout_sha256"], base)
        test.assertEqual(start["launch_plan"]["greet_sha256"], greet)
        test.assertEqual(start["window"]["geometry"],
                         dict(x=0, y=0, height=822, width=1222, screen=0))
        self.guest = SESSIONS / self.session / start["generation"] / "guest"
        (self.guest / "help-probe.lisp").write_text(PROBE, encoding="ascii")
        self.focus()
        self.type('(with-open-file (s "{UNIX}/state/help-probe.lisp") (eval (read s)))')

    def click(self, x, y, button=1):
        invoke("mouse", self.session, x, y, "--button", button, "--phase", "down")
        time.sleep(.25)
        invoke("mouse", self.session, x, y, "--button", button, "--phase", "up")
        time.sleep(.35)

    def focus(self):
        self.click(*self.exec_at)

    def type(self, text):
        invoke("type", self.session, text)
        time.sleep(.35)

    def key(self, keysym):
        invoke("key", self.session, keysym)
        time.sleep(.35)

    def snapshot(self, label):
        return invoke("screenshot", self.session, label)

    def dump(self, phase, form=None):
        self.type(form or f'(mh-report "{phase}")')
        return self.read(phase)

    def read(self, phase):
        dest = self.guest / f"{phase}.out"
        for _ in range(35):
            if dest.exists():
                data = dest.read_text(encoding="ascii")
                if data.endswith("\nEND\n"):
                    return data[:-5].strip()
            time.sleep(.2)
        self.snapshot(f"failed-{phase}")
        raise AssertionError(f"{self.session}: missing/partial dump {phase}")

    def finish(self, test):
        self.focus()
        self.type("(il:logout)")
        record = invoke("wait", self.session, "--timeout", 15)
        test.assertEqual(record["termination_reason"], "launcher_exited")
        test.assertEqual(record["termination"]["launcher"]["returncode"], 0)
        test.assertFalse(record["forced_stop"])
        test.assertFalse(record["state_may_be_incomplete"])
        test.assertFalse(record["wrapper_kill_escalated"])
        test.assertEqual(record["base_sysout_after"]["sha256"], self.base_hash)
        test.assertEqual(hashlib.sha256(self.base.read_bytes()).hexdigest(), self.base_hash)


@unittest.skipUnless(os.environ.get("RUN_MEDLEY_HELP_DISPATCH") == "1", "offline HelpSys guest opt-in")
class HelpDispatchOracle(unittest.TestCase):
    def test_full(self):
        self.exercise("full")

    def test_apps(self):
        self.exercise("apps")

    def exercise(self, profile):
        guest = HelpSession(self, profile)
        self.assertEqual(guest.dump("cold", "(mh-cold)"), COLD)
        self.assertEqual(guest.dump("guarded", "(mh-install-guards)"), ":GUARDED")
        before = guest.dump("before")
        self.assertEqual(before, "((NIL NIL NIL NIL NIL NIL) NIL)")
        for text, phase in (("? man", "help-symbol"), ('? "man"', "help-string")):
            guest.type(text)
            guest.key("Return")
            guest.snapshot(phase)
            self.assertEqual(guest.dump(phase), before)
        doc_probe = ('(mh-dump "doc-key" (list (not (null (documentation "man" (quote il::commands)))) '
                     '(documentation "MAN" (quote il::commands))))')
        self.assertEqual(guest.dump("doc-key", doc_probe), "(T NIL)")
        guest.type('man "bitblt"')
        guest.key("Return")
        guest.click(621, 660)
        guest.snapshot("man-irm")
        guest.focus()
        self.assertEqual(guest.dump("man-return", '(mh-dump "man-return" il::it)'), "NIL")
        self.assertEqual(guest.dump("man"), f"((IL:27-5 NIL NIL NIL 165 0) {STRING_ROUTES})")
        invoke("mouse", guest.session, 690, 269, "--button", 2, "--phase", "down")
        time.sleep(.35)
        invoke("mouse", guest.session, 737, 261)
        time.sleep(.35)
        guest.snapshot("compact-tree")
        invoke("mouse", guest.session, 737, 261, "--button", 2, "--phase", "up")
        time.sleep(.45)
        guest.focus()
        self.assertEqual(guest.dump("fmenu", "(mh-fmenu)"),
                         "((621 539 540 111) ((IL:|Find!| (0 0 28 13)) (IL:|Lookup!| (38 0 47 13))))")
        self.assertEqual(guest.read("compact"), COMPACT)
        self.assertEqual(guest.read("items"),
                         "(" + " ".join(f"({label} IL:{kind} IL:{fn})" for label, kind, fn in EXPANDED) + ")")
        guest.snapshot("expanded")

        def search(label, control, query=None, button=1):
            guest.click(639 if control == "find" else 689, 250, button)
            if query is not None:
                guest.type(query)
                guest.key("Return")
            guest.snapshot(label)
            guest.focus()
            return guest.dump(label)

        first = search("find-hit", "find", "BITBLT")
        self.assertEqual(first, f'((IL:27-5 "BITBLT" NIL T 44 6) {STRING_ROUTES})')
        again = search("find-repeat", "find", button=2)
        self.assertEqual(again, f'((IL:27-5 "BITBLT" NIL T 53 6) {STRING_ROUTES})')
        miss = search("find-miss", "find", MISS)
        self.assertEqual(miss, f'((IL:27-5 "{MISS}" NIL T 1 0) {STRING_ROUTES})')
        self.assertEqual(search("find-recover", "find", "BITBLT"), first)
        unchanged = search("lookup-miss", "lookup", MISS)
        self.assertEqual(unchanged, first.replace('"BITBLT" NIL', f'"BITBLT" "{MISS}"'))
        navigated = search("lookup-recover", "lookup", "createw")
        self.assertEqual(navigated, f'((IL:28-4-2 "BITBLT" "createw" T 28 0) {STRING_ROUTES})')

        guest.type("(setq *mh-calls* nil)")
        guest.type("man il::zzzmuseumzzznosuchtopiczzz")
        guest.key("Return")
        self.assertEqual(guest.dump("man-symbol"),
                         '((IL:28-4-2 "BITBLT" "createw" T 28 0) '
                         '((:REPO IL:ZZZMUSEUMZZZNOSUCHTOPICZZZ) (:DOCS IL:ZZZMUSEUMZZZNOSUCHTOPICZZZ)))')
        print(f"{guest.session}: Find CH#44→53, Lookup reached 28-4-2", flush=True)
        guest.finish(self)


if __name__ == "__main__":
    unittest.main()
