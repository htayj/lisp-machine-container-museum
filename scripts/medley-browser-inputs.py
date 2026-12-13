#!/usr/bin/env python3
"""Verify two Full-profile inputs from the pinned Medley archive, without extracting it."""

import argparse
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import stat
import sys
import tarfile
import zlib


@dataclass(frozen=True)
class Artifact:
    bytes: int
    sha256: str


RELEASE = "medley-261130-635f9f8f_260319-9259716e"
ARCHIVE_NAME = "medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz"
ARCHIVE = Artifact(183_306_570, "c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1")
# Intended path spellings from the pinned upstream Full preload recipe, not
# proof that this pair (without other filesystem packages) can boot a browser VM.
FULL_INPUTS = {
    "medley/greetfiles/MEDLEYDIR-INIT.LCOM": (
        "usr/local/lde/site-init.lisp",
        Artifact(2489, "73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034"),
    ),
    "medley/loadups/full.sysout": (
        "medley/loadups/full.sysout",
        Artifact(11_510_272, "895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b"),
    ),
}


class VerificationError(ValueError):
    pass


def identity(stream):
    digest = hashlib.sha256()
    size = 0
    for block in iter(lambda: stream.read(1024 * 1024), b""):
        size += len(block)
        digest.update(block)
    return Artifact(size, digest.hexdigest())


def fingerprint(info):
    return info.st_dev, info.st_ino, info.st_mode, info.st_size, info.st_mtime_ns, info.st_ctime_ns


def release_path(member):
    """Normalize only the tar's optional conventional ./ prefix, not aliases."""
    if member.name in {".", "./"} and member.isdir():
        return "."
    path = member.name.removeprefix("./")
    if (any(part in {"", ".", ".."} for part in path.split("/")) or "\\" in path
            or any(ord(c) < 32 or ord(c) == 127 for c in path)):
        raise VerificationError(f"invalid archive path: {member.name!r}")
    return path


def file_kind(member):
    if member.type in {tarfile.REGTYPE, tarfile.AREGTYPE} and not member.issparse():
        return "regular"
    if member.isdir():
        return "directory"
    if member.issym():
        return "symlink"
    if member.islnk():
        return "hardlink"
    return "other"


def read_inputs(stream):
    inputs = {}
    excluded = dict.fromkeys(("directory", "hardlink", "other", "regular", "symlink"), 0)
    seen = set()
    folded_inputs = {path.casefold() for path in FULL_INPUTS}
    markers = {"native_sdl": [], "browser_wasm": []}
    with tarfile.open(fileobj=stream, mode="r|gz") as archive:
        for member in archive:
            path = release_path(member)
            folded = path.casefold()
            if folded in seen:
                raise VerificationError(f"duplicate or case-folded archive path: {path!r}")
            seen.add(folded)
            kind = file_kind(member)
            if path not in FULL_INPUTS:
                if folded in folded_inputs:
                    raise VerificationError(f"noncanonical Full input name: {path!r}")
                excluded[kind] += 1
                basename = folded.rsplit("/", 1)[-1]
                if basename in {"ldesdl", "ldesdl.exe"}:
                    markers["native_sdl"].append(path)
                if (basename in {"ldesdl.js", "ldesdl.js.gz", "medley-full-emscripten.tgz"}
                        or basename.endswith((".wasm", ".wasm.gz"))):
                    markers["browser_wasm"].append(path)
                continue
            dest, expected = FULL_INPUTS[path]
            if kind != "regular":
                raise VerificationError(f"Full input is not a regular file: {path!r}")
            if member.size != expected.bytes:
                raise VerificationError(f"Full input size mismatch: {path!r}")
            with archive.extractfile(member) as body:
                actual = identity(body)
            if actual != expected:
                raise VerificationError(f"Full input digest mismatch: {path!r}")
            inputs[path] = {"archive_path": path, "intended_virtual_path": dest,
                            "bytes": actual.bytes, "sha256": actual.sha256}
    missing = sorted(FULL_INPUTS.keys() - inputs.keys())
    if missing:
        raise VerificationError(f"missing Full inputs: {', '.join(missing)}")
    return [inputs[path] for path in sorted(inputs)], len(seen), excluded, markers


def verify(path, *, expected_archive=ARCHIVE):
    # Same regular file descriptor is used for the pin check and member reads.
    # O_NONBLOCK prevents opening a FIFO from blocking; no payload is extracted.
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as stream:
        before = os.fstat(stream.fileno())
        if not stat.S_ISREG(before.st_mode):
            raise VerificationError("archive must be a regular file")
        if before.st_size != expected_archive.bytes:
            raise VerificationError("archive size mismatch")
        actual_archive = identity(stream)
        if actual_archive != expected_archive:
            raise VerificationError("archive SHA-256 mismatch")
        stream.seek(0)
        inputs, count, excluded, markers = read_inputs(stream)
        if fingerprint(os.fstat(stream.fileno())) != fingerprint(before):
            raise VerificationError("archive changed during verification")
    return {
        "schema_version": 1,
        "profile": "full",
        "release": RELEASE,
        "scope": "pinned-archive-input-identities-only",
        "virtual_path_source": {"medley_commit": "635f9f8fa16766529d24b1d09987369b2bdfcc57",
                                "path": "installers/wasm/em_build.sh", "lines": [274, 278]},
        "archive": {"release_filename": ARCHIVE_NAME, "bytes": actual_archive.bytes,
                    "sha256": actual_archive.sha256},
        "inputs": inputs,
        "inventory": {"archive_members": count, "excluded_members_by_kind": excluded,
                      "backend_filename_markers_in_archive": {k: sorted(v) for k, v in markers.items()}},
        "qualification": {"input_identity": "verified", "boot_dependency_closure": "not-evaluated",
                          "native_sdl_execution": "not-run", "browser_execution": "not-run",
                          "redistribution_review": "not-performed"},
    }


def render(report):
    return json.dumps(report, sort_keys=True, indent=2, ensure_ascii=True) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", required=True, type=Path, help="existing pinned Linux x86-64 archive")
    args = parser.parse_args(argv)
    try:
        report = verify(args.archive)
    except (VerificationError, OSError, EOFError, tarfile.TarError, zlib.error) as exc:
        print(f"medley-browser-inputs: {exc}", file=sys.stderr)
        return 1
    sys.stdout.write(render(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
