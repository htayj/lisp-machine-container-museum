"""Opt-in native File Package oracle; no guest or external inputs by default."""

import hashlib
import json
import os
from pathlib import Path
import re
import stat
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
SOURCE = "MUSEUMFPSEL"


@unittest.skipUnless(os.environ.get("MEDLEY_FILE_PACKAGE_LIVE") == "1",
                     "set MEDLEY_FILE_PACKAGE_LIVE=1 for the pinned private Xvfb oracle")
class FilePackageOracle(unittest.TestCase):
    def invoke(self, who, command, *args):
        result = subprocess.run([sys.executable, str(HARNESS), command, self.sessions[who], *map(str, args)],
                                cwd=ROOT, text=True, capture_output=True, timeout=55, check=False)
        self.assertEqual(result.returncode, 0, f"{who} {command}: {result.stderr or result.stdout[-1000:]}")
        return json.loads(result.stdout)

    def start(self, who):
        self.sessions[who] = f"med-fp-{self.nonce}-{who}"
        self.addCleanup(self.invoke, who, "stop")
        run = self.invoke(who, "start", "--sysout", "full")
        self.assertEqual(run["sysout_evidence"], "verified-launch-plan")
        self.assertEqual({k: run["launch_plan"][k] for k in PROFILE}, PROFILE)
        self.assertEqual(run["provenance"]["tools"]["harness"]["sha256"], self.harness_sha)
        self.guest[who] = SESSIONS / self.sessions[who] / run["generation"] / "guest"
        self.assertEqual(list(self.guest[who].iterdir()), [])
        self.assertEqual(self.invoke(who, "mouse", 156, 300, "--button", 1)["result"], "dispatched")

    def type(self, who, form):
        self.assertEqual(hashlib.sha256(HARNESS.read_bytes()).hexdigest(), self.harness_sha,
                         "harness changed during the experiment")
        self.assertEqual(self.invoke(who, "type", form)["result"], "dispatched")

    def shot(self, who, label):
        shot = self.invoke(who, "screenshot", label)
        self.assertEqual(shot["session"], self.sessions[who])
        self.assertEqual((shot["width"], shot["height"]), (1222, 822))

    def export(self, who, name, *forms):
        leaf = self.guest[who] / name
        self.assertFalse(leaf.exists())
        self.type(who, f'(with-open-file (s "{{UNIX}}/state/{name}" :direction :output :if-exists :error) ')
        for form in forms:
            self.type(who, form + " ")
        self.type(who, '(format s "~%FP-DONE~%"))')
        deadline = time.monotonic() + 12
        while time.monotonic() < deadline:
            if leaf.is_file():
                result = leaf.read_text(encoding="ascii")
                if result.endswith("\nFP-DONE\n"):
                    return result.removesuffix("\nFP-DONE\n").strip()
            time.sleep(.075)
        self.shot(who, f"failed-{Path(name).stem}")
        self.fail(f"missing/incomplete export {name} in {self.sessions[who]}")

    def leaves(self, who):
        return {p.name for p in self.guest[who].iterdir() if p.name.upper().startswith(SOURCE)}

    def file_bytes(self, who, leaf):
        source = self.guest[who] / leaf
        info = source.lstat()
        self.assertTrue(stat.S_ISREG(info.st_mode))
        self.assertLess(info.st_size, 32_768)
        return source.read_bytes()

    def transfer(self, sender, leaf, recipient, target):
        data = self.file_bytes(sender, leaf)
        with (self.guest[recipient] / target).open("xb") as stream:
            stream.write(data)
        self.assertEqual(self.file_bytes(recipient, target), data)

    def logout(self, who):
        self.type(who, "(il:logout)")
        final = self.invoke(who, "wait", "--timeout", 20)
        self.assertEqual(final["status"], "stopped")
        self.assertEqual(final["termination_reason"], "launcher_exited")
        self.assertEqual(final["guest_exit"], {"kind": "natural_wrapper_exit", "direct_status_observed": False})
        self.assertEqual([final["termination"][p]["returncode"] for p in ("launcher", "xvfb")], [0, 0])
        self.assertEqual(final["base_sysout_after"]["sha256"], PROFILE["source_sysout_sha256"])
        self.assertFalse(final["forced_stop"])
        self.assertFalse(final["wrapper_kill_escalated"])
        self.assertFalse(final["state_may_be_incomplete"])
        self.assertIsNone(final["guest_save_verified"])
        self.assertFalse(final["guest_persistence_verified"])

    def test_file_package_cold_roundtrip_and_remake(self):
        self.nonce = uuid.uuid4().hex[:10]
        self.sessions, self.guest = {}, {}
        self.harness_sha = hashlib.sha256(HARNESS.read_bytes()).hexdigest()
        self.start("writer")
        self.type("writer", "(defun fp-select-a () 1127)")
        self.type("writer", "(defun fp-select-b () 2219)")
        self.assertEqual(self.export("writer", "unfiled.out",
            "(format s \"~s\" (list (fp-select-a) (fp-select-b) (il:whereis 'fp-select-a 'il:functions)))"),
            "(1127 2219 NIL)")
        self.type("writer", "(il:addtofile 'fp-select-a 'il:functions 'il::museumfpsel)")
        self.shot("writer", "create-confirmation")
        self.assertEqual(self.invoke("writer", "key", "y")["result"], "dispatched")
        self.assertEqual(self.export("writer", "filed.out",
            "(il:addtofile 'fp-select-b 'il:functions 'il::museumfpsel)",
            "(format s \"~s\" (list (il:whereis 'fp-select-a 'il:functions) (il:whereis 'fp-select-b)))"),
            "((IL:MUSEUMFPSEL) (IL:MUSEUMFPSEL))")
        self.assertEqual(self.leaves("writer"), set())
        first_name = self.export("writer", "write.out", "(format s \"~s\" (il:makefile 'il::museumfpsel))")
        self.assertIn("{DSK}<state>MUSEUMFPSEL.;1", first_name)
        self.assertEqual(self.leaves("writer"), {SOURCE})
        first = self.file_bytes("writer", SOURCE)
        self.assertIn(b"1127", first)
        self.assertIn(b"2219", first)
        self.type("writer", "(defun fp-select-a () 3347)")
        remake_name = self.export("writer", "remake.out",
            "(format s \"~s\" (il:makefile 'il::museumfpsel 'il::remake))")
        self.assertIn("{DSK}<state>MUSEUMFPSEL.;2", remake_name)
        leaves = self.leaves("writer")
        remake_leaf = SOURCE
        remake = self.file_bytes("writer", remake_leaf)
        self.assertNotEqual(first, remake)
        self.assertIn(b"2219", remake)
        self.assertNotIn(b"1127", remake)
        self.assertIn(b":PREVIOUS-DATE", remake)
        self.assertTrue(any(self.file_bytes("writer", p) == first for p in leaves - {remake_leaf}))
        self.shot("writer", "remake")

        compile_result = self.export("writer", "compile.out",
            "(format s \"~s\" (multiple-value-list (compile-file \"{DSK}<state>MUSEUMFPSEL.;2\")))")
        self.assertRegex(compile_result, re.compile(r"MUSEUMFPSEL.*DFASL", re.I))
        binary_leaf = next(p for p in self.leaves("writer") if ".dfasl" in p.lower())
        self.shot("writer", "compile")
        self.logout("writer")

        self.start("source")
        self.assertEqual(self.export("source", "cold.out",
            "(format s \"~s\" (list (fboundp 'fp-select-a) (fboundp 'fp-select-b) (il:whereis 'fp-select-a)))"),
            "(NIL NIL NIL)")
        self.transfer("writer", remake_leaf, "source", SOURCE)
        self.assertEqual(self.leaves("source"), {SOURCE})
        self.type("source", "(setq il::dwimflg nil)")
        selected = self.export("source", "selective.out",
            "(format s \"~s~%\" (il:loadfns '(fp-select-a fp-absent-z) \"{DSK}<state>MUSEUMFPSEL.;1\"))",
            "(format s \"~s\" (list (and (fboundp 'fp-select-a) (fp-select-a)) (fboundp 'fp-select-b) (fboundp 'fp-absent-z) (il:whereis 'fp-select-a)))")
        self.assertEqual(selected, r"(FP-SELECT-A (IL:NOT-FOUND\: FP-ABSENT-Z))" "\n(3347 NIL NIL NIL)")
        self.shot("source", "loadfns")
        self.assertEqual(self.export("source", "loaded.out",
            "(il:load \"{DSK}<state>MUSEUMFPSEL.;1\")",
            "(format s \"~s\" (list (fp-select-a) (fp-select-b) (il:whereis 'fp-select-a) (il:whereis 'fp-select-b)))"),
            "(3347 2219 (IL:MUSEUMFPSEL) (IL:MUSEUMFPSEL))")
        self.shot("source", "full-source-load")
        self.assertEqual(self.export("source", "whereis-files.out",
            "(format s \"~s\" (il:whereis 'fp-select-a 'il:functions t))"),
            "(IL:MUSEUMFPSEL)")
        self.logout("source")
        self.assertEqual(self.file_bytes("source", SOURCE), remake)

        self.start("binary")
        self.assertEqual(self.export("binary", "cold.out",
            "(format s \"~s\" (list (fboundp 'fp-select-a) (fboundp 'fp-select-b) (il:whereis 'fp-select-a)))"),
            "(NIL NIL NIL)")
        self.transfer("writer", binary_leaf, "binary", SOURCE + ".DFASL")
        self.assertEqual(self.leaves("binary"), {SOURCE + ".DFASL"})
        self.assertEqual(self.export("binary", "compiled-load.out",
            "(il:load \"{DSK}<state>MUSEUMFPSEL.DFASL;1\")",
            "(format s \"~s\" (list (fp-select-a) (fp-select-b) (il:whereis 'fp-select-a) (compiled-function-p (symbol-function 'fp-select-a))))"),
            "(3347 2219 (IL:MUSEUMFPSEL) T)")
        self.shot("binary", "compiled-load")
        self.logout("binary")
        self.assertEqual(self.file_bytes("binary", SOURCE + ".DFASL"), self.file_bytes("writer", binary_leaf))


if __name__ == "__main__":
    unittest.main()
