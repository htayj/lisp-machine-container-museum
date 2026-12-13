---
type: Artifact Analysis
title: MasterScope program analysis in Medley
description: Cross-reference a pair of live Lisp definitions, observe automatic update after redefinition, and distinguish MasterScope from Exec and the display editors it can call.
tags: [medley, interlisp, masterscope, program-analysis, dedit, sedit]
timestamp: 2026-12-13T05:55:00Z
---

# MasterScope program analysis in Medley

**MasterScope** is Medley's static program analyzer and cross-reference
database: it inspects Lisp definitions as structured code and answers questions
about who calls whom, without executing the functions being studied. On a fresh
boot of the museum's [pinned Medley `full.sysout`][release]—a *sysout* is a
saved Lisp virtual-memory image—MasterScope is already loaded and ready behind
the `.` command in `Exec (XCL)`.

In the museum's live `full.sysout` session, MasterScope analyzed two scratch
Common Lisp functions, reported `MUSEUM-ROOT` as a caller of `MUSEUM-LEAF`,
dropped that caller edge automatically after `MUSEUM-ROOT` was redefined, and
reported `(CONS)` as the new callee. The operator ran no second `ANALYZE` and
never called either function.

That workflow crosses four distinct layers of the Medley workbench that are
easy to conflate from historical summaries alone:

| Workbench layer | Role in this workflow | Observed status on pinned `full.sysout` |
| --- | --- | --- |
| **Exec (`Exec (XCL)`)** | Native Interlisp command window where expressions and `.` line commands are typed | Open at boot in package `XCL-USER` with readtable `XCL`; dispatches `.` and `? .` |
| **MasterScope** | Static cross-reference parser, analyzer, and relation database | Preloaded at boot; answered `. ANALYZE`, `. WHO CALLS`, `. WHO DOES … CALL`, and `. EDIT` without a `LOAD` |
| **SEdit** | Active graphical structure editor for Lisp definitions | Default editor (`(il:editmode)` returned `SEDIT:SEDIT`); opened by `. EDIT MUSEUM-ROOT` |
| **DEdit** | Older display structure editor superseded by SEdit in Lyric (1987) | Present on disk (`medley/library/DEDIT.LCOM`), **not** loaded at boot (`IL:DEDITL` and `IL:DEDITIT` unbound) |

These conclusions apply to the pinned Linux x86-64 `full.sysout` release and
the inspected source revision; they do not establish whole-image completeness,
behavior on `lisp.sysout` or historical Xerox D-machines, or every branch of
MasterScope's query grammar.

## Watch a call disappear

**Runtime observation (2026-12-13 UTC).** Start a fresh `full` session through
the [Medley Xvfb computer-use harness](runtime.md) and left-click inside the
boot `Exec (XCL)` window to give it the guest keyboard (status line:
`Pkg XCL-USER:  Rdtbl XCL  Tty EXEC`). Enter the seven lines below in order.
Each `.` command is submitted with `Return`. Parenthesized `DEFUN` forms can
evaluate immediately when their closing `)` arrives; the recorded run also sent
`Return` after each form, which simply redisplayed the next prompt number.

```text
(defun museum-leaf (x) (list x))
(defun museum-root (x) (museum-leaf x))
. ANALYZE (MUSEUM-ROOT MUSEUM-LEAF)
. WHO CALLS MUSEUM-LEAF
(defun museum-root (x) (cons x nil))
. WHO CALLS MUSEUM-LEAF
. WHO DOES MUSEUM-ROOT CALL
```

Watch how MasterScope responds step by step:

1. **Initial analysis (`5>`).** `. ANALYZE (MUSEUM-ROOT MUSEUM-LEAF)` printed
   two progress dots (`. .`)—one for each analyzed definition.
2. **Inbound caller query (`6>`).** `. WHO CALLS MUSEUM-LEAF` returned
   `(MUSEUM-ROOT)`.
3. **Redefinition (`7>`).** Replacing `MUSEUM-ROOT` with `(cons x nil)` printed
   `New FUNCTIONS definition for MUSEUM-ROOT.` and returned `MUSEUM-ROOT`.
4. **Automatic refresh on query (`8>`).** Repeating `. WHO CALLS MUSEUM-LEAF`
   with **no second `ANALYZE`** printed one progress dot (`.`) as MasterScope
   reanalyzed the changed caller, then returned `NIL`.
5. **Outbound cross-check (`9>`).** `. WHO DOES MUSEUM-ROOT CALL` returned
   `(CONS)`.

Both versions of `MUSEUM-ROOT` return the same one-element list for any input
`x`, yet the second definition no longer calls `MUSEUM-LEAF`. MasterScope is
examining the structure of the definitions, not comparing return values or
tracing runtime execution. Here `NIL` means no analyzed caller in the database
matches the query—not a proof that `MUSEUM-LEAF` has no callers anywhere in the
Lisp image.

![MasterScope returns MUSEUM-ROOT as a caller, then no caller after redefinition, and reports CONS as MUSEUM-ROOT's call.](../assets/medley-screenshots/masterscope-refreshed-callers.png)

*Runtime observation, pinned `full.sysout` (2026-12-13): after redefining
`MUSEUM-ROOT`, the same `WHO CALLS` query returns `NIL` without another
`ANALYZE`, and the outbound query now returns `(CONS)`. This scratch case does
not establish whole-world analysis completeness. Medley interface credited to
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors
and respective rights holders; no endorsement or affiliation is implied. This
crop is reproduced for research under
[documented U.S. fair use](../screenshot-publication-rights-review.md#medley-masterscope-refreshed-callers),
with full capture provenance in the
[curated Medley screenshot catalog](../assets/medley-screenshots/index.md#masterscope-refreshed-callers),
and is excluded from repository-wide software and content licenses.*

**Comparison with primary manuals.** Venue's
[*An Introduction to Medley, Release 2.0*][intro] (chapter 18, p. 18-1)
documents the `.` command followed by a space, `ANALYZE FNS ON …`, the progress
dots, and both directions of the call query. That 1992 introduction describes
loading MasterScope explicitly before use; on this pinned `full.sysout` boot,
MasterScope was already resident and answered without a `LOAD`. Xerox's
[*Interlisp Reference Manual*, chapter 19][irm] (§19.6) documents the
file-package and editor change-notification mechanism that schedules reanalysis
on a later MasterScope command. Rather than loading and analyzing a named
file's functions as in the introductory walkthrough, the experiment above
exercises two in-memory Common Lisp `DEFUN` forms.

## From a definition to a relation

**Pinned source (Medley `635f9f8f`).** Reading the implementation shows why a
single analysis pass answers queries in both directions—and why redefining
`MUSEUM-ROOT` invalidated the stale link before the next answer printed:

1. **Boot loadup and `.` entry.** The [`LOADUP-FULL`][full] build script
   includes `MSANALYZE`, `MSPARSE`, and `MASTERSCOPE`. [`MSPARSE`][parser]
   registers `.` with `DEFCOMMAND` and passes its argument tokens to
   `MASTERSCOPE`; the [command interpreter (`MSINTERPRET`)][interpret] parses
   the sentence, resolves the target set, and calls `UPDATEFN` for each member.
2. **Common Lisp definition support.** [`MSCOMMON`][common] registers the
   Common Lisp `FUNCTIONS` definition type with MasterScope, supplying its
   definition getter and change hook. The getter extracts and converts a
   `DEFUN` into a form the analyzer can walk.
3. **Symmetric forward and inverse storage.** [`MSUPDATE`][analyze] walks the
   definition with `ALLCALLS` to extract call and related relations.
   [`MSSTOREDATA` and `STORETABLE`][tables] replace the function's forward
   relation entries, maintain inverse links, and remove stale inverse links
   left behind by an earlier definition. Because forward and inverse tables stay
   synchronized, the same analyzed pair answers both `WHO CALLS` and
   `WHO DOES … CALL`.
4. **Deferred invalidation via the file package.** The live Lisp definition and
   MasterScope's database are separate structures. When Common Lisp saves a new
   definition, the [definer (`%DEFINE-TYPE-SAVE-DEFN`)][definer] prints the
   `New FUNCTIONS definition for …` notice and notifies
   [`MARKASCHANGED`][filepkg] in the file package—Interlisp's system-wide
   change tracker for definitions. [`MSINIT`][tables] registers `MSMARKCHANGED`
   as a file-package hook; the [hook][mark] marks the changed definition as
   needing reanalysis rather than reanalyzing it immediately.
5. **Reanalysis on the next query.** Before solving a question, MasterScope
   calls [`CHECKFORCHANGED`][check], which reanalyzes affected entries—including
   the global changed set for applicable queries—before answering. That matches
   the single progress dot emitted just before `NIL` at prompt `8>`.

Keep the evidence classes distinct: the source explains the hook and
table-update path that makes automatic refresh possible, whereas the
`t13q-mscope` screenshot above witnesses only the visible before-and-after
answers in `Exec (XCL)`. A separate follow-up conformance witness (`MS-INDEX` in
the [Medley development tools specification](development-tools-reimplementation-specification.md#masterscope-parse-refresh-answer-or-hand-off))
subsequently probed MasterScope's internal tables directly around `DEFUN`,
confirming three distinct states without invoking the function body:

- **Stale raw tables with pending flag after `DEFUN`:** At the sampled boundary
  after `DEFUN` replaced the caller, raw relation lookup still returned the
  **old** edges alongside a non-null pending-reanalysis flag (confirming
  reanalysis had not run eagerly at that point, without claiming that only a
  later command can ever trigger refresh).
- **Explicit `. REANALYZE <name>`:** Updates both forward and inverse edges
  immediately and clears the pending flag.
- **Explicit `. FORGET <name>`:** Removes the function's indexed forward and
  inverse edges without undefining the live Lisp function.

## Exec input and the editor handoff

**UI substrate (native Medley/Interlisp, not CLIM).** MasterScope's query
interface lives inside Medley's native window and Exec machinery, not CLIM.
[`CMLEXEC`][exec] creates an Exec window with `CREATEW`, attaches a guest Lisp
process and TTY stream, reads command lines, and resolves named commands in
Exec command tables. On the host, Medley's entire guest desktop renders inside
one Maiko X11 client window whose pinned [event loop][maiko-event] and
[screen blit][maiko-blit] call Xlib directly. The enclosing X window is not a
CLIM application frame.

**Input model and observed bindings.** The leading `.` at an Exec prompt is a
**line command**, not a modal prefix key or dedicated application keymap:

- **Inherited Exec input:** left-click inside `Exec (XCL)` to direct the guest
  TTY, plain text entry, and `Return` to submit command lines.
- **Observed MasterScope command words after `.`:** In `t13q-mscope`, `ANALYZE`
  (with a function set), `WHO CALLS` (with a single callee),
  `WHO DOES … CALL` (with a caller), and `EDIT` (with an item to edit). A
  separate follow-up conformance run (`MS-GRAMMAR` in the
  [Medley development tools specification](development-tools-reimplementation-specification.md#masterscope-parse-refresh-answer-or-hand-off))
  additionally verified:
  - **Bare `.`** prints usage advice and remains at `Exec (XCL)` rather than
    entering a persistent subshell.
  - **`. REANALYZE <name>`** and **`. FORGET <name>`** manage index entries
    explicitly without calling or undefining the function.
  - **`. WHO CALLS <name> OUTPUT <filename>`** writes both the echoed query
    line and the resulting caller list to the named scratch file.
  - **Direct `IL::MASTERSCOPE` query variants (not typed Exec `.` lines):**
    `(WHO CALLS (<callee>))` with a **singleton** target list returned both
    callers (not a multi-target list test), and `WHO DO <name> CALL` and
    passive `WHO IS CALLED BY <name>` matched the forward query via direct
    `IL::MASTERSCOPE` evaluation.
  - **Direct `MSPARSE` extra-tail rejection:** An extra trailing nonsense word
    was rejected in a trapped direct `MSPARSE` call (distinct from
    `t13q-mscope`'s Exec line-reader missing-relation check).
- **Inherited Exec help and parse recovery:** typing `? .` queried Exec command
  documentation and printed `Masterscope query (COMMANDS)`. Submitting a
  malformed sentence, `. WHO MUSEUM-LEAF`, printed
  `Sorry, couldn't parse that!` and returned cleanly to the next Exec prompt.
- **Scope boundary:** on the inspected read/analyze/query path, MasterScope
  creates no window, keymap, mouse menu, or menu accelerators of its own. The
  subset grammar, test summaries, and replay/provenance records live in the
  [Medley development tools specification](development-tools-reimplementation-specification.md#follow-up-cases-run-c),
  while raw guest exports and captures stay local in ignored session trees,
  rather than being duplicated here. The [1992 introduction][intro] (p. 18-2)
  describes `SHOW PATHS` and graph-node interaction via Grapher, which neither
  study exercised.

**Editor handoff (`. EDIT` → SEdit).** MasterScope's [`EDIT` branch][interpret]
calls [`MSEDITF`][msedit] for a bare analyzed name, which delegates through
Interlisp's standard `EDITF`/`EDITE` interface rather than hard-coding a DEdit
window. To verify which editor was actually active in this `full.sysout` boot,
the session evaluated:

```lisp
(list (fboundp (find-symbol "DEDITL" "IL"))
      (fboundp (find-symbol "DEDITIT" "IL"))
      (il:editmode))
```

It returned `(NIL NIL SEDIT:SEDIT)`. Testing `IL:DEDITL` and `IL:DEDITIT`
matters because those are real entry points in the [DEdit source][dedit-hooks];
an earlier readiness check on the bare symbol `IL:DEDIT` alone could not prove
whether the DEdit module was loaded.

Entering `. EDIT MUSEUM-ROOT` printed `MUSEUM-ROOT :` in `Exec (XCL)` and
invoked Medley's inherited [interactive region selector][region] to place the
editor window. After exploratory placement attempts—a fast sweep left the
region outline pending—a left-button hold of roughly 1.5 seconds and release at
the target corner accepted the region. A window titled
`SEdit MUSEUM-ROOT Package: XCL-USER` opened with the guest TTY and displayed
`(DEFUN MUSEUM-ROOT (X) (CONS X NIL))`. Pressing `Ctrl+X` invoked SEdit's
`Done` command (an SEdit binding, not a MasterScope binding) and returned
control without modifying the function. For a witnessed SEdit edit that changes
and commits a live definition, see
[SEdit and TEdit editor workflows](editor-workflows.md).

**DEdit on disk and in Medley history.** In the pinned source, DEdit installs
its `Definition-for-EDITL` and related editor-mode properties on `DEDIT`, and
its [menu table][dedit-menu] and [window code][dedit-window] implement a native
Medley display editor—again not CLIM—with commands such as `Replace`, `Undo`,
and `Exit`. Xerox's June 1987 [Lyric release notes][lyric] record the
historical transition in which SEdit became the standard display structure
editor and DEdit moved into the library; see
[historical release profiles](historical-release-profiles.md).

Both compiled artifacts ship in the pinned distribution, with distinct runtime
roles:

- `medley/library/DEDIT.LCOM` — 47,770 bytes, SHA-256
  `3324bede720be5ce36ba3d5635aa3be7d2ad25e9e1cd49e1c5951710cdd233f4`; present on
  disk, neither loaded at boot nor manually loaded in this session.
- `medley/library/MASTERSCOPE.DFASL` — 70,943 bytes, SHA-256
  `9d3ba3c4989f0cc8653268a03c8b6ccdf3ed39ba324fb62d1f8ee252b5829e2a`; present on
  disk, while the live MasterScope functions exercised here came directly from
  the `full.sysout` boot image rather than a separate load during the test.

## Evidence record and limits

- **Release profile:** Linux x86-64 release
  [`medley-261130-635f9f8f_260319-9259716e`][release]; Medley source
  `635f9f8fa16766529d24b1d09987369b2bdfcc57`, Maiko source
  `9259716e9a797fefcdb59b6418b00f434c48dc40`. Release archive
  `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` (183,306,570
  bytes, SHA-256
  `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`), cold
  read-only `full.sysout` (11,510,272 bytes, SHA-256
  `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b`, unchanged
  after shutdown), `MEDLEYDIR-INIT.LCOM` (2,489 bytes, SHA-256
  `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034`), and Maiko
  `ldex` (1,285,520 bytes, SHA-256
  `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc`).
- **Session and isolation:** `t13q-mscope`, generation `000001-9884ed2fedcd`,
  started with
  `python3 scripts/medley-computer-use.py start t13q-mscope --sysout full`.
  Harness `medley-computer-use.py` (40,320 bytes, SHA-256
  `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`), launcher
  `run.py` (13,832 bytes, SHA-256
  `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`), and
  `fetch.py` (4,075 bytes, SHA-256
  `2ec9f5237d5dea21891c48e1f51ee8e5c1f7d53615457791f7ae2b268d385358`). Host
  environment: Linux x86-64 kernel 7.3.0, Python 3.14.8, Xvfb 21.1.24,
  Bubblewrap 0.12.0, xdotool 4.20260303.1, xdpyinfo 1.4.0, ImageMagick
  7.1.2-35. Verified launch plan (`sysout_evidence=verified-launch-plan`):
  private no-TCP Xvfb (`:964`, `1280 × 960 × 24`, cookie enforced, XTEST
  advertised, MIT-SHM absent), Bubblewrap user/mount/PID/IPC/network/UTS
  isolation with read-only release and private writable guest state, and no
  external network (launch-plan evidence, not a separate kernel trace). Capture
  window `Medley`, ID `2097153`, `1222 × 822` at `(0,0)` on screen 0.
- **Ordered action intents (client coordinates; every odd intent `[1]`–`[75]`
  has a matching even `dispatched` XTEST outcome `[2]`–`[76]`):**
  left-click `(60,300)` `[1]` to focus `Exec (XCL)`; readiness probe `[3, 5]`
  evaluating `(list (fboundp (find-symbol "MASTERSCOPE" "IL")) (fboundp (find-symbol "DEDIT" "IL")))`
  (`(T NIL)`); the seven lines in [Watch a call disappear](#watch-a-call-disappear)
  in `type`/`Return` pairs `[7–33]`; the DEdit/editor-mode probe, `? .` help
  check, and malformed `. WHO MUSEUM-LEAF` command `[35–45]`; `. EDIT MUSEUM-ROOT`
  `[47, 49]`; exploratory region-placement inputs—left-click `(265,500)` `[51]`,
  move and left-down at `(620,250)` `[53, 55]`, move, left-up, and left-click at
  `(1110,550)` `[57, 59, 61]`, middle-click `(660,310)` `[63]`, and right-click
  `(1100,530)` `[65]`; left-down, ~1.5-second hold, and left-up at `(1100,530)`
  `[67, 69]` accepting the SEdit window region; `Ctrl+X` `[71]`; left-click
  `(250,300)` `[73]`; and `(IL:LOGOUT)` `[75]`.
- **Shutdown record:** launcher exited naturally (`termination_reason=launcher_exited`)
  at `2026-12-13T04:51:48.079Z`, return code `0` (`term_sent=false`,
  `forced_kill=false`); Xvfb returned `0` after teardown `SIGTERM`. No live
  tracked processes remained, with `forced_stop=false`,
  `wrapper_kill_escalated=false`, `state_may_be_incomplete=false`,
  `guest_exit.kind=natural_wrapper_exit` (`direct_status_observed=false`),
  `guest_save_verified=null`, and `guest_persistence_verified=false`. Private
  `lisp.virtualmem` (11,580,416 bytes, SHA-256
  `e2c2262378b381316f6b4bd56832913906e52d74602153781c0d1e085cf94e73`) was
  present afterward and was not resumed; direct Maiko exit status and
  save/resume were not separately verified. Final `run.json` SHA-256
  `53de8f1d1e1a6034b4d12c4393cd53da06a6cbdff95b91febe1fd31edb04ab8a`;
  `actions.jsonl` SHA-256
  `8a4383a8a22fa66e765c343a71f8474cd38154dc061bdec94f9b7284f82881c2`.

**Published excerpt vs. local raw captures.** All full `1222 × 822` captures
remain unpublished in the private harness session. Only one narrow, native-scale
[reviewed crop](../assets/medley-screenshots/index.md#masterscope-refreshed-callers)
is published above: `masterscope-refreshed-callers.png` (`300 × 193`, 1,340
bytes, PNG SHA-256
`68039007e27890515dd038bfcf0fdf626dd6eaaf945a2452e075b50d8985cbbf`, RGB8 pixel
SHA-256 `8a652e1e857763bbc1f7b377fddc955e143cba03f9aa8255b88e46ecd8d8bcdd`),
cut from `0003-updated-query.png` after action outcome `[34]`. The SEdit
handoff and help/parse-error captures remain local evidence; establishing the
cross-reference refresh does not require publishing an interaction sequence.

| Unpublished raw capture (`1222 × 822`) | Bytes | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | ---: | --- | --- |
| `0002-initial-query.png` | 5,616 | `0b5f1f04afd968119c205da460e989f6f3dcde11084580f5e7b3d396c23a0800` | `96f6d4fc1c047c02ae6fb43207caaefce836d798f2cc98a53f3968a602d921be` |
| `0003-updated-query.png` | 4,908 | `33558585610bdfade57ecc77fd2600c0195d00a242bffd831eee727b70af749c` | `25eb4198fcbfe472bf8368568a49a7ae7e2f20897b856f8f83beb0863147c21c` |
| `0004-bindings.png` | 5,287 | `5ec6617215a800265bcadbecff36b386495c85409f173995b9f6fac139d291c2` | `335686d702d792271d680aebf55107e53ecbcc9e01be54177081665e4f6ba681` |
| `0011-edit-hold.png` | 5,942 | `fa974af466a3905f9e96ad0f7c91fc6ac7c8532f068459a87e72b92f30e961b7` | `5a0ea5db824fe32c4820ed8ed151aca7fd8ab84274410dc1150a9f460cd14f38` |

**Open points.** This article is not a complete MasterScope command-language
specification or a DEdit specification (for the normative subset contract,
follow-up `MS-GRAMMAR`/`MS-INDEX` result summaries, and summarized session
provenance and digests, see the
[Medley development tools specification](development-tools-reimplementation-specification.md#known-unknowns-and-closure-probes);
raw guest exports and captures remain local).
File-based analysis sets, compiled-only definitions, indirect or higher-order
calls, deletions and undo, custom synonyms/type aliases, database save and
resume, Grapher `SHOW PATHS` output, and selecting DEdit after explicitly
loading `DEDIT.LCOM` remain unexercised. The runtime witnesses cover automatic
and explicit refresh following Common Lisp `DEFUN`, not every way a program
definition can change.
Last verified: 2026-12-13.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[intro]: https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/199202_Medley_2.0/An_Introduction_to_Medley_Release_2.0_Feb92.pdf
[irm]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/dinfo/CHAPMASTERSCOPE.TEDIT
[lyric]: https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/198706_Lyric/198706_3102434_Lyric_Release_Notes.pdf
[full]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-FULL#L82-L94
[parser]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MSPARSE#L1487-L1496
[interpret]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L3220-L3395
[common]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MSCOMMON#L45-L130
[analyze]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L276-L342
[tables]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L817-L892
[definer]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLDEFFER#L385-L401
[filepkg]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FILEPKG#L1033-L1046
[mark]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L2411-L2434
[check]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L3562-L3573
[exec]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L448-L552
[maiko-event]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xwinman.c#L181-L237
[maiko-blit]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xbbt.c#L15-L85
[msedit]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L2319-L2358
[region]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/HLDISPLAY#L1070-L1168
[dedit-hooks]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/DEDIT#L149-L183
[dedit-menu]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/DEDIT#L59-L114
[dedit-window]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/DEDIT#L1491-L1566
