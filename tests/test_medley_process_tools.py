"""Safe pinned full.sysout PSW and Who-Line oracle; no administrative actions.

    RUN_MEDLEY_PROCESS_TOOLS=1 python3 -m unittest discover -v -s tests -p test_medley_process_tools.py

Run with the verified release and private Xvfb harness prerequisites. Set
MEDLEY_PROCESS_TOOLS_SESSION to an unused name to retain a named capture record.
"""

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
import unittest
import uuid


ROOT = Path(__file__).resolve().parents[1]
HARNESS = ROOT / "scripts/medley-computer-use.py"
AREA = ROOT / "build/medley-computer-use"
BASE_SHA = "895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b"
OPS = "BT|WHO?|KILL|BTV|KBD_|RESTART|BTV*|INFO|WAKE|BTV!|BREAK|SUSPEND"
FIELDS = "Pkg|Rdtbl|Tty|Dir|VMem|Time"
HANDLERS = ("SET-TTY-PACKAGE-INTERACTIVELY|SET-TTY-READTABLE-INTERACTIVELY|"
            "CHANGE-TTY-PROCESS-INTERACTIVELY|SET-CONNECTED-DIRECTORY-INTERACTIVELY|"
            "WHO-LINE-SAVE-VMEM|WHO-LINE-SET-TIME")
REGISTRY = "User|on|Pkg|Rdtbl|Tty|Dir|VMem|Syms|Time||Profile|State"
# RGB8 crop digests calibrated from the same pinned 1222×822 client in obs-t14c.
GRID = ("200x54+704+293", "b88266026b4619fda1988bd377be3799d24a9306989f60e0d9acf43bad6eef34")
READTABLE_FIELD = ("50x14+360+0", "baf7fa2c432693b4d18eed2fc679693ad3f3ef0b08ba361af2af3f74a4945d97")
READTABLE_POPUP = ("136x106+400+0", "c2b44da73c85d7ad7af14c281a2670de3a0a878fb7bc41d2268de6fee54dc5e8")
READTABLES = "INTERLISP|LISP|OLD-INTERLISP-FILE|OLD-INTERLISP-T|ORIG|TtyinText|XCL"

# Read public menu records and selected private implementation records, not
# arbitrary guest print output. Never run a handler found in these records.
PROBE = r'''(progn
(defun pt-items (m)
  (when m (il:fetch (il::menu il::items) il:of m)))
(defun pt-names (items)
  (mapcar #'string items))
(defun pt-dump (phase)
  (let ((psw il::process.status.window) (who il::*who-line*) (tables nil))
    (maphash #'(lambda (key val) (declare (ignore val)) (push (string key) tables))
             il::|\\READTABLEHASH|)
    (with-open-file (s (format nil "{UNIX}/state/pt-~A.tsv" phase)
                      :direction :output :if-exists :error)
      (flet ((emit (key val) (format s "~A~C~A~%" key #\Tab val))
             (labels-of (items) (format nil "~{~A~^|~}" items)))
        (emit "psw-open" (and psw (il::openwp psw) t))
        (emit "operations" (labels-of (pt-names (pt-items il::procopmenu))))
        (emit "processes" (labels-of (pt-names (pt-items il::procmenu))))
        (emit "stale" (and psw (eq (il::windowprop psw 'il::buttoneventfn)
                                    'il::|\\UPDATE.PROCESS.WINDOW|)))
        (emit "selected" il::selectedproc)
        (emit "tty" (il::processprop (il::tty.process) 'il::name))
        (emit "backtrace" (and psw (some #'(lambda (w) (and (il::openwp w)
                                               (equal (il::windowprop w 'il::title) "Process backtrace")))
                                          (il::attachedwindows psw)) t))
        (emit "who-open" (and (il::openwp who) t))
        (emit "who-valid" (and (il::windowprop who 'il::valid) t))
        (emit "fields" (labels-of (mapcar #'car il::*who-line-entries*)))
        (emit "handlers" (labels-of (mapcar #'fourth il::*who-line-entries*)))
        (emit "registry" (labels-of (mapcar #'car il::*who-line-entry-registry*)))
        (emit "readtables" (labels-of (sort tables #'string-lessp)))
        (emit "readtable" (il::current-tty-readtable-name))
        (emit "complete" phase)))))
(defun pt-synthetic ()
  (dotimes (i 300)
    (when (probe-file "{UNIX}/state/pt-release") (return))
    (il::dismiss 250 nil))
  nil))'''


def parse_snapshot(data, phase):
    """Fail closed on incomplete, duplicate or additional guest fields."""
    rows = {}
    for line in data.splitlines():
        key, sep, value = line.partition("\t")
        if not sep or key in rows or "\t" in value:
            raise ValueError("malformed or duplicate snapshot field")
        rows[key] = value
    expected = set("psw-open operations processes stale selected tty backtrace who-open "
                   "who-valid fields handlers registry readtables readtable complete".split())
    if set(rows) != expected or rows["complete"] != phase:
        raise ValueError("incomplete or unexpected snapshot")
    return rows


class SnapshotTests(unittest.TestCase):
    def test_incomplete_wrong_phase_and_duplicate_snapshots_are_rejected(self):
        good = "\n".join(f"{key}\t{value}" for key, value in {
            **dict.fromkeys("psw-open operations processes stale selected tty backtrace who-open "
                            "who-valid fields handlers registry readtables readtable".split(), "NIL"),
            "complete": "boot",
        }.items())
        self.assertEqual(parse_snapshot(good, "boot")["complete"], "boot")
        for bad, phase in (("", "boot"), (good, "closed"), (good + "\ntty\tEXEC", "boot"),
                           (good + "\nprivate\tNIL", "boot")):
            with self.subTest(phase=phase), self.assertRaises(ValueError):
                parse_snapshot(bad, phase)


@unittest.skipUnless(os.environ.get("RUN_MEDLEY_PROCESS_TOOLS") == "1", "private PSW/Who-Line oracle opt-in")
class ProcessToolsOracle(unittest.TestCase):
    def invoke(self, action, *args):
        result = subprocess.run([sys.executable, str(HARNESS), action, self.session, *map(str, args)],
                                cwd=ROOT, capture_output=True, text=True, timeout=45)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def setUp(self):
        self.session = os.environ.get("MEDLEY_PROCESS_TOOLS_SESSION", "proc-tools-" + uuid.uuid4().hex[:12])
        self.assertRegex(self.session, r"\A[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}\Z")
        path = AREA / self.session
        # Atomically claim a new session; never stop a pre-existing one, including
        # if another invocation attempts to use the same explicit name.
        AREA.mkdir(parents=True, exist_ok=True)
        path.mkdir(mode=0o700)
        self.addCleanup(self.invoke, "stop")
        run = self.invoke("start", "--sysout", "full")
        self.assertEqual(run["sysout_evidence"], "verified-launch-plan")
        self.assertEqual(run["launch_plan"]["source_sysout_sha256"], BASE_SHA)
        self.generation = path / run["generation"]
        self.guest = self.generation / "guest"
        self.magick = run["provenance"]["tools"]["magick"]["path"]
        (self.guest / "pt-probe.lisp").write_text(PROBE, encoding="ascii")

    def form(self, text):
        self.invoke("type", text)
        time.sleep(0.28)

    def mouse(self, x, y, button=None, phase=None):
        args = () if button is None else ("--button", button, "--phase", phase)
        self.invoke("mouse", x, y, *args)
        time.sleep(0.25)

    def click(self, x, y):
        self.mouse(x, y)
        self.mouse(x, y, 1, "down")
        self.mouse(x, y, 1, "up")

    def menu(self, origin, item):
        self.mouse(*origin, 3, "down")
        self.mouse(*item)
        self.mouse(*item, 3, "up")

    def capture(self, label, expected_crop=None):
        record = self.invoke("screenshot", label)
        self.assertEqual((record["width"], record["height"]), (1222, 822))
        path = self.generation / "captures" / record["png"]
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), record["png_sha256"])
        if expected_crop is not None:
            region, digest = expected_crop
            data = subprocess.check_output([self.magick, "png:-", "-crop", region, "+repage",
                                            "-alpha", "off", "-depth", "8", "rgb:-"],
                                           input=path.read_bytes(), timeout=10)
            self.assertEqual(hashlib.sha256(data).hexdigest(), digest,
                             f"{self.session}: unexpected raster at {label}: {region}")

    def dump(self, phase):
        self.click(150, 300)
        self.form(f'(pt-dump "{phase}")')
        path = self.guest / f"pt-{phase}.tsv"
        for _ in range(40):
            if path.is_file():
                text = path.read_text(encoding="ascii")
                if re.search(rf"(?m)^complete\t{phase}\n", text):
                    return parse_snapshot(text, phase)
            time.sleep(0.1)
        self.capture(f"{phase}-failure")
        self.fail(f"{self.session}: no complete snapshot: {phase}")

    def test_inspect_preview_close_reinstall_and_dynamic_process_list(self):
        time.sleep(1)
        self.capture("boot")
        self.click(150, 300)
        self.form('(with-open-file (s "{UNIX}/state/pt-probe.lisp") (eval (read s)))')
        boot = self.dump("boot")
        self.assertEqual((boot["psw-open"], boot["who-open"], boot["who-valid"], boot["fields"],
                          boot["readtables"], boot["readtable"], boot["tty"]),
                         ("NIL", "T", "T", FIELDS, READTABLES, "XCL", "EXEC"))
        self.assertEqual((boot["handlers"], boot["registry"]), (HANDLERS, REGISTRY))

        self.menu((750, 270), (798, 250))
        self.click(700, 350)
        self.capture("psw-open", GRID)
        initial = self.dump("psw-open")
        self.assertEqual((initial["psw-open"], initial["operations"], initial["processes"]),
                         ("T", OPS, r"EXEC|\TIMER.PROCESS|MOUSE|BACKGROUND"))
        self.click(808, 282)  # BACKGROUND row only; this does not invoke it.
        self.assertEqual(self.dump("psw-row")["selected"], "BACKGROUND")
        self.capture("psw-row", GRID)
        self.click(805, 299)  # WHO?; never KBD_ or any administrative leaf.
        owner = self.dump("psw-who")
        self.assertEqual((owner["selected"], owner["tty"], owner["backtrace"]), ("EXEC", "EXEC", "NIL"))
        self.capture("psw-who", GRID)
        self.click(739, 300)  # BT
        self.capture("psw-bt")
        self.assertEqual(self.dump("psw-bt")["backtrace"], "T")
        self.menu((762, 358), (796, 234))
        after_pane = self.dump("psw-pane-close")
        self.assertEqual((after_pane["backtrace"], after_pane["psw-open"]), ("NIL", "T"))

        # Only a disposable non-system process is created. End cooperatively
        # using the private marker; never send del/wake/break/suspend/TTY calls.
        self.form("(progn (il::add.process '(pt-synthetic) 'il::name 'pt-synthetic) nil)")
        self.capture("psw-stale")
        stale = self.dump("psw-stale")
        self.assertEqual((stale["stale"], stale["processes"]), ("T", initial["processes"]))
        self.click(710, 244)  # Parent interior, outside the command grid.
        refreshed = self.dump("psw-refresh")
        self.capture("psw-refresh")
        self.assertEqual((refreshed["stale"], refreshed["processes"], refreshed["selected"]),
                         ("NIL", "PT-SYNTHETIC|" + initial["processes"], "EXEC"))
        (self.guest / "pt-release").touch(exist_ok=False)
        time.sleep(1)
        self.assertEqual(self.dump("psw-exited")["stale"], "T")
        self.click(710, 244)
        self.assertEqual(self.dump("psw-refreshed-again")["processes"], initial["processes"])
        self.menu((710, 244), (746, 243))
        self.assertEqual(self.dump("psw-closed")["psw-open"], "NIL")

        # Open a mutating chooser only to preview it; cancel outside every time.
        self.capture("who-before-preview", READTABLE_FIELD)
        self.click(399, 8)
        self.capture("who-readtable-preview", READTABLE_POPUP)
        self.click(610, 195)
        self.capture("who-readtable-dismissed", READTABLE_FIELD)
        returned = self.dump("who-readtable-dismissed")
        for field in ("tty", "fields", "handlers", "registry", "readtables", "readtable"):
            self.assertEqual(returned[field], boot[field])
        self.menu((940, 14), (974, 12))
        self.capture("who-closed")
        self.assertEqual(self.dump("who-closed")["who-open"], "NIL")
        self.form("(il::install-who-line-options)")
        self.capture("who-restored")
        restored = self.dump("who-restored")
        self.assertEqual((restored["who-open"], restored["who-valid"], restored["fields"]), ("T", "T", FIELDS))
        self.form("(il:logout)")
        final = self.invoke("wait", "--timeout", 20)
        self.assertEqual(final["termination_reason"], "launcher_exited")
        self.assertEqual(final["termination"]["launcher"]["returncode"], 0)
        self.assertEqual(final["termination"]["xvfb"]["returncode"], 0)
        self.assertFalse(final["forced_stop"])
        self.assertFalse(final["state_may_be_incomplete"])
        self.assertEqual(final["base_sysout_after"]["sha256"], BASE_SHA)


if __name__ == "__main__":
    unittest.main()
