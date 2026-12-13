# Medley / Maiko (Linux x86-64)

This exhibit runs the pinned upstream Medley release (`medley-261130-635f9f8f_260319-9259716e`,
Maiko `9259716e`) inside rootless [Bubblewrap](https://github.com/containers/bubblewrap).
Check [Host requirements and limitations](#host-requirements-and-limitations) first
(x86-64 Linux with unprivileged user namespaces, Bubblewrap `--ro-bind-data`, and
Python 3.11+). Choose one of two display paths:

- **Interactive desktop (`containers/medley/desktop.py`):** creates its own private,
  authenticated nested `Xephyr` server and opens one window on your desktop.
- **Headless automation (`scripts/medley-computer-use.py` or `containers/medley/run.py`):**
  the museum harness creates its own private, authenticated `Xvfb`; calling `run.py`
  directly connects to a dedicated local X server supplied by the caller.

`desktop.py` and `scripts/medley-computer-use.py` create and isolate their own private
X server and never bind the host desktop's X socket into the container; with `run.py`,
supplying a dedicated, non-shared X server is the caller's responsibility. There is no
unsandboxed fallback if namespace setup fails. Run all commands below from the museum
repository root.

For historical context, guided exercises, and recorded runtime evidence, see
[Interlisp and Medley](../../docs/medley/index.md),
[A first session in Medley Interlisp](../../docs/tour/medley/guided-session.md), and
[Booting and probing Medley in private Xvfb](../../docs/medley/runtime.md).

## 1. Fetch and verify the release

```sh
python3 containers/medley/fetch.py
# Or verify and import a local copy, if the cache does not already have the archive:
python3 containers/medley/fetch.py --archive /path/to/medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz
```

The selected [release](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e)
is `medley-261130-635f9f8f_260319-9259716e`, with Maiko `9259716e`. The
[full Linux x86-64 asset](https://api.github.com/repos/Interlisp/medley/releases/assets/821612459)
is 183,306,570 bytes with pinned SHA-256
`c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`.

`fetch.py` stages downloads and imports under the ignored `build/research/medley-dist/`
directory. It checks the archive's exact byte size and SHA-256 before renaming the
archive into the cache, so a failed download or import check does not publish an
archive or start extraction. Once a verified archive is in place, `fetch.py` stages
extraction separately with Python's `tarfile` `data` filter and verifies the pinned
SHA-256 digests of Maiko (`ldex`), the three shipped sysouts (`full`, `apps`, `lisp`),
and both greet files before publishing the extracted tree. A failed extraction or
component check does not publish an extracted tree, though the already-verified archive
remains cached; preexisting cached files are not removed on failure. Do not edit the
extracted tree; if a cached archive or extracted tree is damaged, remove it and rerun
`fetch.py`. See the [release inventory](../../docs/medley/release-inventory.md) for the
full artifact list.

## 2. First boot in an interactive window

`desktop.py` requires a working outer X11 or Xwayland display (`DISPLAY` set). It starts
a dedicated, authenticated `Xephyr` server (auto-selecting a free local display in
`:91`–`:160`, or pass `--display :N`) and opens one host window titled
**Medley (isolated)**. The guest connects only to that nested X server.

```sh
python3 containers/medley/desktop.py --state-dir build/research/medley-dist/desktop-state
```

Useful options:

- `--geometry WIDTHxHEIGHT`: sets the Medley drawing area (default `1200x800`; each
  dimension must be between `100` and `9999`). Maiko adds its own borders and controls,
  so `desktop.py` sizes the nested Xephyr screen 24 pixels larger in each dimension.
- `--sysout full|apps|lisp`: chooses one of the three pinned shipped sysouts (default
  `full`; `apps` loads `APPS-INIT.LCOM`, while `full` and `lisp` load
  `MEDLEYDIR-INIT.LCOM`).

The launcher creates `--state-dir` with mode `0700` if absent and rejects state
directories that are not owner-only, overlap the release tree, or contain the
Xauthority file. If a `lisp.virtualmem` already exists in `--state-dir`, a fresh launch
refuses to start rather than risk overwriting that save. Use a new state directory to
start over without touching an existing save, and use a separate state directory for
each concurrent launch.

## 3. Safe logout and resume

To save your Lisp environment and exit cleanly, evaluate this form in Medley's
**Exec (XCL)** window (the closing parenthesis submits the form in the initial Exec):

```lisp
(IL:LOGOUT)
```

Medley writes its virtual-memory image to `lisp.virtualmem` inside your `--state-dir`
(mounted as `/state` in the guest) and exits with status 0.

Closing the outer Xephyr window, pressing Ctrl+C, or sending a termination signal to
the launcher is **not** a guest save. `desktop.py` signals the outer launcher PID,
Bubblewrap tears down the guest via `--die-with-parent`, and any unsaved in-memory
Lisp state is discarded.

To boot the saved image later, point `--state-dir` at the same directory and pass
`--resume` explicitly:

```sh
python3 containers/medley/desktop.py --state-dir build/research/medley-dist/desktop-state --resume
```

`--resume` boots the regular file `lisp.virtualmem` in that directory (symlinks are
rejected) instead of a base sysout. It cannot be combined with `--sysout apps` or
`--sysout lisp`. `lisp.virtualmem` is a guest virtual-memory image written by Medley,
not a host process checkpoint.

## 4. Private displays and headless automation

### Museum computer-use harness

The museum harness creates its own private authenticated `Xvfb` (`1280x960x24`,
`-nolisten tcp -noreset -extension MIT-SHM`), cookie, and fresh per-generation state
directory under ignored `build/medley-computer-use/`. It does not fall back to the host
display and never silently restores another session's sysout.

Before starting a session, run `doctor` to verify local prerequisites offline (x86-64
Linux, `ldd` and the harness tools on `PATH`, and pinned SHA-256 digests for the release
archive, Maiko `ldex`, all three packaged sysouts, and both greet files):

```sh
python3 scripts/medley-computer-use.py doctor
python3 scripts/medley-computer-use.py start demo --sysout full
python3 scripts/medley-computer-use.py screenshot demo boot
python3 scripts/medley-computer-use.py stop demo
```

Key operational options and boundaries:

- **`doctor` is offline-only:** It starts no processes, opens no display or network
  connection, and does not create a sandbox or boot Medley (it works with `DISPLAY` and
  `XAUTHORITY` unset). Display creation, Bubblewrap namespaces, shared-library resolution
  against `ldex`, and Lisp boot are proved only by running a session.
- **Packaged boot profiles (`start SESSION [--sysout full|apps|lisp] [--memory-mib 256] [--timeout SECONDS]`):**
  Defaults to `full` (`apps` pairs with `APPS-INIT.LCOM`; `full` and `lisp` pair with
  `MEDLEYDIR-INIT.LCOM`). Every `start` boots fresh in a new generation with no
  `--resume` option, requires the launcher's pre-exec `launch_plan` to match the
  selected profile (`sysout_evidence: "verified-launch-plan"`), and allows concurrent
  runs under distinct session names. Optional `--memory-mib 256` is accepted **only**
  for a fresh `full` sysout (rejected for `apps`, `lisp`, other values, or switching
  memory profiles under an existing `SESSION` name—use a new session name), appends
  `-m 256` to Maiko's `argv`, and records `memory_mib: 256` +
  `memory_evidence: "verified-launch-plan"` in `run.json` and capture sidecars
  (omitting it leaves `argv` and record keys unchanged; `desktop.py` does not expose
  `--memory-mib`). `start` waits for a unique, visible, stable `Medley` X window—not
  proof that Lisp initialization or the Exec prompt has finished.
- **Passive exit wait (`wait SESSION [--timeout SECONDS]`):** Waits up to `SECONDS`
  (default `20`, range `(0, 180]`) for the current generation to record a final
  `stopped` or `failed` state with no live tracked processes, without sending any
  signal. After pinning the current generation, `wait` releases the session lock so
  another command (such as sending `(IL:LOGOUT)` or `stop`) can run concurrently. It
  exits `0` on `stopped` and `1` on `failed`, timeout, or a missing supervisor.
- **Host `stop` versus guest logout:** After a natural `(IL:LOGOUT)` completes, `stop`
  is idempotent and returns the same final state without signaling. Calling `stop` on a
  live launcher terminates the outer Bubblewrap launcher from the host (`SIGTERM`, then
  `SIGKILL` after grace); it is not a Lisp logout or save.

See [Booting and probing Medley in private Xvfb](../../docs/medley/runtime.md) for the
full command reference (`status`, `mouse`, `type`, `key`), legacy `sysout_evidence`
interpretation, and recorded multi-profile provenance.

### Continuous guided-tour replay (`scripts/medley-tour.py`)

To replay Stops 1–7 and the `(IL:LOGOUT)` save-and-exit half of Stop 8 from
[A first session in Medley Interlisp](../../docs/tour/medley/guided-session.md#continuous-single-generation-replay-scriptsmedley-tourpy)
in one fresh `full.sysout` generation using only private harness input and synthetic
fixtures:

```sh
python3 scripts/medley-tour.py [med-tour-<unused>]
```

The driver rejects existing session names (including stopped ones), checks the pinned
`full` launch plan and `1222×822` client geometry, verifies narrow RGB8 visual
checkpoints, prints ordered JSON provenance to stdout, and stops cleanly on any
mismatch. Because `scripts/medley-computer-use.py start` has no `--resume` option, the
replay verifies an unchanged base `full.sysout` and a written private `lisp.virtualmem`
without exercising `--resume` (which remains a separate `desktop.py --resume` or
`run.py --resume` boot). For an `apps.sysout` follow-on walkthrough, see
[Reopening a saved Medley NoteFile in a fresh process](../../docs/medley/notecards-reopen.md).

### Custom headless harness with `run.py`

To drive `run.py` directly, start a dedicated, authenticated local `Xvfb` with
`-nolisten tcp -extension MIT-SHM`, then run:

```sh
python3 containers/medley/run.py --display :91 --xauthority "$cookie" --state-dir "$state"
```

Requirements enforced by `run.py`:

- `--display` must be a local `:NUMBER` (no host prefix or screen suffix).
- `--xauthority` must point to a nonempty, owner-only (`0600`, at most 64 KiB) regular
  file containing a single `MIT-MAGIC-COOKIE-1` record (16-byte cookie, Local or
  FamilyWild) for that display number. Keep the cookie **outside** `--state-dir`.
- `--state-dir` must be an owner-only (`0700`) directory (created if absent) that does
  not overlap the release tree or contain the Xauthority file. Do not place private
  host files inside the guest's state directory.
- Before launching, `run.py` checks that `/tmp/.X11-unix/X<N>` is a Unix socket and runs
  `xdpyinfo` to verify that the X server requires authentication and does not advertise
  `MIT-SHM`. Those checks do not prove the server is private: supplying a dedicated X
  server is the caller's responsibility, because a shared X server is not a security
  boundary between its clients.
- Optional `--memory-mib 256` accepts only literal `256` on a fresh `--sysout full`
  launch (rejected with `--resume`, `--sysout apps`, `--sysout lisp`, or other values
  before touching X or `--state-dir`). When given, `run.py` appends `-m 256` to Maiko's
  `argv` and adds `"memory_mib": 256` to `--print-plan` / `--plan-fd` JSON; omitting it
  leaves `argv` and the launch plan unchanged. (`desktop.py` does not expose
  `--memory-mib`.)

`run.py` re-verifies the pinned SHA-256 digests of Maiko, the selected base sysout, and
the greet file on every launch, then stays in the foreground and `exec`s `bwrap`. When
no controlling terminal is attached, it preserves the caller's process group for a
harness; when a terminal is present, it passes `--new-session` so Maiko cannot access
the host's controlling tty.

To inspect or record launch provenance:

- Append `--print-plan` to verify inputs and print the launch record as JSON (release
  and archive digests, launcher/`fetch.py`/`bwrap`/Maiko/greet-file/source-sysout
  SHA-256 hashes, resolved library identities, and planned command) without starting
  the guest.
- A supervisor can instead pass `--plan-fd N` with an inherited writable file
  descriptor `N >= 3` (for example, via Python `Popen(pass_fds=(N,))`) to receive that
  same JSON record from the actual launch immediately before `exec`. The launcher
  closes `N` before starting Bubblewrap.

This record is pre-exec launch provenance, not a syscall trace of guest execution. Its
archive digest identifies the expected release; `fetch.py` verifies the archive bytes
on disk. Keep plans and raw captures local.

## Container isolation

`run.py` runs Bubblewrap with separate user, mount, PID, IPC, network (`--unshare-net`),
and UTS/hostname (`medley`) namespaces, `--cap-drop ALL`, `--die-with-parent`, and
`--clearenv`.

Inside the container, Medley sees only:

- the read-only release tree at `/opt/medley-release`;
- the exact read-only dynamic loader and resolved shared libraries under `/runtime`;
- the single selected X11 Unix socket over a fresh `/tmp` tmpfs and the cookie
  normalized to `FamilyWild` via `--ro-bind-data` at `/run/Xauthority` (mode `0600`);
- container `/proc` and `/dev`;
- the single writable state directory at `/state` (`HOME`, `LOGINDIR`, working
  directory, and `LDEDESTSYSOUT=/state/lisp.virtualmem`).

It does not see the host home directory, `/usr`, `/nix/store`, or host network routes,
and `desktop.py` and `scripts/medley-computer-use.py` never expose the host desktop X
socket.

## Host requirements and limitations

- **Platform and sandbox:** x86-64 Linux with unprivileged user namespaces and
  Bubblewrap's `--ro-bind-data` option. Use your distribution's supported unprivileged
  Bubblewrap configuration; running the launcher as root is not a workaround. There is
  no unsandboxed fallback and no guest networking.
- **Core tools and libraries:** Python 3.11+ with the `tarfile` `data` extraction
  filter, `curl`, glibc and `ldd`, `libX11` (`libX11.so.6`), `libbsd` (`libbsd.so.0`),
  and `xdpyinfo`.
- **Display and harness tools:** add `Xephyr` and an outer X11/Xwayland `DISPLAY` for
  `desktop.py`; add `Xvfb`, `xdotool`, ImageMagick 7 (`magick`), and Linux `/proc` and
  pidfds (with `Xvfb`, `xdpyinfo`, `xdotool`, `magick`, and `bwrap` on `PATH`) for
  `scripts/medley-computer-use.py`.

On Debian-family distributions, the corresponding launcher, desktop, and core harness
package names are `python3 curl bubblewrap libc-bin libx11-6 libbsd0 x11-utils
xserver-xephyr xvfb xdotool` (install ImageMagick 7 separately on releases whose
`imagemagick` package is still version 6; live runs below were exercised on NixOS, not
Debian).

On NixOS, this shell supplies both graphical and harness dependencies (versions follow
your `nixpkgs` registry; missing packages may need fetching or building):

```sh
nix shell nixpkgs#{python3,curl,bubblewrap,glibc.bin,libx11,libbsd,xdpyinfo,xset,xorg-server,xdotool,imagemagick} --command bash
```

**Shared library resolution:** `run.py` runs `ldd` on the verified Maiko executable
(ignoring ambient `LD_PRELOAD`, `LD_AUDIT`, `LD_LIBRARY_PATH`, and
`NIX_LD_LIBRARY_PATH`). On NixOS, if standard resolution leaves missing libraries and
`MEDLEY_LIBRARY_PATH` is unset, it looks for `libX11.so.6` in `xset`'s closure and an
installed `libbsd` in `/nix/store`. For another nonstandard glibc installation, set
`MEDLEY_LIBRARY_PATH` to the colon-separated library directories you want `ldd` to
search. The dynamic loader and resolved libraries are individually mounted read-only;
neither `/usr` nor `/nix/store` is mounted into the container. Resolved library
identities can differ between hosts.

## Verification and experimental evidence

Run the unit tests from the repository root:

```sh
python3 -m unittest discover -s tests -p 'test_medley_launcher.py' -v
python3 -m unittest discover -s tests -p 'test_medley_computer_use.py' -v
python3 -m unittest discover -s tests -p 'test_medley_tour.py' -v
python3 -m unittest discover -s tests -p 'test_medley_browser_inputs.py' -v
```

These tests use synthetic inputs by default and do not require the release archive or an
X server: `test_medley_launcher.py` (`13` tests) and `test_medley_computer_use.py`
(`35` tests) cover launcher and harness contracts including the optional fresh-`full`
`--memory-mib 256` opt-in; in `test_medley_tour.py`, `6` offline tests run by default
and `1` opt-in live replay test skips unless `MEDLEY_TOUR_LIVE_SESSION` is set to an
unused `med-tour-*` name; and in `test_medley_browser_inputs.py`, `7` synthetic offline
tests run by default and `1` opt-in real-archive metadata test skips unless
`MEDLEY_BROWSER_INPUTS_ARCHIVE` points to the local pinned tarball (an inert
input-identity preflight only—see
[Medley in the browser](../../docs/medley/browser-feasibility.md#inert-full-profile-input-identity-preflight),
distinct from native container execution).

Live runs of the pinned release were also exercised on NixOS with Bubblewrap 0.12.0 and
private `Xvfb`:

- Maiko opened a `1222×822` top-level X window for a `1200×800` drawing area.
- `Xephyr` (`desktop.py`) was tested with a second private `Xvfb` acting as the outer
  display.
- For persistence, `(IL:LOGOUT)` saved a VM image (`lisp.virtualmem`) and exited with
  status 0. A subsequent launch with `--resume` on a new authenticated `Xvfb` evaluated
  a new expression using a Lisp value set in the first run. Proof of that second
  evaluation is separate from seeing the saved file on disk or reading the old Exec
  transcript.
- In a separate matched fresh `full.sysout` pair (default vs. `--memory-mib 256`), both
  arms verified their launch plans (`memory_mib=256` and `-m 256` only in the explicit
  arm), evaluated the same `Exec (XCL)` form to `42` with matching private marker bytes,
  and exited cleanly after `(IL:LOGOUT)`—establishing the configured launch argument and
  responding GUI without measuring VM capacity or exercising `--resume` (reproducible
  opt-in via `RUN_MEDLEY_MEMORY_PROFILE=1 python3 -m unittest discover -v -s tests -p
  test_medley_memory_profile.py`, `1` test skipped by default; see
  [optional 256 MiB fresh full opt-in](../../docs/medley/runtime.md#optional-256-mib-fresh-full-opt-in)).
