"""Pinned Medley HARDCOPYW file-only oracle; never invokes printer or PDF routing.

Opt in with RUN_MEDLEY_HARDCOPY=1 and verified private Xvfb prerequisites.
MEDLEY_HARDCOPY_SOURCE may point at the public pinned Medley source checkout;
only one hash-pinned upstream Courier metrics file is read. An optional unused
MEDLEY_HARDCOPY_SESSION name makes the ignored evidence easier to locate.
"""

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
AREA = ROOT / "build/medley-computer-use"
BASE_SHA = "895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b"
METRICS = "COURIER00-MRR.MEDLEYPOSTSCRIPTFONT"
METRICS_SHA = "0b2c12f07d946383c972b6fe2cc76f52ec3b270b50daccfe285665a1944091d1"
BASENAME = "museum-hardcopy.ps"
# Strings are 16 bits, listed in guest screen order (top to bottom).
ROWS = (0x0180, 0x03C0, 0x07E0, 0x0FF0, 0xC003, 0x6006, 0x300C, 0x1818)
PROBE = f'''(let ((b (il::bitmapcreate 16 8 1))
                    (old (il::fontdeviceprop 'il::postscript 'il::fontdirectories)))
  (loop for row in '({' '.join(f'#x{row:04X}' for row in ROWS)})
        for y downfrom 7 do
          (dotimes (x 16) (il::bitmapbit b x y (ldb (byte 1 (- 15 x)) row))))
  (let ((result
         (unwind-protect
             (progn
               (il::fontdeviceprop 'il::postscript 'il::fontdirectories
                                   (list "{{UNIX}}/state/hc-fonts/"))
               (il::hardcopyw b "{{UNIX}}/state/{BASENAME}" nil 1 nil nil
                              "Museum synthetic bitmap"))
           (il::fontdeviceprop 'il::postscript 'il::fontdirectories old))))
    (unless (and (string-equal (string result) "{{UNIX}}<state>{BASENAME}")
                 (equal (il::fontdeviceprop 'il::postscript 'il::fontdirectories) old))
      (error "Unexpected hardcopy result or font directory"))
    (with-open-file (s "{{UNIX}}/state/hc-complete.txt" :direction :output :if-exists :error)
      (write-line (string result) s))
    result))'''

# This is a bounded witness decoder, not a general PostScript interpreter.
# Reject alternate encodings instead of passing guest output to a renderer.
PAGE = re.compile(rb"%%BeginPageSetup\n/savepage save def\n"
                  rb"0\.01 imagesizefactor mul dup scale\n%%EndPageSetup\n"
                  rb"gsave\n 0 rotate \n 79200 61200 0 0 CLP\n"
                  rb"/bitbltsave save def \d+ \d+ translate 1600 800 scale 16 8 true thebitimage\n"
                  rb"((?:[0-9A-Fa-f]{4}\n){8})\nbitbltsave restore\n"
                  rb"grestore savepage restore showpage\n\n%%Trailer\n\Z")


def decode_witness(raw):
    """Verify the pinned one-page file envelope and return top-to-bottom rows."""
    if not 0 < len(raw) <= 10_000 or not raw.isascii():
        raise ValueError("not the bounded ASCII PostScript witness")
    data = b"\n".join(raw.splitlines()) + b"\n"
    if not data.startswith(f"%!PS-Adobe-2.0\n%%Title: {{UNIX}}<state>{BASENAME}\n".encode("ascii")):
        raise ValueError("unexpected header or destination")
    if b"[biwid 0 0 bihgt 0 0]" not in data or b"maskp { imagemask } { image } ifelse" not in data:
        raise ValueError("unexpected bitmap matrix or operation")
    preamble, sep, page = data.partition(b"%%Page: 1 1\n")
    match = PAGE.fullmatch(page)
    if not sep or b"%%Page:" in preamble or not match:
        raise ValueError("expected one completed bitmap page and trailer")
    return tuple(int(row, 16) for row in reversed(match[1].splitlines()))


def read_bounded(path, limit):
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as stream:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise ValueError(f"not a regular file: {path.name}")
        data = stream.read(limit + 1)
        if len(data) > limit:
            raise ValueError(f"oversized file: {path.name}")
        return data


class ParserTests(unittest.TestCase):
    def test_decoder_reads_ascii_mask_in_bottom_first_file_order(self):
        # Invented token stream exercises the inert witness parser, not a PS renderer.
        raw = (f"%!PS-Adobe-2.0\r%%Title: {{UNIX}}<state>{BASENAME}\r".encode()
               + b"[biwid 0 0 bihgt 0 0]\nmaskp { imagemask } { image } ifelse\n"
               b"%%Page: 1 1\n%%BeginPageSetup\n/savepage save def\n"
               b"0.01 imagesizefactor mul dup scale\n%%EndPageSetup\n"
               b"gsave\n 0 rotate \n 79200 61200 0 0 CLP\n"
               b"/bitbltsave save def 1 2 translate 1600 800 scale 16 8 true thebitimage\n"
               b"1818\n300C\n6006\nC003\n0FF0\n07E0\n03C0\n0180\n\nbitbltsave restore\n"
               b"grestore savepage restore showpage\n\n%%Trailer\n")
        self.assertEqual(decode_witness(raw), ROWS)
        for bad in (raw.replace(b"16 8 true", b"8 16 true"), raw.replace(b"showpage", b""),
                    raw.replace(b"C003", b"c0z3"), raw + b"%%Page: 2 2\n"):
            with self.assertRaises(ValueError):
                decode_witness(bad)

    def test_decoder_rejects_header_only_or_unbounded_output(self):
        for raw in (b"", b"%PDF-1.7\n", b"x" * 10_001,
                    f"%!PS-Adobe-2.0\r%%Title: {{UNIX}}<state>{BASENAME}\r%%EndSetup\r".encode()):
            with self.subTest(size=len(raw)), self.assertRaises(ValueError):
                decode_witness(raw)


@unittest.skipUnless(os.environ.get("RUN_MEDLEY_HARDCOPY") == "1", "private hardcopy oracle opt-in")
class HardcopyOracle(unittest.TestCase):
    def invoke(self, action, *args):
        result = subprocess.run([sys.executable, str(HARNESS), action, self.session, *map(str, args)],
                                cwd=ROOT, capture_output=True, text=True, timeout=80)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_one_postscript_bitmap_to_fresh_private_file(self):
        source = Path(os.environ.get("MEDLEY_HARDCOPY_SOURCE", ROOT / "build/research/med-src/medley"))
        metrics = read_bounded(source / "fonts/medleypostscriptfonts" / METRICS, 6675)
        self.assertEqual((len(metrics), hashlib.sha256(metrics).hexdigest()), (6675, METRICS_SHA))
        self.session = os.environ.get("MEDLEY_HARDCOPY_SESSION", "hardcopy-" + uuid.uuid4().hex[:12])
        self.assertRegex(self.session, r"\A[a-zA-Z0-9][a-zA-Z0-9_-]{0,47}\Z")
        session = AREA / self.session
        AREA.mkdir(parents=True, exist_ok=True)
        session.mkdir(mode=0o700)  # Never take over or stop an existing session.
        self.addCleanup(lambda: self.invoke("stop") if (session / "current").is_file() else None)
        run = self.invoke("start", "--sysout", "full")
        self.assertEqual(run["sysout_evidence"], "verified-launch-plan")
        self.assertEqual(run["launch_plan"]["source_sysout_sha256"], BASE_SHA)
        generation = session / run["generation"]
        guest = generation / "guest"
        fonts = guest / "hc-fonts"
        fonts.mkdir(mode=0o700)
        with (fonts / METRICS).open("xb") as fd:
            fd.write(metrics)
        with (guest / "hc-probe.lisp").open("x", encoding="ascii") as fd:
            fd.write(PROBE)
        output = guest / BASENAME
        marker = guest / "hc-complete.txt"
        self.assertFalse(output.exists())
        self.invoke("mouse", 150, 300, "--button", 1, "--phase", "down")
        time.sleep(0.3)
        self.invoke("mouse", 150, 300, "--button", 1, "--phase", "up")
        self.invoke("type", '(with-open-file (s "{UNIX}/state/hc-probe.lisp") (eval (read s)))')
        # Wait for the explicit return token; file creation alone happens even on failure.
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline:
            if marker.is_file() and read_bounded(marker, 128).strip() == f"{{UNIX}}<state>{BASENAME}".encode():
                break
            time.sleep(0.1)
        cap = self.invoke("screenshot", "hardcopy-result")
        self.assertEqual((cap["generation"], cap["width"], cap["height"]), (run["generation"], 1222, 822))
        png = (generation / "captures" / cap["png"]).read_bytes()
        self.assertEqual(hashlib.sha256(png).hexdigest(), cap["png_sha256"])
        self.assertEqual(read_bounded(marker, 128).strip(), f"{{UNIX}}<state>{BASENAME}".encode())
        before = read_bounded(output, 10_000)
        self.assertEqual(decode_witness(before), ROWS)
        self.invoke("type", "(il:logout)")
        final = self.invoke("wait", "--timeout", 20)
        self.assertEqual((final["status"], final["termination_reason"]), ("stopped", "launcher_exited"))
        self.assertFalse(final["forced_stop"])
        self.assertFalse(final["state_may_be_incomplete"])
        self.assertEqual(final["termination"]["launcher"]["returncode"], 0)
        self.assertEqual(final["base_sysout_after"]["sha256"], BASE_SHA)
        self.assertEqual(read_bounded(output, 10_000), before)
