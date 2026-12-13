---
type: Coverage Index
title: Medley coverage and evidence register
description: Reconciled evidence baseline, bounded specification boundaries, and prioritized remaining runtime and input-binding work for the pinned Medley collection.
tags: [medley, interlisp, maiko, coverage, specification, preservation]
timestamp: 2026-12-13T00:05:00-05:00
---

# Medley coverage and evidence register

Medley now has isolated boots across all three packaged sysouts (`lisp.sysout`,
`full.sysout`, and `apps.sysout`) with offline `doctor` and passive `wait`
harness support, selectable historical and VM release profiles, a cross-system
workstation comparison, seven application and workflow dossiers, an eight-stop
guided tour with orientation and application atlas, 17 reviewed fair-use visuals
(16 cropped stills and one action-boundary gesture animation), four updated
subsystem specifications, and two startup input-lookup specifications with live
table-enumeration oracles.

None of those deliverables closes full behavioral or effective input-binding
parity. The four subsystem contracts remain strictly bounded to their stated
compatibility levels, and the two new input contracts establish resident startup
lookup tables and targeted witnesses—not exhaustive command-body, physical-key,
prompt, expanded-menu, or pointer-chord execution. Deeper VM, host-file, and
sysout probes, unexercised application workflows, and non-classic-X11 host
backends remain open.

Primary runtime and specification claims target one pinned profile: Linux x86-64
release
[`medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e)
(Medley `635f9f8f`, Maiko `9259716e` classic X11 `ldex`, VM build profile
`RELEASE=351`), verified by
[`containers/medley/fetch.py`](../../containers/medley/fetch.py). Bundled
NoteCards (`3596e76`) is traced independently in the
[release inventory](release-inventory.md), and the external `Interlisp/loops`
checkout (`8508dd0d`) is kept outside the release archive in
[optional software](optional-software.md). Medley remains separate from the
CADR/Genera
[D01–D60 specification register](../reimplementation-specification-coverage.md)
and [application dossier matrix](../software-application-dossiers.md).

## Current evidence baseline

| Area | Verified deliverables, tools, and boundaries |
| --- | --- |
| Execution, three-profile boots, and harness | [Launcher and desktop guide](../../containers/medley/README.md) ([`fetch.py`](../../containers/medley/fetch.py), [`run.py`](../../containers/medley/run.py), [`desktop.py`](../../containers/medley/desktop.py), [`test_medley_launcher.py`](../../tests/test_medley_launcher.py)) and [Xvfb harness](../../scripts/medley-computer-use.py) ([`test_medley_computer_use.py`](../../tests/test_medley_computer_use.py)): Bubblewrap/Xephyr/Xvfb isolation, offline `doctor` digest/tool verification, `--sysout full\|apps\|lisp` with pre-exec `launch_plan` verification, and passive `wait` without host signaling. [Runtime evidence](runtime.md) witnesses concurrent fresh boots and `(IL:LOGOUT)` exits across `lisp.sysout`, `full.sysout`, and `apps.sysout` plus `full.sysout` `(IL:LOGOUT)` versus host `SIGTERM` `stop`; semantic state survival across `--resume` is verified separately in [`containers/medley/README.md`](../../containers/medley/README.md). Harness `start` has no `--resume`, harness records keep `guest_save_verified` null, and wrapper exit codes do not directly report guest Maiko exit status. |
| Architecture, artifacts, historical profiles, and comparisons | [History and architecture](history-and-architecture.md) (positive native Interlisp-D, non-CLIM identification), [release inventory](release-inventory.md) ([`catalog-medley.py`](../../scripts/catalog-medley.py), [`test_medley_catalog.py`](../../tests/test_medley_catalog.py)), [display fonts](display-fonts.md) ([`inspect-medley-font.py`](../../scripts/inspect-medley-font.py), [`test_medley_font.py`](../../tests/test_medley_font.py)), and [online help](online-help.md) ([`inspect-medley-help.py`](../../scripts/inspect-medley-help.py), [`test_medley_help.py`](../../tests/test_medley_help.py)). [Historical release profiles](historical-release-profiles.md) separates D-machine hardware from manual/source profiles (`IL-D-KOTO-1985`, `XCL-LYRIC-1987`, `MEDLEY-1X-1988-1990`, `MEDLEY-20-1991-1992`), Venue's 3.x line, and Maiko `RELEASE=115..351` host-backend options without booting period sysouts. [Comparing Lisp workstations](comparing-lisp-workstations.md) contrasts pinned Medley against MIT CADR System 46 / LM-3 System 303 and Symbolics Genera 8.5 (Dynamic Windows and separate CLIM 2) across substrates, selection, Exec/Listener histories, editors, images, and host files. |
| Applications, workflows, and input subsystem | [Software guide](software.md) and [input and windows](input-and-windows.md) ([`inspect-medley-input.py`](../../scripts/inspect-medley-input.py), [`test_medley_input.py`](../../tests/test_medley_input.py)), extended by seven live workflow dossiers—all positively traced to native Interlisp-D windows and menus (no CLIM): [application profiles](application-profiles.md) (`lisp`/`full`/`apps` symbol/runtime split, `EDITBM` failure in `lisp` vs. edit in `full`, boot-ready CLOS/`CLOS-browser`, Rooms activation/Door return, NoteCards activation and synthetic `Text` card checkpoint; fresh-process and saved Browser-card reopen open); [editor workflows](editor-workflows.md) (SEdit `Ctrl+X` live commit vs. TEdit native `Put`/`Quit`/`Get`); [browsing and inspection](browsing-and-inspection.md) (FileBrowser `Recompute` and observed `See` font failure, Inspector `IT←selection`/`Add tag`, Grapher `Border`/`STOP`); [help workflow](help-workflow.md) (DInfo/`IRM.LOOKUP` hits, silent miss, unconfigured-directory control); [program analysis](program-analysis.md) (MasterScope `.` queries, automatic reanalysis, SEdit `. EDIT` handoff, verified DEdit absence); [debugging and tracing](debugging-and-tracing.md) (`XCL:BREAK-FUNCTION`, `TRACE`, `STEP`, `XCL:ADVISE-FUNCTION`); and [optional software](optional-software.md) (bundled `SKETCH.LCOM`, `LAFITE.LCOM` without mail handler, external `Interlisp/loops` `8508dd0d` class browser with capture kept local). |
| Guided tour, 17 reviewed visuals, and site | [Collection index](index.md), [tour index](../tour/medley/index.md), eight-stop [guided session](../tour/medley/guided-session.md) (separate fresh-boot witnesses per stop), [orientation](../tour/medley/orientation.md), and [application atlas](../tour/medley/applications.md) (preloaded/activated/on-disk/out-of-profile map plus Animated gesture guide). Seventeen reviewed fair-use visuals—16 native-scale cropped stills (`exec-label.png`, `sedit-definition.png`, `tedit-scratch-text.png`, `sedit-edit-evaluation.png`, `tedit-put-completed.png`, `filebrowser-recomputed.png`, `inspector-tagged-value.png`, `grapher-boxed-root.png`, `dinfo-lookup-menu.png`, `clos-browser-synthetic-class.png`, `rooms-operations-menu.png`, `notecards-synthetic-card.png`, `masterscope-refreshed-callers.png`, `sketch-palette-rectangle.png`, `lafite-no-mail-handler.png`, `debugger-breakpoint-ok-menu.png`) plus one five-frame action-boundary clip (`background-menu-gesture.gif`)—cataloged in [Medley screenshots](../assets/medley-screenshots/index.md) and reviewed in [publication rights](../screenshot-publication-rights-review.md). Site navigation, breadcrumbs, and tests live in [`build-docs-site.py`](../../scripts/build-docs-site.py), [`site/template.html`](../../site/template.html), [`site/site.js`](../../site/site.js), and [`tests/test_docs_site.py`](../../tests/test_docs_site.py). |

## Reimplementation specifications: bounded behavior vs. binding parity

Six contracts now cover pinned `RELEASE=351` subsystems and startup input tables.
Keep **bounded behavioral closure** distinct from **effective input-binding
parity** and from the **deeper open probes** reserved inside each specification:

| Specification | Verified bounded scope and companion tools | Parity boundary (what is not claimed) | Open probes and obligations |
| --- | --- | --- | --- |
| [Sysout](sysout-reimplementation-specification.md) | `Inspect` and `Materialize` file-format and Maiko 3.51 loader subset across `lisp`, `full`, and `apps`, backed by [`inspect-medley-sysout.py`](../../scripts/inspect-medley-sysout.py), [`test_medley_sysout.py`](../../tests/test_medley_sysout.py), and headless native Maiko oracle [`test_medley_sysout_oracle.py`](../../tests/test_medley_sysout_oracle.py) (`RUN-ORACLE`: page-overlay winning order, four-byte cell reversal, `-m 256` IFPAGE capacity handoff before `dispatch()`). | Non-interactive format/loader slice (no UI bindings); reserves boot, guest execution, writer/save, and packaged X11 display hooks. | `TODO-SOURCE-CLOSURE` (object/tag layouts, stack-frame and bytecode restart, loadup provenance, Lisp-level VM save lifecycle); post-dispatch X11 behavior. |
| [Host files](host-files-reimplementation-specification.md) | `N1`/`N2` `{DSK}` vs. `{UNIX}` name conversion, recognition, and local regular-file open/close/mutation subset, backed by the 11-group Maiko C oracle [`test_medley_host_files.py`](../../tests/test_medley_host_files.py) (including mtime-cache diagnostics `HF-CACHE-CALLS`/`HF-CACHE-OPEN`) and guest witnesses `O-GUEST` / `O-GUEST-2` (5-mode matrix, codec edges, DSK/UNIX defaulting, global assignment vs. `PROGV` on `IL:*DSK-UPPER-CASE-FILE-NAMES*`, 511/513-byte binary vs. text CR/LF stream round trips). | Non-interactive device/file slice (no UI bindings); short thin ASCII regular files with fresh caches only—no complete guest pathname grammar or general stream-codec parity. | `TODO-RUNTIME-GUEST-FAILURE` (write-capable native open failure inside the shipped guest); real-filesystem equal-mtime frequency, `READ-LINE`/nondefault EOLs, random seeks, `BOTH`, and nonzero-date close. |
| [Virtual machine](virtual-machine-reimplementation-specification.md) | 70-opcode single-instruction operand-stack, small-integer, and branch slice (`Maiko-9259716e/351-le/operand-step`) backed by C source oracle [`test_medley_vm.py`](../../tests/test_medley_vm.py) plus a public `Exec (XCL)` arithmetic/branch smoke observation (`E`). | Non-interactive step-boundary slice (no UI bindings); `E` checks printed Lisp results only and does not prove compiler emission, released `ldex` opcode traces, or UFN/allocator execution. | `TODO-RUNTIME-RELEASE-OPCODE`, `TODO-RUNTIME-UFN`, `TODO-RUNTIME-JUMPXX-BACK`, and `TODO-RUNTIME-BOX-AND-IRQ`. |
| [XCL evaluation](xcl-evaluation-reimplementation-specification.md) | `XCL-FULL` `L1`/`L2` already-read ordinary-form evaluation and history contract (`-`, `+`, `*`, `/`, global `IT`, `LISPXHISTORY`), backed by runtime witnesses `R1`–`R7` closing dual-Exec isolation vs. global `IT`, allocation vs. completion order, 100-event retention/cleared-tail reuse, disabled history + undo, post-commit `EXEC-PRINT` sink failure, and handled error vs. debugger `^` abort. | Non-interactive evaluator slice (owns no keys, menus, or reader grammar); does not specify the full Exec application or other dialects. | Arbitrary scheduler interleavings, resuming debugger restarts, and machine-limit serial arithmetic. |
| [Startup XCL Exec input](exec-input-reimplementation-specification.md) | `FULL-XCL/guest-dispatch` `L1`/`L2` startup resident lookup and dispatch-data contract backed by read-only oracle [`medley-bindings.py`](../../scripts/medley-bindings.py) and [`test_medley_bindings.py`](../../tests/test_medley_bindings.py) (112 keyaction rows, 65,536 terminal/XCL readtable codes, 256 TTYIN edit bytes, 65,536 `TTYIN1` selector codes, resident interrupts, 31 typed Exec commands, canonical SHA-256 lock) plus targeted `R-UI` checks (`T-NAV`, `T-ALIAS`, `T-ARGHELP`, `T-LOGICAL`, `T-TITLE`). | **Startup lookup parity only, not full effective binding parity.** Does not execute every command body, prove physical X11 reachability, or cover alternate Exec profiles (`INTERLISP`, `LISP`) or non-startup prompt modes. | `TODO-RUNTIME-PREFIX`, `TODO-RUNTIME-LAYERS`, `TODO-RUNTIME-POINTER`, and `TODO-RUNTIME-HELP`. |
| [SEdit and TEdit input](editor-input-reimplementation-specification.md) | `M26-Full/Scratch/L0` lookup and `L1` source-routing contract backed by read-only oracle [`medley-editor-bindings.py`](../../scripts/medley-editor-bindings.py) and [`test_medley_editor_bindings.py`](../../tests/test_medley_editor_bindings.py) (SEdit 84 numeric + 28 symbolic hash entries + 26 startup XCL syntax mappings; TEdit 106 readtable leaves across all 65,536 guest codes; canonical TSV digest) plus bounded focus, BackSpace, title-menu, and attached-menu witnesses. | **Startup lookup parity only, not full effective binding parity.** Does not execute command bodies, verify PC-keyboard reachability, or close expanded menus, subordinate prompts, formatting panes, or commit/abort failure paths. | `TODO-RUNTIME-DISPATCH`, `TODO-RUNTIME-MENU`, `TODO-RUNTIME-PROMPT`, and `TODO-RUNTIME-COMMIT`. |

## Reconciliation of the initial five-stage plan

The original five-stage continuation plan has been substantially executed, but
each stage leaves concrete profile-bounded obligations that replace the earlier
open pledges:

| Initial stage | Delivered and verified | Remaining gap (re-scoped below) |
| --- | --- | --- |
| 1. Runtime closure | Closed SEdit commit, TEdit `Put`/`Quit`/`Get`, live HelpSys/DInfo, `apps.sysout` CLOS/Rooms/NoteCards Text card, sysout `RUN-ORACLE`, host-files `O-GUEST-2` and mtime-cache diagnostics, XCL `R4`–`R7`, and VM public smoke. | Deeper spec probes (`TODO-RUNTIME-RELEASE-OPCODE`, `TODO-RUNTIME-UFN`, `TODO-RUNTIME-JUMPXX-BACK`, `TODO-RUNTIME-BOX-AND-IRQ`, `TODO-RUNTIME-GUEST-FAILURE`, `TODO-SOURCE-CLOSURE`), NoteCards fresh-process / saved Browser-card reopen, FileBrowser `See` font root cause, and unexercised tools (`PSW` actions, `SPY`/`BRKDWN`, `WHEREIS`/`MAKEFILE`, `SaveVM`, `man`/`Find!`). |
| 2. Application dossiers and binding inventories | Delivered seven live application dossiers with positive non-CLIM UI-substrate evidence, plus startup lookup contracts and read-only enumeration tools for `Exec (XCL)`, `SEdit`, and `TEdit`. | Effective binding parity for `Exec`, `SEdit`, and `TEdit` (`TODO-RUNTIME-*` above), plus interactive specifications and pointer/menu binding contracts for `FileBrowser`, `Inspector`, `Grapher`, `MasterScope`, `Debugger`, `Rooms`, and `NoteCards`. |
| 3. Selectable profiles | Delivered concurrent boot/logout and capability separation for `lisp.sysout`, `full.sysout`, and `apps.sysout`; external `Interlisp/loops` (`8508dd0d`) activation; and manual/source historical profiles (`IL-D-KOTO-1985` through `MEDLEY-20-1991-1992`, Maiko `RELEASE=115..351`). | Runtime probes for packaged `ldex -m 256`, `ldesdl` (`SDL2`), alternate `LDEKBDTYPE` maps (`type4`, `type3`, `jle`), and `MAIKO_ENABLE_NETHUB`; archival period sysout headers and Medley 2.0/2.01 vendor release notes. |
| 4. Cross-system comparison | Delivered [Comparing Lisp workstations](comparing-lisp-workstations.md), linked from [the main index](../index.md) and [the Medley index](index.md), grounded in pinned source and runtime witnesses for all three lineages. | Refresh comparative claims only as effective binding parity and alternate-profile runtime witnesses close. |
| 5. Guided tour, visuals, and harness | Delivered harness `doctor`, `--sysout`, and `wait`; eight-stop [guided session](../tour/medley/guided-session.md), [orientation](../tour/medley/orientation.md), and [application atlas](../tour/medley/applications.md); and 17 reviewed fair-use visuals (16 stills + `background-menu-gesture.gif`). | Continuous single-session replay of Stops 1–8, a dedicated `apps.sysout` walkthrough, additional reviewed gesture animations (title-bar contrast, region sweep, `IT←selection`, Grapher edit), and external-attribution review for the local LOOPS browser capture. |

## Prioritized remaining work

All remaining priorities below are scoped to the pinned Linux x86-64 classic X11
profile (`medley-261130-635f9f8f_260319-9259716e`, `RELEASE=351`) unless a row
explicitly names another selectable profile:

| Priority | Concrete target | Objective pass / exit criterion |
| --- | --- | --- |
| P1. Effective input-binding parity (`full.sysout`) | Close `TODO-RUNTIME-PREFIX`, `TODO-RUNTIME-LAYERS`, `TODO-RUNTIME-POINTER`, and `TODO-RUNTIME-HELP` in [Exec input](exec-input-reimplementation-specification.md); close `TODO-RUNTIME-DISPATCH`, `TODO-RUNTIME-MENU`, `TODO-RUNTIME-PROMPT`, and `TODO-RUNTIME-COMMIT` in [SEdit and TEdit input](editor-input-reimplementation-specification.md). | Each TODO is replaced by a reproducible isolated Xvfb witness exercising actual command bodies, physical X11 reachability, prompt/menu transitions, and abort/failure paths, with portable session/generation/action/hash provenance and unchanged base `full.sysout`. |
| P2. Deeper subsystem probes (`RELEASE=351` / `full.sysout`) | Execute `TODO-RUNTIME-RELEASE-OPCODE`, `TODO-RUNTIME-UFN`, `TODO-RUNTIME-JUMPXX-BACK`, and `TODO-RUNTIME-BOX-AND-IRQ` in [virtual machine](virtual-machine-reimplementation-specification.md) and `TODO-RUNTIME-GUEST-FAILURE` in [host files](host-files-reimplementation-specification.md); keep `TODO-SOURCE-CLOSURE` in [sysout](sysout-reimplementation-specification.md) reserved unless opening a boot/writer contract. | Released `ldex` opcode/PC/UFN/allocator/interrupt traces and a disposable guest write-open failure fixture match or refine the stated source contracts without modifying release images. |
| P3. Application closure and interactive contracts (`full.sysout` & `apps.sysout`) | Diagnose FileBrowser `See` (`Illegal font family`); test `apps.sysout` fresh-process NoteFile reopen and **saved Browser-card reopen**; exercise SEdit `C-C`/`M-A`/File Package `MAKEFILE`/`WHEREIS`, TEdit rich looks/cold reopen, `HelpSys` `man`/`Find!`/`apps.sysout`, `PSW` actions, `SPY`/`BRKDWN`, `SaveVM`, `*WHO-LINE*` controls, and non-XCL Exec profiles (`INTERLISP`, `LISP`). Author pointer/menu binding specs (or evidenced no-key-binding contracts) for `FileBrowser`, `Inspector`, `Grapher`, `MasterScope`, `Debugger`, `Rooms`, and `NoteCards`. | Every closed workflow updates its owning dossier and [application atlas](../tour/medley/applications.md) row with reproducible provenance; no interactive application claims specification parity without an enumerated, runtime-tested binding tree. |
| P4. Tour continuity, visuals, and alternate profiles | Run Stops 1–8 of the [guided session](../tour/medley/guided-session.md) in one continuous session; add an `apps.sysout` walkthrough; review additional compact gesture clips and the local LOOPS browser capture. Under separate profile labels, probe packaged `ldex -m 256`, `ldesdl` (`SDL2`), alternate `LDEKBDTYPE` maps, `MAIKO_ENABLE_NETHUB`, and any newly obtained period Xerox sysout headers or Medley 2.0/2.01 release notes. | Every new published image or GIF has a [catalog entry](../assets/medley-screenshots/index.md) and four-factor [rights review](../screenshot-publication-rights-review.md); [`tests/test_docs_site.py`](../../tests/test_docs_site.py) passes; alternate backends and historical releases remain profile-separated. |

## Explicit boundaries

Out of scope unless separately cleared: physical Xerox D-machine hardware or
microcode emulation, redistribution or reverse engineering of the separately
licensed Grammar Writer's Workbench (`lfg.sysout`), and committing unreviewed
raw captures, extracted font glyphs, or help payloads.

Last verified: 2026-12-13.
