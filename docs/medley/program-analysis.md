---
type: Artifact Analysis
title: MasterScope program analysis in Medley
description: Cross-reference live Lisp definitions in Exec, observe automatic query refresh and Browser/Grapher SHOW PATHS invalidation and click-to-redraw, and distinguish MasterScope from SEdit and on-disk DEdit.
tags: [medley, interlisp, masterscope, program-analysis, browser, grapher, dedit, sedit]
timestamp: 2026-12-13T08:00:00Z
---

# MasterScope program analysis in Medley

**MasterScope** is Medley's static program analyzer and cross-reference
database: it inspects Lisp definitions as structured code and answers questions
about who calls whom, without executing the functions being studied. On a fresh
boot of the museum's [pinned Medley `full.sysout`][release]—a *sysout* is a
saved Lisp virtual-memory image—MasterScope is already loaded and ready behind
the `.` command in `Exec (XCL)`.

Two live `full.sysout` workflows show both textual and graphical analysis paths:

- **Textual Exec cross-reference (`t13q-mscope`):** MasterScope analyzed two
  scratch Common Lisp `DEFUN` functions, reported `MUSEUM-ROOT` as a caller of
  `MUSEUM-LEAF`, dropped that caller edge automatically after `MUSEUM-ROOT` was
  redefined, and reported `(CONS)` as the new callee—with no second `ANALYZE`
  and without calling either function.
- **Graphical Browser/Grapher path update (`deep-devtools-01f516ec90c9`):**
  With `{MEDLEY}/library/BROWSER.LCOM` loaded, `. SHOW PATHS FROM DD-ROOT`
  opened a native Grapher window (`PATHS FROM DD-ROOT`) showing
  `DD-ROOT`—`DD-MID`—`DD-OLD`. Redefining `DD-MID` with Interlisp `DEFINEQ`
  (`FNS`) to call `DD-NEW` invalidated and stippled the displayed graph, left
  hover-only pointer motion stale, and redrew the **same guest window** with a
  newly constructed `DD-ROOT`—`DD-MID`—`DD-NEW` graph on a held left click in
  the blank interior—clearing MasterScope's dirty entry without reissuing
  `SHOW PATHS` or `ANALYZE`, contrary to the [*Browser* library manual's][browser-manual]
  statement that the user must reissue `SHOW PATHS`.

These workflows cross five distinct layers of the Medley workbench that are
easy to conflate from historical summaries alone:

| Workbench layer | Role in these workflows | Observed status on pinned `full.sysout` |
| --- | --- | --- |
| **Exec (`Exec (XCL)`)** | Native Interlisp command window where expressions and `.` line commands are typed | Open at boot in package `XCL-USER` with readtable `XCL`; dispatches `.` and `? .` |
| **MasterScope** | Static cross-reference parser, analyzer, and relation database | Preloaded at boot; answered `. ANALYZE`, `. WHO CALLS`, `. WHO DOES … CALL`, `. SHOW PATHS FROM …`, and `. EDIT` without a `LOAD` |
| **Browser + Grapher** | Graphical call-path viewer over MasterScope (`BROWSER.LCOM` over resident `Grapher`) | `BROWSER.LCOM` loaded explicitly from `{MEDLEY}/library/BROWSER.LCOM`; rendered `PATHS FROM DD-ROOT`, stippled on `DEFINEQ` change, and redrew in place on click |
| **SEdit** | Active graphical structure editor for Lisp definitions | Default editor (`(il:editmode)` returned `SEDIT:SEDIT`); opened by `. EDIT MUSEUM-ROOT` |
| **DEdit** | Older display structure editor superseded by SEdit in Lyric (1987) | Present on disk (`medley/library/DEDIT.LCOM`), **not** loaded at boot (`IL:DEDITL` and `IL:DEDITIT` unbound) |

These conclusions apply to the pinned Linux x86-64 `full.sysout` release and
the inspected source revision; they do not establish whole-image completeness,
behavior on `lisp.sysout` or historical Xerox D-machines, or every branch of
MasterScope's query grammar or Browser's menus.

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

## Graphical path browser: invalidation and click-to-redraw

**Runtime observation (2026-12-13 UTC, [`tests/test_medley_masterscope_update.py`](../../tests/test_medley_masterscope_update.py)).**
With `{MEDLEY}/library/BROWSER.LCOM` loaded in a fresh `full.sysout` session,
`. SHOW PATHS FROM DD-ROOT` routes MasterScope's call-path traversal through
Medley's native Browser and Grapher window layer—not CLIM—and exercises
incremental invalidation and click-triggered redraw in place.

1. **Load Browser and draw initial paths.** Load
   `(il:load "{MEDLEY}/library/BROWSER.LCOM")`, define four scratch Interlisp
   `FNS` (`DD-ROOT` calling `DD-MID`, `DD-MID` calling `DD-OLD`, plus leaf
   functions `DD-OLD` and `DD-NEW`) with `IL:DEFINEQ`, run
   `. ANALYZE (DD-ROOT DD-MID DD-OLD DD-NEW)`, and enter
   `. SHOW PATHS FROM DD-ROOT`. Medley asks for a window box position; a held
   left click at `(680,460)` (0.35 s hold; an instantaneous XTEST click can miss
   guest polling) opens one native Grapher window titled `PATHS FROM DD-ROOT`
   displaying `DD-ROOT`—`DD-MID`—`DD-OLD` as plain links. Guest inspection of
   the window confirms `BUTTONEVENTFN = APPLYTOSELECTEDNODE` and outgoing
   `GRAPHNODE` `TONODES` adjacency `((DD-MID DD-OLD) (DD-OLD) (DD-ROOT DD-MID))`
   (direction refers to guest outgoing adjacency, not rendered arrowheads).
2. **Invalidate with Interlisp `DEFINEQ`.** Redefining `DD-MID` to call
   `DD-NEW` via `(il:defineq (dd-mid (lambda (x) (dd-new x))))` (type `FNS`,
   distinct from Common Lisp `DEFUN` `FUNCTIONS`) visibly stipples the old
   graph. Guest state shows a split state: the Browser record's cached graph
   slot `(second (first il::browserwindows))` becomes `NIL`, `WINDOWPROP GRAPH`
   still holds the old graph object, `BUTTONEVENTFN` switches to
   `REDRAWBROWSEGRAPH`, and `DD-MID` is non-`NIL` in `IL::MSCHANGEDARRAY`.
3. **Hover-only negative control.** Moving the pointer into the blank interior
   at `(735,410)` and back to `Exec` without clicking leaves both the old
   `WINDOWPROP GRAPH` object and `REDRAWBROWSEGRAPH` intact—pointer entry/exit
   alone does not refresh the graph.
4. **Held left click redraws in the same window.** A held left click at the
   same blank interior `(735,410)` repopulates that **exact same guest window**
   (`length il::browserwindows = 1`, `EQ` window identity) with a **newly
   constructed graph object** (`not EQ` to the old graph, now shared by both
   `WINDOWPROP GRAPH` and the Browser record slot), replaces `DD-OLD` with
   `DD-NEW` (`((DD-MID DD-NEW) (DD-NEW) (DD-ROOT DD-MID))`), restores
   `BUTTONEVENTFN` to `APPLYTOSELECTEDNODE`, and clears `DD-MID` from
   `IL::MSCHANGEDARRAY`—with **no repeated `SHOW PATHS` or `ANALYZE`**. (The
   redraw capture also displays a `TTY window for MOUSE` showing a progress
   dot; that transient window is observed visually and not asserted or
   generalized.)

![PATHS FROM DD-ROOT window with the old graph still drawn under dense stipple.](../assets/medley-screenshots/masterscope-browser-stale.png)
![PATHS FROM DD-ROOT window after redraw, no stipple, with DD-ROOT linked to DD-MID linked to DD-NEW.](../assets/medley-screenshots/masterscope-browser-redrawn.png)

*Runtime observation, pinned `full.sysout` with `{MEDLEY}/library/BROWSER.LCOM` (2026-12-13 UTC): native-scale crops of the `PATHS FROM DD-ROOT` window after redefining `DD-MID` and before the hover check (first, dense stipple over the stale `DD-ROOT`—`DD-MID`—`DD-OLD` path; `DD-OLD` has low contrast at native scale beneath the stipple and is named here without altering the image) and after a held left click in the blank interior (second, stipple cleared and redrawn as `DD-ROOT`—`DD-MID`—`DD-NEW`). The ordered action journal and guest exports—not these stills alone—establish hover non-refresh, same guest window and replacement graph identity, outgoing adjacency, button callbacks, timing, and omission of a second `SHOW PATHS` or `ANALYZE`; plain links without arrowheads do not depict call direction visually. Medley interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and respective rights holders; no affiliation or endorsement is implied. Reproduced for scholarship under [documented U.S. fair use](../screenshot-publication-rights-review.md#medley-masterscope-browser-stale-and-redrawn-call-paths), with full provenance in the [curated Medley screenshot catalog](../assets/medley-screenshots/index.md#masterscope-browser-redraw), and excluded from repository-wide software and content licenses.*

**Mechanism, manual contrast, and compiled files (`S`, `M`).** This is
incremental invalidation plus targeted MasterScope reanalysis followed by
building a replacement graph for the saved path arguments—**not** an in-place
edge patch of the old graph layout:

- **Source chain (`635f9f8f`):** MasterScope's [`PATHS` interpreter][ms-paths]
  and [`MSPATHS2`][ms-paths2] call through [`MSPATHS.DISPATCH`][browser-dispatch]
  when [`BROWSER`][browser-load] is loaded, choosing `NUMSPATHS` only when
  defined, in `WINDOWWORLD`, and with current `OUTPUT = T` (otherwise falling
  back to `OLDMSPATHS`, not exercised here). [`BRPATHS1`][browser-paths]
  stores outgoing targets in `GRAPHNODE` `TONODES` and displays them via
  Grapher's [`SHOWGRAPH`][grapher-show], [`APPLYTOSELECTEDNODE`][grapher-apply],
  and [`GRAPH`/`GRAPHNODE` records][grapher-rec]. On `FNS` redefinition,
  [`BROWSER.WHENFNSCHANGED`][browser-dispatch] stipples matching Browser
  windows, clears the Browser record's cached graph slot, and installs
  [`REDRAWBROWSEGRAPH`][browser-redraw], which rebuilds from saved `FROM`/`TO`
  arguments (via `STBROWSER` reuse), restores `APPLYTOSELECTEDNODE`, and
  delegates to the ordinary handler.
- **Manual contrast:** Xerox's [*Interlisp Reference Manual*, §19.2 `SHOW PATHS`][irm]
  (Git blob `ee895e4e1cf94d9d615fe4545ca80cf385b6edb9`, SHA-256
  `93a7e9c6631927cfcbf0afc37e5d8beab30f296f5cdb754f978c6ca3b9fb4b55`) separates
  textual path trees from Browser's graphical output. The
  [*Browser* library manual][browser-manual] (Git blob
  `a9d492a71f85eeaae06961580fd6660cbebbd1cb`, SHA-256
  `4d4a080a24a42da35c557dde37b4e66b122b8332475d9e6237f893a5ff1db5a3`) states
  that a changed function is not automatically reflected and that the user must
  issue `SHOW PATHS` again. The first clause matches this run (redefinition
  stipples instead of auto-redrawing); the claimed need to reissue `SHOW PATHS`
  does **not** hold in this pinned build for an Interlisp `DEFINEQ` (`FNS`)
  change, where clicking the stippled window redraws it in place. Do not infer
  how historical releases behaved.
- **Compiled files:** `{MEDLEY}/library/BROWSER.LCOM` (11,692 bytes, SHA-256
  `ca6f91cae8e63c4f9c17c0404737d0603af35bb87cac05576de5558298f1b6e2`, Git blob
  `d7aab0164c422fd0bfaa9efb9e1e5b979e5fc1ff`) and `GRAPHER.LCOM` (64,990 bytes,
  SHA-256 `55d707e56a63b3b215660f14128c9c458c602d81567e18394589610596159f37`,
  Git blob `dc21e426f114d9f997ce55b7598972853c1b2c40`) match the local source
  checkout byte-for-byte; this runtime test does not independently establish
  how Grapher entered `full.sysout` or prove that source was recompiled for
  this release.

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
- **Scope boundary:** on the textual read/analyze/query path, MasterScope
  creates no window, keymap, mouse menu, or menu accelerators of its own. With
  `BROWSER.LCOM` loaded, `. SHOW PATHS FROM <name>` opens a native
  Browser/Grapher window whose exercised interactions here cover only initial
  button-1 box placement, blank-interior hover (no redraw), and blank-interior
  button-1 redraw after `DEFINEQ` invalidation—not node menus, middle/right or
  modified clicks, or clicking a node while stale. The subset grammar, test
  summaries, and replay/provenance records live in the
  [Medley development tools specification](development-tools-reimplementation-specification.md#follow-up-cases-run-c),
  while raw guest exports and captures stay local in ignored session trees,
  rather than being duplicated here.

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

### Graphical Browser invalidation witness (`deep-devtools-01f516ec90c9`)

Run the opt-in native oracle offline from the repository root with the cached
release archive and the [private Xvfb harness prerequisites](runtime.md#target-profile-and-prerequisites)
on `PATH` (default without opt-in: `1 skipped`; live opt-in passed `1 test` in
`42.076 s`):

```sh
MEDLEY_MASTERSCOPE_UPDATE_LIVE=1 python3 -m unittest discover -v -s tests -p test_medley_masterscope_update.py
```

- **Session, toolchain, and isolation:** `deep-devtools-01f516ec90c9`,
  generation `000001-1c73c2de1602` (`2026-12-13T07:42:40.158Z–07:43:21.926Z`,
  window detected `07:42:41.224Z`), schema 2, `sysout_evidence=verified-launch-plan`,
  same pinned `full.sysout`, `MEDLEYDIR-INIT.LCOM`, and Maiko `ldex` digests as
  above. Test [`tests/test_medley_masterscope_update.py`](../../tests/test_medley_masterscope_update.py)
  SHA-256 `09e71829e2a54413db11e8c1d615ba57e3a792de23dd8115998d026a1102e1a1`;
  harness `b9b04201c9119221b3dba050ac6e46c6277423ba9fa356fd1ca08bd4ed9bf273`,
  launcher `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`,
  `fetch.py` `2ec9f5237d5dea21891c48e1f51ee8e5c1f7d53615457791f7ae2b268d385358`
  (launch-plan helper only; no network fetch). Host: Linux x86-64 kernel
  `7.3.0`, Python `3.14.8` (`5c4a05f602b2e901adf6065899af4659229fb7e1290d6da3c3eb8f07e9a1f4a5`),
  Xvfb `21.1.24` (`492845a50620393ce0dab733c40e09c24a10d188e1df241831253fe6de3de6b5`),
  Bubblewrap `0.12.0` (`5616498792a5737c97e535d064461fb68c44d03420d6a9c69eb7b7fbcd8ff0bb`),
  `xdotool` `4.20260303.1` (`279f4fad9a9a868577062059a0cf93f63d4216114e0b6799fd98e1a9ef54450c`),
  `xdpyinfo` `1.4.0` (`608fca5b3118d7f0b7e4e46d09222dfbda6d8b66a8f2fb402fd197d7a7267711`),
  ImageMagick `7.1.2-34` (`90ff65b0488b82000cf05dc6aedadfae89b53af095edb91a101a05298919c0f7`).
  Private Xvfb `:284` (`1280 × 960 × 24`, XTEST advertised, MIT-SHM absent, no
  TCP listener, cookieless connections rejected); selected `Medley` X window
  `2097153` (`0x200001`), `(0,0)`, `1222 × 822` on screen 0; Bubblewrap
  isolated user, mount, PID, IPC, network, and UTS namespaces with read-only
  release and writable private `/state`.
- **Actions, guest exports, and shutdown:** `actions.jsonl` (98 rows: 49
  intent/outcome pairs, all `dispatched`; SHA-256
  `2ddd505dbc5ef5e94f90b7ad9f6be5d5b58b885789a87b7c72ba74c52e31e1b8`) ran Exec
  focus `(156,300)` → load `BROWSER.LCOM` → `IL:DEFINEQ` for
  `DD-ROOT`/`DD-MID`/`DD-OLD`/`DD-NEW` → `. ANALYZE` → `. SHOW PATHS FROM DD-ROOT`
  → held button-1 placement `(680,460)` → export `initial.out` → redefine
  `DD-MID` to call `DD-NEW` → export `invalidated.out` → hover `(735,410)` and
  back without click → export `after-hover.out` → held button-1 click `(735,410)`
  → export `redrawn.out` → `(il:logout)`. Clean natural wrapper exit:
  `status=stopped`, `termination_reason=launcher_exited`, launcher/Xvfb return
  codes `0/0`, `forced_stop=false`, `state_may_be_incomplete=false`,
  `guest_exit.kind=natural_wrapper_exit` (`direct_status_observed=false`),
  unchanged base `full.sysout`, unresumed private `lisp.virtualmem`
  (`11,564,032` bytes, SHA-256
  `0a525ea511ad15559766f80f70d1bc7f10d6717eb2429efac7a1e20edd96c81e`,
  `guest_save_verified=null`, `guest_persistence_verified=false`). Final
  `run.json` SHA-256
  `b0829aac8e224745b2f9acb5044e390e467e3d21a64a23dd3289fee6c145c2b3`.

| Synthetic guest export | Bytes | SHA-256 | ASCII data (before trailing newline) |
| --- | ---: | --- | --- |
| `initial.out` | 50 | `9d76daf27775fee7567a6d179eda3a83e04dd99f323c7d9931fd4594d901caea` | `(T T ((DD-MID DD-OLD) (DD-OLD) (DD-ROOT DD-MID)))` |
| `invalidated.out` | 12 | `c768ead32c760ac8d18f69aa428affe10bce035640bff8e3199b4a78d09a6c02` | `(NIL T T T)` |
| `after-hover.out` | 6 | `07224c3e1d60cb8b759e8e827713a94d30be122be2c4c7410848ba83647b9fcc` | `(T T)` |
| `redrawn.out` | 60 | `ef88206889e8f8708c86d58e03f15a3a2048ed2c9e1723ab4cb7208e0414d327` | `(1 T T T T ((DD-MID DD-NEW) (DD-NEW) (DD-ROOT DD-MID)) NIL)` |

| Unpublished Browser capture (`1222 × 822`) | UTC time | Last input | Bytes | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | --- | ---: | ---: | --- | --- |
| `0001-placement.png` | `07:42:47.518` | 18 | 6,421 | `3c5888c4aee913f5c85ed9c60350b6f11e6d3f9f59529a9662e57ddca5bc3706` | `b92edb3e4ace3809d402844ca803144f35dae538bc08e9c5ea002c1ce871917a` |
| `0002-before.png` | `07:43:00.685` | 48 | 8,394 | `c554930b2bfd1c21500c5cc548a1782ee08e1f31c75f1757e2e608701d2c537b` | `4ca6a861f1c87578a4c42ab38a2c9fd1ea4d6cebc7ad0b24e2ddf6408a1cba32` |
| `0003-invalidated.png` | `07:43:08.036` | 62 | 8,815 | `f948c50b369d3935ae8941c5be4961956dfd7c24edfda4a647d7958e587b05bc` | `61ed2eac932241e4ee9e9a1c0cac166dcd2e165d29b2308a43cbb245d8b442ab` |
| `0004-redrawn.png` | `07:43:21.538` | 96 | 8,488 | `e63aad9d89bd5ef4a5d030a5217263596c96fb0f00548e90da339c2f4905145e` | `9e414d4df1c7575592826549d6807633a46c731e18e7dc29341fcde250ee23f9` |

Two native-scale `197 × 82` Browser crops (`masterscope-browser-stale.png` from
`0003-invalidated.png` and `masterscope-browser-redrawn.png` from
`0004-redrawn.png`) have passed capture-specific review under
[documented U.S. fair use](../screenshot-publication-rights-review.md#medley-masterscope-browser-stale-and-redrawn-call-paths)
and are embedded above; all four full `1222 × 822` raw Browser captures
(including `0001-placement.png` and `0002-before.png`) remain unpublished in the
ignored session tree.

**Open points.** This article is not a complete MasterScope command-language
specification, an exhaustive binding inventory, or a DEdit specification (for
the normative subset contract, follow-up `MS-GRAMMAR`/`MS-INDEX` result
summaries, and summarized session provenance and digests, see the
[Medley development tools specification](development-tools-reimplementation-specification.md#known-unknowns-and-closure-probes);
raw guest exports and captures remain local).
File-based analysis sets, compiled-only definitions, indirect or higher-order
calls, deletions and undo, custom synonyms/type aliases, database save and
resume, `fuller.database` queries, and selecting DEdit after explicitly loading
`DEDIT.LCOM` remain unexercised. On the Browser/Grapher path, node selection
and node menus, middle/right/modified pointer events, clicking a node rather
than blank interior while stale, cancellation, window close/reshape and graph
editing, `TO`/inverted trees, path filters, repeated `SHOW PATHS` commands with
differing options, `BROWSER NIL`, textual `OUTPUT` fallback, graph
cycles/branching/depth, multi-window invalidation, unrelated redefinitions, and
whether Common Lisp `DEFUN` (`FUNCTIONS`) triggers the same Browser
invalidation as Interlisp `DEFINEQ` (`FNS`) all remain untested—do not
generalize the click-to-redraw result to `DEFUN`, every definition edit, or
historical releases.
Last verified: 2026-12-13 UTC.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[intro]: https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/199202_Medley_2.0/An_Introduction_to_Medley_Release_2.0_Feb92.pdf
[irm]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/dinfo/CHAPMASTERSCOPE.TEDIT
[browser-manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/BROWSER.TEDIT
[lyric]: https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/198706_Lyric/198706_3102434_Lyric_Release_Notes.pdf
[full]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-FULL#L82-L94
[parser]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MSPARSE#L1487-L1496
[interpret]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L3220-L3395
[ms-paths]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L3392-L3454
[ms-paths2]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L2140-L2207
[common]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MSCOMMON#L45-L130
[analyze]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L276-L342
[tables]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L817-L892
[definer]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLDEFFER#L385-L401
[filepkg]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FILEPKG#L1033-L1046
[mark]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L2411-L2434
[check]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L3562-L3573
[browser-load]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/BROWSER#L14-L40
[browser-dispatch]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/BROWSER#L56-L153
[browser-paths]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/BROWSER#L155-L201
[browser-redraw]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/BROWSER#L419-L501
[grapher-apply]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/GRAPHER#L128-L140
[grapher-show]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/GRAPHER#L1854-L1923
[grapher-rec]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/GRAPHER#L3128-L3136
[exec]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L448-L552
[maiko-event]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xwinman.c#L181-L237
[maiko-blit]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xbbt.c#L15-L85
[msedit]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L2319-L2358
[region]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/HLDISPLAY#L1070-L1168
[dedit-hooks]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/DEDIT#L149-L183
[dedit-menu]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/DEDIT#L59-L114
[dedit-window]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/DEDIT#L1491-L1566
