---
type: Architecture Note
title: "Comparing Lisp workstations: Medley, MIT CADR/LM-3, and Symbolics Genera"
description: A release-bounded comparison of Medley Interlisp, MIT CADR/LM-3, and Symbolics Genera across window substrates, program selection, Exec and Listener history, editors, saved memory images, and host file boundaries.
tags: [medley, interlisp, mit-cadr, lm-3, genera, comparison, window-systems, editors, preservation]
timestamp: 2026-12-13T04:55:00Z
---

# Comparing Lisp workstations: Medley, MIT CADR/LM-3, and Symbolics Genera

It is tempting to treat every Lisp machine as a variation on one archetype—a
monochrome bitmap desktop with a Lisp prompt, an Emacs-like editor, a right-click
menu, and a big saved heap image. **Inspecting the actual code and running the
preserved systems breaks that shortcut immediately.** Maintained **Medley
Interlisp** (the Xerox PARC lineage), **MIT CADR / LM-3** (the MIT AI Lab
lineage), and **Symbolics Genera** (the commercial descendant of MIT's system)
solved the same workstation problems with fundamentally different architectures.

Five structural contrasts separate them across the museum's pinned releases:

1. **Window and UI substrates:** Medley renders its own Interlisp-D `WINDOW` /
   `SCREEN` / `MENU` desktop inside a single host X11 client using per-window
   property callbacks (`WINDOWPROP`), with no CLIM frames or presentations.
   CADR/LM-3 builds Flavors-based `TV` sheets, structured momentary menus, and
   who-line documentation without a typed presentation lattice. Genera layers
   **Dynamic Windows** (typed `PRESENT`/`ACCEPT` semantics, translators, output
   histories, and incremental redisplay) above `TV`, and ships **CLIM 2** only
   as a separate, optional, non-interchangeable CLOS toolkit absent from the
   stock base world.
2. **Program selection and focus:** Medley has no global `System`- or
   `Select`-key activity registry; it routes clicks by pointer hit-testing over
   extensible background and window menus while keyboard input follows explicit
   guest **TTY process ownership**. CADR/LM-3 separates a pointer System Menu
   from a character-keyed `System` selector and a `Terminal S` recency ring.
   Genera adds a named **Activities** indirection layer unifying `Select` keys,
   `Select Activity`, and the System Menu behind policy-mediated frame reuse.
3. **Interactive evaluators and history:** Medley's `Exec (XCL)` pairs Common
   Lisp history bindings (`-`, `+`, `*`, `/`) with global legacy `IT` and a
   shared `LISPXHISTORY` event log, submitting complete parenthesized forms on
   `)` in the observed profile and keeping failed inputs out of `*` and `/`.
   CADR/LM-3 Listeners pair a pure-Lisp REPL (`//`, and in System 303 `////`,
   `//////`, `*VALUES*`) with a separate buffered rubout-handler input history.
   Genera's Dynamic Lisp Listener adds the **Command Processor** (`Command:`
   default mode), typed completion, and mouse-sensitive presentations alongside
   double-slash all-value histories (`//`, `////`, `//////`).
4. **Editing models:** Medley splits editing into two native applications—**SEdit**
   for live in-memory Lisp structure (backed by Interlisp's File Package) and
   **TEdit** for formatted documents—because code objects and prose documents are
   different entities. The MIT/Symbolics family unifies both inside one
   text-interval buffer architecture (**EINE** → **ZWEI/Zmacs** → **Genera
   Zmacs**), switching behavior through composed command tables and major/minor
   modes, even where EINE's section style or Zmacs's Lisp tools bridge back to
   live definitions.
5. **Memory images and host files:** Medley loads self-contained 512-byte
   page-mapped `.sysout` snapshots on Maiko, suspends/resumes live VM state via
   `LOGOUT`/`SAVEVM`, and bridges POSIX directories directly through dual
   `{DSK}` (versioned via `.~n~` hard links) and `{UNIX}` (literal) devices.
   CADR/LM-3 boots `LOD` partitions indexed by a physical disk label (`DLEDIT`)
   and moved from remote PDP-10 `QFILE` (System 46) to local/hierarchical
   `LOCAL-FILE` and `LMFILE` stores (System 303). Open Genera boots
   deliberately cold-saved tagged `.vlod` worlds—supporting timestamp-chained
   Incremental Disk Saves—excludes full `LMFS` from VLM builds, and relies on
   host-selected network access paths (`QFILE`, `NFILE`, `NFS`), leaving the
   museum's isolated VLM sandbox with no guest-visible host file service.

## Profiles and evidence boundaries

No single timeless "Interlisp," "CADR," or "Genera" exists. Every comparison on
this page targets the exact releases pinned in the museum and keeps five evidence
classes distinct: **sourced** (readable source at a pinned revision),
**compiled/artifact** (binary image, `.vbin`, `.dribble`, or release tarball
metadata without claiming source equivalence), **runtime** (direct execution in
the museum's isolated Xvfb harnesses, reusing documented sessions rather than
running new ones), **inference** (explicit analytical synthesis across records),
and **open** (untested paths or missing witnesses).

| System profile | Pinned source / artifact identity | Runtime harness baseline | What this profile does **not** prove |
| --- | --- | --- | --- |
| **Medley (maintained X11 `full.sysout`, with separate `lisp` and `apps` witnesses)** | Release [`medley-261130-635f9f8f_260319-9259716e`][med-release] (`medley-full-linux-x86_64-...tgz`, SHA-256 `c33741e2...`); [Medley `635f9f8f`][med-src], [Maiko `9259716e`][maiko-src], bundled [NoteCards `3596e76`][nc-src] | Primary comparison baseline is classic X11 `ldex` on `full.sysout` inside Bubblewrap + private Xvfb (`1280×960×24`, MIT-SHM absent): [runtime](runtime.md), [input](input-and-windows.md), [software](software.md), [editor workflows](editor-workflows.md), [browsing and inspection](browsing-and-inspection.md), [XCL spec](xcl-evaluation-reimplementation-specification.md), [host-file spec](host-files-reimplementation-specification.md). Separate `lisp.sysout` and `apps.sysout` boot/greet/logout and activation witnesses appear in [runtime](runtime.md#concurrent-three-profile-boot-and-logout-witness-lisp-full-apps) and [application profiles](application-profiles.md) | Does not prove runtime execution of archival Xerox Koto, Lyric, or Medley 1.x–2.0 sysouts (modeled separately from manuals/source in [historical profiles](historical-release-profiles.md)), physical D-machine microcode, SDL/multiwindow backends, or reopening private `lisp.virtualmem` files produced by these Xvfb runs |
| **MIT CADR System 46** | Public source snapshot at Git commit [`8e978d7`][cadr-s46]; late-1977 EINE separately pinned at [`b12f5b7`][eine-src] | Source and contemporary manual evidence only; **no System 46 load band booted** in the museum | Does not include missing `NZWEI; ZMACS`, nor later System 303 `MAKE-SYSTEM`, `LOCAL-FILE`, or `LMFILE` additions |
| **LM-3 System 303** | Maintained public Fossil tree at check-in [`4df393c`][lm3-303], tag `system-303` | Fresh non-resumed `usim` boots on `System 303-0` (`768×963` monochrome Xvfb) in [Listener](../mit-cadr/lisp-listener.md), [System Menu](../mit-cadr/system-menu-and-select.md), and [Zmacs](../mit-cadr/zwei-and-zmacs.md) | Maintained restoration branch—not proof that every behavior existed in an untouched 1980s MIT distribution |
| **Symbolics Genera 8.5 (Open Genera 2.0 VLM)** | Licensed `opengenera2.tar.bz2` (SHA-256 `89fb3e76...`): `Genera-8-5.vlod` (54,804,480 B, SHA-256 `a8ee5e86...`), `inc-clim-from-Genera-8-5.vlod` (30,720,000 B, SHA-256 `1aa7f16c...`), and 5,075-file `sys.sct` tree (local evidence only; no licensed source reproduced) | Isolated Bubblewrap VLM (`1200×900` Xvfb, MIT-SHM absent, RFC 868 responder, no external route or host file service) in [Listener](../genera/dynamic-lisp-listener.md), [Activities](../genera/activities-and-system-menu.md), [Zmacs](../genera/zmacs.md), and [CLIM 2](../clim-2-on-genera.md) | Unconfigured site with disabled network services; `CLIM` and `Genera-CLIM` implementation bodies are compiled-only `.vbin` artifacts in the inspected media |

Reviewed runtime screenshots referenced below remain at their approved dossiers
and catalogs ([Medley](../assets/medley-screenshots/index.md),
[CADR](../assets/mit-cadr-screenshots/index.md), and
[Genera](../assets/genera-screenshots/index.md)) under capture-specific fair-use
reviews ([rights review](../screenshot-publication-rights-review.md)) and are
linked here rather than re-embedded.

## Window systems and UI substrates

Shared vocabulary—*windows*, *panes*, *menus*, *streams*, *frames*, and even
*CLOS*—hides the sharpest architectural fault line across the three lineages. A
window system is defined by **who owns pixel drawing, how input events find
their target, and whether displayed output retains semantic links to Lisp
objects**.

| Dimension | Medley (`full.sysout` / Maiko X11) | MIT CADR System 46 & LM-3 System 303 | Symbolics Genera 8.5 (Dynamic Windows) | Symbolics Genera 8.5 (CLIM 2 increment) |
| --- | --- | --- | --- | --- |
| **Primary UI substrate** | Native Interlisp-D `WINDOW` / `SCREEN` / `MENU` / `FREEMENU` ([`sources/WINDOW`][med-window]) | `TV` window system (Flavors sheets, frames, structured `TV:MENU`) | Layered `TV` + `PRESENTATION-SUBSTRATE` + `CP` + `DYNAMIC-WINDOWS` + `DYNAMIC-WINDOW-CLIENTS` | Portable CLOS **CLIM 2** + Silica sheet layer over compiled-only `Genera-CLIM` port |
| **Host display boundary** | Single host X11 client `Medley` (`1222×822`); guest Lisp draws all windows and menus onto one guest display (`ldex`) | Single emulated monochrome framebuffer (`768×963` in System 303 `usim`) | Single VLM X11 client (`Genera on DIS-LOCAL-HOST`, `1200×900`) relayed by guest X11 byte stream | Runs inside the same Genera console/activity host via `Genera-CLIM` (separate `CLX-CLIM` is an unsupported sample port) |
| **Window-dispatch mechanism** | Per-window property callbacks via `WINDOWPROP` (`WINDOWENTRYFN`, `BUTTONEVENTFN`, `RIGHTBUTTONFN`, `DOWINDOWCOMFN`, `REPAINTFN`) | Flavors message dispatch on `TV:SHEET` / window flavors; borders, labels, and scroll margins live inside sheet geometry | Typed `PRESENT` / `ACCEPT` duality, input contexts, presentation translators, output histories, incremental redisplay | Portable CLOS protocols (`DEFINE-APPLICATION-FRAME`), output records, load-time presentation class lattice |
| **Visual hierarchy and viewport cues** | Stippled desktop, overlapping windows with title bars, popup and attached menus; bottom-up Lisp Y coordinates flipped from top-down X11 | Sparse 1-px rules, mode lines, content-sized popups with 1-px current-item outline, permanent bottom two-line who-line | Framed panes, proportional raster styles, drop-shadowed menus, ragged viewport edges signaling retained off-screen extent, who-line pointer documentation | Host-mapped sheets/panes with application + interactor panes; no mixed DW/CLIM programming model |
| **CLIM status** | **Not CLIM** (positive source check across `WINDOW`, `SEDIT-WINDOW`, `TEDIT-WINDOW`, NoteCards; [CLIM boundary](history-and-architecture.md#the-clim-boundary)) | **Pre-CLIM** (TV/ZWEI predates CLIM; [CLIM audit](../clim-use-across-lisp-machine-software.md)) | **Not CLIM** (49 concrete `DEFINE-PROGRAM-FRAMEWORK` definitions in inspected media—not 49 standalone apps or live registrations—vs. 26 `DEFINE-APPLICATION-FRAME` forms in CLIM demo/tutorial/test sources; stock `Genera-8-5.vlod` lacks `CLIM` package/feature) | **Optional CLIM 2** (`CLIM` 72.0 / `Genera-CLIM` 72.0 verified in `inc-clim-from-Genera-8-5.vlod`) |

### Medley: Lisp-owned desktop over a hardware-style device ring

On the classic X11 backend (`ldex`), Maiko deliberately avoids acting like a
modern GUI toolkit (**sourced** in [input and windows](input-and-windows.md)).
It maps X11 keysyms to virtual Xerox key numbers once at startup
([`initkbd.c`][maiko-initkbd], [`XKeymap.h`][maiko-xkeymap]), packs active-low
keyboard/utility bit snapshots into a hardware-style event ring
([`keyevent.c`][maiko-keyevent], [`xlspwin.c`][maiko-doring]), and updates
mouse cursor words on pointer motion without copying coordinates into button
events ([`xwinman.c`][maiko-xwinman]). Inside Lisp, [`LLKEY`][med-llkey] flips
X11's top-down Y axis into Interlisp's bottom-up coordinates, and
[`WINDOW.MOUSE.HANDLER`][med-window-handler] walks the guest window stack with
`WHICHW` to dispatch button transitions to `WINDOWPROP` callbacks.

Because both [`SEDIT-WINDOW`][med-sedit-win] and
[`TEDIT-WINDOW`][med-tedit-win] call `IL:CREATEW` and install `IL:WINDOWPROP`
handlers directly—and because FileBrowser, Inspector, Grapher
([browsing and inspection](browsing-and-inspection.md)), and `apps.sysout`'s
CLOS browser (`WEB:BROWSE`), Rooms, and NoteCards ([`NCTEXTCARD`][nc-text],
[`NCBROWSERCARD`][nc-browser]; [application profiles](application-profiles.md))
likewise rest on TEdit, Grapher, and native window properties—Medley's graphical
environment is positively identified from source as **native Interlisp-D**, not
CLIM and not a port of Dynamic Windows. Even in `apps.sysout`, where 1991
PCL-based CLOS (`CLOS::LOAD-CLOS`) is live at boot and `CLOS-browser` displays a
class graph (reviewed in
[`clos-browser-synthetic-class.png`](../assets/medley-screenshots/clos-browser-synthetic-class.png)),
that adds an object system and native graph browser without introducing CLIM
frames or presentations
([history and architecture](history-and-architecture.md#the-clim-boundary)).

### MIT CADR / LM-3 TV: Flavors sheets and structured menus, before presentations

CADR's **TV** window system (**sourced** in System 46 `8e978d7` and LM-3
System 303 `4df393c`; see the
[TV reimplementation specification](../mit-cadr/tv-window-system-reimplementation-specification.md)
and [interface style guide](../cadr-and-genera-interface-style-guide.md)) is
object-oriented via **Flavors**, measuring borders, labels, and scroll margins
as part of each sheet's own outside-vs-inside geometry. Already in System 46,
`TV:MENU` went beyond plain string lists: menu items carried structured values,
evaluator or function actions, fonts, and contextual who-line documentation
strings, as seen in the reviewed System 303
[System Menu capture](../assets/mit-cadr-screenshots/system-menu.png)
([catalog](../assets/mit-cadr-screenshots/index.md)).

Crucially, however, those active regions remained **local to a menu or window
implementation** ([Dynamic Windows dossier](../dynamic-windows-and-presentation-based-interaction.md#cadr-tv-is-an-antecedent-not-the-same-system)).
Ordinary Lisp output printed to a Listener did not register typed objects in a
cross-application presentation database. Treating CADR TV as "early Dynamic
Windows" erases the architectural leap Genera introduced in 1986–1987.

### Symbolics Genera: Dynamic Windows vs. optional CLIM 2

In the inspected Genera 8.5 source (`sys.sct`, System 452.22), **Dynamic
Windows** sits as a distinct stack over `TV`: `PRESENTATION-SUBSTRATE` (133
`DEFINE-PRESENTATION-TYPE` forms across core, numeric, sequence, application,
and character-style modules), `CP` (Command Processor), `DYNAMIC-WINDOWS`
(formatted output, output histories, incremental redisplay, graphics, ragged
viewport borders; [ragged-border study](../genera/ragged-window-borders.md)),
and `DYNAMIC-WINDOW-CLIENTS` (`DEFINE-PROGRAM-FRAMEWORK`, `ACCEPTING-VALUES`).
Here, displayed text or graphics retains a semantic record tying screen pixels
to a live Lisp object and presentation type: the reviewed Genera
[Accepting Values capture](../assets/genera-screenshots/accepting-values-gc-options.png)
and [System Menu capture](../assets/genera-screenshots/system-menu.png)
([catalog](../assets/genera-screenshots/index.md)) illustrate how typed,
redisplay-aware controls operate largely through raster typography and bottom
pointer documentation rather than widget chrome.

**CLIM 2 is not another spelling of Dynamic Windows.** As documented in
[CLIM 2 on Genera](../clim-2-on-genera.md) and audited across all 60 CADR/Genera
areas in the [CLIM-use audit](../clim-use-across-lisp-machine-software.md),
most native Genera applications—including the Dynamic Lisp Listener, Zmacs,
Document Examiner, Display Debugger, Peek, and the misleadingly named
**Presentation Inspector**—use Dynamic Windows, ZWEI, or TV, not CLIM. In the
stock `Genera-8-5.vlod` runtime (`d28-d29-ui-clim-20260718`, gen 3;
`media-audit-stock`, gen 2), both `(FIND-PACKAGE "CLIM")` and
`(MEMBER :CLIM *FEATURES*)` returned `NIL`. Only booting the separate
`inc-clim-from-Genera-8-5.vlod` increment (`media-audit-clim`, gens 3–4)
confirmed resident `CLIM 72.0` and `Genera-CLIM 72.0` and rendered a
researcher-defined native CLIM frame (reviewed in
[`clim-native-frame.png`](../assets/genera-screenshots/clim-native-frame.png)).
Even when both coexist in one world, the contemporary CLIM 2.0 manual states
that Dynamic Windows' runtime-computed presentation lattice and CLIM 2's
load-time CLOS presentation lattice have no mixed programming model.

## Program selection and desktop dispatch

Comparing how a user launches or switches programs exposes how differently each
environment organizes multitasking. Saying "all three have a right-click menu"
is a false equivalence: the three menus do not own the same responsibilities,
nor do they sit beside the same keyboard mechanisms.

| Mechanism | Medley (`full.sysout`) | MIT CADR System 46 / LM-3 System 303 | Symbolics Genera 8.5 (`Genera-8-5.vlod`) |
| --- | --- | --- | --- |
| **Pointer root / global menu** | Right button on **bare background** → `DOBACKGROUNDCOM` (`BackgroundMenuCommands`, extensible); witnessed live with 11 entries (`DInfo`, `FileBrowser`, `Chat`, `PS Orientation`, `Idle`, `SaveVM`, `Snap`, `Hardcopy`, `EXEC`, `PSW`, `TEdit`) | Right click (in System 46, pointer-shape-dependent: ordinary NW arrow—as in Listener—accepts single or double right click, while other pointer shapes require double right click) → **System Menu**: 8 items + 7-item `Other` (System 46); 3-column `Windows` / `This window` / `Programs` with 7 live Programs (System 303) | Right button (Shift+right over Listener in observed run) → 3-column **System Menu** with 28 live items (`Windows`, `This window`, 11 `Programs` entries including `Emergency Break`) |
| **Per-window right-button menu** | Right button on a **window** (unless overridden by `RIGHTBUTTONFN`) → `DOWINDOWCOM` (`WindowMenuCommands`: `Close`, `Snap`, `Paint`, `Clear`, `Bury`, `Redisplay`, `Hardcopy`, `Move`, `Shape`, `Shrink`); apps can split title bar vs. interior by button | Handled inside the System Menu's `This window` column (targeting the window under the pointer when invoked, not necessarily the selected window) | Handled via `This window` column of System Menu and contextual presentation/editor right-button menus (e.g., Zmacs's Editor menu) |
| **Keyboard program selector** | **None comparable to `System`/`Select` registries** in the inspected core; launch via `BackgroundMenuCommands` or Lisp expressions in an Exec (`EDITF`, `TEDIT`, etc.) | Separate **`System`-key** registry (`System <char>` selects/cycles; `Control-System <char>` creates in System 303). Live System 303 `System Help` had **5** valid selectors (`Top-L`, `E`, `I`, `L`, `P`)—fewer than the 7 System Menu Programs | **`Select`-key** registry backed by **Activities** (`Select <char>`, `Select Activity` CP command, `Select =` Select Key Selector). Live 8.5 world had **19** registered activities and **12** `Select` bindings |
| **Recency / focus model** | Keyboard follows **guest TTY process ownership** (`GIVE.TTY.PROCESS` / `TTY.PROCESS`), not pointer hover; clicking an inactive window can transfer TTY before or instead of running an app gesture | Left-click selects and raises; **`Terminal S`** rotates a NIL-padded recency array (`Terminal n S`, `Terminal 0 S` for attention, `Terminal O`, `Terminal B`), transferring typeahead to the prior window first | `find-frame-for-activity` searches current/superiors → previously selected → exposed inferiors → create; `Precreate Activities` trades startup memory for faster first selection |
| **Code presence vs. live entry** | Layered sysouts (`lisp` → `full` → `apps`), plus separate desktop activation: in the distinct `apps.sysout` profile ([application profiles](application-profiles.md)), CLOS and `CLOS Browse Class` are live at boot while `Rooms` and `NoteCards` are `fbound` at boot yet enter the background menu/desktop only after clicking `APPS-INIT`'s **ACTIVATE FEATURES** buttons | Static source calls to `ADD-TO-SYSTEM-MENU-PROGRAMS-COLUMN` or selector registration do not prove a subsystem is loaded in a given band (e.g., System 303 menu had `Mail` while `System Help` lacked `M`) | Base `sysmen.lisp` Programs column defines only `Emergency Break`; installed systems dynamically register the other 10 entries; manual tables (`Select F`) diverge from live 8.5 registries |

### Concrete runtime witnesses of the dispatch split

In Medley's `med-input-t12d` witness ([input and windows](input-and-windows.md#runtime-observations-and-reproduction))
and the reviewed
[background-menu gesture animation](../assets/medley-screenshots/background-menu-gesture.gif),
two captures make Medley's pointer-and-TTY architecture concrete:

- **Background menu vs. interactive region placement (gen 2):** Holding right on
  the bare background at `(750, 270)` opened `BackgroundMenuCommands`. Releasing
  over `PSW` did not immediately open the Process Status Window; it entered an
  interactive placement outline that required a separate left press/release to
  commit. Meanwhile, subsequent typed `defun` input went to `Exec (XCL)`, which
  still owned the guest TTY ([`GIVE.TTY.PROCESS`][med-give-tty]). The separate
  [TEdit workflow run](editor-workflows.md#capture-and-shutdown-provenance)
  independently verified that hovering the pointer over `Exec` without clicking
  did **not** transfer the guest TTY away from TEdit.
- **Region-and-button layering on one title bar (gen 3):** On a live SEdit
  window, holding the **middle** mouse button on the title bar at `(880, 408)`
  opened SEdit's own `Commands` menu, while holding the **right** button at that
  exact same coordinate invoked `DOWINDOWCOM` and opened Medley's inherited
  generic window menu (`Close`, `Snap`, …), matching [`SEDIT-WINDOW`][med-sedit-win].
  In SEdit's editing body, by contrast, the right button stays inside SEdit for
  extended selection (**sourced**).
- **Separate `apps.sysout` activation witness:** In the distinct `apps.sysout`
  profile ([application profiles](application-profiles.md)), clicking
  **ACTIVATE FEATURES → ROOMS** added `Rooms` to the background menu (reviewed in
  [`rooms-operations-menu.png`](../assets/medley-screenshots/rooms-operations-menu.png))
  and switched workspaces by hiding and repositioning native Interlisp windows
  within the same single host X11 client; clicking **NOTECARDS** brought up the
  NoteCards control icon and created/opened a synthetic Text card
  ([`notecards-synthetic-card.png`](../assets/medley-screenshots/notecards-synthetic-card.png)).

Compare that with the MIT and Symbolics witnesses:

- In LM-3 System 303 (`core-env-20260718`, gen 1;
  [System Menu dossier](../mit-cadr/system-menu-and-select.md#runtime-observation-system-303-0)),
  right-clicking inside the Listener opened the three-column
  [System Menu](../assets/mit-cadr-screenshots/system-menu.png) with seven
  `Programs` entries (including `Mail` and `Emergency Break`), whereas
  `System Help` reported only five active keyboard selectors (`Top-L`, `E`, `I`,
  `L`, `P`)—proving at runtime that the pointer menu and `System`-key selector
  are independent registries. Notably, System 303's own window/process source
  explicitly remarks that a future "program system" should replace its
  selection-time process startup—an architectural seam that Genera's Activities
  layer later formalized.
- In Genera 8.5 (`core-dossiers-20260718`, gen 1;
  [Activities dossier](../genera/activities-and-system-menu.md)), inspecting
  `CLI::*ACTIVITY-TABLE*` returned 19 activities, while the live Select table
  held 12 bindings—visibly displayed in the reviewed
  [Select Key Selector capture](../assets/genera-screenshots/select-key-selector-assignments.png)
  (showing `File Server` and `Keyboard Control` registered as activities without
  assigned Select keys)—and holding Shift+right over the Listener opened the
  28-item [Genera System Menu](../assets/genera-screenshots/system-menu.png).
  `Select I`, `Select P`, and `Select L` switched cleanly between Inspector,
  Peek, and the preserved Listener without requiring the user to locate a bare
  background region or place a window rectangle first.

## Interactive evaluators and history: Exec vs. Listeners

All three systems present interactive Lisp read–eval–print loops in windows
backed by independent processes, and all three bind familiar history symbols
(`-`, `+`, `*`). **Stopping at that surface similarity misses major differences
in submission, command dispatch, multiple-value naming, error semantics, and
history architecture.**

| Feature | Medley `Exec (XCL)` (`full.sysout`) | MIT CADR System 46 / LM-3 System 303 Listener | Symbolics Genera 8.5 Dynamic Lisp Listener |
| --- | --- | --- | --- |
| **Input & command model** | Executive profiles (`CMLEXEC` / `PROFILE`) select package and readtable per window (`XCL-USER` / `XCL` default); Interlisp Exec is a sibling profile, not another VM. Note: `CLISP` is an older Interlisp language facility, *not* Common Lisp Exec | Pure Lisp form REPL (`SI:LISP-TOP-LEVEL1`) inside `TV:LISP-LISTENER`; System 303 synchronizes window package with dynamic `*PACKAGE*` (absent in System 46) | Three layers: Listener (`SI:LISP-TOP-LEVEL1`) + **Command Processor** (4 modes; default `Command Preferred` with `Command:` prompt, `,` forces Lisp, `:` forces command; 40 live command areas) + Input Editor |
| **Form submission (observed)** | Complete parenthesized forms submit immediately on the closing `)` with no `Return` ([guided session](../tour/medley/guided-session.md), [runtime](runtime.md), `R1`–`R3`); bare atom `nil` used `Return` (`R2`) | Self-delimiting Lisp forms finish on whitespace/`Return`; System 303 also declares `End` as explicit activation | Command/Lisp fields use `Space`/`Complete` completion and `Return`/`End` termination; leading `,` is dispatch syntax, not part of the Lisp form |
| **Input editing** | Exec reader/line editing (`CMLEXEC` reader; full keymap not yet runtime-audited) | Buffered **rubout handler** (`stream.14` in System 46; full `rh.lisp` in System 303 sharing ZWEI kill/input histories and Lisp-form motion, toggleable via `TV:RH-OFF`/`ON`) | Dedicated **Input Editor** (`input-editor.lisp` + Zwei structure commands `ie-commands.lisp`), plus **presentation-sensitive mouse reuse** of displayed objects |
| **Input & primary-value variables** | Per-Exec dynamic `-`, `+`/`++`/`+++`, `*`/`**`/`***` (`R1` verified `EQ` symbol identity for `CL:-` and `CL:+`; `R4` verified per-Exec isolation across two live Execs), plus **global** legacy Interlisp `IT` (shared across Execs in `R4` and also populated by Inspector `IT←selection` in [browsing and inspection](browsing-and-inspection.md#inspector-return-a-live-selection-to-the-exec)) | Per-Listener dynamic `-`, `+`/`++`/`+++`, `*`/`**`/`***` | Per-Listener dynamic `-`, `+`/`++`/`+++`, `*`/`**`/`***` (rebound only if no enclosing command loop already bound them) |
| **All-values variables** | Common Lisp/XCL single-slash **`/`, `//`, `///`** (`R1` verified `EQ` symbol identity for `CL:/` only, alongside `CL:+` and `CL:-`; `T-roll` exercised all three slash shifts) | System 46: **`//`** only. System 303: **`//`, `////`, `//////`** plus newest-first **`*VALUES*`** | Zetalisp/Genera double-slash **`//`, `////`, `//////`** |
| **Error & zero-value semantics** | **Non-atomic (runtime-verified `R1`/`R2`/`R6`/`R7`):** failed or debugger-aborted (`^`) form shifts `+` and occupies an event (`*NOT-YET-EVALUATED*`, no `LISPXVALUES`), leaving `*` and `/` untouched; handled error takes normal commit; `(values)` → `NIL` in `/` (no print), `(values nil)` → `(NIL)` in `/` (prints `NIL`); `IL:NOBIND` suppresses `*`/`IT` shift but shifts `/`; values commit before first sink delivery | System 303 (**sourced**): pushes `NIL` onto `*VALUES*` even when evaluation aborts; runtime verified `(values 7 8)` prints `7` and `8` on separate lines ([`lisp-listener-multiple-values.png`](../assets/mit-cadr-screenshots/lisp-listener-multiple-values.png)) | Runtime verified `,(values 17 23)` prints `17` and `23` on separate lines ([`dynamic-lisp-listener-multiple-values.png`](../assets/genera-screenshots/dynamic-lisp-listener-multiple-values.png)); during evaluation of the next form, `-` holds the new form and `*` holds `17`, while `//` still holds the *prior* value list until return |
| **Secondary history structures** | Shared **`LISPXHISTORY`** event log (owner Exec ID, serial, original form, primary slot, `LISPXVALUES` property; `R4` verified allocation order persists over completion order; `R5`/`R5b` verified trim at serial 101 without wrap at `MOD` 100 and evaluation with logging disabled) + optional `CMLUNDO` undo instrumentation on a `COPY-CIRCLE` copy | Per-stream rubout-handler **input history** (`Control-Meta-Y`, `Status`) and ZWEI-shared kill history—distinct from REPL value variables | Input Editor kill/input histories **plus** Dynamic Windows **presentation history** (earlier displayed objects remain clickable operands without referencing `*`) |

### Why these history models are not interchangeable

Three subtle, verified behaviors illustrate why an emulator author or user
cannot treat an Exec and a Listener as interchangeable REPLs:

1. **Event-log provenance, shared `IT`, and undoability in Medley:** Unlike CADR
   and Genera, Medley's [`CMLEXEC`][med-cmlexec] descends from Interlisp's
   `LISPX` programmer's assistant. Before evaluating an ordinary form,
   `DO-EVENT` clones its cons graph (`COPY-CIRCLE`), records the original form
   in the shared `LISPXHISTORY` event record and in `-`/`+`, and runs `CMLUNDO`
   instrumentation on the disposable copy (**sourced**, with cons separation
   runtime-verified in `R1`, event inspection in `R2`–`R3`, multi-Exec
   interleaving in `R4`, retention/disabled logging in `R5`/`R5b`, post-commit
   sink failure in `R6`, and handled error vs. debugger `^` abort in `R7` of the
   [XCL evaluation specification](xcl-evaluation-reimplementation-specification.md)).
   In `R4`, opening two XCL Execs (A and B) proved live that per-Exec `*`, `/`,
   and `+` stayed isolated while global `IL:IT` held B's `221` in both Execs,
   and `LISPXHISTORY` kept allocation order (`7 6 5 4`) even though B completed
   event `4` after A completed event `5`. Similarly, `R5` verified first trim at
   serial `101` with no serial wrap at `MOD` `100`, qualifying the broader
   manual's mention of modulus 1000. The reviewed Medley Exec detail
   [`exec-label.png`](../assets/medley-screenshots/exec-label.png)
   ([guided session](../tour/medley/guided-session.md)) shows the numbered
   event prompts (`2>`–`5>`) and live value reuse via `(second *)`, while
   [browsing and inspection](browsing-and-inspection.md#inspector-return-a-live-selection-to-the-exec)
   shows Inspector's `IT←selection` passing a live object directly into `IL::IT`
   for `Exec (XCL)`.
2. **Double-slash vs. single-slash and update timing:** In Medley's XCL Exec,
   the all-value history uses Common Lisp's `/`, `//`, `///`, and `R3`
   confirmed that `/` shares list identity (`EQ`) with the `LISPXVALUES`
   property stored on the completed event record. In CADR and Genera, the
   Zetalisp convention uses `//`, `////`, and `//////` (because `/` was
   historically the escape character in Maclisp/Zetalisp readtables—an
   historical **inference** explaining the source-verified symbol names). In
   Genera 8.5 (`core-dossiers-20260718`), evaluating `,(list * // - + ++ +++)`
   immediately after `,(values 17 23)` returned
   `(17 NIL (LIST * // - + ++ +++) (VALUES 17 23) NIL NIL)`, confirming that `//`
   is updated only *after* evaluation completes and still held the pre-first-form
   `NIL` during the second form's execution
   ([Dynamic Lisp Listener dossier](../genera/dynamic-lisp-listener.md#multiple-values-and-history-timing)).
3. **Command Processor vs. Lisp Exec:** Genera's default Listener is not
   primarily a raw Lisp prompt—it is a typed Command Processor interactor whose
   parser accepts both named commands (with typed completion across 40 live
   command areas) and Lisp forms: in `Command Preferred` mode, alphabetic input
   first attempts command recognition and falls back to a recognized bound Lisp
   symbol's value when it is not a command, while a leading `,` explicitly
   forces Lisp-form interpretation
   ([Dynamic Lisp Listener dossier](../genera/dynamic-lisp-listener.md#command-processor-modes-and-dispatch)).
   In Medley, Exec commands and Lisp forms likewise coexist inside `CMLEXEC`
   (which distinguishes bare-name commands from parenthesized ordinary forms),
   whereas CADR's ordinary Listener has no Command Processor shell layer at all.

## Editors: residential structure vs. text-buffer modes

The deepest philosophical split between Xerox PARC and MIT/Symbolics appears in
the editor. **Interlisp built a residential, structure-oriented environment
where code lives in Lisp memory and documents live in a separate formatter;
MIT and Symbolics built a unified text-buffer-and-mode editor family that
bridges files and live Lisp.**

| Dimension | Medley **SEdit** (`lisp.sysout`) | Medley **TEdit** (`full.sysout`) | Late-1977 **EINE** (`b12f5b7`) | CADR System 46 / LM-3 System 303 **ZWEI & Zmacs** | Symbolics Genera 8.5 **Zmacs** |
| --- | --- | --- | --- | --- | --- |
| **Primary edited object** | Live in-memory Lisp definitions and expressions (`EDITF`, `EDITDEF`, `SEDIT`) | Formatted prose documents: text streams, selections, and piece objects (`TEDIT`) | Text buffers (`ART-Q` arrays of line objects) in **file style** or **section style** | Doubly-linked line **intervals** with moving buffer pointers (BPs) and multi-view windows | Same Zwei interval/BP/node hierarchy (54 base modules in `defsystem zwei`) plus Dynamic Windows presentations |
| **Relationship to source files** | Indirect, mediated by **File Package** (`FILEPKG`: `MARKASCHANGED`, `FILES?`, `MAKEFILE`, `GETDEF`/`PUTDEF`) | Direct document files (`.TEDIT`, etc.) or scratch streams (`(il:tedit nil ...)`) | Direct files, or section-scanned `DEFUN`/`DEFMACRO`/`BEGF`–`ENDF` ranges written back via `UPDATE FILE` (`ED-FILE-ID` conflict check) | Named file buffers, sections, tag tables, and (System 303) ZWEI patch commands (`Start Patch`, `Finish Patch`) | File buffers with visited-file attributes (mode, package, readtable, base, character style), locks, and SCT patch integration |
| **Code vs. prose separation** | **Separate application** from TEdit; not a major mode of a text buffer | **Separate application** from SEdit; used for Medley's own `.TEDIT` manual chapters | **Unified** inside one editor via modes and embedded raster font changes (`EDT` adds an editor top level) | **Unified** inside Zmacs via composed command tables (`STANDARD-COMTAB` ← `ZMACS-COMTAB` ← mode tables); Dired, ZMail, and ZTOP reuse ZWEI | **Unified** inside Zmacs for files/text/code; separate Dynamic Windows **Concordia** handles structured book/document design ([Concordia](../concordia-document-and-book-design.md)) |
| **Runtime-verified states in museum** | Opened live `defun` via `EDITF` ([`sedit-definition.png`](../assets/medley-screenshots/sedit-definition.png)); verified title-bar middle vs. right menus; edited live structure in place (`(+ X 73 42)`) and committed with `Done` (`Ctrl+X`), changing `(museum-edit-witness 8)` from `50` to `123` in memory with no file written ([`sedit-edit-evaluation.png`](../assets/medley-screenshots/sedit-edit-evaluation.png), [editor workflows](editor-workflows.md#sedit-change-the-live-function-and-complete-the-edit)) | Opened scratch window (`* Museum TEdit`, [`tedit-scratch-text.png`](../assets/medley-screenshots/tedit-scratch-text.png)); saved native `.tedit` file via middle-title `Put` (1,246 B with version-3 trailer `0x7aba`, [`tedit-put-completed.png`](../assets/medley-screenshots/tedit-put-completed.png)), quit, opened a new blank editor, and reloaded both lines via `Get` in the same boot ([editor workflows](editor-workflows.md#tedit-put-a-native-document-and-get-it-into-a-new-editor)) | Source-only (no live 1977 CADR boot) | System 303: `(ED T)` opened `ZMACS (LISP)` ([`zmacs-lisp-buffer.png`](../assets/mit-cadr-screenshots/zmacs-lisp-buffer.png)); `Meta-X Text Mode` / `Lisp Mode` toggled **the same buffer** ([`zmacs-text-mode.png`](../assets/mit-cadr-screenshots/zmacs-text-mode.png), [`zmacs-lisp-mode.png`](../assets/mit-cadr-screenshots/zmacs-lisp-mode.png)) | `Select E` opened `Zmacs (Fundamental) *Buffer-1*`, right-button Editor menu ([`zmacs-editor-menu.png`](../assets/genera-screenshots/zmacs-editor-menu.png)), `C-X 3` split ([`zmacs-two-window-layout.png`](../assets/genera-screenshots/zmacs-two-window-layout.png)), List Buffers ([`zmacs-list-buffers.png`](../assets/genera-screenshots/zmacs-list-buffers.png)), character-style prompt ([`zmacs-character-style-prompt.png`](../assets/genera-screenshots/zmacs-character-style-prompt.png)) |

### Why "SEdit = Zmacs Lisp Mode" and "TEdit = Zmacs Text Mode" are false equivalences

Two traps recur in informal Lisp-machine histories, and the museum's pinned
sources refute both:

1. **SEdit + File Package vs. EINE/Zmacs sections.** In Medley, editing a
   function with `(il:editf museum-editor-probe)` or
   `(il:editf museum-edit-witness)` operates directly on the live Lisp
   definition in memory—no source file need exist at all. The
   [editor workflows](editor-workflows.md#sedit-change-the-live-function-and-complete-the-edit)
   witness confirmed this end to end: inserting `73` before `42` structurally
   and pressing `Ctrl+X` (`Done`) installed `(+ X 73 42)` into memory (`50` →
   `123`), dropped the title's `*`, and returned the guest TTY to `Exec`
   without writing any file. When definitions *do* belong to files, Interlisp's
   [`FILEPKG`][med-filepkg] tracks changes (`MARKASCHANGED`), checks which files
   need rewriting (`FILES?`), and regenerates source files from memory
   (`MAKEFILE`) using typed `GETDEF`/`PUTDEF`/`EDITDEF` methods. By contrast,
   even late-1977 **EINE**'s remarkable **section style**
   ([EINE dossier](../mit-cadr/eine.md#files-and-definition-sections))—which
   loaded individual `DEFUN`s into separate buffers and wrote modified ranges
   back with `UPDATE FILE`—still represented every definition as **editable text
   lines** scanned out of a source file, not as a live S-expression tree edited
   structurally. ZWEI and Genera Zmacs kept that text-interval foundation while
   adding deep Lisp awareness (incremental compile/eval of definitions,
   argument lists, callers, flavor/method navigation, and even a narrow source
   hook in Genera's `language-modes.lisp` recognizing
   `CLIM:DEFINE-PRESENTATION-METHOD`).
2. **TEdit vs. Zmacs Text Mode vs. Concordia.** In LM-3 System 303, toggling a
   single Zmacs buffer from `ZMACS (LISP)` to `ZMACS (Text)` and back via
   `Meta-X` changes the active major-mode command table and syntax rules over
   the **same** text interval
   ([ZWEI and Zmacs dossier](../mit-cadr/zwei-and-zmacs.md)). In Medley, TEdit
   is an entirely separate document processor (`library/tedit/TEDIT`) built on
   formatted piece-table text streams rather than a mode layered on SEdit—as
   underscored by [editor workflows](editor-workflows.md#tedit-put-a-native-document-and-get-it-into-a-new-editor),
   where root `Put` wrote a 1,246-byte native file ending in TEdit's big-endian
   version-3 trailer (`0x7aba`) rather than plain text, and where `Get` in a
   fresh blank editor restored the saved lines in the same boot. Genera's
   closest architectural analogue to splitting structured document production
   away from Zmacs is not Zmacs Text Mode, but **Concordia**—a separate Dynamic
   Windows authoring framework for books and online documentation—though
   Concordia targets structured SGML-like documentation records rather than
   Interlisp's `.TEDIT` piece streams.
3. **Preservation boundary on System 46 Zmacs:** The public MIT CADR System 46
   snapshot (`8e978d7`) preserves 25 of 31 declared `NZWEI` source modules and
   a generated 348-command listing, but omits `NZWEI; ZMACS` itself. Full
   Zmacs source and runtime behavior in the MIT lineage come from maintained
   LM-3 System 303 (`4df393c`), and must not be silently projected backward
   onto System 46 ([ZWEI and Zmacs dossier](../mit-cadr/zwei-and-zmacs.md#two-public-evidence-sets)).

## Memory images and host files: sysouts, load bands, and VLOD worlds

All three environments persist Lisp state as binary virtual-memory images and
keep source/binary distributions distinct from those images—but **`.sysout`,
CADR `LOD` partitions, and Open Genera `.vlod` files are neither the same
container format nor the same shutdown/restart contract.**

### Memory images compared

| Aspect | Medley `.sysout` (Maiko `RELEASE=351`) | MIT CADR / LM-3 `LOD` load band | Open Genera 2.0 `.vlod` (Genera 8.5 VLM) |
| --- | --- | --- | --- |
| **Container & addressing** | Standalone host file; 512-byte big-endian pages (`IFPAGE` at byte 512, `key = 0x15e3`; 32-bit `FPTOVP` map; repeated destination VPs allowed, last `fp` wins; Maiko x86-64 swaps 4-byte cells) | Contiguous named partition inside a physical or emulated disk pack described by a disk label (`DLEDIT`), beside `MCR`/`LMC` microcode, `PAGE`, and `FILE` partitions | Standalone host file; 8,192-Q VLM pages storing 32-bit data and 8-bit tag blocks separately; cookie `0xA38A8988`, version 2, wired load map (raw load, fill, increment-fill, copy) |
| **Layering / incrementals** | Staged **self-contained** images (`lisp.sysout` 9.19 MB, `full.sysout` 11.51 MB, `apps.sysout` 13.57 MB, internal `starter.sysout` 9.27 MB); no parent-file chain at load | Full partition images (`MAKE-COLD`, `DISK-SAVE`); transferred across machines via Chaosnet `TRANSMIT-BAND` / `RECEIVE-BAND` | Supports **Incremental Disk Save (IDS)** chains matched strictly by generation number and two header timestamp words (e.g., `Genera-8-5.vlod` → `inc-color-...` → `inc-color-clim-...`) |
| **Save / restart semantics** | **Live VM continuation (`LOGOUT` / `SAVEVM`):** [`sources/ADIR`][med-adir] flushes VM to `lisp.virtualmem` and, on resume, continues execution right *after* `\LOGOUT0`/`\FLUSHVM` to run `AFTERLOGOUT`/`AFTERSAVEVM` hooks; `SYSOUT`/`MAKESYS` copy VM via `\COPYSYS` | **Explicit disk-save:** `DISK-SAVE` confirms overwrite, updates partition comment, logs out, resets network state, runs save initializations, and writes the target `LOD` band | **Deliberately cold-bootable:** `disk-save.lisp` stops normal activity, excludes temporary/page-table areas, marks the world cold, invokes the VLM save-world coprocessor op, and cold-boots on restart |
| **Distribution vs. image boundary** | Release `.tgz` ships sysouts alongside `.dribble` logs, 786 compiled `.lcom`/`.dfasl` files, 783 paired source candidates, 310 display fonts, and bundled `notecards/` ([release inventory](release-inventory.md)) | `QLD` (System 46) or `DEFSYSTEM`/`MAKE-SYSTEM` + ordered patch directories (System 303) build systems separately from `DISK-SAVE` ([system construction](../system-construction-patches-worlds-and-distribution.md)) | `Genera-8-5.vlod` is separate from the 5,075-file `sys.sct` host tree (1,794 `.lisp`, 1,453 `.vbin`, 801 `.sab`) and from SCT patch/distribution plans ([VLOD dossier](../genera/world-loads-and-vlod.md)) |
| **Observed host-stop vs. guest-save boundary** | Witnessed across all three packaged profiles (`lisp`, `full`, `apps` in [runtime](runtime.md#concurrent-three-profile-boot-and-logout-witness-lisp-full-apps), plus `medley-logout` vs. `medley-host-stop`): `(IL:LOGOUT)` exited wrapper `0` and wrote measured private `lisp.virtualmem` files (`9,251,328` / `11,548,672` / `13,797,376` B), while host `SIGTERM` left no private sysout (`forced_stop=true`, `state_may_be_incomplete=true`). None of those Xvfb harness runs reopened the resulting private `lisp.virtualmem` (`guest_save_verified=null`, `guest_persistence_verified=false`) | Witnessed (`core-env-20260718`): `usim` stopped cleanly (`forced_stop=false`, base disk SHA-256 unchanged); no `DISK-SAVE` invoked | Witnessed across Genera sessions: current public VLM accepts `yes` at shutdown, breaks X, then stalls at the Cold Load channel mutex until bounded `SIGKILL` (`orderly_vlm_host_shutdown=false`); neither confirmation nor forced cleanup invokes `Save World` |

That contrast between **Medley's live-continuation `LOGOUT`** and **Genera's
cold-booted `VLOD`** is especially easy to blur under the generic phrase "Lisp
VM snapshot." In Medley's [`LOGOUT`][med-adir] (`sources/ADIR`, lines
1096–1117), resuming `lisp.virtualmem` returns directly into the running Lisp
frame after `\LOGOUT0` to re-establish keyboard, devices, open files, and
processes (separately from the `medley-logout` and three-profile computer-use
harness runs, the [launcher guide](../../containers/medley/README.md#verification-and-experimental-evidence)
documents a `--resume` verification over `lisp.virtualmem` on a fresh Xvfb that
evaluated a new expression using a Lisp value set before `(IL:LOGOUT)`). In Open
Genera, a `.vlod` is not an arbitrary live process suspend: Genera deliberately brings the world to a cold state
before saving, discards Unix session swap, and executes its cold-start path
when the VLM boots the file ([VLOD dossier](../genera/world-loads-and-vlod.md#snapshot-like-but-deliberately-cold)).
CADR's `LOD` band sits in yet a third physical model, living inside a
disk-label partition table whose `DLEDIT` descriptors can be edited without
moving a single payload block
([disk labels and repair](../mit-cadr/disk-labels-packs-and-file-system-repair.md)).

### Files and host-filesystem integration

The three lineages also diverge sharply in how Lisp pathnames reach durable
files—especially inside the museum's isolated Linux containers:

- **Medley on Maiko (`{DSK}` vs. `{UNIX}`):** Medley mediates directly to the
  host POSIX filesystem through Maiko C SUBRs ([`dsk.c`][maiko-dsk],
  [`ufs.c`][maiko-ufs]) and Lisp FDEVs (`DSK`, `UFS`, `UFSCALLC`). As specified
  and tested against both an unmodified Maiko C oracle and live `full.sysout`
  guest runs (`O-GUEST` and `O-GUEST-2`) in the
  [host-files specification](host-files-reimplementation-specification.md),
  `{UNIX}` and `{DSK}` can point at the **same** POSIX directory with different
  contracts: `{UNIX}` performs case-sensitive literal lookups without numeric
  version selection, whereas `{DSK}` maps Interlisp `;n` versions onto POSIX
  `.~n~` filenames, resolves parent/stem names ASCII case-insensitively, keeps
  an actual path (`A`) distinct from a virtual display candidate (`V`) for bare
  host files, and maintains a bare hard-link alias to the highest version via
  non-atomic pre-open and post-open repair steps. The follow-up guest witness
  (`O-GUEST-2`) also verified the guest recognition matrix, `{DSK}` `~>` vs.
  `{UNIX}` `.>` defaulting, binary vs. text stream round trips across the
  512-byte page boundary (binary preserves CR/LF/CRLF/NUL verbatim; text maps
  guest CR → host LF on output and host LF → guest CR on input without
  collapsing CRLF), and the case-switch distinction: global assignment
  `(SETF (SYMBOL-VALUE 'IL:*DSK-UPPER-CASE-FILE-NAMES*) T)` uppercases returned
  `{DSK}` spellings (leaving POSIX filenames unchanged), whereas dynamic
  `PROGV` binding does not—closing the binding-vs-assignment question while
  leaving the underlying compiled variable-access mechanism unproved.
- **MIT CADR System 46 vs. LM-3 System 303:** MIT's file layer evolved across
  three distinct models ([file systems dossier](../file-systems-and-file-service.md)).
  System 46 had no self-hosting CADR file system in the inspected snapshot:
  `QFILE` spoke over Chaosnet (`FILE` contact, 10 common commands + ITS `HSNAME`)
  to a PDP-10 MIDAS `FILE` job. System 303 introduced a generic six-component
  pathname and stream substrate (`FILE-SYSTEM`) able to address three stores:
  the older local-disk `LOCAL-FILE` (short name `LFS`), the newer hierarchical
  `LFS`/`LMFILE` (packs, volumes, `#n`/`>`/`<`/`!` versions, versioned
  directories, soft-delete + expunge, GC and salvage), and remote `QFILE` /
  `LMFILE-REMOTE` over Chaosnet.
- **Symbolics Genera 8.5 (Open Genera VLM):** Genera generalizes host file
  access through `active-pathname-mixin` (15 delegated operations) selecting a
  per-host **access path** (`QFILE`, `NFILE`, `NFS`, or native `LMFS`).
  Crucially for preservation, the inspected Genera 8.5 release declaration
  explicitly **excludes full `LMFS` from VLM builds**
  ([file systems dossier](../file-systems-and-file-service.md)). Unlike Medley
  on Maiko—which speaks directly to its sandbox's writable `/state` directory
  via `{DSK}` and `{UNIX}` without any network daemon—Open Genera expects a
  configured network file server (such as NFS or NFILE). In the museum's
  deliberately isolated Bubblewrap VLM sandbox (no external route and no
  guest-visible host file service), Genera therefore boots with no configured
  site or host filesystem access, whereas Medley's `host-io-oracle` session
  performed live guest `{DSK}`/`{UNIX}` byte round trips inside its private
  sandbox directory.

## Practical implications for preservation and emulation

1. **Do not build a single "Lisp machine" abstraction layer across lineages.**
   A reusable preservation front end or reimplementation must keep Medley's
   `WINDOWPROP` + guest-TTY + `LISPXHISTORY` + `FPTOVP` model separate from
   CADR's `TV` + rubout-handler + disk-label model and Genera's `PRESENT`/`ACCEPT`
   + Activities + Command Processor + IDS `.vlod` model.
2. **Never infer runtime state from source or release presence.** A module in
   Medley's tarball is not necessarily loaded in `full.sysout` or activated by
   `APPS-INIT`; a System Menu item in System 303 does not imply a matching
   `System` key; and `CLIM` `.vbin` files in Genera's `sys.sct` do not mean
   `CLIM` is resident in `Genera-8-5.vlod`.
3. **Keep host process lifecycle separate from guest persistence.** Across all
   three harnesses, stopping an emulator from the host (`SIGTERM` / `SIGKILL`)
   never substitutes for in-guest `(IL:LOGOUT)`, `DISK-SAVE`, or `Save World`.
   Conversely, observing written bytes in `lisp.virtualmem` or an altered world
   file is artifact evidence of disk mutation, not standalone proof of a clean
   semantic restart unless verified by an independent resume test.

## Open questions and nonclaims

This cross-system comparison deliberately leaves several boundaries open rather
than filling them by analogy:

- **Medley editor, persistence, and `apps.sysout` closure:** Live `full.sysout`
  runs now witness SEdit in-place edit and `Done` commit to memory and TEdit
  same-boot `Put`/`Quit`/`Get` ([editor workflows](editor-workflows.md)), and
  live `apps.sysout` runs witness `CLOS-browser`, Rooms activation/switching,
  and NoteCards activation/checkpointing ([application profiles](application-profiles.md)).
  What remains open: SEdit source-file write-back via `FILEPKG`/`MAKEFILE` and
  `Ctrl+C` compilation, TEdit cold-start reopen and rich-text formatting/styles,
  reopening the private `lisp.virtualmem` files written by the three-profile
  Xvfb logout runs ([runtime](runtime.md)), NoteCards fresh-process card
  redisplay and link/other-card workflows, and Rooms suite persistence.
- **Medley XCL Exec and host-file narrow gaps:** `R4`–`R7` in the
  [XCL evaluation specification](xcl-evaluation-reimplementation-specification.md#follow-up-runtime-comparisons)
  closed multi-Exec `*`/`/`/`+` isolation vs. global `IT`, allocation-vs-completion
  ordering, retention trim/reuse, disabled logging, post-commit sink failure,
  and handled error vs. debugger `^` abort; arbitrary scheduler interleavings,
  resuming debugger restarts, and machine-limit serial arithmetic remain open.
  In the [host-files specification](host-files-reimplementation-specification.md#known-unknowns-and-remaining-runtime-probes),
  `O-GUEST-2` closed global assignment vs. `PROGV` for
  `IL:*DSK-UPPER-CASE-FILE-NAMES*` (without proving the compiled variable-access
  mechanism) and binary vs. text CR/LF stream round trips; write-capable native
  open failure inside the shipped guest (`TODO-RUNTIME-GUEST-FAILURE`),
  real-filesystem equal-mtime cache frequency, `READ-LINE`/nondefault EOLs,
  random seeks, `BOTH`, and nonzero-date close remain open.
- **Medley application binding inventories and alternate runtime profiles:** No
  Medley application yet has an exhaustive runtime-checked input-binding tree
  matching the CADR/Genera Zmacs companions. Period Xerox/Venue releases (Koto,
  Lyric, Medley 1.x, Medley 2.0/2.01) are modeled separately from primary
  manuals and source in [historical release profiles](historical-release-profiles.md),
  but archival Xerox sysouts and Maiko's SDL/multiwindow backends remain
  outside the museum's live runtime baseline.
- **CADR System 46 runtime and missing `ZMACS`:** No System 46 load band has
  been booted in the museum, and `NZWEI; ZMACS` is absent from the public
  System 46 snapshot; all live MIT comparisons here rest on maintained LM-3
  System 303.
- **Genera compiled-only CLIM internals and configured file service:** The
  inspected Open Genera 2.0 media provides `CLIM` and `Genera-CLIM`
  implementation modules only as compiled `.vbin` files, and the museum's stock
  VLM harness intentionally runs without a configured site or host NFS/NFILE
  server.

## Sources and related pages

Last verified: 2026-12-13.

### Primary sources and pinned repositories

- Interlisp Project,
  [Medley release `medley-261130-635f9f8f_260319-9259716e`][med-release],
  [Medley source `635f9f8f`][med-src] (specifically [`sources/WINDOW`][med-window],
  [`sources/PROC`][med-proc], [`sources/CMLEXEC`][med-cmlexec],
  [`sources/SEDIT-WINDOW`][med-sedit-win],
  [`library/tedit/TEDIT-WINDOW`][med-tedit-win], [`sources/FILEPKG`][med-filepkg],
  and [`sources/ADIR`][med-adir]),
  [Maiko source `9259716e`][maiko-src] (specifically [`src/initkbd.c`][maiko-initkbd],
  [`inc/XKeymap.h`][maiko-xkeymap], [`src/xwinman.c`][maiko-xwinman],
  [`src/keyevent.c`][maiko-keyevent], [`src/xlspwin.c`][maiko-doring],
  [`src/dsk.c`][maiko-dsk], and [`src/ufs.c`][maiko-ufs]), and bundled
  [NoteCards `3596e76`][nc-src].
- Warren Teitelman and Larry Masinter,
  [*The Interlisp Programming Environment*](https://interlisp.org/history/bibliography/7t3av4pm/),
  1981; Xerox, [*Interlisp-D Reference Manual*, vol. III](https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/198510_Koto/3101274_Interlisp-D_Vol_3_Input_Output_Oct85.pdf)
  (Koto, October 1985); Venue, [*An Introduction to Medley Release 2.0*](https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/199202_Medley_2.0/An_Introduction_to_Medley_Release_2.0_Feb92.pdf)
  (February 1992).
- MIT CADR System 46 public source snapshot at Git commit [`8e978d7`][cadr-s46];
  late-1977 EINE archive at Git commit [`b12f5b7`][eine-src]; maintained LM-3
  System 303 Fossil repository at check-in [`4df393c`][lm3-303].
- Scott McKay, William York, and Michael McMahon, Dynamic Windows design
  literature and Symbolics Genera 8 manuals ([*Genera User's Guide*](https://bitsavers.org/pdf/symbolics/software/genera_8/Genera_User_s_Guide.pdf),
  [*Programming the User Interface*](https://bitsavers.org/pdf/symbolics/software/genera_8/Programming_the_User_Interface.pdf),
  [*Editing and Mail*](https://bitsavers.org/pdf/symbolics/software/genera_8/Editing_and_Mail.pdf),
  [*Open Genera User's Guide*](https://bitsavers.org/pdf/symbolics/software/genera_8/Open_Genera_User_s_Guide.pdf));
  public VLM [`world_tools.c` at `55b2a3b`](https://github.com/LdBeth/osx-vlm/blob/55b2a3b1cf884f827d85829713587657c435cb29/src/world_tools.c);
  local licensed Open Genera 2.0 / Genera 8.5 media evidence documented only in
  original museum prose.

### Museum dossiers, specifications, and reviewed screenshot catalogs

- **Medley:** [History and architecture](history-and-architecture.md),
  [historical release profiles](historical-release-profiles.md),
  [software guide](software.md), [application profiles](application-profiles.md),
  [editor workflows](editor-workflows.md),
  [browsing and inspection](browsing-and-inspection.md),
  [help workflow](help-workflow.md), [input and windows](input-and-windows.md),
  [runtime evidence](runtime.md), [release inventory](release-inventory.md),
  [sysout specification](sysout-reimplementation-specification.md),
  [host-files specification](host-files-reimplementation-specification.md),
  [XCL evaluation specification](xcl-evaluation-reimplementation-specification.md),
  [coverage register](coverage.md), [guided session](../tour/medley/guided-session.md),
  and [Medley screenshot catalog](../assets/medley-screenshots/index.md).
- **MIT CADR / LM-3:** [Lisp Listener](../mit-cadr/lisp-listener.md),
  [System Menu and program selection](../mit-cadr/system-menu-and-select.md),
  [EINE](../mit-cadr/eine.md), [ZWEI and Zmacs](../mit-cadr/zwei-and-zmacs.md),
  [disk labels and repair](../mit-cadr/disk-labels-packs-and-file-system-repair.md),
  [TV specification](../mit-cadr/tv-window-system-reimplementation-specification.md),
  and [CADR screenshot catalog](../assets/mit-cadr-screenshots/index.md).
- **Symbolics Genera and cross-system studies:**
  [Dynamic Windows](../dynamic-windows-and-presentation-based-interaction.md),
  [CLIM 2 on Genera](../clim-2-on-genera.md),
  [CLIM-use audit](../clim-use-across-lisp-machine-software.md),
  [CADR and Genera interface style guide](../cadr-and-genera-interface-style-guide.md),
  [Activities and System Menu](../genera/activities-and-system-menu.md),
  [Dynamic Lisp Listener](../genera/dynamic-lisp-listener.md),
  [Genera Zmacs](../genera/zmacs.md),
  [World loads and VLOD](../genera/world-loads-and-vlod.md),
  [Genera preservation media cross-check](../genera/preservation-media-cross-check.md),
  [System construction, patches, worlds, and distributions](../system-construction-patches-worlds-and-distribution.md),
  [File systems and file service](../file-systems-and-file-service.md),
  [Screenshot publication rights review](../screenshot-publication-rights-review.md),
  and [Genera screenshot catalog](../assets/genera-screenshots/index.md).

[med-release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[med-src]: https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57
[maiko-src]: https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40
[nc-src]: https://github.com/Interlisp/notecards/tree/3596e769bc9f8682f865d2bdec99fbd1cb5438b3
[cadr-s46]: https://github.com/mietek/mit-cadr-system-software/tree/8e978d7d1704096a63edd4386a3b8326a2e584af
[eine-src]: https://github.com/MITDDC/eine-1975-1981/tree/b12f5b7c9a8817886ed85c72fa48bccaf5296be5
[lm3-303]: https://tumbleweed.nu/r/lm-3/info/4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91
[med-window]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW
[med-window-handler]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L510-L750
[med-proc]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PROC
[med-give-tty]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PROC#L907-L925
[med-llkey]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LLKEY
[med-cmlexec]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L226-L403
[med-sedit-win]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-WINDOW#L136-L320
[med-tedit-win]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-WINDOW#L424-L509
[med-filepkg]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FILEPKG#L438-L470
[med-adir]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/ADIR#L1096-L1199
[nc-text]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCTEXTCARD
[nc-browser]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCBROWSERCARD
[maiko-initkbd]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/initkbd.c#L308-L502
[maiko-xkeymap]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/XKeymap.h#L62-L255
[maiko-xwinman]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xwinman.c#L181-L258
[maiko-keyevent]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/keyevent.c#L278-L301
[maiko-doring]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xlspwin.c#L367-L423
[maiko-dsk]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/dsk.c#L220-L523
[maiko-ufs]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/ufs.c#L449-L1196
