import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import stat
import struct
import sys
import tarfile
import tempfile
import unittest
from unittest.mock import patch


LAUNCHER = Path(__file__).resolve().parents[1] / "containers/medley"
sys.path.insert(0, str(LAUNCHER))
try:
    import desktop
    import fetch
    import run
finally:
    sys.path.pop(0)


def digest(blob):
    return hashlib.sha256(blob).hexdigest()


def record(family, address, number=b"91", protocol=b"MIT-MAGIC-COOKIE-1", cookie=b"a" * 16):
    return struct.pack(">H", family) + b"".join(
        struct.pack(">H", len(field)) + field for field in (address, number, protocol, cookie)
    )


class FetchTests(unittest.TestCase):
    def test_atomic_import_and_cached_archive_verification(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "upstream.tgz"
            member = "medley/fixture"
            contents = b"immutable input"
            with tarfile.open(source, "w:gz") as tar:
                entry = tarfile.TarInfo(member)
                entry.size = len(contents)
                tar.addfile(entry, io.BytesIO(contents))
            dist = root / "dist"
            with patch.multiple(fetch, SIZE=source.stat().st_size, SHA256=fetch.sha256(source),
                                COMPONENTS={member: digest(contents)}):
                tree = fetch.acquire(dist, source)
                self.assertEqual((tree / member).read_bytes(), contents)
                self.assertEqual(fetch.acquire(dist, None), tree)
                saved = dist / fetch.ARCHIVE
                saved.write_bytes(b"0" * saved.stat().st_size)
                with self.assertRaisesRegex(ValueError, "SHA-256"):
                    fetch.acquire(dist, None)
            self.assertFalse(list(dist.glob(".fetch-*")))

    def test_bad_download_never_published_or_extracted(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "untrusted.tgz"
            source.write_bytes(b"bad archive")
            dist = root / "dist"
            with patch.multiple(fetch, SIZE=source.stat().st_size, SHA256=digest(b"good archive")):
                with patch.object(fetch, "extract") as extract:
                    with self.assertRaisesRegex(ValueError, "SHA-256"):
                        fetch.acquire(dist, source)
                    extract.assert_not_called()
            self.assertFalse((dist / fetch.ARCHIVE).exists())
            self.assertFalse((dist / fetch.RELEASE).exists())
            self.assertFalse(list(dist.glob(".fetch-*")))

    def test_extract_rejects_directory_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "escape.tgz"
            stage = root / "stage"
            stage.mkdir()
            with tarfile.open(source, "w:gz") as tar:
                entry = tarfile.TarInfo("../escape")
                entry.size = 1
                tar.addfile(entry, io.BytesIO(b"!"))
            with self.assertRaises(tarfile.FilterError):
                fetch.extract(source, stage)
            self.assertFalse((root / "escape").exists())


class LauncherTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.auth = self.root / "Xauthority"
        self.auth.write_bytes(record(256, b"host"))
        self.auth.chmod(0o600)

    def test_local_only_display(self):
        self.assertEqual(run.local_display(":91"), ":91")
        for value in ("hostname:1", ":1.0", "unix/:1", ":-1", ":01", ":1\n"):
            with self.subTest(value=value), self.assertRaises(argparse.ArgumentTypeError):
                run.local_display(value)

    def test_cookie_is_single_record_normalized_to_family_wild(self):
        self.assertEqual(run.guest_cookie(":91", self.auth), record(65535, b""))
        self.auth.write_bytes(record(65535, b""))
        self.assertEqual(run.guest_cookie(":91", self.auth), record(65535, b""))
        for data in (b"", record(256, b"host", number=b"92"), record(1, b"host"),
                     record(256, b"host") * 2, record(256, b"host")[:-2]):
            with self.subTest(data=data):
                self.auth.write_bytes(data)
                with self.assertRaises(ValueError):
                    run.guest_cookie(":91", self.auth)
        self.auth.write_bytes(record(256, b"host"))
        self.auth.chmod(0o644)
        with self.assertRaisesRegex(ValueError, "owner-only"):
            run.private_auth(self.auth)

    def test_desktop_generates_private_auth_without_touching_existing_files(self):
        auth = self.root / "nested"
        desktop.make_auth(auth, ":91")
        self.assertEqual(stat.S_IMODE(auth.stat().st_mode), 0o600)
        self.assertEqual(run.guest_cookie(":91", auth), auth.read_bytes())
        with self.assertRaises(FileExistsError):
            desktop.make_auth(auth, ":92")

    def test_x_server_must_disable_shared_memory_and_require_auth(self):
        server = Path("/private/.X11-unix/X91")
        with patch.object(Path, "lstat", return_value=type("Socket", (), {"st_mode": stat.S_IFSOCK})()), \
             patch.object(run, "tool", return_value="xdpyinfo"), \
             patch.object(run, "X_SOCKETS", server.parent), \
             patch.object(run.subprocess, "run") as probe:
            probe.return_value.stdout = "number of extensions: 1\n    MIT-SHM  (opcode: 130)\n"
            with self.assertRaisesRegex(ValueError, "MIT-SHM"):
                run.verify_x(":91", self.auth)
            probe.return_value.stdout = "number of extensions: 1\n    XTEST  (opcode: 132)\n"
            probe.return_value.returncode = 0
            with self.assertRaisesRegex(ValueError, "unauthenticated"):
                run.verify_x(":91", self.auth)
            probe.return_value.returncode = 1
            self.assertEqual(run.verify_x(":91", self.auth), server)
            self.assertEqual(probe.call_args.kwargs["env"]["XAUTHORITY"], "/dev/null")

    def test_ldd_parses_only_library_names_and_resolved_paths(self):
        libc = self.root / "libc.so.6"
        ld = self.root / run.LOADER
        for file in (libc, ld):
            file.touch()
        resolved, missing = run.parse_libraries(f"""\
    linux-vdso.so.1 (0x70000)
    libX11.so.6 => not found
    libc.so.6 => {libc} (0x77000)
    {ld} (0x78000)
""")
        self.assertEqual(resolved, {"libc.so.6": libc, run.LOADER: ld})
        self.assertEqual(missing, ["libX11.so.6"])

    def test_only_explicit_resume_uses_private_sysout_and_mounts_are_narrow(self):
        dist = self.root / "dist"
        base = dist / fetch.RELEASE
        base_sysout = base / fetch.SYSOUTS["full"]
        maiko = base / fetch.MAIKO
        maiko.parent.mkdir(parents=True)
        maiko.write_bytes(b"fake executable")
        base_sysout.parent.mkdir(parents=True)
        base_sysout.write_bytes(b"pinned fixture")
        greet = base / "medley/greetfiles/MEDLEYDIR-INIT.LCOM"
        greet.parent.mkdir(parents=True)
        greet.write_bytes(b"fake greet")
        state = self.root / "state"
        state.mkdir(mode=0o700)
        resume = state / "lisp.virtualmem"
        args = argparse.Namespace(display=":91", xauthority=self.auth, state_dir=state,
                                  geometry="1200x800", sysout="full", resume=False, memory_mib=None)
        components = {str(item.relative_to(base)): fetch.sha256(item) for item in (maiko, base_sysout, greet)}
        so = {run.LOADER: self.root / run.LOADER}
        so[run.LOADER].write_bytes(b"fixture library")
        bwrap = self.root / "bwrap"
        bwrap.write_bytes(b"fixture bwrap")
        with patch.multiple(run, DIST=dist, COMPONENTS=components, X_SOCKETS=Path("/nonexistent")), \
             patch.object(run.platform, "machine", return_value="x86_64"), \
             patch.object(run.sys, "platform", "linux"), \
             patch.object(run, "tool", return_value=str(bwrap)), \
             patch.object(run, "libraries", return_value=so), \
             patch.object(run, "verify_x", return_value=Path("/fake/X91")), \
             patch.object(run, "has_terminal", return_value=False):
            command, source, _, _ = run.plan(args)
            self.assertEqual(source, base_sysout)
            base_guest = str(run.GUEST_RELEASE / fetch.SYSOUTS["full"])
            self.assertIn(base_guest, command)
            self.assertEqual(command[command.index("--bind"):][:3], ["--bind", str(state), "/state"])
            self.assertEqual(command.count("--bind"), 1)
            read_only = [tuple(command[i+1:i+3]) for i, item in enumerate(command) if item == "--ro-bind"]
            self.assertEqual(read_only, [("/fake/X91", "/fake/X91"), (str(base), str(run.GUEST_RELEASE)),
                                         (str(so[run.LOADER]), f"/runtime/{run.LOADER}")])
            self.assertIn("--ro-bind-data", command)
            self.assertNotIn(str(self.auth), command)
            self.assertNotIn("--new-session", command)
            self.assertTrue({"--clearenv", "--cap-drop", "--unshare-user", "--unshare-net", "--unshare-pid",
                             "--unshare-ipc", "--unshare-uts", "--die-with-parent"}.issubset(command))
            info = run.launch_record(args, command, source, so)
            self.assertEqual(info["greet_sha256"], fetch.sha256(greet))
            self.assertEqual(info["bwrap"]["sha256"], fetch.sha256(bwrap))
            self.assertEqual(info["fetch_sha256"], fetch.sha256(LAUNCHER / "fetch.py"))
            self.assertEqual(info["libraries"][run.LOADER]["sha256"], digest(b"fixture library"))
            self.assertEqual(info["source_kind"], "full")
            self.assertNotIn("memory_mib", info)
            self.assertNotIn("-m", command)

            # The opt-in may change exactly one metadata field and one Maiko argv tail.
            args.memory_mib = "256"
            expanded, expanded_source, _, _ = run.plan(args)
            self.assertEqual(expanded_source, base_sysout)
            self.assertEqual(expanded, [*command, "-m", "256"])
            self.assertEqual(run.launch_record(args, expanded, expanded_source, so),
                             {**info, "memory_mib": 256, "command": expanded})
            args.memory_mib = None

            resume.write_bytes(b"private save")
            args.memory_mib = "256"
            with self.assertRaisesRegex(ValueError, "already contains lisp.virtualmem"):
                run.plan(args)
            args.memory_mib = None
            with self.assertRaisesRegex(ValueError, "already contains lisp.virtualmem"):
                run.plan(args)
            self.assertEqual(resume.read_bytes(), b"private save")
            args.resume = True
            command, source, _, _ = run.plan(args)
            self.assertEqual(source, resume)
            self.assertNotIn(base_guest, command)
            self.assertIn("/state/lisp.virtualmem", command)
            resume.unlink()
            with self.assertRaisesRegex(ValueError, "regular sysout"):
                run.plan(args)
            resume.symlink_to(base_sysout)
            with self.assertRaisesRegex(ValueError, "regular sysout"):
                run.plan(args)
            args.resume = False
            with self.assertRaisesRegex(ValueError, "already contains lisp.virtualmem"):
                run.plan(args)
            resume.unlink()
            maiko.write_bytes(b"modified")
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                run.plan(args)

    def test_expanded_profile_rejects_resume_and_other_sysouts_before_planning(self):
        for sysout, resume in (("full", True), ("lisp", False), ("apps", False)):
            with self.subTest(sysout=sysout, resume=resume), \
                 patch.object(run.platform, "machine", return_value="x86_64"), \
                 patch.object(run.sys, "platform", "linux"), \
                 patch.object(run, "private_auth", side_effect=AssertionError("contacted a display")):
                args = argparse.Namespace(sysout=sysout, resume=resume, memory_mib="256")
                with self.assertRaisesRegex(ValueError, "fresh full sysout"):
                    run.plan(args)

    def test_memory_cli_accepts_only_literal_256(self):
        argv = [str(LAUNCHER / "run.py"), "--display", ":91", "--xauthority", str(self.auth),
                "--state-dir", str(self.root / "state")]
        for value in ("64", "257", "0256", "+256", "256.0"):
            with self.subTest(value=value), patch.object(sys, "argv", [*argv, "--memory-mib", value]), \
                 patch.object(sys, "stderr", io.StringIO()), \
                 patch.object(run, "plan", side_effect=AssertionError("accepted invalid memory")):
                with self.assertRaises(SystemExit) as stopped:
                    run.main()
                self.assertEqual(stopped.exception.code, 2)

    def test_exec_plan_is_written_and_host_fd_closed(self):
        path = self.root / "plan.json"
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        run.emit_exec_plan(fd, {"command": ["bwrap"], "libraries": {}})
        with self.assertRaises(OSError):
            os.fstat(fd)
        self.assertEqual(json.loads(path.read_bytes()), {"command": ["bwrap"], "libraries": {}})
        for invalid in ("-1", "0", "1", "2", "abc", "2147483648"):
            with self.subTest(invalid=invalid), self.assertRaises(argparse.ArgumentTypeError):
                run.fd_number(invalid)

    def test_rejects_nonprivate_state_and_overlaps(self):
        base = self.root / "base"
        base.mkdir()
        state = self.root / "permissive"
        state.mkdir(mode=0o755)
        with self.assertRaisesRegex(ValueError, "owner-only"):
            run.state_directory(state, base, self.auth)
        for invalid in (self.root, base, base / "inside"):
            with self.subTest(invalid=invalid), self.assertRaisesRegex(ValueError, "overlap"):
                run.state_directory(invalid, base, self.auth)


if __name__ == "__main__":
    unittest.main()
