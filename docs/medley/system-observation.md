---
type: Runtime Evidence
title: Observing processes and performance in Medley
description: Safe Process Status Window (including dynamic stale/rebuild refresh) and Who-Line inspections, a sampled SPY workload, and a reproduced BREAKDOWN compatibility failure in the pinned full.sysout.
tags: [medley, interlisp, processes, profiling, runtime-evidence]
timestamp: 2026-12-13T06:01:00Z
---

# Observing processes and performance in Medley

Medley exposes several distinct ways to ask what a running Lisp image is doing, and they answer very different questions. In the pinned Linux x86-64 [Medley `full.sysout` release][release], the **Process Status Window (PSW)** inspects guest Lisp processes and their stacks, the **Who-Line** displays live desktop context along the top edge of the screen, and **SPY** samples active Lisp stacks over time. By contrast, the older function-instrumentation profiler **`BREAKDOWN`** is present in the image, yet failed when asked to instrument a scratch function because it passes a handler that Medley's installed `BREAK0` rejects.

| Observation tool | Native role | Observed status in pinned `full.sysout` |
| --- | --- | --- |
| **PSW** (`Process Status Window`) | Lists cooperative guest Lisp processes and opens on-demand stack backtraces | Worked safely: `WHO?` highlighted `EXEC`, `BT` opened `Process backtrace`, attached/parent windows closed independently, and a follow-up synthetic-process probe verified stale marking plus two-stage rebuild on process appearance and voluntary exit |
| **Who-Line** | Live top-edge status bar (`Pkg`, `Rdtbl`, `Tty`, `Dir`, `VMem`, `Time`) with clickable controls | Worked safely: stock descriptor order and all seven `Select readtable` entries verified, preview/outside-cancel left settings unchanged, and border **Close** + `(il::install-who-line-options)` restored the bar |
| **SPY** (`SPY.START` / `SPY.TREE`) | Periodic-interrupt statistical stack sampler displayed via native Grapher | Preloaded and ran: gathered `83` samples on a synthetic loop and opened **`SPY T, 83 samples`** (viewport clipped; no function-node claim) |
| **BREAKDOWN** (`BRKDWN` module) | Legacy per-function instrumentation profiler (`IL:BREAKDOWN` / `IL:BRKDWNRESULTS`) | Present in image, **blocked at install**: `IL:BREAKDOWN` raised `Unexpected BRKFN passed to BREAK0: IL:BRKDWN2` and recorded no statistics |

Keep those roles separate: an open PSW or Who-Line is not a sampling profiler, and seeing a profiling module loaded in a sysout is not proof that its documented manual workflow still executes without modification. For the release-bounded `PT0`/`PT1` lifecycle, input-dispatch trees, and opt-in conformance tests for PSW and Who-Line, see the [Medley Process Status Window and Who-Line reimplementation specification](process-tools-reimplementation-specification.md) ([conformance tests](process-tools-reimplementation-specification.md#conformance-tests)).

**Session setup and safety boundary.** All live steps below ran in a fresh private `full` session through the [Medley Xvfb computer-use harness](runtime.md), without stopping, waking, breaking, or reassigning any guest system process and without invoking SaveVM. Screen coordinates are relative to the harness-selected `Medley` client window (`1222 × 822`). Menu selections used separate pointer-down and pointer-up actions with roughly 200–300 ms pauses after moving onto a target item.

## PSW: inspect the keyboard owner and its stack

**Runtime observation (2026-12-13 UTC).** Hold the right mouse button on the bare desktop background at `(750,270)`, move while held to **PSW** at `(798,250)`, and release there. PSW first prompts for window placement: move the placement outline to `(700,350)` and confirm with left down/up. (In a first attempt that combined motion and right-button release directly with no intermediate move and released at `(788,250)` rather than `(798,250)`, no window opened; the cause of that missed selection was not established.)

The resulting untitled Process Status Window contains two native menus: an upper list of guest Lisp processes (`EXEC`, `\TIMER.PROCESS`, `MOUSE`, `BACKGROUND`) and a lower 3-column × 4-row command grid (visual row-major order: `BT`, `WHO?`, `KILL`; `BTV`, `KBD←`, `RESTART`; `BTV*`, `INFO`, `WAKE`; `BTV!`, `BREAK`, `SUSPEND`). Exercise only the read-only inspection commands:

1. **Select another row, then query keyboard ownership.** Left down/up on **BACKGROUND** at `(808,282)`, then left down/up on **WHO?** at `(805,299)`. **WHO?** shaded `EXEC` in the upper list—identifying the process that currently owns the Lisp keyboard without transferring keyboard ownership to another process (which is what **KBD←** does).
2. **Open a stack backtrace.** Left down/up on **BT** at `(739,300)`. An attached **Process backtrace** pane appeared below the command grid listing frames including `\TTYBACKGROUND`, `TTWAITFORINPUT`, `TTBIN`, `TTYIN`, `EXEC-READ`, and `EXEC`. That stack reflects an interactive Lisp process waiting for terminal input, not a host OS thread list and not a paused debugger breakpoint.
3. **Close the attached pane, then the parent window.** Hold right on the **Process backtrace** title bar at `(762,358)`, move to **Close** at `(796,234)`, and release; the attached pane vanished while the process list remained open. Then hold right over the parent window's blank interior at `(710,244)`, move to **Close** at `(746,243)`, and release; the remaining PSW closed cleanly and left **Exec (XCL)** available.
4. **Verify dynamic stale marking and rebuild (follow-up safe oracle `proc-tools-t157-d`).** In a separate `full.sysout` generation ([`tests/test_medley_process_tools.py`](../../tests/test_medley_process_tools.py)), spawning a disposable synthetic non-system helper process marked the open PSW stale while leaving its saved row list unchanged until clicked. Clicking safely inside the stale window rebuilt PSW with the new leading synthetic process row while preserving the `EXEC` selection. After the synthetic helper exited voluntarily upon seeing a private file marker (never via `KILL`, `SUSPEND`, `WAKE`, `RESTART`, or `BREAK`), a second click rebuilt PSW without the helper row.

![PSW with EXEC shaded above the command grid and an attached Process backtrace listing guest Lisp frames.](../assets/medley-screenshots/psw-exec-backtrace.png)

*Runtime observation, pinned `full.sysout` (2026-12-13 UTC): `WHO?` shaded the `EXEC` process and `BT` opened the attached **Process backtrace** below the command grid. These are guest Lisp frames, not host OS threads or a paused debugger breakpoint. Medley interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and respective rights holders. Reproduced for scholarship under U.S. fair use per the [capture-specific rights review](../screenshot-publication-rights-review.md#medley-psw-exec-backtrace); see [capture provenance](../assets/medley-screenshots/index.md#psw-exec-backtrace). No affiliation or endorsement is implied, and this PNG is excluded from repository-wide software and content licenses.*

Do not substitute **KILL**, **BREAK**, **RESTART**, **WAKE**, **SUSPEND**, or **KBD←** on guest system processes during routine observation. **INFO** can invoke a process-defined hook and was not exercised.

**Manual and pinned source.** [*Interactive Programming Tools*, §6.1.6, pp. 308–310][psw-manual] describes the two menus, `WHO?`, and the `BT` backtrace family. Where the manual describes an already-open PSW as "refreshed," the [pinned construction and refresh code][psw-source] (`sources/PROC`) can close the existing window and build a new one (`WHERE=T` reuses its prior location when available). Its [invalidation handler][psw-refresh] shades an active stale view and installs a button callback to refresh on demand—do not mistake PSW for a continuously redrawn host-style monitor. The [dispatch and backtrace code][psw-dispatch] explains why **WHO?** only changes the highlighted row, why **KBD←** is distinct, and why closing the `LOCALCLOSE`-attached backtrace pane leaves the parent window intact. While leading synthetic insertion and removal invalidations are exercised by `proc-tools-t157-d`, same-list refresh callback replay and the `BTV`/`BTV*`/`BTV!` variants remain unexercised.

## Who-Line: preview a live setting without mutating it

**Runtime observation.** On a fresh `full.sysout` boot, the top-edge **Who-Line** displayed six fields: `Pkg XCL-USER:`, `Rdtbl XCL`, `Tty EXEC`, `Dir <state> on {DSK}`, `VMem 17%`, and `Time`. (A *readtable* controls how the Lisp reader parses syntax and characters.)

1. **Preview and cancel a clickable field.** Left down/up over `XCL` at `(399,8)` opened a **Select readtable** pop-up listing `INTERLISP`, `LISP`, `OLD-INTERLISP-FILE`, `OLD-INTERLISP-T`, `ORIG`, `TtyinText`, and `XCL`. Move outside the menu and left down/up at `(610,195)` to dismiss without making a selection; `Rdtbl XCL` remained unchanged.
2. **Close and restore the bar.** Hold right on the Who-Line's lower-right border at `(940,14)`, move to **Close** on the generic window menu at `(974,12)`, and release. The top bar disappeared while **Exec (XCL)** stayed usable. Left-click inside **Exec (XCL)** at `(150,300)` and evaluate `(il::install-who-line-options)`; the Who-Line returned at the top edge even though the expression printed `NIL`.
3. **Verify stock descriptor metadata without mutating settings (`proc-tools-t157-d`).** The follow-up safe oracle read back the six stock Who-Line field handlers, the full 12-entry descriptor registry, and all seven alphabetically sorted `Select readtable` entries, then confirmed preview/cancel left package, readtable, and TTY state unchanged and Close/reinstall restored the active descriptor order. Optional fields, modifier (`Edit`/`Ctrl`) Add/Remove menus, and mutating choices remain unexercised.

**Manual and pinned source.** The shipped [*WHO-LINE* manual][who-manual] documents the clickable status fields—including changing the readtable of the process that currently owns the TTY—along with an Edit/Control modifier menu for adding or removing entries. In [pinned `lispusers/WHO-LINE`][who-source], `INSTALL-WHO-LINE-OPTIONS` creates a native guest window anchored at top-center with per-field callbacks and the [six default entries][who-update]. Its [readtable callback][who-readtable] builds the menu from the live readtable table and mutates the TTY process only if an item is selected. `VMem` reports guest Lisp virtual-memory consumption, not host emulator resident memory; avoid clicking fields with side effects, because the [VMem callback][who-vmem] can initiate a guest save. The modifier menu and field edits were not exercised.

## SPY: sample a bounded synthetic workload

**Runtime observation.** An availability check `(list (fboundp (quote il:brkdwn)) (fboundp (quote il::spy.tree)))` returned `(NIL T)`: SPY was already loaded in `full.sysout` without requiring an extra `LOAD`. Enter each form below on a single line in **Exec (XCL)** (the harness `type` command rejects embedded newlines, and the final closing parenthesis submits each complete form):

```lisp
(defun museum-obs-sum (n) (let ((total 0)) (dotimes (i n total) (incf total (logand i 7)))))
(museum-obs-sum 8000)
(il::spy.tree)
(let ((il::background-yield nil)) (il::spy.start) (unwind-protect (museum-obs-sum 80000) (il::spy.end)))
(il::spy.tree 5)
```

The baseline `(museum-obs-sum 8000)` returned `28000`, and calling `(il::spy.tree)` before any sampling run returned `"no spy samples have been gathered"`. The sampled computation returned `280000`. Evaluating `(il::spy.tree 5)` then prompted for graph placement: move to `(440,660)`, confirm with left down/up, and left-click the graph's exposed title bar at `(590,341)` to bring it to the front. `(il::spy.tree 5)` returned `NIL` and opened a graph window titled **`SPY T, 83 samples`**.

Only a right-edge fragment of the graph (`100`) fell inside the initial viewport. That title establishes that stack samples were gathered, not that `83` is repeatable across runs, that every sample landed inside `MUSEUM-OBS-SUM`, or that a specific function node was identified in this clipped view. Close the graph window later through its title bar's right-button menu (down at `(605,341)`, move and release on **Close** at `(639,341)`). Closing the graph window is distinct from stopping sample collection—`UNWIND-PROTECT` had already called `IL::SPY.END`.

**Manual and pinned source.** Venue's [*An Introduction to Medley, Release 2.0*, ch. 19, pp. 19-1–19-3][spy-manual] introduces `SPY.BUTTON`, `WITH.SPY`, `SPY.TREE`, and reading SPY call graphs. This XCL probe wrote out `SPY.START`, `UNWIND-PROTECT`, and `SPY.END` explicitly rather than relying on the Interlisp `WITH.SPY` macro. In [pinned `library/SPY`][spy-source], the periodic interrupt skips the background case and records frame names by walking stack control links; [`SPY.TREE`][spy-graph] merges samples and filters nodes below the percentage threshold (`5` here). On the VM side, Maiko's [periodic interrupt dispatch (`src/xc.c`)][maiko-interrupt] drives the Lisp-side hook. Accordingly, `83` counts stack samples rather than function invocations or wall-clock milliseconds. The eye-button workflow, graph scrolling, subtree selection, and reading individual call-graph nodes were not exercised.

## BREAKDOWN: loaded in the image, but blocked at BREAK0

**Runtime observation.** While `(fboundp 'il:brkdwn)` returned `NIL` (`BRKDWN` is the module filename, not the user-facing function), `(mapcar (function fboundp) (quote (il:breakdown il:brkdwnresults il:unbreak il::spy.tree)))` returned `(T T T T)`. Using only a throwaway Interlisp function in the private guest:

```lisp
(il:defineq (il::museum-obs-add (lambda (n) (il:plus n 3))))
(il::museum-obs-add 7)
(il:breakdown il::museum-obs-add)
(list (il::museum-obs-add 8) (il:brkdwnresults t))
```

The baseline `(il::museum-obs-add 7)` returned `10`. Calling `(il:breakdown il::museum-obs-add)` printed `Unexpected BRKFN passed to BREAK0: IL:BRKDWN2` and returned directly to the Exec prompt. The follow-up returned `(11 NIL)`: the scratch function still computed normally and no profiling statistics were recorded. Neither a working install/unbreak cycle nor a statistics table was observed, and no attempt was made to continue past the condition or patch the break machinery.

**Manual and pinned source.** The [*Interlisp-D Reference Manual*, "Performance Issues" (`21-PERFORMANCE.TEDIT`)][breakdown-manual] documents `BREAKDOWN`, `BRKDWNRESULTS`, and `UNBREAK` for instrumenting named functions to gather call counts and timing/allocation statistics. In pinned source, [`sources/BRKDWN`][breakdown-source] passes `BRKDWN2` as the fourth (`BRKFN`) argument to `BREAK0`, while [`sources/BREAK-AND-TRACE`][break0] signals a continuable error for any non-`NIL` `BRKFN` other than `BREAK1`—and its continuation falls back to ordinary breakpoint installation rather than installing `BRKDWN2`. That source-level interface mismatch explains the live diagnostic in this pinned release; it does not imply that historical Interlisp-D images with an earlier `BREAK0` fail in the same way.

## UI substrate, runtime provenance, and limits

**UI substrate and shipped build records (native Interlisp, not CLIM).** None of these tools uses CLIM. PSW builds its two-menu viewer with native Interlisp `CREATEW`, `MENU`, `ADDMENU`, and `ATTACHWINDOW`; the Who-Line installs native `WINDOWPROP` button and repaint callbacks; SPY displays its call graph via the native Grapher (`SHOWGRAPH`); and the tested `BREAKDOWN` path surfaced as a native Exec diagnostic rather than a separate profiler window. On the host, Maiko's [X11 bitmap transfer (`clipping_Xbitblt`)][maiko-display] copies the guest display bitmap into a single X11 client window rather than exposing each tool as a separate X client. The release's `lisp.dribble` logs loads of `BREAK-AND-TRACE.DFASL` and `BRKDWN.LCOM`, and `full.dribble` logs `SPY.LCOM` and `WHO-LINE.DFASL`; this run verifies runtime reachability and the `BREAKDOWN` failure boundary in `full.sysout`, not in `lisp.sysout` or `apps.sysout`.

**Session and isolation.** Session `obs-t14c`, generation `000001-33f9c2bfd39d`, ran `2026-12-13T05:08:26.012Z`–`05:11:34.808Z` under schema 2 (`sysout=full`, `sysout_evidence=verified-launch-plan`) against the pinned Linux x86-64 [Medley release][release] (Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57`, Maiko `9259716e9a797fefcdb59b6418b00f434c48dc40`). Selected X11 client window: `Medley` (window ID `2097153`, `1222 × 822` at `(0,0)`, screen `0`). Recorded Bubblewrap `0.12.0` launch plan: read-only release mount, private writable `/state`, and separate user, mount, PID, IPC, network, and UTS namespaces (launch-plan evidence, not a separate kernel namespace trace). Private Xvfb `21.1.24` (`1280 × 960 × 24`): no TCP listener requested, cookieless connections rejected, XTEST advertised, and MIT-SHM not advertised. No host desktop interaction occurred.

**Host tools and mid-run harness revision.** Host: Linux `7.3.0` x86-64, Python `3.14.8`, Xorg Xvfb `21.1.24`, Bubblewrap `0.12.0`, `xdotool` `4.20260303.1`, `xdpyinfo` `1.4.0`, and ImageMagick `7.1.2-35`. Launch recorded [`scripts/medley-computer-use.py`](../../scripts/medley-computer-use.py) SHA-256 `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce` (`40,320` bytes), [`containers/medley/run.py`](../../containers/medley/run.py) SHA-256 `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`, and `fetch.py` SHA-256 `2ec9f5237d5dea21891c48e1f51ee8e5c1f7d53615457791f7ae2b268d385358`. During the run, the working copy of `medley-computer-use.py` changed to SHA-256 `98e925e2b11060686683a2f20b2f5d6894d75cfe282cf023f39b3dfd836629e1` (`44,433` bytes): launch, intents `1`–`39`, and captures `0001`–`0009` used `2a465644...`, while intents `41`–`107` and captures `0010`–`0026` used `98e925e2...`. Every input and capture still went through the harness. Final `run.json` SHA-256: `3235acfd72a603a40ef6d07bf6bffe241f1312bc0eb475ef1b00d04bd3baa91d`; `actions.jsonl` SHA-256: `52c6c431d5c6d3830c89426993c82e8ab49920918ed55c14a7575d20bd73f7c4`.

| Release artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| Linux x86-64 full release archive | 183306570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `full.sysout` (unchanged after run) | 11510272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `MEDLEYDIR-INIT.LCOM` | 2489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |
| Maiko `ldex` | 1285520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| `WHO-LINE.DFASL` | 36676 | `6af9c934c05015cb0d69faeff9e2cb99acedd9b12964948e1f2f2e20054f53ea` |
| `SPY.LCOM` | 23999 | `a35aac112b57cd7561c234b85a536b420125b29d04e5acde541f8e69cb6d9435` |
| `BRKDWN.LCOM` | 11083 | `4d7771282dbf271d9df135999e08fa467f089bf01b59db3fb77dea3e629e8a65` |

**Ordered inputs.** The action log records 54 intents paired with 54 `dispatched` outcomes across sequences `1`–`108` (`dispatched` records host XTEST delivery, not confirmation of guest interpretation): intents `1`–`43` cover PSW opening (including the first missed gesture), `WHO?`/`BT` inspection, and two-stage Close; intents `45`–`63` cover the Who-Line readtable menu, cancel, Close, and reinstall; intents `65`–`85` cover profiler availability, SPY sampling, graph placement, and bring-to-front; intents `87`–`97` cover Exec refocus, binding checks, and the `BREAKDOWN` probe; and intents `99`–`107` cover SPY graph Close and `(il:logout)`.

**Screenshot publication status.** Only the reviewed PSW and backtrace excerpt (`psw-exec-backtrace.png`, cropped from `0006-psw-who-bt.png`) above is published under [the screenshot publication rights review](../screenshot-publication-rights-review.md#medley-psw-exec-backtrace). All nine raw Xvfb captures and JSON sidecars remain unpublished in the ignored local harness session tree, and the Who-Line, SPY, and `BREAKDOWN` captures remain unreviewed and local (**Screenshot TODO:** complete capture-specific rights and crop reviews before publishing any Who-Line, SPY, or `BREAKDOWN` image). The table below records local witness digests (`1222 × 822`, decoded row-major RGB8 pixel hashes without alpha), not published assets:

| Local capture (unpublished) | Bytes | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | ---: | --- | --- |
| `0006-psw-who-bt.png` | 6872 | `d29700d8ddb15c42c8a07c876a7eec8422f12fbffd1e8bbb707b75c2ec0a84cf` | `40a3a6f6277b612d05a6899f84cfe660285923ce0174f7ce05784c7ca02f4416` |
| `0008-psw-backtrace-closed.png` | 5777 | `94e23f9e2f3d0531dc69300a18d715b9f4589340a857c9012144843366685971` | `8a574ba97b15074f0673a7c76573c702032a32f35894fb9a9f262e3d929f7a8d` |
| `0010-psw-closed.png` | 4856 | `4a2d3f8ca9710dbba2467d220b522d6d7a79b2ea0eca4157fc268363c0354cb9` | `8d342ba3961c130fa6fe430f2dcc42fda3e8e76a2b020f214a6c83f97432d8ac` |
| `0011-who-readtable-menu.png` | 5447 | `249055c3c2819d65a2405ac1a6f872fe15676f634a89501f44a683351f794b80` | `65ca06831e50a3c18b75d9dd4808c7e93a2a7d681762a988d37ddd15be3462db` |
| `0014-who-closed.png` | 4356 | `b507a0d15dd366f40972824178ab5851e2289d2c54de49510466a74795846c56` | `33b038c69abc2dacb475fe1052f7480860dbc385742b686203cf0a4a0baa8e28` |
| `0015-who-reopened.png` | 5077 | `e030c5c594954738898f32952cbbc265350b0b78e3478c3c06814c1b94fed00e` | `1b186569f8185f5be6a102483b148adccc9ceeaca28ac19da61e64618cf9785a` |
| `0021-spy-graph-front.png` | 6659 | `8ac0117535e4655b8199d5f348475ad44e6702c05d75b999a3f16f6756e3f580` | `6028fbeef7a1976b50b28f79e928c4fc2cdd8cea555aa4aa2c2a9e0e1a8e6d67` |
| `0024-breakdown-result.png` | 6722 | `b3987ec7f5e8b682cc733501fa20f5142dcb084dc45655f96aea0780338db642` | `27d714460d0c8e9fe104f64c700805c8a8bfb31a5783cf2c94a288c15523c858` |
| `0026-spy-closed.png` | 6398 | `fa3e0c5fca3b33927894091372848030cd0d20313721e1d0a23c37cd877da656` | `5e26c4ef1757a08de4e7aae17469b60268b8e49c05532a3eb9f6c385b2a62429` |

**Shutdown.** After `(il:logout)`, `wait` observed a natural launcher-wrapper exit (`termination_reason=launcher_exited`, launcher return code `0`, `guest_exit.kind=natural_wrapper_exit`, `direct_status_observed=false`; the harness did not directly observe Maiko's exit code). Xvfb exited `0` after teardown `SIGTERM`, and a subsequent `stop` was idempotent. Recorded flags: `forced_stop=false`, `wrapper_kill_escalated=false`, `state_may_be_incomplete=false`, `guest_save_verified=null`, and `guest_persistence_verified=false`. Private `lisp.virtualmem` (`15,790,080` bytes, SHA-256 `1ccdc745ad53632451a8a1095ae7a0509316b22ecefa7cc713bb8afec89b7fd7`) was present afterward, not resumed or independently verified for guest persistence.

**Follow-up safe PSW and Who-Line oracle (`proc-tools-t157-d`).** Session `proc-tools-t157-d`, generation `000001-6049b18769e8` (`2026-12-13 UTC`, schema 2, `sysout=full`, `sysout_evidence=verified-launch-plan`, harness `medley-computer-use.py` SHA-256 `6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a`) recorded 99 input intents with 99 linked `dispatched` outcomes (`actions.jsonl` SHA-256 `52a2bf5ca4e0693683555c171cd49433f8efaa6c940f8be735a79cdeacb07463`; final `run.json` SHA-256 `70c38e3517889a464ea9e831503578784385ecb785390f95583bef29bca3aa31`). After `(IL:LOGOUT)`, `wait` recorded a natural wrapper exit (`termination_reason=launcher_exited`, launcher/Xvfb `0/0`, `forced_stop=false`, `wrapper_kill_escalated=false`, `state_may_be_incomplete=false`, `direct_status_observed=false`), unchanged base `full.sysout`, and an unresumed `11,570,176`-byte private `lisp.virtualmem` (SHA-256 `c6474e9f7ffd596f8cb1e0170cd788dddb417b0cd69afbe633addeb743b2533f`, `guest_save_verified=null`, `guest_persistence_verified=false`). Complete local capture PNG/RGB8 hashes and the opt-in replay command (`RUN_MEDLEY_PROCESS_TOOLS=1 ...`) are cataloged in [preserved-system comparison and artifact identities](process-tools-reimplementation-specification.md#preserved-system-comparison-and-artifact-identities); all new stale/refresh and Who-Line frames remain unpublished locally pending capture-specific rights review.

**Scope and open questions.** This dossier covers only the safe inspections, dynamic synthetic-process PSW invalidation, SPY sampling run, and `BREAKDOWN` diagnostic observed on pinned `full.sysout`; for PSW and Who-Line's bounded reconstruction contract see [the Process Status Window and Who-Line specification](process-tools-reimplementation-specification.md). Untested here: same-list PSW refresh callback replay, zero-TTY/scheduler-off cases, `BTV`/`BTV*`/`BTV!`, `INFO`, and destructive or administrative process controls; Who-Line modifier (`Edit`/`Ctrl`) Add/Remove menus, optional fields, and mutating choices (`Pkg`, `Rdtbl`, `Tty`, `Dir`, `VMem`, `Time`); `SPY.BUTTON`, `WITH.SPY`, graph scrolling, and individual SPY node labels; whether any workaround or alternate Interlisp-D release allows `BREAKDOWN` to collect metrics; and `lisp.sysout` or `apps.sysout` behavior.

Last verified: 2026-12-13 UTC.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[psw-manual]: https://interlisp.org/documentation/2021-interlisp-book-3.pdf
[psw-source]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PROC#L3092-L3166
[psw-dispatch]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PROC#L3176-L3290
[psw-refresh]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PROC#L3291-L3335
[who-manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE.TEDIT
[who-source]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE#L226-L270
[who-readtable]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE#L751-L811
[who-update]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE#L1500-L1805
[who-vmem]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE#L970-L1046
[spy-manual]: https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/199202_Medley_2.0/An_Introduction_to_Medley_Release_2.0_Feb92.pdf
[spy-source]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/SPY#L721-L779
[spy-graph]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/SPY#L610-L648
[maiko-interrupt]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xc.c#L1165-L1188
[maiko-display]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xbbt.c#L29-L83
[breakdown-manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/medley-irm/21-PERFORMANCE.TEDIT
[breakdown-source]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/BRKDWN#L48-L119
[break0]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/BREAK-AND-TRACE#L603-L622
