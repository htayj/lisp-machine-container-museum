#!/usr/bin/env python3
"""Named, private Xvfb computer-use sessions for the pinned Medley release (Linux)."""

from __future__ import annotations

import argparse
import contextlib
import ctypes
import datetime as dt
import fcntl
import hashlib
import importlib.util
import json
import math
import os
import re
import secrets
import select
import shutil
import signal
import stat
import struct
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE_ROOT = ROOT / "build/medley-computer-use"
LAUNCHER = ROOT / "containers/medley/run.py"
FETCH_MODULE = LAUNCHER.with_name("fetch.py")
RELEASE_SPEC = importlib.util.spec_from_file_location("medley_release", FETCH_MODULE)
release = importlib.util.module_from_spec(RELEASE_SPEC)
RELEASE_SPEC.loader.exec_module(release)
RELEASE = release.RELEASE
DEFAULT_SYSOUT = "full"
GUEST_RELEASE = Path("/opt/medley-release")
# Insert is a candidate for the guest Copy key, not an X modifier.
GESTURE_KEYS = ("Shift_L", "Shift_R", "Control_L", "Control_R", "Alt_L", "Alt_R", "Meta_L", "Meta_R", "Insert")
MAX_GESTURE_POINTS = 32


def profile_members(sysout):
    greet = "APPS-INIT.LCOM" if sysout == "apps" else "MEDLEYDIR-INIT.LCOM"
    if sysout not in release.SYSOUTS:
        raise HarnessError(f"unknown sysout profile: {sysout}")
    return {"base_sysout": release.SYSOUTS[sysout], "maiko_ldex": release.MAIKO,
            "greet_file": f"medley/greetfiles/{greet}"}


def artifact_pins(sysout):
    return {"release_archive": (release.DIST / release.ARCHIVE, release.SHA256), **{
        name: (release.DIST / RELEASE / member, release.COMPONENTS[member])
        for name, member in profile_members(sysout).items()}}
TOOLS = ("Xvfb", "xdpyinfo", "xdotool", "magick", "bwrap")
SCREEN = "1280x960x24"
GEOMETRY = "1200x800"
LOADER = "ld-linux-x86-64.so.2"
SCHEMA = 2
BOOT_ID = Path("/proc/sys/kernel/random/boot_id").read_text().strip()


class HarnessError(RuntimeError):
    pass


class StopRequested(Exception):
    pass


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="milliseconds")


def slug(value):
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,47}", value):
        raise argparse.ArgumentTypeError("expected 1–48 ASCII letters, digits, underscores or hyphens")
    return value


def seconds(value):
    n = float(value)
    if not math.isfinite(n) or not 0 < n <= 180:
        raise argparse.ArgumentTypeError("expected a finite duration in (0, 180] seconds")
    return n


def private_dir(path, *, create):
    if path.resolve() != path:
        raise HarnessError(f"refusing symlink in host path: {path}")
    if create:
        path.mkdir(mode=0o700, parents=True, exist_ok=True)
    st = path.stat()
    if not path.is_dir() or st.st_uid != os.getuid() or st.st_mode & 0o077:
        raise HarnessError(f"not an owner-only directory: {path}")
    return path


@contextlib.contextmanager
def session_lock(name, *, create=False):
    if slug(name) != name:
        raise HarnessError("invalid session name")
    private_dir(STATE_ROOT, create=create)
    session = private_dir(STATE_ROOT / name, create=create)
    fd = os.open(session / "lock", os.O_WRONLY | os.O_CREAT | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, "wb") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        yield session


def write_atomic(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".tmp-", delete=False) as out:
        tmp = Path(out.name)
        try:
            out.write(data)
            out.flush()
            os.fsync(out.fileno())
            tmp.replace(path)
        finally:
            tmp.unlink(missing_ok=True)


def write_json(path, value):
    write_atomic(path, (json.dumps(value, indent=2, sort_keys=True) + "\n").encode())


def read_json(path):
    return json.loads(path.read_bytes())


def current_run(session):
    generation = (session / "current").read_text().strip()
    if not re.fullmatch(r"[0-9]{6}-[0-9a-f]{12}", generation):
        raise HarnessError("invalid generation pointer")
    return private_dir(session / generation, create=False)


def identity(path):
    with path.open("rb") as stream:
        return {"filename": path.name, "bytes": os.fstat(stream.fileno()).st_size,
                "sha256": hashlib.file_digest(stream, "sha256").hexdigest()}


def measure_artifacts(sysout, measured=None):
    if measured is None:
        measured = {}
    artifacts = {}
    for key, (path, expected) in artifact_pins(sysout).items():
        if path not in measured:
            if path.resolve(strict=True) != path or not path.is_file():
                raise HarnessError(f"expected a regular, non-symlink artifact: {path}")
            measured[path] = identity(path)
        item = measured[path]
        if item["sha256"] != expected:
            raise HarnessError(f"pinned digest mismatch: {path}")
        artifacts[key] = item
    return artifacts


def measure_tools():
    tools = {}
    for tool in TOOLS:
        executable = shutil.which(tool)
        if not executable:
            raise HarnessError(f"missing tool on PATH: {tool}")
        path = Path(executable).resolve(strict=True)
        tools[tool] = {"path": str(path), **identity(path)}
    for name, path in {"python": Path(sys.executable).resolve(), "harness": Path(__file__).resolve(),
                       "launcher": LAUNCHER, "launcher_fetch_module": FETCH_MODULE}.items():
        tools[name] = {"path": str(path), **identity(path)}
    return tools


def provenance(sysout):
    host = os.uname()
    return {"profile": RELEASE, "sysout": sysout, "maiko_revision": "9259716e",
            "artifacts": measure_artifacts(sysout), "tools": measure_tools(), "python_version": sys.version,
            "host_system": host.sysname, "host_kernel": host.release, "host_architecture": host.machine}


def doctor():
    """Check local inputs and tool identities without starting Xvfb or a session."""
    host = os.uname()
    if host.sysname != "Linux" or host.machine != "x86_64":
        raise HarnessError("the pinned Medley release needs x86_64 Linux")
    if not shutil.which("ldd"):
        raise HarnessError("missing launcher prerequisite on PATH: ldd")
    measured = {}
    profiles = {name: measure_artifacts(name, measured) for name in release.SYSOUTS}
    return {"check": "offline artifact and tool identities; not a display, sandbox, or boot test",
            "release": RELEASE, "default_sysout": DEFAULT_SYSOUT, "profiles": profiles, "tools": measure_tools()}


def process_record(pid):
    try:
        fields = Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()
    except (OSError, IndexError):
        return None
    if fields[0] in {"Z", "X"}:
        return None
    return {"pid": pid, "boot_id": BOOT_ID, "start_ticks": int(fields[19])}


def is_live(record):
    return bool(record and record == process_record(record["pid"]))


def signal_exact(record, signum):
    if not record or record["boot_id"] != BOOT_ID:
        return False
    try:
        fd = os.pidfd_open(record["pid"])
    except ProcessLookupError:
        return False
    try:
        if not is_live(record):
            return False
        signal.pidfd_send_signal(fd, signum)
        return True
    except ProcessLookupError:
        return False
    finally:
        os.close(fd)


def tool(state, name):
    return state["provenance"]["tools"][name]["path"]


def local_env(run, *, state=None, authenticated=True):
    env = {"PATH": os.environ.get("PATH", os.defpath), "LC_ALL": "C", "HOME": str(run),
           "TMPDIR": str(run)}
    if state is not None:
        # Prefer the executables fingerprinted at the start, even if a profile
        # symlink changes while the session is live.
        tool_dirs = dict.fromkeys(str(Path(tool(state, n)).parent) for n in ("bwrap", "xdpyinfo"))
        env["PATH"] = os.pathsep.join((*tool_dirs, env["PATH"]))
        env["DISPLAY"] = state["display"]
        env["XAUTHORITY"] = str(run / ("Xauthority" if authenticated else "no-cookie"))
    return env


def command(argv, *, run, state=None, data=None, timeout=5, check=True, authenticated=True):
    result = subprocess.run(argv, input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            env=local_env(run, state=state, authenticated=authenticated),
                            cwd=run, timeout=timeout)
    if check and result.returncode:
        error = result.stderr.decode(errors="replace").strip()
        raise HarnessError(f"{Path(argv[0]).name} exited {result.returncode}: {error}")
    return result


def xdo(run, state, *args, check=True):
    result = command([tool(state, "xdotool"), *map(str, args)], run=run, state=state, check=check)
    if check and result.stderr:
        raise HarnessError(f"xdotool diagnostic: {result.stderr.decode(errors='replace').strip()}")
    return result


def window_details(run, state, window_id):
    geom = xdo(run, state, "getwindowgeometry", "--shell", window_id).stdout.decode()
    fields = dict(line.split("=", 1) for line in geom.splitlines() if "=" in line)
    geometry = {key.lower(): int(fields[key]) for key in ("X", "Y", "WIDTH", "HEIGHT", "SCREEN")}
    return {"id": int(window_id), "title": xdo(run, state, "getwindowname", window_id).stdout.decode(
        errors="replace").rstrip("\n"), "geometry": geometry}


def find_window(run, state):
    result = xdo(run, state, "search", "--onlyvisible", "--name", "^Medley$", check=False)
    if result.returncode not in (0, 1) or result.stderr:
        raise HarnessError("X window search failed")
    windows = result.stdout.split()
    if len(windows) != 1:
        return None
    window = window_details(run, state, windows[0].decode())
    geometry = window["geometry"]
    return window if window["title"] == "Medley" and geometry["width"] >= 320 and geometry["height"] >= 240 else None


def start_process(argv, env, run, logfile, *, pass_fds=()):
    # Single-threaded Linux supervisor. Protect children if it is killed between
    # polling/cleanup operations; bwrap also ties its namespace to its parent.
    parent = os.getpid()
    libc = ctypes.CDLL(None, use_errno=True)

    def tie_to_parent():
        if libc.prctl(1, signal.SIGKILL, 0, 0, 0) != 0 or os.getppid() != parent:
            os._exit(126)

    with (run / logfile).open("ab", buffering=0) as out:
        child = subprocess.Popen(argv, cwd=run, env=env, stdin=subprocess.DEVNULL,
                                 stdout=out, stderr=out, start_new_session=True,
                                 preexec_fn=tie_to_parent, pass_fds=pass_fds)
    return child


def exited(child):
    # Observe without reaping: the child PID remains reserved until cleanup.
    return child is not None and os.waitid(os.P_PID, child.pid, os.WEXITED | os.WNOHANG | os.WNOWAIT) is not None


def terminate(child, grace=4):
    result = {"started": child is not None, "live_at_cleanup": False, "term_sent": False,
              "forced_kill": False, "returncode": None}
    if child is None:
        return result
    # Signal only our direct child (outer Bubblewrap or Xvfb), never the whole
    # group: a guest Maiko SIGTERM is not a Lisp-level logout. Bubblewrap's
    # PID namespace and parent-death policy take care of its descendants.
    result["live_at_cleanup"] = not exited(child)
    if result["live_at_cleanup"]:
        try:
            os.kill(child.pid, signal.SIGTERM)
            result["term_sent"] = True
        except ProcessLookupError:
            pass
    deadline = time.monotonic() + grace
    while not exited(child) and time.monotonic() < deadline:
        time.sleep(0.04)
    if not exited(child):
        try:
            os.kill(child.pid, signal.SIGKILL)
            result["forced_kill"] = True
        except ProcessLookupError:
            pass
    result["returncode"] = child.wait(timeout=4)
    return result


def choose_display():
    for _ in range(100):
        number = 100 + secrets.randbelow(900)
        if not any(os.path.lexists(path) for path in (f"/tmp/.X{number}-lock", f"/tmp/.X11-unix/X{number}")):
            return number
    raise HarnessError("no unused local display candidate")


def prepare_xvfb(run, state):
    number = choose_display()
    state["display"] = f":{number}"
    auth = run / "Xauthority"
    # Xauthority FamilyWild is scoped to this display number. In particular it
    # matches from the launcher's separate UTS hostname. The random credential
    # is written only to this private file, never command argv or evidence.
    fields = (b"", str(number).encode(), b"MIT-MAGIC-COOKIE-1", secrets.token_bytes(16))
    write_atomic(auth, struct.pack(">H", 65535) + b"".join(struct.pack(">H", len(f)) + f for f in fields))
    rd, wr = os.pipe()
    argv = [tool(state, "Xvfb"), state["display"], "-displayfd", str(wr), "-screen", "0", SCREEN,
            "-nolisten", "tcp", "-noreset", "-extension", "MIT-SHM", "-auth", str(auth)]
    try:
        process = start_process(argv, local_env(run), run, "xvfb.log", pass_fds=(wr,))
    except BaseException:
        os.close(rd)
        raise
    finally:
        os.close(wr)
    return process, rd, number


def verify_xvfb(run, state, process, ready_fd, number):
    with os.fdopen(ready_fd, "rb", buffering=0) as ready:
        if not select.select([ready], [], [], 5)[0] or ready.readline(16).strip() != str(number).encode():
            raise HarnessError("owned Xvfb did not report the selected display ready")
    if exited(process):
        raise HarnessError("Xvfb exited during readiness")
    argv = [tool(state, "xdpyinfo")]
    good = command(argv, run=run, state=state)
    bad = command(argv, run=run, state=state, authenticated=False, check=False)
    extensions = good.stdout.splitlines()
    if any(line.strip() == b"MIT-SHM" for line in extensions):
        raise HarnessError("Xvfb unexpectedly advertises MIT-SHM")
    if not any(line.strip() == b"XTEST" for line in extensions):
        raise HarnessError("Xvfb does not advertise XTEST")
    if not bad.returncode:
        raise HarnessError("Xvfb allowed a connection without the cookie")
    state["xvfb_policy"] = {"screen": SCREEN, "tcp_listening_requested": False,
                           "mit_shm_advertised": False, "xtest_advertised": True,
                           "connection_without_cookie_rejected": True}


def private_sysout(run):
    """Fingerprint only the known output, never follow guest-created links."""
    path = run / "guest/lisp.virtualmem"
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    except FileNotFoundError:
        return {"status": "absent"}
    except OSError as error:
        return {"status": "unreadable", "error": str(error)}
    try:
        with os.fdopen(fd, "rb") as stream:
            st = os.fstat(stream.fileno())
            if not stat.S_ISREG(st.st_mode) or st.st_nlink != 1 or st.st_uid != os.getuid():
                return {"status": "not_private_regular_file"}
            # Bound measurement even if a guest creates an arbitrary sparse file.
            if st.st_size > 1024**3:
                return {"status": "too_large", "bytes": st.st_size}
            return {"status": "present", "filename": path.name, "bytes": st.st_size,
                    "sha256": hashlib.file_digest(stream, "sha256").hexdigest()}
    except OSError as error:
        return {"status": "unreadable", "error": str(error)}


def read_launch_plan(fd):
    raw = os.pread(fd, 256 * 1024 + 1, 0)
    if not raw or len(raw) > 256 * 1024:
        raise HarnessError("launcher did not emit a bounded execution plan")
    plan = json.loads(raw)
    if not isinstance(plan, dict) or plan.get("release") != RELEASE:
        raise HarnessError("launcher execution plan has the wrong release")
    return plan


def validate_memory_profile(sysout, memory_mib):
    if memory_mib is not None and (type(memory_mib) is not int or memory_mib != 256 or sysout != "full"):
        raise HarnessError("--memory-mib 256 requires a fresh full sysout")


def launch_command_sections(run, display, base, members, libs, *, memory_mib=None):
    """The exact sandbox and Maiko grammar accepted by this harness."""
    socket = f"/tmp/.X11-unix/X{display[1:]}"
    before_fd = ["--unshare-user", "--unshare-pid", "--unshare-ipc", "--unshare-net", "--unshare-uts",
                 "--hostname", "medley", "--cap-drop", "ALL", "--die-with-parent", "--clearenv",
                 "--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp", "--ro-bind", socket, socket,
                 "--perms", "0600", "--ro-bind-data"]
    after_fd = ["/run/Xauthority", "--ro-bind", str(base), str(GUEST_RELEASE),
                "--bind", str(run / "guest"), "/state", "--chdir", "/state"]
    source = str(GUEST_RELEASE / members["base_sysout"])
    env = {"PATH": "/runtime", "HOME": "/state", "USER": "medley", "LOGNAME": "medley", "TZ": "UTC", "LANG": "C",
           "DISPLAY": display, "XAUTHORITY": "/run/Xauthority", "MEDLEYDIR": str(GUEST_RELEASE / "medley"),
           "MEDLEY_LOADUPS_DIR": str(GUEST_RELEASE / "medley/loadups"), "LOGINDIR": "/state",
           "LDESOURCESYSOUT": source, "LDEDESTSYSOUT": "/state/lisp.virtualmem",
           "LDEINIT": str(GUEST_RELEASE / members["greet_file"]), "LDEKBDTYPE": "X"}
    for name, value in env.items():
        after_fd.extend(("--setenv", name, value))
    for name, identity in sorted(libs.items()):
        after_fd.extend(("--ro-bind", identity["path"], f"/runtime/{name}"))
    maiko = [f"/runtime/{LOADER}", "--inhibit-cache", "--library-path", "/runtime",
             str(GUEST_RELEASE / members["maiko_ldex"]), source,
             "-NF", "-id", "museum", "-title", "Medley", "-g", GEOMETRY, "-sc", GEOMETRY]
    if memory_mib is not None:
        maiko.extend(("-m", str(memory_mib)))
    return before_fd, after_fd, maiko


def verify_launch_plan(plan, provenance_record, run, display, *, memory_mib=None):
    artifacts = provenance_record["artifacts"]
    tools = provenance_record["tools"]
    sysout = provenance_record["sysout"]
    validate_memory_profile(sysout, memory_mib)
    if (memory_mib is None and "memory_mib" in plan
            or memory_mib is not None and (type(plan.get("memory_mib")) is not int
                                          or plan["memory_mib"] != memory_mib)):
        raise HarnessError("launcher execution plan does not match requested memory_mib")
    members = profile_members(sysout)
    base = release.DIST / RELEASE
    pinned_values = {"release": RELEASE, "archive": release.ARCHIVE,
                     "archive_sha256": artifacts["release_archive"]["sha256"],
                     "source_kind": sysout, "source_sysout": str(base / members["base_sysout"]),
                     "source_sysout_sha256": artifacts["base_sysout"]["sha256"],
                     "maiko": str(base / members["maiko_ldex"]), "maiko_sha256": artifacts["maiko_ldex"]["sha256"],
                     "greet_file": str(base / members["greet_file"]), "greet_sha256": artifacts["greet_file"]["sha256"],
                     "launcher_sha256": tools["launcher"]["sha256"],
                     "fetch_sha256": tools["launcher_fetch_module"]["sha256"]}
    for key, value in pinned_values.items():
        if plan.get(key) != value:
            raise HarnessError(f"launcher execution plan does not match measured {key}")
    argv = plan.get("command")
    libs = plan.get("libraries")
    wrapper = plan.get("bwrap")
    if not (isinstance(argv, list) and argv and all(isinstance(arg, str) for arg in argv)
            and isinstance(wrapper, dict) and wrapper.get("path") == argv[0]
            and Path(argv[0]).resolve() == Path(tools["bwrap"]["path"])
            and wrapper.get("sha256") == tools["bwrap"]["sha256"]):
        raise HarnessError("launcher execution plan has inconsistent Bubblewrap identity")
    if not (isinstance(libs, dict) and {LOADER, "libc.so.6", "libX11.so.6", "libbsd.so.0"}.issubset(libs)
            and all(re.fullmatch(r"[\w.+-]+", name, re.ASCII) and name not in (".", "..")
                    and isinstance(item, dict) and isinstance(item.get("path"), str)
                    and Path(item["path"]).is_absolute() and isinstance(item.get("sha256"), str)
                    and re.fullmatch(r"[0-9a-f]{64}", item["sha256"]) for name, item in libs.items())):
        raise HarnessError("launcher execution plan has no complete runtime library identities")
    if argv.count("--") != 1:
        raise HarnessError("launcher execution plan must identify one Maiko command")
    boundary = argv.index("--")
    options, command = argv[1:boundary], argv[boundary + 1:]
    before_fd, after_fd, maiko = launch_command_sections(run, display, base, members, libs,
                                                         memory_mib=memory_mib)
    cookie_fd = len(before_fd)
    if (options[:cookie_fd] != before_fd or len(options) <= cookie_fd
            or not re.fullmatch(r"[0-9]{1,10}", options[cookie_fd]) or int(options[cookie_fd]) < 3
            or options[cookie_fd + 1:] != after_fd):
        raise HarnessError("launcher execution command does not match the sandbox mounts and environment")
    if command != maiko:
        raise HarnessError("launcher execution command does not match the selected Maiko invocation")


def final_status(reason, cleanup, saved, *, error=False):
    wrapper = cleanup["launcher"]
    observed_exit = reason == "launcher_exited" and not wrapper.get("live_at_cleanup")
    code = wrapper.get("returncode")
    # This is the exact outer wrapper's wait result. A natural successful
    # completion is not a separately observed Maiko PID/exit status, and a
    # signal on the wrapper is never guest status or evidence of a save.
    guest_exit = {"kind": "not_started" if wrapper.get("started") is False else
                          "natural_wrapper_exit" if observed_exit else "not_observed",
                  "direct_status_observed": False}
    forced = bool(wrapper.get("term_sent") or wrapper.get("forced_kill") or (
        reason == "stop_requested" and wrapper.get("live_at_cleanup")))
    failed = (error or reason not in ("launcher_exited", "stop_requested") or
              any("cleanup_error" in item for item in cleanup.values()) or (observed_exit and code != 0))
    return {"status": "failed" if failed else "stopped", "guest_exit": guest_exit,
            "forced_stop": forced, "wrapper_kill_escalated": bool(wrapper.get("forced_kill")),
            "state_may_be_incomplete": bool(wrapper.get("started", True) and (
                forced or not observed_exit or code != 0 or saved["status"] != "present")),
            "guest_save_verified": None, "guest_persistence_verified": False}


def supervise(run):
    state = read_json(run / "run.json")
    state["processes"] = {"supervisor": process_record(os.getpid()), "xvfb": None, "launcher": None}
    state_path = run / "run.json"
    stop = False

    def request_stop(_sig, _frame):
        nonlocal stop
        stop = True

    signal.signal(signal.SIGTERM, request_stop)
    xvfb = launcher = None
    plan_fd = None
    reason = "startup_failed"
    phase = "provenance"
    try:
        sysout = state["sysout"]
        memory_mib = state.get("memory_mib")
        validate_memory_profile(sysout, memory_mib)
        write_json(state_path, state)
        state["provenance"] = provenance(sysout)
        if stop:
            raise StopRequested
        phase = "xvfb"
        xvfb, ready_fd, number = prepare_xvfb(run, state)
        state["processes"]["xvfb"] = process_record(xvfb.pid)
        verify_xvfb(run, state, xvfb, ready_fd, number)
        if stop:
            raise StopRequested
        phase = "launcher"
        guest = private_dir(run / "guest", create=True)
        plan_fd = os.memfd_create("medley-launch-plan", os.MFD_CLOEXEC)
        argv = [tool(state, "python"), str(LAUNCHER), "--display", state["display"],
                "--xauthority", str(run / "Xauthority"), "--state-dir", str(guest),
                "--sysout", sysout, "--geometry", GEOMETRY, "--plan-fd", str(plan_fd)]
        if memory_mib is not None:
            argv.extend(("--memory-mib", str(memory_mib)))
        state["launcher_argv"] = argv
        if stop:
            raise StopRequested
        launcher = start_process(argv, local_env(run, state=state), run, "medley.log", pass_fds=(plan_fd,))
        state["processes"]["launcher"] = process_record(launcher.pid)
        write_json(state_path, state)
        phase = "window"
        deadline = time.monotonic() + state["window_timeout_seconds"]
        previous, stable = None, 0
        while not stop:
            if exited(launcher) or exited(xvfb):
                raise HarnessError("launcher or Xvfb exited before a stable window; see local logs")
            if time.monotonic() >= deadline:
                raise HarnessError("no unique stable visible window before timeout")
            window = find_window(run, state)
            stable = stable + 1 if window and window == previous else 0
            previous = window
            if stable >= 2:
                break
            time.sleep(0.25)
        if stop:
            raise StopRequested
        phase = "launch_plan"
        state["launch_plan"] = read_launch_plan(plan_fd)
        verify_launch_plan(state["launch_plan"], state["provenance"], run, state["display"],
                           memory_mib=memory_mib)
        if memory_mib is not None:
            state["memory_evidence"] = "verified-launch-plan"
        state.update(status="running", window=window, window_detected_at=now(),
                     sysout_evidence="verified-launch-plan")
        write_json(state_path, state)
        phase = "running"
        while not stop and not exited(launcher) and not exited(xvfb):
            time.sleep(0.1)
        reason = ("launcher_exited" if exited(launcher) else "xvfb_exited" if exited(xvfb) else "stop_requested")
    except StopRequested:
        reason = "stop_requested"
    except BaseException as error:
        state["error"] = {"phase": phase, "message": str(error), "type": type(error).__name__}
        if phase == "running":
            reason = "supervision_failed"
    finally:
        if plan_fd is not None:
            if "launch_plan" not in state:
                try:
                    state["launch_plan"] = read_launch_plan(plan_fd)
                except (HarnessError, OSError, ValueError):
                    pass
            os.close(plan_fd)
        state.update(status="stopping", termination_reason=reason)
        try:
            write_json(state_path, state)
        except OSError as error:
            state["error"] = {"phase": "teardown", "message": str(error), "type": type(error).__name__}
        cleanup = {}
        for name, child in (("launcher", launcher), ("xvfb", xvfb)):
            try:
                cleanup[name] = terminate(child)
            except Exception as error:
                cleanup[name] = {"started": child is not None, "cleanup_error": str(error)}
        saved = private_sysout(run) if launcher and not is_live(state["processes"]["launcher"]) else {"status": "not_measured"}
        try:
            base_after = identity(artifact_pins(sysout)["base_sysout"][0]) if launcher else None
        except OSError as error:
            base_after = {"error": str(error)}
        state.update(final_status(reason, cleanup, saved, error=bool(state.get("error"))))
        state.update(ended_at=now(), termination=cleanup, private_sysout=saved, base_sysout_after=base_after)
        write_json(state_path, state)
    return int(state["status"] == "failed")


def status(run):
    state = read_json(run / "run.json")
    if "sysout_evidence" not in state:
        # Legacy schema 1/2 records predate selection. Preserve the distinction
        # between a launcher's own plan, a separate preflight, and inference.
        for field in ("launch_plan", "launcher_preflight"):
            record = state.get(field)
            if isinstance(record, dict) and "source_kind" in record:
                kind = record["source_kind"]
                state.setdefault("sysout", kind if isinstance(kind, str) and kind in release.SYSOUTS else None)
                state["sysout_evidence"] = f"legacy-{field.replace('_', '-')}"
                break
        else:
            evidence = "requested" if "sysout" in state else "legacy-default-inferred"
            state.setdefault("sysout", DEFAULT_SYSOUT)
            state["sysout_evidence"] = evidence
    live = {name: is_live(record) for name, record in state.get("processes", {}).items()}
    if state["status"] in {"starting", "running", "stopping"} and not live.get("supervisor"):
        state["observed_status"] = "supervisor_missing"
    elif state["status"] == "running" and not all(live.get(name) for name in ("xvfb", "launcher")):
        state["observed_status"] = "process_exited_pending_teardown"
    return {**state, "live_processes": live}


def start(session, timeout, sysout, *, memory_mib=None):
    validate_memory_profile(sysout, memory_mib)
    current = session / "current"
    counter = 1
    if current.exists():
        previous = current_run(session)
        old = status(previous)
        if any(old["live_processes"].values()):
            raise HarnessError("session already has live processes; stop it first")
        previous_memory_mib = old.get("memory_mib")
        validate_memory_profile(old["sysout"], previous_memory_mib)
        if previous_memory_mib != memory_mib:
            raise HarnessError("session has a different memory profile; use a new session name")
        counter = int(previous.name.split("-", 1)[0]) + 1
    run = private_dir(session / f"{counter:06d}-{secrets.token_hex(6)}", create=True)
    initial = {"schema": SCHEMA, "session": session.name, "generation": run.name,
               "created_at": now(), "status": "starting", "sysout": sysout,
               "sysout_evidence": "requested", "window_timeout_seconds": timeout}
    if memory_mib is not None:
        initial.update(memory_mib=memory_mib, memory_evidence="requested")
    write_json(run / "run.json", initial)
    write_atomic(current, (run.name + "\n").encode())
    with (run / "supervisor.log").open("ab", buffering=0) as out:
        supervisor = subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "_supervise", str(run)],
                                      cwd=run, env=local_env(run), stdin=subprocess.DEVNULL,
                                      stdout=out, stderr=out, start_new_session=True)
    deadline = time.monotonic() + timeout + 35
    try:
        while time.monotonic() < deadline:
            state = read_json(run / "run.json")
            if state["status"] == "running":
                observed = status(run)
                if observed["status"] == "running" and "observed_status" not in observed:
                    return observed
            if supervisor.poll() is not None:
                raise HarnessError(f"start failed: {state.get('error', state['status'])}; see {run}")
            time.sleep(0.1)
        raise HarnessError(f"start timed out; see {run}")
    except BaseException:
        if supervisor.poll() is None:
            supervisor.terminate()
        raise


def running(run):
    state = status(run)
    if state["status"] != "running" or not all(state["live_processes"].get(k) for k in (
            "supervisor", "xvfb", "launcher")):
        raise HarnessError("session does not have a live running display and launcher")
    return state


def actions(run):
    path = run / "actions.jsonl"
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_bytes().splitlines()]


def append_action(run, record):
    with (run / "actions.jsonl").open("ab") as file:
        file.write((json.dumps(record, sort_keys=True) + "\n").encode())
        file.flush()
        os.fsync(file.fileno())


INPUT_ERRORS = (HarnessError, OSError, subprocess.SubprocessError, KeyboardInterrupt)


@contextlib.contextmanager
def input_attempt(run, state, window, action, args):
    events = actions(run)
    intent = {"event": "intent", "sequence": len(events) + 1, "at": now(), "window": window,
              "action": action, "arguments": args, "input_harness": identity(Path(__file__).resolve())}
    append_action(run, intent)
    outcome = {"event": "outcome", "sequence": intent["sequence"] + 1,
               "intent_sequence": intent["sequence"]}
    try:
        xdo(run, state, "windowfocus", "--sync", window["id"])
        yield outcome
    except INPUT_ERRORS as error:
        append_action(run, {**outcome, "at": now(), "result": "failed_or_partial",
                            "error": str(error) or type(error).__name__})
        raise
    outcome.update(at=now(), result="dispatched")
    append_action(run, outcome)


def dispatch(run, state, window, action, args):
    with input_attempt(run, state, window, action, args) as outcome:
        xdo(run, state, *args)
    return outcome


def gesture_hold(value):
    duration = float(value)
    if not math.isfinite(duration) or not 0 <= duration <= 2:
        raise argparse.ArgumentTypeError("expected a finite hold duration between 0 and 2 seconds")
    return duration


def gesture_post_release_hold(value):
    duration = float(value)
    if not math.isfinite(duration) or not 0 <= duration <= 0.5:
        raise argparse.ArgumentTypeError("expected a finite post-release hold between 0 and 0.5 seconds")
    return duration


def gesture_plan(window, x, y, key, button, points, hold, post_release_hold=0.0):
    if len(points) > MAX_GESTURE_POINTS:
        raise HarnessError(f"gesture accepts at most {MAX_GESTURE_POINTS} drag points")
    geom = window["geometry"]

    def move(x, y):
        if not (0 <= x < geom["width"] and 0 <= y < geom["height"]):
            raise HarnessError("gesture position outside selected window")
        return ["mousemove", "--window", str(window["id"]), str(x), str(y)]

    stroke = ["mousedown", str(button)]
    if hold:
        stroke.extend(["sleep", str(hold)])
    for point in points:
        stroke.extend(move(*point))
    plan = [move(x, y), ["keydown", key], stroke, ["mouseup", str(button)]]
    if post_release_hold:
        plan.append(["sleep", str(gesture_post_release_hold(post_release_hold))])
    return [*plan, ["keyup", key]]


@contextlib.contextmanager
def gesture_signals():
    """Defer trappable termination through bounded XTEST calls and releases."""
    received = []
    previous = {}

    def defer(signum, _frame):
        if not received:
            received.append(signal.Signals(signum).name)

    try:
        for signum in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
            previous[signum] = signal.signal(signum, defer)
        yield received
    finally:
        for signum, handler in previous.items():
            signal.signal(signum, handler)


def dispatch_gesture(run, state, window, plan):
    move, press_key, stroke, release_button, *dwell, release_key = plan
    post_hold = gesture_post_release_hold(dwell[0][1]) if dwell else 0.0
    with gesture_signals() as received, input_attempt(run, state, window, "gesture", plan) as outcome:
        key_attempted = button_attempted = stroke_ok = False
        outcome["releases"] = []

        def check_signal():
            if received:
                outcome["interrupted_by"] = received[0]
                raise HarnessError(f"gesture interrupted by {received[0]}")

        try:
            check_signal()
            xdo(run, state, *move)
            check_signal()
            # Mark before dispatch: even a timed-out client may already have
            # delivered its down event to the server.
            key_attempted = True
            xdo(run, state, *press_key)
            check_signal()
            button_attempted = True
            xdo(run, state, *stroke)
            check_signal()
            stroke_ok = True
        except INPUT_ERRORS as error:
            outcome["stroke_error"] = str(error) or type(error).__name__
            raise
        finally:
            def release_one(argv):
                record = {"arguments": argv}
                try:
                    xdo(run, state, *argv)
                except INPUT_ERRORS as error:
                    record.update(result="failed_or_partial", error=str(error) or type(error).__name__)
                else:
                    record["result"] = "dispatched"
                outcome["releases"].append(record)
                return record["result"] == "dispatched"

            # Independent clients: a failed mouseup cannot skip keyup. Retry
            # unconfirmed releases only after both first attempts were made.
            retry = []
            try:
                if button_attempted:
                    if not release_one(release_button):
                        retry.append(release_button)
                    elif post_hold and stroke_ok and not received:
                        # Some guests sample the live modifier after button up.
                        # Never delay emergency releases or retry the dwell.
                        time.sleep(post_hold)
            finally:
                if key_attempted and not release_one(release_key):
                    retry.append(release_key)
                unconfirmed = [argv[0] for argv in retry if not release_one(argv)]
                if received:
                    outcome["interrupted_by"] = received[0]
                if unconfirmed:
                    raise HarnessError(f"gesture release unconfirmed ({', '.join(unconfirmed)}); stop this session")
                if retry:
                    raise HarnessError("gesture release initially failed; retry dispatched")
        check_signal()
    return outcome


def capture(run, state, window, label):
    output = private_dir(run / "captures", create=True)
    previous = (int(match[1]) for entry in output.iterdir()
                if (match := re.fullmatch(r"([0-9]{4,})-[a-zA-Z0-9_-]+\.(?:png|json)", entry.name)))
    number = max(previous, default=0) + 1
    path = output / f"{number:04d}-{label}.png"
    if path.exists() or path.with_suffix(".json").exists():
        raise HarnessError("capture identifier collision; existing evidence preserved")
    # X pixels are untrusted input; invoke no delegated formats or guest paths.
    before = now()
    png = command([tool(state, "magick"), "import", "-window", str(window["id"]), "png:-"],
                  run=run, state=state).stdout
    if len(png) < 33 or not png.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"):
        raise HarnessError("capture is not a PNG with an IHDR")
    width, height = struct.unpack(">II", png[16:24])
    if not (0 < width <= 1280 and 0 < height <= 960) or (
            width, height) != (window["geometry"]["width"], window["geometry"]["height"]):
        raise HarnessError("capture dimensions changed from selected window geometry")
    pixels = command([tool(state, "magick"), "png:-", "-alpha", "off", "-depth", "8", "rgb:-"],
                     data=png, run=run).stdout
    if len(pixels) != width * height * 3:
        raise HarnessError("invalid RGB pixel count")
    evidence = {"schema": SCHEMA, "session": state["session"], "generation": state["generation"],
                "capture_started_at": before, "captured_at": now(), "window": window,
                "png": path.name, "png_bytes": len(png), "width": width, "height": height,
                "png_sha256": hashlib.sha256(png).hexdigest(), "pixel_sha256": hashlib.sha256(pixels).hexdigest(),
                "pixel_encoding": "RGB8, row-major, no alpha", "actions": actions(run),
                "provenance": state["provenance"], "xvfb_policy": state["xvfb_policy"],
                "sysout": state["sysout"], "sysout_evidence": state["sysout_evidence"],
                "capture_harness": identity(Path(__file__).resolve()), "launch_plan": state.get("launch_plan"),
                "termination_evidence": "Join run.json in this generation after shutdown."}
    if "memory_mib" in state:
        evidence.update(memory_mib=state["memory_mib"], memory_evidence=state["memory_evidence"])
    if state.get("launcher_preflight") is not None:
        evidence["launcher_preflight"] = state["launcher_preflight"]
    # Each artifact is installed atomically. Preserve either artifact if an
    # interrupted pair leaves only one present, and allocate past it next time.
    write_atomic(path, png)
    write_json(path.with_suffix(".json"), evidence)
    return {**evidence, "local_path": str(path)}


def finished(state):
    return state["status"] in {"stopped", "failed"} and not any(state["live_processes"].values())


def wait_run(run, timeout):
    deadline = time.monotonic() + timeout
    while True:
        state = status(run)
        if finished(state):
            return state
        if state.get("observed_status") == "supervisor_missing":
            # The final atomic write can race with a status read taken just
            # before supervisor exit; reread before reporting an orphan.
            state = status(run)
            if finished(state):
                return state
            if state.get("observed_status") == "supervisor_missing":
                raise HarnessError("supervisor missing before final teardown was recorded")
        if time.monotonic() >= deadline:
            raise HarnessError("supervisor did not record complete teardown before timeout")
        time.sleep(0.1)


def stop_run(run):
    state = status(run)
    if finished(state):
        return state
    if not signal_exact(state.get("processes", {}).get("supervisor"), signal.SIGTERM):
        state = status(run)
        if finished(state):
            return state
        raise HarnessError("no matching supervisor to stop; inspect session evidence")
    return wait_run(run, 20)


def parser():
    p = argparse.ArgumentParser(description=__doc__)
    commands = p.add_subparsers(dest="cmd", required=True)
    commands.add_parser("doctor", help="check offline prerequisites for all packaged profiles")
    for name in ("start", "status", "key", "type", "mouse", "gesture", "screenshot", "stop", "wait"):
        sub = commands.add_parser(name)
        sub.add_argument("session", type=slug)
        if name == "start":
            sub.add_argument("--sysout", choices=release.SYSOUTS, default=DEFAULT_SYSOUT,
                             help="fresh packaged boot profile (default: %(default)s)")
            sub.add_argument("--memory-mib", choices=("256",), help="request 256 MiB for a fresh full sysout only")
            sub.add_argument("--timeout", type=seconds, default=35, help="seconds to wait for window after launch")
        elif name == "wait":
            sub.add_argument("--timeout", type=seconds, default=20, help="seconds to wait for final state without signaling")
        elif name == "key":
            sub.add_argument("keys", nargs="+")
        elif name == "type":
            sub.add_argument("text")
        elif name == "mouse":
            sub.add_argument("x", type=int)
            sub.add_argument("y", type=int)
            sub.add_argument("--button", type=int, choices=range(1, 6))
            sub.add_argument("--phase", choices=("click", "down", "up"), default="click")
        elif name == "gesture":
            sub.description = ("Hold one key for a bounded mouse stroke. Begin with the key and button released. "
                               "INT/TERM/HUP defer exit until release attempts finish. SIGKILL cannot be caught; "
                               "stop the session if an intent has no outcome or a release is unconfirmed.")
            sub.add_argument("x", type=int)
            sub.add_argument("y", type=int)
            sub.add_argument("--key", choices=GESTURE_KEYS, required=True)
            sub.add_argument("--button", type=int, choices=range(1, 6), required=True)
            sub.add_argument("--point", type=int, nargs=2, metavar=("X", "Y"), action="append", default=[],
                             help=f"add a drag point (up to {MAX_GESTURE_POINTS}; repeat in order)")
            sub.add_argument("--hold", type=gesture_hold, default=0.0, metavar="SECONDS",
                             help="dwell after button down before dragging or releasing (0 to 2 seconds)")
            sub.add_argument("--post-release-hold", type=gesture_post_release_hold, default=0.0, metavar="SECONDS",
                             help="keep the key down after successful button up (0 to 0.5 seconds; default 0)")
        elif name == "screenshot":
            sub.add_argument("label", type=slug)
    return p


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    try:
        if len(argv) == 2 and argv[0] == "_supervise":
            run = Path(argv[1])
            if run.parent.parent != STATE_ROOT or not re.fullmatch(r"[0-9]{6}-[0-9a-f]{12}", run.name):
                raise HarnessError("invalid internal supervisor generation path")
            return supervise(private_dir(run, create=False))
        args = parser().parse_args(argv)
        if args.cmd == "doctor":
            print(json.dumps(doctor(), indent=2, sort_keys=True))
            return 0
        if args.cmd == "wait":
            # Pin the current generation under lock, then allow input or stop
            # from other callers while this command passively waits for exit.
            with session_lock(args.session) as session:
                run = current_run(session)
            result = wait_run(run, args.timeout)
            print(json.dumps(result, indent=2, sort_keys=True))
            return int(result["status"] == "failed")
        if args.cmd == "start":
            memory_mib = int(args.memory_mib) if args.memory_mib is not None else None
            validate_memory_profile(args.sysout, memory_mib)
        with session_lock(args.session, create=args.cmd == "start") as session:
            if args.cmd == "start":
                result = start(session, args.timeout, args.sysout, memory_mib=memory_mib)
            else:
                run = current_run(session)
                if args.cmd == "status":
                    result = status(run)
                elif args.cmd == "stop":
                    result = stop_run(run)
                else:
                    state = running(run)
                    # Keep the original Maiko top-level selection even if later
                    # activity creates additional windows. Never fall back to root.
                    window = window_details(run, state, state["window"]["id"])
                    if args.cmd == "screenshot":
                        result = capture(run, state, window, args.label)
                    elif args.cmd == "type":
                        if not 0 < len(args.text) <= 256 or not all(" " <= c <= "~" for c in args.text):
                            raise HarnessError("type accepts 1–256 printable ASCII characters; use key for Return")
                        result = dispatch(run, state, window, "type", ["type", "--clearmodifiers", "--", args.text])
                    elif args.cmd == "key":
                        if len(args.keys) > 32 or any(not re.fullmatch(r"[a-zA-Z0-9_]+(?:\+[a-zA-Z0-9_]+)*", k)
                                                     for k in args.keys):
                            raise HarnessError("key accepts up to 32 X keysyms or modifier+keysym chords")
                        result = dispatch(run, state, window, "key", ["key", "--clearmodifiers", *args.keys])
                    elif args.cmd == "gesture":
                        plan = gesture_plan(window, args.x, args.y, args.key, args.button, args.point, args.hold,
                                            args.post_release_hold)
                        result = dispatch_gesture(run, state, window, plan)
                    else:
                        geom = window["geometry"]
                        if not (0 <= args.x < geom["width"] and 0 <= args.y < geom["height"]):
                            raise HarnessError("mouse position outside selected window")
                        xargs = ["mousemove", "--window", str(window["id"]), str(args.x), str(args.y)]
                        if args.phase != "click" and not args.button:
                            raise HarnessError("mouse down/up requires --button")
                        if args.button:
                            xargs.extend([{"click": "click", "down": "mousedown", "up": "mouseup"}[args.phase],
                                          str(args.button)])
                        result = dispatch(run, state, window, "mouse", xargs)
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    except (HarnessError, OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"medley computer use: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
