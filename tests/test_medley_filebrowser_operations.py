"""Opt-in stock Full FileBrowser oracle using only synthetic private DSK files.

RUN_MEDLEY_FILEBROWSER_OPERATIONS=1 python3 -m unittest discover -v \
    -s tests -p test_medley_filebrowser_operations.py
Requires an offline verified release and tools on PATH for the Medley harness.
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
FULL = "895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b"
GREET = "73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034"
MAIKO = "f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc"
# RGB8 samples of static guest bitmap labels, excluding clock, cursor and the
# varying pointer/address text on the second line of See. Do not compare full frames.
STATIC_REGIONS = {
    "initial": ("90x188+950+264", "8454d3b11c3a5e896721518bf44c86f4e2fd60261be9502786f3ce08b1da8eff"),
    "copy-cancelled": ("334x11+443+215", "ff0d68794c051fa4f6076f21c5911027530214d5661548402a8931c9b7ad3848"),
    "see-error": ("169x11+443+215", "45f0200c75e605aafa98579002483cba9194c63906c00e9de39b56fad40f2ed1"),
    "copy-failed": ("500x11+443+239", "8db9662cc4b34600402eba7a94b21e1dd3fe5bc9eff5553785bc1d2a0159ef93"),
}
ALPHA = b"ALPHA: one\n"
BETA = b"BETA: two\nextra line\n"
GAMMA = b"GAMMA: three\n"

# Read-only projection of native record fields, with no hooks or patched code.
# Only the actual pointer menu gestures below dispatch target commands.
PROBE = r'''(progn
(defparameter *fbops-window*
  (il:filebrowser "{DSK}/state/fbops/*" nil (list 440 220 600 370)))
(defun fbops-state (phase)
  (let* ((b (il:windowprop *fbops-window* 'il::filebrowser))
         (tb (il::fb.tablebrowser b))
         (rows (loop for i from 1 to (il::tb.number.of.items tb)
                     collect (il::tb.nth.item tb i)))
         (selected (il::fb.selectedfiles b t)))
    (with-open-file (s (format nil "{UNIX}/state/fbops-~A.tsv" phase)
                     :direction :output :if-exists :error)
      (format s "~D ~D~%" (length (il::openwindows))
              (length (il::allattachedwindows *fbops-window*)))
      (dolist (item rows)
        (format s "~A~C~A~%" (if (member item selected) "S" "-") #\Tab
                (il::fb.fetchfilename item)))
      (write-line "complete" s))))
:fbops-ready)
'''


def invoke(*args):
    result = subprocess.run([sys.executable, str(HARNESS), *map(str, args)],
                            cwd=ROOT, text=True, capture_output=True, timeout=45)
    if result.returncode:
        raise RuntimeError(f"{args}: {result.stderr}\n{result.stdout}")
    return json.loads(result.stdout)


@unittest.skipUnless(os.environ.get("RUN_MEDLEY_FILEBROWSER_OPERATIONS") == "1",
                     "offline FileBrowser oracle opt-in")
class FileBrowserOperationsOracle(unittest.TestCase):
    def test_stock_single_file_operations(self):
        session = f"med-fbops-{uuid.uuid4().hex[:12]}"
        start = invoke("start", session, "--sysout", "full")
        self.addCleanup(invoke, "stop", session)
        self.assertEqual(start["sysout_evidence"], "verified-launch-plan")
        self.assertEqual(start["launch_plan"]["source_sysout_sha256"], FULL)
        self.assertEqual(start["launch_plan"]["greet_sha256"], GREET)
        self.assertEqual(start["launch_plan"]["maiko_sha256"], MAIKO)
        self.assertEqual(start["window"]["title"], "Medley")
        self.assertEqual(start["window"]["geometry"],
                         {"width": 1222, "height": 822, "x": 0, "y": 0, "screen": 0})
        generation = ROOT / "build/medley-computer-use" / session / start["generation"]
        guest = generation / "guest"
        fixtures = guest / "fbops"
        fixtures.mkdir()
        (fixtures / "alpha.txt").write_bytes(ALPHA)
        (fixtures / "beta.txt").write_bytes(BETA)
        (guest / "fbops-probe.lisp").write_text(PROBE, encoding="ascii")

        def press(x, y):
            invoke("mouse", session, x, y, "--button", 1, "--phase", "down")
            time.sleep(.20)
            invoke("mouse", session, x, y, "--button", 1, "--phase", "up")
            time.sleep(.30)

        def snap(label):
            shot = invoke("screenshot", session, label)
            self.assertEqual(shot["generation"], start["generation"])
            self.assertEqual(shot["window"], start["window"])
            if label in STATIC_REGIONS:
                geometry, expected = STATIC_REGIONS[label]
                # Read only a harness capture in its host-only captures directory.
                png = generation / "captures" / Path(shot["png"]).name
                rgb = subprocess.check_output([start["provenance"]["tools"]["magick"]["path"],
                                               str(png), "-crop", geometry, "+repage",
                                               "-depth", "8", "RGB:-"], timeout=5)
                self.assertEqual(hashlib.sha256(rgb).hexdigest(), expected,
                                 f"{label}: unexpected command bitmap; {session}")

        def type_text(text):
            invoke("type", session, text)

        def key(*keys):
            for k in keys:
                invoke("key", session, k)

        def files(expected):
            self.assertEqual({p.name: p.read_bytes() for p in fixtures.iterdir()}, expected)

        window_count = None

        def state(phase, *rows):
            nonlocal window_count
            press(325, 420)  # return TTY to Exec (XCL), outside the FileBrowser
            type_text(f'(fbops-state "{phase}")')
            path = guest / f"fbops-{phase}.tsv"
            data = ""
            for _ in range(50):
                if path.exists():
                    data = path.read_text(encoding="ascii")
                    if data.endswith("complete\n"):
                        break
                time.sleep(.15)
            if not data.endswith("complete\n"):
                snap(f"missing-{phase}")
                self.fail(f"missing or partial state: {phase}; session={session}; {data!r}")
            header, *actual, _ = data.splitlines()
            if window_count is None:
                window_count = header
            self.assertEqual(header, window_count, phase)
            self.assertEqual(actual, [f"{'S' if sel else '-'}\t{{DSK}}<state>fbops>{name}.txt;1"
                                      for name, sel in rows], phase)

        time.sleep(1)
        press(325, 420)
        type_text('(with-open-file (s "{UNIX}/state/fbops-probe.lisp") (eval (read s)))')
        time.sleep(1)
        snap("initial")
        state("initial", ("alpha", False), ("beta", False))
        base = {"alpha.txt": ALPHA, "beta.txt": BETA}
        press(580, 326)    # beta row; not the alpha row
        snap("selected")
        state("selected", ("alpha", False), ("beta", True))

        press(989, 301)   # Copy parent, away from its submenu arrow
        snap("copy-prompt")
        key("ctrl+u", "Return")
        time.sleep(.4)
        snap("copy-cancelled")
        files(base)
        self.assertFalse((guest / "beta.txt").exists())  # Clear did not accept the original default.
        state("cancelled", ("alpha", False), ("beta", True))

        def destination(command_y, name, label):
            press(989, command_y)
            key("ctrl+u")
            type_text(f"{{DSK}}/state/fbops/{name}.txt")
            key("Return")
            time.sleep(.5)
            snap(label)

        destination(301, "copy", "copied")
        files({**base, "copy.txt": BETA})
        state("copied", ("alpha", False), ("beta", True), ("copy", False))

        destination(314, "renamed", "renamed")
        renamed = {"alpha.txt": ALPHA, "copy.txt": BETA, "renamed.txt": BETA}
        files(renamed)
        state("renamed", ("alpha", False), ("copy", False), ("renamed", True))

        # Drive stock See while the renamed plain-text row is still selected.
        # The snapshot pins the first line of the diagnostic; the semantic
        # projection checks that no viewer stays open and selection survives.
        press(994, 340)
        snap("see-error")
        files(renamed)
        state("see", ("alpha", False), ("copy", False), ("renamed", True))

        # Remove only the disposable alpha. Its stale row remains until Recompute.
        (fixtures / "alpha.txt").unlink()
        (fixtures / "gamma.txt").write_bytes(GAMMA)
        state("stale", ("alpha", False), ("copy", False), ("renamed", True))
        press(580, 312)
        state("stale-selected", ("alpha", True), ("copy", False), ("renamed", False))
        destination(301, "failed", "copy-failed")
        final = {"copy.txt": BETA, "gamma.txt": GAMMA, "renamed.txt": BETA}
        files(final)
        state("failed", ("alpha", True), ("copy", False), ("renamed", False))

        press(989, 418)   # Recompute parent; no marks, so no expunge prompt
        snap("recomputed")
        state("recomputed", ("copy", False), ("gamma", False), ("renamed", False))
        files(final)
        type_text("(il:logout)")
        end = invoke("wait", session, "--timeout", 15)
        self.assertFalse(end["forced_stop"])
        self.assertFalse(end["state_may_be_incomplete"])
        self.assertEqual(end["generation"], start["generation"])
        self.assertEqual(end["guest_exit"]["kind"], "natural_wrapper_exit")
        self.assertEqual(end["base_sysout_after"]["sha256"], FULL)
        self.assertEqual([end["termination"][name]["returncode"] for name in ("launcher", "xvfb")], [0, 0])
        files(final)
