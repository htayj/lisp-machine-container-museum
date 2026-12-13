#!/usr/bin/env python3
"""Run pinned Medley in Bubblewrap against a dedicated, private local X server."""

import argparse
import fcntl
import json
import os
from pathlib import Path
import platform
import re
import shutil
import stat
import struct
import subprocess
import sys

from fetch import ARCHIVE, COMPONENTS, DIST, MAIKO, RELEASE, SHA256, SYSOUTS, sha256, verify

X_SOCKETS = Path("/tmp/.X11-unix")
GUEST_RELEASE = Path("/opt/medley-release")
LOADER = "ld-linux-x86-64.so.2"


def tool(name):
    path = shutil.which(name)
    if path:
        return path
    # Tools can exist in a Nix profile/store without being on the caller's PATH.
    if name == "xdpyinfo" and Path("/nix/store").is_dir():
        for candidate in sorted(Path("/nix/store").glob("*-xdpyinfo-*/bin/xdpyinfo")):
            if os.access(candidate, os.X_OK):
                return str(candidate)
    raise ValueError(f"Required host tool not found: {name}")


def local_display(value):
    if not re.fullmatch(r":(?:0|[1-9][0-9]{0,4})", value):
        raise argparse.ArgumentTypeError("expected a local display :NUMBER (no host or screen suffix)")
    return value


def geometry(value):
    if not re.fullmatch(r"[1-9][0-9]{2,3}x[1-9][0-9]{2,3}", value):
        raise argparse.ArgumentTypeError("expected WIDTHxHEIGHT with each dimension from 100 to 9999")
    return value


def private_auth(path):
    path = path.resolve(strict=True)
    info = path.stat()
    if (not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid()
            or info.st_mode & 0o077 or info.st_size == 0):
        raise ValueError("Xauthority must be a nonempty, owner-only regular file")
    return path


def guest_cookie(display, auth):
    # Xauthority records: family, then four length-prefixed byte strings.
    # Do not expose a whole host cookie jar or depend on the UTS hostname.
    if auth.stat().st_size > 65536:
        raise ValueError("Use a dedicated Xauthority file with one display cookie")
    contents = auth.read_bytes()
    offset = 2
    try:
        family, = struct.unpack_from(">H", contents)
        fields = []
        for _ in range(4):
            length, = struct.unpack_from(">H", contents, offset)
            offset += 2
            fields.append(contents[offset:offset + length])
            offset += length
        _, number, protocol, cookie = fields
    except struct.error as exc:
        raise ValueError("Malformed Xauthority record") from exc
    if (offset != len(contents) or family not in (256, 65535) or number != display[1:].encode()
            or protocol != b"MIT-MAGIC-COOKIE-1" or len(cookie) != 16):
        raise ValueError("Use one local MIT-MAGIC-COOKIE-1 record for the selected X display")
    return b"\xff\xff\0\0" + b"".join(struct.pack(">H", len(field)) + field for field in fields[1:])


def verify_x(display, auth):
    sock = X_SOCKETS / f"X{display[1:]}"
    if not stat.S_ISSOCK(sock.lstat().st_mode):
        raise ValueError(f"Not an X11 Unix socket: {sock}")
    info = subprocess.run([tool("xdpyinfo"), "-display", display, "-queryExtensions"],
                          env={**os.environ, "XAUTHORITY": str(auth)},
                          check=True, capture_output=True, text=True, timeout=6)
    if not re.search(r"(?m)^number of extensions:\s+[0-9]+\s*$", info.stdout):
        raise ValueError("Could not verify X server extensions")
    if re.search(r"(?m)^\s*MIT-SHM(?:\s|$)", info.stdout):
        raise ValueError("Refusing X display with MIT-SHM advertised; use a private server with -extension MIT-SHM")
    anonymous = subprocess.run([tool("xdpyinfo"), "-display", display],
                               env={**os.environ, "XAUTHORITY": "/dev/null"},
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=6)
    if anonymous.returncode == 0:
        raise ValueError("Refusing an X server that permits unauthenticated access")
    return sock


def state_directory(path, base, auth):
    path = path.resolve()
    if path.is_relative_to(base) or base.is_relative_to(path) or auth.is_relative_to(path):
        raise ValueError("State directory must not overlap the release or contain Xauthority")
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    info = path.stat()
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
        raise ValueError("State directory must be an owner-only directory")
    return path


def ldd(path, library_path=None):
    env = dict(os.environ)
    for key in ("LD_PRELOAD", "LD_AUDIT", "LD_LIBRARY_PATH", "NIX_LD_LIBRARY_PATH"):
        env.pop(key, None)
    if library_path:
        env["LD_LIBRARY_PATH"] = library_path
    return subprocess.run([tool("ldd"), str(path)], env=env, capture_output=True,
                          text=True, check=True, timeout=8).stdout


def parse_libraries(output):
    resolved = {}
    missing = []
    for row in output.splitlines():
        if match := re.fullmatch(r"\s*([\w.+-]+)\s+=>\s+not found\s*", row):
            missing.append(match[1])
        elif match := re.fullmatch(r"\s*(?:[^\s]+/)?([\w.+-]+)\s+=>\s+(/.+?)\s+\(0x[\da-f]+\)\s*", row):
            name, path = match.groups()
            resolved[name] = Path(path).resolve(strict=True)
        elif match := re.fullmatch(r"\s*(/.+?/ld-linux-x86-64\.so\.2)\s+\(0x[\da-f]+\)\s*", row):
            resolved[LOADER] = Path(match[1]).resolve(strict=True)
    return resolved, missing


def libraries(executable, library_path=None):
    # Only run ldd on the checksum-pinned executable (or trusted host tool).
    resolved, missing = parse_libraries(ldd(executable, library_path))
    if missing and not library_path and Path("/nix/store").is_dir():
        # NixOS does not expose X11/libbsd at conventional loader paths. Obtain
        # X11 from this host's xset closure, then try installed libbsd outputs.
        xset = shutil.which("xset")
        x11 = parse_libraries(ldd(Path(xset)))[0].get("libX11.so.6") if xset else None
        if x11:
            for bsd in sorted(Path("/nix/store").glob("*-libbsd-*/lib/libbsd.so.0")):
                resolved, missing = parse_libraries(ldd(executable, f"{x11.parent}:{bsd.parent}"))
                if not missing:
                    break
    if missing or not set((LOADER, "libc.so.6", "libX11.so.6", "libbsd.so.0")).issubset(resolved):
        raise ValueError("Could not resolve glibc/X11/libbsd closure: " + (", ".join(missing) or "unexpected ldd output")
                         + "; install runtime libraries or set MEDLEY_LIBRARY_PATH")
    return resolved


def greet_path(sysout):
    greet = "APPS-INIT.LCOM" if sysout == "apps" else "MEDLEYDIR-INIT.LCOM"
    return f"medley/greetfiles/{greet}"


def has_terminal():
    if any(os.isatty(fd) for fd in (0, 1, 2)):
        return True
    # Redirecting every stdio handle does not detach the controlling tty.
    try:
        fd = os.open("/dev/tty", os.O_RDONLY | os.O_NOCTTY | os.O_CLOEXEC)
    except OSError:
        return False
    os.close(fd)
    return True


def plan(args):
    if sys.platform != "linux" or platform.machine() != "x86_64":
        raise ValueError("This profile requires an x86_64 Linux host")
    if args.memory_mib is not None and (args.memory_mib != "256" or args.resume or args.sysout != "full"):
        raise ValueError("--memory-mib 256 requires a fresh full sysout (no --resume)")
    if args.resume and args.sysout != "full":
        raise ValueError("--resume cannot be combined with a non-default --sysout")
    base = DIST / RELEASE
    if base.resolve(strict=True) != base:
        raise ValueError(f"Unexpected symlink in release path: {base}")
    base_sysout = SYSOUTS[args.sysout]
    greet_relative = greet_path(args.sysout)
    auth = private_auth(args.xauthority)
    cookie = guest_cookie(args.display, auth)
    state = state_directory(args.state_dir, base, auth)
    for relative in (MAIKO, base_sysout, greet_relative):
        item = base / relative
        if item.resolve() != item:
            raise ValueError(f"Unexpected symlink in release path: {item}")
        verify(item, COMPONENTS[relative])
    save = state / "lisp.virtualmem"
    if not args.resume and (save.exists() or save.is_symlink()):
        raise ValueError("State directory already contains lisp.virtualmem; use --resume or a new state directory")
    source = save if args.resume else base / base_sysout
    if not source.is_file() or source.is_symlink():
        raise ValueError(f"Expected a regular sysout file: {source}")
    guest_source = Path("/state/lisp.virtualmem") if args.resume else GUEST_RELEASE / base_sysout
    libs = libraries(base / MAIKO, os.environ.get("MEDLEY_LIBRARY_PATH"))
    sock = verify_x(args.display, auth)

    # No whole host dirs, desktop, rootfs, or store mounts. Give Maiko only
    # the selected cookie, independent of the container's UTS hostname.
    guest_env = {
        "PATH": "/runtime", "HOME": "/state", "USER": "medley", "LOGNAME": "medley",
        "TZ": "UTC", "LANG": "C", "DISPLAY": args.display, "XAUTHORITY": "/run/Xauthority",
        "MEDLEYDIR": str(GUEST_RELEASE / "medley"),
        "MEDLEY_LOADUPS_DIR": str(GUEST_RELEASE / "medley/loadups"), "LOGINDIR": "/state",
        "LDESOURCESYSOUT": str(guest_source), "LDEDESTSYSOUT": "/state/lisp.virtualmem",
        "LDEINIT": str(GUEST_RELEASE / greet_relative), "LDEKBDTYPE": "X",
    }
    command = [tool("bwrap"), "--unshare-user", "--unshare-pid", "--unshare-ipc", "--unshare-net",
               "--unshare-uts", "--hostname", "medley", "--cap-drop", "ALL", "--die-with-parent",
               "--clearenv", "--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp",
               "--ro-bind", str(sock), str(sock), "--perms", "0600",
               "--ro-bind-data", "{cookie-fd}", "/run/Xauthority",
               "--ro-bind", str(base), str(GUEST_RELEASE), "--bind", str(state), "/state",
               "--chdir", "/state"]
    # For harness pipes/logs, preserve the caller's process group. Never give
    # Maiko the host's controlling terminal when a user launches it directly.
    if has_terminal():
        command.append("--new-session")
    for name, value in guest_env.items():
        command.extend(("--setenv", name, value))
    for name, source_lib in sorted(libs.items()):
        command.extend(("--ro-bind", str(source_lib), f"/runtime/{name}"))
    command.extend(("--", f"/runtime/{LOADER}", "--inhibit-cache", "--library-path", "/runtime",
                    str(GUEST_RELEASE / MAIKO), str(guest_source), "-NF", "-id", "museum",
                    "-title", "Medley", "-g", args.geometry, "-sc", args.geometry))
    if args.memory_mib is not None:
        command.extend(("-m", args.memory_mib))
    return command, source, libs, cookie


def fd_number(value):
    if not re.fullmatch(r"[0-9]+", value) or not 3 <= int(value) < 2**31:
        raise argparse.ArgumentTypeError("expected an inherited writable descriptor >= 3")
    return int(value)


def launch_record(args, command, source, libs):
    base = DIST / RELEASE
    greet = greet_path(args.sysout)
    launcher = Path(__file__).resolve()
    record = {
        "release": RELEASE, "archive": ARCHIVE, "archive_sha256": SHA256,
        "launcher_sha256": sha256(launcher),
        "fetch_sha256": sha256(launcher.with_name("fetch.py")),
        "bwrap": {"path": command[0], "sha256": sha256(Path(command[0]))},
        "maiko": str(base / MAIKO), "maiko_sha256": COMPONENTS[MAIKO],
        "greet_file": str(base / greet), "greet_sha256": COMPONENTS[greet],
        "source_sysout": str(source), "source_sysout_sha256": sha256(source),
        "source_kind": "private-resume" if args.resume else args.sysout,
        "libraries": {name: {"path": str(path), "sha256": sha256(path)} for name, path in libs.items()},
        "command": command,
    }
    if args.memory_mib is not None:
        record["memory_mib"] = int(args.memory_mib)
    return record


def emit_exec_plan(fd, record):
    # Close the inherited host-only destination before exec; never mount it.
    with os.fdopen(fd, "w", encoding="utf-8") as stream:
        print(json.dumps(record, indent=2, sort_keys=True), file=stream)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--display", required=True, type=local_display, help="private X server, e.g. :91")
    parser.add_argument("--xauthority", required=True, type=Path, help="private cookie file outside state directory")
    parser.add_argument("--state-dir", required=True, type=Path, help="private writable directory (created mode 0700)")
    parser.add_argument("--geometry", default="1200x800", type=geometry)
    parser.add_argument("--sysout", choices=SYSOUTS, default="full", help="select a pinned packaged sysout")
    parser.add_argument("--memory-mib", choices=("256",), help="request 256 MiB for a fresh full sysout only")
    parser.add_argument("--resume", action="store_true", help="boot the private lisp.virtualmem instead of the base")
    plans = parser.add_mutually_exclusive_group()
    plans.add_argument("--print-plan", action="store_true", help="verify inputs and print local provenance without launching")
    plans.add_argument("--plan-fd", type=fd_number, help="write the pre-exec provenance to an inherited writable descriptor")
    args = parser.parse_args()
    try:
        if args.plan_fd is not None and fcntl.fcntl(args.plan_fd, fcntl.F_GETFL) & os.O_ACCMODE == os.O_RDONLY:
            raise ValueError("--plan-fd must be writable")
        command, source, libs, cookie = plan(args)
        if args.print_plan:
            print(json.dumps(launch_record(args, command, source, libs), indent=2, sort_keys=True))
        else:
            fd = os.memfd_create("medley-Xauthority")
            os.write(fd, cookie)
            os.lseek(fd, 0, os.SEEK_SET)
            os.set_inheritable(fd, True)
            command[command.index("{cookie-fd}")] = str(fd)
            if args.plan_fd is not None:
                emit_exec_plan(args.plan_fd, launch_record(args, command, source, libs))
            os.execv(command[0], command)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        sys.exit(f"Medley launch: {exc}. See containers/medley/README.md.")


if __name__ == "__main__":
    main()
