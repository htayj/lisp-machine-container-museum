#!/usr/bin/env python3
"""Fetch or import the one museum Medley release into its ignored cache."""

import argparse
import fcntl
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile

RELEASE = "medley-261130-635f9f8f_260319-9259716e"
ARCHIVE = "medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz"
URL = f"https://github.com/Interlisp/medley/releases/download/{RELEASE}/{ARCHIVE}"
SIZE = 183306570
SHA256 = "c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1"
DIST = Path(__file__).resolve().parents[2] / "build/research/medley-dist"
MAIKO = "maiko/linux.x86_64/ldex"
SYSOUTS = {name: f"medley/loadups/{name}.sysout" for name in ("full", "apps", "lisp")}
COMPONENTS = {
    MAIKO: "f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc",
    SYSOUTS["full"]: "895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b",
    SYSOUTS["apps"]: "ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7",
    SYSOUTS["lisp"]: "280a4a3bde7c146f392f0726c940747711f4b8aae81816262d9a89604a060f90",
    "medley/greetfiles/MEDLEYDIR-INIT.LCOM": "73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034",
    "medley/greetfiles/APPS-INIT.LCOM": "4fc7d5834b2e9c19923e6bba038ba7442c4f0e7caf330bfe10b9c15dca0f6933",
}


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def verify(path, expected):
    if not path.is_file() or sha256(path) != expected:
        raise ValueError(f"SHA-256 verification failed: {path}")


def verify_components(root):
    for relative, digest in COMPONENTS.items():
        path = root / relative
        if path.resolve() != path:
            raise ValueError(f"Unexpected symlink in release path: {path}")
        verify(path, digest)


def extract(archive, destination):
    # Python's data filter prevents archive members from escaping the staging
    # tree, rejects devices and drops archive ownership. The digest is checked
    # before this is called; upstream's internal relative symlinks are allowed.
    with tarfile.open(archive, "r:gz") as payload:
        payload.extractall(destination, filter="data")


def acquire(dist, local):
    dist.mkdir(parents=True, exist_ok=True)
    archive, tree = dist / ARCHIVE, dist / RELEASE
    with (dist / ".fetch.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        with tempfile.TemporaryDirectory(prefix=".fetch-", dir=dist) as work:
            work = Path(work)
            if not archive.exists():
                temp = work / ARCHIVE
                if local is not None:
                    shutil.copyfile(local, temp)
                else:
                    subprocess.run([
                        "curl", "--fail", "--location", "--silent", "--show-error",
                        "--proto", "=https", "--proto-redir", "=https", "--retry", "3",
                        "--output", str(temp), URL,
                    ], check=True)
                check_archive(temp)
                temp.rename(archive)
            else:
                check_archive(archive)
            if tree.exists():
                verify_components(tree)
            else:
                stage = work / RELEASE
                stage.mkdir(mode=0o755)
                extract(archive, stage)
                verify_components(stage)
                stage.rename(tree)
    return tree


def check_archive(path):
    if path.is_symlink() or path.stat().st_size != SIZE:
        raise ValueError(f"Expected a regular, {SIZE}-byte release archive: {path}")
    verify(path, SHA256)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="import a local copy instead of downloading")
    args = parser.parse_args()
    try:
        print(acquire(DIST, args.archive))
    except (OSError, ValueError, subprocess.CalledProcessError, tarfile.TarError) as exc:
        sys.exit(f"Medley fetch: {exc}")


if __name__ == "__main__":
    main()
