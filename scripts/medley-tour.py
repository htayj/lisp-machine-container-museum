#!/usr/bin/env python3
"""Replay the pinned full.sysout guided tour using only private Medley harness input.

Captures and input records remain in the harness generation. This replays the cold
boot through logout; the harness cannot boot the resulting save with --resume.
"""

import argparse
from contextlib import contextmanager
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import signal
import stat
import subprocess
import sys
import time
import uuid

ROOT = Path(__file__).resolve().parents[1]
HARNESS = ROOT / "scripts/medley-computer-use.py"
SESSIONS = ROOT / "build/medley-computer-use"
PROFILE = {
    "source_kind": "full",
    "release": "medley-261130-635f9f8f_260319-9259716e",
    "source_sysout_sha256": "895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b",
    "maiko_sha256": "f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc",
    "greet_sha256": "73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034",
    "archive_sha256": "c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1",
}
DOC = "museum-tedit-witness.tedit"
GUEST_DOC = "{UNIX}<state>" + DOC
FILES = {"alpha.txt": b"ALPHA: one\n", "beta.txt": b"BETA: two\nextra line\n",
         "gamma.txt": b"GAMMA: three\n"}
GEOMETRY = {"width": 1222, "height": 822, "x": 0, "y": 0, "screen": 0}

# Small RGB8 crops in the pinned client, excluding time, object addresses, and
# (where possible) the blinking caret. These are behavioral checkpoints, not a
# general-purpose screen reader. Unexpected layout aborts before the next action.
CHECKPOINTS = {
    "00-boot": ("22x9+11+294", "8a7f456b02a4451dc26611c9b737426672e068224c44132ff32f0c28dd1105aa"),
    "01-exec-result": ("340x79+11+291", "a54bf9c7055bc95eba20ef31abeeb24c5b9bbc3cbd2ecbc8f5a85fa03b518450"),
    "02-background-open": ("50x13+705+254", "ac56a9eb92c5a022aad1e0bf65521013bbd2f55a5b23a84e081a4eebfb5028c5"),
    "02-background-exec-highlight": ("50x13+705+254", "457767085c89f1d7b0bb5841c3c7fd914089c371ab366d95d4509d2862ff9b87"),
    "02-background-off-grid": ("50x13+705+254", "ac56a9eb92c5a022aad1e0bf65521013bbd2f55a5b23a84e081a4eebfb5028c5"),
    "02-background-canceled": ("50x13+705+254", "55178bfcdbd48b42b56ed98eacffff711f1e2a18063a9048546d95a2f971b605"),
    "03-sedit-before": ("185x24+11+379", "447964dbe60e84e625a026bf486803917d41b6652ed06899cab910367cfa9667"),
    "03-sedit-open": ("110x14+603+288", "54ff3753986f4e4d0083f9b30cb1ab744627ad5c763af885c83b3d64aa7c03f6"),
    "03-sedit-middle-title": ("85x13+852+0", "797e8469db7d7c2047db3108e37f0602e1a505e34816be570a52794e2bfc1f48"),
    "03-sedit-dirty": ("100x13+603+288", "22a0563618d492e10fed39c779cb4ff457901340959d88a3d273ab3d1c1b6ef3"),
    "03-sedit-done": ("345x12+9+37", "19c8f7844e199dd8dfb606f438a4df7a462ff662ecb303b344c0afa8c6004470"),
    "03-sedit-after": ("185x24+11+379", "620c10cddb36a10667244156094f05f7bd6737db37c1882c8dfdb1ebda15fd84"),
    "03-sedit-right-title": ("40x12+864+128", "9bfb21eb73a3caa70ef6f4533d18dcf907c88dee69bbc3a7e13880c440123bae"),
    "03-sedit-closed": ("35x10+595+255", "c21776983df185c8900f572c64190120583930b255411f94d7dfc03a2351cdad"),
    "04-tedit-open": ("120x13+582+330", "db7ee2953cd0877820a816ca334eec7752303cdb1bce708cf655df5e89864b3c"),
    "04-tedit-dirty": ("140x13+582+330", "e0209edef01d06a1a1d63e8c30100f53dc7c3d8bc111926e9fdc0f9db92865cc"),
    "04-tedit-put-menu": ("30x12+924+206", "2de01b87387a75fa5b143e0a8454a2f2785f5c2b8a6627cf98d05e8de798df2b"),
    "04-tedit-put-prompt": ("42x10+583+313", "8c9c69506785126b7884dad385783793f2883d8d3844fbfc688d30f1ea8beca7"),
    "04-tedit-saved": ("290x15+582+328", "06c3b41eb343b2c7a4514d35b5ba8b4bbea821f173f2f0e822b91250e822a866"),
    "04-tedit-first-quit-menu": ("30x12+924+311", "869fb2bdb5ab4a97b83905568d116bb21ea08a38a7568b099d33e78f95e08dfc"),
    "04-tedit-first-closed": ("40x12+582+330", "f6657b8c16fdc8f1fd2bc33796ddf9b929f0ed0e920ff596f9cc020f2732e458"),
    "04-tedit-empty-again": ("120x13+582+330", "3237c8e057bef394e71528e9219d2d70e28ad66eb0e94ca1ba45ca70bad459b0"),
    "04-tedit-get-menu": ("30x12+924+219", "e453af7a15a89b4e535afa037574588297d830fad8ff5afe9feecdc3fed3b5e0"),
    "04-tedit-get-prompt": ("64x10+583+313", "8a43bde1248dfdc532b5e3ae8cb28119bff9b78a9a27f75eb5c4d1497272cb25"),
    "04-tedit-reopened": ("290x47+582+328", "5605e8e359ba1c2bd7e805cbc8cd164698da235220b446310ef6161afeb9ee2e"),
    "04-tedit-second-quit-menu": ("30x12+924+311", "869fb2bdb5ab4a97b83905568d116bb21ea08a38a7568b099d33e78f95e08dfc"),
    "04-tedit-second-closed": ("40x12+582+330", "f6657b8c16fdc8f1fd2bc33796ddf9b929f0ed0e920ff596f9cc020f2732e458"),
    "05-browser-initial": ("130x17+440+268", "523c6d4e160af951e53d68af8445d0455f0451f3654e002e7d7e1cf4ca94ee8f"),
    "05-browser-selected": ("90x12+441+321", "ae0936e52cb8b26fc9a88b2316cd84e5e9ae746458e90312e2d2560bf14069fc"),
    "05-browser-sort": ("109x52+996+380", "cb53d5b654bda869a4eabcce6c8439c6661cca1939f2d07ce119a867be224fab"),
    "05-browser-stale": ("100x13+443+337", "fcdfa9897528eda76a1ad324610c29cf3734cb3555e2d9f018027b0d74ebbfa2"),
    "05-browser-recomputed": ("100x13+443+337", "dec002cbe535607a4060cfce973dcacac8318a69c7f84505c6b986529b6301fe"),
    "05-browser-close-menu": ("40x12+704+252", "9bfb21eb73a3caa70ef6f4533d18dcf907c88dee69bbc3a7e13880c440123bae"),
    "05-browser-closed": ("90x17+690+252", "98b2b5ceadf41c0bdcb0422c78c1a88780c053b7c89f1afbed33ee822590c4b9"),
    "06-inspector-chooser": ("78x12+211+291", "6b027fa8c78fb58c82d64b3f97bbbe8b779b78296e8a198a9db557b80a5efede"),
    "06-inspector-alist": ("88x29+513+306", "2336a609e7f2456dc22e61444d6253e3cc42201275135ec7c4dea912ac2444af"),
    "06-inspector-selected": ("29x13+565+307", "e38fa7e4ac3983832fe2b3077452dd383c3d37d06ba7b1fffcd79937f07f16dd"),
    "06-inspector-transfer-menu": ("79x12+673+270", "4e5fc19126378c7b534c0c3e2b2ee563ef8632840ad813cef1d77bab0d5bb2f6"),
    "06-inspector-exec-value": ("120x24+11+379", "03a7c970bcbae0ed2bdb946abdf2528f333a1c110cb0c053d70a4c555f568cc6"),
    "06-inspector-tag-menu": ("55x12+686+282", "3f633faf26b7a81c8d6511fe387ba31576aaa348769ffbc4a0e8a6b9f65cdaeb"),
    "06-inspector-tag-prompt": ("25x12+512+272", "1c6de289785cab003b8dc32355a4779d7334df8433369e6a6398b061c832fd67"),
    "06-inspector-tagged": ("205x15+511+290", "46900b572984f7956e96be4e39a8af7c5713ec80c6d2989c3814af2f9ba28424"),
    "06-inspector-close-menu": ("40x12+684+288", "adc20425d96f23a181b92fb7725005ffd62b645b0caac1af1b832cfabe2204db"),
    "06-inspector-closed": ("100x20+510+289", "c4612e2e9d9bd6415a0443c62822eaa9d16933bba3ed49899bda6186c9a7cd30"),
    "07-grapher-tree": ("180x28+578+300", "3c8305cac5e1ad04cc7f4bd6c8e79a9e66d1baa91f41d760e6bc98ad4a3af7ee"),
    "07-grapher-border-menu": ("44x11+670+407", "b91f99ccce9d0b48a6309a22afe316563e74bf0b181a5bc6fd8ea550dc163c73"),
    "07-grapher-border-prompt": ("185x40+9+5", "59867dbc7f1d4d294597213595de44070c31cf518e63a22955f9287ebe930c05"),
    "07-grapher-bordered": ("180x30+578+299", "7994c019ff8e3aed64160e4dc3bd4c4ed21b9c1510ea503e4d3e94ba55c714cd"),
    "07-grapher-stop-menu": ("40x12+658+378", "70a0e7017cf363310c419be886c608b26f2a12f1cc68c1991382fc5323615bb2"),
    "07-grapher-closed": ("135x50+575+279", "870edbf67ccd091b3029a03bc796af9b48d471e112c16dec7abbc1ffcb283fa5"),
    # Check the numbered prompt, not the asynchronously refreshed WhoLine TTY label.
    "08-exec-before-logout": ("17x12+11+406", "753e3b26fa8933ffa1db7e1074ea7df2a2391e2dce3f051000d529bc0fc9d18d"),
}


def identity(path):
    data = path.read_bytes()
    return {"bytes": len(data), "sha256": sha256(data).hexdigest()}


def private_dir(path):
    if path.resolve() != path:
        raise RuntimeError(f"symlink in private directory path: {path.name}")
    info = path.stat(follow_symlinks=False)
    if not stat.S_ISDIR(info.st_mode) or info.st_mode & 0o077 or info.st_uid != os.getuid():
        raise RuntimeError(f"not an owner-only directory: {path.name}")


@contextmanager
def open_private_dir(path, *, dir_fd=None):
    if dir_fd is None:
        private_dir(path)
    directory = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=dir_fd)
    try:
        info = os.fstat(directory)
        if info.st_mode & 0o077 or info.st_uid != os.getuid():
            raise RuntimeError(f"not an owner-only directory: {path}")
        yield directory
    finally:
        os.close(directory)


def read_doc(guest):
    """Read only a bounded regular leaf under the private guest directory."""
    with open_private_dir(guest) as directory:
        fd = os.open(DOC, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=directory)
        with os.fdopen(fd, "rb") as stream:
            info = os.fstat(stream.fileno())
            limit = 16_384  # The two-line native fixture is about 1.2 KiB.
            if (not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid() or
                    info.st_nlink != 1 or not 0 < info.st_size <= limit):
                raise RuntimeError("unsafe or unexpectedly large native TEdit fixture")
            raw = stream.read(limit + 1)
            if len(raw) != info.st_size:
                raise RuntimeError("TEdit fixture changed during inspection")
            return raw


def crop_digest(cap, crop, run_dir):
    magick = cap["provenance"]["tools"]["magick"]["path"]
    png = run_dir / "captures" / cap["png"]
    # Decode only the host-owned PNG that the harness just wrote, never a guest path.
    pixels = subprocess.check_output(
        [magick, "png:-", "-crop", crop, "+repage", "-alpha", "off", "-depth", "8", "rgb:-"],
        input=png.read_bytes(), timeout=5,
    )
    return sha256(pixels).hexdigest()


def invoke(action, session, *args):
    argv = [sys.executable, str(HARNESS), action, session, *map(str, args)]
    with subprocess.Popen(argv, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          text=True, start_new_session=True) as child:
        deadline = time.monotonic() + 85
        try:
            try:
                out, err = child.communicate(timeout=85)
            except KeyboardInterrupt:
                # Let the harness finish publishing startup/process records (or
                # the dispatch outcome) before run() calls its supervised stop.
                child.communicate(timeout=max(0.1, deadline - time.monotonic()))
                raise
        except subprocess.TimeoutExpired:
            child.kill()
            child.communicate()
            raise
        if child.returncode:
            raise RuntimeError(f"{action}: {err.strip() or out.strip()}")
    return json.loads(out)


class Tour:
    def __init__(self, session, generation, call=invoke, pause=time.sleep):
        self.session = session
        self.generation = generation
        self.run_dir = SESSIONS / session / generation
        self.call = call
        self.pause = pause
        self.captures = []
        self.document = None

    def harness(self, action, *args):
        return self.call(action, self.session, *args)

    def capture(self, label):
        expected_checkpoint = CHECKPOINTS.get(label)
        # Permit delayed guest repaint, never retry a click or key automatically.
        for attempt in range(3):
            cap = self.harness("screenshot", label)
            if cap["generation"] != self.generation or cap["window"]["geometry"] != GEOMETRY:
                raise RuntimeError(f"unexpected generation or client geometry at {label}")
            record = {key: cap[key] for key in ("png", "png_sha256", "pixel_sha256", "captured_at", "window")}
            record["through_sequence"] = len(cap["actions"])
            self.captures.append(record)
            if expected_checkpoint is None:
                return cap
            crop, expected = expected_checkpoint
            actual = crop_digest(cap, crop, self.run_dir)
            record["checkpoint"] = {"crop": crop, "sha256": actual, "matched": actual == expected}
            if actual == expected:
                return cap
            if attempt < 2:
                self.pause(0.45)
        raise RuntimeError(f"visual checkpoint {label} did not match {crop}: {actual}")

    def act(self, action, *args, delay=0.45):
        self.harness(action, *args)
        self.pause(delay)

    def move(self, point, delay=0.4):
        self.act("mouse", *point, delay=delay)

    def phase(self, point, button, phase):
        self.act("mouse", *point, "--button", button, "--phase", phase)

    def hold(self, point, button):
        self.move(point)
        self.phase(point, button, "down")

    def release(self, point, button):
        self.phase(point, button, "up")

    def click(self, point, button=1):
        self.hold(point, button)
        self.release(point, button)

    def menu(self, anchor, button, label, target):
        self.hold(anchor, button)
        self.capture(label)
        self.move(target)
        self.release(target, button)

    def exec_focus(self):
        self.click((210, 304))

    def text(self, text):
        self.act("type", text, delay=0.7)

    def line(self, text):
        self.text(text)
        self.act("key", "Return", delay=0.7)

    def exec_label(self):
        self.exec_focus()
        for form in ("(defun museum-label (name) (list 'exhibit name))",
                     "(museum-label 'medley)", "(second *)"):
            self.text(form)
        self.capture("01-exec-result")

    def background(self):
        anchor, outside = (683, 293), (683, 293)
        self.hold(anchor, 3)
        self.capture("02-background-open")
        self.move((731, 260))
        self.capture("02-background-exec-highlight")
        self.move(outside)
        self.capture("02-background-off-grid")
        self.release(outside, 3)
        self.capture("02-background-canceled")

    def sedit(self):
        self.exec_focus()
        self.text("(defun museum-edit-witness (x) (+ x 42))")
        self.text("(museum-edit-witness 8)")
        self.capture("03-sedit-before")
        self.text("(progn (il:editmode 'il:display) (il:editf museum-edit-witness))")
        self.hold((620, 250), 1)
        self.move((1110, 550))
        self.release((1110, 550), 1)
        self.capture("03-sedit-open")
        # Inspect the optional Commands popup while SEdit still owns the TTY.
        self.hold((850, 258), 2)
        self.capture("03-sedit-middle-title")
        self.move((770, 290))
        self.release((770, 290), 2)
        self.click((648, 295), 2)
        self.text("73")
        self.capture("03-sedit-dirty")
        self.act("key", "ctrl+x")
        self.capture("03-sedit-done")
        # Done should return the guest TTY to Exec without an extra focus click.
        self.text("(museum-edit-witness 8)")
        self.capture("03-sedit-after")
        self.menu((850, 258), 3, "03-sedit-right-title", (885, 135))
        self.capture("03-sedit-closed")

    def tedit(self):
        self.exec_focus()
        self.text('(il:tedit nil (il:createw (il:createregion 580 120 520 350) "Museum TEdit"))')
        self.capture("04-tedit-open")
        self.line("Sparrow trail: text written in TEdit.")
        self.text("Second line: reopen witness 73.")
        self.capture("04-tedit-dirty")
        self.menu((890, 336), 2, "04-tedit-put-menu", (940, 211))
        self.capture("04-tedit-put-prompt")
        self.line(GUEST_DOC)
        self.capture("04-tedit-saved")
        raw = read_doc(self.run_dir / "guest")
        if not (raw.startswith(b"Sparrow trail: text written in TEdit.") and
                b"Second line: reopen witness 73." in raw and raw.endswith(b"\x7a\xba")):
            raise RuntimeError("native TEdit save is missing the expected lines or trailer")
        self.document = {"filename": DOC, "bytes": len(raw), "sha256": sha256(raw).hexdigest()}
        self.menu((890, 336), 2, "04-tedit-first-quit-menu", (938, 317))
        self.capture("04-tedit-first-closed")
        self.exec_focus()
        self.text('(il:tedit nil (il:createw (il:createregion 580 120 520 350) "Museum Reopen"))')
        self.capture("04-tedit-empty-again")
        self.menu((890, 336), 2, "04-tedit-get-menu", (938, 225))
        self.capture("04-tedit-get-prompt")
        self.line(GUEST_DOC)
        self.capture("04-tedit-reopened")
        self.menu((890, 336), 2, "04-tedit-second-quit-menu", (938, 317))
        self.capture("04-tedit-second-closed")

    def filebrowser(self):
        guest = self.run_dir / "guest"
        with open_private_dir(guest) as directory:
            os.mkdir("browser-demo", mode=0o700, dir_fd=directory)
            with open_private_dir("browser-demo", dir_fd=directory) as fixture:
                for name in ("alpha.txt", "beta.txt"):
                    self.fixture_file(fixture, name)
                self.exec_focus()
                self.text('(il:filebrowser "{DSK}/state/browser-demo/*" nil (list 440 220 600 370))')
                self.capture("05-browser-initial")
                self.click((475, 326))
                self.capture("05-browser-selected")
                self.click((995, 432))
                self.capture("05-browser-sort")
                self.click((1125, 461))
                self.fixture_file(fixture, "gamma.txt")
        self.capture("05-browser-stale")
        self.click((989, 418))
        self.capture("05-browser-recomputed")
        self.menu((690, 260), 3, "05-browser-close-menu", (725, 258))
        self.capture("05-browser-closed")

    @staticmethod
    def fixture_file(fixture, name):
        fd = os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600, dir_fd=fixture)
        with os.fdopen(fd, "wb") as stream:
            stream.write(FILES[name])

    def inspector(self):
        self.exec_focus()
        self.text('(il:inspect (list (list :alpha 11) (list :beta 22)) nil '
                  '(il:createw (il:createregion 510 290 340 220) "Synthetic list"))')
        self.capture("06-inspector-chooser")
        self.click((248, 296))
        self.click((620, 296))
        self.capture("06-inspector-alist")
        self.click((573, 314))
        self.capture("06-inspector-selected")
        self.menu((670, 296), 2, "06-inspector-transfer-menu", (710, 276))
        self.exec_focus()
        self.text("(identity il::it)")
        self.capture("06-inspector-exec-value")
        self.menu((670, 296), 2, "06-inspector-tag-menu", (705, 288))
        self.capture("06-inspector-tag-prompt")
        self.line("Museum")
        self.capture("06-inspector-tagged")
        self.menu((670, 296), 3, "06-inspector-close-menu", (706, 294))
        self.capture("06-inspector-closed")

    def grapher(self):
        self.exec_focus()
        self.text("(il:showgraph (il:layoutsexpr '(root (left leaf) right)) "
                  '(il:createw (il:createregion 575 300 350 220) "Synthetic tree") nil nil t t)')
        self.capture("07-grapher-tree")
        self.menu((680, 360), 3, "07-grapher-border-menu", (680, 412))
        self.capture("07-grapher-border-prompt")
        self.click((597, 315))
        self.capture("07-grapher-bordered")
        self.menu((680, 360), 3, "07-grapher-stop-menu", (684, 384))
        self.capture("07-grapher-closed")

    def logout(self):
        self.exec_focus()
        self.capture("08-exec-before-logout")
        self.harness("type", "(IL:LOGOUT)")
        return self.harness("wait", "--timeout", 25)


def verify_logout(final, session, generation):
    if (final["session"] != session or final["generation"] != generation or final["status"] != "stopped" or
            final["termination_reason"] != "launcher_exited" or final["forced_stop"] or
            final["state_may_be_incomplete"] or final["private_sysout"]["status"] != "present" or
            final["termination"]["launcher"]["returncode"] != 0 or any(final["live_processes"].values()) or
            final["base_sysout_after"]["sha256"] != PROFILE["source_sysout_sha256"]):
        raise RuntimeError("no clean logout with a private image and unchanged base")


def run(session):
    if not re.fullmatch(r"med-tour-[a-z0-9][a-z0-9-]{0,35}", session):
        raise ValueError("session name must start with med-tour- and use lowercase ASCII/digits/hyphens")
    # Refuse all existing sessions, including stopped ones. No user's state is reused.
    if SESSIONS.resolve() != SESSIONS:
        raise RuntimeError("refusing a symlink in the computer-use state root")
    SESSIONS.mkdir(mode=0o700, parents=True, exist_ok=True)
    private_dir(SESSIONS)
    (SESSIONS / session).mkdir(mode=0o700)
    result = {"session": session, "resume_exercised": False,
              "driver": identity(Path(__file__).resolve()),
              "resume_limit": "computer-use start has no --resume option"}
    tour = None
    final = None
    try:
        started = invoke("start", session, "--sysout", "full")
        result["generation"] = started["generation"]
        tour = Tour(session, started["generation"])
        if (any(started["launch_plan"].get(key) != value for key, value in PROFILE.items()) or
                started["window"]["geometry"] != GEOMETRY):
            raise RuntimeError("profile or X client geometry changed; refusing to send tour input")
        tour.pause(2)
        tour.capture("00-boot")
        for step in (tour.exec_label, tour.background, tour.sedit, tour.tedit, tour.filebrowser,
                     tour.inspector, tour.grapher):
            result["stage"] = step.__name__
            step()
        result["stage"] = "logout"
        final = tour.logout()
        verify_logout(final, session, tour.generation)
        result["stage"] = "complete"
    except (Exception, KeyboardInterrupt) as error:
        result["error"] = str(error) or type(error).__name__
    finally:
        if final is None:
            with finishing():
                if tour and "error" in result:
                    try:
                        tour.capture("failure")
                    except (Exception, KeyboardInterrupt) as capture_error:
                        result["failure_capture_error"] = str(capture_error)
                if (SESSIONS / session / "current").is_file():
                    try:
                        final = invoke("stop", session)
                    except Exception as error:
                        result["cleanup_error"] = str(error)
    if tour:
        result["captures"] = tour.captures
        result["tedit_document"] = tour.document
        for name in ("actions.jsonl", "run.json"):
            if (tour.run_dir / name).is_file():
                result[name] = identity(tour.run_dir / name)
    result["final"] = final
    return result


SIGNALS = (signal.SIGINT, signal.SIGTERM, signal.SIGHUP)


@contextmanager
def finishing():
    # CLI signals are deferred only on this bounded failure path. Keep library
    # callers' signal dispositions unchanged.
    previous = [sig for sig in SIGNALS if signal.getsignal(sig) == interrupted]
    for sig in previous:
        signal.signal(sig, signal.SIG_IGN)
    try:
        yield
    finally:
        for sig in previous:
            signal.signal(sig, interrupted)


def interrupted(signum, _frame):
    # One interrupt initiates bounded cleanup; repeat signals must not abort it.
    for sig in SIGNALS:
        signal.signal(sig, signal.SIG_IGN)
    raise KeyboardInterrupt(signal.Signals(signum).name)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("session", nargs="?", default=None, help="unused med-tour-* session name")
    args = cli.parse_args()
    for sig in SIGNALS:
        signal.signal(sig, interrupted)
    try:
        result = run(args.session or f"med-tour-{uuid.uuid4().hex[:12]}")
    except (OSError, ValueError, RuntimeError, KeyboardInterrupt) as error:
        cli.error(str(error))
    print(json.dumps(result, indent=2, sort_keys=True))
    return int("error" in result or "cleanup_error" in result)


if __name__ == "__main__":
    sys.exit(main())
