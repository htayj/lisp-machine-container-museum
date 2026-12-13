---
okf_version: "0.1"
---

# Lisp Machine knowledge base

This is the durable research and interpretation layer of the repository. It records
what the preserved systems are, how their artifacts work, and what we learn while
running and studying them.

The root [README](../README.md) remains the practical guide to launching the museum.
These pages are written as portable Markdown so they can become the source of a future
public static site without moving the canonical content elsewhere.

The `docs/` directory is an Open Knowledge Format 0.1 bundle. OKF adds a small,
machine-readable metadata layer while retaining ordinary Markdown as the source.

## Collections

- [Interlisp and Medley](medley/index.md) traces Xerox Interlisp-D into the pinned
  Medley-on-Maiko Linux release, pairing first-launch orientation with
  historical and maintained profiles, live application and workflow dossiers,
  input, artifact, and release-bounded reimplementation studies.
- [Texas Instruments Explorer](ti-explorer.md) covers three working Explorer I worlds (4.1, 4.1+ and 6.0), native applications, and separate Explorer II and MicroExplorer materials.
- [Japanese Lisp machines](japanese-lisp-machines.md) follows ELIS from the Hydrogen prototype to the Celis emulator, ZEN and KANZEN, alongside five other Japanese machines.
- [Lisp-machine preservation web](lisp-machine-preservation-web.md) traces links from Hamburg to software distributions, original developers, manuals and related workstation collections.
- [Guided tour](tour/index.md) pairs linear CADR, Genera, and Medley guided
  sessions with compact orientation guides, application atlases, reviewed
  runtime views, and short interaction animations.
- [Symbolics Genera and Open Genera](genera/index.md) - The later Symbolics system,
  its Virtual Lisp Machine, and preserved Open Genera artifacts.
- [MIT CADR and LM-3](mit-cadr/index.md) - The earlier public MIT Lisp Machine
  lineage represented by CADR-compatible software and emulation.

## Start here

- [Open research questions](open-research-questions.md) indexes outstanding questions and links individual research passages to their source.
- [Comparing Lisp workstations: Medley, MIT CADR/LM-3, and Symbolics Genera](medley/comparing-lisp-workstations.md)
  compares maintained Medley Interlisp, MIT CADR/LM-3, and Symbolics Genera
  across window substrates, program selection, Exec and Listener histories,
  editing models, saved memory images, and host file boundaries.
- [Historical Interlisp-D and maintained Medley VM profiles](medley/historical-release-profiles.md)
  separates historical Xerox, Envos, and Venue profiles (Koto, Lyric, Medley
  1.x, Medley 2.0/2.01, plus documentary period-media identification keys) from
  the maintained Linux x86-64 Medley distribution and Maiko `RELEASE=351`
  sysout and backend profiles, with dated feature deltas and compatibility
  boundaries.
- [Four February 2021 Medley Git loadups: inert metadata and comparison](medley/archival-loadups.md)
  authenticates four February 14, 2021 `Interlisp/medley` (`4e5f0be`) sysout
  blobs (`lisp`, `full`, `xlisp`, `xfull35`) against their Git blob SHA-1 OIDs
  and inspects their `maiko-release-351` `IFPAGE`/`FPTOVP` headers inertly
  against Venue and maintained 2026 images—without booting, redistributing
  payloads, or authenticating any commercial-period 1985–1992 release image.
- [What Medley's lisp, full, and apps images can do at boot](medley/application-profiles.md)
  distinguishes exported names, resident code, desktop activation, and exercised
  capabilities across the three packaged sysouts (`EDITBM`, CLOS and
  `CLOS-browser`, Rooms, and NoteCards).
- [Exploring CLOS, Rooms, and NoteCards in Medley's `apps.sysout`](tour/medley/apps-session.md)
  walks through four separate independent `apps.sysout` hands-on sessions
  (**A1**, **A2**, **B**, and **C**)—CLOS and `CLOS-browser` (**A1**), Rooms
  activation with settled **Go to Room** versus **Make Door** switching (**A2**),
  NoteCards activation and creation (**B**), and cold-process read-only NoteFile
  reopening (**C**).
- [Committing a Lisp definition and reopening a TEdit document in Medley](medley/editor-workflows.md)
  contrasts live in-memory definition commits via SEdit `Done` (`Ctrl+X`) with
  saving and reopening native `.tedit` files via TEdit `Put`, `Quit`, and `Get`.
- [Browsing files, inspecting Lisp objects, and editing graphs in Medley](medley/browsing-and-inspection.md)
  documents reproducible `full.sysout` stops for FileBrowser (`Recompute` and
  the witnessed `See` font failure), Inspector (`As an ALIST`, `IT←selection`,
  and tagging), and Grapher (`Border` and `STOP`).
- [Why Medley FileBrowser See fails on plain text](medley/filebrowser-see.md)
  isolates `full.sysout`'s stock plain-text `See` failure to omitted PostScript
  metrics for TEdit's `PDF` font component, verifies that one private upstream
  Courier metrics file restores the unpatched native **See** button in a
  configured profile, and contrasts that with a scoped display-only `TEDIT-SEE`
  workaround.
- [Looking up the Interlisp-D Reference Manual in Medley](medley/help-workflow.md)
  records live `full.sysout` and `apps.sysout` HelpSys and DInfo workflows—including
  background-menu and `IRM.LOOKUP` hits, **Find!** hit/Middle-repeat/miss/reset
  versus silent **Lookup!** misses, nuanced Exec `man` and case-sensitive `?`
  dispatch, and the unconfigured `IRM.HOST&DIR` warning.
- [MasterScope program analysis in Medley](medley/program-analysis.md)
  cross-references live definitions via Exec `.` commands, documents automatic
  reanalysis on redefinition, verifies native `Browser`/`Grapher` `. SHOW PATHS`
  stippled invalidation and blank-interior click redraw after Interlisp
  `DEFINEQ` redefinition with `BROWSER.LCOM` loaded, and separates MasterScope
  from SEdit and on-disk DEdit.
- [Debugging, tracing, stepping, and advising in Medley](medley/debugging-and-tracing.md)
  contrasts `XCL:BREAK-FUNCTION`, `TRACE`, `STEP`, and `XCL:ADVISE-FUNCTION` on
  a scratch Common Lisp function in `full.sysout`.
- [Optional Medley software: Sketch, Lafite, and LOOPS](medley/optional-software.md)
  records bounded `full.sysout` activation checks for bundled Sketch and Lafite
  (`No Mail Handler Loaded`) alongside the separately distributed
  `Interlisp/loops` class browser.
- [Multi-room routes, Back Doors, and shared window placements in Medley Rooms](medley/rooms-workflow.md)
  traverses three named `apps.sysout` rooms (`Original`, `Amber`, `Blue`) via
  native door clicks, verifying one-step inverted Back Door retargeting (not a
  stack), room-local isolation, and independent per-room geometry for one shared
  window.
- [Linked NoteCards and writable cold reopen in Medley](medley/notecards-linked.md)
  combines two multi-process `apps.sysout` studies: writable cold reopen with
  Text edit, four-node/three-edge Browser recompute, and byte-preserving
  read-only verification across three processes, plus nested `SubBox`/`FiledCard`
  FileBoxes (`DN Root` → `DN Middle` → `DN Inner` → `DN Leaf`) traversed via
  native left-button clicks on inline link icons after read-only cold reopen—without
  claiming whole-UI parity, crash recovery, or proof that the 2021 Browser-card
  report is fixed.
- [Medley hardcopy to a PostScript file](medley/hardcopy.md) separates Medley's
  `VIEWER`/`PDF` default from stock PostScript missing-metrics truncation and
  verifies a completed one-page 16 × 8 PostScript bitmap export in private
  scratch using a hash-pinned upstream Courier metrics file via scoped
  `FONTDEVICEPROP`.
- [Editing monochrome bitmaps interactively with Medley's EDITBM](medley/bitmap-editor.md)
  exercises `full.sysout` `IL:EDITBM` as a transactional 16 × 8 pixel editor
  with held left-drag paint, middle-button erase, 1:1 preview parity, in-place
  `OK` commit returning the same `EQ` bitmap, and `Abort` error-exit rollback
  (contrasting with the 1985 manual's `Stop` label and `lisp.sysout`'s
  `MODERNWINDOW` failure).
- [From date-format menu to Lisp value in Medley](medley/lispusers-workflow.md)
  walks through loading on-disk `DATEFORMAT-EDITOR.LCOM` (M39 LispUsers),
  editing a date format through native `FREEMENU`, applying the returned
  `DATEFORMAT` list with `IL:GDATE` in `Exec (XCL)`, and verifying reopen plus
  `Abort` cancellation.
- [Month layout, in-place navigation, and a 1900 weekday bug in Medley's Calendar](medley/calendar.md)
  exercises on-disk `CALENDAR.LCOM` (M39 LispUsers) in `full.sysout`, verifying
  Version 2.1's native `CREATEW`/`MENU` interface, same-window month navigation
  (`Feb 2000` ↔ `Mar 2000`), and a Gregorian century-year weekday defect on
  February 1900 (`DAYSIN` gives 28 days, while `DAYOF` places February 1 on
  Wednesday instead of Thursday).
- [Turning caller-owned Lisp data into a graph with Medley's MakeGraph](medley/makegraph.md)
  exercises on-disk `MAKEGRAPH.LCOM` (M39 LispUsers) in `full.sysout`, verifying
  depth-one `MAKE.GRAPH.CONSTRUCT` returning a Grapher `GRAPH` record (versus
  the manual's node-list description), boxed repeated-datum terminal nodes
  (`EQUAL` but non-`EQ` IDs), and stale-until-`MAKE.GRAPH.UPDATE.WINDOW` redraws
  inside the same native Grapher window.
- [Medley startup XCL Exec input reimplementation specification](medley/exec-input-reimplementation-specification.md)
  enumerates startup `full.sysout` guest keyaction/interrupt data, terminal and
  XCL syntax classes, resident TTYIN edit/plain selector lookups, and the typed
  command-name table—bounded to selector lookup, not full effective end-to-end
  gesture or command-body coverage.
- [Medley SEdit and TEdit input reimplementation specification](medley/editor-input-reimplementation-specification.md)
  enumerates startup `full.sysout` scratch-editor lookup maps across all 65,536
  guest character codes in SEdit and TEdit plus source-derived routing—bounded
  to startup lookup tables, not full effective keyboard reachability,
  command-body, or pointer-chord coverage.
- [Medley native window menu dispatch reimplementation specification](medley/window-menu-reimplementation-specification.md)
  specifies ordered popup and attached-menu trees, shadowing, and gesture
  routing for five `full.sysout` fixtures (background, `CREATEW`, idle
  FileBrowser, ALIST Inspector, editable Grapher)—bounded to live menu-record
  enumeration and discriminating held/cancel traces, not exhaustive gesture
  injection or all command bodies.
- [Medley development tools reimplementation specification](medley/development-tools-reimplementation-specification.md)
  defines `full.sysout` `L0`/`L1` behavioral contracts for witnessed scratch
  MasterScope, `XCL:BREAK-FUNCTION` debugger, `TRACE`, interpreted `STEP`, and
  `:before` `XCL:ADVISE-FUNCTION` workflows—without claiming a complete
  debugger, full MasterScope grammar, or tests of every registered leaf.
- [Medley apps.sysout desktop activation and input dispatch](medley/apps-desktop-reimplementation-specification.md)
  defines cold `apps.sysout` `A0`/`A1` greeting activation, Rooms menu/window
  overrides and doors, and NoteCards icon, per-file, Text, and one-root Browser
  controls—bounded to enumerated descriptors and exercised scratch paths, not
  all dynamic menus, modifier chords, or handler bodies.
- [Medley HelpSys and DInfo reimplementation specification](medley/help-reimplementation-specification.md)
  defines selectable `Help-Full` (`full.sysout`) and `Help-Apps` (`apps.sysout`)
  `H0`/`H1` contracts for HelpSys index lookup, DInfo navigation and **Find!**
  text search, nuanced Exec `man` and `?` help routing, and the separate Apps
  Documentation strip—bounded to enumerated controls and offline-guarded
  fixtures.
- [Medley File Package scratch source and selective load reimplementation specification](medley/file-package-reimplementation-specification.md)
  defines `full.sysout` `FP-S`/`FP-C` contracts for scratch `{DSK}`
  `ADDTOFILE`/`WHEREIS`, initial `MAKEFILE` and versioned `REMAKE`, mixed-hit
  selective `LOADFNS`, full symbolic `IL:LOAD`, and the separate
  `CL:COMPILE-FILE` DFASL boundary without claiming general DFASL ABI or full
  File Package parity.
- [Medley Process Status Window and Who-Line reimplementation specification](medley/process-tools-reimplementation-specification.md)
  defines `full.sysout` `PT0`/`PT1` lifecycle, ordered menu/field descriptors,
  and safe conformance oracles for PSW (`WHO?`, `BT`, dynamic stale/rebuild
  refresh) and Who-Line (stock descriptors, `Select readtable` preview/cancel,
  Close/reinstall) without executing administrative or mutating leaves.
- [Medley offscreen monochrome bitmap reimplementation specification](medley/bitmap-reimplementation-specification.md)
  defines `Full-Bitmap/1` Level 1/Level 2 logical-pixel contracts for private
  one-bit Interlisp bitmaps, `BITMAPBIT`, clipped/overlapping `BITBLT` and
  shading, and attached offscreen display-stream thin drawing—without claiming
  color, font, window, or backing-store ABI parity.
- [Medley Full FileBrowser operations reimplementation specification](medley/filebrowser-operations-reimplementation-specification.md)
  defines `FULL-DSK/operations` `L1`/`L2` contracts for stock local `{DSK}`
  FileBrowser row selection, **Copy**, **Rename**, **Recompute**, stale-row
  handling, and the packaged plain-text **See** font failure—incorporating the
  native menu tree.
- [CADR and Genera interface style guide](cadr-and-genera-interface-style-guide.md)
  turns source, preserved-font, and reviewed runtime evidence into separate,
  release-profiled visual, typographic, layout, and interaction guidance for
  recreating either system without importing a generic retro aesthetic.
- [Medley Interlisp native interface style guide](medley/interface-style-guide.md)
  quantifies Medley's pinned one-bit X11 monochrome (`MEDLEY-261130-X11-MONO`)
  layout, raster typography, title bands, reverse-video popup highlights,
  `Who-Line`, and press-and-hold interaction rules without importing CADR,
  Genera, or generic retro aesthetics.
- [Publishing the museum documentation site](site-publication.md) records the
  Genera-profile static build, interaction model, public font boundary, visual
  validation, and GitHub Pages deployment contract.
- [Software areas and programs of the MIT CADR and Symbolics Genera](lisp-machine-software-catalog.md)
  maps the listeners, editors, mail and communication tools, development
  environments, services, language products, system facilities, and demonstrations,
  with links to release-bounded exhaustive catalogs for each preserved system.
- [Software areas and applications in the pinned Medley release](medley/software-areas-and-applications.md)
  reconciles all 786 compiled modules, three sysout loadup dribbles, selected
  source declarations, native UI substrates, and reviewed visual or open-gap
  status across 40 stable Medley areas (`M01`–`M40`), separate from D01–D60 and
  backed by the generated [pinned Medley software census data](medley/software-census-data.md)
  and static per-path [Medley fallback module index](medley/module-index.md)
  for the 388 directory-fallback modules (a static lookup index, not a runtime
  audit of all 388 modules).
- [Application dossier coverage](software-application-dossiers.md) defines the
  finite 60-topic (`D01`–`D60`) documentation boundary for MIT CADR/LM-3 and
  Symbolics Genera, the editor-depth evidence standard, and the exact completed,
  grouped, and runtime-blocked status for every CADR/Genera catalog entry;
  Medley tracks its separate 40-area (`M01`–`M40`) catalog and
  [Medley coverage register](medley/coverage.md) independently.
- [Reimplementation specification coverage](reimplementation-specification-coverage.md)
  tracks the MIT CADR/LM-3 and Symbolics Genera `D01`–`D60` reconstruction
  contracts, their release profiles, visual evidence obligations, and
  completion gates alongside Medley's separate release-bounded specification
  inventory.
- [What executes on CADR and Genera Lisp machines](lisp-machine-instruction-execution-stack.md)
  follows Lisp source through compiled functions to CADR macroinstructions and
  microinstructions or Ivory instructions and VLM interpretation, and distinguishes
  executable code from loader commands and saved-world state.
- [CADR System 303 macroinstruction and microarchitecture specification](mit-cadr/cadr-macroinstruction-and-microarchitecture-reimplementation-specification.md)
  defines the 16-bit compiler-visible ISA, 48-bit control-store engine, release
  deltas, restart rules, and objective conformance tests.
- [Ivory I-machine and Open Genera VLM specification](genera/ivory-i-machine-and-vlm-reimplementation-specification.md)
  defines the 40-bit tagged object model, complete instruction families, calls,
  traps, memory translation, VLM execution, and Life Support boundary.
- [CADR browser and WebAssembly implementation roadmap](mit-cadr/cadr-browser-webassembly-implementation-roadmap.md)
  gives the complete `usim`-centered path from deterministic headless execution
  through display, input, crash-consistent private disks, offline museum release,
  and optional networking or translation.
- [CADR-WEB reproducible museum release evidence scaffolding](mit-cadr/cadr-web-reproducible-museum-release-scaffolding.md)
  records M14's deterministic static inventory, direct-input provenance, rights,
  empty-production receipt-admission boundary, and conformance-report nonclaim of
  runtime-offline behavior or CW4.
- [CADR-WEB-303 ABI1.1 deterministic tracing and snapshot specification](mit-cadr/cadr-deterministic-tracing-and-snapshot-reimplementation-specification.md)
  defines the new portable-core CDRGTRC1/CDRSNAP1 trace and continuation boundary.
- [CADR-WEB-303 ABI1.2 headless WebAssembly core specification](mit-cadr/cadr-webassembly-headless-core-reimplementation-specification.md)
  specifies the bare Wasm module, dedicated worker, streamed immutable-artifact
  verifier, bounded memory, and native/Wasm conformance boundary.
- [CADR-WEB-303 ABI1.3 boot-media controller specification](mit-cadr/cadr-boot-media-controller-reimplementation-specification.md)
  specifies the selected disk path, volatile boot-scratch overlay, canonical
  controller/media witnesses, and native/Wasm M4 gate.
- [CADR-WEB-303 ABI1.4 deterministic machine scheduler specification](mit-cadr/cadr-deterministic-machine-scheduler-reimplementation-specification.md)
  specifies guest-slot event ordering, the selected I/O-board subset, worker
  lifecycle controls, CDRSTATE5, and the native/Wasm M5 gate.
- [CADR-WEB-303 ABI1.4 headless System 303 Listener boot oracle specification](mit-cadr/cadr-system-303-headless-listener-boot-oracle-reimplementation-specification.md)
  specifies immutable artifact preflight, exact raw Cadet boot input, the
  source-defined Listener A/B/C oracle, post-observer quiescence, READY3, and
  three-run native/Wasm M6 conformance.
- [CADR-WEB-303 M6-DEVID1 disk-evidence continuation policy](mit-cadr/cadr-m6-disk-evidence-continuation-policy.md)
  records the separately compiled retained-prefix/SHA-256-tail continuation
  witness and its explicit, still-unmet READY4 runtime gate.
- [CADR-WEB-303 ABI1.5 monochrome display and browser renderer specification](mit-cadr/cadr-monochrome-display-renderer-reimplementation-specification.md)
  specifies raw framebuffer and dirty-transfer semantics, integral rendering, the
  synthetic native/Wasm pixel gate, and the remaining real-System-303 checkpoint
  obligation.
- [CADR-WEB-303 keyboard input reimplementation specification](mit-cadr/cadr-keyboard-input-reimplementation-specification.md)
  specifies complete CADR key normalization and scan transitions, deterministic
  chord ordering, lost-keyup recovery, and accessible browser alternatives.
- [CADR-WEB-303 pointer and interactive lifecycle reimplementation specification](mit-cadr/cadr-pointer-and-interactive-lifecycle-reimplementation-specification.md)
  specifies tablet calibration, ordered button transitions, reset, pause and resume,
  focus-loss recovery, and generation-scoped worker protocol records.
- [CADR-WEB-303 private disk-overlay reimplementation specification](mit-cadr/cadr-private-disk-overlay-reimplementation-specification.md)
  specifies immutable bases, crash-consistent private overlay commits, atomic
  import/export, quota behavior, and reload recovery.
- [CADR-WEB-303 audio and Votrax reimplementation specification](mit-cadr/cadr-audio-and-votrax-reimplementation-specification.md)
  specifies the selected beeper and speech profiles, deterministic samples and
  events, worklet behavior, and their remaining runtime evidence gates.
- [CADR-WEB-303 debugger reimplementation specification](mit-cadr/cadr-debugger-reimplementation-specification.md)
  specifies exact-boundary stops, breakpoints, paused inspection, provenance,
  portable bug records, resume, and stale-owner safety.
- [CADR-WEB-303 browser hardening and accessibility reimplementation specification](mit-cadr/cadr-browser-hardening-and-accessibility-reimplementation-specification.md)
  specifies the M13 hostile-input, resource, no-network, worker-loss, persistence,
  audio, and external accessible-control contract without claiming runtime closure.
- [CADR-WEB-303 M13 conformance campaign checklist](mit-cadr/cadr-m13-conformance-checklist.md)
  records case-by-case F01--F15b evidence, source identities, and the remaining
  runtime obligations before C-M13 can close.
- [CADR-WEB portable core and host ABI](mit-cadr/cadr-web-core-architecture-decision.md)
  records the portable machine boundary and the deterministic pull-style contract
  between the CADR core and native or browser hosts.
- [Native CADR instruction-boundary oracle](mit-cadr/cadr-native-instruction-oracle-design.md)
  describes the frozen pre-refactor witness used to prove exact clock-slot,
  canonical-state, and ordered-mutation parity during core extraction.
- [Genera browser and WebAssembly investigation roadmap](genera/genera-browser-webassembly-investigation-and-implementation-roadmap.md)
  gates a local licensed-world implementation through Ivory engine validation,
  communication and coprocessor closure, paging, Cold Load, a bounded X11 server,
  persistence, and explicit useful partial releases.
- [Medley in the browser: upstream evidence, feasibility, and qualification boundary](medley/browser-feasibility.md)
  separates upstream Medley Online (VNC) and `wasm.interlisp.org` reports from
  pinned Emscripten build sources, absent local WASM release payloads, concrete
  source hazards, and minimum offline qualification jobs—without implementing
  browser support.
- [Lisp Listeners and editable input reimplementation specification](lisp-listeners-reimplementation-specification.md)
  defines the System 46, System 303, and Genera 8.5 Listener state, histories,
  input editing, ZDT/ZTOP embodiments, command dispatch, recovery, visible regions,
  and conformance tests.
- [Program selection, activities, and window management reimplementation specification](program-selection-activities-and-window-management-reimplementation-specification.md)
  defines the release-specific registries, reuse/create selection order, System and
  Select keys, System Menu transactions, Select Key Selector, Split Screen, live
  layouts, failure behavior, visual references, and conformance tests.
- [Screen Editor and Frame-Up layout design reimplementation specification](screen-editor-and-frame-up-layout-design-reimplementation-specification.md)
  defines four release-selectable live-window and program-layout profiles, complete
  staged pointer and command binding trees, geometry and pane algorithms, Undo and
  partial effects, code generation, Zmacs integration, screenshots, and conformance
  tests.
- [How CLIM was used across the software catalogs](clim-use-across-lisp-machine-software.md)
  audits all sixty dossiers, separating true CLIM applications, ports, consumers,
  and compatibility hooks from Dynamic Windows and the earlier TV/EINE/ZWEI stack.
- [MIT CADR/LM-3 TV window-system reimplementation specification](mit-cadr/tv-window-system-reimplementation-specification.md)
  defines release-selectable raster, sheet, exposure, stream, input, selection,
  menu, frame, constraint, typeout, and environment behavior with implementation,
  compiled-artifact, runtime, and manual evidence plus conformance tests.
- [Symbolics Genera Dynamic Windows reimplementation specification](genera/dynamic-windows-reimplementation-specification.md)
  specifies typed presentations, input contexts and handlers, commands, output
  histories, formatted layout, redisplay, frameworks, panes, and reusable clients
  against the preserved source tree, world, runtime, manuals, and 1989 paper.
- [Ragged window borders in Symbolics Genera](genera/ragged-window-borders.md)
  identifies the zig-zag edges as four-way viewport-continuation indicators,
  including the less commonly seen left and right forms, their exact selected-source
  contract, application inventory, and reviewed runtime evidence.
- [RPC, embedding, UX, and Macintosh integration](rpc-embedding-ux-and-macintosh-integration.md)
  traces the public CADR UNIX-interface boundary through Genera's typed RPC/XDR
  layers, host embedding, UX services, MacIvory and Macintosh integrations, and
  Keyboard Control, with complete command and API inventories.
- [CL-HTTP and the contributed Web systems](cl-http-and-contributed-web-systems.md)
  reconstructs the server, clients, proxy, W3P, W4, Lambda IR, Showable
  Procedures/Btree substrate, direct controls, bundled examples, security
  findings, and verified unloaded-world boundary.
- [The Genera HACKS demonstration suite](genera/genera-hacks-demonstration-suite.md)
  gives all 18 registered demonstrations separate implementation and control
  studies with lineage and provenance, including verified WORM controls and
  TV-BUG’s two stock X depth results.
- [CADR HACKS, display, sound, and novelty programs](mit-cadr/cadr-hacks-display-sound-and-novelty-suite.md)
  gives every active HACKS component, omitted canonical demo, and compiled support
  object a separate source-grounded treatment, with complete controls and a reviewed
  live QIX capture.
- [DOCTOR, the ELIZA-style conversational program](mit-cadr/doctor.md) documents the
  engine, executable rule corpus, complete controls, Multics-to-CADR lineage, source
  defects, and a reviewed synthetic System 303 conversation.
- [Spacewar on the MIT Lisp Machine](mit-cadr/spacewar-on-the-lisp-machine.md)
  reconstructs the complete game from the public System 46 and maintained System
  303 implementations and verifies its live playfield through the isolated CADR
  harness.
- [Directory, difference, and buffer editors](directory-difference-and-buffer-editors.md)
  compares Dired, BDired, Edit Buffers, List Buffers, Kill Or Save Buffers, and
  Compare Directories across the preserved systems, including complete command
  inventories and implementation/runtime discrepancies.
- [Directory, difference, and buffer editors reimplementation specification](directory-difference-and-buffer-editors-reimplementation-specification.md)
  defines System 46, System 303, and Genera 8.5 view models, complete effective
  input and presentation trees, deferred-operation ordering, partial failures,
  reviewed Edit Buffers visuals, protocol surfaces, and conformance tests.
- [Help, self-documentation, and Document Examiner](help-self-documentation-and-document-examiner.md)
  connects editor and system Help to Genera's documentation browser, with complete
  controls, search behavior, source-only findings, and a reviewed live frame.
- [Help, self-documentation, and Document Examiner reimplementation specification](help-self-documentation-and-document-examiner-reimplementation-specification.md)
  defines the release-selectable state, exhaustive effective input/gesture trees,
  failures, private-document bytes, visual requirements, and conformance suite.
- [Presentation Inspector in Symbolics Genera](genera/presentation-inspector.md)
  explains how Genera diagnoses presentation hierarchies, input contexts, handlers,
  gestures, menus, priorities, and translator failures.
- [Zmail on the MIT CADR/LM-3](mit-cadr/zmail.md) and
  [Zmail and mail composition in Genera](genera/zmail.md) document the two mail
  environments, complete release-bounded controls, composition modes, transport
  boundaries, source findings, and safe runtime observations. The
  [Genera declared-build source manifest](genera/zmail-declared-build-source-manifest.md)
  gives the rights-safe 47-member version/size/hash oracle. Exact companions close
  the [named-command effects](zmail-command-effect-closure.md),
  [mail-file grammars and failures](zmail-mail-file-format-semantics.md), and the
  [System 303](mit-cadr/zmail-filter-universe-profile-semantics.md) and
  [Genera](genera/zmail-filter-universe-profile-semantics.md) filter, universe,
  Profile, and option semantics.
- [ZMail and mail composition reimplementation specification](zmail-and-mail-composition-reimplementation-specification.md)
  defines five separately selectable System 46, System 303, and Genera 8.5 reader
  and composition targets, their complete effective input trees, persistence and
  partial-failure order, reviewed visible states, and conformance tests.
- [Converse, direct messages, and notifications](converse-direct-messages-and-notifications.md)
  compares QSend, Converse, SHOUT, network notices, central notification delivery,
  and the Notifications viewer, including complete controls and reviewed live states.
- [Converse, direct messages, and Notifications reimplementation specification](converse-direct-messages-and-notifications-reimplementation-specification.md)
  defines separate System 46 and maintained System 303 public-source profiles, a
  System 452.1/Zmail 442.0 licensed-source profile, and a bounded Genera 8.5 System
  452.22 runtime witness, with complete effective input trees through its normative
  [CADR](mit-cadr/converse-direct-messaging-bindings-and-semantics.md) and
  [Genera](genera/converse-notifications-bindings-and-semantics.md) companions.
- [Screen Editor and Frame-Up](screen-editor-and-frame-up.md) distinguishes live
  window-hierarchy editing from Genera program-frame design, traces the Screen Editor
  lineage, inventories every control, and includes fresh runtime evidence.
- [Emergency Break and the cold-load stream](emergency-break-and-cold-load-stream.md)
  explains the degraded recovery console in System 46, LM-3 System 303, and Genera,
  including verified System 303 and Genera evaluations and reviewed runtime captures.
- [Emergency Break and degraded interaction paths reimplementation specification](emergency-break-and-degraded-interaction-paths-reimplementation-specification.md)
  gives release-selectable cold-console, complete D04-owned input-tree, exact
  debugger-transition, ownership, recursive-degradation, failure, visual, and
  conformance contracts.
- [Flavors, classes, CLOS, and the Flavor Examiner](flavors-clos-and-flavor-examiner.md)
  separates the CADR object facilities from Genera New Flavors and CLOS, inventories
  their inspection commands, and records implementation findings and live behavior.
- [Trace, Stepper, breakpoints, and call analysis](trace-stepper-breakpoints-and-call-analysis.md)
  compares execution-analysis models and complete control surfaces from System 46
  through Genera, including controlled cross-system runtime evidence.
- [Metering and performance analysis](metering-and-performance-analysis.md) compares
  counter snapshots, page tracing, event metering, sampling, reports, and the Genera
  Metering Interface without conflating their different implementations.
- [File systems and file service](file-systems-and-file-service.md) follows the
  pathname, access-path, protocol, store, and user-interface layers from System 46
  QFILE through LM-3 Local-File/LMFILE and Genera QFILE, NFILE, NFS, and LMFS.
- [MIT disk labels, packs, checkout, and file-system repair](mit-cadr/disk-labels-packs-and-file-system-repair.md)
  and [Genera FSEdit and File System Maintenance](genera/fsedit-and-file-system-maintenance.md)
  document storage repair from physical labels through file-system salvage, with
  complete controls and conservative destructive-operation boundaries.
- [Tape systems and the Tape Utility Frame](tape-systems-and-tape-utility-frame.md)
  distinguishes the absent System 46 subsystem, the later LMI Tape/TFrame stack in
  maintained System 303, and Genera's separate tape streams, formats, transports,
  distribution paths, FEP activity, and complete administration command surface.
- [CADR site data, login, and Site Editor](mit-cadr/site-data-login-and-site-editor.md)
  and [Genera Namespace administration and editor](genera/namespace-administration-and-editor.md)
  document identity, site/host tables, namespace objects, complete editor controls,
  persistence boundaries, the Bogodyne System 500.0 partial site update, and the
  Genera primary save verified across cold boot.
- [Background services and operations dashboards](background-services-and-operations-dashboards.md)
  compares CADR process/operator surfaces with the Genera Mailer, Printer Spooler,
  Domain Server, and File Server programs and their shared logging substrate.
- [Lisp runtime, compiler, and development environment](lisp-runtime-compiler-and-development-environment.md)
  compares the reader/evaluator, language context, storage, scheduler, garbage
  collector, compiler pipelines, development release, and live machine-code output.
- [Ivory, FEP, and Open Genera VLM implementation layers](ivory-fep-and-open-genera-vlm-implementation-layers.md)
  separates the Ivory execution architecture, physical and virtual front ends,
  Life Support, host controls, debuggers, platform systems, and CADR comparison.
- [Compiler Tools, grammars, lexers, and the Syntax Editor](compiler-tools-grammar-lexer-and-syntax-editor.md)
  reconstructs Genera's shared foreign-language compiler IR, parser generators,
  incremental lexer/parser, syntax-aware Zmacs commands, templates, and exact
  unloaded-world boundary.
- [Conversion Tools and source migration on Symbolics Genera](conversion-tools-and-source-migration.md)
  reconstructs the structured source-to-source engine, all 14 Zmacs commands and
  query controls, built-in conversion sets, mappings, extension API, and exact
  unloaded-world boundary.
- [The NS electronic-design family](ns-electronic-design-family.md) reconstructs
  Basic-NS, Schematic-NS, Gate-Array-NS, PCB-NS, and VLSI-NS; inventories every
  compiled command, menu action, and gesture; and documents the schematic,
  simulation, board, IC-layout, interchange, and preservation boundaries.
- [CLOE development and runtime environment](cloe-development-and-runtime-environment.md)
  reconstructs CLOE Developer's Genera-to-Intel migration and delivery pipeline,
  DOS/Windows CLIM port, Listener/debugger, files, all documented bindings, and
  exact evidence that the product is absent from the preserved media and base world.
- [Symbolics C, FORTRAN, and Pascal environments](symbolics-c-fortran-and-pascal-environments.md)
  compares the three integrated Genera language products, their compiler/runtime,
  editor, listener, debugger, build, library, Lisp-interoperation, and complete
  recovered language-specific command surfaces.
- [System construction, patches, worlds, bands, and distribution](system-construction-patches-worlds-and-distribution.md)
  follows both systems from declarations and builds through patches, CADR load bands,
  Genera worlds, delivery worlds, distributions, and restoration.
- [Source comparison, Compare/Merge, and version control](source-comparison-compare-merge-and-version-control.md)
  documents SRCCOM on both systems and preserves the exact disabled-system boundary
  around Genera's media-present Compare/Merge and Version Control facilities.
- [Formatting, spelling, and text production utilities](formatting-spelling-and-text-production-utilities.md)
  follows `FORMAT`, `FQUERY`, grinders, dribbling, spelling, Bolio, Sage, fonts, and
  editor-side document production across System 46, System 303, and Genera 8.5.
- [Concordia, structured documentation, and book design](concordia-document-and-book-design.md)
  documents the NSage record model, structural Zmacs authoring, Page Previewer,
  book-design inheritance and Browser, all application commands, serialized
  formats, CADR/LM-3 boundary, and exact runtime load state.
- [Mathematical and numeric facilities on CADR and Genera](mathematical-and-numeric-facilities.md)
  inventories the complete `MATH` matrix API, rational/complex layers, numeric
  families, infix grammars, implementation changes, and a preserved runtime anomaly.
- [Macsyma 421 on Lisp machines](macsyma-421-symbolic-mathematics-environment.md)
  reconstructs the symbolic-mathematics product, all menu panels and expression
  gestures, plotting, Help, MEDIT, Display Editor, Zmacs integration, MIT/LM-3
  lineage, and exact unloaded-world boundary.
- [Joshua rule and inference environment](joshua-rule-and-inference-environment.md)
  reconstructs the optional expert-system product, predicate protocol, unification,
  RETE rules, truth maintenance, objects, tracing, metering, commands, presentations,
  Zmacs support, Jericho examples, and public AMORD lineage evidence.
- [Exploring NetHack in Statice and Joshua](genera/nethack-in-statice-and-joshua.md) follows dragon armor from persistent records to a rule query.
- [Dragon inference on the XL1200](genera/nethack-dragon-inference-on-xl1200.md) shows the rule joins and the premises behind a Joshua answer.
- [Statice persistent object and database environment](statice-persistent-object-and-database-environment.md)
- [Statice transactions and recovery on the XL1200](genera/statice-xl1200-transaction-probes.md)
- [Statice 2.0 dictionary and release 466 programming interface](genera/statice-programming-interface.md)
- [Statice Browser input and command dispatch](genera/statice-browser-input.md)
- [Disposable Statice page store on the VLM](genera/statice-vlm-page-store.md)
  reconstructs the development, run-time, server, Browser, DBFS/B*-tree storage,
  transactions, recovery, backup, maintenance, and preservation surfaces.
- [Dynamic Windows and presentation-based interaction](dynamic-windows-and-presentation-based-interaction.md)
  explains Genera's typed object-to-output links, input contexts, translators,
  command tables, redisplay, program frameworks, generic programs, and CADR
  antecedents, with reviewed runtime examples.
- [CLIM 2 on Symbolics Genera](clim-2-on-genera.md)
  documents the optional portable UI system, Silica, native/CLX/PostScript ports,
  complete facility map and default Genera gestures, compiled-only source boundary,
  and exact unloaded-world result.
- [CLIM 2 demonstrations and tutorial programs](clim-demonstrations-and-tutorial.md)
  documents every chooser registration, tutorial stage, test family, command,
  presentation gesture, dependency, format, implementation finding, and exact
  screenshot blocker in the inspected optional CLIM media.
- [Product and programming examples in Genera](product-and-programming-examples.md)
  audits every bounded Core, Joshua/Jericho, Statice, Color, and CL-HTTP example,
  with complete direct controls for all fourteen example frames, source-only
  findings, side-effect boundaries, and exact runtime blockers.
- [CLX, remote X screens, and X server facilities on Genera](clx-remote-x-screens-and-x-server-facilities.md)
  separates guest X clients, the historical hardware-only X server, CLX-CLIM,
  VLM display transport, and the museum's host-side Xvfb harness.
- [FED and the Font Editor generations](fed-and-font-editor-generations.md)
  compares the System 46 old-window, XFED, and new-window branches, maintained
  System 303 FED, and Genera's separate Bitmap Editor-based Font Editor.
- [Bitmap, stipple, and raster paint editors](bitmap-stipple-and-raster-paint-editors.md)
  documents CADR PAINT/NPAINT and Genera's Bitmap/Stipple Editor family with complete
  controls, raster/register semantics, file/object workflows, and source-only defects.
- [Genera Graphic Editor and structured drawing](genera-graphic-editor-and-structured-drawing.md)
  inventories the object-based drawing model, all active commands and transforms,
  gestures, formats, presentation semantics, source-only findings, and exact
  optional-system runtime boundary.
- [Color systems, the Genera Color Editor, and CADR color experiments](color-systems-and-color-editor.md)
  distinguishes indexed and direct color, inventories the complete Color Editor and
  Palette interactions, and analyzes the CADR color substrate plus COLORHACK,
  COLXOR, and CAFE without inventing lineage.
- [Inks, faces, and character styles in Symbolics Genera](genera/inks-faces-and-character-styles.md)
  explains semantic family/face/size styles, per-device raster-font mapping, Zmacs
  and hardcopy customization, native colors and stipples, and the distinct CLIM ink
  model with source and runtime evidence.
- [Gray patterns, textures, and stipples in Symbolics Genera](genera/gray-patterns-and-stipples.md)
  renders all twelve TV gray masks, twenty-five active textures, and six inactive
  candidates as exact `#`/`.` periods; it also documents all nine dynamic pattern
  roles, density, storage, device selection, customization, application use, runtime
  reachability, and preservation boundaries.
- [Images, drawing primitives, and visual-asset substrates](images-drawing-and-visual-asset-substrates.md)
  maps Genera's BITBLT, Dynamic Windows drawing, image objects and formats,
  compression, FrameThrower hardware, and complete installed asset census while
  linking the distinct public CADR recovery boundary.
- [Hardcopy, Press, printing, and plot output](hardcopy-press-printing-and-plot-output.md)
  follows CADR Press, XGP, DPLT, and Versatec output into Genera's format/device
  registry, Function-Q capture, printer queues, spooler, and PostScript paths, with
  two reviewed live option-form crops.
- [SUPDUP, Telnet, and the Genera Terminal program](network-terminal-applications.md)
  traces the network-terminal architecture from CADR NVT windows to Genera's
  protocol/filter/simulator stack and inventories every local command and option.
- [Network terminal applications reimplementation specification](network-terminal-applications-reimplementation-specification.md)
- [D11 — Object Inspector and Presentation Inspector reimplementation specification](object-inspector-and-presentation-inspector-reimplementation-specification.md)
- [D12 — Error Handler and graphical debugger reimplementation specification](error-handler-and-graphical-debuggers-reimplementation-specification.md)
- [D13 — Trace, Stepper, breakpoints, and call analysis on System 46, System 303, and Genera 8.5](trace-stepper-breakpoints-and-call-analysis-reimplementation-specification.md)
- [D14 — Peek and live system observation](peek-and-live-system-observation-reimplementation-specification.md)
- [D15 — Metering and performance analysis reimplementation specification](metering-and-performance-analysis-reimplementation-specification.md)
- [D16 — Flavors, CLOS, and the Flavor Examiner reimplementation specification](flavors-clos-and-flavor-examiner-reimplementation-specification.md)
- [D17 — File systems, Dired-facing operations, and file service](file-systems-dired-facing-operations-and-file-service-reimplementation-specification.md)
- [D18 — Disk labels, packs, salvage, and file-system maintenance](disk-labels-packs-salvage-and-file-system-maintenance-reimplementation-specification.md)
- [D19 — Tape systems and the Tape Utility Frame reimplementation specification](tape-systems-and-tape-utility-frame-reimplementation-specification.md)
- [D20 — Site data and Namespace administration](site-data-and-namespace-administration-reimplementation-specification.md)
- [D21 — Background services and operations dashboards reimplementation specification](background-services-and-operations-dashboards-reimplementation-specification.md)
- [D22 — Lisp runtime, compiler, and development environment reimplementation specification](lisp-runtime-compiler-and-development-environment-reimplementation-specification.md)
- [D23 — Compiled objects, QFASL, relocation, and UNFASL reimplementation specification](compiled-objects-qfasl-relocation-and-unfasl-reimplementation-specification.md)
- [D24 — System construction, patches, worlds, bands, and distribution](system-construction-patches-worlds-bands-and-distribution-reimplementation-specification.md)
- [D25 — Source Comparison, Compare/Merge, and Version Control Reimplementation Specification](source-comparison-compare-merge-and-version-control-reimplementation-specification.md)
- [D26 — Formatting, spelling, and text-production utilities reimplementation specification](formatting-spelling-and-text-production-utilities-reimplementation-specification.md)
- [D27 — Mathematical and numeric facilities reimplementation specification](mathematical-and-numeric-facilities-reimplementation-specification.md)
- [D29 — CLIM 2 on Genera reimplementation specification](genera/clim-2-on-genera-reimplementation-specification.md)
- [D30 — FED and Font Editor generations reimplementation specification](fed-and-font-editor-generations-reimplementation-specification.md)
- [D31 — Bitmap, stipple, and raster paint editors — reimplementation specification](bitmap-stipple-and-raster-paint-editors-reimplementation-specification.md)
- [D32 — Genera Graphic Editor and structured drawing reimplementation specification](genera/genera-graphic-editor-and-structured-drawing-reimplementation-specification.md)
- [D33 — Color systems and Color Editor reimplementation specification](color-systems-and-color-editor-reimplementation-specification.md)
- [D34 — Images, drawing primitives, and visual-asset substrates](images-drawing-primitives-and-visual-asset-substrates-reimplementation-specification.md)
- [D35 — Hardcopy, Press, printing, and plot output reimplementation specification](hardcopy-press-printing-and-plot-output-reimplementation-specification.md)
- [D36 — Concordia 444 structured documentation and book design](genera/concordia-reimplementation-specification.md)
- [D37 — Symbolics C, FORTRAN, and Pascal environments reimplementation specification](genera/symbolics-c-fortran-and-pascal-environments-reimplementation-specification.md)
- [D38 — Compiler Tools, grammars, lexers, and the Syntax Editor](genera/compiler-tools-grammars-lexers-and-syntax-editor-reimplementation-specification.md)
- [D39 — Conversion Tools 436 on Genera reimplementation specification](genera/conversion-tools-reimplementation-specification.md)
- [D40 — Joshua rule and inference environment reimplementation specification](genera/joshua-rule-and-inference-environment-reimplementation-specification.md)
- [D41 — Statice persistent object system reimplementation specification](genera/statice-persistent-object-system-reimplementation-specification.md)
- [Statice 466 DBFS storage and recovery](genera/statice-storage-and-recovery.md)
- [D42 — Macsyma 421 on Open Genera 8.5](genera/macsyma-421-reimplementation-specification.md)
- [D43 — NS electronic-design family reimplementation specification](genera/ns-electronic-design-family-reimplementation-specification.md)
- [D44 — CLOE 3.1 development and runtime reimplementation specification](genera/cloe-development-and-runtime-reimplementation-specification.md)
- [D45 — Network transports and protocol architecture on System 46, System 303 and Genera 8.5](network-transports-and-protocol-architecture-reimplementation-specification.md)
- [D46 — Network services and site utilities reimplementation specification](network-services-and-site-utilities-reimplementation-specification.md)
- [D47 — RPC, embedding, UX, and Macintosh integration reimplementation specification](rpc-embedding-ux-and-macintosh-integration-reimplementation-specification.md)
- [D48 — CLX, remote X screens, and X server facilities](genera/clx-remote-x-screens-and-x-server-facilities-reimplementation-specification.md)
- [D49 — CL-HTTP and contributed Web systems reimplementation specification](genera/cl-http-and-contributed-web-systems-reimplementation-specification.md)
- [D50 — CADR microcode, microassembler, and console debugger reimplementation specification](mit-cadr/cadr-microcode-microassembler-and-console-debugger-reimplementation-specification.md)
- [D51 — CADR diagnostics, checkout, and hardware tools reimplementation specification](mit-cadr/cadr-diagnostics-checkout-and-hardware-tools-reimplementation-specification.md)
- [D52 — Ivory, the FEP, and Open Genera VLM implementation layers](genera/ivory-fep-and-open-genera-vlm-implementation-layers-reimplementation-specification.md)
- [D53 — MUNCH and Munching Squares](munch-and-munching-squares-reimplementation-specification.md)
- [D54 — LEXIPHAGE word-eater reimplementation specification](lexiphage-reimplementation-specification.md)
- [D55 — Spacewar reimplementation specification](mit-cadr/spacewar-reimplementation-specification.md)
- [D56 — Doctor conversational program reimplementation specification](mit-cadr/doctor-conversational-program-reimplementation-specification.md)
- [D57 — CADR HACKS, display, sound, and novelty suite reimplementation specification](mit-cadr/cadr-hacks-display-sound-and-novelty-suite-reimplementation-specification.md)
- [D58 — Genera HACKS 440.0 demonstration suite](genera/genera-hacks-demonstration-suite-reimplementation-specification.md)
- [D59 — CLIM demonstrations and tutorial reimplementation specification](genera/clim-demonstrations-and-tutorial-reimplementation-specification.md)
- [D60 — Product and programming examples reimplementation specification](genera/product-and-programming-examples-reimplementation-specification.md)
  defines separately selectable System 46, maintained System 303, Genera selected-
  source/manual, and Genera 8.5 runtime profiles, with complete effective input trees
  through its normative [CADR](mit-cadr/supdup-telnet-bindings-and-protocol-semantics.md)
  and [Genera](genera/terminal-bindings-protocols-and-simulators.md) companions,
  exact connection/protocol/failure contracts, and reviewed disconnected visuals.
- [Network services and site utilities](network-services-and-site-utilities.md)
  compares the CADR Chaos service sets and MIT-local utilities with Genera's generic
  server framework, complete FTP/TFTP/DNS/Finger/TCP surfaces, security defaults,
  and fresh read-only registry observations.
- [Network transports and protocol architecture](network-transports-and-protocol-architecture.md)
  compares Chaosnet, Ethernet/ARP, EFTP/QFILE transport, Genera's generic
  service-path graph, IP/TCP, RPC/NFS, routing, and operator diagnostics across
  System 46, maintained System 303, and Genera 8.5.
- [CADR microcode, microassembler, and console debugger](mit-cadr/cadr-microcode-microassembler-and-console-debugger.md)
  documents the UCODE build and artifact pipeline, incremental microassembly, remote
  hardware/Lisp inspection, and the complete release-bounded CC command interface.
- [CADR diagnostics, checkout, and hardware tools](mit-cadr/cadr-diagnostics-checkout-and-hardware-tools.md)
  covers the machine-test hierarchy, memory and disk checkout, PROM and controller
  assemblers, continuity/probe automation, and raw Chaos interface diagnostics.
- [Publishing runtime screenshots for museum documentation](screenshot-publication-rights-review.md)
  records the capture-specific U.S. fair-use review, publication limits, license
  boundary, and reassessment process for curated CADR and Genera runtime images.
- [From EINE to ZWEI and Zmacs](lisp-machine-text-editors.md) explains the
  editor lineage, separates reusable ZWEI machinery from the Zmacs application,
  and links the code- and runtime-grounded feature and keybinding references for
  both preserved systems.
- [Super modifier uses on CADR/LM-3](mit-cadr/super-modifier-uses.md) and
  [Hyper modifier uses on CADR/LM-3](mit-cadr/hyper-modifier-uses.md) aggregate
  public-source roles, ignored/normalized paths, and application-local conventions
  across the selected System 46 and System 303 profiles.
- [Super modifier uses in Genera](genera/super-modifier-uses.md) and
  [Hyper modifier uses in Genera](genera/hyper-modifier-uses.md) provide the
  corresponding Genera 8.5 application-by-application catalogs, including inherited
  Dynamic Windows behavior and optional, compiled, and inactive evidence boundaries.
- [EINE, ZWEI, and Zmacs editor-family reimplementation
  specification](eine-zwei-and-zmacs-editor-family-reimplementation-specification.md)
  defines release-selectable semantic models, command loops, complete
  source-profile input trees and prefixes, files, modes, lifecycle, failure
  behavior, reviewed visuals, and conformance tests.
- [Directory, difference, and buffer editors reimplementation
  specification](directory-difference-and-buffer-editors-reimplementation-specification.md)
  defines the Dired, BDired, Edit Buffers, List Buffers, Kill Or Save Buffers, and
  Compare Directories reconstruction contracts without conflating their releases
  or UI substrates.
- [Operating Genera through the Xvfb computer-use harness](genera/genera-computer-use-harness.md)
  explains authenticated, network-isolated operation of a licensed world, exact-window
  evidence capture, and why an accepted shutdown confirmation currently ends in
  bounded forced cleanup without saving guest state.
- [Operating CADR through the Xvfb computer-use harness](mit-cadr/cadr-computer-use-harness.md)
  explains how isolated private sessions, current-versus-copy-time fingerprints, and
  execution-time verification turn computer-use observations into museum evidence.
- [MIT CADR on-line help and documentation recovery](mit-cadr/online-help-and-documentation-recovery.md)
  explains the source-integrated ZWEI, Lisp, flavor, keyboard, and application Help
  mechanisms and links the tracked public System 46 source corpus.
- [Visual assets in the MIT CADR and LM-3 software](mit-cadr/visual-assets-inventory.md)
  maps native raster pictures, graphical font atlases, paint patterns, technical
  drawings, and procedural imagery, with explicit preservation and rights boundaries.
- [Color inks and raster patterns in the MIT CADR software](mit-cadr/color-inks-and-raster-patterns.md)
  explains how sixteen indexed solid fills acquire mutable RGB values and how they
  differ from the monochrome window system's named stipples.
- [MUNCH and Munching Squares on the MIT CADR](mit-cadr/munch.md) explains how a
  classic PDP-1 display idea became an interactive Lisp Machine XOR graphics demo.
- [LEXIPHAGE, the Lisp Machine word eater](mit-cadr/lexiphage.md) explains how its
  animated jaws erase large raster-font text and distinguishes three preserved
  implementations.
- [Open Genera world loads and the VLOD format](genera/world-loads-and-vlod.md) explains
  what a `.vlod` contains, why it is closer to a cold heap snapshot than an archive,
  and what can currently be recovered from one.
- [Roadmap for running Genera applications and site services](genera/application-enablement-roadmap.md) gives the dependencies and acceptance tests for optional systems, graphical demos, and a private configured site.
- [Genera application availability in the museum](genera/application-availability.md) records what runs today, which products need loading, and which implementations are still missing.
- [Genera preservation media](genera/preservation-media-cross-check.md) verifies the
  Open Genera increments, their live system versions, the XL1200 disk and animation
  worlds, and the historical and licensed VLM lineages.
- [Recovering code and assets from a Genera world](genera/recovering-code-and-assets-from-worlds.md)
  explains what “decompiled Lisp” can honestly mean and how resident fonts differ
  from their original source files.
- [Extracting resident fonts from a Genera world](genera/extracting-resident-fonts.md)
  provides the reproducible local-only VLOD workflow and links the evidence-graded
  catalog of all 89 fonts in the inspected world.
- [Genera on-line help and documentation recovery](genera/online-help-and-documentation-recovery.md)
  explains the Document Examiner's 801-file Sage Binary corpus, three reviewed
  standalone help files, the additional runtime help layers, and the
  non-redistributing local extraction workflow.
- [MIT CADR font sources and recovery](mit-cadr/font-sources-and-recovery.md) explains
  the public source-first pipeline and catalogs the trackable BDF and PNG derivatives.
- [MIT CADR compiled QFASL font recovery](mit-cadr/compiled-qfasl-font-recovery.md)
  documents the separate non-evaluating extraction of 19 public runtime font objects
  and the evidence distinguishing them from authoring source.
- [Compiled objects, QFASL, relocation, and UNFASL](compiled-objects-qfasl-relocation-and-unfasl.md)
  inventories the CADR and Genera loader languages, explains what their inspection
  tools can recover, and separates compiled files from archives and world snapshots.
- [MIT CADR font usage audit](mit-cadr/font-usage-audit.md) identifies source-backed
  roles where the pinned source supports them and leaves evidence-bounded `TODO`s for
  every unresolved name.

## Editorial principles

The museum favors primary sources and reproducible artifact inspection. Pages should
separate verified facts from local observations, interpretation, and unanswered
questions. Licensed historical software is described but not redistributed.

See the [writing and research guide](writing-guide.md) for the OKF profile, page
conventions, and evidence rules.
