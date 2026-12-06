#!/usr/bin/env python3
"""Prepare a private NFSv2 filesystem for a marked Genera harness session."""

import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import tarfile
import tempfile
from urllib.request import urlopen

ARCHIVE_SHA256 = "89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e"
DEBIAN_POOL = "https://archive.debian.org/debian/pool/main/"
# Extract individual regular members. Do not install packages or execute maintainer scripts.
PACKAGES = {
    "n/nfs-user-server/nfs-user-server_2.2beta47-25_amd64.deb": (
        "98e7dbb00d9953dd92d240d90cf4ff91fdc3de971836c2be66143dbcf577d41f",
        {"usr/sbin/rpc.mountd": "usr/sbin/rpc.mountd", "usr/sbin/rpc.nfsd": "usr/sbin/rpc.nfsd"},
    ),
    "r/rpcbind/rpcbind_0.2.0-4.1+deb6u1_amd64.deb": (
        "0d2d6088262093438067c3df8e04fca3368b59399101e615a495064f880b49b3",
        {"sbin/rpcbind": "sbin/rpcbind"},
    ),
    "t/tcp-wrappers/libwrap0_7.6.q-19_amd64.deb": (
        "0e31e08a78f8d6e561e7d0b2705256da042496df758a9ee8b939df620b772286",
        {"lib/libwrap.so.0.7.6": "lib/libwrap.so.0"},
    ),
    "libt/libtirpc/libtirpc1_0.2.0-2_amd64.deb": (
        "7a20c3c34cff17008eafa07d09cb35d44dc0defbc892ab6c0c4e68d8254d9767",
        {"usr/lib/libtirpc.so.1.0.10": "lib/libtirpc.so.1", "etc/netconfig": "etc/netconfig"},
    ),
    "libg/libgssglue/libgssglue1_0.1-4_amd64.deb": (
        "1654337c240224ca0a5052b40c3f9349b12e68d79ad152365cc82cf8df9a1aec",
        {"usr/lib/libgssglue.so.1.0.0": "lib/libgssglue.so.1"},
    ),
    "e/eglibc/libc6_2.11.3-4+deb6u11_amd64.deb": (
        "dddf33b850dde4d926644d2afad0c5c423e35fe1118486981544016f200df8a0",
        {
            "lib/ld-2.11.3.so": "lib64/ld-linux-x86-64.so.2",
            "lib/libc-2.11.3.so": "lib/libc.so.6",
            "lib/libcrypt-2.11.3.so": "lib/libcrypt.so.1",
            "lib/libnsl-2.11.3.so": "lib/libnsl.so.1",
            "lib/libnss_files-2.11.3.so": "lib/libnss_files.so.2",
            "lib/libdl-2.11.3.so": "lib/libdl.so.2",
            "lib/libpthread-2.11.3.so": "lib/libpthread.so.0",
            "lib/libresolv-2.11.3.so": "lib/libresolv.so.2",
        },
    ),
}


def install_packages(root, temporary):
    for name, (digest, members) in PACKAGES.items():
        deb = temporary / Path(name).name
        with urlopen(DEBIAN_POOL + name, timeout=45) as response, deb.open("xb") as output:
            shutil.copyfileobj(response, output)
        with deb.open("rb") as source:
            if hashlib.file_digest(source, "sha256").hexdigest() != digest:
                raise ValueError(f"package digest mismatch for {name}")
        payload = subprocess.check_output(["ar", "p", deb, "data.tar.gz"])
        with tarfile.open(fileobj=io.BytesIO(payload), mode="r:gz") as archive:
            for name_in_tar, destination in members.items():
                member = archive.getmember("./" + name_in_tar)
                if not member.isfile():
                    raise ValueError(f"unexpected package member {name_in_tar}")
                path = root / destination
                path.parent.mkdir(parents=True, exist_ok=True)
                with archive.extractfile(member) as source, path.open("xb") as output:
                    shutil.copyfileobj(source, output)
                path.chmod(0o555 if member.mode & 0o111 else 0o444)


def install_release(archive_path, root):
    release = root / "var/lib/symbolics"
    count = 0
    with archive_path.open("rb") as source:
        if hashlib.file_digest(source, "sha256").hexdigest() != ARCHIVE_SHA256:
            raise ValueError("expected the museum's verified Open Genera 2.0 release archive")
        source.seek(0)
        with tarfile.open(fileobj=source, mode="r|bz2") as archive:
            for entry in archive:
                if not entry.name.startswith("og2/sys.sct/"):
                    continue
                relative = Path(entry.name).relative_to("og2")
                if ".." in relative.parts or not (entry.isdir() or entry.isfile()):
                    raise ValueError(f"unexpected release member {entry.name}")
                path = release / relative
                if entry.isdir():
                    path.mkdir(parents=True, exist_ok=True)
                    continue
                path.parent.mkdir(parents=True, exist_ok=True)
                with archive.extractfile(entry) as member, path.open("xb") as output:
                    shutil.copyfileobj(member, output)
                os.utime(path, (entry.mtime, entry.mtime))
                path.chmod(0o444)
                count += 1
    if count != 5075:
        raise ValueError(f"incomplete sys.sct release ({count} files)")
    (release / "rel-8-5").mkdir()
    (release / "rel-8-5/sys.sct").symlink_to("../sys.sct")


def prepare(archive, session):
    default_root = Path(__file__).resolve().parents[1] / "build/genera-computer-use"
    marker = session / ".genera-computer-use-session"
    if (session.parent != default_root or session.resolve() != session or marker.is_symlink()
            or marker.read_text() != "Open Genera computer-use session v1\n"):
        raise ValueError("expected a private Genera harness session")
    target = session / "application-media"
    if target.exists() or target.is_symlink():
        raise ValueError("application media already exists; use a new session to prepare another copy")
    with tempfile.TemporaryDirectory(dir=session, prefix=".prepare-media-") as tmp:
        temporary = Path(tmp)
        root = temporary / "root"
        root.mkdir(mode=0o700)
        install_release(archive, root)
        install_packages(root, temporary)
        for name in ("work", "dev", "var/run", "var/lib/nfs"):
            (root / name).mkdir(parents=True, exist_ok=True)
        etc = root / "etc"
        (etc / "services").write_text("sunrpc 111/tcp rpcbind portmap\nsunrpc 111/udp rpcbind portmap\n")
        (etc / "protocols").write_text("tcp 6 TCP\nudp 17 UDP\n")
        (etc / "hosts").write_text("127.0.0.1 localhost\n10.0.0.1 host\n10.0.0.2 guest\n")
        (etc / "passwd").write_text("lispm:x:0:0:Lisp Machine:/work:/bin/false\n"
                                    "root:x:0:0:Private RPC service:/:/bin/false\n")
        (etc / "group").write_text("lispm:x:0:\n")
        (etc / "nsswitch.conf").write_text("passwd: files\ngroup: files\nhosts: files\n")
        exports = [("/var/lib/symbolics", "ro"), ("/work", "rw")]
        exports.extend((f"/etc/{name}", "ro") for name in ("passwd", "group", "hosts"))
        (etc / "exports").write_text("".join(
            f"{path} 10.0.0.2({mode},insecure,all_squash,anonuid=0,anongid=0)\n"
            for path, mode in exports
        ))
        identity = {"archive_sha256": ARCHIVE_SHA256, "release_files": 5075,
                    "packages": {name: package[0] for name, package in PACKAGES.items()}}
        (root / ".media-identity.json").write_text(json.dumps(identity, sort_keys=True) + "\n")
        os.rename(root, target)
    print(json.dumps(identity, sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("session", type=Path)
    args = parser.parse_args()
    prepare(args.archive, args.session)
