# Interlisp and Medley

**Medley** is the living continuation of Xerox PARC's Interlisp-D workstation
environment—a separate Lisp-machine lineage from MIT's CADR/LM-3 and Symbolics
Genera. Rather than emulating a physical Xerox D-machine, this exhibit runs one
pinned 64-bit Linux x86-64 release from the Interlisp Project:
[`medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e)
(Medley `635f9f8f` on the **Maiko** bytecode virtual machine `9259716e`).

By default, the launcher starts Maiko with `full.sysout`—a *sysout* is a saved
Lisp virtual-memory image, not a workstation disk image or the host emulator
binary—inside a rootless Bubblewrap sandbox. Medley keeps its own
[coverage and evidence register](coverage.md) and is not part of the museum's
CADR/LM-3 and Genera D01–D60 catalog.

## First-launch orientation

These commands run from the repository root on x86-64 Linux with unprivileged
user namespaces, Bubblewrap, Python 3.11+, and Xephyr over an outer X11 or
Xwayland display. See the [launcher guide](../../containers/medley/README.md)
for Debian-family and NixOS package sets, `--sysout lisp` / `--sysout apps`
options, and headless Xvfb automation.

1. **Fetch and verify the pinned release** (183,306,570 bytes; SHA-256
   `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`). The
   archive and extracted files stay under ignored `build/research/medley-dist/`:

   ```sh
   python3 containers/medley/fetch.py
   ```

2. **Open an isolated desktop window** titled **Medley (isolated)** (default
   `1200×800` drawing area inside a private Xephyr server; the host X socket is
   never mounted into the container):

   ```sh
   python3 containers/medley/desktop.py --state-dir build/research/medley-dist/desktop-state
   ```

   For automated or headless runs on a private Xvfb, use
   `scripts/medley-computer-use.py` or [`containers/medley/run.py`](../../containers/medley/run.py)
   directly.

3. **Talk to the Exec, then save and exit cleanly:**
   - A fresh `full.sysout` boot opens a desktop with **Exec (XCL)**, an
     interactive Common Lisp prompt. Left-click inside it and type an expression
     such as `(+ 19 23)`; in this Exec, the closing `)` submits the form
     immediately without pressing Return.
   - Evaluate `(IL:LOGOUT)` in the Exec to write a private `lisp.virtualmem`
     memory image and exit cleanly. Resume that saved image later with the same
     state directory:

     ```sh
     python3 containers/medley/desktop.py --state-dir build/research/medley-dist/desktop-state --resume
     ```

   - Closing the outer window, pressing Ctrl+C, or stopping the launcher from
     the host is **not** a guest save and discards unsaved Lisp memory. A fresh
     launch refuses to overwrite an existing `lisp.virtualmem` in the same
     state directory; pass `--resume` or choose a new `--state-dir`.
   - CADR and Genera keystrokes do not apply here. Inside the single host X
     window, Medley manages its own windows and menus—holding the right button
     on the background opens the desktop menu, while holding right or middle on
     window title bars opens different Interlisp menus.

## Choose a pathway

- **Run and configure Medley:** Follow the
  [launcher guide](../../containers/medley/README.md) for dependencies, desktop
  and headless Xvfb workflows, Bubblewrap namespace boundaries, and
  [`containers/medley/run.py`](../../containers/medley/run.py).
- **Take the guided tour:** Start with the
  [Medley Interlisp tour](../tour/medley/index.md) and
  [A first session in Medley Interlisp](../tour/medley/guided-session.md)
  (a linear `full.sysout` walkthrough through `Exec (XCL)`, the Background
  menu, SEdit, TEdit, FileBrowser, Inspector, Grapher, and
  `(IL:LOGOUT)`/`--resume`, grounded in separate fresh-boot witnesses), then
  step into `apps.sysout` with
  [Exploring CLOS, Rooms, and NoteCards in Medley's `apps.sysout`](../tour/medley/apps-session.md)
  across four separate independent sessions (**A1**: CLOS and `CLOS-browser`;
  **A2**: Rooms activation and settled **Go to Room** versus **Make Door**;
  **B**: NoteCards creation; **C**: cold-process read-only reopening). Keep
  [Finding your way around Medley Interlisp](../tour/medley/orientation.md)
  handy as a compact desktop and input reference, and use the
  [Medley Interlisp application atlas](../tour/medley/applications.md) for
  preloaded, activated, on-disk, and out-of-profile tools plus the gesture
  guide.
- **Understand the architecture and lineage:** Read
  [From Xerox Interlisp-D workstations to Medley on Maiko](history-and-architecture.md)
  to separate D-machine hardware from releases (Koto, Lyric, Medley), trace the
  Maiko and language layers, and see why Medley's native Interlisp-D window
  system is not CLIM.
- **Separate historical and maintained profiles:** Read
  [Historical Interlisp-D and maintained Medley VM profiles](historical-release-profiles.md)
  for selectable Koto, Lyric, Medley 1.x, and Medley 2.0/2.01 historical
  profiles (manual, source, and documentary period-media identification keys)
  alongside the maintained Maiko `RELEASE=351` sysout and host-backend
  profiles, dated feature deltas, and compatibility boundaries, and see
  [Four February 2021 Medley Git loadups: inert metadata and comparison](archival-loadups.md)
  for offline blob-identity and inert header inspection of four February 2021
  Git sysouts (not booted and not commercial-period 1985–1992 images).
- **Compare Medley with CADR and Genera:** Read
  [Comparing Lisp workstations: Medley, MIT CADR/LM-3, and Symbolics Genera](comparing-lisp-workstations.md)
  for a release-bounded comparison of window substrates, program selection,
  Exec and Listener histories, SEdit/TEdit versus EINE/ZWEI/Zmacs, saved memory
  images, and host file boundaries.
- **Evaluate browser and WebAssembly feasibility:** Read
  [Medley in the browser: upstream evidence, feasibility, and qualification boundary](browser-feasibility.md)
  for an offline evidence-boundary note separating upstream Medley Online (VNC)
  and `wasm.interlisp.org` reports from pinned Emscripten build sources, absent
  local WASM release payloads, concrete source hazards, and proposed minimum
  qualification jobs—without implementing browser support.
- **See what software ships where:** Use the
  [software guide](software.md) to separate what boots in `lisp.sysout`
  (SEdit), `full.sysout` (TEdit, FileBrowser, Grapher, MasterScope, HelpSys),
  and `apps.sysout` (Rooms, NoteCards, CLOS) from loadable libraries and
  external packages such as LOOPS. Inclusion in the guide does not by itself
  establish that a program runs in this release.
- **Browse all 40 software areas (M01–M40):** Read
  [Software areas and applications in the pinned Medley release](software-areas-and-applications.md)
  for the release-bounded semantic catalog reconciling all 786 compiled
  modules, three loadup dribbles, selected source declarations, native UI
  substrates, and reviewed visual or open-gap status (backed by the generated
  [pinned software census data](software-census-data.md) and the static per-path
  [Medley fallback module index](module-index.md) for the 388 directory-fallback
  modules—a lookup index, not a runtime audit), kept separate from
  the CADR/Genera D01–D60 catalog.
- **Recreate Medley's native monochrome look and feel:** Read the
  [Medley Interlisp native interface style guide](interface-style-guide.md)
  for quantified one-bit X11 monochrome (`MEDLEY-261130-X11-MONO`) layout,
  raster typography, title bands, bitwise reverse-video popup highlights,
  `Who-Line`, and press-and-hold interaction rules—without importing CADR,
  Genera, or generic retro conventions.
- **Trace keyboard, mouse, and menus:** Read
  [Medley input, window dispatch, and menu selection](input-and-windows.md) for
  how Maiko maps X11 keys once at startup, queues device state, and lets
  Interlisp route keyboard TTY ownership and pointer menus.
- **Check what the museum ran:** See [runtime evidence](runtime.md) for
  offline `doctor` checks, fresh packaged `--sysout` profile boots (`lisp`,
  `full`, `apps`), XCL evaluation, `(IL:LOGOUT)` persistence, passive `wait`,
  and host-stop observations, and the
  [curated Medley screenshots](../assets/medley-screenshots/index.md) for
  reviewed stills, the staged background-menu gesture animation, fair-use
  provenance, and capture hashes (excluded from repository-wide licenses).
- **Check coverage and limits:** Read the
  [coverage and evidence register](coverage.md) for what this collection
  establishes and what remains untested.

## Explore applications and workflows

- [What Medley's lisp, full, and apps images can do at boot](application-profiles.md)
  contrasts exported symbols, resident code, desktop activation, and exercised
  capabilities across the three packaged sysouts—including `EDITBM` in `lisp`
  versus `full`, boot-ready CLOS and `CLOS-browser`, Rooms activation and door
  switching, and NoteCards activation with a synthetic Text card checkpoint.
- [Committing a Lisp definition and reopening a TEdit document in Medley](editor-workflows.md)
  separates live in-memory definition commits via SEdit `Done` (`Ctrl+X`) from
  saving and reopening native `.tedit` files via TEdit `Put`, `Quit`, and
  `Get`.
- [Browsing files, inspecting Lisp objects, and editing graphs in Medley](browsing-and-inspection.md)
  records reproducible `full.sysout` workflows for FileBrowser directory
  listing and `Recompute` (plus the witnessed `See` font failure), Inspector
  `As an ALIST` selection, `IT←selection` handoff to `Exec`, and title
  tagging, and Grapher editable-tree `Border` and `STOP`.
- [Looking up the Interlisp-D Reference Manual in Medley](help-workflow.md)
  documents live `full.sysout` and `apps.sysout` HelpSys and DInfo workflows—including
  background-menu and `IRM.LOOKUP` hits (`NIL` return on hit), **Find!**
  in-node hit/Middle-repeat/miss/caret-reset versus silent **Lookup!** misses
  with independent defaults, nuanced Exec `man` and case-sensitive `?`
  command-help dispatch, and the unconfigured `IRM.HOST&DIR` warning.
- [MasterScope program analysis in Medley](program-analysis.md)
  cross-references live Common Lisp definitions through Exec `.` commands,
  observes automatic reanalysis after redefinition without a second `ANALYZE`,
  verifies native `Browser`/`Grapher` `. SHOW PATHS` stippled invalidation and
  same-window blank-interior left-click redraw after Interlisp `DEFINEQ` (`FNS`)
  redefinition with bundled `BROWSER.LCOM` loaded (contrasting with bundled
  `BROWSER.TEDIT`), and distinguishes MasterScope from SEdit (launched by
  `. EDIT`) and non-preloaded on-disk DEdit.
- [Debugging, tracing, stepping, and advising in Medley](debugging-and-tracing.md)
  demonstrates `XCL:BREAK-FUNCTION` (auto-backtrace, middle-title `OK`,
  `RETURN`, and `^`), `TRACE` (`*Trace-Output*`), `STEP` (`Space`, `n`, `f`),
  and `XCL:ADVISE-FUNCTION` (`XCL:ARGLIST`) on a scratch function in
  `full.sysout`.
- [Optional Medley software: Sketch, Lafite, and LOOPS](optional-software.md)
  records bounded `full.sysout` activation checks for bundled `SKETCH.LCOM`
  (drawing without the floppy loader), bundled `LAFITE.LCOM` (opening with
  `No Mail Handler Loaded` and an empty local folder), and external
  `Interlisp/loops` (`8508dd0d`) loading and opening its `Object` class browser.
- [Why Medley FileBrowser See fails on plain text](filebrowser-see.md)
  isolates the stock `full.sysout` plain-text `TEDIT-SEE` failure to omitted
  PostScript metrics for TEdit's `PDF` font component, verifies via a controlled
  paired test that supplying one pinned upstream Courier metrics file through a
  temporary PostScript `FONTDIRECTORIES` override makes the unpatched native
  **See** button open a read-only TEdit view (as a distinct configured profile,
  while the stock control still fails), and contrasts that with a `LET`-scoped
  display-only direct `TEDIT-SEE` workaround.
- [Multi-room routes, Back Doors, and shared window placements in Medley Rooms](rooms-workflow.md)
  traverses three named `apps.sysout` rooms (`Original`, `Amber`, `Blue`) via
  six real left-button clicks on unmodified native doors, verifying one-step
  inverted Back Door retargeting (not a navigation stack), room-local sentinel
  isolation, and independent per-room geometry for one shared native window—without
  testing suite persistence, room inclusions, or interactive move/copy menus.
- [Reopening a saved Medley NoteFile in a fresh process](notecards-reopen.md)
  exercises a cold-process read-only reopen of a synthetic `apps.sysout`
  NoteFile via direct Lisp calls, recovering a Text card and a one-node Browser
  card—without proving the 2021 Browser-card report fixed or testing linked
  graphs, writable reopen, or historical NoteFiles.
- [Linked NoteCards and writable cold reopen in Medley](notecards-linked.md)
  combines two independent multi-process `apps.sysout` studies: (1) three
  processes verifying a synthetic `FileBox`, labeled `FiledCard`/`MuseumLink`
  links, writable cold reopen (opening the saved graph before recompute, editing
  Text, and explicitly recomputing a four-node/three-edge Browser), and
  byte-preserving read-only cold verification; and (2) two processes verifying
  three nested FileBoxes (`SubBox` → `SubBox` → `FiledCard` plus `MuseumLink`),
  cold six-node/five-edge Browser display without recompute, and three-hop
  forward native left-click inline-icon traversal after read-only cold reopen—without
  claiming writable nested reopen, cyclic/multi-parent filing, whole-UI parity,
  crash recovery, or proof that the 2021 Browser-card report is fixed.
- [Saving Lisp definitions with Medley's File Package](file-package.md)
  runs multi-process `full.sysout` Exec tests of `ADDTOFILE` (in-memory
  membership before any file exists), initial `MAKEFILE` and versioned `REMAKE`,
  mixed-hit selective `LOADFNS` (installing without `WHEREIS` registration),
  full symbolic `IL:LOAD`, and standalone `CL:COMPILE-FILE` `.DFASL` loading—without
  testing `MAKEFILE C`/`RC`, `LOADVARS`, SEdit-to-`MAKEFILE`, or sysout resume.
- [Observing processes and performance in Medley](system-observation.md)
  records safe `full.sysout` observations of `PSW` (`WHO?`, `BT`, and dynamic
  synthetic-process stale/rebuild refresh), the top-edge `Who-Line` (stock
  descriptors, readtable preview/dismissal, close, and restore), `SPY` stack
  sampling (`SPY.TREE`), and `BREAKDOWN`'s reproduced `BREAK0`/`BRKDWN2`
  failure—without mutating guest processes or claiming full binding coverage.
- [Medley hardcopy to a PostScript file](hardcopy.md) separates Medley's
  `VIEWER`/`PDF` printer default from stock PostScript bitmap export's
  missing-metrics truncation (`%%EndSetup`) and verifies a completed one-page
  16 × 8 PostScript bitmap export in private scratch using one hash-pinned
  upstream Courier metrics file via scoped `FONTDEVICEPROP`—without invoking a
  printer, PDF converter, or network service.
- [Editing monochrome bitmaps interactively with Medley's EDITBM](bitmap-editor.md)
  verifies `full.sysout` `IL:EDITBM` as a transactional 16 × 8 monochrome pixel
  editor—held left-button drag painting, middle-button erasing, 1:1 preview
  parity, in-place `OK` commit returning the `EQ` bitmap, and `Abort` nonlocal
  `ERROR!` rollback (contrasting with the 1985 manual's `Stop` label and
  `lisp.sysout`'s `MODERNWINDOW` failure)—without covering `EDIT.BITMAP`,
  `Paint`, `Snap`, or non-ordinary bitmap inputs.
- [From date-format menu to Lisp value in Medley](lispusers-workflow.md) walks
  through loading on-disk `DATEFORMAT-EDITOR.LCOM` (M39 LispUsers) in
  `full.sysout`, configuring a native `FREEMENU` date format with live preview,
  returning a first-class `DATEFORMAT` list to `Exec (XCL)` for `IL:GDATE`, and
  verifying reopen plus `Abort` cancellation.
- [Month layout, in-place navigation, and a 1900 weekday bug in Medley's Calendar](calendar.md)
  loads on-disk `CALENDAR.LCOM` (M39 LispUsers) in `full.sysout`, documenting
  Version 2.1's native `CREATEW`/`MENU` month view (versus the bundled Version
  2.04 manual), verifying in-place month navigation (`Feb 2000` ↔ `Mar 2000`)
  inside the same `EQ` window, and proving a Gregorian century-year weekday
  defect on February 1900 (28 days via `DAYSIN`, but February 1 placed under
  Wednesday instead of Thursday because `DAYOF` omits the century correction).
- [Turning caller-owned Lisp data into a graph with Medley's MakeGraph](makegraph.md)
  loads on-disk `MAKEGRAPH.LCOM` (M39 LispUsers) in `full.sysout`, verifying
  that depth-one `MAKE.GRAPH.CONSTRUCT` returns a Grapher `GRAPH` record (rather
  than the manual's node list), that repeated datum/state visits render as a
  distinct boxed terminal node (`EQUAL` but non-`EQ` IDs), and that mutating
  caller `CONTEXT` leaves the native Grapher window stale until explicit
  `MAKE.GRAPH.UPDATE.WINDOW` replaces the graph in place.

## Study the release artifacts

- [Release inventory](release-inventory.md) catalogs all 2,959 regular files
  and seven symbolic links shipped on disk—three release sysouts, an internal
  starter image, 310 display font files, and the bundled NoteCards tree—distinct
  from what boots by default or lives in separate historical repositories.
- [Pinned software census data](software-census-data.md) groups all 786 compiled
  module paths under stable Medley area IDs and reconciles the three loadup
  dribbles and selected source declarations without inferring startup activation.
- [Medley fallback module index](module-index.md) provides a deterministic
  static per-path lookup index for all 388 directory-fallback modules (`M34`:
  142, `M38`: 19, `M39`: 204, `M40`: 23)—covering 386 paths with a pinned Git
  source candidate (including boundedly decoded `IL-SIM.gz`), 1 path with a
  release-only source candidate (`RDSYS`), 1 path with no readable candidate
  (`DIR-TREE`), 132 paths with at least one joined dribble record (75 with an
  exact compiled path), and 71 paths with at least one selected literal load
  declaration—without claiming compiler-input identity, image residency, UI
  substrate, or a runtime audit of all 388 modules.
- [Display fonts](display-fonts.md) inspects the 310 shipped display-font
  containers (306 version 2 and four version 1) and their direct, indirect, and
  missing-character fallback (*slug*) dispatch without extracting glyphs.
- [Online help](online-help.md) explains how HelpSys links the Interlisp-D
  Reference Manual hash index (`IRM.HASHFILE`), `IRM.DINFOGRAPH`, and TEdit
  files, with a bounded offline inspection of the index buckets.
- [Four February 2021 Medley Git loadups: inert metadata and comparison](archival-loadups.md)
  authenticates four `Interlisp/medley` (`4e5f0be`, February 14, 2021) binary
  `.sysout` blobs (`lisp.sysout`, `full.sysout`, `xlisp.sysout`,
  `xfull35.sysout`) against their pinned Git blob SHA-1 OIDs and inspects their
  `maiko-release-351` `IFPAGE`/`FPTOVP` headers inertly alongside Venue and
  maintained 2026 images—without booting, extracting Lisp heaps, redistributing
  payloads, or establishing commercial-period 1985–1992 system-image identity.

## Reimplement a layer

Each specification below targets the pinned Linux x86-64 release and declares
its own compatibility profile, exclusions, and remaining test obligations:

- [Sysout reimplementation specification](sysout-reimplementation-specification.md)
  covers the interface page, file-to-virtual page map, and Maiko 3.51 loading
  order for the three shipped sysouts.
- [Host files reimplementation specification](host-files-reimplementation-specification.md)
  covers `{UNIX}` versus `{DSK}` pathname conversion, version recognition, and
  local regular-file open and mutation semantics.
- [Virtual machine reimplementation specification](virtual-machine-reimplementation-specification.md)
  covers 70 Maiko `RELEASE=351` bytecodes for operand-stack operations,
  small-integer arithmetic, branches, and pre-service fallback handoff.
- [XCL evaluation reimplementation specification](xcl-evaluation-reimplementation-specification.md)
  covers top-level evaluation and `+`/`*`/`/` history semantics for an
  already-read ordinary form in `Exec (XCL)`, not the window system or VM
  instructions.
- [Startup XCL Exec input reimplementation specification](exec-input-reimplementation-specification.md)
  covers startup `full.sysout` guest keyaction/interrupt data, terminal and XCL
  readtable syntax classes, resident TTYIN edit/plain selector lookups, and the
  typed command-name table—not full effective end-to-end gesture, handler-body,
  or alternate-context coverage.
- [SEdit and TEdit input reimplementation specification](editor-input-reimplementation-specification.md)
  covers startup `full.sysout` scratch-editor lookup maps across all 65,536
  guest character codes in SEdit's command hash and TEdit's stream readtable
  plus source-derived routing—not full effective keyboard reachability,
  command-body, prompt, expanded-menu, or pointer-chord coverage.
- [Native window menu dispatch reimplementation specification](window-menu-reimplementation-specification.md)
  covers the bounded `Full-menu` profile on `full.sysout`—ordered popup and
  attached-menu item descriptors, shadowing, and gesture routing across the
  default background, standalone `CREATEW`, idle FileBrowser, ALIST Inspector,
  and editable Grapher fixtures—bounded to live menu-record enumeration and
  discriminating held/cancel traces rather than exhaustive gesture injection or
  all command bodies.
- [Development tools reimplementation specification](development-tools-reimplementation-specification.md)
  specifies `full.sysout` `L0`/`L1` behavioral contracts for witnessed scratch
  Common Lisp workflows in MasterScope (`.` subset grammar and deferred
  refresh), `XCL:BREAK-FUNCTION` debugger (auto-backtrace, `OK`, `RETURN`, `^`),
  `TRACE`, interpreted `STEP`, and `:before` `XCL:ADVISE-FUNCTION`—enumerating
  debugger/Step registrations without claiming a complete debugger, full
  MasterScope grammar, or tests of every leaf's side effects.
- [Apps desktop activation and input dispatch reimplementation specification](apps-desktop-reimplementation-specification.md)
  specifies cold `apps.sysout` (`APPS-INIT.LCOM`) `A0`/`A1` feature-button
  activation, Rooms background/window overrides and doors, and NoteCards
  session/per-file/Text/one-root Browser controls—bounded to enumerated
  descriptors and exercised scratch paths rather than all dynamic menus,
  modifier chords, or application bodies.
- [HelpSys and DInfo reimplementation specification](help-reimplementation-specification.md)
  defines selectable `Help-Full` (`full.sysout`) and `Help-Apps` (`apps.sysout`)
  `H0`/`H1` contracts for HelpSys index lookup, DInfo graph/view navigation
  and **Find!** text search, nuanced Exec `man` and `?` help routing, and the
  separate Apps Documentation strip—bounded to enumerated controls and
  offline-guarded fixtures without claiming full Exec/TEdit/Grapher or
  external-service parity.
- [File Package scratch source and selective load reimplementation specification](file-package-reimplementation-specification.md)
  defines `full.sysout` `FP-S`/`FP-C` contracts for scratch `{DSK}`
  `ADDTOFILE`/`WHEREIS`, initial `MAKEFILE` and versioned `REMAKE`, mixed-hit
  selective `LOADFNS`, full symbolic `IL:LOAD`, and the separate
  `CL:COMPILE-FILE` DFASL boundary without claiming general DFASL ABI or full
  File Package parity.
- [Process Status Window and Who-Line reimplementation specification](process-tools-reimplementation-specification.md)
  defines `full.sysout` `PT0`/`PT1` lifecycle, ordered menu/field descriptors,
  and safe conformance oracles for PSW (`WHO?`, `BT`, dynamic stale/rebuild
  refresh) and Who-Line (stock descriptors, `Select readtable` preview/cancel,
  Close/reinstall) without executing administrative or mutating leaves.
- [Offscreen monochrome bitmap reimplementation specification](bitmap-reimplementation-specification.md)
  defines the `Full-Bitmap/1` Level 1/Level 2 behavioral contract for private
  one-bit Interlisp bitmaps, `BITMAPBIT`, clipped/overlapping `BITBLT` and
  shading, and attached offscreen display-stream thin drawing—bounded to
  logical pixels without claiming color, font, window, or backing-store ABI
  parity.
- [Full FileBrowser operations reimplementation specification](filebrowser-operations-reimplementation-specification.md)
  defines `FULL-DSK/operations` `L1`/`L2` contracts for stock local `{DSK}`
  FileBrowser row selection, **Copy**, **Rename**, **Recompute**, stale-row
  handling, and the packaged plain-text **See** font failure—incorporating the
  native menu tree without claiming `apps`/`lisp`, remote-device, or
  repaired-font parity.

## Outside this release

See [Medley in the museum](../lisp-machine-preservation-web.md#medley-in-the-museum)
in the preservation web for the trail from archived Xerox PARC pages and
separate historical artifacts—such as the Grammar Writer's Workbench
`lfg.sysout` image—to the modern Interlisp Project repositories.
