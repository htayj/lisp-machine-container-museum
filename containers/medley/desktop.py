#!/usr/bin/env python3
"""Open the Medley container in a private Xephyr window on the caller's desktop."""

import argparse
import os
from pathlib import Path
import secrets
import signal
import struct
import subprocess
import sys
import tempfile
import time

from fetch import DIST, SYSOUTS
from run import X_SOCKETS, geometry, local_display, tool, verify_x


def free_display():
    for number in range(91, 161):
        if not ((X_SOCKETS / f"X{number}").exists() or Path(f"/tmp/.X{number}-lock").exists()):
            return f":{number}"
    raise ValueError("No free Xephyr display in :91–:160")


def make_auth(path, display):
    fields = (display[1:].encode(), b"MIT-MAGIC-COOKIE-1", secrets.token_bytes(16))
    with open(path, "xb", opener=restricted_create) as stream:
        stream.write(b"\xff\xff\0\0" + b"".join(struct.pack(">H", len(field)) + field for field in fields))


def restricted_create(path, flags):
    return os.open(path, flags, 0o600)


def wait_display(xserver, display, auth):
    deadline = time.monotonic() + 8
    while xserver.poll() is None and time.monotonic() < deadline:
        try:
            verify_x(display, auth)
            return
        except (FileNotFoundError, subprocess.CalledProcessError):
            time.sleep(0.1)
    raise ValueError(f"Xephyr did not open its dedicated X display {display}")


def terminate(proc):
    if proc is not None and proc.poll() is None:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()


def desktop(args):
    if not os.environ.get("DISPLAY"):
        raise ValueError("Xephyr needs an existing X11/Xwayland display; use private Xvfb for headless operation")
    display = args.display or free_display()
    number = display[1:]
    if (X_SOCKETS / f"X{number}").exists() or Path(f"/tmp/.X{number}-lock").exists():
        raise ValueError(f"Nested display is already in use: {display}")
    width, height = map(int, args.geometry.split("x"))
    DIST.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".xephyr-", dir=DIST) as tmp:
        auth = Path(tmp) / "Xauthority"
        make_auth(auth, display)
        launcher = None
        xserver = subprocess.Popen([
            tool("Xephyr"), display, "-screen", f"{width + 24}x{height + 24}x24", "-title", "Medley (isolated)",
            "-nolisten", "tcp", "-extension", "MIT-SHM", "-noreset", "-auth", str(auth),
        ], stdin=subprocess.DEVNULL, start_new_session=True)
        try:
            wait_display(xserver, display, auth)
            command = [sys.executable, str(Path(__file__).with_name("run.py")),
                       "--display", display, "--xauthority", str(auth), "--state-dir", str(args.state_dir),
                       "--geometry", args.geometry, "--sysout", args.sysout]
            if args.resume:
                command.append("--resume")
            launcher = subprocess.Popen(command, stdin=subprocess.DEVNULL, start_new_session=True)
            while launcher.poll() is None:
                if xserver.poll() is not None:
                    raise ValueError("Nested X server exited while Medley was running")
                time.sleep(0.1)
            return launcher.returncode if launcher.returncode >= 0 else 128 - launcher.returncode
        finally:
            # Signal only the launcher's outer PID, never ldex or its process
            # group; Bubblewrap tears down the guest via --die-with-parent.
            terminate(launcher)
            terminate(xserver)


class Interrupted(Exception):
    pass


def interrupted(signum, _frame):
    raise Interrupted(signum)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-dir", required=True, type=Path)
    parser.add_argument("--display", type=local_display, help="Xephyr display number (auto-select by default)")
    parser.add_argument("--geometry", default="1200x800", type=geometry)
    parser.add_argument("--sysout", choices=SYSOUTS, default="full")
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    for signum in (signal.SIGHUP, signal.SIGINT, signal.SIGTERM):
        signal.signal(signum, interrupted)
    try:
        sys.exit(desktop(args))
    except Interrupted as exc:
        sys.exit(128 + exc.args[0])
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        sys.exit(f"Medley desktop: {exc}. See containers/medley/README.md.")


if __name__ == "__main__":
    main()
