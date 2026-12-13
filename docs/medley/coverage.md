---
type: Coverage Index
title: Medley coverage and evidence register
description: Current evidence baseline and prioritized continuation plan for bringing the Medley collection to the museum's CADR and Genera standards.
tags: [medley, interlisp, maiko, coverage, specification, preservation]
timestamp: 2026-12-12T23:30:00-05:00
---

# Medley coverage and evidence register

Medley now has an isolated runtime and save/resume workflow, a full baseline of
artifact and architecture pages, four bounded reimplementation specifications,
three reviewed fair-use screenshots, and site navigation parity—but it remains
below CADR and Genera standards in application depth, effective input-binding
inventories, multi-profile coverage, cross-system comparison, and guided
application tours.

Current claims target one pinned profile: Linux x86-64 release
[`medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e)
(Medley `635f9f8f`, Maiko `9259716e`), whose archive digest is verified by
[`containers/medley/fetch.py`](../../containers/medley/fetch.py); the separate
bundled NoteCards revision (`3596e76`) is traced independently in the
[release inventory](release-inventory.md). Medley stays separate from the
CADR/Genera
[D01–D60 specification register](../reimplementation-specification-coverage.md)
and [application dossier matrix](../software-application-dossiers.md).

## Current evidence baseline

| Area | Current deliverables and verified scope |
| --- | --- |
| Execution and persistence | [Launcher and desktop guide](../../containers/medley/README.md) ([`run.py`](../../containers/medley/run.py), [`desktop.py`](../../containers/medley/desktop.py)) and [Xvfb harness](../../scripts/medley-computer-use.py): Bubblewrap/Xephyr/Xvfb isolation, `(IL:LOGOUT)` save and `--resume` value evaluation, and contrasting host-SIGTERM stop behavior ([runtime evidence](runtime.md)). |
| Architecture and artifacts | [History and architecture](history-and-architecture.md) (positive non-CLIM identification), [release inventory](release-inventory.md) ([`catalog-medley.py`](../../scripts/catalog-medley.py)), [display fonts](display-fonts.md) ([`inspect-medley-font.py`](../../scripts/inspect-medley-font.py)), and [online help](online-help.md) ([`inspect-medley-help.py`](../../scripts/inspect-medley-help.py)). |
| Software and interaction | [Software guide](software.md) (`lisp`/`full`/`apps` staging, live SEdit/TEdit launch probes, NoteCards/LOOPS/LFG boundaries) and [input and windows](input-and-windows.md) (X11→Maiko→Lisp dispatch, [`inspect-medley-input.py`](../../scripts/inspect-medley-input.py), live background-menu, PSW placement, and SEdit title-bar menu probes). |
| Bounded specifications | [Sysout](sysout-reimplementation-specification.md) ([`inspect-medley-sysout.py`](../../scripts/inspect-medley-sysout.py)), [host files](host-files-reimplementation-specification.md) (Maiko C oracle + live guest round trips), [virtual machine](virtual-machine-reimplementation-specification.md) (70-opcode Maiko C oracle), and [XCL evaluation](xcl-evaluation-reimplementation-specification.md) (live Exec history/event probes). |
| Tour, visuals, and site | [Collection index](index.md), [guided session](../tour/medley/guided-session.md), three reviewed fair-use crops (`exec-label.png`, `sedit-definition.png`, `tedit-scratch-text.png`) in the [screenshot catalog](../assets/medley-screenshots/index.md) and [rights review](../screenshot-publication-rights-review.md), site navigation and breadcrumbs in [`build-docs-site.py`](../../scripts/build-docs-site.py), and System Menu/command routing in [`site/template.html`](../../site/template.html) and [`site/site.js`](../../site/site.js). |

## Crucial gaps against CADR and Genera standards

Measured against the [writing guide](../writing-guide.md),
[dossier bar](../software-application-dossiers.md), and
[specification bar](../reimplementation-specification-coverage.md):

1. **Application input-binding inventories:** [Input and windows](input-and-windows.md)
   is a subsystem dossier, not an effective binding tree. No interactive Medley
   application (`Exec`, SEdit, TEdit, FileBrowser, Inspector, NoteCards) yet has
   a live-verified inventory of direct/modified keys, prefix trees, mode/pane
   overrides, numeric arguments/repeats, pointer chords, menu accelerators,
   precedence/fallthrough, Help exposure, and unbound behavior.
2. **Open runtime obligations and editor depth:** SEdit edit/commit, TEdit
   save/reopen, live HelpSys/DInfo lookup, `apps.sysout` activation (Rooms,
   NoteCards, CLOS), and the named `TODO-RUNTIME-*` probes across the four
   specifications remain open.
3. **Selectable profiles:** Coverage centers on one maintained X11 `full.sysout`
   profile. `lisp.sysout` and `apps.sysout` runtime profiles, SDL/multiwindow
   and alternate X-keymap configurations, external `LOOPS`, and period Xerox
   Interlisp-D profiles (Koto, Lyric, Medley 2.0) are not modeled separately.
4. **Cross-system comparison:** Unlike CADR and Genera—paired in the
   [interface style guide](../cadr-and-genera-interface-style-guide.md) and
   [CLIM-use audit](../clim-use-across-lisp-machine-software.md)—Medley lacks
   comparative studies contrasting Interlisp-D windows, structure editing,
   Exec/history, and sysouts against CADR TV and Genera Dynamic Windows/CLIM.
5. **Guided application coverage:** The [Medley tour](../tour/medley/index.md)
   covers one Exec exercise, whereas [CADR](../tour/mit-cadr/index.md) and
   [Genera](../tour/genera/index.md) each pair a multi-application linear story
   with an orientation page, an application atlas, and reviewed gesture
   animations ([tour index](../tour/index.md)).

## Prioritized continuation plan

| Stage | Priority work | Measurable exit criteria |
| --- | --- | --- |
| 1. Runtime closure | Run isolated probes for open `TODO-RUNTIME-*` items in [sysout](sysout-reimplementation-specification.md), [host files](host-files-reimplementation-specification.md), [virtual machine](virtual-machine-reimplementation-specification.md), and [XCL evaluation](xcl-evaluation-reimplementation-specification.md); test SEdit edit/commit, TEdit save/reopen, live HelpSys/DInfo ([online help](online-help.md)), and `apps.sysout` Rooms/NoteCards ([software](software.md)). | Each TODO is replaced in its owning page and [runtime evidence](runtime.md) with portable provenance (session, generation, inputs, hashes, shutdown status) or narrowed to an explicit blocker; base sysouts remain unchanged. |
| 2. Application dossiers and binding inventories | Define a finite Medley application list (`Exec`, SEdit, TEdit, FileBrowser, Inspector, Grapher, MasterScope, Rooms, NoteCards; plus bounded DEdit, Sketch, Lafite, LOOPS) with positive UI-substrate identification and full effective input-binding inventories for interactive specs. | Each prioritized application has a source- and runtime-backed dossier; every interactive spec includes (or incorporates from a normative companion) an explicit key/pointer/menu tree checked by an automated live conformance probe. |
| 3. Selectable profiles | Separate `lisp.sysout`, `full.sysout`, and `apps.sysout` runtime profiles; document X11 vs SDL, multiwindow, and alternate X-keymap behavior, external `LOOPS`, and period Xerox Interlisp-D profiles (Koto, Lyric, Medley 2.0) where primary sources support them. | Pages declare profile-conditional behavior wherever images, backends, or releases diverge, without averaging maintained Medley and historical Xerox behavior. |
| 4. Cross-system comparison | Author comparative museum pages contrasting Medley's native window/menu dispatch, structure vs text editing (SEdit/TEdit vs EINE/ZWEI/Zmacs), Exec/history, and image/file boundaries against CADR TV and Genera Dynamic Windows/CLIM. | Comparison pages are linked from [the main index](../index.md) and [the Medley index](index.md), with every claim grounded in pinned source or runtime evidence from each system. |
| 5. Guided application tour, visuals, and harness | Expand [`docs/tour/medley/`](../tour/medley/index.md) to CADR/Genera shape: multi-stop story (`Exec` → SEdit → TEdit → FileBrowser/Inspector/Grapher → save/resume), `orientation.md`, `applications.md` atlas (runnable and blocked tools), reviewed stills/gesture animations, and harness `doctor`/wait helpers as needed. | Every tour stop links to its evidence dossier; every published still or animation has a [catalog row](../assets/medley-screenshots/index.md) and four-factor [rights review](../screenshot-publication-rights-review.md); [`tests/test_docs_site.py`](../../tests/test_docs_site.py) passes on all new routes. |

## Explicit boundaries

Out of scope unless separately cleared: physical Xerox D-machine hardware or
microcode emulation, redistribution or reverse engineering of the separately
licensed Grammar Writer's Workbench (`lfg.sysout`), and committing unreviewed
raw captures, extracted font glyphs, or help payloads.

Last verified: 2026-12-12.
