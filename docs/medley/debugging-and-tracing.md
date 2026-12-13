---
type: Runtime Evidence
title: Debugging, tracing, stepping, and advising in Medley
description: A reproducible full.sysout scratch exercise witnessing breakpoints, tracing, single-key stepping, and before-advice on one interpreted Common Lisp function in Medley.
tags: [medley, interlisp, debugger, trace, step, advise, runtime-evidence]
timestamp: 2026-12-13T04:59:00Z
---

# Debugging, tracing, stepping, and advising in Medley

Medley gives you four distinct ways to inspect or modify how a Lisp function runs without editing its source:

| Tool | Entry / removal in `Exec (XCL)` | Where interaction happens | What it does |
| --- | --- | --- | --- |
| **Breakpoint** | `(xcl:break-function '<fn>)` / `(xcl:unbreak-function '<fn>)` | Separate **BREAKPOINT** window with an attached stack pane | Pauses the call so you can inspect the stack, continue, substitute a return value, or abort |
| **Trace** | `(trace <fn>)` / `(untrace <fn>)` | Separate **`*Trace-Output*`** window | Logs each call's arguments and return value without pausing execution |
| **Step** | `(step <form>)` | Inline in **`Exec (XCL)`** | Prompts for single-key commands before evaluating subforms |
| **Advice** | `(xcl:advise-function '<fn> ...)` / `(xcl:unadvise-function '<fn>)` | Runs your Lisp code in **`Exec (XCL)`** (or wherever it writes) | Wraps the function with custom before, around, or after code |

All four worked sequentially on one small interpreted Common Lisp function (`museum-double`) in a fresh boot of the pinned Linux x86-64 [Medley `full.sysout` release][release], without loading extra modules or modifying any system function.

## Pause a call, then decide what to do with it

**Guided stop (runtime observation).** Start a fresh scratch `full` session through the [Medley computer-use harness](runtime.md) and left-click inside **Exec (XCL)**, Medley's interactive Common Lisp prompt window. In this Exec, a complete parenthesized form evaluates as soon as its closing parenthesis arrives, with no Return key needed. Enter these four forms one at a time, targeting only your scratch function:

```lisp
(defun museum-double (n) (+ n n))
(museum-double 7)
(xcl:break-function 'museum-double)
(museum-double 7)
```

The baseline call `(museum-double 7)` prints `14`, and `(xcl:break-function 'museum-double)` returns `(MUSEUM-DOUBLE)`. On the second `(museum-double 7)` call, execution pauses and Medley opens a separate window titled **BREAKPOINT**, printing `Breakpoint at MUSEUM-DOUBLE.` above a numbered debugger prompt (`6:` in the recorded run). Beside it sits a narrow *backtrace* pane—a list of active frames on the Lisp call stack, including `(MUSEUM-DOUBLE 7.)`. That pane appeared automatically on entry; no **BT** command was needed. This window is Medley's in-guest Lisp debugger, not a host process debugger or a second top-level Exec.

From here, exercise three distinct exits in order:

1. **Continue the waiting call (`OK`):** Press and hold the middle mouse button on the **BREAKPOINT** title bar to pop up the debugger's command menu, move the pointer onto **OK** while keeping the button held, and release there. The debugger closes and **Exec (XCL)** prints `14`. Choosing **OK** resumes only the waiting call; the breakpoint remains installed.
2. **Return a substitute value (`RETURN`):** Evaluate `(museum-double 8)`. When **BREAKPOINT** opens again, type `RETURN 99` at the debugger prompt and press Return. The debugger closes and **Exec (XCL)** prints `99` instead of `16`. Here `RETURN` is a typed debugger command—not a parenthesized Lisp expression and not the Return key on its own.
3. **Abort one call (`^`), then remove the breakpoint:** Evaluate `(museum-double 9)`. At the debugger prompt, type `^` and press Return. The debugger closes and returns to a fresh top-level Exec prompt without printing any return value for that call. Now remove the breakpoint with `(xcl:unbreak-function 'museum-double)` (which returns `(MUSEUM-DOUBLE)`) and repeat `(museum-double 9)`; it returns `18` directly with no pause. Aborting unwinds the suspended evaluation rather than rolling back earlier side effects (this scratch function has none to undo).

![The held BREAKPOINT middle-button menu highlighting OK beside Breakpoint at MUSEUM-DOUBLE. and the adjacent stack pane showing (MUSEUM-DOUBLE 7.).](../assets/medley-screenshots/debugger-breakpoint-ok-menu.png)

*Runtime observation, pinned `full.sysout` (2026-12-13): while the middle mouse button is held on the **BREAKPOINT** title bar, **OK** is highlighted in the command menu and the adjacent backtrace pane lists `APPLY`, `XCL::NOHOOK`, and `(MUSEUM-DOUBLE 7.)`. The crop captures the held selection before release and does not show the subsequent `14` return value. Medley interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and respective rights holders. Reproduced as fair-use scholarly evidence under the [capture-specific rights review](../screenshot-publication-rights-review.md#medley-debugger-breakpoint-ok-menu); see the [curated Medley screenshot catalog](../assets/medley-screenshots/index.md#debugger-breakpoint-ok-menu) for crop provenance. No affiliation or endorsement is implied, and this PNG is excluded from repository-wide software and content licenses.*

## Watch a call without stopping it

**Runtime observation.** Back in **Exec (XCL)**, install a trace, call the function, remove the trace, and call the function again:

```lisp
(trace museum-double)
(museum-double 7)
(untrace museum-double)
(museum-double 8)
```

Unlike `xcl:break-function`, Common Lisp's `TRACE` and `UNTRACE` take an unquoted function name; each returned `(MUSEUM-DOUBLE)`. Calling `(museum-double 7)` returned `14` straight to **Exec (XCL)** without pausing, while opening a separate **`*Trace-Output*`** window containing the entry (`1 - Enter MUSEUM-DOUBLE:` with `N = 7`) and exit (`1 - Exit MUSEUM-DOUBLE =>` with `14`). After `(untrace museum-double)`, `(museum-double 8)` returned `16` and added nothing to **`*Trace-Output*`**. The trace window stayed visible on screen with its earlier transcript; an open trace pane does not mean tracing is still active.

## Step through the argument before entering the body

**Runtime observation.** Evaluate `(step (museum-double (+ 1 2)))` in **Exec (XCL)**. Rather than opening another window, the stepper prints `(MUSEUM-DOUBLE (+ 1 2)) :` inline in the same Exec and waits for single-character commands. Press these three keys one at a time, **without pressing Return**:

- **Space** echoes `Step`, descends into the call, and prompts at the argument subform `(+ 1 2) :`.
- **n** echoes `next`, evaluates `(+ 1 2)` without stepping inside `+`, prints `= 3`, and pauses at the function body's `(+ N N) :`.
- **f** echoes `finish`, turns stepping off for the remainder of the evaluation, prints `= 6`, and returns `6` to the Exec prompt.

This witnesses stepping through an interpreted function body, not stepping compiled instructions. In the pinned [`CMLSTEP`][step-source] source, **d** enters the debugger and `^` aborts, but neither key was exercised from the stepper in this run.

## Add behavior around a scratch function

**Runtime observation.** In **Exec (XCL)**, wrap the scratch function with a `:before` action that reports its argument list, verify the wrapper fires, remove it, and confirm normal behavior returns:

```lisp
(xcl:advise-function 'museum-double
                     '(format t "~&Before: ~S~%" xcl:arglist)
                     :when :before)
(museum-double 7)
(xcl:unadvise-function 'museum-double)
(museum-double 8)
```

`(xcl:advise-function ...)` returned `(MUSEUM-DOUBLE)`. Calling `(museum-double 7)` printed `Before: (7)` in **Exec (XCL)** and then returned `14`. After `(xcl:unadvise-function 'museum-double)` (returning `(MUSEUM-DOUBLE)`), `(museum-double 8)` returned `16` with no `Before:` line.

`XCL:ARGLIST` is the argument list passed into advice on a Common Lisp function, not a lexical reference to the target function's parameter `N`. Although this example only prints a message, advice runs arbitrary Lisp code you supply and can alter behavior rather than merely observing it. Do not experiment with advice on system functions.

## What the manuals and implementation establish

Keeping primary manuals, pinned source code, and live runtime behavior distinct clarifies where modern Medley matches historical Interlisp-D documentation and where it differs:

- **Historical manuals.** Xerox's [*Interlisp-D: A Friendly Primer*][primer] (ch. 14, §§14.4–14.6) teaches Interlisp's `(BREAK functionname)` and `(UNBREAK functionname)` forms, a middle-button debugger menu, and **OK** to continue. It instructs the reader to select **BT** to open a backtrace; in the pinned `full.sysout` run, the backtrace pane was already attached on entry. Do not type the Primer's unqualified `BREAK` form in **Exec (XCL)** expecting function-breaking semantics: this walkthrough uses `XCL:BREAK-FUNCTION` on a named function, not `CL:BREAK`, which breaks immediately where evaluated. Xerox's [*Lisp Release Notes, Medley Release 1.0*][medley-notes] (Common Lisp/Interlisp-D Integration, ch. 15, §§15.1–15.2, pp. 3-13–3-15) notes that Lyric decoupled `TRACE` from `BREAK0`, specifies that advice on Common Lisp functions inspects `XCL:ARGLIST` rather than named parameters, and records the removal of `BREAKIN`/`UNBREAKIN`. Accordingly, the Primer's editor-break instructions are not an alternate tested route in this release.
- **Breakpoint and debugger (pinned source, Medley `635f9f8f`).** [`BREAK-AND-TRACE`][break-install] installs the breakpoint wrapper; [`DEBUGGER`][debug-menu] constructs a native `IL:CREATEW`/`IL:WINDOWPROP` debugger terminal and its middle-button `IL:MENU`. On entry, the [auto-backtrace branch][debug-autobt] attaches the stack pane automatically without selecting **BT**. Its [command definitions][debug-commands] separate `OK` (for a breakpoint, evaluate the pending form if needed and continue), `RETURN` (supply evaluated replacement values), and `^` (abort via `IL:ERROR!`). Other conditions expose different recovery paths; **OK** is not a general promise that any error can be resumed safely.
- **Trace and step (pinned source).** [`BREAK-AND-TRACE`][trace-window] defines the default `*Trace-Output*` window to open on first output and streams entry/exit records through `*TRACE-OUTPUT*`, collecting and returning the underlying values without entering the debugger. [`CMLSTEP`][step-source] binds `*EVALHOOK*`, directs step I/O to `*QUERY-IO*` (which stayed on **Exec (XCL)** even while **`*Trace-Output*`** remained open), and reads single-key commands through `IL:ASKUSER`.
- **Advice (pinned source).** [`ADVISE`][advise-source] installs and removes advice wrappers, while its [wrapper builder][advise-wrapper] supplies `XCL:ARGLIST` for Common Lisp definitions and composes before, around, and after forms. Only the before-and-remove path ran here. Crucially, `XCL:ADVISE-FUNCTION` calls `XCL:UNBREAK-FUNCTION` on the target before installing advice; do not infer from this sequential exercise that breakpoints and advice stack independently.
- **Shipped build record and UI substrate.** The release's `lisp.dribble` records loading `CMLSTEP.LCOM`, `DEBUGGER.DFASL`, `BREAK-AND-TRACE.DFASL`, and `ADVISE.DFASL`; this live session establishes reachability in the tested `full.sysout`, not in every shipped sysout profile. The debugger, backtrace, and trace windows run on native Interlisp window, menu, and TTY primitives—not CLIM. Maiko's [X11 bitmap transfer (`clipping_Xbitblt`)][maiko-x11] copies guest display bits to X11 rather than implementing these commands.

## Runtime identification and limits

**Session and isolation.** Session `debug-t13x`, generation `000001-4a8cdfc06478`, captured `2026-12-13` UTC (`04:52:12`–`04:54:08 UTC`) against pinned Linux x86-64 release [`medley-261130-635f9f8f_260319-9259716e`][release] (Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57`, Maiko `9259716e9a797fefcdb59b6418b00f434c48dc40`), schema-2 `sysout=full` (`sysout_evidence=verified-launch-plan`). The selected X11 client window was `Medley` (window ID `2097153`, `1222 × 822` at `(0,0)` on screen `0`); all coordinates below are relative to that window. The recorded launch plan used Bubblewrap `0.12.0` with separate user, PID, IPC, network, and UTS namespaces, a read-only release mount, and private writable guest state (launch-plan evidence, not a separate kernel trace). The private Xvfb server (`1280 × 960 × 24`, no TCP listening) rejected cookie-free connections, advertised XTEST, and did not advertise MIT-SHM.

**Host tools and release artifacts.** Host Linux x86-64 kernel `7.3.0`, Python `3.14.8`, Xorg Xvfb `21.1.24`, Bubblewrap `0.12.0`, `xdotool` `4.20260303.1`, `xdpyinfo` `1.4.0`, and ImageMagick `7.1.2-35`. Script SHA-256 digests: harness `medley-computer-use.py` `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce` (`40,320` bytes), launcher `run.py` `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`, and `fetch.py` `2ec9f5237d5dea21891c48e1f51ee8e5c1f7d53615457791f7ae2b268d385358`. Full tool, library, and command records remain in the session's `run.json` and capture sidecars.

| Release member | Bytes | SHA-256 |
| --- | ---: | --- |
| Linux x86-64 full release archive | 183306570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `full.sysout` (unchanged after run) | 11510272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `MEDLEYDIR-INIT.LCOM` | 2489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |
| Maiko `ldex` | 1285520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |

**Input sequence and witness captures.** The run logged 29 input intents paired with 29 `dispatched` XTEST outcomes (sequences `1`–`58`; `dispatched` records host XTEST delivery, not guest interpretation). Actions executed in order: left-click `(156,300)` in **Exec (XCL)**; baseline `defun`, call, `xcl:break-function`, and breaking call; middle-button down at `(110,430)`, pointer move to `(124,384)` while held, and middle-button up at `(124,384)` as separate actions; second breaking call with `RETURN 99` + Return; third breaking call with `^` + Return, then `xcl:unbreak-function` and verification call; `trace`, call, `untrace`, and call; `step` followed by single keys `space`, `n`, and `f`; `xcl:advise-function`, call, `xcl:unadvise-function`, and call; and finally `(il:logout)`.

Only the held **BREAKPOINT** menu (`0004-debugger-ok-menu.png`, cropped to [`debugger-breakpoint-ok-menu.png`](../assets/medley-screenshots/index.md#debugger-breakpoint-ok-menu)) is published. No secondary trace, step, or advise still is approved or needed for this article; all uncropped `1222 × 822` witness captures stay local in the ignored harness tree. Local witness identifiers (not published files) and digests (pixel digests hash decoded RGB8 row-major bytes without alpha):

| Local harness capture | Bytes | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | ---: | --- | --- |
| `0004-debugger-ok-menu.png` | 6937 | `a410df23b89ceae8befd1722214fc4a7b07f8bf880da73ff167c238f76924627` | `f25e5668e15e58327cd5253b42ff915cf128c2e1ad16118d5fe09e148045ea21` |
| `0009-debugger-unbreak.png` | 5152 | `79ace50f1549cfb4f5e54b8e5cf40ba29fd8f6052d7bfbbd4e3d39ee339a4791` | `e69f4ebac28b2d8f9163173714990d982776ca6f968abb7c9c5ee4385715c20a` |
| `0011-trace-removed.png` | 5228 | `3ab743690897dd3cb602067e0c01cd537a63f4e8fded7f4fedac0b9b888180cc` | `ce7f4d9ed237da3c2a729d7950182a709dc02270e34bf7ba78b857a1a7d24099` |
| `0015-step-finish.png` | 5311 | `0f5bbd0e2ddcbefc9c9a0a98a28f8abedb91e7b53cada551876296f778d651b2` | `c87857aa7e29ba5ce33fb3bbf7a1f688825a37f98278ecdf919e96b293fa5471` |
| `0017-advice-removed.png` | 5664 | `91e190c3090c32bfd9295d4bc413e81512d3f1e37db662542e52b88e1f452c47` | `af8f7f3ad498e3637189acf25b5cef4e740a67eeff29b45106fd25ddcee81b92` |

**Shutdown.** After `(il:logout)`, `wait` observed natural wrapper exit (`termination_reason=launcher_exited`, launcher return code `0`, `guest_exit.kind=natural_wrapper_exit`, `direct_status_observed=false`; the harness did not directly observe a separate Maiko exit status). Xvfb returned `0` after teardown `SIGTERM`, no tracked processes remained, and a subsequent `stop` was idempotent. Recorded flags: `forced_stop=false`, `wrapper_kill_escalated=false`, `state_may_be_incomplete=false`, `guest_save_verified=null`, and `guest_persistence_verified=false`. Private `lisp.virtualmem` (`11586560` bytes, SHA-256 `31fa426dfa34b4fd8d1043c17eefde81f6bafd97948d75e25b79d33d3ca1eaab`) was present afterward, not resumed or independently verified for guest persistence.

**Scope and open questions.** No blocker prevented any of the four basic workflows. Untested here: debugger stack-frame selection, restartable errors, nested breaks, conditional or call-site-specific (`:IN`) instrumentation, concurrent traces, compiled-function stepping, advice composition and ordering (`:AROUND`, `:AFTER`, priorities), and historical Interlisp-D or Medley images. This page is a runnable guided stop and runtime-evidence dossier, not a complete input-binding inventory or a compatibility specification.

Last verified: 2026-12-13.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[primer]: https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/198510_Koto/3102300_Interlisp-D_A_Friendly_Primer_Nov86.pdf
[medley-notes]: https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/198809_Medley_1.0/400006_Lisp_Release_Notes_Medley_Release_1.0_Sep88.pdf
[break-install]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/BREAK-AND-TRACE#L410-L558
[debug-menu]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/DEBUGGER#L405-L507
[debug-autobt]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/DEBUGGER#L187-L239
[debug-commands]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/DEBUGGER#L1365-L1424
[trace-window]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/BREAK-AND-TRACE#L61-L114
[step-source]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLSTEP#L34-L107
[advise-source]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/ADVISE#L195-L280
[advise-wrapper]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/ADVISE#L511-L532
[maiko-x11]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xbbt.c#L29-L83
