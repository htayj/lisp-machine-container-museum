---
type: Preservation Note
title: Booting and probing Medley in private Xvfb
description: A pinned Linux Medley boot, XCL arithmetic and guest-initiated logout, with separately observed host-stop behavior and reproducible capture provenance.
tags: [medley, maiko, runtime, preservation]
timestamp: 2026-12-13T04:29:13Z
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

This page explains how the headless harness works, how host termination differs
from guest-initiated logout, what the two witness runs actually prove (and do
not prove), and how to interpret current schema 2 session records alongside
older schema 1 experiments.

## Target profile and prerequisites

All observations on this page target one pinned distribution:
[Medley release `medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e),
paired with Maiko `9259716e` and the packaged `full.sysout`. Prepare the ignored
release archive and extracted tree first by following the
[launcher guide](../../containers/medley/README.md).

In addition to the runtime libraries required by
[`containers/medley/run.py`](../../containers/medley/run.py), the computer-use
harness requires:

- Python 3.11 or newer;
- Linux `/proc` and pidfds;
- `Xvfb`, `xdpyinfo`, `xdotool`, ImageMagick 7 (`magick`), and Bubblewrap
  (`bwrap`) on `PATH`.

The harness starts its own private Xvfb server and does not connect to or depend
on the host's active desktop display.

## How the harness workflow works

A session is identified by a short name (1–48 ASCII letters, digits, underscores,
or hyphens, starting with a letter or digit). Each successful `start` creates a
new generation directory (`000001-<12-hex>`, incrementing on subsequent runs)
and always boots fresh from the pinned base `full.sysout`—it never silently
restores a sysout left behind by an earlier run or another session. `start`
refuses to replace a session that still has live processes; use distinct session
names when running experiments in parallel.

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
the selected `Medley` X window under the observed default layout. Right after
sending `(IL:LOGOUT)`, `status` may briefly still report a live launcher while
the guest finishes exiting and the supervisor completes teardown.

### Command reference

All subcommands of
[`scripts/medley-computer-use.py`](../../scripts/medley-computer-use.py) operate
on a named `SESSION` and print JSON to stdout:

| Command | Purpose and verified constraints |
| --- | --- |
| `start SESSION [--timeout SECONDS]` | Launches private Xvfb and the Bubblewrap launcher in a fresh generation. `--timeout` sets the window-wait limit in `(0, 180]` seconds (default `35`). Fails if `SESSION` already has live processes. |
| `status SESSION` | Reports the current generation's `run.json` plus live process checks (`supervisor`, `xvfb`, `launcher`) and completion fields. |
| `screenshot SESSION LABEL` | Captures only the originally selected `Medley` top-level window (never falling back to the root window) into `captures/NNNN-<label>.png` with a paired `.json` sidecar. `LABEL` uses the same 1–48 character slug rule as `SESSION`. |
| `mouse SESSION X Y [--button 1..5] [--phase click\|down\|up]` | Moves the pointer to `(X, Y)` inside the selected `Medley` window (`0 <= X < width`, `0 <= Y < height`). Without `--button`, moves without clicking. `--button` defaults to `--phase click`; `--phase down` and `--phase up` require `--button` and can bracket held-button gestures (for example `--button 3 --phase down` and `--button 3 --phase up`), with captures allowed in between. |
| `type SESSION TEXT` | Focuses the selected window and types 1–256 printable ASCII characters (`--clearmodifiers`). Use `key` for `Return` or other non-printable keys. |
| `key SESSION KEYS [KEYS ...]` | Focuses the selected window and sends 1–32 X keysyms or modifier chords (such as `Return` or `Control+a`) with `--clearmodifiers`. |
| `stop SESSION` | Signals the recorded supervisor for bounded host teardown and waits for recorded cleanup to finish. |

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

**Source versus capture boundary:** The
[pinned Medley README](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/README.md)
separately states that Medley manages its own window system and does not use X
fonts. That is an upstream source statement, not something inferred from the
runtime capture alone.

## Host stop versus guest logout and saving

The harness draws a strict boundary between ending a run from **inside Lisp**
and ending a run from **outside on the host**:

- **Guest-initiated logout (`(IL:LOGOUT)`):** Sending `(IL:LOGOUT)` asks Medley
  itself to shut down. When the guest exits cleanly, the outer Bubblewrap
  launcher exits with status `0` without receiving a host signal, the supervisor
  then stops Xvfb, and the final record sets `forced_stop=false` and
  `state_may_be_incomplete=false`.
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

## Recorded provenance and tool identities

The pinned runtime inputs verified for the witness runs are:

| Runtime input | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` | 183,306,570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `medley/loadups/full.sysout` | 11,510,272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `maiko/linux.x86_64/ldex` | 1,285,520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| `medley/greetfiles/MEDLEYDIR-INIT.LCOM` | 2,489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |

Host toolchain recorded for `medley-logout`:

- **OS and kernel:** Linux x86-64, kernel `7.3.0`
- **Python:** `3.14.8` (GCC `16.2.0`)
- **X11 and capture tools:** Xvfb (X.Org server `21.1.24`), `xdpyinfo` `1.4.0`,
  `xdotool` `4.20260303.1`, ImageMagick `7.1.2-35`
- **Sandbox:** Bubblewrap `0.12.0`
- **Harness SHA-256:**
  `0e61c58282b9fccefee9380e7e952082cf9c017d71a3b847c0ab290aa3bc2650`
- **Launcher SHA-256:**
  `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`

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
- **`actions.jsonl`:** Each input intent is flushed to disk before XTEST
  dispatch; a linked outcome follows on success or failure, or remains absent if
  the client was interrupted before it could write an outcome.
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

## Sources and related pages

Last verified: 2026-12-13.

- Interlisp Project,
  [Medley release `medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e)
  (with Maiko `9259716e`), verified 2026-12-13.
- Interlisp Project,
  [Medley `README.md`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/README.md),
  commit `635f9f8f`, verified 2026-12-13.
- Repository launch and harness files:
  [Medley launcher guide](../../containers/medley/README.md),
  [`containers/medley/run.py`](../../containers/medley/run.py), and
  [`scripts/medley-computer-use.py`](../../scripts/medley-computer-use.py).
- Museum documentation and policy:
  [Medley collection index](index.md),
  [Medley coverage and evidence register](coverage.md), and
  [Publishing runtime screenshots for museum documentation](../screenshot-publication-rights-review.md).
