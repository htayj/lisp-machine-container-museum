"""Safe opt-in Who-Line preview/cancel and idle repaint on pinned full.sysout.

RUN_MEDLEY_WHOLINE=1 python3 -m unittest discover -v -s tests -p test_medley_wholine.py
All guest input goes through medley-computer-use.py in an owned private Xvfb.
No entry is added/removed and no settings or administrative choices are applied.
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
AREA = ROOT / "build/medley-computer-use"
BASE_SHA = "895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b"
GREET_SHA = "73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034"
# RGB8 guards exclude clock/VMem from cancellation; popup crops cover each
# title and every visible label, in order, on this exact client geometry.
FIELDS = ("465x15+272+0", "f8c91b3235dd7457ce0fccd0790714aeca90843cb30c11eaadeb33b6c15d6549")
TIME_LABEL = ("14x10+820+2", "c615ff9930c1d9f14d0a649204ca1eabbd46629747ccbe35cfd25b3668c7920d")
CLOCK = "25x10+910+2"  # The displayed HH:MM, not the cursor or another status field.
POPUP_AREA = "340x108+400+0"
ADD = ("300x93+430+0", "e982fb6192e897418354686bbf45f5874f9596bc1da052dbc64346affa7dc3b5")
REMOVE = ("230x93+430+0", "5486ebd933b3d0229263749232906832ac97facdda2a3856cb207c096fb37239")
READTABLE = ("136x106+400+0", "c2b44da73c85d7ad7af14c281a2670de3a0a878fb7bc41d2268de6fee54dc5e8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


@unittest.skipUnless(os.environ.get("RUN_MEDLEY_WHOLINE") == "1", "private Who-Line oracle opt-in")
class WhoLineOracle(unittest.TestCase):
    def invoke(self, action, *args):
        result = subprocess.run([sys.executable, str(HARNESS), action, self.session, *map(str, args)],
                                cwd=ROOT, capture_output=True, text=True, timeout=45)
        self.assertEqual(result.returncode, 0, result.stderr)
        record = json.loads(result.stdout)
        if action in {"mouse", "gesture", "type"}:
            self.assertEqual(record["result"], "dispatched")
        return record

    def setUp(self):
        self.session = f"bind-who-{uuid.uuid4().hex[:12]}"
        AREA.mkdir(parents=True, exist_ok=True)
        self.path = AREA / self.session
        self.path.mkdir(mode=0o700)  # Claim it before writing or registering cleanup.
        self.addCleanup(self.stop_if_started)
        start = self.invoke("start", "--sysout", "full")
        self.assertEqual(start["sysout_evidence"], "verified-launch-plan")
        self.assertEqual(start["launch_plan"]["source_sysout_sha256"], BASE_SHA)
        self.assertEqual(start["launch_plan"]["greet_sha256"], GREET_SHA)
        self.run_path = self.path / start["generation"]
        self.magick = start["provenance"]["tools"]["magick"]["path"]
        print(f"\nWho-Line: {self.session}/{start['generation']}", flush=True)

    def stop_if_started(self):
        if (self.path / "current").is_file():
            self.invoke("stop")

    def capture(self, label):
        snap = self.invoke("screenshot", label)
        self.assertEqual((snap["width"], snap["height"]), (1222, 822))
        png = (self.run_path / "captures" / snap["png"]).read_bytes()
        self.assertEqual(digest(png), snap["png_sha256"])
        return png, snap["actions"]

    def crop(self, png, region):
        rgb = subprocess.check_output([self.magick, "png:-", "-crop", region, "+repage",
                                       "-alpha", "off", "-depth", "8", "rgb:-"], input=png, timeout=10)
        return digest(rgb)

    def assert_crop(self, png, oracle, label):
        geometry, expected = oracle
        self.assertEqual(self.crop(png, geometry), expected, f"{self.session}: {label} {geometry}")

    def click(self, x, y):
        self.invoke("mouse", x, y, "--button", 1, "--phase", "down")
        time.sleep(.25)
        self.invoke("mouse", x, y, "--button", 1, "--phase", "up")
        time.sleep(.35)

    def control_drag(self, x, y):
        record = self.invoke("gesture", 399, 8, "--key", "Control_L", "--button", 1,
                             "--hold", .6, "--point", x, y, "--post-release-hold", .25)
        self.assertEqual(record["releases"], [
            {"arguments": ["mouseup", "1"], "result": "dispatched"},
            {"arguments": ["keyup", "Control_L"], "result": "dispatched"},
        ])
        time.sleep(.2)

    def preview(self, name, row, expected, clear):
        # The held pointer can reach the row too near release for the guest
        # menu tracker to sample it. Retry only a completely cleared chooser
        # area; stop immediately on any unexpected popup or changed context.
        for attempt in range(1, 5):
            self.control_drag(430, row)
            frame, _ = self.capture(f"{name}-preview-{attempt}")
            if self.crop(frame, expected[0]) == expected[1]:
                return
            self.assert_crop(frame, clear, f"{name} unexpected popup or changed context")
            self.assert_crop(frame, FIELDS, f"{name} status unchanged after missed stroke")
        self.fail(f"{self.session}: {name} chooser never appeared after four clean strokes")

    def idle_clock(self, before):
        # Observe a natural update, not an exact deadline or a clock-setting
        # operation. The capture journal must remain empty all the way through.
        initial = self.crop(before, CLOCK)
        deadline = time.monotonic() + 75
        index = 0
        while time.monotonic() < deadline:
            time.sleep(5)
            index += 1
            frame, actions = self.capture(f"idle-clock-{index:02d}")
            self.assertEqual(actions, [])
            self.assert_crop(frame, FIELDS, "idle context")
            self.assert_crop(frame, TIME_LABEL, "idle Time label")
            if self.crop(frame, CLOCK) != initial:
                return
        self.fail(f"{self.session}: no change to rendered clock during idle observation")

    def test_modifier_preview_cancel_and_idle_clock(self):
        time.sleep(1)
        before, actions = self.capture("boot-stock")
        self.assertEqual(actions, [])
        self.assert_crop(before, FIELDS, "boot context")
        self.assert_crop(before, TIME_LABEL, "boot Time label")
        self.idle_clock(before)
        clear = (POPUP_AREA, self.crop(before, POPUP_AREA))

        # Negative control: same origin and first-row destination without Ctrl.
        # Moving out of the bar while down cancels ordinary field tracking.
        self.invoke("mouse", 399, 8, "--button", 1, "--phase", "down")
        time.sleep(.6)
        self.invoke("mouse", 430, 21)
        time.sleep(.15)
        self.invoke("mouse", 430, 21, "--button", 1, "--phase", "up")
        time.sleep(.35)
        self.assert_crop(self.capture("plain-drag-no-chooser")[0], clear, "ordinary drag")

        # Only the first-stage Add/Remove choices are selected. The resulting
        # second-stage rows would commit a change; never click one.
        for name, row, oracle in (("add", 21, ADD), ("remove", 34, REMOVE)):
            self.preview(name, row, oracle, clear)
            self.click(610, 195)  # Outside both second-stage menu rectangles.
            reset = self.capture(f"{name}-cancelled")[0]
            self.assert_crop(reset, clear, f"{name} popup dismissed")
            self.assert_crop(reset, FIELDS, f"{name} status unchanged")

        # Same origin without Ctrl after both gestures: the ordinary readtable
        # popup is not shadowed by a stuck modifier. Never select a readtable.
        self.click(399, 8)
        self.assert_crop(self.capture("readtable-preview")[0], READTABLE, "readtable labels")
        self.click(610, 195)
        reset, _ = self.capture("readtable-cancelled")
        self.assert_crop(reset, clear, "readtable popup dismissed")
        self.assert_crop(reset, FIELDS, "readtable status unchanged")
        self.click(150, 300)
        self.invoke("type", "(il:logout)")
        final = self.invoke("wait", "--timeout", 20)
        self.assertEqual(final["termination_reason"], "launcher_exited")
        self.assertEqual(final["termination"]["launcher"]["returncode"], 0)
        self.assertEqual(final["termination"]["xvfb"]["returncode"], 0)
        self.assertFalse(final["forced_stop"])
        self.assertFalse(final["state_may_be_incomplete"])
        self.assertEqual(final["base_sysout_after"]["sha256"], BASE_SHA)
