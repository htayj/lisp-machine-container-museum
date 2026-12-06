# MIT CADR and LM-3

This collection covers the MIT CADR Lisp Machine lineage represented in the museum by
the public LM-3 software and the `usim` emulator.

## Articles

- [CADR and neighboring preservation collections](../lisp-machine-preservation-web.md#cadr-and-neighboring-workstation-collections) locates intermediate source partitions and related TI, LMI, Xerox and ELIS research collections.
- [CADR and Genera interface style guide](../cadr-and-genera-interface-style-guide.md)
  provides a source- and runtime-grounded CADR visual profile, contrasts it with
  Genera without averaging the systems, and links the public System 46 font
  reproductions.
- [Software areas and applications on the MIT CADR and LM-3](software-areas-and-applications.md)
  provides a release-bounded census of interactive applications, programming tools,
  services, storage and network facilities, engineering software, and games, plus
  all 55 maintained-tree `DEFSYSTEM` names and 34 canonical demo source files.
- [How CLIM was used across the CADR and Genera software catalogs](../clim-use-across-lisp-machine-software.md)
  records the pre-CLIM TV and EINE/ZWEI boundary for every CADR topic and contrasts
  it with later Genera CLIM applications, ports, integrations, and native alternatives.
- [The MIT Lisp Machine Lisp Listener](lisp-listener.md) documents the per-window
  REPL, input editing, histories, process and package state, complete controls, and
  a fresh System 303 multiple-value observation.
- [Lisp Listeners and editable input reimplementation specification](../lisp-listeners-reimplementation-specification.md)
  gives the release-selectable System 46 and System 303 reconstruction contract,
  including ZDT/ZTOP, failures, screenshots, oracle gaps, and conformance tests.
- [Reimplementation specification coverage](../reimplementation-specification-coverage.md)
  tracks the finite D01-D60 specification worklist across CADR, LM-3, and Genera.
- [TV window-system reimplementation specification](tv-window-system-reimplementation-specification.md)
  gives a reconstruction-grade, release-selectable contract for System 46 and
  maintained System 303 raster, sheet, exposure, stream, selection, input, menu,
  frame, constraint, typeout, and environment behavior, with conformance tests.
- [System Menu and program selection](system-menu-and-select.md) compares the
  pointer menu, System-key registry, recent-window stack, screen layouts, and
  creation-versus-reuse rules in System 46 and System 303.
- [Program selection, activities, and window management reimplementation specification](../program-selection-activities-and-window-management-reimplementation-specification.md)
  gives the release-selectable System 46 and System 303 contract for System-key and
  pointer selection, dynamic menu registries, Split Screen, live layouts, errors,
  visible states, and objective conformance tests.
- [Screen Editor and Frame-Up layout design reimplementation specification](../screen-editor-and-frame-up-layout-design-reimplementation-specification.md)
  gives the System 46 and maintained System 303 live Screen Editor contract,
  including complete staged pointer and typed-input trees, snapshots, Undo, geometry, attributes,
  partial failures, screenshots, and release-discriminating tests.
- [Screen Editor and Frame-Up](../screen-editor-and-frame-up.md) traces the
  live-window Screen Editor from System 46 through System 303 and Genera, inventories
  its complete pointer command surface, and distinguishes it from Frame-Up.
- [Directory, difference, and buffer editors](../directory-difference-and-buffer-editors.md)
  inventories Dired, BDired, and Edit Buffers commands and object models, including
  a runtime-confirmed System 303 unmark defect.
- [File systems and file service](../file-systems-and-file-service.md) separates the
  generic pathname/stream interface from System 46 QFILE, System 303 Local-File and
  LMFILE stores, and the QFILE and LMFILE server families, with exact protocol audits.
- [Help, self-documentation, and Document Examiner](../help-self-documentation-and-document-examiner.md)
  documents CADR editor, System, Lisp, and flavor Help and compares them with the
  later Genera application.
- [D07 reimplementation specification](../help-self-documentation-and-document-examiner-reimplementation-specification.md)
  gives separate System 46 and System 303 dispatcher, registry, documentation,
  defect, runtime-oracle, and conformance profiles.
- [The MIT Lisp Machine Inspector](inspector.md) inventories object displays,
  history, navigation and mutation controls, and a synthetic-object runtime study.
- [Peek on the MIT Lisp Machine](peek.md) documents every registered status mode,
  keyboard control and object menu in the pinned releases, with a fresh process view.
- [Flavors, classes, CLOS, and the Flavor Examiner](../flavors-clos-and-flavor-examiner.md)
  documents the CADR Flavors and entity/class facilities, every release-bounded
  ZWEI inspection command, and their later relationship to Genera's separate tools.
- [The MIT CADR Error Handler and Window Debugger](error-handler-and-debuggers.md)
  covers error dispatch, every ordinary and graphical control, live stack-frame
  behavior, and reviewed ordinary/window debugger captures.
- [Trace, Stepper, breakpoints, and call analysis](../trace-stepper-breakpoints-and-call-analysis.md)
  inventories execution-analysis controls and source/runtime findings from System 46
  and System 303 through their Genera successors.
- [Metering and performance analysis](../metering-and-performance-analysis.md)
  distinguishes System 46 LMETER and page tracing, LM-3 event metering, and the
  later layered Genera tools, with complete source-bounded control inventories.
- [Disk labels, packs, checkout, and file-system repair](disk-labels-packs-and-file-system-repair.md)
  separates DLEDIT, partition and load-band operations, destructive checkout,
  LMFILE pack/volume management, garbage collection, salvage, and bad-pack recovery.
- [Tape systems and the Tape Utility Frame](../tape-systems-and-tape-utility-frame.md)
  establishes the System 46 absence and documents the later LMI-derived System 303
  Tape stack, four configured formats, complete user API, and every TFrame mode,
  command, option, gesture, and device/runtime boundary.
- [ZMail on the MIT CADR and LM-3](zmail.md) studies the maintained mail reader,
  composition integration, architecture, and exact base-band load boundary; its
  [command and keybinding companion](zmail-keybindings.md) inventories the complete
  audited command surface.
- [ZMail filters, universes, and Profile semantics](zmail-filter-universe-profile-semantics.md)
  specifies the public System 303 definition languages, persistence and failure
  order, historical defects, and all 69 selected user-option declarations.
- [ZMail named-command effect closure](../zmail-command-effect-closure.md) gives the
  ordered applicability, mutations, delegation, partial failures, and ownership of
  all 86 System 303 commands; [mail-file format semantics](../zmail-mail-file-format-semantics.md)
  specifies the exact public parsers, serializers, properties, and damaged-input
  behavior.
- [D08 ZMail and mail composition reimplementation specification](../zmail-and-mail-composition-reimplementation-specification.md)
  keeps System 46's composition-only implementation separate from the maintained
  System 303 reader and composer, with exact effective input trees, mail-file and
  submission ordering, partial failures, runtime blockers, and conformance tests.
- [Converse, direct messages, and notifications](../converse-direct-messages-and-notifications.md)
  traces System 46 QSend into maintained System 303 Converse, SHOUT, and NOTIFY,
  inventories their controls, and records the exact tested-band load blocker.
- [CADR direct-messaging bindings and semantics](converse-direct-messaging-bindings-and-semantics.md)
  supplies the normative System 46 and System 303 effective input trees, command
  effects, history rules, network adapters, defects, and failure order for D09.
- [D09 Converse, direct messages, and Notifications reimplementation specification](../converse-direct-messages-and-notifications-reimplementation-specification.md)
  keeps public System 46 QSend, maintained System 303 Converse, and the tested
  System 303-0 loaded-world boundary separate, with explicit peer and screenshot
  oracles.
- [SUPDUP, Telnet, and the Genera Terminal program](../network-terminal-applications.md)
  documents the CADR two-process NVT architecture, complete Network-key controls,
  SUPDUP/Telnet protocol behavior, and the later Genera redesign.
- [CADR Supdup and Telnet bindings and protocol semantics](supdup-telnet-bindings-and-protocol-semantics.md)
  supplies D10's normative System 46 and maintained System 303 profiles, complete
  effective keyboard/pointer trees, lifecycle and parser order, exact SUPDUP/Telnet
  byte/effect contracts, defects, source-injected visual boundary, and tests.
- [D10 network terminal applications reimplementation specification](../network-terminal-applications-reimplementation-specification.md)
  integrates those public CADR profiles with the separately bounded Genera Terminal
  profiles without treating the maintained tree as the tested base band.
- [Network services and site utilities](../network-services-and-site-utilities.md)
  inventories the System 46 and live System 303 Chaos contacts, Hostat/Finger,
  EFTP entry points, security-sensitive EVAL/Telnet/remote-disk services, MIT-local
  building utilities, and their later Genera counterparts.
- [Network transports and protocol architecture](../network-transports-and-protocol-architecture.md)
  compares System 46 Chaosnet, EFTP and QFILE with maintained System 303 routing,
  broadcast, Lambda 3Com Ethernet, address resolution, controller tools, and
  explicit preserved-band limits.
- [CADR microcode, microassembler, and console debugger](cadr-microcode-microassembler-and-console-debugger.md)
  reconstructs the 23-module UCODE build, two-pass assembler and output formats,
  incremental microassembly, remote-object inspection, and every release-bounded CC
  control while preserving the separate-debuggee safety boundary.
- [CADR System 303 macroinstruction and microarchitecture reimplementation specification](cadr-macroinstruction-and-microarchitecture-reimplementation-specification.md)
  specifies the compiler-visible 16-bit macroinstruction stream and the 48-bit CADR
  control-store engine, including complete primary decode, effective addresses,
  destinations, fault restart, release deltas, and differential tests.
- [CADR browser and WebAssembly implementation roadmap](cadr-browser-webassembly-implementation-roadmap.md)
  sequences the pinned `usim` port through deterministic execution, boot, display,
  complete input, private storage, release, networking, and optional translation.
- [CADR-WEB reproducible museum release evidence scaffolding](cadr-web-reproducible-museum-release-scaffolding.md)
  defines M14's closed static inventory, direct-input provenance, browser matrix,
  rights ledger, empty-production receipt-admission boundary, generated guide/report,
  and explicit nonclaim of runtime-offline behavior or CW4.
- [CADR-WEB-303 ABI1.3 boot-media controller specification](cadr-boot-media-controller-reimplementation-specification.md)
  defines the selected disk registers, CCWs, asynchronous range service, volatile
  block-1 overlay, controller/media evidence, failures, and M4 conformance gate.
- [CADR-WEB-303 ABI1.4 deterministic machine scheduler specification](cadr-deterministic-machine-scheduler-reimplementation-specification.md)
  defines guest-slot event ordering, pinned-X11 I/O-board behavior, worker lifecycle,
  CDRSTATE5 and snapshot continuation, and the M5 simultaneous-event gate.
- [CADR-WEB-303 ABI1.4 headless System 303 Listener boot oracle specification](cadr-system-303-headless-listener-boot-oracle-reimplementation-specification.md)
  defines exact artifact preflight, raw Cadet boot and form input, source-bound
  Listener A/B/C semantics, post-observer settling, CDRM6I1 samples, READY3,
  bounded failures, and the native/Wasm M6 gate.
- [CADR-WEB-303 M6-DEVID1 disk-evidence continuation policy](cadr-m6-disk-evidence-continuation-policy.md)
  records the separate retained-prefix/SHA-256-tail evidence profile, `CDRM6E1`,
  READY4 binding boundary, and explicit non-ready runtime status.
- [CADR-WEB-303 ABI1.5 monochrome display and browser renderer specification](cadr-monochrome-display-renderer-reimplementation-specification.md)
  defines the 768 by 963 raw framebuffer, `CDRDISP1` dirty transfers, BOW polarity,
  integral browser presentation, synthetic native/Wasm pixel proof, and the explicit
  outstanding real-System-303 checkpoint oracle.
- [CADR-WEB-303 keyboard input reimplementation specification](cadr-keyboard-input-reimplementation-specification.md)
  defines physical-key normalization, the complete CADR key vocabulary, deterministic
  press/release ordering, lost-keyup neutralization, and accessible browser controls.
- [CADR-WEB-303 pointer and interactive lifecycle reimplementation specification](cadr-pointer-and-interactive-lifecycle-reimplementation-specification.md)
  defines calibrated tablet coordinates, button transitions, focus-loss recovery,
  pause and resume generations, reset, and closed worker protocol records.
- [CADR-WEB-303 private disk-overlay reimplementation specification](cadr-private-disk-overlay-reimplementation-specification.md)
  defines immutable-base overlays, crash-consistent commits, atomic import and
  export, quota failure, reload recovery, and private-data boundaries.
- [CADR-WEB-303 audio and Votrax reimplementation specification](cadr-audio-and-votrax-reimplementation-specification.md)
  defines the selected beeper, speech-event, sample, worklet, and deterministic
  native-oracle profiles while preserving their remaining runtime evidence gates.
- [CADR-WEB-303 debugger reimplementation specification](cadr-debugger-reimplementation-specification.md)
  defines exact-boundary stops, breakpoints, paused read-only inspection, provenance,
  bug reports, resume behavior, and stale-owner safety.
- [CADR-WEB-303 browser hardening and accessibility reimplementation specification](cadr-browser-hardening-and-accessibility-reimplementation-specification.md)
  defines the M13 hostile-input, resource, no-network, worker-loss, persistence,
  audio, and external accessible-control contract without claiming runtime closure.
- [CADR-WEB-303 M13 conformance campaign checklist](cadr-m13-conformance-checklist.md)
  records each M13 F01--F15b evidence path and source hash, its bounded result, and
  the runtime work still required before C-M13 can close.
- [CADR-WEB-303 ABI1.1 deterministic tracing and snapshot specification](cadr-deterministic-tracing-and-snapshot-reimplementation-specification.md)
  defines the new portable-core CDRGTRC1/CDRSNAP1 observation and continuation
  contract without presenting it as a historical CADR file format.
- [CADR-WEB-303 ABI1.2 headless WebAssembly core specification](cadr-webassembly-headless-core-reimplementation-specification.md)
  defines the bare-module, dedicated-worker, streamed-artifact, fixed-memory,
  native/Wasm differential, and cross-target snapshot contract for M3.
- [CADR-WEB portable core, host ABI, trace, and snapshot boundary](cadr-web-core-architecture-decision.md)
  records the instance-owned core boundary, versioned pull-style host ABI, lifecycle,
  deterministic request protocol, and staged trace and snapshot contract.
- [Native CADR instruction-boundary oracle design](cadr-native-instruction-oracle-design.md)
  freezes the exact pre-refactor execution witness used to prove portable-core
  state and ordered-mutation parity at every outer clock-slot boundary.
- [What executes on CADR and Genera Lisp machines](../lisp-machine-instruction-execution-stack.md)
  places the CADR two-level execution stack beside Ivory hardware and the Open
  Genera VLM without confusing loader records with processor instructions.
- [CADR diagnostics, checkout, and hardware tools](cadr-diagnostics-checkout-and-hardware-tools.md)
  documents ordered machine and memory tests, destructive disk checkout, PROM and
  embedded-controller workflows, the continuity/probe test stand, and the complete
  source-bounded Chaos-board test surface.
- [Emergency Break and the cold-load stream](../emergency-break-and-cold-load-stream.md)
  explains the independent recovery console across CADR, LM-3, and Genera and
  includes a verified System 303 evaluation.
- [Emergency Break and degraded interaction paths reimplementation specification](../emergency-break-and-degraded-interaction-paths-reimplementation-specification.md)
  defines separate System 46 and System 303 entry, cold-reader, breakpoint,
  exact debugger-transition, ownership, failure, visual, and complete D04-owned
  input-tree profiles.
- [EINE, the first Lisp Machine editor](eine.md) studies the exact late-1977
  recipe-derived source corpus, definition-oriented file model, graphical
  interaction, and source-visible incomplete behavior; its
  [binding companion](eine-keybindings.md) inventories every initial keyboard,
  prefix, named-command, Help, minibuffer, EDT, and mouse entry.
- [ZWEI and Zmacs on the MIT CADR and LM-3](zwei-and-zmacs.md) documents the
  reusable editing substrate, Zmacs application, public System 46 source gap,
  maintained System 303 implementation, and verified runtime behavior; its
  [binding companion](zwei-zmacs-keybindings.md) gives release-bounded effective
  trees.
- [Uses of the Super modifier](super-modifier-uses.md) aggregates established
  System 46/System 303 Super roles by application, including numeric arguments,
  dynamic debugger choices, ZMail, Spacewar, and modifier-normalizing boundaries.
- [Uses of the Hyper modifier](hyper-modifier-uses.md) aggregates established
  Hyper roles by application, including editor aliases and arguments, C navigation,
  ZMail address units, Inspector mutation, Spacewar, and negative protocol mappings.
- [EINE, ZWEI, and Zmacs editor-family reimplementation
  specification](../eine-zwei-and-zmacs-editor-family-reimplementation-specification.md)
  defines the data, operation, complete input-tree, lifecycle, failure, visual,
  and conformance contracts for the public profiles without filling the missing
  System 46 Zmacs layer from a later release.
- [Directory, difference, and buffer editors reimplementation
  specification](../directory-difference-and-buffer-editors-reimplementation-specification.md)
  defines the public System 46 Dired and maintained System 303 Dired, BDired,
  Edit Buffers, List Buffers, and Kill Or Save Buffers profiles, including their
  complete local and incorporated inherited inputs and partial-effect order.
- [Operating CADR through the Xvfb computer-use harness](cadr-computer-use-harness.md)
  documents the sentinel-owned private-session architecture, hardened screenshot
  provenance, shared-executable verification, observed System 303 interactions, and
  the current warm-resume limitation.
- [CADR site data, login, and Site Editor](site-data-login-and-site-editor.md)
  separates System 46 hand-maintained tables, maintained System 303 site generation,
  and the later LMI/Gigamos Site Data Editor. The Bogodyne System 500.0 run
  verifies the selector, compilation and partial load for Editor 10.0.
- [Background services and operations dashboards](../background-services-and-operations-dashboards.md)
  documents CADR background-process recovery and the maintained FILE/LMFILE server
  operator surfaces without inventing a unified CADR dashboard.
- [Lisp runtime, compiler, and development environment](../lisp-runtime-compiler-and-development-environment.md)
  inventories the System 46 and System 303 runtime/compiler layers and includes a
  controlled System 303 compilation, macroexpansion, and disassembly comparison.
- [Symbolics C, FORTRAN, and Pascal environments](../symbolics-c-fortran-and-pascal-environments.md)
  documents the later integrated Genera products while bounding CADR and LM-3
  evidence to editing modes such as PL/I, TECO, and MIDAS rather than treating a
  mode name as proof that a compiler product shipped.
- [System construction, patches, worlds, bands, and distribution](../system-construction-patches-worlds-and-distribution.md)
  documents Make-System, patches, cold-load and load-band construction, release
  aggregates, and how those mechanisms differ from later Genera worlds.
- [Source comparison, Compare/Merge, and version control](../source-comparison-compare-merge-and-version-control.md)
  gives complete System 46 and System 303 SRCCOM inventories and distinguishes them
  from Genera's separately delivered versioning products.
- [Formatting, spelling, and text production utilities](../formatting-spelling-and-text-production-utilities.md)
  inventories the CADR and maintained LM-3 `FORMAT`, `FQUERY`, grinder, dribble,
  Ispell, Bolio, font, and editor text-production layers and compares them with Genera.
- [Concordia, structured documentation, and book design](../concordia-document-and-book-design.md)
  documents the later Genera authoring product while preserving the narrower public
  LM-3 bug/release-record evidence for Basic Sage and Writer Tools without claiming
  that their absent implementation runs in the museum band.
- [Mathematical and numeric facilities on CADR and Genera](../mathematical-and-numeric-facilities.md)
  gives the complete System 46/System 303 `MATH` API, rational and complex layer,
  infix grammar, algorithms, source/manual differences, and controlled runtime study.
- [Macsyma 421 on Lisp machines](../macsyma-421-symbolic-mathematics-environment.md)
  corrects the public-tree “editor mode only” boundary with contemporary port and
  LM-3 world evidence, then documents the later Symbolics product without treating
  licensed 421 media as public CADR source.
- [Joshua rule and inference environment](../joshua-rule-and-inference-environment.md)
  documents the later Symbolics product while bounding the public CADR/LM-3 evidence
  to AMORD and LMTMS records; it does not turn those earlier names into the exact
  Joshua 237 implementation.
- [Dynamic Windows and presentation-based interaction](../dynamic-windows-and-presentation-based-interaction.md)
  documents CADR TV frames, menus, choices, pointer tracking, highlighting, and
  who-line documentation as specific antecedents rather than as Dynamic Windows itself.
- [FED and the Font Editor generations](../fed-and-font-editor-generations.md)
  separates old-window FED, XFED, new-window/NFED lineage, maintained System 303
  FED, their complete controls and formats, and the later Genera Font Editor.
- [Bitmap, stipple, and raster paint editors](../bitmap-stipple-and-raster-paint-editors.md)
  reconstructs the two PAINT/NPAINT source generations, complete menus, keys,
  mouse-switch behavior, formats, implementation gaps, and present runtime boundary.
- [Images, drawing primitives, and visual-asset substrates](../images-drawing-and-visual-asset-substrates.md)
  places the public CADR BITBLT, picture, scan, font/sprite, paint-pattern, and SUDS
  evidence beside Genera's later layered image infrastructure without claiming a
  single application or unsupported lineage.
- [Hardcopy, Press, printing, and plot output](../hardcopy-press-printing-and-plot-output.md)
  documents the public Press writer and Dover paths, XGP scan encoding and queue
  records, DPLT's two-pass SUDS conversion, Versatec UNIBUS output, and the later
  LM-3 generic dispatcher and Terminal-Q capture contract.
- [MIT CADR on-line help and documentation recovery](online-help-and-documentation-recovery.md)
  explains ZWEI self-documentation, Lisp and flavor metadata, key and application
  Help handlers, the tracked 949-declaration System 46 recovery, and the
  metadata-only LM-3 cross-check.
- [Visual assets in the MIT CADR and LM-3 software](visual-assets-inventory.md)
  inventories the native picture, sprite-font, paint-pattern, SUDS drawing, and
  procedural graphics forms, with a local-only decoder for two standalone System 46
  pictures.
- [Color inks and raster patterns in the MIT CADR software](color-inks-and-raster-patterns.md)
  explains why `COLOR-INKS` is a legacy solid-fill cache rather than a fixed
  palette, shows the source-defined color maps, and distinguishes the window
  system's named gray stipples.
- [Color systems, the Genera Color Editor, and CADR color experiments](../color-systems-and-color-editor.md)
  documents the four-bit indexed color screen, sixteen mutable map entries, and
  source-grounded behavior of COLORHACK, COLXOR, and CAFE while keeping them
  distinct from the later Genera editor.
- [MUNCH and Munching Squares on the MIT CADR](munch.md) explains the classic
  PDP-1-derived XOR display algorithm, its interactive switch register, and the
  distinct System 46 and LM-3 System 303 implementations.
- [LEXIPHAGE, the Lisp Machine word eater](lexiphage.md) traces the text-eating
  animation through its compact CADR, later LM-3, and separate PDP-10 TV source
  forms, including its `43VXMS` font use and evidence-bounded attribution.
- [DOCTOR, the ELIZA-style conversational program](doctor.md) reconstructs the
  engine and complete `DOCSCR` rule architecture, controls, lineage, source-visible
  defects, and a reviewed live synthetic conversation that confirms the maintained
  `10-4` regression.
- [CADR HACKS, display, sound, and novelty programs](cadr-hacks-display-sound-and-novelty-suite.md)
  gives every active HACKS component, omitted canonical demo, and compiled support
  object its own source-grounded section, with complete controls, dependencies, and
  a reviewed live QIX capture.
- [Spacewar on the MIT Lisp Machine](spacewar-on-the-lisp-machine.md) documents the
  complete two-player controls, physics, collision and hyperspace rules, tunable
  parameters, `SHIP` sprite-font architecture, System 46-to-303 changes, and a
  reviewed live System 303 playfield capture.
- [MIT CADR font sources and recovery](font-sources-and-recovery.md) explains how the
  public source representations are decoded into the tracked BDF fonts and PNG font
  sheets, without reading a load band or VLOD.
- [MIT CADR compiled QFASL font recovery](compiled-qfasl-font-recovery.md) explains
  the separate non-evaluating recovery of 19 public serialized runtime font objects,
  including exact source cross-checks and two older compiled versions.
- [Compiled objects, QFASL, relocation, and UNFASL](../compiled-objects-qfasl-relocation-and-unfasl.md)
  documents the complete release-bounded operation tables, REL section model,
  inspection interface, runtime check, and realistic source-recovery limits.
- [MIT CADR font usage audit](font-usage-audit.md) records the evidence-backed role
  or explicit `TODO` boundary for every source-backed and compiled-only font name.

## Generated assets and local outputs

- [Curated MIT CADR runtime screenshots](../assets/mit-cadr-screenshots/) contain
  nineteen reviewed System 303 application captures—eighteen exact full
  framebuffers and one documented complete-window crop—with session provenance and
  an asset-specific fair-use review; the PNGs are excluded from any project-wide
  license.
- [MIT CADR System 46 on-line help assets](../assets/mit-cadr-online-help/)
  contain four standalone files, 89 exact source-context files, the public source
  license, and machine-readable and readable catalogs.
- Reconstructed `10LEAF` and `SCANIN CWH3` pictures intentionally remain untracked
  under `build/visual-assets/mit-cadr/` while their content rights are unresolved.
- [CADR color-map specimen](../assets/mit-cadr-color-inks/palettes.png) shows three
  idealized, source-derived mappings of the sixteen four-bit pixel indexes.
- [MIT CADR font assets](../assets/mit-cadr-fonts/) contains the source-provenance
  catalog, 150 BDF fonts, 150 font-sheet images, and a copy of the public source
  license.
- [MIT CADR compiled QFASL font assets](../assets/mit-cadr-qfasl-fonts/) contains the
  compiled-artifact catalog and 19 BDF, normalized JSON, and PNG sheet exports.
- [MIT CADR font usage catalog](font-usage-catalog.json) is the machine-readable
  companion to the per-font source audit.

## Further synthesis

- a dedicated provenance and lineage history of the LM-3 Fossil repositories and
  restoration branches, synthesizing the pinned evidence already recorded in the
  individual articles.

For current launch, build, and LOD-inspection commands, see the root
[CADR / LM-3 guide](../../README.md#cadr--lm-3).

## Reconstruction specifications by worklist item

- [D11 — Object Inspector and Presentation Inspector](../object-inspector-and-presentation-inspector-reimplementation-specification.md) — Release-specific contracts for CADR and Genera object navigation and mutation, and for the Genera presentation-handler debugger, with binding inventories and conformance oracles.
- [D12 — Error Handler and graphical debuggers](../error-handler-and-graphical-debuggers-reimplementation-specification.md) — Release-selectable contracts for debugger entry, suspended frames, evaluation, recovery, input dispatch, and graphical views on System 46, LM-3 System 303, and Genera 8.5.
- [D13 — Trace, Stepper, breakpoints, and call analysis](../trace-stepper-breakpoints-and-call-analysis-reimplementation-specification.md) — Release-specific contracts for function interposition, interpreted stepping, compiled and console breakpoints, and caller discovery, with separate stock and indexed Genera runtime oracles.
- [D14 — Peek and live system observation](../peek-and-live-system-observation-reimplementation-specification.md) — Release-specific contracts for Peek's live rows, mode and object dispatch, refresh, typeout and process controls in MIT System 46, LM-3 System 303 and Genera 8.5.
- [D15 — Metering and performance analysis](../metering-and-performance-analysis-reimplementation-specification.md) — Release-specific contracts for System 46 counter deltas and page traces, maintained System 303 event recording, and Open Genera 8.5 sampling, collection and report interaction.
- [D16 — Flavors, CLOS, and Flavor Examiner](../flavors-clos-and-flavor-examiner-reimplementation-specification.md) — Release-specific object inspection, method navigation, command routing, and history contracts for MIT System 46, LM-3 System 303, and Genera 8.5.
- [D17 — File systems, Dired-facing operations, and file service](../file-systems-dired-facing-operations-and-file-service-reimplementation-specification.md) — Release-specific contracts for directory records, store mutations, file stream lifetimes, service selection, and operator controls in System 46, maintained LM-3 and Open Genera 8.5.
- [D18 — Disk labels, packs, salvage, and file-system maintenance](../disk-labels-packs-salvage-and-file-system-maintenance-reimplementation-specification.md) (partial coverage) — Release-specific contracts for CADR disk-label editing, partition copying, LMFILE mount and recovery, and the documented Genera FSEdit and LMFS maintenance interfaces.
- [D19 — Tape systems and Tape Utility Frame](../tape-systems-and-tape-utility-frame-reimplementation-specification.md) — Release-specific contracts for LM-3 tape formats, TFrame dispatch, and Open Genera tape streams and administration, with synthetic-media tests.
- [D20 — Site data and Namespace administration](../site-data-and-namespace-administration-reimplementation-specification.md) — Release-specific contracts for CADR login and site tables, the LMI Site Data Editor, the observed Bogodyne 500.0 subset, and Genera Namespace editing and persistence.
- [D21 — Background services and operations dashboards](../background-services-and-operations-dashboards-reimplementation-specification.md) — Release-specific contracts for CADR background work and file-service control, and for four Open Genera operations programs, their workers, input tables and logs.
- [D22 — Lisp runtime, compiler, and development environment](../lisp-runtime-compiler-and-development-environment-reimplementation-specification.md) — Release-specific contracts for reading, evaluating, compiling and inspecting Lisp on System 46, maintained System 303 and Genera 8.5, with executable comparison fixtures.
- [D23 — Compiled objects, QFASL, relocation, and UNFASL](../compiled-objects-qfasl-relocation-and-unfasl-reimplementation-specification.md) (partial coverage) — Release-specific contracts for decoding CADR loader groups, fixing up LM-3 REL sections, inspecting compiled functions, and interpreting Genera L-BIN commands.
- [D24 — System construction, patches, worlds, bands, and distribution](../system-construction-patches-worlds-bands-and-distribution-reimplementation-specification.md) — Release-specific contracts for planning changes, recording patch levels, saving a bootable image, selecting distribution files, and restoring them.
- [D25 — Source comparison, Compare/Merge, and version control](../source-comparison-compare-merge-and-version-control-reimplementation-specification.md) (partial coverage) — Release-specific contracts for two-source synchronization, interactive merge decisions, ancestor-aware N-way comparison, and section-oriented file histories.
- [D26 — Formatting, spelling, and text-production utilities](../formatting-spelling-and-text-production-utilities-reimplementation-specification.md) — Release-specific contracts for formatted output, queries, grinding, transcripts, spelling correction, editor styles, and document production in System 46, maintained LM-3, and Genera 8.5.
- [D27 — Mathematical and numeric facilities](../mathematical-and-numeric-facilities-reimplementation-specification.md) — Release-specific contracts and comparison fixtures for matrix arrays, scalar arithmetic and infix reading on MIT System 46, maintained LM-3 System 303 and Open Genera 8.5.
- [D30 — FED and Font Editor generations](../fed-and-font-editor-generations-reimplementation-specification.md) (partial coverage) — Release-specific contracts for raster editing, glyph metrics, input dispatch and live font updates in three System 46 editors, maintained LM-3 FED and the Genera 8.5 Font Editor.
- [D31 — Bitmap, stipple, and raster paint editors](../bitmap-stipple-and-raster-paint-editors-reimplementation-specification.md) — Release-specific contracts for CADR screen painting and Genera raster and stipple editing, with dispatch inventories, reversible edit operations, and preserved-world comparison fixtures.
- [D33 — Color systems and Color Editor](../color-systems-and-color-editor-reimplementation-specification.md) (partial coverage) — Reconstructs Genera 421 color editing and palette transactions, CADR indexed display semantics, and the maintained LM-3 color experiments from release-specific evidence.
- [D34 — Images, drawing primitives, and visual-asset substrates](../images-drawing-primitives-and-visual-asset-substrates-reimplementation-specification.md) (partial coverage) — Release-specific contracts for CADR picture recovery and raster transfer, Genera image state, drawing, file dispatch and persistence, and the XL display boundary.
- [D35 — Hardcopy, Press, printing, and plot output](../hardcopy-press-printing-and-plot-output-reimplementation-specification.md) — Release-specific contracts for CADR Press pages, XGP scans, SUDS plots, Versatec I/O, LM-3 printer dispatch, and Genera hardcopy forms and queues.
- [D45 — Network transports and protocol architecture](../network-transports-and-protocol-architecture-reimplementation-specification.md) — Release-specific transport contracts for Chaos connections, file transport, Ethernet resolution, Genera service selection, stream adaptation and RPC, with isolated comparison fixtures.
- [D46 — Network services and site utilities](../network-services-and-site-utilities-reimplementation-specification.md) (partial coverage) — Release-specific contracts for CADR Chaos service tables and site clients, Genera server policy, user displays, transfer sessions and optional DNS operations, with offline conformance fixtures.
- [D47 — RPC, embedding, UX, and Macintosh integration](../rpc-embedding-ux-and-macintosh-integration-reimplementation-specification.md) (partial coverage) — Release-specific contracts for typed call dispatch, host program menus, console selection, keyboard mapping, and Macintosh integration in the preserved Genera materials.
- [D50 — CADR microcode, microassembler, and console debugger](cadr-microcode-microassembler-and-console-debugger-reimplementation-specification.md) — A System 303 contract for assembling control-store words, reading microload 323 and its symbols, and interpreting the CC hardware console on a local register model.
- [D51 — CADR diagnostics, checkout, and hardware tools](cadr-diagnostics-checkout-and-hardware-tools-reimplementation-specification.md) (partial coverage) — Host-side CADR service-tool contracts for machine checkout, MEMD, disk tests, PROM interchange, peripheral assemblers, continuity testing, probe controls, and isolated Chaos board models.
- [D53 — MUNCH and Munching Squares](../munch-and-munching-squares-reimplementation-specification.md) — Release-specific plotting, switch-register, keyboard and lifecycle contracts for the System 46, LM-3 System 303 and Open Genera versions of MUNCH.
- [D54 — LEXIPHAGE](../lexiphage-reimplementation-specification.md) — Release-specific drawing, input, erasure, and completion contracts for the System 46, LM-3 System 303, Open Genera 8.5, and local PDP-10 TV Lisp versions of LEXIPHAGE.
- [D55 — Spacewar](spacewar-reimplementation-specification.md) — Two release-specific contracts for the CADR game, from held keyboard controls and TV blinkers to the ordering of a simulation cycle.
- [D56 — Doctor conversational program](doctor-conversational-program-reimplementation-specification.md) — Specifies the LM-3 System 303 Doctor engine, its versioned rule script and Listener interface, with a separate System 46 reader profile and a recorded three-turn comparison.
- [D57 — CADR HACKS, display, sound, and novelty suite](cadr-hacks-display-sound-and-novelty-suite-reimplementation-specification.md) — A contract for the System 303 demo registry, effective menu tree, drawing loops, instrument input, optional components, and System 46 lineage, with a preserved QIX comparison.
