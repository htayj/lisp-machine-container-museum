"""Inert input-verifier tests. Set MEDLEY_BROWSER_INPUTS_ARCHIVE for the real pin."""

from contextlib import redirect_stderr, redirect_stdout
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import sys
import tarfile
import tempfile
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/medley-browser-inputs.py"
SPEC = importlib.util.spec_from_file_location("medley_browser_inputs", SCRIPT)
VERIFIER = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = VERIFIER
SPEC.loader.exec_module(VERIFIER)

SYSOUT = "medley/loadups/full.sysout"
GREET = "medley/greetfiles/MEDLEYDIR-INIT.LCOM"
MAPPINGS = {SYSOUT: "medley/loadups/full.sysout", GREET: "usr/local/lde/site-init.lisp"}
CONTENTS = {SYSOUT: b"synthetic sysout", GREET: b"synthetic greet file"}
ARCHIVE_ENV = os.environ.get("MEDLEY_BROWSER_INPUTS_ARCHIVE")


def artifact(data):
    return VERIFIER.Artifact(len(data), hashlib.sha256(data).hexdigest())


def create_tar(path, members):
    with tarfile.open(path, mode="w:gz") as output:
        for name, data in members:
            if isinstance(name, tarfile.TarInfo):
                output.addfile(name)
            else:
                entry = tarfile.TarInfo(name)
                entry.size = len(data)
                output.addfile(entry, io.BytesIO(data))
    return artifact(path.read_bytes())


def nonfile(name, kind, target=""):
    entry = tarfile.TarInfo(name)
    entry.type = kind
    entry.linkname = target
    return entry, b""


class FixtureTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)
        self.tar = self.dir / "fixture.tgz"
        test_policy = {k: (MAPPINGS[k], artifact(data)) for k, data in CONTENTS.items()}
        p = patch.dict(VERIFIER.FULL_INPUTS, test_policy, clear=True)
        p.start()
        self.addCleanup(p.stop)
        self.members = [("./" + k, v) for k, v in CONTENTS.items()]

    def test_only_exact_full_mappings_and_inert_repeatable_output(self):
        extras = [(k, b"excluded") for k in (
            "medley/loadups/lisp.sysout", "medley/loadups/apps.sysout",
            "medley/greetfiles/APPS-INIT.LCOM", "medley/rooms/ROOMS.LCOM",
            "notecards/system/NOTECARDS.LCOM", "medley/library/EDITBITMAP.LCOM",
            "medley/internal/venuesysouts/full.venuesysout", "medley/docs/primer.pdf",
            "medley/fonts/example", "maiko/linux.x86_64/ldex")]
        extras.append(nonfile("./", tarfile.DIRTYPE))
        extras.append(nonfile("medley/medley", tarfile.SYMTYPE, "../outside"))
        archive_pin = create_tar(self.tar, self.members + extras)
        first = VERIFIER.verify(self.tar, expected_archive=archive_pin)
        alias = self.dir / "filename-is-not-authority.tgz"
        alias.write_bytes(self.tar.read_bytes())
        self.assertEqual(VERIFIER.render(first), VERIFIER.render(VERIFIER.verify(alias, expected_archive=archive_pin)))
        self.assertEqual(set(self.dir.iterdir()), {self.tar, alias})
        self.assertEqual({i["archive_path"]: i["intended_virtual_path"] for i in first["inputs"]}, MAPPINGS)
        self.assertEqual(first["inventory"], {
            "archive_members": 14,
            "excluded_members_by_kind": {"directory": 1, "hardlink": 0, "other": 0, "regular": 10, "symlink": 1},
            "backend_filename_markers_in_archive": {"browser_wasm": [], "native_sdl": []},
        })
        self.assertEqual(first["qualification"], {
            "input_identity": "verified", "boot_dependency_closure": "not-evaluated",
            "native_sdl_execution": "not-run", "browser_execution": "not-run", "redistribution_review": "not-performed",
        })

    def test_backend_markers_are_excluded_and_not_qualification(self):
        pin = create_tar(self.tar, self.members + [("ldesdl", b"not an executable"),
                                                   ("nested/ldesdl.wasm.gz", b"not wasm")])
        result = VERIFIER.verify(self.tar, expected_archive=pin)
        self.assertEqual(result["inventory"]["backend_filename_markers_in_archive"],
                         {"native_sdl": ["ldesdl"], "browser_wasm": ["nested/ldesdl.wasm.gz"]})
        self.assertEqual(len(result["inputs"]), 2)
        self.assertEqual(result["qualification"]["browser_execution"], "not-run")

    def test_archive_hash_fails_before_tar_parse(self):
        pin = create_tar(self.tar, self.members)
        data = self.tar.read_bytes()
        self.tar.write_bytes(bytes([data[0] ^ 0xFF]) + data[1:])
        with patch.object(VERIFIER.tarfile, "open") as attempted:
            with self.assertRaisesRegex(VERIFIER.VerificationError, "archive SHA-256 mismatch"):
                VERIFIER.verify(self.tar, expected_archive=pin)
            attempted.assert_not_called()

    def test_missing_and_wrong_input_bytes_fail(self):
        for members, message in (
            (self.members[:1], "missing Full inputs"),
            ([(SYSOUT, b"short"), self.members[1]], "Full input size mismatch"),
            ([(SYSOUT, CONTENTS[SYSOUT].upper()), self.members[1]], "Full input digest mismatch"),
            ([(SYSOUT.upper(), CONTENTS[SYSOUT]), self.members[1]], "noncanonical Full input name"),
        ):
            with self.subTest(message=message):
                pin = create_tar(self.tar, members)
                with self.assertRaisesRegex(VERIFIER.VerificationError, message):
                    VERIFIER.verify(self.tar, expected_archive=pin)

    def test_duplicates_aliases_and_unsafe_paths_fail(self):
        for path, message in (
            (SYSOUT, "duplicate or case-folded"),
            (GREET.upper(), "duplicate or case-folded"),
            ("medley//loadups/full.sysout", "invalid archive path"),
            ("medley/loadups/../loadups/full.sysout", "invalid archive path"),
            ("/" + SYSOUT, "invalid archive path"),
            (r"medley\loadups\full.sysout", "invalid archive path"),
            ("medley/control\nname", "invalid archive path"),
        ):
            with self.subTest(path=path):
                pin = create_tar(self.tar, self.members + [(path, b"unselected")])
                with self.assertRaisesRegex(VERIFIER.VerificationError, message):
                    VERIFIER.verify(self.tar, expected_archive=pin)

    def test_selected_nonregular_members_are_rejected_without_dereferencing(self):
        for kind in (tarfile.SYMTYPE, tarfile.LNKTYPE, tarfile.FIFOTYPE, tarfile.DIRTYPE):
            with self.subTest(kind=kind):
                pin = create_tar(self.tar, [nonfile(SYSOUT, kind, GREET), self.members[1]])
                with patch.object(VERIFIER.tarfile.TarFile, "extractfile") as attempted:
                    with self.assertRaisesRegex(VERIFIER.VerificationError, "not a regular file"):
                        VERIFIER.verify(self.tar, expected_archive=pin)
                    attempted.assert_not_called()

    def test_cli_failure_emits_no_report(self):
        self.tar.write_bytes(b"not the pinned release")
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            self.assertEqual(VERIFIER.main(["--archive", str(self.tar)]), 1)
        self.assertEqual(out.getvalue(), "")
        self.assertIn("archive size mismatch", err.getvalue())


@unittest.skipUnless(ARCHIVE_ENV, "set MEDLEY_BROWSER_INPUTS_ARCHIVE to the local pinned tarball")
class PinnedArchiveTest(unittest.TestCase):
    def test_real_archive_hashes_and_exact_full_mapping(self):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            self.assertEqual(VERIFIER.main(["--archive", ARCHIVE_ENV]), 0, err.getvalue())
        report = json.loads(out.getvalue())
        self.assertEqual(err.getvalue(), "")
        self.assertEqual(report["profile"], "full")
        self.assertEqual(report["archive"]["bytes"], 183306570)
        self.assertEqual(report["archive"]["sha256"], "c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1")
        self.assertEqual(report["inputs"], [
            {"archive_path": GREET, "intended_virtual_path": "usr/local/lde/site-init.lisp", "bytes": 2489,
             "sha256": "73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034"},
            {"archive_path": SYSOUT, "intended_virtual_path": "medley/loadups/full.sysout", "bytes": 11510272,
             "sha256": "895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b"},
        ])
        self.assertEqual(report["inventory"]["archive_members"], 3047)
        self.assertEqual(report["inventory"]["excluded_members_by_kind"],
                         {"directory": 81, "hardlink": 0, "other": 0, "regular": 2957, "symlink": 7})
        self.assertEqual(report["inventory"]["backend_filename_markers_in_archive"],
                         {"browser_wasm": [], "native_sdl": []})
        self.assertEqual(out.getvalue(), VERIFIER.render(report))
