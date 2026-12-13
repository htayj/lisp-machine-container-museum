---
type: Coverage Index
title: Reimplementation specification coverage
description: The finite D01-D60 worklist for release-bounded, implementation-ready specifications of the CADR, LM-3, and Genera software areas documented by this museum.
tags: [lisp-machine, mit-cadr, lm-3, genera, reimplementation, specification, coverage]
timestamp: 2026-12-13T03:50:00-05:00
---

# Reimplementation specification coverage

This is the finite specification worklist for the museum's CADR, LM-3, and Genera
software catalog. The canonical boundary is D01 through D60 in the
[application dossier coverage](software-application-dossiers.md). A dossier explains
what was found; a specification turns that evidence into release-selectable state,
invariants, transitions, errors, visible requirements, compatibility limits, and
objective conformance tests.

`Specified` means that a reconstruction contract exists for the topic at its stated
compatibility levels. It does not mean every historical source API, optional product,
hardware path, or runtime branch has been recovered. Each specification reserves
those claims explicitly and gives unresolved work a concrete `TODO-RUNTIME` or
`TODO-SCREENSHOT` obligation.

`Partial` means a reviewed specification covers part of the family, but a named member, input surface, or behavior still lacks enough evidence for reconstruction. The linked specification identifies the missing evidence and the test that would resolve it. `Planned` identifies an item awaiting its family specification.

## Separate Medley coverage

[Interlisp and Medley](medley/index.md) is tracked on its own
[coverage register](medley/coverage.md) and finite `M01–M40`
[software areas and applications catalog](medley/software-areas-and-applications.md)
(paired with the [Medley native interface style guide](medley/interface-style-guide.md)
and locally verified offline CI workflow definition
[`.github/workflows/medley.yml`](../.github/workflows/medley.yml))
for the pinned modern Linux x86-64 classic X11 release
(`medley-261130-635f9f8f_260319-9259716e`, Maiko `RELEASE=351`, `LDEKBDTYPE=X`),
rather than folded into the CADR/Genera D01–D60 worklist below. Reaching
practical museum visitor and operator parity (runnable launchers, quickstart,
offline CI workflow definition, M01–M40 census and static 388-path
[Medley fallback module index](medley/module-index.md)—a static lookup index,
not a runtime audit of all 388 modules—native monochrome style guide,
dual tours, 31 cataloged fair-use visuals (30 active—28 stills plus 2 GIFs—and
1 retained superseded still; 29 stills plus 2 GIFs total), 18 live dossiers,
and 14 bounded specifications backed by an earlier local 148/148 serial
all-opt-in acceptance run across the 25 Medley test modules on source bytes
verified blob-equivalent to `d5a5192`, `2026-12-13T06:27:48Z–06:42:25Z`,
`unittest` `874.638 s`, 31 owned generations stopped as 24 natural `0/0`
wrapper exits and 7 deliberate Full host `-15/0` cleanup stops—with static-site
checks run separately, current verified 41-module clean-environment offline
discovery (`Ran 181 tests, OK (skipped=63)`: 119 offline passing test methods,
62 explicit opt-in method skips, plus 1 class-level `setUpClass` skip on
`test_medley_module_index.PinnedIndexTests` covering 5 release-pinned checks),
the five separate Phase 1 application-dossier opt-in modules across 7 clean
stopped generations, the five separate owner-tested Phase 3 specification-closure
opt-in modules across 6 clean stopped generations per single pass, the
Phase 4 static fallback-index tests plus two separate M39 LispUsers opt-in
modules across 2 clean stopped `full` generations per single pass, the
Phase 5 host-only launcher/harness checks (`48/48` offline on revised
`run.py` `e6c85f17…` / `medley-computer-use.py` `713eebb0…`, kept separate from
historical `7eab70c8…` / `b9b04201…` evidence), fresh-`full` default-vs.-256 MiB
opt-in smoke (`tests/test_medley_memory_profile.py`, 2 clean stopped `full`
generations, independently replayed alongside Calendar default smoke across 3
clean `0/0` stops), and inert two-input browser preflight
(`tests/test_medley_browser_inputs.py`, `7` offline + `1` pinned-archive opt-in
= `8/8`), and the Phase 6 inert four-file February 2021 archival-loadup metadata
check (`tests/test_medley_archival_loadups.py`, opt-in offline, no guest runs)
tracked separately outside that `d5a5192` baseline, no combined
all-opt-in acceptance run since `d5a5192`, and no hosted GitHub Actions claim)
is distinct from behavioral completeness. Its **fourteen bounded
contracts** are governed by
their own profile levels and named open obligations on the Medley register
rather than by the CADR/Genera D01–D60 `Specified`/`Partial` completion rule
below; they separate six non-interactive subsystem/API layers from eight
interactive input, menu, FileBrowser-operations, development-tool,
HelpSys/DInfo, process-tools (`PSW`/`Who-Line`), and `apps.sysout` desktop
layers (targeting `full.sysout` + `MEDLEYDIR-INIT.LCOM` unless noted):

- the [sysout image format and Maiko loader subset](medley/sysout-reimplementation-specification.md)
  (all three packaged sysouts; header/FPTOVP inspection plus headless native
  Maiko overlay and `-m 256` capacity-handoff oracle; `TODO-SOURCE-CLOSURE`,
  boot, guest execution, and save remain reserved);
- [guest-to-host file naming and version mapping](medley/host-files-reimplementation-specification.md)
  (11-group Maiko C oracle plus shipped guest recognition, case-switch, and
  binary/text stream probes; `TODO-RUNTIME-GUEST-FAILURE` remains open);
- a [70-opcode Maiko virtual machine slice](medley/virtual-machine-reimplementation-specification.md)
  (single-instruction C source oracle plus public Exec arithmetic smoke check;
  `TODO-RUNTIME-RELEASE-OPCODE`, `TODO-RUNTIME-UFN`,
  `TODO-RUNTIME-JUMPXX-BACK`, and `TODO-RUNTIME-BOX-AND-IRQ` remain open);
- [XCL top-level form evaluation and history](medley/xcl-evaluation-reimplementation-specification.md)
  (already-read ordinary-form contract with multi-Exec, retention,
  disabled-logging, sink-failure, and debugger-abort witnesses; arbitrary
  interleavings and resuming restarts remain open);
- [File Package scratch source and selective load](medley/file-package-reimplementation-specification.md)
  (`FP-S`/`FP-C` non-interactive API slice, inheriting only new-root `ASKUSER`:
  explicit `FUNCTIONS` `ADDTOFILE`/`WHEREIS`, initial `MAKEFILE` and `REMAKE`,
  cold mixed hit/miss `LOADFNS` without `WHEREIS` registration until full
  `IL:LOAD`, and separate `CL:COMPILE-FILE` + DFASL-only cold load via opt-in
  [`tests/test_medley_file_package.py`](../tests/test_medley_file_package.py);
  `TODO-RUNTIME-FP-REMAKE`, `TODO-RUNTIME-FP-SELECT`, `TODO-RUNTIME-FP-INDEX`,
  and `TODO-RUNTIME-FP-COMPILER` remain open);
- [offscreen monochrome bitmap](medley/bitmap-reimplementation-specification.md)
  (`Full-Bitmap/1` Level 1/2 non-interactive offscreen 1-bit API slice—no
  application-owned UI bindings or CLIM: bitmap allocation, `BITMAPBIT`,
  clipped/overlapping `BITBLT`, textured replacement `BLTSHADE`, and
  display-stream thin `DRAWLINE`/`DRAWPOINT` with offsets and errors via
  [`tests/test_medley_bitmap.py`](../tests/test_medley_bitmap.py);
  `TODO-RUNTIME-LINE`, `TODO-RUNTIME-TILE`, `TODO-RUNTIME-ERROR`, and
  `TODO-RUNTIME-STREAM` remain open);
- [startup XCL Exec input](medley/exec-input-reimplementation-specification.md)
  (resident startup keyaction, readtable, TTYIN edit/plain selector, and typed
  command-name lookup oracle plus 11-case logical sequence, Help/interrupt,
  text-band pointer/gesture, and popup-cancel witnesses via
  [`scripts/medley-bindings.py`](../scripts/medley-bindings.py);
  `TODO-RUNTIME-NUMERIC-EDGE`, `TODO-RUNTIME-LAYER-TRACE`,
  `TODO-RUNTIME-POINTER-EDGES`, and `TODO-RUNTIME-HELP-BACKEND` remain open);
- [SEdit and TEdit input](medley/editor-input-reimplementation-specification.md)
  (live 65,536-code scratch-editor lookup, neutralized 65,536-code loop replay,
  `TEDIT.GETINPUT` prompt/dirty-finish, SEdit dirty `Abort`, positional menu
  trees / strict one-shot physical `--hold 0.20 --post-release-hold 0.25`
  Shift-left `Bold` `578/610` with no retries or keyboard fallback, plus stock
  `Control-C` compiler-debugger abort/retry and stock TEdit
  formatting/Put/fault witnesses—passing two consecutive 12/12 focused serial
  runs plus the local 148/148 serial all-opt-in acceptance sweep across all 25
  Medley test modules on the frozen harness and editor files—via
  [`scripts/medley-editor-bindings.py`](../scripts/medley-editor-bindings.py);
  narrowed `TODO-RUNTIME-DISPATCH`, `TODO-RUNTIME-MENU`, `TODO-RUNTIME-PROMPT`,
  and `TODO-RUNTIME-COMMIT` remain open);
- [native window menu dispatch](medley/window-menu-reimplementation-specification.md)
  (`Full-menu` ordered popup and attached-menu routing across background,
  `CREATEW`, idle FileBrowser, ALIST Inspector, and editable Grapher plus
  bounded `R-LIVE` modifier, secondary-constructor, `ERROR!`, and
  `PASSTOMAINCOMS` witnesses via
  [`scripts/medley-window-menus.py`](../scripts/medley-window-menus.py);
  narrowed `TODO-RUNTIME-CHORD-MATRIX`, `TODO-RUNTIME-OTHER-PROMPTS`, and
  `TODO-RUNTIME-INTERRUPT-RESET` remain open);
- [Full FileBrowser operations](medley/filebrowser-operations-reimplementation-specification.md)
  (`FULL-DSK/operations` on `full.sysout`, `L1`/`L2`: local ASCII DSK row
  selection, `Copy` cancel/success, `Rename` selection transfer, packaged `See`
  `Illegal font family` retention, stale-source `Copy` `File not found`, and
  `Recompute` refresh via opt-in
  [`tests/test_medley_filebrowser_operations.py`](../tests/test_medley_filebrowser_operations.py),
  extended in Phase 3 by guarded four-way `TEXT`/`BINARY` byte preservation,
  same-directory batch/version allocation, cancelled/failed prompt defaults, and
  ordered stale-middle continuation via
  [`tests/test_medley_copy_modes.py`](../tests/test_medley_copy_modes.py)
  (closing `TODO-RUNTIME-COPY-ALTERNATIVES` for that bounded scope) plus
  `FB-SEE-COURIER` via
  [`tests/test_medley_see_metrics.py`](../tests/test_medley_see_metrics.py)
  (closing `TODO-RUNTIME-SEE-REPAIR` only for the explicit private-Courier
  intervention, not a shipping-archive fix);
  `TODO-RUNTIME-MODAL`, `TODO-RUNTIME-COPY-OTHER-DESTINATIONS`,
  `TODO-RUNTIME-ABORT`, and `TODO-RUNTIME-SEE-FOLLOWUP` remain open);
- [development tools](medley/development-tools-reimplementation-specification.md)
  (bounded scratch Common Lisp workflows for MasterScope, Breakpoint Debugger,
  `TRACE`, before-`ADVISE`, and `STEP` via opt-in
  [`tests/test_medley_development_tools.py`](../tests/test_medley_development_tools.py),
  extended in Phase 3 by `RUN-B` native `BROWSER.LCOM` `. SHOW PATHS` `FNS`
  invalidation, hover non-refresh, and blank-interior click-to-redraw via
  [`tests/test_medley_masterscope_update.py`](../tests/test_medley_masterscope_update.py)
  and `RUN-X` `MS-EXTENSIONS-SYNONYM` public `SETSYNONYM` lifecycle via
  [`tests/test_medley_ms_extensions.py`](../tests/test_medley_ms_extensions.py);
  narrowed `TODO-RUNTIME-MS-EXTENSIONS`, `TODO-RUNTIME-MS-BROWSER-INPUT`,
  `TODO-RUNTIME-MS-INVALIDATION`, `TODO-RUNTIME-DEBUG-OTHER-INPUT`,
  `TODO-RUNTIME-RESTART-OTHER-INPUT`, `TODO-RUNTIME-STEP-MATRIX`, and
  `TODO-RUNTIME-WRAPPER-COMPOSITION` remain open);
- [HelpSys and DInfo](medley/help-reimplementation-specification.md)
  (`Help-Full` on `full.sysout` and `Help-Apps` on `apps.sysout`, `H0`/`H1`:
  HelpSys index lookup, DInfo rendering/navigation, `Find!` displayed-range
  search, and Exec `man` dispatch with inert external hooks exercised in both
  profiles via opt-in
  [`tests/test_medley_help_dispatch.py`](../tests/test_medley_help_dispatch.py),
  separately specifying the source-derived `Help-Apps` **MANUAL** external-PDF
  strip without a runtime click, and extended in Phase 3 by Full-only `R2`
  `FIND-WILDCARD` via
  [`tests/test_medley_help_find.py`](../tests/test_medley_help_find.py)
  closing `TODO-RUNTIME-WILDCARD-FIND` with narrowed residual
  `TODO-RUNTIME-FIND-RANGES`;
  `TODO-RUNTIME-HELP-BACKEND`, `TODO-RUNTIME-PROMPT`, `TODO-RUNTIME-BINDINGS`,
  `TODO-RUNTIME-REFERENCE`, `TODO-RUNTIME-FIND-RANGES`,
  `TODO-RUNTIME-FAILURE`, and `TODO-RUNTIME-EXTERNAL` remain open);
- [Process Status Window and Who-Line](medley/process-tools-reimplementation-specification.md)
  (`PT-FULL` on `full.sysout` + `MEDLEYDIR-INIT.LCOM`, `PT0`/`PT1`: stock native
  `WINDOW`/`MENU` PSW and `Who-Line` inventory plus safe runtime witnesses for
  PSW placement/selection/`WHO?`/`BT`/independent `Close`, synthetic process
  exit + stale rebuilds, and `Who-Line` readtable preview/dismiss +
  `Close`/reinstall via
  [`tests/test_medley_process_tools.py`](../tests/test_medley_process_tools.py),
  extended in Phase 3 by `R-WHO` (`PT-WHO-PREVIEW` stock `Ctrl+Left` Add/Remove
  second-stage labels, outside cancel, plain-Left readtable contrast, and
  `PT-WHO-CLOCK` passive minute advance) via
  [`tests/test_medley_wholine.py`](../tests/test_medley_wholine.py);
  `TODO-RUNTIME-PSW` and `TODO-RUNTIME-WHO` (remaining) remain open); and
- [apps.sysout desktop activation and input dispatch](medley/apps-desktop-reimplementation-specification.md)
  (cold `apps.sysout` + `APPS-INIT.LCOM` `A0`/`A1` activation, Rooms and
  NoteCards menu/gesture trees, `Go to Room` vs. `Make Door`, held
  middle/left/Shift+left callbacks, NoteFile create/open, Text/one-root Browser
  cold reopen, and instrumented local Make/Edit fault cleanup via opt-in
  [`tests/test_medley_apps_desktop.py`](../tests/test_medley_apps_desktop.py)—after
  prior serial failures on `test_stock_desktop_dispatch` retained as history,
  the revised test passed 3/3 + independent 1/1 stock-only in focused reruns on
  the preceding harness and passed 3/3 again in the earlier `d5a5192` 148/148
  serial all-opt-in acceptance sweep across 25 Medley test modules under the
  current harness—extended in Phase 3 by `ROOM-3`
  ([`tests/test_medley_rooms_routes.py`](../tests/test_medley_rooms_routes.py)),
  `CARD-4`
  ([`tests/test_medley_notecards_nested.py`](../tests/test_medley_notecards_nested.py)),
  and `NC-3`
  ([`tests/test_medley_cards_menu.py`](../tests/test_medley_cards_menu.py),
  closing former `O-NC-DYNAMIC-RO` for native FileBrowser `Open`→`Read-only Open`,
  `New Cards` refusal, middle `Special Cards`→`Orphans` protected editor after
  explicit `Revert`, and `+ Created`/`−Author` pending cache retention until
  `Recompute` rebuilds the exact `Sort` tree without executing a `Sort` leaf);
  narrowed `O-ACT-ENV`, `O-ROOM-CHORDS`, `O-NC-RO-RESIDUAL`, `O-CARD-POINTER`,
  and `O-FILEBOX-BINDINGS` remain open).

**Post-`d5a5192` regression waves (kept distinct from the dated earlier
25-module / 148-test baseline; no combined all-opt-in acceptance run has been
executed since `d5a5192`):**
- **Phase 1 application-dossier wave (five separate opt-in modules, 5/5 in fresh
  runs across 7 clean stopped generations; dated witness when offline 30-module
  discovery stood at 153 = 101 passing + 52 skips):** [Rooms multi-room routes and shared window placements](medley/rooms-workflow.md)
  ([`tests/test_medley_rooms_routes.py`](../tests/test_medley_rooms_routes.py)),
  [Linked NoteCards nested FileBoxes and inline-icon traversal](medley/notecards-linked.md)
  ([`tests/test_medley_notecards_nested.py`](../tests/test_medley_notecards_nested.py)),
  [FileBrowser See private-metrics paired control](medley/filebrowser-see.md)
  ([`tests/test_medley_see_metrics.py`](../tests/test_medley_see_metrics.py)),
  [EDITBM transactional monochrome bitmap editing](medley/bitmap-editor.md)
  ([`tests/test_medley_editbm.py`](../tests/test_medley_editbm.py); standalone
  M22 workflow dossier, no new specification), and
  [MasterScope Browser `SHOW PATHS` invalidation and redraw](medley/program-analysis.md)
  ([`tests/test_medley_masterscope_update.py`](../tests/test_medley_masterscope_update.py)).
- **Phase 3 specification-closure wave (five separate owner-tested opt-in
  modules, 5/5 individually across 6 clean stopped generations per single pass,
  plus repeat passes on Who-Line and NoteCards read-only menus; dated witness
  when offline 35-module discovery stood at 158 = 101 passing + 57 skips):**
  [`tests/test_medley_copy_modes.py`](../tests/test_medley_copy_modes.py),
  [`tests/test_medley_ms_extensions.py`](../tests/test_medley_ms_extensions.py),
  [`tests/test_medley_help_find.py`](../tests/test_medley_help_find.py),
  [`tests/test_medley_wholine.py`](../tests/test_medley_wholine.py), and
  [`tests/test_medley_cards_menu.py`](../tests/test_medley_cards_menu.py),
  incorporating four of the Phase 1 tests into their owning specifications above
  while preserving every named residual `TODO-*`/`O-*` obligation.
- **Phase 4 fallback-index and M39 LispUsers wave (no new specification or spec
  closure; dated witness when offline 38-module discovery reported
  `Ran 166 tests, OK (skipped=60)`):** static 388-path
  [Medley fallback module index](medley/module-index.md)
  ([`tests/test_medley_module_index.py`](../tests/test_medley_module_index.py),
  11/11 passing against the pinned local release alongside 7/7 original census
  tests, no guest runs; static lookup only, not a runtime audit of all 388
  modules), plus two separate M39 LispUsers live workflow dossiers on
  `full.sysout`—[Medley's Calendar](medley/calendar.md)
  ([`tests/test_medley_calendar.py`](../tests/test_medley_calendar.py), 1/1
  twice across 2 clean stopped `full` generations) and
  [MakeGraph](medley/makegraph.md)
  ([`tests/test_medley_makegraph.py`](../tests/test_medley_makegraph.py), 1/1
  across 1 clean stopped `full` generation).
- **Phase 5 optional 256 MiB fresh-Full launch smoke and inert browser-input
  preflight (no new specification or spec closure; dated witness when offline
  40-module discovery reported `Ran 180 tests, OK (skipped=62)`):** revised
  launcher/harness (`containers/medley/run.py` `e6c85f17…` and
  `scripts/medley-computer-use.py` `713eebb0…`, tracked separately from
  historical `7eab70c8…` / `b9b04201…` evidence; `48/48` host-only offline
  checks across `test_medley_launcher.py` [13] and `test_medley_computer_use.py`
  [35]) plus opt-in live
  [`tests/test_medley_memory_profile.py`](../tests/test_medley_memory_profile.py)
  (`dd386b60…`, 1/1 across 2 clean stopped fresh-`full` arms in `11.421 s`,
  independently replayed in serial alongside default-profile
  `test_medley_calendar.py` [`11.243 s` + `19.296 s`, 3 clean `0/0` stops, zero
  code changes];
  [optional 256 MiB fresh-Full opt-in](medley/runtime.md#optional-256-mib-fresh-full-opt-in),
  verifying `-m 256` launch plan and responding GUI without measuring VM
  capacity, SaveVM/resume, or `apps`/`lisp` 256 MiB), and inert metadata-only
  [`scripts/medley-browser-inputs.py`](../scripts/medley-browser-inputs.py) /
  [`tests/test_medley_browser_inputs.py`](../tests/test_medley_browser_inputs.py)
  (`56faa472…` / `1a8106c7…`, 7 default offline + 1 pinned-archive opt-in =
  8/8 in `1.126 s`, no guest runs;
  [inert Full-profile input-identity preflight](medley/browser-feasibility.md#inert-full-profile-input-identity-preflight),
  verifying `input_identity="verified"` for the two `full`-profile archive
  members only—zero extraction, boot-dependency closure, browser/SDL execution,
  or redistribution claims).
- **Phase 6 archival loadup metadata and period-media keys (no new specification
  or spec closure; current verified clean-environment 41-module offline
  discovery reports `Ran 181 tests, OK (skipped=63)`: 119 offline passing test
  methods, 62 explicit opt-in method skips, plus 1 class-level `setUpClass` skip
  on `test_medley_module_index.PinnedIndexTests` covering 5 release-pinned
  checks):** inert authentication and `IFPAGE`/`FPTOVP` metadata comparison of
  [four February 2021 Medley Git loadups](medley/archival-loadups.md)
  ([`tests/test_medley_archival_loadups.py`](../tests/test_medley_archival_loadups.py),
  `07e1e444…`, opt-in offline via `MEDLEY_ARCHIVAL_LOADUPS_ROOT`, no guest
  execution or payload redistribution) alongside documentary period-media
  identification keys in
  [historical release profiles](medley/historical-release-profiles.md)—preserving
  explicit negative commercial-period archive scope (February 2021 Git blobs are
  neither booted nor authenticated as 1985–1992 commercial releases).

None of these fourteen contracts claims full Medley compatibility or exhaustive
effective binding parity across unexercised command bodies, physical key
chords, dynamic submenus, fault paths, or alternate host backends and historical
releases. They do not add rows to, or change the completion status of, the
D01–D60 table below.

## Evidence and visual policy

Every specification must distinguish public System 46 source, maintained LM-3 source,
an exact System 303 load band, licensed Genera source/media, an exact Genera world,
runtime observations, manuals, and implementation-independent inference. Profiles
must not be averaged across releases.

Visible applications must include the smallest already reviewed runtime image that
proves their appearance. A member without a reviewed image retains a named screenshot
probe and blocker; a screenshot from a related application cannot stand in for it.
Images constrain only visible facts. Their use must be recorded in the curated asset
catalog and the [publication-rights review](screenshot-publication-rights-review.md).

Every interactive application is incomplete until its specification contains, or
explicitly incorporates from a named normative in-repository companion, the full
effective input-binding tree for each selected profile: direct and modified
keys, every prefix and reachable multi-stage leaf, pane/mode/context overrides,
numeric arguments and repeats, pointer/presentation gestures, menu accelerators,
precedence and fallthrough, Help exposure, and unbound behavior. The conformance
suite must enumerate and inject that tree. An evidenced statement that the
application owns no bindings is the required substitute, not an omitted section;
inherited substrate bindings remain explicitly outside or inside the claimed scope.

The [MIT CADR/LM-3 TV window-system specification](mit-cadr/tv-window-system-reimplementation-specification.md)
is the common CADR display substrate for several topics, but it does not replace an
application-level contract. The Dynamic Windows specification is D28.

The application worklist is complemented by release-bounded platform contracts.
The current CADR browser sequence reaches the
[ABI1.4 deterministic machine scheduler](mit-cadr/cadr-deterministic-machine-scheduler-reimplementation-specification.md),
which incorporates the earlier core, trace/snapshot, Wasm-worker, and boot-media
profiles without treating those implementation milestones as application dossiers.

## Canonical specification worklist

| ID | Software area or program family | Status | Specification |
| --- | --- | --- | --- |
| D01 | Lisp Listeners and editable input | Specified | [Lisp Listeners and editable input](lisp-listeners-reimplementation-specification.md) |
| D02 | Program selection, activities, and window management | Specified | [Program selection, activities, and window management](program-selection-activities-and-window-management-reimplementation-specification.md) |
| D03 | Screen Editor and Frame-Up layout design | Specified | [Screen Editor and Frame-Up layout design](screen-editor-and-frame-up-layout-design-reimplementation-specification.md) |
| D04 | Emergency Break and degraded interaction paths | Specified | [Emergency Break and degraded interaction paths](emergency-break-and-degraded-interaction-paths-reimplementation-specification.md) |
| D05 | EINE, ZWEI, and Zmacs editor family | Specified | [EINE, ZWEI, and Zmacs editor family](eine-zwei-and-zmacs-editor-family-reimplementation-specification.md) |
| D06 | Directory, difference, and buffer editors | Specified | [Directory, difference, and buffer editors](directory-difference-and-buffer-editors-reimplementation-specification.md) |
| D07 | Help, self-documentation, and Document Examiner | Specified | [Help, self-documentation, and Document Examiner](help-self-documentation-and-document-examiner-reimplementation-specification.md) |
| D08 | ZMail and mail composition | Specified | [ZMail and mail composition](zmail-and-mail-composition-reimplementation-specification.md) |
| D09 | Converse, direct messages, and Notifications | Specified | [Converse, direct messages, and Notifications](converse-direct-messages-and-notifications-reimplementation-specification.md) |
| D10 | Network terminal applications | Specified | [Network terminal applications](network-terminal-applications-reimplementation-specification.md) |
| D11 | Object Inspector and Presentation Inspector | Specified | [Object Inspector and Presentation Inspector](object-inspector-and-presentation-inspector-reimplementation-specification.md) |
| D12 | Error Handler and graphical debuggers | Specified | [Error Handler and graphical debuggers](error-handler-and-graphical-debuggers-reimplementation-specification.md) |
| D13 | Trace, Stepper, breakpoints, and call analysis | Specified | [Trace, Stepper, breakpoints, and call analysis](trace-stepper-breakpoints-and-call-analysis-reimplementation-specification.md) |
| D14 | Peek and live system observation | Specified | [Peek and live system observation](peek-and-live-system-observation-reimplementation-specification.md) |
| D15 | Metering and performance analysis | Specified | [Metering and performance analysis](metering-and-performance-analysis-reimplementation-specification.md) |
| D16 | Flavors, CLOS, and Flavor Examiner | Specified | [Flavors, CLOS, and Flavor Examiner](flavors-clos-and-flavor-examiner-reimplementation-specification.md) |
| D17 | File systems, Dired-facing operations, and file service | Specified | [File systems, Dired-facing operations, and file service](file-systems-dired-facing-operations-and-file-service-reimplementation-specification.md) |
| D18 | Disk labels, packs, salvage, and file-system maintenance | Partial | [Disk labels, packs, salvage, and file-system maintenance](disk-labels-packs-salvage-and-file-system-maintenance-reimplementation-specification.md) |
| D19 | Tape systems and Tape Utility Frame | Specified | [Tape systems and Tape Utility Frame](tape-systems-and-tape-utility-frame-reimplementation-specification.md) |
| D20 | Site data and Namespace administration | Specified | [Site data and Namespace administration](site-data-and-namespace-administration-reimplementation-specification.md) |
| D21 | Background services and operations dashboards | Specified | [Background services and operations dashboards](background-services-and-operations-dashboards-reimplementation-specification.md) |
| D22 | Lisp runtime, compiler, and development environment | Specified | [Lisp runtime, compiler, and development environment](lisp-runtime-compiler-and-development-environment-reimplementation-specification.md) |
| D23 | Compiled objects, QFASL, relocation, and UNFASL | Partial | [Compiled objects, QFASL, relocation, and UNFASL](compiled-objects-qfasl-relocation-and-unfasl-reimplementation-specification.md) |
| D24 | System construction, patches, worlds, bands, and distribution | Specified | [System construction, patches, worlds, bands, and distribution](system-construction-patches-worlds-bands-and-distribution-reimplementation-specification.md) |
| D25 | Source comparison, Compare/Merge, and version control | Partial | [Source comparison, Compare/Merge, and version control](source-comparison-compare-merge-and-version-control-reimplementation-specification.md) |
| D26 | Formatting, spelling, and text-production utilities | Specified | [Formatting, spelling, and text-production utilities](formatting-spelling-and-text-production-utilities-reimplementation-specification.md) |
| D27 | Mathematical and numeric facilities | Specified | [Mathematical and numeric facilities](mathematical-and-numeric-facilities-reimplementation-specification.md) |
| D28 | Dynamic Windows and presentation-based interaction | Specified | [Genera Dynamic Windows](genera/dynamic-windows-reimplementation-specification.md) |
| D29 | CLIM 2 on Genera | Partial | [CLIM 2 on Genera](genera/clim-2-on-genera-reimplementation-specification.md) |
| D30 | FED and Font Editor generations | Partial | [FED and Font Editor generations](fed-and-font-editor-generations-reimplementation-specification.md) |
| D31 | Bitmap, stipple, and raster paint editors | Specified | [Bitmap, stipple, and raster paint editors](bitmap-stipple-and-raster-paint-editors-reimplementation-specification.md) |
| D32 | Genera Graphic Editor and structured drawing | Specified | [Genera Graphic Editor and structured drawing](genera/genera-graphic-editor-and-structured-drawing-reimplementation-specification.md) |
| D33 | Color systems and Color Editor | Partial | [Color systems and Color Editor](color-systems-and-color-editor-reimplementation-specification.md) |
| D34 | Images, drawing primitives, and visual-asset substrates | Partial | [Images, drawing primitives, and visual-asset substrates](images-drawing-primitives-and-visual-asset-substrates-reimplementation-specification.md) |
| D35 | Hardcopy, Press, printing, and plot output | Specified | [Hardcopy, Press, printing, and plot output](hardcopy-press-printing-and-plot-output-reimplementation-specification.md) |
| D36 | Concordia, structured documentation, and book design | Specified | [Concordia, structured documentation, and book design](genera/concordia-reimplementation-specification.md) |
| D37 | Symbolics C, FORTRAN, and Pascal environments | Partial | [Symbolics C, FORTRAN, and Pascal environments](genera/symbolics-c-fortran-and-pascal-environments-reimplementation-specification.md) |
| D38 | Compiler Tools, grammars, lexers, and Syntax Editor | Partial | [Compiler Tools, grammars, lexers, and Syntax Editor](genera/compiler-tools-grammars-lexers-and-syntax-editor-reimplementation-specification.md) |
| D39 | Conversion Tools | Partial | [Conversion Tools](genera/conversion-tools-reimplementation-specification.md) |
| D40 | Joshua rule and inference environment | Specified | [Joshua rule and inference environment](genera/joshua-rule-and-inference-environment-reimplementation-specification.md) |
| D41 | Statice persistent object system | Specified | [Statice 466 programming semantics, Browser and DBFS Operations](genera/statice-persistent-object-system-reimplementation-specification.md). [Stock 466 input dispatch](genera/statice-browser-input.md#guest-dispatch-conformance) and [XL1200 local recovery](genera/statice-xl1200-transaction-probes.md#interrupting-the-local-log-commit) provide release-specific checks. Distributed failure and physical media interoperability retain separate test obligations. |
| D42 | Macsyma 421 | Partial | [Macsyma 421](genera/macsyma-421-reimplementation-specification.md) |
| D43 | NS electronic-design family | Partial | [NS electronic-design family](genera/ns-electronic-design-family-reimplementation-specification.md) |
| D44 | CLOE development and runtime environment | Partial | [CLOE development and runtime environment](genera/cloe-development-and-runtime-reimplementation-specification.md) |
| D45 | Network transports and protocol architecture | Specified | [Network transports and protocol architecture](network-transports-and-protocol-architecture-reimplementation-specification.md) |
| D46 | Network services and site utilities | Partial | [Network services and site utilities](network-services-and-site-utilities-reimplementation-specification.md) |
| D47 | RPC, embedding, UX, and Macintosh integration | Partial | [RPC, embedding, UX, and Macintosh integration](rpc-embedding-ux-and-macintosh-integration-reimplementation-specification.md) |
| D48 | CLX, remote X screens, and X server facilities | Partial | [CLX, remote X screens, and X server facilities](genera/clx-remote-x-screens-and-x-server-facilities-reimplementation-specification.md) |
| D49 | CL-HTTP and contributed Web systems | Partial | [CL-HTTP and contributed Web systems](genera/cl-http-and-contributed-web-systems-reimplementation-specification.md) |
| D50 | CADR microcode, microassembler, and console debugger | Specified | [CADR microcode, microassembler, and console debugger](mit-cadr/cadr-microcode-microassembler-and-console-debugger-reimplementation-specification.md) · Partial processor contract: [CADR System 303 macroinstruction and microarchitecture](mit-cadr/cadr-macroinstruction-and-microarchitecture-reimplementation-specification.md) |
| D51 | CADR diagnostics, checkout, and hardware tools | Partial | [CADR diagnostics, checkout, and hardware tools](mit-cadr/cadr-diagnostics-checkout-and-hardware-tools-reimplementation-specification.md) |
| D52 | Ivory, FEP, and Open Genera/VLM implementation layers | Partial | [Ivory, FEP, and Open Genera/VLM implementation layers](genera/ivory-fep-and-open-genera-vlm-implementation-layers-reimplementation-specification.md) · Partial processor/VLM contract: [Ivory I-machine and Open Genera VLM](genera/ivory-i-machine-and-vlm-reimplementation-specification.md) |
| D53 | MUNCH and Munching Squares | Specified | [MUNCH and Munching Squares](munch-and-munching-squares-reimplementation-specification.md) |
| D54 | LEXIPHAGE | Specified | [LEXIPHAGE](lexiphage-reimplementation-specification.md) |
| D55 | Spacewar | Specified | [Spacewar](mit-cadr/spacewar-reimplementation-specification.md) |
| D56 | Doctor conversational program | Specified | [Doctor conversational program](mit-cadr/doctor-conversational-program-reimplementation-specification.md) |
| D57 | CADR HACKS, display, sound, and novelty suite | Specified | [CADR HACKS, display, sound, and novelty suite](mit-cadr/cadr-hacks-display-sound-and-novelty-suite-reimplementation-specification.md) |
| D58 | Genera HACKS demonstration suite | Specified | [Genera HACKS demonstration suite](genera/genera-hacks-demonstration-suite-reimplementation-specification.md) |
| D59 | CLIM demonstrations and tutorial | Specified | [CLIM demonstrations and tutorial](genera/clim-demonstrations-and-tutorial-reimplementation-specification.md) |
| D60 | Product and programming examples | Partial | [Product and programming examples](genera/product-and-programming-examples-reimplementation-specification.md) |

## Completion rule

A topic moves to `Specified` only after the document passes the repository's strict
specification audit, its internal links and Markdown are checked, an adversarial
evidence review finds no release conflation or unsupported compatibility claim, every
visible member has either reviewed visual evidence or an explicit screenshot blocker,
and the topic's specification commit is pushed. Later runtime closure can strengthen a
specified profile without erasing the recorded uncertainty of earlier evidence.
