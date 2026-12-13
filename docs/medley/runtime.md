---
type: Preservation Note
title: Booting and probing Medley in private Xvfb
description: Pinned Linux Medley boots across packaged sysouts in private Xvfb, XCL arithmetic, guest logout, host-stop behavior, doctor/wait/gesture commands, optional 256 MiB fresh full opt-in, and legacy evidence boundaries.
tags: [medley, maiko, runtime, preservation]
timestamp: 2026-12-13T08:40:00Z
---

# Booting and probing Medley in private Xvfb

The full Linux x86-64 Medley release booted from the packaged `full.sysout` in an
isolated Xvfb session driven by
[`scripts/medley-computer-use.py`](../../scripts/medley-computer-use.py). Its
initial **Exec (XCL)** evaluated `(+ 19 23)` to `42` as soon as the closing
parenthesis arrived, without a separate Return. In the same session, typing
`(IL:LOGOUT)` exited the outer Bubblewrap launcher with status `0` and produced a
private `lisp.virtualmem`. In a separate run, host-side `stop` terminated the
launcher with `SIGTERM` and produced no private sysout. **A host stop is not a
Lisp logout or save.**

This page explains how the headless harness works—including offline `doctor`
checks, fresh packaged `--sysout` profile selection (`full`, `apps`, `lisp`),
passive `wait`, and bounded key-modified `gesture` strokes with release
recovery—how host termination differs from guest-initiated logout, what the
established witness runs, concurrent three-profile probes, and gesture
signal-recovery checks actually prove (and do not prove), and how to interpret
current schema 2 session records alongside older schema 1 and pre-selection
experiments.

## Target profile and prerequisites

All observations on this page target one pinned distribution:
[Medley release `medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e),
paired with Maiko `9259716e` and its three packaged sysouts (`full.sysout` by
default, plus `apps.sysout` and `lisp.sysout`). Prepare the ignored release
archive and extracted tree first by following the
[launcher guide](../../containers/medley/README.md).

In addition to the runtime libraries and `ldd` required by
[`containers/medley/run.py`](../../containers/medley/run.py), the computer-use
harness requires:

- Python 3.11 or newer;
- Linux `/proc` and pidfds;
- `Xvfb`, `xdpyinfo`, `xdotool`, ImageMagick 7 (`magick`), and Bubblewrap
  (`bwrap`) on `PATH`.

The harness starts its own private Xvfb server and does not connect to or depend
on the host's active desktop display. To check local prerequisites before
launching a session, run:

```sh
python3 scripts/medley-computer-use.py doctor
```

`doctor` verifies x86-64 Linux, `ldd` and the five harness tools on `PATH`, and
the pinned SHA-256 digests of the release archive, Maiko `ldex`, all three
packaged sysouts, and both greet files (`MEDLEYDIR-INIT.LCOM` and
`APPS-INIT.LCOM`). It is strictly offline—it starts no processes, opens no
display or network connection, creates no session, and runs even with `DISPLAY`
and `XAUTHORITY` unset. Passing `doctor` does **not** prove that `Xvfb`,
Bubblewrap namespaces, Maiko's `ldd` library closure, or Lisp boot will succeed;
those are established only by running a session.

## How the harness workflow works

A session is identified by a short name (1–48 ASCII letters, digits, underscores,
or hyphens, starting with a letter or digit). Each successful `start` creates a
new generation directory (`000001-<12-hex>`, incrementing on subsequent runs)
and always boots fresh from the selected pinned packaged sysout (`full` by
default, or `--sysout apps` / `--sysout lisp`)—there is no `--resume` flag, and
it never silently restores a sysout left behind by an earlier run or another
session. `start` refuses to replace a session that still has live processes; use
distinct session names when running experiments—including different packaged
profiles—in parallel.

### Worked example: boot, evaluate, and log out

Run from the repository root with a fresh session name:

```sh
python3 scripts/medley-computer-use.py start medley-logout
python3 scripts/medley-computer-use.py screenshot medley-logout boot
python3 scripts/medley-computer-use.py mouse medley-logout 210 304 --button 1
python3 scripts/medley-computer-use.py type medley-logout '(+ 19 23)'
python3 scripts/medley-computer-use.py screenshot medley-logout arithmetic
python3 scripts/medley-computer-use.py type medley-logout '(IL:LOGOUT)'
python3 scripts/medley-computer-use.py status medley-logout
```

Two operational habits matter when driving Medley this way:

1. **Wait for visual readiness, not just `start`.** `start` returns once it
   observes a unique, visible, and stable top-level X window titled `Medley`.
   That is a display and launch milestone, not proof that Lisp initialization
   has finished. Take a `screenshot` and inspect it for the Exec prompt before
   sending input.
2. **Verify input visually, not by dispatch status.** Every subcommand prints
   structured JSON, and input commands record `"result": "dispatched"` when
   `xdotool` succeeds. An XTEST dispatch result is not proof that Medley
   accepted or acted on the input; take a follow-up capture to confirm what
   appeared on screen.

In the example above, `210 304` targets the Exec pane in coordinates relative to
the selected `Medley` X window under the observed default layout (for `--sysout
apps`, the right-side button panels shift the initial Exec pane lower; the
profile probe below clicked `210 449`). Right after sending `(IL:LOGOUT)`,
`status` may briefly still report a live launcher while the guest finishes
exiting and the supervisor completes teardown; use `wait medley-logout --timeout
15` (either afterward or started concurrently before sending `(IL:LOGOUT)`) to
wait passively for final teardown without sending a host signal.

### Command reference

`doctor` takes no session argument; all other subcommands of
[`scripts/medley-computer-use.py`](../../scripts/medley-computer-use.py) operate
on a named `SESSION`. Every subcommand prints JSON to stdout:

| Command | Purpose and verified constraints |
| --- | --- |
| `doctor` | Checks x86-64 Linux, `ldd` and harness tools on `PATH`, and pinned digests of the release archive, Maiko `ldex`, all three packaged sysouts (`full`, `apps`, `lisp`), and both greet files offline. Starts no processes and tests no display, sandbox, or boot. |
| `start SESSION [--sysout full\|apps\|lisp] [--memory-mib 256] [--timeout SECONDS]` | Launches private Xvfb and the Bubblewrap launcher in a fresh generation with the chosen packaged profile (default `full`; `apps` uses `APPS-INIT.LCOM`, while `full` and `lisp` use `MEDLEYDIR-INIT.LCOM`; no `--resume`). Optional `--memory-mib 256` accepts only literal `256` on a fresh `full` sysout (rejected for `apps`, `lisp`, other values, or switching memory profiles under an existing `SESSION` name—use a new session name), appends `-m 256` to Maiko's `argv`, verifies `"memory_mib": 256` in `launch_plan`, and records `memory_mib: 256` + `memory_evidence: "verified-launch-plan"` (omitting it leaves `argv` and records unchanged). `--timeout` sets the window-wait limit in `(0, 180]` seconds (default `35`). Fails closed if `SESSION` already has live processes or the launcher's pre-exec `launch_plan` does not match the selected profile. |
| `status SESSION` | Reports the current generation's `run.json` plus live process checks (`supervisor`, `xvfb`, `launcher`) and completion fields. Derives normalized `sysout` and `sysout_evidence` for older records without rewriting `run.json` on disk. |
| `screenshot SESSION LABEL` | Captures only the originally selected `Medley` top-level window (never falling back to the root window) into `captures/NNNN-<label>.png` with a paired `.json` sidecar (including `sysout` and `sysout_evidence`). `LABEL` uses the same 1–48 character slug rule as `SESSION`. |
| `mouse SESSION X Y [--button 1..5] [--phase click\|down\|up]` | Moves the pointer to `(X, Y)` inside the selected `Medley` window (`0 <= X < width`, `0 <= Y < height`). Without `--button`, moves without clicking. `--button` defaults to `--phase click`; `--phase down` and `--phase up` require `--button` and can bracket held-button gestures (for example `--button 3 --phase down` and `--button 3 --phase up`), with captures allowed in between. |
| `gesture SESSION X Y --key KEY --button 1..5 [--point X Y ...] [--hold SECONDS] [--post-release-hold SECONDS]` | Holds one allowlisted keysym (`Shift_L`, `Shift_R`, `Control_L`, `Control_R`, `Alt_L`, `Alt_R`, `Meta_L`, `Meta_R`, or `Insert`) across a single-button stroke inside the selected `Medley` window: moves to `(X, Y)`, presses `KEY`, presses `--button`, optionally dwells `--hold` in `[0, 2]` seconds and drags through up to 32 `--point X Y` waypoints in order, releases `--button`, optionally waits `--post-release-hold` in `[0, 0.5]` seconds (default `0`, leaving the five-step plan unchanged) after a successful stroke and first `mouseup`, and releases `KEY` in an independent call. No persistent `keydown` subcommand exists; all other harness commands remain unchanged. |
| `type SESSION TEXT` | Focuses the selected window and types 1–256 printable ASCII characters (`--clearmodifiers`). Use `key` for `Return` or other non-printable keys. |
| `key SESSION KEYS [KEYS ...]` | Focuses the selected window and sends 1–32 X keysyms or modifier chords (such as `Return` or `Control+a`) with `--clearmodifiers`. |
| `wait SESSION [--timeout SECONDS]` | Passively waits up to `SECONDS` in `(0, 180]` (default `20`) for the current generation to record a final `stopped` or `failed` state with no live tracked processes. Pins the current generation under the session lock, then releases the lock so concurrent input or `stop` commands can run. Never sends a signal; exits `0` on `stopped` and `1` on `failed`, timeout, or a missing supervisor. |
| `stop SESSION` | Signals the recorded supervisor for bounded host teardown and waits for recorded cleanup to finish. Idempotent (sends no signal) if the current generation has already reached a final state with no live tracked processes. |

### Bounded key-modified gestures (`gesture`), recovery, and limits

Use `gesture` when a probe needs one held key across a mouse press, dwell, or
drag without leaving a persistent key-down state in Xvfb:

```sh
python3 scripts/medley-computer-use.py gesture SESSION 1000 150 \
  --key Control_L --button 3 --hold 0.25 --point 1005 145 --point 1010 140
```

- **Validation and dispatch order:** Before logging or sending any XTEST event,
  `gesture` checks that `(X, Y)` and every `--point X Y` (at most 32 points)
  fall inside the selected `Medley` window (`0 <= X < width`,
  `0 <= Y < height`), `--key` is one of the nine allowlisted keysyms
  (`Shift_L`, `Shift_R`, `Control_L`, `Control_R`, `Alt_L`, `Alt_R`, `Meta_L`,
  `Meta_R`, `Insert`), `--button` is `1..5`, `--hold` is a finite duration in
  `[0, 2]` seconds (default `0.0`), and `--post-release-hold` is a finite
  duration in `[0, 0.5]` seconds (default `0.0`). Invalid arguments fail
  without writing to `actions.jsonl`. On a live session, the harness acquires
  the session lock, flushes the planned single-gesture intent to `actions.jsonl`
  (the unchanged five-step plan when `--post-release-hold` is `0`, or six steps
  with `["sleep", "<seconds>"]` inserted between `mouseup` and `keyup` when
  nonzero), focuses the selected window (`windowfocus --sync`), moves to
  `(X, Y)`, sends `keydown KEY`, runs one bounded `xdotool` stroke (`mousedown
  BUTTON`, optional `sleep HOLD`, and ordered `mousemove` waypoints), and
  finishes with independent `mouseup BUTTON` and `keyup KEY` calls—performing
  a bounded host-side `time.sleep(POST_RELEASE_HOLD)` between them **only**
  when `--post-release-hold` is nonzero, the stroke and first `mouseup`
  succeeded, and no trapped signal is pending (so guests that sample a live
  modifier slightly after button-up can observe `KEY` still held without adding
  any persistent `keydown` command). Each `xdotool` invocation has a 5-second
  timeout and treats any stderr diagnostic as a failure even if `xdotool` exits
  `0`.
- **Failure, signal deferral, and recovery:** Release tracking is armed
  *before* the corresponding `keydown` or `mousedown` runs, so even a
  timed-out client triggers cleanup. Because `mouseup` and `keyup` run as
  separate `xdotool` processes, a failed `mouseup` cannot skip `keyup`; after
  both first attempts complete, any unconfirmed release is retried once
  independently. `--post-release-hold` is **never** executed during emergency
  cleanup, stroke-failure handling, failed `mouseup` handling, or release
  retries, and is skipped immediately if a trapped signal is already pending
  before the dwell. If a release fails initially and succeeds on retry,
  `gesture` still exits `1` and marks the outcome `"failed_or_partial"`. While
  `gesture` is active, `SIGINT`, `SIGTERM`, and `SIGHUP` are caught temporarily
  to defer exit through the current bounded `xdotool` call or host dwell and
  the release attempts, restoring prior handlers afterward. If a trapped signal
  arrives during the host dwell, or the dwell raises `OSError`, `keyup` still
  runs in the cleanup `finally` block (with its independent retry if needed)
  and `gesture` exits `1` with `"result": "failed_or_partial"`. Deferral is
  **not** instantaneous mid-command cancellation: an already running dwell or
  drag `xdotool` call—or a bounded host `time.sleep`—can finish before the
  signal check runs, after which releases are dispatched and the command exits
  `1`.
- **When to stop the session:** `SIGKILL` cannot be caught, and external X
  server or client failures can also interrupt cleanup. If an `actions.jsonl`
  intent has no linked outcome, or an outcome reports an unconfirmed release
  (`gesture release unconfirmed (...); stop this session`), treat X and guest
  key/button state as unknown and run `stop SESSION` rather than continuing to
  collect evidence from that generation.
- **Structured action logs (`actions.jsonl`):** Every `gesture` writes one
  `"event": "intent"` (`"action": "gesture"`, `"arguments"` holding the planned
  five steps, or six steps including `["sleep", "<seconds>"]` between `mouseup`
  and `keyup` when `--post-release-hold` is nonzero, `"input_harness"` digest,
  and selected `"window"`) followed by one linked `"event": "outcome"`
  (`"intent_sequence"` pointing to the intent) with a `"releases"` array
  recording each `mouseup`/`keyup` attempt and its `"dispatched"` or
  `"failed_or_partial"` result (the optional host sleep is not a release entry).
  On stroke failure, a dwell `OSError`, or a trapped signal, `"result"` is
  `"failed_or_partial"`; `"stroke_error"` preserves stroke-stage errors
  alongside any per-release `"error"` fields, and trapped signals record
  `"interrupted_by"` (`SIGTERM`, `SIGHUP`, or `SIGINT`).
- **Actual limits:** Start with the chosen key and button already released. The
  harness does not read back X or guest keymap state and does not restore
  preexisting held state, prior pointer coordinates, or guest side effects.
  `gesture` supports one allowlisted physical keysym plus one mouse button—not
  multi-key chords or simultaneous mouse buttons. `Insert` is included only as a
  candidate for Medley's guest `Copy` key, not as an X modifier. Both `--hold`
  (bounded at `2` seconds) and `--post-release-hold` (bounded at `0.5` seconds)
  schedule host/XTEST timing only and do not guarantee guest polling intervals.
  As with `mouse`, `type`, and `key`, `"result": "dispatched"` confirms XTEST
  delivery only, not Maiko's modifier mapping, guest hook routing, or screen
  result; verify guest behavior visually with `screenshot`.

## Isolation boundary and X11 window layout

In the witness runs, the harness and launcher enforced the following display and
sandbox boundaries:

- **Private Xvfb:** Root screen `1280x960x24`, with no TCP listening requested.
  Live `xdpyinfo` probing confirmed that `MIT-SHM` was absent, `XTEST` was
  advertised, and an unauthenticated connection without the session cookie was
  rejected.
- **Bubblewrap sandbox:** The launcher execution plan configured separate user,
  mount, PID, IPC, network, and hostname namespaces. The extracted release tree
  and exact resolved runtime libraries were mounted read-only, while `/state`
  mapped to the fresh generation's private writable directory. Only the display
  cookie and a single Unix X socket were exposed to the launcher; screenshots,
  sidecars, and action logs stayed outside `/state`.
- **Single host window:** Maiko was invoked with `-g 1200x800 -sc 1200x800`.
  The selected top-level X window was ID `2097153` (`0x200001`), titled
  `Medley`, at `(0,0)` on screen 0, measuring `1222 × 822`. All visible Lisp
  prompts and panels rendered inside that one X window.

**Source versus capture and plan boundaries:** The
[pinned Medley README](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/README.md)
separately states that Medley manages its own window system and does not use X
fonts. For profile boot behavior, the pinned Medley source (`635f9f8f`) selects
`APPS-INIT.LCOM` for `apps` and `MEDLEYDIR-INIT.LCOM` otherwise in
[`scripts/medley/medley_run.sh`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/scripts/medley/medley_run.sh),
[`greetfiles/APPS-INIT`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/greetfiles/APPS-INIT)
loads `MEDLEYDIR-INIT` and adds the application buttons, and
[`sources/APUTDQ`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/APUTDQ)
uses `LDEINIT` if it names an existing file (with fallback greeting lookups), so
supplying `LDEINIT` alone is not proof that Medley loaded that file. In pinned
Maiko source (`9259716e`),
[`src/main.c`](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/main.c)
prioritizes `-sysout` ahead of the positional sysout argument and
`LDESOURCESYSOUT`; the harness therefore verifies the exact Bubblewrap option
sequence and Maiko `argv` in `launch_plan`, rejecting extra Maiko arguments,
late `--clearenv`, or greet overmounts. Even so, `launch_plan` is pre-exec
provenance emitted by the launcher, not an instruction trace or direct
observation of Maiko's `open` calls.

## Host stop versus guest logout and saving

The harness draws a strict boundary between ending a run from **inside Lisp**
and ending a run from **outside on the host**:

- **Guest-initiated logout (`(IL:LOGOUT)`):** Sending `(IL:LOGOUT)` asks Medley
  itself to shut down. When the guest exits cleanly, the outer Bubblewrap
  launcher exits with status `0` without receiving a host signal, the supervisor
  then stops Xvfb, and the final record sets `forced_stop=false` and
  `state_may_be_incomplete=false`. Use `wait SESSION [--timeout SECONDS]` to
  wait passively for that teardown record without signaling; once finished, an
  optional `stop SESSION` is idempotent and returns the same final state.
- **Host-side `stop SESSION`:** Use `stop` when a guest interaction stalls or
  when you want to tear down a session from the host without asking Lisp to
  save. The supervisor sends `SIGTERM` to the outer Bubblewrap launcher only,
  and escalates to `SIGKILL` on that same process if it remains live after the
  grace period (4 seconds in the harness). Bubblewrap owns the lifecycle of its
  isolated descendants. The harness never signals the entire launcher process
  group and never injects Lisp logout or save commands on its own.

Keep three evidentiary limits in mind when reading exit and sysout fields:

1. **Wrapper wait status is not Maiko's wait status.** Both a clean `0` and a
   host-signaled `-15` (`SIGTERM`) belong to the outer Bubblewrap launcher
   process; the harness does not directly observe a separate guest Maiko exit
   status.
2. **Host termination is never a save.** A `SIGTERM` on the launcher is not a
   Lisp logout, and marks the run `forced_stop=true` and
   `state_may_be_incomplete=true`.
3. **A present `lisp.virtualmem` is not a verified save.** Measuring and hashing
   `lisp.virtualmem` proves what bytes were written in the private guest
   directory, not that a save succeeded semantically or that the file can be
   rebooted to reconstruct prior Lisp state. Accordingly, the harness leaves
   `guest_save_verified` unknown (`null`).

Wrapper `SIGKILL` escalation (`wrapper_kill_escalated=true`) is covered by a
host subprocess test using a `TERM`-ignoring fixture; it was not an observed
requirement of this Medley release.

## What the two witness runs prove

Both witness runs were verified on `2026-12-13` UTC against the pinned release.
Taken together, they separate two distinct claims: `medley-logout` demonstrates
interactive XCL evaluation and a natural guest-initiated exit that writes
`lisp.virtualmem`, while `medley-host-stop` demonstrates bounded host cleanup
with no guest input and no saved sysout.

| Aspect | Run 1: `medley-logout` | Run 2: `medley-host-stop` |
| --- | --- | --- |
| Generation | `000002-7cc7455a9a9f` | `000002-8e3648090bc4` |
| Guest input | Click `(210, 304)`, type `(+ 19 23)`, type `(IL:LOGOUT)` | None |
| Ended (UTC, 2026-12-13) | `04:25:21.295Z` | `04:25:23.637Z` |
| Outer launcher exit | `0` (no host signal) | `-15` (`SIGTERM` from `stop`) |
| Xvfb exit | `0` (after `TERM`) | `0` |
| Live recorded processes | None | None |
| Private `lisp.virtualmem` | Present (`11,548,672` bytes) | Absent |
| `forced_stop` | `false` | `true` |
| `wrapper_kill_escalated` | Not escalated (no host signal) | `false` |
| `state_may_be_incomplete` | `false` | `true` |
| What it establishes | Booted desktop, XCL evaluation of `(+ 19 23)` to `42` without Return, natural wrapper exit `0`, and exact `lisp.virtualmem` bytes | Bounded host `SIGTERM` teardown of the wrapper, clean Xvfb exit, no private sysout, and explicit incomplete-state flags |

### Run 1: Boot, XCL arithmetic, and guest logout (`medley-logout`)

Session `medley-logout`, generation `000002-7cc7455a9a9f`, captured two frames
before logging out. Raw captures remain in the ignored session directory; no
pixels from this probe are published here pending a capture-specific review
under the
[screenshot publication rights review](../screenshot-publication-rights-review.md).

1. **Boot frame (`0001-boot.png`):** Captured at `04:25:20.202Z` before any
   input. Size `4,795` bytes at `1222 × 822`; PNG SHA-256
   `4ec0dea06ef6d944fd39ddba8a732c4de78facd2ad948fe0ccacaea32afff468`; RGB8 pixel
   SHA-256 `1e6dee71a4d395a86b8e906f27445aca9f391afe3350c74dd2e74d537a032a1c`.
   - *Observed on screen:* A stippled desktop, a `PromptWindow`, a Medley logo
     panel, and **Exec (XCL)** showing package `XCL-USER`, readtable `XCL`,
     startup output identifying `MEDLEYDIR-INIT.LCOM` and
     `BACKGROUND-YIELD.LCOM`, and a `2>` prompt.
2. **Arithmetic frame (`0002-arithmetic.png`):** Captured at `04:25:20.869Z`
   after input intents `1` (button 1 click at `210,304`) and `3` (type
   `(+ 19 23)`), both recorded as dispatched. Size `4,926` bytes at
   `1222 × 822`; PNG SHA-256
   `334592ba65fd4adb44aafad8aa2e1d778aa270b6dacad29de6b2e0700d093b7f`; RGB8 pixel
   SHA-256 `09379047c0bf9b6852f671e591d98e73f595494dc9cac78ec430e67f34c3e8c9`.
   - *Observed on screen:* The Exec displayed `42` and advanced to a `3>` prompt
     when the closing parenthesis arrived, without a separate Return.
   - *Limit:* This confirms the selected image's XCL input path for that form;
     it is not a general rule about newline handling in other Exec modes.
3. **Guest-initiated logout:** Input intent `5` typed `(IL:LOGOUT)` (dispatch
   outcome `6`). The run ended at `04:25:21.295Z` with outer launcher exit `0`
   without a host signal, Xvfb exit `0` after `TERM`, no live recorded
   processes, `forced_stop=false`, and `state_may_be_incomplete=false`.
   - *Output bytes:* The private guest directory contained `lisp.virtualmem`
     (`11,548,672` bytes, SHA-256
     `f2f5f6c0974e25822832a146bbf209905195e81a465a093bce39e7e0a191d3cd`), and the
     base `full.sysout` SHA-256 matched before and after the run.
   - *Limits and source distinction:* Together, these records support a natural
     guest logout and identify the output bytes, but the harness did not observe
     a separate guest process exit status and does not establish that this
     particular `lisp.virtualmem` can be rebooted or reconstruct the previous
     state. Independently of the runtime probe, the
     [pinned Medley README](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/README.md)
     documents the expected logout-to-virtual-memory behavior and the Common
     Lisp form `(IL:LOGOUT)`.

### Run 2: Bounded host teardown without guest input (`medley-host-stop`)

Session `medley-host-stop`, generation `000002-8e3648090bc4`, booted the same
pinned release and received host-side `stop` with no guest input.

- **Observed outcome:** The run ended at `04:25:23.637Z` with outer launcher
  return code `-15` (`SIGTERM`), Xvfb exit `0`, no recorded process live, no
  `lisp.virtualmem`, `forced_stop=true`, `wrapper_kill_escalated=false`, and
  `state_may_be_incomplete=true`.
- **Limits:** The `-15` return code belongs to the Bubblewrap wrapper, not to a
  Lisp logout or to Maiko's own wait status. `guest_save_verified` remains
  unknown; file measurement neither proves a save operation nor validates a
  sysout. Wrapper `SIGKILL` escalation is covered separately by a host
  subprocess test with a `TERM`-ignoring fixture rather than observed against
  this Medley release.

### Concurrent three-profile boot and logout witness (`lisp`, `full`, `apps`)

On `2026-12-13` UTC, after adding `doctor`, `--sysout`, and `wait`, all three
packaged profiles were booted concurrently in independent sessions on separate
authenticated private `Xvfb` displays (`MIT-SHM` absent, `XTEST` present,
unauthenticated access rejected; no host desktop used). Offline `doctor` also
succeeded with `DISPLAY` and `XAUTHORITY` removed.

Each session captured a `1222 × 822` `0001-boot.png` (window ID `2097153`,
title `Medley`) with no prior input, ran `wait SESSION --timeout 15`
concurrently while clicking into **Exec (XCL)** and typing `(IL:LOGOUT)`
(closing parenthesis submitted without Return), and confirmed the same final
state via an optional idempotent `stop SESSION`. Raw captures stay in ignored
`build/medley-computer-use/` without a publication rights review.

| Profile | Session / generation (display) | Base sysout & greet file | Boot frame `0001-boot.png` (bytes, PNG / RGB8 SHA-256) | Natural logout `lisp.virtualmem` (bytes, SHA-256) | Observed boot screen differences |
| --- | --- | --- | --- | --- | --- |
| `lisp` (`--sysout lisp`) | `med-profiles-t130-lisp` / `000001-e79857f93432` (`:725`) | `lisp.sysout` + `MEDLEYDIR-INIT.LCOM` | `4,344` B; PNG `7ceb0a97d7aecdedacc8c7ffaa4c2503bb6dfe59ddcfc13cb593896d68e9a2b6`; RGB8 `8e9655df992c684c791b64e1b602cd1c317a905212d1d55a4cd87c3e201649bf` | `9,251,328` B; `dd384808b09f7570b523fba707496a47441877c664174496e690b7012772b604` | `LISP` logo panel, `PromptWindow`, **Exec (XCL)** with `MEDLEYDIR-INIT.LCOM`, `BACKGROUND-YIELD.LCOM`, `Good morning`, and `2>` prompt; no top status strip in the recorded frame. |
| `full` (default) | `med-profiles-t130-full` / `000001-8fe38654d991` (`:882`) | `full.sysout` + `MEDLEYDIR-INIT.LCOM` | `4,834` B; PNG `2ba9fa845fdba6ca5a81b6f009ff22737da2dc5ba72e87cb19912d8253cab5e1`; RGB8 `fcdf800f9fdf2d0b122e5c8f19b0f78d80c22fd023eb6027a9ff55ecbc0cf1ea` | `11,548,672` B; `691d5ec016970d9efb8a06f245e255163ccbe08a2a1197c8ff8d2ff38605cf24` | `FULL` logo panel, top status strip, `PromptWindow`, **Exec (XCL)** with `MEDLEYDIR-INIT.LCOM`, `BACKGROUND-YIELD.LCOM`, `Good morning`, and `2>` prompt. |
| `apps` (`--sysout apps`) | `med-profiles-t130-apps` / `000001-83d5c9684f56` (`:766`) | `apps.sysout` + `APPS-INIT.LCOM` | `7,341` B; PNG `453a3bc944be4b647f902b07c98ecd43ed130e2b9a408b10de66e0ef2b8099a5`; RGB8 `76178a0195575330e9c24ea2e1e671e427ce379edfdc6f365fe64216a78636a7` | `13,797,376` B; `52f96e08887ab332afcff313f86fe65756779397f970cc76ce4136c583110336` | Starts `APPS-INIT.LCOM` (no `APPS` banner on the logo panel), then shows `MEDLEYDIR-INIT.LCOM`, `BACKGROUND-YIELD.LCOM`, `HELPSYS.LCOM`, an IRM graph read, and right-side **Documentation** (`PRIMER`, `DOCS`, `MANUAL`, `NOTECARDS`, `ROOMS`) and **Activate Features** (`NOTECARDS`, `ROOMS`) buttons. |

- **Observed outcomes:** All three runs recorded `sysout_evidence="verified-launch-plan"`,
  outer launcher exit `0` with `termination_reason="launcher_exited"`, Xvfb exit
  `0` after `SIGTERM`, `forced_stop=false`, `state_may_be_incomplete=false`, no
  live tracked processes, unchanged base sysout digests before and after the
  run, and a measured private `lisp.virtualmem`. Clicking `(210, 300)` (`lisp`
  and `full`) or `(210, 449)` (`apps`) and typing `(IL:LOGOUT)` each recorded a
  linked `"dispatched"` outcome.
- **Limits:** This witness establishes independent boot and natural wrapper
  exit for the three packaged profiles under the pinned release and launcher.
  It is not an inventory of everything resident in any image, does not test
  clicking any of the `apps` Documentation or Activate Features buttons, does
  not directly observe Maiko's child exit status, and does not test reopening
  the resulting `lisp.virtualmem` files (`guest_save_verified=null`,
  `guest_persistence_verified=false`). PNG and RGB8 pixel hashes vary with
  clock or caret state.

### Gesture signal-recovery probe (`med-gesture-t13h-signals-03`)

On `2026-12-13` UTC, after adding `gesture`, the 28-test offline suite in
[`tests/test_medley_computer_use.py`](../../tests/test_medley_computer_use.py)
verified ordering, bounds, ambiguous press-failure cleanup, independent release
retries and unconfirmed-release errors, combined stroke/release error logging,
and delivered `SIGTERM`/`SIGHUP`/`SIGINT` deferral with handler restoration.

A separate live isolated `full` generation (`med-gesture-t13h-signals-03`,
generation `000001-1605f320c53e`, display `:379`, window ID `2097153`,
`1222 × 822`, `sysout_evidence="verified-launch-plan"`) exercised trapped
signals against the running Medley X11 environment:

- **Trapped signals during dwell:** Three `gesture` invocations held
  `Shift_L` + button `3` for `--hold 2` at window-relative `(1000, 150)`
  (intents `1`, `3`, and `5`), and received `SIGTERM`, `SIGHUP`, and `SIGINT`
  directly on the `gesture` CLI PID about `0.55` s after each intent flushed
  (not on the supervisor or process group). Each exited `1` and logged a linked
  `"failed_or_partial"` outcome (`2`, `4`, `6`) with `"interrupted_by"` and
  `"stroke_error"` naming the signal and both `mouseup 3` and `keyup Shift_L`
  recorded as `"dispatched"`.
- **Subsequent drag and unmodified menu check:** A `Control_L` + button `3`
  stroke with `--hold 0.25` and drag points `(1005, 145)` and `(1010, 140)`
  recorded `"dispatched"` with both releases dispatched (intent `7`, outcome
  `8`). A separate unmodified `mouse --button 3 --phase down` at `(1000, 150)`
  (intent `9`, outcome `10`) then captured
  `0001-plain-right-after-trapped-signals.png` (`5,225` bytes, `1222 × 822`;
  PNG SHA-256
  `c2595781329837948a212a79cb1899a33ed83091a406349806ccdc43014d7b55`; RGB8 pixel
  SHA-256 `90f9c246c90e16a2f36b0a560c23ae3d0ea65cdec8278e8a216826601ffec5c2`;
  raw capture retained in ignored `build/medley-computer-use/` without a
  publication rights review), showing the ordinary Medley window menu (`Close`
  through `Shrink`) on the logo panel, followed by button-3 release at
  `(800, 450)` (intents/outcomes `11`/`12`).
- **Host teardown:** Ended via `stop`: outer launcher exit `-15` (`SIGTERM`),
  Xvfb exit `0` after `SIGTERM`, `wrapper_kill_escalated=false`,
  `forced_stop=true`, `state_may_be_incomplete=true`, no live tracked
  processes, unchanged base `full.sysout`, and no private `lisp.virtualmem`
  (`status="absent"`).
- **Limits:** This probe is CLI signal-deferral and release-dispatch evidence,
  not proof of Maiko's modifier-key mappings, guest hook routing, exhaustive
  input cleanup, or a guest keymap readback. Release retry, unconfirmed-release
  errors, and combined stroke/release failures were exercised in the offline
  unit suite rather than induced against live Xvfb, and host `stop` is not a
  guest logout (`guest_exit.direct_status_observed=false`,
  `guest_save_verified=null`).

### Optional `--post-release-hold` verification (harness `b9b04201`)

After adding the optional `gesture --post-release-hold SECONDS` (`[0, 0.5]`,
default `0`) flag to
[`scripts/medley-computer-use.py`](../../scripts/medley-computer-use.py)
(SHA-256 `b9b04201c9119221b3dba050ac6e46c6277423ba9fa356fd1ca08bd4ed9bf273`),
the expanded 32-test offline suite in
[`tests/test_medley_computer_use.py`](../../tests/test_medley_computer_use.py)
(SHA-256 `e3bc887d3d5bcebe6e9c742595a71a0025349e67bbdff0713bcd14be6fd307b1`;
`python3 -B -m unittest discover -s tests -p test_medley_computer_use.py -q`)
passed all 32 tests without modifying older recorded session journals:

- **Default compatibility and six-step intent journaling:** Verified that
  omitting `--post-release-hold` or passing `0` produces the exact unchanged
  five-step plan, whereas nonzero values up to `0.5` insert
  `["sleep", "<seconds>"]` between `mouseup` and `keyup` inside one `gesture`
  intent while keeping `outcome["releases"]` restricted to `mouseup`/`keyup`.
- **Bounds and safety invariants:** Verified rejection of `nan`, `inf`,
  negative values, and values above `0.5`; verified that `--post-release-hold`
  is skipped on `mousedown` failure, `mouseup` failure, pending `SIGINT` at
  `mouseup`, and release retries; verified that a trapped `SIGTERM` or `OSError`
  during the host dwell still executes `keyup` and restores signal handlers
  (recording `"failed_or_partial"` and `"interrupted_by"` for signals); and
  verified that a combined dwell `OSError` plus initial `keyup` failure still
  retries `keyup` once.
- **Scoped illustrative live dispatch sample (`editor-test-7d447cd6d235`):**
  During an isolated `full.sysout` editor conformance run on `2026-12-13` UTC
  (`editor-test-7d447cd6d235`, generation `000001-301c730f9ed4`,
  `sysout_evidence="verified-launch-plan"`; `run.json` SHA-256
  `98db69a4242cfcd6d6d19243a05d833ec406c4143720722ee840e6a0f614db3b`,
  `actions.jsonl` SHA-256
  `231b5ec71b48a3a7269bdf2ff391e22f800ad7312066c9a7c06f7432603143c9`), sole
  `Shift_L` `gesture` intent `11` (`input_harness` `b9b04201...`, `--hold 0.20
  --post-release-hold 0.25`) flushed the six-step plan with `["sleep", "0.25"]`
  between `mouseup 1` and `keyup Shift_L`, logged linked outcome `12` as
  `"dispatched"` with `releases` limited to `mouseup 1` and `keyup Shift_L`,
  left base `full.sysout` unchanged, and exited via bounded host `stop`
  (outer launcher `-15`, Xvfb `0`, `wrapper_kill_escalated=false`,
  `forced_stop=true`, `state_may_be_incomplete=true`, no private
  `lisp.virtualmem`). See the
  [editor input specification](editor-input-reimplementation-specification.md#preserved-system-comparison-and-provenance)
  for the full editor-side behavioral interpretation and repeated witness set.
- **Scope limit:** This section does not replace the earlier
  `med-gesture-t13h-signals-03` live signal-recovery probe (`6cd73ad9...`) and
  does not claim a live Xvfb signal-interruption run on `b9b04201...` (signal
  deferral during `--post-release-hold` rests on the 32-test offline suite).

### Optional 256 MiB fresh full opt-in

On `2026-12-13` UTC, optional `--memory-mib 256` support was added strictly for
a fresh `full` sysout in
[`containers/medley/run.py`](../../containers/medley/run.py) (SHA-256
`e6c85f17d5fe1b3d2304f6322c8b36d2e87c988685968003ad45e42aaee99494`) and
[`scripts/medley-computer-use.py`](../../scripts/medley-computer-use.py)
(SHA-256 `713eebb0b837766c5049257a1fcaed07a86fd37fb771113737c12d5f7181b64a`);
[`containers/medley/desktop.py`](../../containers/medley/desktop.py) is
unchanged and does not expose `--memory-mib`. This addition keeps all earlier
historical witness runs and default-profile records distinct and unmodified:

- **Contract and backward compatibility (`48/48` offline tests passed):**
  [`tests/test_medley_launcher.py`](../../tests/test_medley_launcher.py) (13
  tests, SHA-256
  `915f8c67846c4d0dad31d13ef9c18bb9b03244b6eb6283d09e48b81589603184`) and
  [`tests/test_medley_computer_use.py`](../../tests/test_medley_computer_use.py)
  (35 tests, SHA-256
  `957d4996bdbc2fb44b3bb50935d40d19d9d1065de4807226b241fa606e690a11`) verify:
  - Literal `256` is the only accepted `--memory-mib` value and requires a fresh
    `full.sysout` (`apps` and `lisp` are rejected; `run.py` rejects simultaneous
    `--memory-mib 256` and `--resume` before touching X or `--state-dir`, while
    pre-existing `--resume` without a memory override stays a separate mode).
  - Omitting `--memory-mib` preserves Maiko's `argv` (no `-m` flag) and the
    exact top-level key sets of `launch_plan`, `run.json`, and capture
    sidecars. Normalizing only per-generation display, X socket, writable state
    path, and inherited Xauthority FD against historical default `full` run
    `bind-fbcopy-2e1d42974124` / `000001-de90ab6843a7` confirmed identical
    default launch commands and top-level record keys, while `--memory-mib 256`
    appends only trailing `["-m", "256"]` plus `memory_mib=256` and
    `memory_evidence="verified-launch-plan"`.
  - A named harness session is bound to its prior memory profile: switching
    between default and `256` in either direction under the same `SESSION` name
    (including an older default/legacy session) fails without spawning or
    updating `current`; same-profile restarts still allocate a fresh generation
    on the read-only packaged `full.sysout`.
  - `launch_plan` verification rejects wrong or unsolicited `-m` flags,
    duplicates, wrong placement (including inside Bubblewrap options), or
    mismatched `memory_mib` fields, and propagates `memory_mib` +
    `memory_evidence` into capture sidecars only when requested.
- **Matched live fresh `full.sysout` launch/evaluation witness (2026-12-13 UTC):**
  Two sequential fresh `full.sysout` sessions ran on Linux x86-64 kernel `7.3.0`
  (Python `3.14.8`, Xvfb `21.1.24`, Bubblewrap `0.12.0`, ImageMagick `7.1.2-34`,
  `xdotool` `4.20260303.1`, `xdpyinfo` `1.4.0`) against the same pinned
  `full.sysout`, `MEDLEYDIR-INIT.LCOM`, and `ldex`, inside private
  authenticated Xvfb `1280×960×24` (`XTEST` true, `MIT-SHM` absent, no TCP
  listener, cookieless connections rejected) with selected client `Medley`
  (`XID 2097153`, `(0,0)`, `1222 × 822`, `sysout_evidence="verified-launch-plan"`).
  Each focused **Exec (XCL)** via left down/up at `(325,420)` (intents `1/3`),
  typed
  `(let ((n (+ 19 23))) (with-open-file (s "{UNIX}/state/profiles-256-result.txt" :direction :output :if-exists :error) (format s "~D~%" n)) n)`
  (intent `5`), captured `0001-public-exec-result.png` (through sequence `6`),
  and typed `(il:logout)` (intent `7`; all outcomes `2,4,6,8` `dispatched`).
  Both arms visibly returned `42`, wrote identical 3-byte
  `profiles-256-result.txt` (`42\n`, SHA-256
  `084c799cd551dd1d8d5c5f9a5d593b2e931f5e36122ee5c793c1d08a19839cc0`, re-verified
  after logout), and ended naturally (`status="stopped"`,
  `termination_reason="launcher_exited"`, `guest_exit.kind="natural_wrapper_exit"`,
  `direct_status_observed=false`, outer launcher/Xvfb `0/0`,
  `forced_stop=false`, `wrapper_kill_escalated=false`,
  `state_may_be_incomplete=false`, unchanged base `full.sysout`, unresumed
  private `lisp.virtualmem` `11,548,672` B each, `guest_save_verified=null`,
  `guest_persistence_verified=false`). Raw captures remain unpublished in ignored
  `build/medley-computer-use/` without a capture-specific rights review.

| Witness field (2026-12-13 UTC) | Default control (`--sysout full`) | Explicit 256 (`--sysout full --memory-mib 256`) |
| --- | --- | --- |
| Session / generation | `profiles-256-default-a68983fba21d` / `000001-9d70bb39d191` | `profiles-256-explicit-a68983fba21d` / `000001-eb16123782cf` |
| UTC start–stop | `08:37:25.079–08:37:30.587` | `08:37:30.829–08:37:36.205` |
| Memory record fields | Omitted (none) | `memory_mib=256`, `memory_evidence="verified-launch-plan"` |
| `0001-public-exec-result.png` SHA-256 | `b2aeeac97ed8dac0b616fd108d40dd98ce5dcd69673d28ddde7184aad2edd3da` | `8d44b2df779e52281de2c9216c7a2d9c7d7302488c81ed43166e8442e68dc7d6` |
| Capture RGB8 pixel SHA-256 | `b5498104d1b006f8acd9a30c567d0e26c1bf96419b38fcd2d5bfa1d3276f25e7` | `5be590965f3e6166a28f3ad99d4183d6d2914774198da0a22b5b3785cc8f63b0` |
| Capture sidecar JSON SHA-256 | `c40877b7db5d42a705abe96d4158603dafdf2374f50b14a418430c33ceaba924` | `63d36bb74b9ab2573b6ebbe673c88c26e9bed6161900cf972a443b941d755d09` |
| Final `run.json` SHA-256 | `bfa8ffbea93bbfd1d26b578e2d2e9fa2b60f0a63a967c8d6ea1120314c55d1a8` | `cd05acac9be2d5d75bc9cfd437632fc0d0eb5ad09111aff16946cee3da6acdb4` |
| Final `actions.jsonl` SHA-256 | `947a1882edb857bc533ba8a42daa4da49be96bb6118389beadcfcc133eb45f8d` | `16cfe66f030119e4dc86a859351fb15077ced12e19b2d5f08248558c5226835e` |
| Private `lisp.virtualmem` (`11,548,672` B) | `1ea44ba244baae9ace9b9d71aea56506f9a87658ce8b55e23df1e0710cdae96d` | `cd7c73ded182bda14cdea94bb555e756ad94a3a8aecc96f39ddebe0b51074c22` |

- **Tracked opt-in live oracle (`tests/test_medley_memory_profile.py`):**
  [`tests/test_medley_memory_profile.py`](../../tests/test_medley_memory_profile.py)
  (SHA-256
  `dd386b60cf1ed269f5249446486f455bf5c6051a2053106270bed0c59aeefacf`) packages
  this paired fresh `full.sysout` check as one opt-in unittest (`1 skipped` by
  default so the host-only suite stays `48/48`). Opt in offline with the cached
  pinned release and harness tools on `PATH`:

```sh
RUN_MEDLEY_MEMORY_PROFILE=1 python3 -m unittest discover -v -s tests -p test_medley_memory_profile.py
```

  In its post-promotion rerun (session suffix `9e5514d3a899`), the two fresh arms
  passed in `11.421 s`, guarding the printed `42` RGB8 crop, exact 3-byte
  private marker, exact Maiko `argv`, persisted launch evidence, and natural
  cleanup.
- **Evidentiary boundaries and upstream CLI pins:** The explicit arm's
  `memory_mib=256` and `memory_evidence="verified-launch-plan"` attest to the
  verified pre-exec `-m 256` Maiko argument and a responding GUI—**not**
  measured VM capacity, memory layout, host allocation, SaveVM/resume behavior,
  long workloads, `apps`/`lisp` 256 MiB operation, or historical editions. In
  the passive Who-Line (unclicked), the control showed `VMem 17%` and the
  explicit arm showed `VMem 4%`; those are usage percentages only, not a
  capacity measurement or stable screenshot identity. Pinned upstream CLI
  references: Maiko
  [`src/xrdopt.c` lines 56–72](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xrdopt.c#L56-L72)
  and
  [`src/main.c` lines 429–445](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/main.c#L429-L445),
  plus Medley's conditional `-m` handling in
  [`scripts/medley/medley_run.sh` lines 213–220](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/scripts/medley/medley_run.sh#L213-L220)
  and
  [lines 367–374](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/scripts/medley/medley_run.sh#L367-L374).
  Do not import wrapper-manual numeric defaults into the museum's omitted-option
  contract; historical default-sizing analysis remains separate in
  [historical release profiles](historical-release-profiles.md).

## Recorded provenance and tool identities

The pinned runtime inputs verified for the witness runs are:

| Runtime input | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` | 183,306,570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `medley/loadups/full.sysout` | 11,510,272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `medley/loadups/apps.sysout` | 13,567,488 | `ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7` |
| `medley/loadups/lisp.sysout` | 9,193,472 | `280a4a3bde7c146f392f0726c940747711f4b8aae81816262d9a89604a060f90` |
| `maiko/linux.x86_64/ldex` | 1,285,520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| `medley/greetfiles/MEDLEYDIR-INIT.LCOM` | 2,489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |
| `medley/greetfiles/APPS-INIT.LCOM` | 10,240 | `4fc7d5834b2e9c19923e6bba038ba7442c4f0e7caf330bfe10b9c15dca0f6933` |

Host toolchain recorded for `medley-logout`:

- **OS and kernel:** Linux x86-64, kernel `7.3.0`
- **Python:** `3.14.8` (GCC `16.2.0`)
- **X11 and capture tools:** Xvfb (X.Org server `21.1.24`), `xdpyinfo` `1.4.0`,
  `xdotool` `4.20260303.1`, ImageMagick `7.1.2-35`
- **Sandbox:** Bubblewrap `0.12.0`
- **Harness SHA-256 (`medley-logout` / `medley-host-stop`):**
  `0e61c58282b9fccefee9380e7e952082cf9c017d71a3b847c0ab290aa3bc2650`
- **Harness SHA-256 (three-profile witness runs):**
  `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`
- **Harness SHA-256 (gesture signal-recovery probe):**
  `6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a`
- **Harness SHA-256 (optional `--post-release-hold` revision, offline 32-test suite & illustrative `editor-test-7d447cd6d235` sample):**
  `b9b04201c9119221b3dba050ac6e46c6277423ba9fa356fd1ca08bd4ed9bf273`
- **Offline harness test suite SHA-256 (`test_medley_computer_use.py`, 32 tests):**
  `e3bc887d3d5bcebe6e9c742595a71a0025349e67bbdff0713bcd14be6fd307b1`
- **Launcher SHA-256 (`run.py`, earlier default-memory runs):**
  `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`
- **Launcher / harness / offline suites SHA-256 (optional `--memory-mib 256` revision, 13 launcher + 35 harness tests, opt-in live oracle & `profiles-256-*` witness):**
  `run.py` `e6c85f17d5fe1b3d2304f6322c8b36d2e87c988685968003ad45e42aaee99494`,
  `medley-computer-use.py` `713eebb0b837766c5049257a1fcaed07a86fd37fb771113737c12d5f7181b64a`,
  `test_medley_launcher.py` `915f8c67846c4d0dad31d13ef9c18bb9b03244b6eb6283d09e48b81589603184`,
  `test_medley_computer_use.py` `957d4996bdbc2fb44b3bb50935d40d19d9d1065de4807226b241fa606e690a11`,
  `test_medley_memory_profile.py` `dd386b60cf1ed269f5249446486f455bf5c6051a2053106270bed0c59aeefacf`
- **Fetch module SHA-256 (`fetch.py`, three-profile and gesture runs):**
  `2ec9f5237d5dea21891c48e1f51ee8e5c1f7d53615457791f7ae2b268d385358`

## Reading session evidence: schema 2 versus schema 1

All raw session payloads—private guest directories, Xauthority files, logs,
screenshots, JSON sidecars, and `run.json`—remain under the ignored
`build/medley-computer-use/` tree and are not tracked in Git.

### Current records (schema 2)

Each schema 2 generation splits evidence across three files with distinct roles:

- **`run.json`:** Records tool binaries and hashes, final process and sysout
  results, and the `launch_plan` emitted before the actual Bubblewrap `exec`.
  The launcher resolves its command once and writes its `argv` plus artifact and
  library digests to a private descriptor closed before `exec`. That record
  identifies the configuration submitted to `exec`, not a trace of guest
  execution.
- **`actions.jsonl`:** Each input intent (with its `input_harness` digest and
  selected `window`) is flushed to disk before XTEST dispatch; a linked outcome
  follows on success or failure, or remains absent if the client was killed
  (for example by `SIGKILL`) before it could write an outcome. `gesture`
  intents record the planned five steps (or six steps with
  `["sleep", "<seconds>"]` between `mouseup` and `keyup` when
  `--post-release-hold` is nonzero), while `gesture` outcomes additionally
  record `releases` (each `mouseup`/`keyup` attempt and result), plus
  `stroke_error` for stroke-stage failures and `interrupted_by` when a trapped
  signal arrived during the stroke or host dwell.
- **`captures/NNNN-<label>.json`:** Each capture sidecar records the selected
  window, the action prefix already logged, and the PNG and RGB8 pixel hashes.
  Because a screenshot is taken while the session is still running, the sidecar
  makes no claim about future termination—join it to the same generation's final
  `run.json` for shutdown results.

### Older local records (schema 1)

Early local experiments wrote schema 1 records, whose semantics differ in two
important ways:

| Field / provenance | Schema 1 (legacy local runs) | Schema 2 (current witness runs) |
| --- | --- | --- |
| Launch provenance | `launcher_preflight`, if present, was collected in a separate invocation rather than emitted by the launching process. | `launch_plan` is emitted by the launching process itself to a private descriptor immediately before `exec`. |
| `forced_stop` | Meant escalation to `SIGKILL`; `false` did **not** rule out host-induced shutdown or `SIGTERM` sent to the launcher process group. | Records whether the supervisor signaled the outer launcher (or stopped a live launcher), separating host termination from a natural exit. |

Interpret older schema 1 sessions directly from their individual process and
input records; do not substitute schema 2's definition for the legacy
`forced_stop` flag.

### Profile provenance and legacy record interpretation

New `run.json` records and capture sidecars expose `sysout` and
`sysout_evidence`. A fresh `start` initially records
`sysout_evidence: "requested"` and fails closed unless the pre-exec
`launch_plan` passes strict verification, promoting the run to
`"verified-launch-plan"`.

When `status`, `wait`, or `stop` reads an older schema 1 or earlier schema 2
`run.json` that predates profile selection, it **never rewrites the historical
file on disk**. Instead, it normalizes `sysout` and `sysout_evidence` in its
JSON output so callers can separate verified plans from legacy or inferred
values:

| `sysout_evidence` value | Meaning and evidentiary boundary |
| --- | --- |
| `verified-launch-plan` | Current harness verified the launching process's pre-exec `launch_plan` against the selected profile's pinned digests, Bubblewrap options, and Maiko `argv`. |
| `requested` | `sysout` was requested at `start` (for example in an interrupted or failed startup), but no verified launch plan completed; **not** verified profile evidence. |
| `legacy-launch-plan` | Derived read-only from `launch_plan.source_kind` in an earlier schema 2 record (for example, `status medley-logout` on generation `000002-7cc7455a9a9f` reports `sysout: "full"` and `sysout_evidence: "legacy-launch-plan"`). If `source_kind` is not one of `full`, `apps`, or `lisp` (such as `private-resume`), `sysout` is reported as `null`. |
| `legacy-launcher-preflight` | Derived read-only from a schema 1 `launcher_preflight.source_kind` collected in a separate invocation; do not treat it as actual-launch provenance. |
| `legacy-default-inferred` | Neither `launch_plan` nor `launcher_preflight` carried `source_kind` and no `sysout` field existed; defaults to `"full"` because earlier harness revisions launched only `full.sysout`. Treat as explicit inference, not launch proof. |

When `start` is called with `--memory-mib 256` on a fresh `full` sysout,
`run.json` initially records `memory_mib: 256` and `memory_evidence: "requested"`,
promotes `memory_evidence` to `"verified-launch-plan"` once the pre-exec
`launch_plan` passes strict verification (matching integer `memory_mib: 256` and
exact trailing `["-m", "256"]`), and propagates both fields into capture
sidecars. Runs started without `--memory-mib` and all historical records omit
both fields; the harness never retroactively infers or writes memory metadata
onto default or legacy records.

## Sources and related pages

Last verified: 2026-12-13.

- Interlisp Project,
  [Medley release `medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e)
  (with Maiko `9259716e`), verified 2026-12-13.
- Interlisp Project, pinned Medley source (`635f9f8f`):
  [`README.md`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/README.md),
  [`scripts/medley/medley_run.sh`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/scripts/medley/medley_run.sh),
  [`greetfiles/APPS-INIT`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/greetfiles/APPS-INIT), and
  [`sources/APUTDQ`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/APUTDQ),
  verified 2026-12-13.
- Interlisp Project, pinned Maiko source (`9259716e`):
  [`src/main.c`](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/main.c)
  and
  [`src/xrdopt.c`](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xrdopt.c),
  verified 2026-12-13.
- Repository launch and harness files:
  [Medley launcher guide](../../containers/medley/README.md),
  [`containers/medley/fetch.py`](../../containers/medley/fetch.py),
  [`containers/medley/run.py`](../../containers/medley/run.py),
  [`scripts/medley-computer-use.py`](../../scripts/medley-computer-use.py),
  [`tests/test_medley_computer_use.py`](../../tests/test_medley_computer_use.py),
  and
  [`tests/test_medley_memory_profile.py`](../../tests/test_medley_memory_profile.py).
- Museum documentation and policy:
  [Medley collection index](index.md),
  [Medley coverage and evidence register](coverage.md), and
  [Publishing runtime screenshots for museum documentation](../screenshot-publication-rights-review.md).
