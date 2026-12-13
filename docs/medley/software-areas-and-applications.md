---
type: Artifact Analysis
title: Software areas and applications in the pinned Medley release
description: A release-bounded semantic catalog reconciling all 786 compiled modules, three sysout loadup dribbles, selected source declarations, runtime witnesses, and visible UI evidence across 40 stable Medley areas (M01–M40).
tags: [medley, interlisp, maiko, applications, software-catalog, preservation]
timestamp: 2026-12-13T00:46:00-05:00
---

# Software areas and applications in the pinned Medley release

## Conclusion

Medley is not an operating system with a flat applications folder; it is an integrated Xerox Interlisp-D and Xerox Common Lisp (`XCL`) environment delivered as three layered virtual-memory snapshots (`lisp.sysout`, `full.sysout`, and `apps.sysout`) over the **Maiko** bytecode virtual machine. Presence of a file in the release archive does **not** mean a program is preloaded into a given sysout, and being preloaded in memory does **not** mean its desktop UI is activated or verified at runtime.

This semantic catalog reconciles the museum's pinned Linux x86-64 release—[`medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e) ([Medley `635f9f8f`](https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57), [Maiko `9259716e`](https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40) classic X11 `ldex` `RELEASE=351`, and bundled [NoteCards `3596e76`](https://github.com/Interlisp/notecards/tree/3596e769bc9f8682f865d2bdec99fbd1cb5438b3))—into **40 stable grouped areas (`M01`–`M40`)** backed by the offline, deterministic generator [`scripts/medley-software-census.py`](../../scripts/medley-software-census.py) and its verified rollup [Pinned Medley software census data](software-census-data.md#area-rollup):

- **All 786 regular `.LCOM`/`.DFASL` compiled modules** in the release archive (verified against schema-1 [release inventory](release-inventory.md) digest `87ef168ef1e1e7613455b7146cca08d8834a7eecc10170bea4050b15373a4ddd`) are assigned to exactly one primary area across **37 non-empty release areas**: **303 modules** across the 26 application/facility atlas areas (`M01`–`M26`), **32 modules** across the 4 bundled infrastructure areas (`M27`–`M30`), and **451 modules** across the 7 supplemental grouped release-archive areas (`M34`–`M40`). Three out-of-profile historical/external areas (`M31`–`M33`) carry **0** bundled modules. Exactly **398** modules match explicit subtree, exact-name, or family rules and **388** are explicitly marked as directory-fallback groupings (`M34`: 142, `M38`: 19, `M39`: 204, `M40`: 23).
- **All 584 loadup dribble records** across the three primary sysout build logs are reconciled with **0 unmatched entries**: `lisp.dribble` (415 records: 413 one-area + 2 multiple-area name notices for `MACROS` and `DLAP`, spanning 179 compiled paths, 147 loading notices, 13 already-loaded notices, and 76 bootloaded records), `full.dribble` (82 records, all one-area: 55 compiled paths, 22 loading notices, 5 already-loaded notices), and `apps.dribble` (87 records, all one-area: 48 compiled paths, 1 noncompiled extensionless Rooms path, and 38 CLOS notices)—local build-stage transcript evidence, not cumulative saved residency or live activation.
- **All 271 selected literal source declaration records** across 10 pinned source files (8 Medley Git objects + 2 bundled NoteCards files) are reconciled with **0 unmatched entries** (269 one-area + 2 multiple-area in `LOADUP-LISP`).
- **UI substrate (positive identification):** Every interactive Medley facility inspected in pinned Medley, NoteCards, and external LOOPS sources builds on Interlisp-D's native `WINDOW`/`SCREEN`, display streams, `MENU`/`FREEMENU`, and `IL:WINDOWPROP` callbacks (often composing `TEdit`, `Grapher`, or `TableBrowser`). None uses CLIM or Symbolics Dynamic Windows ([CLIM boundary](history-and-architecture.md#the-clim-boundary)).
- **Separate from D01–D60:** Medley keeps its own finite `M01`–`M40` catalog, [coverage register](coverage.md), and [application atlas](../tour/medley/applications.md) rather than modifying or inflating the MIT CADR/LM-3 and Symbolics Genera `D01`–`D60` dossier queue ([cross-system software catalog](../lisp-machine-software-catalog.md), [application dossier coverage](../software-application-dossiers.md)).

Do **not** read 786 compiled files as 786 standalone applications, and do **not** read a build dribble or source declaration as proof of live activation, runtime execution, or full compatibility.

## Evidence vocabulary and census boundaries

Every area entry below keeps seven evidence states distinct:

| Marker | What it establishes | What it does **not** establish |
| --- | --- | --- |
| `on-disk` | One or more `.LCOM`/`.DFASL` modules or companion data files exist in the pinned release tarball ([release inventory](release-inventory.md)). | That the module is loaded in any sysout, parses cleanly, or runs interactively. |
| `declared` | Named by one of the 10 selected literal declaration inputs in [census reconciliation](software-census-data.md#input-reconciliation) (`LOADUP-LISP`, `LOADUP-FULL`, `LOADUP-APPS`, `LOADUP-CLOS`, `clos/defsys.lisp`, `rooms/ROOMS`, `MEDLEYDIR-INIT`, `APPS-INIT`, `NOTECARDS`, `NCCONFIG`). | Dynamic loader forms, transitive dependency closure, or live world membership. |
| `dribble-staged` | Listed in `lisp.dribble`, `full.dribble`, or `apps.dribble` as a compiled or noncompiled file record, load notice, already-loaded notice, bootloaded record, or CLOS notice during that build stage. | Cumulative saved residency across layered images, source/binary equivalence, desktop activation, or interactive execution. |
| `activated` | Wired into `BackgroundMenuCommands`, `WindowMenuCommands`, an Exec command table, `AFTERSYSOUTFORMS`, or `APPS-INIT` startup panels—either at boot or after an explicit activation step. | That every menu leaf or command body was exercised. |
| `runtime-witnessed` | Directly launched or exercised in an isolated museum Xvfb harness run on the pinned release ([runtime evidence](runtime.md)). | Full behavioral parity, unexercised branches, or behavior on other sysouts or period releases. |
| `visual-reviewed` | Has one or more capture-specific fair-use reviewed native-scale visuals in the [Medley screenshot catalog](../assets/medley-screenshots/index.md) (as of 2026-12-13: 23 active visuals—21 stills + 2 animations—plus 1 retained superseded still). | Unshown transitions, hidden menus, or endorsement/licensing of the underlying interface. |
| `blocked / out-of-profile / open` | Explicit obstruction (omitted PostScript metrics, absent mail handler, Bubblewrap `--unshare-net`, `BREAK0` incompatibility, external repository, license restriction, historical hardware, or untested path). | Never filled by recollection or manual paraphrase. |

**Exact census caveats ([`software-census-data.md#input-reconciliation`](software-census-data.md#input-reconciliation)):**

1. **Primary ownership, not a dependency graph:** Each compiled path belongs to one area so all 786 files reconcile cleanly; shared facilities (such as `TEdit`, `Grapher`, `WINDOW`, and `FILEPKG`) are also used by other areas. Directory-fallback counts (`M34`: 142, `M38`: 19, `M39`: 204, `M40`: 23) reflect path placement, not an individual semantic audit of each member.
2. **Non-cumulative dribble counts:** Dribble log columns count occurrences uniquely attributed to an area in that individual transcript (`lisp`, `full`, or `apps`), not unique modules or cumulative saved contents of a layered image. Absence from selected transcript occurrences does not by itself prove non-residency; negative claims rely on explicit runtime probes.
3. **Only two ambiguous name notices:** In `lisp.dribble` (and `LOADUP-LISP`), bare name notices for `MACROS` and `DLAP` match both base Lisp (`M34`/`M35`) and CLOS (`M14`) module stems; separate exact file records in `lisp.dribble` identify the two base paths, without resolving the standalone name notices themselves or establishing actual saved residency.
4. **Scoped selectors:** Auxiliary `exports`, `fuller`, and `whereis` dribbles, font batch notices, non-module log lines, dynamic loader forms, and declarations outside the 10 listed source files are outside the automated census scope and are not inferred.

## Master coverage matrix (M01–M40)

The table below maps all 40 stable IDs to exact module counts from [Pinned Medley software census data](software-census-data.md#area-rollup), release staging, UI substrate, owning museum dossiers and bounded specifications, and reviewed visual or open-gap status. All 26 application rows (`M01`–`M26`) and 7 infrastructure/out-of-profile rows (`M27`–`M33`) align 1-to-1 with the [Medley application atlas](../tour/medley/applications.md).

| ID | Area | Modules | Staging (`lisp`/`full`/`apps` / disk) | UI substrate | Dossier & spec coverage | Reviewed native UI / gap |
| --- | --- | ---: | --- | --- | --- | --- |
| [M01](#m01-exec-and-dialect-profiles) | Exec and dialect profiles | 6 | `lisp` boot-active (`full`/`apps` inherit); `TEXEC` on-disk | Native Interlisp display-stream window + `TTYIN` | [Software](software.md), [Runtime](runtime.md), [XCL eval spec](xcl-evaluation-reimplementation-specification.md), [Exec input spec](exec-input-reimplementation-specification.md) | [`exec-label.png`](../assets/medley-screenshots/index.md#exec-label) |
| [M02](#m02-desktop-and-window-menus) | Desktop and window menus | 14 | `lisp` (`WINDOW`/`MENU`) + `full` (`WHO-LINE`/`MODERNIZE`) | Native Interlisp-D `WINDOW`/`SCREEN`/`MENU`/`FREEMENU` | [Input & windows](input-and-windows.md), [Interface style guide](interface-style-guide.md), [System observation](system-observation.md), [Window menu spec](window-menu-reimplementation-specification.md) | [`background-menu-gesture.gif`](../assets/medley-screenshots/index.md#background-menu-gesture); Who-Line local-only |
| [M03](#m03-sedit) | SEdit | 22 | `lisp` boot-registered (`EDITINTERFACE`) | Native `CREATEW` + `WINDOWPROP` + charcode/symbol hash | [Software](software.md), [Editor workflows](editor-workflows.md), [Editor input spec](editor-input-reimplementation-specification.md) | [`sedit-definition.png`](../assets/medley-screenshots/index.md#editor-details), [`sedit-edit-evaluation.png`](../assets/medley-screenshots/index.md#sedit-edit-evaluation) |
| [M04](#m04-tedit) | TEdit | 30 | `full` boot-registered (`BackgroundMenuCommands`) | Native `CREATEW` + `WINDOWPROP` + TEdit readtable | [Software](software.md), [Editor workflows](editor-workflows.md), [Editor input spec](editor-input-reimplementation-specification.md) | [`tedit-scratch-text.png`](../assets/medley-screenshots/index.md#editor-details), [`tedit-put-completed.png`](../assets/medley-screenshots/index.md#tedit-put-completed) |
| [M05](#m05-dedit) | DEdit | 2 | On-disk (`library/DEDIT`); runtime absence verified in `full` | Native `CREATEW` + `WINDOWPROP` + `BITBLT` (sourced) | [Software](software.md), [Program analysis](program-analysis.md) | Open (not loaded; no UI visual) |
| [M06](#m06-helpsys-and-dinfo) | HelpSys and DInfo | 2 | `full` boot-active (`DInfo` menu, `IRM.HOST&DIR`) | Native `WINDOWPROP` + menus + read-only `TEdit` | [Online help](online-help.md), [Help workflow](help-workflow.md), [Help spec](help-reimplementation-specification.md) | [`dinfo-lookup-menu.png`](../assets/medley-screenshots/index.md#dinfo-lookup-menu) |
| [M07](#m07-inspector-and-describe) | Inspector and Describe | 5 | `lisp` callable; exercised on `full` | Native `CREATEW` + `WINDOWPROP` + `SCROLLBYREPAINTFN` | [Browsing & inspection](browsing-and-inspection.md), [Window menu spec](window-menu-reimplementation-specification.md) | [`inspector-tagged-value.png`](../assets/medley-screenshots/index.md#inspector-tagged-value), [`inspector-property-menu.png`](../assets/medley-screenshots/index.md#inspector-property-menu) |
| [M08](#m08-filebrowser) | FileBrowser | 2 | `full` boot-registered (`BackgroundMenuCommands`, Exec `fb`) | Native `CREATEW` + `MENUWINDOW` + `TABLEBROWSER` | [Browsing & inspection](browsing-and-inspection.md), [FileBrowser See](filebrowser-see.md), [Window menu spec](window-menu-reimplementation-specification.md) | [`filebrowser-recomputed.png`](../assets/medley-screenshots/index.md#filebrowser-recomputed), [`filebrowser-see-font-error.png`](../assets/medley-screenshots/index.md#filebrowser-see-font-error) |
| [M09](#m09-grapher) | Grapher | 2 | `full` library API (`apps` patches via `GRAPHERPATCH`) | Native `WINDOW` + `WINDOWPROP` + bitmap drawing | [Browsing & inspection](browsing-and-inspection.md), [Window menu spec](window-menu-reimplementation-specification.md) | [`grapher-border-action-boundaries.gif`](../assets/medley-screenshots/index.md#grapher-border-action-boundaries) ([Stop 7](../tour/medley/guided-session.md#7-draw-and-box-a-node-in-grapher)) |
| [M10](#m10-masterscope) | MasterScope | 5 | `full` boot-active via Exec `.` command (`fuller.database` on disk, queries open) | Native Exec `.` command; hands off to `SEdit`/`Grapher` | [Program analysis](program-analysis.md), [Dev tools spec](development-tools-reimplementation-specification.md) | [`masterscope-refreshed-callers.png`](../assets/medley-screenshots/index.md#masterscope-refreshed-callers) |
| [M11](#m11-file-package-and-file-utilities) | File Package and file utilities | 8 | `lisp` (`FILEPKG`/`COMPARE`) + `full` (`WHERE-IS`/`COPYFILES`) | Non-GUI Lisp/Exec facility | [File Package](file-package.md) | [`file-package-cold-load.png`](../assets/medley-screenshots/index.md#file-package-cold-load) |
| [M12](#m12-rooms) | Rooms | 24 | `apps` preloaded; activated via `APPS-INIT` `ROOMS` button | Native `WINDOW`, `BUTTONS`, `WINDOWPROP`, menus | [Application profiles](application-profiles.md), [Apps desktop spec](apps-desktop-reimplementation-specification.md), [Apps tour](../tour/medley/apps-session.md) | [`rooms-operations-menu.png`](../assets/medley-screenshots/index.md#rooms-operations-menu) |
| [M13](#m13-notecards) | NoteCards | 69 | `apps` preloaded (bundled `3596e76`); activated via `NOTECARDS` button | Native `NCINTERFACE` menus + `TEdit` + `Grapher` | [Software](software.md), [Application profiles](application-profiles.md), [NoteCards reopen](notecards-reopen.md), [Linked NoteCards](notecards-linked.md), [Apps desktop spec](apps-desktop-reimplementation-specification.md) | [`notecards-synthetic-card.png`](../assets/medley-screenshots/index.md#notecards-synthetic-card), [`notecards-cold-browser.png`](../assets/medley-screenshots/index.md#notecards-cold-browser) |
| [M14](#m14-clos-and-class-browser) | CLOS and class browser | 40 | `apps` boot-active (`CLOS Browse Class` menu + PCL CLOS) | Native `WEB-EDITOR` + `WINDOWPROP` + `Grapher` | [Application profiles](application-profiles.md), [Apps desktop spec](apps-desktop-reimplementation-specification.md), [Apps tour](../tour/medley/apps-session.md) | [`clos-browser-synthetic-class.png`](../assets/medley-screenshots/index.md#clos-browser-synthetic-class) |
| [M15](#m15-buttons) | BUTTONS | 1 | `apps` preloaded (`APPS-INIT` builds feature/doc strips) | Native Interlisp windows + custom `BUTTONEVENTFN` | [Application profiles](application-profiles.md), [Apps desktop spec](apps-desktop-reimplementation-specification.md) | Open (`APPS-INIT` buttons witnessed locally; direct `EDIT-BUTTON` untested) |
| [M16](#m16-psw-and-processes) | PSW and processes | 2 | `lisp` bootloaded (`PROC`); `PSW` in background menu | Native `CREATEW`, `MENU`, `ADDMENU`, `ATTACHWINDOW` | [System observation](system-observation.md), [Input & windows](input-and-windows.md) | [`psw-exec-backtrace.png`](../assets/medley-screenshots/index.md#psw-exec-backtrace) |
| [M17](#m17-debugger-and-backtrace) | Debugger and backtrace | 4 | `lisp` boot-active (`AUTOBACKTRACEFLG=ALWAYS` in greetfile) | Native `CREATEW` + `WINDOWPROP` + middle-button `MENU` | [Debugging & tracing](debugging-and-tracing.md), [Dev tools spec](development-tools-reimplementation-specification.md) | [`debugger-breakpoint-ok-menu.png`](../assets/medley-screenshots/index.md#debugger-breakpoint-ok-menu) |
| [M18](#m18-trace-break-advise-and-stepper) | Trace, Break, Advise and Stepper | 3 | `lisp` callable; exercised on `full` | Native `WINDOW` (`*Trace-Output*`), `ASKUSER` in Exec | [Debugging & tracing](debugging-and-tracing.md), [Dev tools spec](development-tools-reimplementation-specification.md) | Open (captures local-only; `BREAKPOINT` reviewed under M17) |
| [M19](#m19-spy-and-breakdown) | Spy and Breakdown | 2 | `lisp` (`BRKDWN`, blocked at `BREAK0`) + `full` (`SPY`) | `Grapher` over native windows (`SPY`); Exec text (`BRKDWN`) | [System observation](system-observation.md) | Open (`SPY` and `BREAKDOWN` captures local-only) |
| [M20](#m20-dwim-clisp-history-and-undo) | DWIM, CLISP, history and undo | 9 | `lisp` preloaded (`(DWIM 'C)` in `LOADUP-LISP`) | Language/evaluator infrastructure (no standalone GUI) | [XCL eval spec](xcl-evaluation-reimplementation-specification.md), [Exec input spec](exec-input-reimplementation-specification.md) | No standalone UI; interactive `UNDO`/`DWIM`/`CLISP` open |
| [M21](#m21-session-lifecycle-and-memory-management) | Session lifecycle and memory management | 3 | `lisp` preloaded; `Idle`/`SaveVM` in background menu | Native display/VM lifecycle tools | [Runtime](runtime.md), [Editor workflows](editor-workflows.md), [`containers/medley/README.md`](../../containers/medley/README.md) | No dedicated UI visual (`(IL:LOGOUT)`/`--resume` verified; `SaveVM`/`Idle`/`GAINSPACE` open) |
| [M22](#m22-bitmap-editor-paint-and-snap) | Bitmap editor, Paint and Snap | 2 | `lisp` (`HLDISPLAY`/`PAINTW`) + `full` (`EDITBITMAP`/`MODERNIZE`) | Native Interlisp bitmap/window drawing and menus | [Application profiles](application-profiles.md) (`EDITBM` contrast) | Open (`EDITBM` witnessed locally; `EDIT.BITMAP`/`Paint`/`Snap` untested) |
| [M23](#m23-sketch) | Sketch | 8 | On-disk only (`library/sketch/`); manually loaded in `full` | Native `CREATEW`, `WINDOWPROP`, attached `MENUWINDOW` | [Optional software](optional-software.md#sketch) | [`sketch-palette-rectangle.png`](../assets/medley-screenshots/index.md#sketch-palette-rectangle) |
| [M24](#m24-chat-and-terminal-clients) | Chat and terminal clients | 12 | `full` preloaded (`CHAT`/`UNIXCOMM`/`UNIXCHAT`); `Chat` in menu | Native display/terminal window (and `TEdit` variant) | Atlas + census only (no standalone dossier/spec) | Sandbox-blocked (`--unshare-net`, no host shells; no UI visual) |
| [M25](#m25-lafite) | Lafite | 19 | On-disk only (`library/lafite/`); manually loaded in `full` | Native `MENUWINDOW`/`WINDOWPROP` + `TEdit` + `ATTACHEDWINDOW` | [Optional software](optional-software.md#lafite) | [`lafite-no-mail-handler.png`](../assets/medley-screenshots/index.md#lafite-no-mail-handler) |
| [M26](#m26-hardcopy-and-printing) | Hardcopy and printing | 7 | `lisp` (`HARDCOPY`) + `full` (`POSTSCRIPT`/`INTERPRESS`/`PDF`) | Native image-stream drivers + menu triggers | [Release inventory](release-inventory.md) (omitted PS/IP fonts) | Printer blocked; file output open; no UI visual |
| [M27](#m27-sysout-loadup-and-greetings) | Sysout, loadup and greetings | 10 | All 3 user sysouts + internal `starter.sysout` + greetfiles | Infrastructure (memory snapshots & startup scripts) | [Runtime](runtime.md), [Application profiles](application-profiles.md), [Sysout spec](sysout-reimplementation-specification.md) | No standalone UI (format/loader verified) |
| [M28](#m28-host-file-interfaces) | Host file interfaces | 9 | `lisp` (`DSK`/`UFS`/`FILEIO`) + `full` (`THINFILES`) | Infrastructure (Maiko C SUBRs + Lisp pathname layer) | [Host files spec](host-files-reimplementation-specification.md) | No standalone UI (`host-io-oracle` + guest round trips verified) |
| [M29](#m29-display-fonts) | Display fonts | 7 | `lisp` preloaded + 310 `.MEDLEYDISPLAYFONT` containers | Infrastructure (bitmap font containers & dispatch) | [Display fonts](display-fonts.md), [FileBrowser See](filebrowser-see.md) | No standalone UI (all 310 files inspected offline; no glyphs tracked) |
| [M30](#m30-maiko-vm-and-uraid) | Maiko VM and URaid | 6 | `lisp` preloaded + host `maiko/linux.x86_64/ldex` (`RELEASE=351`) | Host C bytecode VM + low-level console `URaid` | [History & architecture](history-and-architecture.md), [VM spec](virtual-machine-reimplementation-specification.md) | No standalone UI (`ldex` boots all 3 sysouts; 70-opcode C oracle; `URaid` open) |
| [M31](#m31-external-loops) | External LOOPS | 0 | Outside release archive (`Interlisp/loops` `8508dd0d`) | Native Interlisp windows, `Grapher`, and menus | [Software](software.md), [Optional software](optional-software.md#loops) | [`loops-icon-browse-class.png`](../assets/medley-screenshots/index.md#loops-icon-browse-class) |
| [M32](#m32-grammar-writers-workbench) | Grammar Writer's Workbench | 0 | Outside release archive (historical `lfg.sysout`, PARC license) | Out of scope (not inspected or launched) | [Software](software.md), [Preservation web](../lisp-machine-preservation-web.md#the-grammar-writers-workbench-system-image) | License-restricted boundary (out of scope) |
| [M33](#m33-physical-d-machines-and-period-releases) | Physical D-machines and period releases | 0 | Outside release archive (historical hardware & Koto/Lyric/1.x–2.x) | Historical hardware/release boundary | [History & architecture](history-and-architecture.md), [Historical release profiles](historical-release-profiles.md) | Out-of-profile historical boundary |
| [M34](#m34-lisp-runtime-and-language-substrate) | Lisp runtime and language substrate | 142 | Selected `lisp.dribble` entries (195; `medley/sources/` fallback: 142) | Non-GUI core Interlisp/Common Lisp/XCL runtime | [History & architecture](history-and-architecture.md), [XCL eval spec](xcl-evaluation-reimplementation-specification.md) | No standalone UI (covered via core specs; individual modules not separately audited) |
| [M35](#m35-compiler-fasl-and-code-generation) | Compiler, FASL and code generation | 30 | Selected `lisp.dribble` entries (38; `BYTECOMPILER`/`XCLC-*`/`FASLOAD`/`D-ASSEM`) | Non-GUI compiler & binary-loader substrate | Census & [release inventory](release-inventory.md) only | No standalone UI; compiler/FASL spec open |
| [M36](#m36-display-graphics-and-character-support) | Display, graphics and character support | 15 | Selected `lisp.dribble` (16) + `apps` (1) entries; color/Unicode on disk | Low-level graphics/character substrate (not CLIM) | [Input & windows](input-and-windows.md), [History & architecture](history-and-architecture.md) | No standalone UI; color/Unicode/BigBitmaps open |
| [M37](#m37-network-protocols-and-remote-device-substrate) | Network protocols and remote device substrate | 18 | Selected `lisp.dribble` entries (26; Pup, XNS/Courier/SPP/Leaf, 10MB Ethernet) | Non-GUI legacy network protocol stack | Census only | Sandbox-blocked (`--unshare-net`); no local protocol peer |
| [M38](#m38-general-bundled-libraries) | General bundled libraries | 19 | Small set of transcript records (`medley/library/` fallback: 19; `lisp` 4, `full` 4); remaining residency uninspected | Mixed non-GUI utilities & unverified optional tools | Census only (except `HASH` in [Online help](online-help.md)) | Open (not separately audited or runtime-exercised) |
| [M39](#m39-lispusers-contributions) | LispUsers contributions | 204 | 1 `apps` transcript record (`medley/lispusers/` fallback: 204); remaining residency uninspected | Contributed utilities & optional native-UI tools (unverified) | Census only | Open (204 compiled contributions on disk; not audited or runtime-verified) |
| [M40](#m40-internal-and-documentation-tooling) | Internal and documentation tooling | 23 | 0 selected transcript records (`medley/internal/` + `medley/doctools/` fallback: 23); residency uninspected | Internal release/AR/manual-production tools | Census only | Open (not audited or runtime-exercised) |

---

## Core interactive environment and editors (M01–M05)

### M01 Exec and dialect profiles

- **Release coverage & staging:** **6** compiled module paths (`CMLEXEC`, `EXEC-COMMANDS`, `DEXEC`, `PROFILE`, `TEXEC`, `TTYIN`), **0** fallback; **10** `lisp.dribble` log occurrences, **0** `full`, **0** `apps`, **5** literal source targets ([census rollup](software-census-data.md#area-rollup)). Boots active as `Exec (XCL)` (`XCL-USER` package, `XCL` readtable) in `lisp.sysout`, `full.sysout`, and `apps.sysout`; Background menu `EXEC` registers three direct subitems (`Xerox Common Lisp`, `Common Lisp`, `Interlisp`) with `Old-Interlisp` nested under `Interlisp`. `TEXEC` is on-disk only in `lispusers/`.
- **UI substrate:** Native Interlisp display-stream window + inherited `TTYIN` line editor (`EDITPREFIXCHAR=NIL`) + separate typed command-name table; not CLIM.
- **Museum coverage:** [Software guide](software.md), [runtime evidence](runtime.md), [XCL evaluation specification](xcl-evaluation-reimplementation-specification.md), [startup XCL Exec input specification](exec-input-reimplementation-specification.md), [guided session](../tour/medley/guided-session.md), [application atlas](../tour/medley/applications.md#core-interactive-environment-and-editors). **Reviewed native UI:** [`exec-label.png`](../assets/medley-screenshots/index.md#exec-label).
- **Current boundary & open gaps:** Ordinary `Exec (XCL)` evaluation, immediate `)` submission, `+`/`*`/`/`/`IT` histories, dual-Exec isolation (`R1`–`R7`), and startup lookup/selector witnesses are verified. Remaining interactive command bodies (`REDO`, `UNDO`, `FIX`, `USE`, `DIR`), non-startup modes, `TEXEC`, `INTERLISP`/`LISP` dialect switching, and Exec input TODO obligations remain open.

### M02 Desktop and window menus

- **Release coverage & staging:** **14** compiled module paths (`WINDOW`, `MENU`, `FREEMENU`, `ICONW`, `ATTACHEDWINDOW`, `WINDOWICON`, `WINDOWOBJ`, `WINDOWSCROLL`, `LOGOW`, `BACKGROUND-YIELD`, `CLIPBOARD`, `MODERNIZE`, `WHO-LINE`, `WHEELSCROLL`), **0** fallback; **18** `lisp.dribble` log occurrences, **8** `full.dribble`, **0** `apps.dribble`, **14** literal source targets ([census rollup](software-census-data.md#area-rollup)). Core desktop, `PromptWindow`, Background menu, and Window menu activate in `lisp.sysout`; `full.sysout` adds `WHO-LINE` (re-opened on boot via `AFTERSYSOUTFORMS`), `MODERNIZE`, `WHEELSCROLL`, and `CLIPBOARD`.
- **UI substrate:** Native Interlisp-D `WINDOW`/`SCREEN`/`MENU`/`FREEMENU` desktop rendered inside one host X11 client window; not CLIM and not Symbolics Dynamic Windows.
- **Museum coverage:** [Input and windows](input-and-windows.md), [interface style guide](interface-style-guide.md), [system observation](system-observation.md#who-line-preview-a-live-setting-without-mutating-it), [native window menu dispatch specification](window-menu-reimplementation-specification.md), [orientation](../tour/medley/orientation.md), [application atlas](../tour/medley/applications.md#core-interactive-environment-and-editors). **Reviewed native UI:** [`background-menu-gesture.gif`](../assets/medley-screenshots/index.md#background-menu-gesture) (5-frame action-boundary clip).
- **Current boundary & open gaps:** All 11 `full.sysout` background menu items, generic Window menu, attached-pane routing, `Close`, and Who-Line readtable preview/cancel/close/restore are witnessed. Who-Line captures remain local pending review; Who-Line modifier/mutating clicks (avoid casual `VMem`), `Shrink`/`Bury`/`Shape`/`Redisplay`, clipboard bridge, wheel scrolling, and residual window-menu TODO obligations remain open.

### M03 SEdit

- **Release coverage & staging:** **22** compiled module paths (`SEDIT`, `EDITINTERFACE`, and `SEDIT-*` family), **0** fallback; **17** `lisp.dribble` log occurrences, **0** `full`, **0** `apps`, **2** literal source targets ([census rollup](software-census-data.md#area-rollup)). Installed as the default display structure editor via `EDITINTERFACE` starting in `lisp.sysout`.
- **UI substrate:** Native `IL:CREATEW` + `IL:WINDOWPROP` + SEdit command hash keyed by guest character codes and Lisp symbols (probed with exhaustive 65,536-code startup lookup and neutralized replay); not CLIM and separate from TEdit.
- **Museum coverage:** [Software guide](software.md#sedit-and-tedit-edit-different-things), [editor workflows](editor-workflows.md#sedit-change-the-live-function-and-complete-the-edit), [SEdit and TEdit input specification](editor-input-reimplementation-specification.md), [guided session](../tour/medley/guided-session.md), [application atlas](../tour/medley/applications.md#core-interactive-environment-and-editors). **Reviewed native UI:** [`sedit-definition.png`](../assets/medley-screenshots/index.md#editor-details) and [`sedit-edit-evaluation.png`](../assets/medley-screenshots/index.md#sedit-edit-evaluation).
- **Current boundary & open gaps:** Region-sweep and fixed-region open, Middle vs. Right title-bar menus, Middle-click insertion, `Ctrl+X` (`Done`) live commit, TTY return to Exec, MasterScope `. EDIT` handoff, and startup lookup/neutralized-replay/dirty-`Abort` oracles are witnessed. Stock `Done & Compile` (`C-C`), File Package save integration, and unexercised command bodies/chords remain open.

### M04 TEdit

- **Release coverage & staging:** **30** compiled module paths (`medley/library/tedit/` subtree plus `TEDIT`, `TEDIT-*`, `HRULE`, `IMAGEOBJ`), **0** fallback; **0** `lisp.dribble`, **26** `full.dribble` log occurrences, **0** `apps.dribble`, **5** literal source targets ([census rollup](software-census-data.md#area-rollup)). Absent as a bound function in `lisp.sysout` (where `IL:TEDIT` is exported but unbound); preloaded and registered in Background menu `TEdit` starting in `full.sysout`.
- **UI substrate:** Native `IL:CREATEW` + `IL:WINDOWPROP` formatted text stream with its own readtable; not CLIM and distinct from SEdit.
- **Museum coverage:** [Software guide](software.md#sedit-and-tedit-edit-different-things), [editor workflows](editor-workflows.md#tedit-put-a-native-document-and-get-it-into-a-new-editor), [application profiles](application-profiles.md), [SEdit and TEdit input specification](editor-input-reimplementation-specification.md), [guided session](../tour/medley/guided-session.md), [application atlas](../tour/medley/applications.md#core-interactive-environment-and-editors). **Reviewed native UI:** [`tedit-scratch-text.png`](../assets/medley-screenshots/index.md#editor-details) and [`tedit-put-completed.png`](../assets/medley-screenshots/index.md#tedit-put-completed).
- **Current boundary & open gaps:** Scratch open, TTY transfer, text insertion with `*` dirty marker, Middle-title `Put` (native v3 `.tedit` trailer `0x7aba`), `Quit`, `Get` reopen into a second window, and startup lookup/prompt/menu-projection oracles are witnessed. Rich character/paragraph looks, Expanded Menu, cold-boot reopen, and unexercised command bodies remain open.

### M05 DEdit

- **Release coverage & staging:** **2** compiled module paths (`library/DEDIT.LCOM`, `DEDITPP`), **0** fallback; **0** `lisp.dribble`, **0** `full.dribble`, **0** `apps.dribble`, **0** literal loadup source targets ([census rollup](software-census-data.md#area-rollup)). On-disk only; must be explicitly loaded (e.g., `(IL:FILESLOAD DEDIT)`), which switches `EDITMODE` away from SEdit in source.
- **UI substrate:** Native `IL:CREATEW`, `IL:WINDOWPROP`, and `BITBLT` (sourced).
- **Museum coverage:** [Software guide](software.md#profile-and-evidence), [program analysis](program-analysis.md#exec-input-and-the-editor-handoff), [application atlas](../tour/medley/applications.md#core-interactive-environment-and-editors). **Reviewed native UI:** None (open gap).
- **Current boundary & open gaps:** Runtime absence in fresh `full.sysout` (`IL:DEDITL` and `IL:DEDITIT` unbound; `(il:editmode)` equals `SEDIT:SEDIT`) is verified. Manual loading, interactive DEdit operation, specification, and screenshots remain open.

---

## Browsing, analysis, help, and workspaces (M06–M15)

### M06 HelpSys and DInfo

- **Release coverage & staging:** **2** compiled module paths (`HELPSYS`, `DINFO`), **0** fallback; **0** `lisp.dribble`, **4** `full.dribble` log occurrences, **0** `apps.dribble`, **2** literal source targets ([census rollup](software-census-data.md#area-rollup)). Pairs with `medley/docs/dinfo/` (`IRM.HASHFILE`, `IRM.DINFOGRAPH`, 33 `.TEDIT` files); boots active in `full.sysout` with `DInfo` in the background menu and `IRM.HOST&DIR` set to `{MEDLEY}<docs>dinfo>`.
- **UI substrate:** Native `WINDOWPROP`, native menus, and read-only `TEdit` views; not CLIM.
- **Museum coverage:** [Online help](online-help.md) (inert offline index analysis), [DInfo help workflow](help-workflow.md), [HelpSys and DInfo reimplementation specification](help-reimplementation-specification.md), [application atlas](../tour/medley/applications.md#browsing-analysis-help-and-workspaces). **Reviewed native UI:** [`dinfo-lookup-menu.png`](../assets/medley-screenshots/index.md#dinfo-lookup-menu) (menu header only; zero manual prose retained).
- **Current boundary & open gaps:** Background-menu `DInfo`, `Lookup!`, compact `IRM.LOOKUP` hit/silent-miss, unconfigured-directory control, and the bounded `Help-Full`/`Help-Apps` contract are verified; `APPS-INIT` still contains a legacy `/usr/local/interlisp/.../HELPSYS.LCOM` load path. No licensed or full manual body prose is republished; unexercised search/chord/external-PDF paths remain open.

### M07 Inspector and Describe

- **Release coverage & staging:** **5** compiled module paths (`INSPECT`, `DESCRIBE`, `CMLARRAYINSPECTOR`, `INSPECT-CLOSURE`, `TWODINSPECTOR`), **0** fallback; **7** `lisp.dribble` log occurrences, **0** `full`, **0** `apps`, **3** literal source targets ([census rollup](software-census-data.md#area-rollup)). Callable in Lisp starting in `lisp.sysout`.
- **UI substrate:** Native `CREATEW`, `WINDOWPROP`, selectable-item button/copy handlers, and `SCROLLBYREPAINTFN` (no application keyboard command table found in examined handlers); not CLIM.
- **Museum coverage:** [Browsing and inspection](browsing-and-inspection.md#inspector-return-a-live-selection-to-the-exec), [native window menu dispatch specification](window-menu-reimplementation-specification.md), [guided session](../tour/medley/guided-session.md), [application atlas](../tour/medley/applications.md#browsing-analysis-help-and-workspaces). **Reviewed native UI:** [`inspector-tagged-value.png`](../assets/medley-screenshots/index.md#inspector-tagged-value) and [`inspector-property-menu.png`](../assets/medley-screenshots/index.md#inspector-property-menu).
- **Current boundary & open gaps:** `As an ALIST` chooser, value selection, Middle-title `ReFetch`, `IT←selection` handoff, `Add tag`, `Set`/`Inspect` property popup routing, and Right-title `Close` are witnessed on `full.sysout`. Destructive `Set` mutation, `CMLARRAYINSPECTOR`, `INSPECT-CLOSURE`, `TWODINSPECTOR`, and `DESCRIBE` edge cases remain open.

### M08 FileBrowser

- **Release coverage & staging:** **2** compiled module paths (`FILEBROWSER`, `TABLEBROWSER`), **0** fallback; **0** `lisp.dribble`, **3** `full.dribble` log occurrences, **0** `apps.dribble`, **2** literal source targets ([census rollup](software-census-data.md#area-rollup)). Preloaded and registered in `full.sysout` (`BackgroundMenuCommands` `FileBrowser` and Exec `fb`); absent in `lisp.sysout`.
- **UI substrate:** Native `CREATEW` + `MENUWINDOW` + `TABLEBROWSER` (no application keyboard command table found in examined handlers); not CLIM.
- **Museum coverage:** [Browsing and inspection](browsing-and-inspection.md#filebrowser-make-a-directory-listing-current), [FileBrowser See diagnosis](filebrowser-see.md), [native window menu dispatch specification](window-menu-reimplementation-specification.md), [guided session](../tour/medley/guided-session.md), [application atlas](../tour/medley/applications.md#browsing-analysis-help-and-workspaces). **Reviewed native UI:** [`filebrowser-recomputed.png`](../assets/medley-screenshots/index.md#filebrowser-recomputed) and [`filebrowser-see-font-error.png`](../assets/medley-screenshots/index.md#filebrowser-see-font-error).
- **Current boundary & open gaps:** Disposable `{DSK}` listing, row selection, `Sort` popup, `Thin` item, manual `Recompute`, and idle menu dispatch are witnessed. **Known blocker:** **See** fails on plain text with `Illegal font family` (`DEFAULTFONT`) because `IL::TEDIT-SEE` requests a `PDF` font component whose PostScript metrics directory is omitted from the release tarball (scoped display-only `IL::TEDIT-SEE` workaround verified without repairing the button). Delete/Expunge/Copy/Rename/Edit flows remain open.

### M09 Grapher

- **Release coverage & staging:** **2** compiled module paths (`GRAPHER`, `GRAPHZOOM`), **0** fallback; **0** `lisp.dribble`, **2** `full.dribble` log occurrences, **0** `apps.dribble`, **2** literal source targets ([census rollup](software-census-data.md#area-rollup)). Preloaded in `full.sysout`; in `apps.sysout`, `notecards/patches/GRAPHERPATCH.LCOM` (owned under `M13`) patches 30+ Grapher functions.
- **UI substrate:** Native Interlisp `WINDOW` + `WINDOWPROP` + bitmap drawing (no application keyboard command table found in examined handlers); not CLIM.
- **Museum coverage:** [Browsing and inspection](browsing-and-inspection.md#grapher-make-one-node-stand-out), [native window menu dispatch specification](window-menu-reimplementation-specification.md), [guided session Stop 7](../tour/medley/guided-session.md#7-draw-and-box-a-node-in-grapher), [application atlas](../tour/medley/applications.md#browsing-analysis-help-and-workspaces). **Reviewed native UI:** [`grapher-border-action-boundaries.gif`](../assets/medley-screenshots/index.md#grapher-border-action-boundaries) (3-frame action-boundary clip embedded at Stop 7, superseding active embedding of `grapher-boxed-root.png`).
- **Current boundary & open gaps:** `LAYOUTSEXPR`/`SHOWGRAPH`, Right-hold edit menu, `Border` node highlight, `STOP` close, and editable-graph menu dispatch are witnessed. Node move/add/delete/relabel, custom callbacks, `GRAPHZOOM`, and `GRAPHERPATCH` behavioral deltas remain open.

### M10 MasterScope

- **Release coverage & staging:** **5** compiled module paths (`MSANALYZE`, `MSCOMMON`, `MSPARSE`, `MASTERSCOPE`, and `internal/MSX.LCOM`), **0** fallback; **0** `lisp.dribble`, **7** `full.dribble` log occurrences, **0** `apps.dribble`, **3** literal source targets ([census rollup](software-census-data.md#area-rollup)). Ships companion `medley/loadups/fuller.database` (4.5 MB). Ready at boot in `full.sysout` via the Exec `.` command and `MSMARKCHANGED` hook. (`MSX.LCOM` is one of three compiled files without a same-directory source candidate in the [release inventory](release-inventory.md#files-and-bytes).)
- **UI substrate:** Native Exec `.` line command (no separate window/keymap on the query path); `. EDIT` hands off to `SEdit` and `SHOW PATHS` delegates to `Grapher`.
- **Museum coverage:** [Program analysis](program-analysis.md), [development tools specification](development-tools-reimplementation-specification.md), [application atlas](../tour/medley/applications.md#browsing-analysis-help-and-workspaces). **Reviewed native UI:** [`masterscope-refreshed-callers.png`](../assets/medley-screenshots/index.md#masterscope-refreshed-callers).
- **Current boundary & open gaps:** `. ANALYZE`, `. WHO CALLS`, automatic reanalysis after redefinition, `. WHO DOES ... CALL`, `? .`, malformed-sentence error, and `. EDIT` handoff to SEdit are witnessed. File-based sets, compiled-only definitions, `fuller.database` queries, `SHOW PATHS`, and full MasterScope grammar remain open.

### M11 File Package and file utilities

- **Release coverage & staging:** **8** compiled module paths (`FILEPKG.LCOM`, `LOADFNS.LCOM`, `COMPARE.LCOM`, `WHERE-IS.DFASL`, `CASH-FILE.DFASL`, `COPYFILES.LCOM`, `FILE-UPDATE.LCOM`, `PRETTYFILEINDEX.LCOM`), **0** fallback; **6** `lisp.dribble` log occurrences, **7** `full.dribble`, **0** `apps.dribble`, **6** literal source targets ([census rollup](software-census-data.md#area-rollup)). Ships `medley/loadups/whereis.hash` (2.37 MB), pointed to by `MEDLEYDIR`.
- **UI substrate:** Non-GUI resident-definition and file-management subsystem driven through native `Exec (XCL)`; not CLIM.
- **Museum coverage:** [File Package workflow](file-package.md), [application atlas](../tour/medley/applications.md#browsing-analysis-help-and-workspaces). **Reviewed native UI:** [`file-package-cold-load.png`](../assets/medley-screenshots/index.md#file-package-cold-load).
- **Current boundary & open gaps:** Two-process `full.sysout` round trip (`ADDTOFILE`, `WHEREIS`, 581-byte `MAKEFILE`, fresh-process `IL:LOAD` restoring function and `WHEREIS` membership) is witnessed. Remakes after edits, `LOADFNS`/`LOADVARS`, `MAKEFILE` compilation, `whereis.hash` (`FILES=T`), `COMPARE`, `COPYFILES`, and a dedicated behavioral specification remain open.

### M12 Rooms

- **Release coverage & staging:** **24** compiled module paths (entire `medley/rooms/` subtree), **0** fallback; **0** `lisp.dribble`, **0** `full.dribble`, **15** `apps.dribble` log occurrences (including 1 extensionless Rooms path record), **15** literal source targets ([census rollup](software-census-data.md#area-rollup)). Preloaded in `apps.sysout` (`ROOMS:RESET` fbound before activation), but absent from the background menu until the user activates `ROOMS` under **ACTIVATE FEATURES** (or sets `RUNROOMS=true`).
- **UI substrate:** Native Interlisp windows, `BUTTONS`, `WINDOWPROP`, and menus; not CLIM.
- **Museum coverage:** [Application profiles](application-profiles.md#rooms-from-loaded-code-to-a-live-workspace), [`apps.sysout` desktop specification](apps-desktop-reimplementation-specification.md), [Apps guided tour](../tour/medley/apps-session.md), [application atlas](../tour/medley/applications.md#browsing-analysis-help-and-workspaces). **Reviewed native UI:** [`rooms-operations-menu.png`](../assets/medley-screenshots/index.md#rooms-operations-menu).
- **Current boundary & open gaps:** Cold activation, `Make Room`, direct `Go to Room` switching, `Make Door` placement and door-click return, and `A0`/`A1` menu/window override contracts are witnessed. Suite persistence, arbitrary multi-room layouts, and residual `O-ROOM-*` obligations remain open.

### M13 NoteCards

- **Release coverage & staging:** **69** compiled module paths (entire bundled `notecards/` subtree, pinned independently at [`Interlisp/notecards` `3596e76`](https://github.com/Interlisp/notecards/tree/3596e769bc9f8682f865d2bdec99fbd1cb5438b3)), **0** fallback; **0** `lisp.dribble`, **0** `full.dribble`, **26** `apps.dribble` log occurrences, **20** literal source targets across `NOTECARDS` and `NCCONFIG` ([census rollup](software-census-data.md#area-rollup)). Preloaded in `apps.sysout` (`IL:|NC.BringUpNoteCardsIcon|` fbound before activation), activated separately via `NOTECARDS` under **ACTIVATE FEATURES** (or `RUNNOTECARDS=true`).
- **UI substrate:** Native `NCINTERFACE` menus + `TEdit` (`NCTEXTCARD`) + `Grapher` (`NCBROWSERCARD`, with `GRAPHERPATCH`); not CLIM.
- **Museum coverage:** [Software guide](software.md#notecards-separate-source-bundled-code-separate-activation), [application profiles](application-profiles.md#notecards-activation-does-not-create-a-note), [fresh-process NoteFile reopen](notecards-reopen.md), [linked NoteCards and writable cold reopen](notecards-linked.md), [`apps.sysout` desktop specification](apps-desktop-reimplementation-specification.md), [Apps guided tour](../tour/medley/apps-session.md), [application atlas](../tour/medley/applications.md#browsing-analysis-help-and-workspaces). **Reviewed native UI:** [`notecards-synthetic-card.png`](../assets/medley-screenshots/index.md#notecards-synthetic-card) and [`notecards-cold-browser.png`](../assets/medley-screenshots/index.md#notecards-cold-browser).
- **Current boundary & open gaps:** Guarded empty-`notefiles` activation, NoteFile creation/opening, Text and one-node Browser card creation/checkpointing, cold read-only reopen, and synthetic linked FileBox/Browser writable cold reopen checks are witnessed. Shipped example notefiles, other card types, full dynamic menus, residual `O-NC-*`/`O-CARD-*` obligations, and upstream licensing for `notecards/` remain open or unverified.

### M14 CLOS and class browser

- **Release coverage & staging:** **40** compiled module paths (entire `medley/clos/` subtree, 1991 PCL-based CLOS plus `WEB-EDITOR` and `NEW-CLOS-BROWSER`), **0** fallback; **0** `lisp.dribble`, **0** `full.dribble`, **41** `apps.dribble` log occurrences (including 38 CLOS load notices), **39** literal source targets (`LOADUP-CLOS` + `clos/defsys.lisp`) ([census rollup](software-census-data.md#area-rollup)). Absent in `lisp.sysout` and `full.sysout`; boot-active in `apps.sysout` (`Apps.ActivateCLOS` adds `"CLOS Browse Class"` to `BackgroundMenuCommands` before clicking any feature button).
- **UI substrate:** `WEB-EDITOR` over native `IL:WINDOWPROP` + `Grapher`; not CLIM, and distinct from Interlisp `RECORD`, Xerox `LOOPS` (`M31`), and `CommonLoops`.
- **Museum coverage:** [History and architecture](history-and-architecture.md#3-records-and-object-systems), [application profiles](application-profiles.md#clos-available-at-boot), [`apps.sysout` desktop specification](apps-desktop-reimplementation-specification.md), [Apps guided tour](../tour/medley/apps-session.md), [application atlas](../tour/medley/applications.md#browsing-analysis-help-and-workspaces). **Reviewed native UI:** [`clos-browser-synthetic-class.png`](../assets/medley-screenshots/index.md#clos-browser-synthetic-class).
- **Current boundary & open gaps:** Boot-time `DEFCLASS`/`MAKE-INSTANCE`, `"CLOS Browse Class"` menu presence, and programmatic `(clos-browser:browse-class ...)` placement are witnessed. Interactive background-menu package submenus, graph-based class editing, and full MOP/PCL conformance remain open.

### M15 BUTTONS

- **Release coverage & staging:** **1** compiled module path (`medley/lispusers/BUTTONS.LCOM`), **0** fallback; **0** `lisp.dribble`, **0** `full.dribble`, **1** `apps.dribble` log occurrence, **1** literal source target ([census rollup](software-census-data.md#area-rollup)). Preloaded in `apps.sysout`; `LOADUP-APPS` strips `"Button Control"` from the background menu while `APPS-INIT` constructs the **ACTIVATE FEATURES** and **DOCUMENTATION** desktop button strips on boot.
- **UI substrate:** Native Interlisp windows with custom `BUTTONEVENTFN`; not CLIM.
- **Museum coverage:** [Application profiles](application-profiles.md), [`apps.sysout` desktop specification](apps-desktop-reimplementation-specification.md), [application atlas](../tour/medley/applications.md#browsing-analysis-help-and-workspaces). **Reviewed native UI:** Open gap (`APPS-INIT` feature buttons were exercised locally; no dedicated published crop).
- **Current boundary & open gaps:** `APPS-INIT` activation button clicks and compaction are witnessed; **DOCUMENTATION** buttons invoke `ShellBrowse` on external `https://` URLs (blocked in sandbox), and direct `CREATE-BUTTON`/`EDIT-BUTTON` authoring remains open.

---

## Diagnostics, debugging, processes, and profiling (M16–M21)

### M16 PSW and processes

- **Release coverage & staging:** **2** compiled module paths (`PROC`, `COROUTINE`), **0** fallback; **3** `lisp.dribble` log occurrences, **0** `full`, **0** `apps`, **1** literal source target ([census rollup](software-census-data.md#area-rollup)). `PROC` is bootloaded in `lisp.sysout`; `PSW` is registered in `BackgroundMenuCommands`.
- **UI substrate:** Native `CREATEW`, `MENU`, `ADDMENU`, and `ATTACHWINDOW`; not CLIM.
- **Museum coverage:** [System observation](system-observation.md#psw-inspect-the-keyboard-owner-and-its-stack), [input and windows](input-and-windows.md), [application atlas](../tour/medley/applications.md#diagnostics-debugging-processes-and-profiling). **Reviewed native UI:** [`psw-exec-backtrace.png`](../assets/medley-screenshots/index.md#psw-exec-backtrace).
- **Current boundary & open gaps:** Safe read-only `PSW` placement, `WHO?`, attached `Process backtrace` (`BT`), and two-stage `Close` are witnessed on `full.sysout`. Destructive process controls (`KILL`, `BREAK`, `RESTART`, `WAKE`, `SUSPEND`, `KBD←`) were intentionally unexercised on system processes; `BTV`/`BTV*`/`BTV!`, `INFO`, stale-window refresh, and a dedicated PSW specification remain open.

### M17 Debugger and backtrace

- **Release coverage & staging:** **4** compiled module paths (`DEBUGGER`, `DEBUGEDIT`, `IL-ERROR-STUFF`, `STACKFNS`), **0** fallback; **8** `lisp.dribble` log occurrences, **0** `full`, **0** `apps`, **4** literal source targets ([census rollup](software-census-data.md#area-rollup)). Active starting in `lisp.sysout`; `MEDLEYDIR-INIT` sets `AUTOBACKTRACEFLG` to `ALWAYS`.
- **UI substrate:** Native `IL:CREATEW` + `IL:WINDOWPROP` debugger terminal, auto-backtrace pane, and middle-button `IL:MENU`; not CLIM.
- **Museum coverage:** [Debugging and tracing](debugging-and-tracing.md#pause-a-call-then-decide-what-to-do-with-it), [development tools specification](development-tools-reimplementation-specification.md), [application atlas](../tour/medley/applications.md#diagnostics-debugging-processes-and-profiling). **Reviewed native UI:** [`debugger-breakpoint-ok-menu.png`](../assets/medley-screenshots/index.md#debugger-breakpoint-ok-menu).
- **Current boundary & open gaps:** `BREAKPOINT` entry with auto-backtrace, Middle-title `OK`, `EVAL`→`VALUE`→`OK`, `RETURN <expr>`, and `^` abort are witnessed. Frame selection/editing (`DEBUGEDIT`), restartable conditions, nested breaks, interrupt keys, and full debugger-command closure remain open.

### M18 Trace, Break, Advise and Stepper

- **Release coverage & staging:** **3** compiled module paths (`BREAK-AND-TRACE`, `CMLSTEP`, `ADVISE`), **0** fallback; **6** `lisp.dribble` log occurrences, **0** `full`, **0** `apps`, **3** literal source targets ([census rollup](software-census-data.md#area-rollup)). Callable in Lisp starting in `lisp.sysout` (`BREAKIN`/`UNBREAKIN` were historically removed in Lyric/Medley 1.0).
- **UI substrate:** Native `WINDOW` (`*Trace-Output*`), inline `IL:ASKUSER` in Exec (`STEP`), and function wrappers; not CLIM.
- **Museum coverage:** [Debugging and tracing](debugging-and-tracing.md), [development tools specification](development-tools-reimplementation-specification.md), [application atlas](../tour/medley/applications.md#diagnostics-debugging-processes-and-profiling). **Reviewed native UI:** Open gap (`*Trace-Output*`, `STEP`, and `ADVISE` captures remain local; `BREAKPOINT` is reviewed under M17).
- **Current boundary & open gaps:** Sequential scratch `XCL:BREAK-FUNCTION`, `TRACE`/`UNTRACE`, single-key interpreted `STEP`, and `:before` `XCL:ADVISE-FUNCTION` (`XCL:ARGLIST`) are witnessed. Compiled stepping, around/after advice composition, conditional breaks, and residual development-tool TODO obligations remain open.

### M19 Spy and Breakdown

- **Release coverage & staging:** **2** compiled module paths (`BRKDWN` in `lisp.dribble`, `SPY` in `full.dribble`), **0** fallback; **2** `lisp.dribble`, **2** `full.dribble`, **0** `apps.dribble`, **2** literal source targets ([census rollup](software-census-data.md#area-rollup)). In `full.sysout`, `IL::SPY.TREE`, `IL:BREAKDOWN`, and `IL:BRKDWNRESULTS` are fbound (`IL:BRKDWN` is a module filename, not a bound function).
- **UI substrate:** `Grapher` over native Interlisp windows (`SPY`) and Exec diagnostics (`BRKDWN`); not CLIM.
- **Museum coverage:** [System observation](system-observation.md#spy-sample-a-bounded-synthetic-workload), [application atlas](../tour/medley/applications.md#diagnostics-debugging-processes-and-profiling). **Reviewed native UI:** Open gap (captures remain local pending review).
- **Current boundary & open gaps:** `SPY` gathered 83 stack samples and opened **`SPY T, 83 samples`** (clipped viewport); **`IL:BREAKDOWN` is blocked at install** (`Unexpected BRKFN passed to BREAK0: IL:BRKDWN2`) due to a source mismatch with `BREAK-AND-TRACE`. `SPY.BUTTON`, `WITH.SPY`, graph scrolling, and a behavioral specification remain open.

### M20 DWIM, CLISP, history and undo

- **Release coverage & staging:** **9** compiled module paths (`HIST`, `UNDO`, `CMLUNDO`, `SPELL`, `DWIM`, `WTFIX`, `CLISP`, `DWIMIFY`, `CLISPIFY`), **0** fallback; **17** `lisp.dribble` log occurrences, **0** `full`, **0** `apps`, **8** literal source targets ([census rollup](software-census-data.md#area-rollup)). Preloaded in `lisp.sysout`, with `(DWIM 'C)` initialized in `LOADUP-LISP`. (`CLISP` is Interlisp's Conversational LISP syntax translator, not Common Lisp.)
- **UI substrate:** Non-GUI language, evaluator, and history infrastructure integrated with `Exec`.
- **Museum coverage:** Partial coverage in [XCL evaluation specification](xcl-evaluation-reimplementation-specification.md) and [Exec input specification](exec-input-reimplementation-specification.md); [application atlas](../tour/medley/applications.md#diagnostics-debugging-processes-and-profiling). **Reviewed native UI:** No standalone UI.
- **Current boundary & open gaps:** Cons-copying for undoable ordinary forms and `LISPXHISTORY` retention are witnessed. Interactive `UNDO`/`REDO`/`FIX`/`USE`, DWIM spelling correction, and CLISP translation remain open.

### M21 Session lifecycle and memory management

- **Release coverage & staging:** **3** compiled module paths (`IDLER`, `GAINSPACE`, `VMEM`), **0** fallback; **4** `lisp.dribble` log occurrences, **0** `full`, **0** `apps`, **2** literal source targets ([census rollup](software-census-data.md#area-rollup)). `Idle` and `SaveVM` appear in `full.sysout`'s background menu (`LOADUP-FULL` sets `IDLE.PROFILE` timeout to `0`).
- **UI substrate:** Native display/VM lifecycle triggers and prompts; not CLIM.
- **Museum coverage:** [Runtime evidence](runtime.md), [editor workflows](editor-workflows.md), [`containers/medley/README.md`](../../containers/medley/README.md), [application atlas](../tour/medley/applications.md#diagnostics-debugging-processes-and-profiling). **Reviewed native UI:** No dedicated UI visual.
- **Current boundary & open gaps:** Clean `(IL:LOGOUT)` across all three sysouts and semantic `--resume` survival via the launcher are witnessed; host `stop` is never a guest save. `SaveVM`, `Idle` screensaver activation, and `GAINSPACE` remain open.

---

## Graphics, drawing, communications, and hardcopy (M22–M26)

### M22 Bitmap editor, Paint and Snap

- **Release coverage & staging:** **2** compiled module paths explicitly owned here (`library/EDITBITMAP`, `sources/PAINTW`; core `IL:EDITBM` lives in `HLDISPLAY` under `M36`, `SNAPW` in `WINDOW` under `M02`, and `IL:MODERNWINDOW` in `MODERNIZE` under `M02`), **0** fallback; **2** `lisp.dribble`, **2** `full.dribble`, **0** `apps.dribble`, **2** literal source targets ([census rollup](software-census-data.md#area-rollup)). `Snap` is in Background and Window menus; `Paint` is in the Window menu.
- **UI substrate:** Native Interlisp bitmap/window drawing and menus; not CLIM.
- **Museum coverage:** [Application profiles](application-profiles.md#read-the-profile-before-reading-the-desktop), [application atlas](../tour/medley/applications.md#graphics-drawing-communications-and-hardcopy). **Reviewed native UI:** Open gap (`EDITBM` captures remain local pending review).
- **Current boundary & open gaps:** Profile contrast verified: `(il:editbm (il:bitmapcreate 8 8))` fails in `lisp.sysout` on undefined `IL:MODERNWINDOW` but opens an 8×8 grid and toggles a cell in `full.sysout`. `IL:EDIT.BITMAP`, `Paint`, `Snap`, saving bitmaps, and a specification remain open.

### M23 Sketch

- **Release coverage & staging:** **8** compiled module paths (entire `medley/library/sketch/` subtree plus `LOAD-SKETCH`), **0** fallback; **0** `lisp.dribble`, **0** `full.dribble`, **0** `apps.dribble`, **0** literal loadup source targets ([census rollup](software-census-data.md#area-rollup)). On-disk only; load `SKETCH.LCOM` directly rather than historical floppy-swap `LOAD-SKETCH`.
- **UI substrate:** Native `CREATEW`, `WINDOWPROP`, attached `MENUWINDOW` palette, and `IMAGEOBJ`; not CLIM.
- **Museum coverage:** [Optional software: Sketch](optional-software.md#sketch), [application atlas](../tour/medley/applications.md#graphics-drawing-communications-and-hardcopy). **Reviewed native UI:** [`sketch-palette-rectangle.png`](../assets/medley-screenshots/index.md#sketch-palette-rectangle).
- **Current boundary & open gaps:** Loading `SKETCH.LCOM`, Background menu `Sketch`, placing **Viewer onto a sketch** with attached palette, and drawing a rectangle are witnessed on `full.sysout`. Saving, exporting, undo, TEdit embedding, and a specification remain open.

### M24 Chat and terminal clients

- **Release coverage & staging:** **12** compiled module paths (`CHAT`, `CHATDECLS`, `TEDIT-CHAT`, `CHATTERMINAL`, `DMCHAT`, `NSCHAT`, `TTYCHAT`, `UNIXCOMM`, `UNIXCHAT`, `UNIXTELNET`, `VT100KP`, `VTCHAT`), **0** fallback; **0** `lisp.dribble`, **8** `full.dribble` log occurrences, **0** `apps.dribble`, **3** literal source targets ([census rollup](software-census-data.md#area-rollup)). `Chat` appears in `full.sysout`'s background menu; `UNIXCHAT` registers `SHELL` over `UNIXCOMM`.
- **UI substrate:** Native Interlisp display/terminal window (and `TEdit` variant); not CLIM.
- **Museum coverage:** [Application atlas](../tour/medley/applications.md#graphics-drawing-communications-and-hardcopy) and census only (no standalone dossier or specification). **Reviewed native UI:** None (sandbox-blocked).
- **Current boundary & open gaps:** **Sandbox-blocked for network and host shells.** Bubblewrap runs with `--unshare-net` and mounts no `/usr` or host shell utilities, so `Chat` in the background menu does not imply working remote terminal or shell access. Disconnected UI inspection remains open.

### M25 Lafite

- **Release coverage & staging:** **19** compiled module paths (entire `medley/library/lafite/` subtree), **0** fallback; **0** `lisp.dribble`, **0** `full.dribble`, **0** `apps.dribble`, **0** literal loadup source targets ([census rollup](software-census-data.md#area-rollup)). On-disk only; loading `LAFITE.LCOM` registers `Mail` in the background menu separately from turning Lafite on.
- **UI substrate:** Native `MENUWINDOW`/`WINDOWPROP` + `TEdit` + `ATTACHEDWINDOW`; not CLIM.
- **Museum coverage:** [Optional software: Lafite](optional-software.md#lafite), [application atlas](../tour/medley/applications.md#graphics-drawing-communications-and-hardcopy). **Reviewed native UI:** [`lafite-no-mail-handler.png`](../assets/medley-screenshots/index.md#lafite-no-mail-handler).
- **Current boundary & open gaps:** Loading `LAFITE.LCOM` and activating `Mail` → `Turn Lafite on` are witnessed on `full.sysout`, opening the front panel reporting **No Mail Handler Loaded** and an empty `{DSK}<state>` browser. **Service-blocked / open:** Separate mail handler (`LAFITE-NSMAIL`/`LAFITE-UNIXMAIL`), external mail service, Get Mail, Send Mail, and specification.

### M26 Hardcopy and printing

- **Release coverage & staging:** **7** compiled module paths (`HARDCOPY`, `POSTSCRIPTSTREAM`, `INTERPRESS`, `PDFSTREAM`, `UNIXPRINT`, `NSPRINT`, `DOSPRINT`), **0** fallback; **4** `lisp.dribble`, **7** `full.dribble`, **0** `apps.dribble`, **5** literal source targets ([census rollup](software-census-data.md#area-rollup)). `Hardcopy` and `PS Orientation` appear in `full.sysout`'s background menu.
- **UI substrate:** Native image-stream drivers (`POSTSCRIPT`, `INTERPRESS`, `PDF`) with Background/Window menu triggers; not CLIM.
- **Museum coverage:** [Release inventory](release-inventory.md) (documents omitted `medleyinterpressfonts` and `medleypostscriptfonts`), [FileBrowser See](filebrowser-see.md) (missing PostScript font-metric interaction), [application atlas](../tour/medley/applications.md#graphics-drawing-communications-and-hardcopy). **Reviewed native UI:** None (open gap).
- **Current boundary & open gaps:** **Printer-blocked** (no spooler/printer in sandbox; PostScript/Interpress font metric trees omitted from tarball). Writing a PostScript or PDF image file to `/state` and documenting a standalone dossier/spec remain open.

---

## Infrastructure layers and out-of-profile historical systems (M27–M33)

### M27 Sysout, loadup and greetings

- **Release coverage & staging:** **10** compiled module paths (`medley/greetfiles/`, `medley/internal/loadups/`, `LOADUP-*`, `MAIKOLOADUPFNS`, `MEDLEYDIR`, `MAKEINIT`), **0** fallback; **2** `lisp.dribble`, **0** `full.dribble`, **2** `apps.dribble` log occurrences, **2** literal source targets ([census rollup](software-census-data.md#area-rollup)). Accompanies 4 `.sysout` images (`lisp.sysout`, `full.sysout`, `apps.sysout`, internal `starter.sysout`) and 6 `.dribble` logs.
- **UI substrate:** Infrastructure (page-indexed Lisp VM snapshots and startup greetfiles; no standalone GUI).
- **Museum coverage:** [Runtime evidence](runtime.md), [application profiles](application-profiles.md), [sysout reimplementation specification](sysout-reimplementation-specification.md), [application atlas](../tour/medley/applications.md#infrastructure-layers-and-out-of-profile-historical-systems). **Reviewed native UI:** Not applicable (no standalone UI).
- **Current boundary & open gaps:** All three user sysouts boot and exit cleanly; IFPAGE/FPTOVP inspection and headless Maiko overlay + `-m 256` handoff are verified. Post-dispatch boot, writer/save, and packaged X11 display hooks remain reserved (`TODO-SOURCE-CLOSURE`).

### M28 Host file interfaces

- **Release coverage & staging:** **9** compiled module paths (`DSK`, `UFS`, `UFSCALLC`, `FILEIO`, `THINFILES`, `LOCALFILE`, `CMLPATHNAME`, `CMLFILESYS`, `PSEUDOHOSTS`), **0** fallback; **15** `lisp.dribble`, **2** `full.dribble`, **0** `apps.dribble`, **9** literal source targets ([census rollup](software-census-data.md#area-rollup)). Backed by Maiko `dsk.c` and `ufs.c` SUBRs bridging `{DSK}` (versioned `.~n~`) and `{UNIX}` (literal).
- **UI substrate:** Infrastructure (no standalone GUI).
- **Museum coverage:** [Host files reimplementation specification](host-files-reimplementation-specification.md), [application atlas](../tour/medley/applications.md#infrastructure-layers-and-out-of-profile-historical-systems). **Reviewed native UI:** Not applicable.
- **Current boundary & open gaps:** 11-group Maiko C oracle plus bounded live guest open/close/mutation/case/stream round trips are verified. `TODO-RUNTIME-GUEST-FAILURE`, full pathname grammar, and general stream codecs remain open.

### M29 Display fonts

- **Release coverage & staging:** **7** compiled module paths (`ACFONT`, `FONT`, `FONTPROFILE`, `FONT-DEBUG`, `IMPORTFONTS`, `MCCSFONTS`, `MEDLEYFONTFORMAT`), **0** fallback; **7** `lisp.dribble`, **0** `full`, **0** `apps`, **2** literal source targets ([census rollup](software-census-data.md#area-rollup)). Pairs with **310 `.MEDLEYDISPLAYFONT`** containers under `medley/fonts/medleydisplayfonts/` (306 v2, 4 v1); Interpress and PostScript font trees are omitted from the archive.
- **UI substrate:** Infrastructure (raster font containers and charset dispatch; no standalone GUI).
- **Museum coverage:** [Display fonts](display-fonts.md), [FileBrowser See](filebrowser-see.md), [application atlas](../tour/medley/applications.md#infrastructure-layers-and-out-of-profile-historical-systems). **Reviewed native UI:** Not applicable (no extracted glyphs committed).
- **Current boundary & open gaps:** All 310 files inspected offline without glyph extraction (2,050 direct bitmaps, 4,455 indirect slots, one tolerated `HELVETICA18-BRR` `CHARSETNO` mismatch). Live font selection and indirect-resolution runtime checks remain open.

### M30 Maiko VM and URaid

- **Release coverage & staging:** **6** compiled module paths (`TELERAID.LCOM`, `LLCODE.LCOM`, `LLFAULT.LCOM`, `LLGC.LCOM`, `LLINTERP.LCOM`, `MAIKOETHER.LCOM`), **0** fallback; **6** `lisp.dribble`, **0** `full`, **0** `apps`, **1** literal source target ([census rollup](software-census-data.md#area-rollup)). Pairs with host ELF64 binary `maiko/linux.x86_64/ldex` (`RELEASE=351`, classic X11 backend, which also implements low-level `URaid`).
- **UI substrate:** Host C bytecode virtual machine and emergency low-level console `URaid`; not CLIM.
- **Museum coverage:** [History and architecture](history-and-architecture.md), [virtual machine specification](virtual-machine-reimplementation-specification.md), [runtime evidence](runtime.md), [application atlas](../tour/medley/applications.md#infrastructure-layers-and-out-of-profile-historical-systems). **Reviewed native UI:** Not applicable (`URaid` unexercised).
- **Current boundary & open gaps:** Classic X11 `ldex` boots all three sysouts and 70 opcodes are verified by C source oracle plus Exec smoke output. Released `ldex` opcode/UFN/allocator/interrupt traces, SDL (`ldesdl`), multiwindow mode, alternate keymaps, and live `URaid` remain open.

### M31 External LOOPS

- **Release coverage & staging:** **0** compiled modules in the pinned release archive ([census rollup](software-census-data.md#area-rollup)). Lives outside the archive in separate public repository [`Interlisp/loops` at `8508dd0d`](https://github.com/Interlisp/loops/tree/8508dd0d9af4b237c4f18c05d6655fefc621dfa3); bundled migration files `IL-LOOPS`/`H-LOOPS.HKB` are not a LOOPS installation.
- **UI substrate:** Native Interlisp windows, `Grapher`, and `BackgroundMenuCommands` (`Loops Icon`); not CLIM and distinct from CLOS (`M14`).
- **Museum coverage:** [Software guide](software.md#loops-and-the-grammar-writers-workbench-are-outside-the-profile), [optional software: LOOPS](optional-software.md#loops), [application atlas](../tour/medley/applications.md#infrastructure-layers-and-out-of-profile-historical-systems). **Reviewed native UI:** [`loops-icon-browse-class.png`](../assets/medley-screenshots/index.md#loops-icon-browse-class).
- **Current boundary & open gaps:** Loading external `LOADLOOPS.DFASL` + `MEDLEY-PATCH.DFASL` in `full.sysout`, registering **Loops Icon**, and opening **Browse Class** on `Object` are witnessed. Source-first load, Truckin', Browse File, class mutation, and commercial LOOPS 2.0 parity remain open / out-of-profile.

### M32 Grammar Writer's Workbench

- **Release coverage & staging:** **0** compiled modules in the pinned release archive ([census rollup](software-census-data.md#area-rollup)). Historical Xerox PARC Lexical Functional Grammar environment (`lfg.sysout`), preserved separately under PARC's archived license restricting copying, redistribution, and reverse engineering.
- **UI substrate:** Out of scope (not inspected or run).
- **Museum coverage:** [Software guide](software.md#loops-and-the-grammar-writers-workbench-are-outside-the-profile), [coverage boundaries](coverage.md#explicit-boundaries), [preservation web](../lisp-machine-preservation-web.md#the-grammar-writers-workbench-system-image), [application atlas](../tour/medley/applications.md#infrastructure-layers-and-out-of-profile-historical-systems). **Reviewed native UI:** Out of scope.
- **Current boundary & open gaps:** Explicitly excluded from packaging, execution, and reverse engineering under license boundaries.

### M33 Physical D-machines and period releases

- **Release coverage & staging:** **0** compiled modules in the pinned release archive ([census rollup](software-census-data.md#area-rollup)). Covers historical Xerox workstation hardware (Dolphin, Dorado, Dandelion 1108/8010, Daybreak 1186/6085) and period software releases (Koto, Lyric, Medley 1.x, Medley 2.0/2.01, Venue 3.x) as distinct historical profiles.
- **UI substrate:** Historical boundary (physical D-machine microcode and displays are not emulated by Maiko).
- **Museum coverage:** [History and architecture](history-and-architecture.md#hardware-models-vs-software-releases), [historical release profiles](historical-release-profiles.md), [application atlas](../tour/medley/applications.md#infrastructure-layers-and-out-of-profile-historical-systems). **Reviewed native UI:** Out of profile.
- **Current boundary & open gaps:** Documented from period manuals and source profiles only; no period sysout boot or D-machine hardware emulation is claimed.

---

## Supplemental grouped release-archive areas (M34–M40)

These seven areas reconcile the remaining **451** compiled `.LCOM`/`.DFASL` modules in the pinned release archive without inflating internal runtime files, compilers, protocols, or unverified community contributions into standalone applications.

### M34 Lisp runtime and language substrate

- **Release coverage & staging:** **142** compiled module paths (all **142** grouped via `medley/sources/` directory fallback, e.g., `AARITH`, `ABASIC`, `ADDARITH`, `AERROR`, `AINTERRUPT`, `APRINT`, `LISP-PACKAGE`, `RECORD`, `XCL-PACKAGE`, `XCL-LOOP`, `XCL-HASH-LOOP`, `XCL-EXTRAS`); **195** `lisp.dribble` log occurrences (plus the ambiguous `MACROS` name notice shared with CLOS), **0** `full`, **0** `apps`, **69** literal source targets ([census rollup](software-census-data.md#area-rollup)).
- **UI substrate:** Non-GUI core Interlisp, Common Lisp, and Xerox Common Lisp runtime substrate.
- **Museum coverage:** [History and architecture](history-and-architecture.md), [XCL evaluation specification](xcl-evaluation-reimplementation-specification.md), [software census data](software-census-data.md#area-rollup). **Reviewed native UI:** Not applicable.
- **Current boundary & open gaps:** Exercised indirectly by every Medley boot and Exec witness; individual language modules beyond the XCL evaluation slice have no separate behavioral specification.

### M35 Compiler, FASL and code generation

- **Release coverage & staging:** **30** compiled module paths (`ACODE`, `BYTECOMPILER`, `COMPILE`, `CMLCOMPILE`, `D-ASSEM`, `DLAP`, `FASDUMP`, `FASLOAD`, `MACHINEINDEPENDENT`, `XCL-COMPILER`, `XCLC-*` family, plus `internal/FASL-DEBUG.LCOM` and `internal/XCLC-DEBUG.dfasl`), **0** fallback; **38** `lisp.dribble` log occurrences (plus the ambiguous `DLAP` name notice shared with CLOS), **0** `full`, **0** `apps`, **13** literal source targets ([census rollup](software-census-data.md#area-rollup)).
- **UI substrate:** Non-GUI compiler, assembler, and `.LCOM`/`.DFASL` binary loader substrate.
- **Museum coverage:** [Release inventory](release-inventory.md) and [software census data](software-census-data.md#area-rollup). **Reviewed native UI:** Not applicable.
- **Current boundary & open gaps:** `lisp.dribble` names specific compiler/FASL components, while saved residency beyond those records, active execution, and compiler/FASL behavioral specifications remain open.

### M36 Display, graphics and character support

- **Release coverage & staging:** **15** compiled module paths (`ADISPLAY`, `HLDISPLAY`, `LLDISPLAY`, `MAIKOBITBLT`, `XXFILL`, `XXGEOM`, `UNICODE-FORMATS`, plus `library/` modules `BIGBITMAPS`, `CHARCODETABLES`, `COLOR`, `JAPANESE`, `LLCOLOR`, `MAIKOCOLOR`, `SCALEBITMAP`, `UNICODE-TABLES`), **0** fallback; **16** `lisp.dribble`, **0** `full`, **1** `apps.dribble` log occurrence, **7** literal source targets ([census rollup](software-census-data.md#area-rollup)).
- **UI substrate:** Low-level native Interlisp bitmap, `BITBLT`, color, and character-encoding substrate (not CLIM).
- **Museum coverage:** [History and architecture](history-and-architecture.md#4-the-native-window-system), [input and windows](input-and-windows.md), [software census data](software-census-data.md#area-rollup). **Reviewed native UI:** Not applicable as a standalone app (underlies all native windows; `HLDISPLAY` also defines `IL:EDITBM` exercised under `M22`).
- **Current boundary & open gaps:** Core monochrome display primitives run on every boot; optional `COLOR`/`MAIKOCOLOR`, `JAPANESE`, `UNICODE-TABLES`, `BIGBITMAPS`, and `SCALEBITMAP` remain unaudited and unexercised at runtime.

### M37 Network protocols and remote device substrate

- **Release coverage & staging:** **18** compiled module paths (`10MBDECLS`, `10MBDRIVER`, `AUTHENTICATION`, `BSP`, `CLEARINGHOUSE`, `COURIER`, `DPUPFTP`, `LEAF`, `LLETHER`, `LLNS`, `LLNSDECLS`, `NSFILING`, `PUP`, `SPP`, `TRSERVER`, plus `library/` `ETHERRECORDS`, `NSMAINTAIN`, `REMOTEVMEM`), **0** fallback; **26** `lisp.dribble` log occurrences, **0** `full`, **0** `apps`, **13** literal source targets ([census rollup](software-census-data.md#area-rollup)).
- **UI substrate:** Non-GUI legacy Pup, XNS/Courier, Ethernet, and remote-file protocol stack.
- **Museum coverage:** [Software census data](software-census-data.md#area-rollup). **Reviewed native UI:** Not applicable.
- **Current boundary & open gaps:** **Sandbox-blocked** (`--unshare-net`, no `MAIKO_ENABLE_NETHUB` or remote Xerox network peer). `lisp.dribble` names specific protocol components, while saved residency beyond those records and active protocol execution or interoperability remain untested.

### M38 General bundled libraries

- **Release coverage & staging:** **19** compiled module paths (all **19** grouped via `medley/library/` directory fallback: `BROWSER`, `CHARDEVICE`, `CMLFLOATARRAY`, `DATABASEFNS`, `DES`, `FOREIGN-FUNCTIONS`, `GCHAX`, `HASH`, `HASH-FILE`, `MATCH`, `MATMULT`, `MULTI-ALIST`, `RDSYS`, `READNUMBER`, `SAMEDIR`, `TEXTMODULES`, `UNIXUTILS`, `virtualkeyboards/KEYBOARDEDITOR`, `virtualkeyboards/VIRTUALKEYBOARDS`); **4** `lisp.dribble`, **4** `full.dribble` (including `HASH`), **0** `apps.dribble`, **3** literal source targets ([census rollup](software-census-data.md#area-rollup)).
- **UI substrate:** Mixed non-GUI utility libraries plus unverified optional tools (such as `VIRTUALKEYBOARDS`/`KEYBOARDEDITOR`).
- **Museum coverage:** [Software census data](software-census-data.md#area-rollup); `HASH` is noted in [online help](online-help.md) and `MATMULT` is referenced by `SKETCH-OPS` in [optional software](optional-software.md#sketch). **Reviewed native UI:** None (open gap).
- **Current boundary & open gaps:** Only a small number of selected transcript occurrences appear in `lisp.dribble` and `full.dribble`; residency of the remaining modules is not inspected and they have not been individually audited or exercised.

### M39 LispUsers contributions

- **Release coverage & staging:** **204** compiled module paths (all **204** grouped via `medley/lispusers/` directory fallback, including contributed utilities and optional tools such as `ACE/*`, `ADDRESSBOOK`, `CALENDAR`, `DIR-TREE`, `EDITBG`, `EMACS`, `GRAPHCALLS`, `HISTMENU`, `IL-SIM`, `MAGNIFIER`, `MANAGER`, `PLAY`, `tmax/*`, `VSTATS`, `xerox-to-xbm`); **0** `lisp.dribble`, **0** `full.dribble`, **1** `apps.dribble` log occurrence, **1** literal source target ([census rollup](software-census-data.md#area-rollup)). (`DIR-TREE.LCOM` and `migration/IL-SIM.LCOM` are two of the three compiled modules without same-directory source candidates in the [release inventory](release-inventory.md#files-and-bytes).)
- **UI substrate:** Mixed contributed libraries and optional native-Interlisp UI tools (not individually audited; not CLIM claimed).
- **Museum coverage:** [Software census data](software-census-data.md#area-rollup), [release inventory](release-inventory.md), [application atlas](../tour/medley/applications.md#supplemental-grouped-release-archive-areas-m34-m40). **Reviewed native UI:** None (open gap).
- **Current boundary & open gaps:** Only one selected `apps.dribble` occurrence appears across these 204 fallback paths; residency of the remaining modules is not inspected, and none is individually audited, specified, or runtime-verified by the museum.

### M40 Internal and documentation tooling

- **Release coverage & staging:** **23** compiled module paths (all **23** grouped via `medley/internal/` and `medley/doctools/` directory fallbacks: 5 `doctools/IM*` manual-formatting modules `IMINDEX`, `IMNAME`, `IMTEDIT`, `IMTOOLS`, `IMTRAN` plus 18 `internal/` maintenance/AR/utility modules such as `ARCLEANUP`, `AREDIT`, `ARHACK`, `ARINDEX`, `ARQUERY`, `ARSREPORT`, `CHANGECONTROL`, `CONDITIONGRAPH`, `DUMPFILE`, `MAILCLIENT`, `MAINTAIN`, `MAKE-TCP-EXPORTS`, `MEDLEY-UTILS`, `READ-PRINT-PROFILE`); **0** `lisp.dribble`, **0** `full.dribble`, **0** `apps.dribble`, **0** literal loadup source targets ([census rollup](software-census-data.md#area-rollup)).
- **UI substrate:** Internal build, bug-report (AR), and documentation-production tooling (not individually audited).
- **Museum coverage:** [Software census data](software-census-data.md#area-rollup). **Reviewed native UI:** None (open gap).
- **Current boundary & open gaps:** Zero selected transcript occurrences across these 23 fallback paths; residency is not inspected, and none is audited or exercised at runtime.

## Sources and verification

- [Pinned Medley software census data](software-census-data.md) and generator [`scripts/medley-software-census.py`](../../scripts/medley-software-census.py) (`--check` verified against the pinned release and Git objects).
- [Medley Linux x86-64 release inventory](release-inventory.md) (schema-1 JSON digest `87ef168ef1e1e7613455b7146cca08d8834a7eecc10170bea4050b15373a4ddd`).
- Upstream pinned release [`medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e): [Medley `635f9f8f`](https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57), [Maiko `9259716e`](https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40), and bundled [NoteCards `3596e76`](https://github.com/Interlisp/notecards/tree/3596e769bc9f8682f865d2bdec99fbd1cb5438b3).
- [Medley coverage and evidence register](coverage.md), [Medley Interlisp application atlas](../tour/medley/applications.md), [curated Medley runtime screenshots](../assets/medley-screenshots/index.md), and [screenshot publication rights review](../screenshot-publication-rights-review.md).

Last verified: 2026-12-13.
