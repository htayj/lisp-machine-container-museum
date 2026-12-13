---
type: Rights Review
title: Publishing runtime screenshots for museum documentation
description: Capture-specific U.S. copyright review and publication policy for Lisp-machine and Medley runtime screenshots used as historical evidence.
tags: [screenshots, copyright, fair-use, preservation, cadr, genera, medley]
timestamp: 2026-12-13T08:00:00Z
---

# Publishing runtime screenshots for museum documentation

The individually reviewed runtime screenshots on this page may be published in
this museum as evidence beside criticism, scholarship, and historical analysis.
The basis is a documented application of U.S. fair use,
not a claim that every screenshot is public domain, licensed by the vendor, or
automatically lawful in every context and jurisdiction.

This conclusion covers a small, purposeful set of actual runtime captures. It
does not cover raw session dumps, decorative galleries, extracted assets,
substantial documentation payloads, or arbitrary third-party material that a
system happens to display.

## Capture-specific conclusion

### Medley Exec: define, call, and reuse a value

The single [Exec transcript crop](assets/medley-screenshots/exec-label.png) is
approved for [A first session in Medley Interlisp](tour/medley/guided-session.md)
under U.S. fair use (17 U.S.C. § 107):

1. **Purpose and character.** The excerpt appears beside the beginner exercise
   and companion source analysis to show, directly from the live `Exec (XCL)`
   transcript, how Medley retains a structured Lisp value across evaluations. It
   serves as instructional evidence, not a decorative desktop view.
2. **Nature.** Although the distributed software includes expressive bitmap
   lettering and interface design, the cropped area is chiefly functional:
   numbered prompts, three museum-authored forms, and their computed results.
3. **Amount.** One unscaled 325 × 98 pixel excerpt keeps only the three
   input/result pairs in order and enough prompt context (`2>`–`5>`) to
   distinguish entries. It omits the Medley logo, startup paths, build notices,
   desktop, and other windows, and contains no private data, Help, manual prose,
   installed source, or third-party artwork.
4. **Market effect.** A small static transcript excerpt cannot function as an
   interactive Exec or substitute for the Medley release, manuals, or reusable
   fonts.

**Licenses, attribution, and limits.** The pinned
[Medley license](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/LICENSE)
identifies Interlisp.org and earlier contributors and grants MIT terms for the
software and associated documentation; the pinned
[Maiko license](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/LICENSE)
carries a separate permissive notice. Reviewing those notices and the release
package inventory disclosed no contrary image-specific condition, though this
review does not claim that a source license covers every rendered pixel or
bundled asset. Credit Interlisp.org, Xerox, Venue, John Sybalsky, and other
historical contributors and respective rights holders. No endorsement is
implied, and the PNG is excluded from the repository's software and content
licenses. See [capture provenance](assets/medley-screenshots/index.md#exec-label).

### Medley SEdit definition and TEdit scratch text

The [SEdit definition](assets/medley-screenshots/sedit-definition.png) and
[TEdit text](assets/medley-screenshots/tedit-scratch-text.png) excerpts are
approved for [the pinned-release editor comparison](medley/software.md#editor-launch-probes)
under U.S. fair use (17 U.S.C. § 107):

1. **Purpose and character.** The two stills document a source-grounded
   historical comparison of what each editor displays: SEdit labels a Lisp
   function definition with its package (`Package: XCL-USER`), while TEdit
   displays typed prose beneath a modified-document title (`* Museum TEdit`).
   The stills do not, by themselves, establish how either editor stores objects.
2. **Nature.** While the distributed interfaces include expressive lettering and
   layout, both excerpts show principally functional title bars and
   researcher-authored scratch content. SEdit's source credits Venue and Xerox,
   and the pinned Medley license separately identifies Interlisp.org and
   historical contributors. Reviewing the release and source notices disclosed
   no screenshot-specific restriction.
3. **Amount.** One unscaled 337 × 55 SEdit excerpt retains only the title bar
   and two rendered lines of the synthetic definition. One unscaled 154 × 40
   TEdit excerpt retains only the modified title bar and one line of synthetic
   text. Both omit the Medley logo, desktop, unrelated windows, file paths, and
   status line, and neither contains personal or site data, Help, installed
   source, or third-party artwork.
4. **Market effect.** These minimal static details cannot substitute for either
   editor, emulate its behavior, supply a reusable font, or replace a Medley
   release or manual.

Credit Interlisp.org, Xerox, Venue, John Sybalsky, and other historical
contributors and respective rights holders. No endorsement is implied, and no
repository-wide software or content license applies to these PNGs. See
[capture and crop provenance](assets/medley-screenshots/index.md#editor-details).

### Medley background menu gesture animation

The staged [background menu gesture animation](assets/medley-screenshots/background-menu-gesture.gif)
is approved solely for the background-menu gesture explanation in
[A first session in Medley Interlisp](tour/medley/guided-session.md) and the Animated
gesture guide in the [Medley application atlas](tour/medley/applications.md) under
U.S. fair use (17 U.S.C. § 107):

1. **Purpose and character.** The animation serves nonprofit instruction and historical
   UI analysis. Showing the ordered before, press, held-highlight, held-outside, and
   release states teaches two facts that a static still cannot distinguish: Medley's
   native background menu responds dynamically while the right mouse button remains held,
   and moving off the menu grid before release dismisses it without invoking a command.
   Repeating the same short clip in the atlas's Animated gesture guide supports the same
   exact gesture explanation rather than decorative reuse.
2. **Nature.** The frames show predominantly functional interface elements—eleven short
   menu labels, submenu arrows, inverse-video row highlighting, and desktop stipple—along
   with some expressive typography and layout. They contain no artwork, Medley logo,
   startup output, Help or manual prose, source listing, private data, or third-party
   display content.
3. **Amount and substantiality.** Five native-scale 113 × 160 action-boundary crops
   from one coherent recorded interaction capture a single menu-sized rectangle across
   only three distinct visual states over a 3.15-second edited loop. The identical crop
   on every frame retains only the eleven labels and narrow stipple border needed to show
   the menu appear, highlight `EXEC`, clear, and vanish, with no annotations, overlays,
   compositing, resampling, or synthesized motion. It omits all other windows, shows no
   submenu opening or application launch, and does not constitute a full interaction
   sequence or gallery.
4. **Market effect.** A narrow, inert 113 × 160 gesture loop cannot execute a command,
   supply reusable font data, or substitute for Medley, its manuals, or any licensed
   artwork; it teaches operation of and points readers to the pinned distribution.

**Licenses, attribution, and limits.** Checking the pinned
[Medley license](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/LICENSE)
(MIT; Interlisp.org and earlier contributors), the pinned
[Maiko license](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/LICENSE)
(separate permissive notice; Venue and Interlisp contributors), the release/license
inventory, and the rendered frames disclosed no contrary image-specific restriction.
This review does not rely on a blanket software license or claim that software notices
cover every rendered pixel. Credit Interlisp.org, Xerox, Venue, John Sybalsky, and
other historical contributors and respective rights holders. No affiliation or
endorsement is implied; the GIF is excluded from all repository-wide software and
content licenses, and publication grants no sublicense in the underlying interface.
Captioned placements must identify the clip as ordered action-boundary frames rather
than a real-time recording, note that the crop omits a visible cursor and does not
establish submenu selection, and keep source citations (such as `sources/WINDOW`)
distinct from runtime observation. See
[capture and encoding provenance](assets/medley-screenshots/index.md#background-menu-gesture).

### Medley guided-tour and atlas reuse of earlier excerpts

The three previously reviewed Medley PNGs are separately reassessed for companion
instructional placement in the Medley tour layer:

- [`exec-label.png`](assets/medley-screenshots/exec-label.png) is additionally approved
  for [Finding your way around Medley Interlisp](tour/medley/orientation.md) beside the
  same immediate list-form submission and `*` reuse explanation reviewed in
  [Medley Exec: define, call, and reuse a value](#medley-exec-define-call-and-reuse-a-value).
- [`sedit-definition.png`](assets/medley-screenshots/sedit-definition.png) and
  [`tedit-scratch-text.png`](assets/medley-screenshots/tedit-scratch-text.png) are
  additionally approved for the
  [Medley application atlas](tour/medley/applications.md) beside the same live-code vs.
  document-editor comparison reviewed in
  [Medley SEdit definition and TEdit scratch text](#medley-sedit-definition-and-tedit-scratch-text).

These companion placements add no pixels, frames, Help prose, or decorative gallery use;
all four section 107 factors, license checks, attributions, no-endorsement notices, and
repository-license exclusions recorded above continue to apply unchanged.

### Medley SEdit live edit evaluation

The native-scale [SEdit evaluation transcript crop](assets/medley-screenshots/sedit-edit-evaluation.png)
is approved for embedded placement in the live-edit probe of
[editor workflows](medley/editor-workflows.md#sedit-change-the-live-function-and-complete-the-edit)
under U.S. fair use (17 U.S.C. § 107) ([A first session in Medley Interlisp](tour/medley/guided-session.md)
links to that dossier without embedding the image):

1. **Purpose and character.** The crop documents an externally observable behavioral
   effect of editing and committing a live function in SEdit: calling the same
   researcher-defined function `(museum-edit-witness 8)` in `Exec (XCL)` returned `50`
   before the edit and `123` afterward. It serves scholarly and instructional analysis,
   not decoration; the still does not show the SEdit window, clicks, or commit gesture.
2. **Nature.** The excerpt displays predominantly functional prompt typesetting,
   museum-authored Lisp expressions, and computed integers, not a source listing of
   SEdit.
3. **Amount and substantiality.** One unscaled 405 × 123 crop retains only prompts
   `2>`–`6>` covering the synthetic `DEFUN`, first call, `EDITF` launch, second call,
   and prompt context. It omits the SEdit window, Medley logo, startup notices, Help or
   manual text, and unrelated desktop windows, with no overlays or resampling.
4. **Market effect.** A small static transcript excerpt cannot substitute for SEdit, an
   installed Medley Lisp environment, a manual, or reusable fonts.

**Licenses, attribution, and limits.** Checked against the pinned
[Medley license](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/LICENSE),
the pinned
[Maiko license](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/LICENSE),
and the release inventory; no contrary image-specific restriction was identified. This
conclusion does not claim blanket software-license coverage over rendered pixels. Credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders; no affiliation or endorsement is implied; the PNG is excluded
from repository-wide software and content licenses and grants no sublicense. See
[capture provenance](assets/medley-screenshots/index.md#sedit-edit-evaluation).

### Medley TEdit Put completion

The native-scale [TEdit Put completion crop](assets/medley-screenshots/tedit-put-completed.png)
is approved for embedded placement in the persistence probe of
[editor workflows](medley/editor-workflows.md#tedit-put-a-native-document-and-get-it-into-a-new-editor)
under U.S. fair use (17 U.S.C. § 107) ([A first session in Medley Interlisp](tour/medley/guided-session.md)
links to that dossier without embedding the image):

1. **Purpose and character.** The excerpt establishes the exact visible boundary where
   native TEdit reports `Put ...done` and clears its modified-title indicator,
   distinguishing saved local persistence from an unsaved scratch buffer. Reopening the
   file is separately documented and not claimed from this still.
2. **Nature.** Beyond functional bitmap typography, the crop shows only a short status
   message, a window title bar, and two museum-authored synthetic text lines.
3. **Amount and substantiality.** One unscaled 400 × 67 crop retains only the status
   line, title bar (`Tedit {UNIX}<state>museum-tedit-witness.tedit`), and two synthetic
   lines, using only a guest-relative synthetic filename with no host paths, menus,
   logo, startup output, Help prose, or unrelated UI.
4. **Market effect.** The excerpt supplies no file-format extract, substantial prose,
   editor guide, save implementation, reusable font, or substitute editor.

**Licenses, attribution, and limits.** Checked against the pinned Medley and Maiko
licenses and release inventory with no contrary image-specific restriction identified,
without relying on a blanket software license over rendered pixels. Credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders; no affiliation or endorsement is implied; the PNG is excluded
from repository-wide software and content licenses and grants no sublicense. See
[capture provenance](assets/medley-screenshots/index.md#tedit-put-completed).

### Medley FileBrowser recomputed listing

The native-scale [FileBrowser recomputed crop](assets/medley-screenshots/filebrowser-recomputed.png)
is approved for embedded placement in the FileBrowser refresh analysis of
[browsing and inspection](medley/browsing-and-inspection.md#filebrowser-make-a-directory-listing-current)
under U.S. fair use (17 U.S.C. § 107) ([A first session in Medley Interlisp](tour/medley/guided-session.md)
links to that dossier without embedding the image):

1. **Purpose and character.** The crop documents how FileBrowser's `Recompute` command
   enumerates a newly created third synthetic versioned entry (`gamma.txt;1`) and
   updates the summary counters (`Total: 3 / 3 pages`) beside its `FB Commands` strip.
   It serves historical and instructional workflow analysis; it does not depict file
   deletion or claim every `Recompute` choice was exercised.
2. **Nature.** The visible content consists of functional status counters, short command
   labels, timestamps, and synthetic filenames (`alpha.txt;1`, `beta.txt;1`,
   `gamma.txt;1`); rendered fonts and layout are incidental.
3. **Amount and substantiality.** One unscaled 602 × 244 contiguous upper-window crop
   retains the enumeration message, three synthetic rows, and the adjacent `FB Commands`
   strip down through `Recompute` and the menu foot. All paths are guest-relative to
   synthetic test state, `Author` is blank, and unrelated windows, the Medley logo,
   startup output, Help text, and file contents are excluded.
4. **Market effect.** One static synthetic directory listing cannot replace live
   enumeration, a Medley manual, reusable font assets, or a working file manager.

**Licenses, attribution, and limits.** Checked against the pinned Medley and Maiko
licenses and release inventory with no contrary image-specific restriction identified,
without relying on a blanket software license over rendered pixels. Credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders; no affiliation or endorsement is implied; the PNG is excluded
from repository-wide software and content licenses and grants no sublicense. See
[capture provenance](assets/medley-screenshots/index.md#filebrowser-recomputed).

### Medley Inspector tagged value

The native-scale [Inspector tagged-value crop](assets/medley-screenshots/inspector-tagged-value.png)
is approved for embedded placement in the Inspector workflow of
[browsing and inspection](medley/browsing-and-inspection.md#inspector-return-a-live-selection-to-the-exec)
under U.S. fair use (17 U.S.C. § 107) ([A first session in Medley Interlisp](tour/medley/guided-session.md)
links to that dossier without embedding the image):

1. **Purpose and character.** The crop supports source-grounded explanation of Inspector
   selection and tagging by showing the updated title (`Museum: ((ALPHA 11) (BETA 22))`)
   above the highlighted nested value `(11)`. It does not by itself establish evaluator
   transfer (`IT`) or behavior for other inspected object types.
2. **Nature.** The crop shows a functional title bar, inverse-video selection highlight,
   and an entirely researcher-created synthetic list and tag, with no installed source
   or introspection of system or user objects.
3. **Amount and substantiality.** One unscaled 206 × 53 crop retains only the synthetic
   title and two visible keyword/value rows (`:ALPHA (11)` and `:BETA (22)`), excluding
   menus, documentation, desktop framing, logo, and private data.
4. **Market effect.** This minimal static detail cannot substitute for Medley's
   Inspector, full UI, manual, or reusable fonts.

**Licenses, attribution, and limits.** Checked against the pinned Medley and Maiko
licenses and release inventory with no contrary image-specific restriction identified,
without relying on a blanket software license over rendered pixels. Credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders; no affiliation or endorsement is implied; the PNG is excluded
from repository-wide software and content licenses and grants no sublicense. See
[capture provenance](assets/medley-screenshots/index.md#inspector-tagged-value).

### Medley Grapher boxed root

**Superseded for active embedding (retained historically).** Active visual illustration
of this `Border` edit is now superseded by the three-frame
[Grapher Border action-boundary clip](#medley-grapher-border-action-boundaries) embedded
at Stop 7 of [A first session in Medley Interlisp](tour/medley/guided-session.md#7-draw-and-box-a-node-in-grapher);
[browsing and inspection](medley/browsing-and-inspection.md#grapher-make-one-node-stand-out)
now links to Stop 7 rather than embedding this still. The PNG, its credit, and the
historical four-factor review below are preserved for provenance only (its 182 × 54
pixels match the top 54 rows of the new clip's final frame):

Originally approved for embedded placement in the Grapher node-editing workflow of
[browsing and inspection](medley/browsing-and-inspection.md#grapher-make-one-node-stand-out)
under U.S. fair use (17 U.S.C. § 107) ([A first session in Medley Interlisp](tour/medley/guided-session.md)
then linked to that dossier without embedding the image):

1. **Purpose and character.** The excerpt shows the smallest discriminating visual
   result of applying Grapher's `Border` command to `ROOT`, retaining just enough edge
   and layout context to distinguish node framing from label editing. No underlying Lisp
   object mutation is inferred from the still.
2. **Nature.** The image contains only a functional window title (`Synthetic tree`),
   straight connecting lines, a plain rectangular border, and four researcher-entered
   labels (`ROOT`, `RIGHT`, `LEFT`, `LEAF`); no shipped chart or artwork is reproduced.
3. **Amount and substantiality.** One unscaled 182 × 54 crop retains the title, edges,
   four synthetic labels, and root border while excluding menus, desktop, logo, startup
   output, and source.
4. **Market effect.** A tiny static synthetic tree cannot substitute for Grapher's
   interactive layout and editing tool, documentation, or any reusable sample asset.

**Licenses, attribution, and limits.** Checked against the pinned Medley and Maiko
licenses and release inventory with no contrary image-specific restriction identified,
without relying on a blanket software license over rendered pixels. Credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders; no affiliation or endorsement is implied; the PNG is excluded
from repository-wide software and content licenses and grants no sublicense. See
[capture provenance](assets/medley-screenshots/index.md#grapher-boxed-root).

### Medley DInfo Lookup menu

The native-scale [DInfo Lookup menu crop](assets/medley-screenshots/dinfo-lookup-menu.png)
is approved solely for the DInfo navigation discussion in
[Looking up the Interlisp-D Reference Manual in Medley](medley/help-workflow.md#browse-from-the-background-menu)
under U.S. fair use (17 U.S.C. § 107):

1. **Purpose and character.** The crop establishes from live runtime observation that
   `Lookup` is an explicit navigation action in `IRM DInfo`'s held middle-button title
   menu rather than an inference from manuals or a generic Help key. It does not claim
   or depict a Lookup destination.
2. **Nature.** The visible content consists of conventional popup controls with seven
   short functional labels (`Top`, `Parent`, `Previous`, `Next`, `Find`, `Lookup`,
   `Expanded Menu`), an inverse highlight, desktop stipple, and the `IRM DInfo` window
   title—no Help exposition, manual excerpt, document body, or artwork.
3. **Amount and substantiality.** One unscaled 168 × 99 crop terminates strictly above
   the document pane (`y=276` exclusive), exposing zero rendered manual text and no
   subsequent nodes or document payloads.
4. **Market effect.** Seven short menu labels supply neither manual prose nor a
   functional substitute for DInfo or the distributed Interlisp-D Reference Manual.

**Licenses, attribution, and limits.** Checked against the pinned Medley and Maiko
licenses and release inventory with no contrary image-specific restriction identified,
without relying on a blanket software license over rendered pixels. Credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders; no affiliation or endorsement is implied; the PNG is excluded
from repository-wide software and content licenses and grants no sublicense. See
[capture provenance](assets/medley-screenshots/index.md#dinfo-lookup-menu).

### Medley CLOS Browser synthetic class

The native-scale [CLOS Browser crop](assets/medley-screenshots/clos-browser-synthetic-class.png)
is approved solely for
[CLOS: available at boot](medley/application-profiles.md#clos-available-at-boot) under
U.S. fair use (17 U.S.C. § 107):

1. **Purpose and character.** The crop provides runtime evidence that a live graphical
   `CLOS-browser` window opens on a researcher-defined class (`MUSEUM-SAMPLE`) in a
   fresh packaged `apps.sysout` boot, distinguishing an active browser display from mere
   symbol availability. Absence of Rooms or NoteCards activation at capture time rests
   on the recorded action sequence rather than the cropped pixels alone.
2. **Nature.** The crop shows only a functional inverse title bar (`CLOS-browser`) and
   one museum-authored synthetic class label (`MUSEUM-SAMPLE`).
3. **Amount and substantiality.** One unscaled 125 × 40 crop retains solely the browser
   title and single synthetic node, omitting the desktop, Exec, Medley logo, Help, and
   other applications.
4. **Market effect.** A 125 × 40 label of one synthetic class supplies no source code,
   manual prose, reusable font, or interactive class browser to substitute for Medley
   or its documentation.

**Licenses, attribution, and limits.** Checked against the pinned Medley and Maiko
licenses and release inventory with no contrary image-specific restriction identified,
without relying on a blanket software license over rendered pixels. Credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders; no affiliation or endorsement is implied; the PNG is excluded
from repository-wide software and content licenses and grants no sublicense. See
[capture provenance](assets/medley-screenshots/index.md#clos-browser-synthetic-class).

### Medley Rooms operations menu

The native-scale [Rooms submenu crop](assets/medley-screenshots/rooms-operations-menu.png)
is approved solely for
[Rooms: from loaded code to a live workspace](medley/application-profiles.md#rooms-from-loaded-code-to-a-live-workspace)
under U.S. fair use (17 U.S.C. § 107):

1. **Purpose and character.** The excerpt establishes the live Rooms workspace submenu
   and its highlighted `Make Door` action during the `apps.sysout` walkthrough,
   separating menu presentation from later door installation and workspace return (not
   visible in this still).
2. **Nature.** The crop shows predominantly functional short command labels (`Go to Room`,
   `Make Room`, `Edit Room`, `Delete Room`, `Retrieve Windows`, `Suites`, `Make Door`),
   submenu chevrons, and inverse highlighting, with incidental bitmap typography and no
   artwork.
3. **Amount and substantiality.** One unscaled 121 × 106 crop retains only the
   seven-item Rooms submenu, excluding the background menu, desktop backdrop, door
   icons, world artwork, indicators, logo, and Help.
4. **Market effect.** Seven short functional menu labels cannot substitute for Rooms
   workspace switching, door graphics, a manual, or the Medley release.

**Licenses, attribution, and limits.** Checked against the pinned Medley and Maiko
licenses and release inventory with no contrary image-specific restriction identified,
without relying on a blanket software license over rendered pixels. Credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders; no affiliation or endorsement is implied; the PNG is excluded
from repository-wide software and content licenses and grants no sublicense. See
[capture provenance](assets/medley-screenshots/index.md#rooms-operations-menu).

### Medley NoteCards synthetic card

The native-scale [NoteCards synthetic card crop](assets/medley-screenshots/notecards-synthetic-card.png)
is approved solely for
[NoteCards: activation does not create a note](medley/application-profiles.md#notecards-activation-does-not-create-a-note)
under U.S. fair use (17 U.S.C. § 107):

1. **Purpose and character.** The excerpt documents that a synthetic NoteFile and a
   scratch Text card (`* Museum card`) are distinct visible levels created only after
   explicit NoteFile creation, opening, card creation, and typing—not automatic products
   of activating NoteCards. The `*` indicator precedes separate checkpoint testing; the
   still does not prove save or subsequent reopening.
2. **Nature.** The visible material consists of short functional title bands, a
   guest-local synthetic NoteFile path (`{DSK}<state>notefiles>museum.note`), and
   researcher-authored title and body text (`Synthetic card body`).
3. **Amount and substantiality.** One unscaled 299 × 58 contiguous crop from the card
   window retains only its NoteFile header, modified title bar, and single scratch body
   line, omitting NoteCards control icons and artwork, the Medley logo, menus, sample
   cards, Help prose, and any user documents.
4. **Market effect.** A single synthetic scratch-card header and three-word test body
   provide no reusable card library, file payload, manual prose, reusable font, or
   substitute application.

**Licenses, attribution, and limits.** Checked against the pinned Medley and Maiko
licenses and release inventory with no contrary image-specific restriction identified,
without relying on a blanket software license over rendered pixels. Credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders; no affiliation or endorsement is implied; the PNG is excluded
from repository-wide software and content licenses and grants no sublicense. See
[capture provenance](assets/medley-screenshots/index.md#notecards-synthetic-card).

### Medley MasterScope refreshed callers

The native-scale [MasterScope transcript crop](assets/medley-screenshots/masterscope-refreshed-callers.png)
is approved solely for
[Watch a call disappear](medley/program-analysis.md#watch-a-call-disappear) under U.S.
fair use (17 U.S.C. § 107):

1. **Purpose and character.** The excerpt provides direct runtime evidence of
   MasterScope's update boundary in this pinned build: after redefining the synthetic
   function `MUSEUM-ROOT`, repeating `. WHO CALLS MUSEUM-LEAF` returns `NIL` without a
   second `ANALYZE`, and `. WHO DOES MUSEUM-ROOT CALL` returns `(CONS)`. It serves
   historical and technical analysis, not decoration, and does not establish
   whole-world analysis completeness.
2. **Nature.** The crop displays functional prompts, a short redefinition notice
   (`New FUNCTIONS definition for MUSEUM-ROOT.`), and computed cross-reference results
   for two museum-authored forms—no installed source code or documentation.
3. **Amount and substantiality.** One unscaled 300 × 193 crop spans only prompts `5>`
   through `9>` from `. ANALYZE` through `(CONS)`, omitting earlier definitions,
   startup notices, other client windows, the Medley logo, Help, and manual excerpts.
   The proposed `EDIT`/SEdit companion capture is not approved; one transcript excerpt
   is sufficient for this claim.
4. **Market effect.** A narrow static cross-reference transcript for two synthetic
   functions cannot substitute for MasterScope's interactive queries, reusable fonts,
   the Medley release, or its manual.

**Licenses, attribution, and limits.** Checked against the pinned Medley and Maiko
licenses and release inventory with no contrary image-specific restriction identified,
without relying on a blanket software license over rendered pixels. Credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders; no affiliation or endorsement is implied; the PNG is excluded
from repository-wide software and content licenses and grants no sublicense. See
[capture provenance](assets/medley-screenshots/index.md#masterscope-refreshed-callers).

### Medley Sketch palette and rectangle

The native-scale [Sketch viewer crop](assets/medley-screenshots/sketch-palette-rectangle.png)
is approved solely for [Sketch](medley/optional-software.md#sketch) under U.S. fair use
(17 U.S.C. § 107):

1. **Purpose and character.** The excerpt documents Sketch's native attached command
   palette alongside a live geometric object created in the editor, distinguishing an
   active drawing session from merely loading `SKETCH.LCOM`. The still establishes the
   resulting rectangle and attached palette, not the drag gesture or an export.
2. **Nature.** The visible content consists of a plain researcher-drawn rectangle, a
   short window title (`Viewer onto a sketch`), functional palette labels, and minimal
   tool glyphs—no bundled sample artwork or documentation.
3. **Amount and substantiality.** One unscaled 548 × 326 contiguous crop retains the
   viewer title, the plain rectangle, and the attached command palette down to its
   footer (`Get`), omitting the lower blank canvas, startup output, Medley logo, Help,
   user data, and unrelated windows. The intervening white canvas is kept solely to
   preserve the palette attachment and object in one unedited crop.
4. **Market effect.** A static excerpt of one empty rectangle and a narrow tool strip
   cannot substitute for a working drawing application, sample assets, reusable fonts,
   or its manual.

**Licenses, attribution, and limits.** Checked against the pinned Medley and Maiko
licenses and release inventory with no contrary image-specific restriction identified,
without relying on a blanket software license over rendered pixels. Credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders; no affiliation or endorsement is implied; the PNG is excluded
from repository-wide software and content licenses and grants no sublicense. See
[capture provenance](assets/medley-screenshots/index.md#sketch-palette-rectangle).

### Medley Lafite unconfigured mail handler

The native-scale [Lafite front-panel crop](assets/medley-screenshots/lafite-no-mail-handler.png)
is approved solely for [Lafite](medley/optional-software.md#lafite) under U.S. fair use
(17 U.S.C. § 107):

1. **Purpose and character.** The excerpt documents the pinned release's explicitly
   unconfigured mail-transport state (`No Mail Handler Loaded`) while showing its three
   live front-panel controls (`Browse`, `Send Mail`, `Quit`) without implying live mail
   delivery or active folder browsing.
2. **Nature.** The crop shows only four short functional status and button labels plus
   the spaced title `Lafite`, with bitmap lettering incidental.
3. **Amount and substantiality.** One unscaled 200 × 58 crop retains strictly the front
   panel, excluding folder listings, message bodies, addresses, subject lines, the
   Medley logo, Help, and user or site data. No separate blank-folder crop is approved;
   separately observed folder behavior remains in prose.
4. **Market effect.** A tiny status panel cannot substitute for Lafite, a mail system,
   mail data, reusable fonts, or manuals.

**Licenses, attribution, and limits.** Checked against the pinned Medley and Maiko
licenses and release inventory with no contrary image-specific restriction identified,
without relying on a blanket software license over rendered pixels. Credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders; no affiliation or endorsement is implied; the PNG is excluded
from repository-wide software and content licenses and grants no sublicense. See
[capture provenance](assets/medley-screenshots/index.md#lafite-no-mail-handler).

### Medley Debugger breakpoint OK menu

The native-scale [Debugger breakpoint crop](assets/medley-screenshots/debugger-breakpoint-ok-menu.png)
is approved solely for
[Pause a call, then decide what to do with it](medley/debugging-and-tracing.md#pause-a-call-then-decide-what-to-do-with-it)
under U.S. fair use (17 U.S.C. § 107):

1. **Purpose and character.** The excerpt shows Medley's native held middle-button
   `BREAKPOINT` menu highlighting `OK` while the adjacent stack pane identifies the
   suspended synthetic call `(MUSEUM-DOUBLE 7.)`, separating live breakpoint state from
   ordinary Exec output and from subsequent command execution. It serves scholarly and
   instructional debugger analysis, not decoration, and does not show menu release or
   the return value.
2. **Nature.** The crop displays short functional command labels (`EVAL`, `EDIT`,
   `REVERT`, `↑`, `PROCEED`, `OK`, `BT`, `BT!`, `? =`), synthetic function data, and
   three brief stack lines (`APPLY`, `XCL::NOHOOK`, `(MUSEUM-DOUBLE 7.)`), with
   incidental bitmap typography and no installed source or Help output.
3. **Amount and substantiality.** One unscaled 533 × 150 crop spans from the popup's
   top edge through the `Breakpoint at MUSEUM-DOUBLE.` notice and the first three stack
   lines. Short fragments of the researcher's own underlying `Exec (XCL)` transcript are
   unavoidable because the popup overlays it there; the rest of the stack, startup
   output, Medley logo, manual or Help prose, credentials, and unrelated windows are
   omitted. No secondary trace, step, or advise still is approved for this claim.
4. **Market effect.** One static breakpoint menu and three-line synthetic stack cannot
   substitute for Medley's debugger, reusable fonts, the release, or its documentation.

**Licenses, attribution, and limits.** Checked against the pinned Medley and Maiko
licenses and release inventory with no contrary image-specific restriction identified,
without relying on a blanket software license over rendered pixels. Credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders; no affiliation or endorsement is implied; the PNG is excluded
from repository-wide software and content licenses and grants no sublicense. See
[capture provenance](assets/medley-screenshots/index.md#debugger-breakpoint-ok-menu).

### Medley FileBrowser See font error

The native-scale [FileBrowser See diagnostic crop](assets/medley-screenshots/filebrowser-see-font-error.png)
is approved solely for the [FileBrowser failure analysis](medley/filebrowser-see.md#what-the-guest-did)
under U.S. fair use (17 U.S.C. § 107):

1. **Purpose and character.** The excerpt documents the exact live plain-text failure
   (`Failed because Illegal font family` with `{DEFAULTFONT/...}`) that the dossier
   traces from source and controlled probes. It serves technical scholarship, not
   decoration; the pixels alone do not establish the missing PostScript metrics or
   demonstrate the scoped workaround.
2. **Nature.** The visible material is a two-line functional error diagnostic and
   printed `DEFAULTFONT` representation, with expressive bitmap typography incidental
   and no installed font resource or source listing.
3. **Amount and substantiality.** One unscaled 179 × 31 excerpt retains strictly the
   two-line diagnostic strip, omitting the FileBrowser listing, scratch file contents,
   startup output, Medley logo, Help prose, and surrounding desktop. The control and
   display-only workaround captures are not approved here.
4. **Market effect.** A two-line static diagnostic cannot display files, repair **See**,
   supply a reusable font, or substitute for Medley or its manuals.

**Licenses, attribution, and limits.** Checked against the pinned
[Medley license](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/LICENSE)
(MIT) and [Maiko license](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/LICENSE)
(separate permissive notice) plus local release inventory; no image-specific
contractual restriction was identified, and neither software notice is treated as
blanket clearance for every rendered pixel. Credit Interlisp.org, Xerox, Venue, John
Sybalsky, and other historical contributors and respective rights holders; no
affiliation or endorsement is implied; the PNG is excluded from repository-wide
software and content licenses and grants no sublicense. Any changed use or new contract
evidence requires reassessment. See
[capture and crop provenance](assets/medley-screenshots/index.md#filebrowser-see-font-error).

### Medley File Package cold load

The native-scale [File Package cold-reader excerpt](assets/medley-screenshots/file-package-cold-load.png)
is approved solely for
[source-file restoration](medley/file-package.md#restore-from-the-source-file-alone)
under U.S. fair use (17 U.S.C. § 107):

1. **Purpose and character.** The excerpt documents both the pre-load negative control
   `(NIL NIL)` and the post-`IL:LOAD` tuple `(T (IL:MUSEUMFP29) 141)` in a fresh
   `Exec (XCL)` session. It serves scholarly verification alongside the run records and
   artifact digests, which—not the screenshot—establish process independence and
   byte-identical transfer of `MUSEUMFP29`.
2. **Nature.** The visible pixels consist of functional Exec prompts, researcher-authored
   forms and synthetic filename, brief load notices, and computed test results, rather
   than vendor source code or manual prose.
3. **Amount and substantiality.** One unscaled 476 × 168 native-scale transcript crop
   retains prompts `2>`–`4>` and the short `IL:LOAD` report connecting both checks,
   omitting the writer process, boot banner, Medley logo, other windows, Help text, and
   the serialized file body.
4. **Market effect.** A narrow static transcript for one synthetic function cannot
   supply the File Package, reproduce its implementation, supply reusable fonts, or
   substitute for a running Medley guest or vendor documentation.

**Licenses, attribution, and limits.** Checked against the pinned Medley and Maiko
licenses and release inventory with no contrary image-specific contractual restriction
identified, without relying on a blanket software license over rendered pixels. Credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders; no affiliation or endorsement is implied; the PNG is excluded
from repository-wide software and content licenses and grants no sublicense. Any changed
use or new contract evidence requires reassessment. See
[capture and crop provenance](assets/medley-screenshots/index.md#file-package-cold-load).

### Medley PSW Exec backtrace

The native-scale [PSW and backtrace excerpt](assets/medley-screenshots/psw-exec-backtrace.png)
is approved solely for the
[keyboard-owner and backtrace analysis](medley/system-observation.md#psw-inspect-the-keyboard-owner-and-its-stack)
under U.S. fair use (17 U.S.C. § 107):

1. **Purpose and character.** The excerpt distinguishes the Process Status Window's
   shaded keyboard-owning `EXEC` row, its native 3 × 4 command grid, and the attached
   `Process backtrace` pane opened by `WHO?` and `BT`, supporting technical scholarship
   that contrasts guest Lisp process frames against host OS threads and paused debugger
   breakpoints.
2. **Nature.** The visible content consists primarily of short functional process and
   command labels plus a runtime-generated stack list of frame names, with historical
   bitmap typography and layout incidental and no installed source bodies.
3. **Amount and substantiality.** One unscaled 208 × 347 native-scale region retains
   the three coupled elements through the final visible stack frame (`T`), omitting the
   empty lower pane, unrelated windows, boot notices, Medley logo, Help text, and
   surrounding desktop. Who-Line, SPY, and `BREAKDOWN` captures are not approved here.
4. **Market effect.** One static process-status excerpt cannot inspect, control, or
   sample live processes, supply reusable font assets, or substitute for Medley or its
   manuals.

**Licenses, attribution, and limits.** Checked against the pinned Medley and Maiko
licenses and release inventory with no contrary image-specific contractual restriction
identified, without relying on a blanket software license over rendered pixels. Credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders; no affiliation or endorsement is implied; the PNG is excluded
from repository-wide software and content licenses and grants no sublicense. Any changed
use or new contract evidence requires reassessment. See
[capture and crop provenance](assets/medley-screenshots/index.md#psw-exec-backtrace).

### Medley NoteCards cold Browser reopen

The native-scale [read-only NoteCards Browser excerpt](assets/medley-screenshots/notecards-cold-browser.png)
is approved solely for the
[saved Browser reopen analysis](medley/notecards-reopen.md#part-2-reopen-a-byte-identical-copy-in-a-fresh-reader-session)
under U.S. fair use (17 U.S.C. § 107):

1. **Purpose and character.** The excerpt distinguishes visible redisplay of a saved
   one-node Browser card (`Synthetic browser` displaying `Synthetic root` under its
   `RO:` band) from mere card-title enumeration or reopening a Text card. The recorded
   input journal establishes that no **Recompute Browser** command was issued, while the
   separate session records and file digests establish the cold read-only open and
   byte-identical, unchanged NoteFile; this still does not claim multi-node or writable
   reopen.
2. **Nature.** The crop displays functional NoteFile status framing (`RO: reopen;1
   {DSK}<state>notefiles>reopen.notefile;1`), a native window title, and one
   researcher-authored card title and boxed node label, with no shipped example
   NoteFile, card prose, or decorative icon artwork.
3. **Amount and substantiality.** One unscaled 340 × 266 native-scale crop retains the
   single Browser window, preserving the white interior between the `RO:` band and the
   lower-left node so the excerpt shows the genuine one-node layout without compositing.
   It omits the neighboring Text card, NC FileBrowser, Exec, Medley logo, menus, and
   documentation controls.
4. **Market effect.** A single empty-interior Browser window with one synthetic node
   cannot supply a NoteFile, NoteCards Browser implementation, reusable font,
   historical media, or manual.

**Licenses, attribution, and limits.** In addition to the pinned Medley and Maiko
notices checked above, the pinned
[NoteCards `NCBROWSERCARD` notice](https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCBROWSERCARD)
reserves rights and credits Venue & Xerox Corporation. Copyright reservation is not a
contractual grant, and the inspected notices disclose no image-specific contractual
restriction for this narrow evidentiary placement. Credit Venue & Xerox Corporation and
the respective NoteCards contributors and rights holders, together with Interlisp.org,
Xerox, Venue, John Sybalsky, and other historical Medley contributors and respective
rights holders. No affiliation or endorsement is implied; the PNG is excluded from
repository-wide software and content licenses and grants no sublicense. Any changed use
or new contract evidence requires reassessment. See
[capture and crop provenance](assets/medley-screenshots/index.md#notecards-cold-browser).

### Medley external LOOPS Icon menu

The native-scale [LOOPS submenu detail](assets/medley-screenshots/loops-icon-browse-class.png)
is approved solely for the [external LOOPS activation study](medley/optional-software.md#loops)
under U.S. fair use (17 U.S.C. § 107):

1. **Purpose and character.** The excerpt supports a source/README/runtime comparison
   establishing that loading the separate LOOPS add-on registers **Loops Icon** (where
   the upstream README refers to **Loops Logo**) with a cascading **Browse Class**
   entry. It serves technical scholarship, not decoration, and does not establish
   command execution, **Browse File** operation, or class-graph rendering.
2. **Nature.** The visible content consists of four short functional menu labels,
   inverse selection highlighting, and submenu cascade arrows in Medley's native menu
   system—not LOOPS source code, documentation prose, icon artwork, or class-graph
   output.
3. **Amount and substantiality.** One unscaled 192 × 29 native-scale excerpt of the
   menu junction retains the highlighted `Loops Icon` row above the fully legible
   `DInfo` row on the left, paired with the `Loops Icon` submenu showing highlighted
   `Browse Class` above the fully legible `Browse File` row on the right (the full two-item
   first LOOPS cascade, clipped only at its bottom border), plus narrow boundary desktop
   stipple. It omits the remainder of the background menu, both deeper sub-cascades,
   the Class browser graph, loader and path notices, Medley logo, and surrounding
   desktop. No approval is granted here for the LOOPS class graph, loader output, class
   hierarchy, or other LOOPS content.
4. **Market effect.** A tiny four-label menu junction cannot supply LOOPS, an
   interactive class browser, reusable fonts, or manuals, and directs readers to the
   pinned restoration repository.

**Licenses, attribution, and limits.** The pinned
[LOOPS checkout](https://github.com/Interlisp/loops/tree/8508dd0d9af4b237c4f18c05d6655fefc621dfa3)
lacks an identified top-level license grant, and
[`LOOPSUSERINTERFACE`](https://github.com/Interlisp/loops/blob/8508dd0d9af4b237c4f18c05d6655fefc621dfa3/system/LOOPSUSERINTERFACE#L11)
reserves rights to Venue & Xerox Corporation. Public checkout access is not
redistribution permission, and copyright reservation is not a contractual grant; the
inspected notices disclose no image-specific contractual restriction for this narrow
evidentiary placement, and this approval rests on U.S. fair use rather than any
software license. Credit Venue & Xerox Corporation, the Interlisp LOOPS restoration
contributors, and respective rights holders, together with Interlisp.org, Xerox, Venue,
John Sybalsky, and other historical Medley contributors and respective rights holders.
No affiliation or endorsement is implied; the PNG is excluded from repository-wide
software and content licenses and grants no sublicense. Any changed use or new contract
evidence requires reassessment. See
[capture and crop provenance](assets/medley-screenshots/index.md#loops-icon-browse-class).

### Medley Inspector property popup

The native-scale [Inspector property-popup detail](assets/medley-screenshots/inspector-property-menu.png)
is approved solely for embedded placement in the
[Inspector property-menu routing analysis](medley/browsing-and-inspection.md#inspector-property-menu-routing)
under U.S. fair use (17 U.S.C. § 107) (the companion
[window-menu reimplementation specification](medley/window-menu-reimplementation-specification.md#inspector-alist-with-list-valued-cells)
may link to that dossier without embedding a duplicate):

1. **Purpose and character.** The excerpt illustrates the property-cell branch of
   Inspector's middle-button routing: with `:ALPHA` selected, middle-button dispatch in
   the client interior offers the two-item property popup (**Set** / **Inspect**)
   rather than the title menu or the list-value chooser. The still shows only the
   selection and offered commands; the input journal and source establish the off-cell
   press coordinates, inherited routing, timings, and subsequent cancellation without
   command invocation.
2. **Nature.** The visible elements are functional menu labels (`Set`, `Inspect`),
   short synthetic ALIST keys and values (`((ALPHA 11) (BETA 22))`, `:ALPHA`, `(11)`,
   `:BETA`, and partially occluded `(22`), and historical bitmap typography and menu framing—no vendor source
   or documentation prose.
3. **Amount and substantiality.** One unscaled 146 × 57 native-scale excerpt retains
   only the synthetic ALIST title, highlighted `:ALPHA` key, adjacent rows, and the
   two-row property popup, omitting the rest of the Inspector session, other windows,
   Medley logo, startup notices, Help prose, and artwork.
4. **Market effect.** A narrow two-item popup crop cannot replace the Inspector,
   window-menu protocol, reusable fonts, manuals, or a running Medley image.

**Licenses, attribution, and limits.** Checked against the pinned Medley and Maiko
licenses and release inventory with no contrary image-specific restriction identified,
without relying on a blanket software license over rendered pixels. Credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders; no affiliation or endorsement is implied; the PNG is excluded
from repository-wide software and content licenses and grants no sublicense. Any changed
use or new contract evidence requires reassessment. See
[capture and crop provenance](assets/medley-screenshots/index.md#inspector-property-menu).

### Medley Grapher Border action boundaries

The native-scale [Grapher Border action-boundary clip](assets/medley-screenshots/grapher-border-action-boundaries.gif)
is approved solely for one embedded placement at
[Stop 7 of A first session in Medley Interlisp](tour/medley/guided-session.md#7-draw-and-box-a-node-in-grapher)
under U.S. fair use (17 U.S.C. § 107), independently of (and superseding for active
embedding) the earlier static
[Grapher boxed-root still](#medley-grapher-boxed-root) (the dossier and atlas may link
to Stop 7 without re-embedding the GIF):

1. **Purpose and character.** The three-frame sequence teaches a historically specific,
   two-stage modal edit in Grapher: releasing the right button chooses a graph operation
   (`Border`) without modifying the node, and a separate click identifies the target
   node (`ROOT`). Comparing the lower edit menu, the still-unboxed graph after menu
   release, and the boxed `ROOT` after node selection cannot be conveyed by the earlier
   final-state still alone. Real-time pacing, hover highlight on `Border`, guest
   internals, and other commands are not illustrated.
2. **Nature.** The visible elements—short functional menu labels, inverse-video row
   highlighting, and a minimal synthetic four-node tree (`ROOT`, `RIGHT`, `LEFT`,
   `LEAF`)—chiefly convey functional interface behavior, though the bitmap typography
   and design include expressive elements. All graph node labels and structure are
   researcher-authored; no vendor source, Help prose, or embedded artwork is reproduced.
3. **Amount and substantiality.** Exactly three chronological native-scale 182 × 89
   action-boundary crops from one recorded `Border` edit, assembled into a 2.90-second
   edited loop (`90` / `85` / `115` cs). The identical crop retains only the lower edit
   menu rows and enough of the synthetic tree to compare the unboxed and boxed `ROOT`
   with its adjacent edges. It omits the prompt window, cursor, boot text, Medley logo,
   desktop, other windows, launch, and closure, with no overlays, annotation,
   interpolation, or duplicate active static embed of the boxed result.
4. **Market effect.** A brief, inert three-frame modal-edit clip cannot provide
   graph-editing capability, reusable font assets, a Medley distribution, or a manual,
   and instead teaches operation of the pinned distribution.

**Licenses, attribution, and limits.** Checked against the pinned
[Medley MIT license](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/LICENSE)
and separate
[Maiko permissive license](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/LICENSE),
local release evidence, and rendered frames with no contrary image-specific contractual
restriction identified; neither software notice is assumed to cover every rendered
pixel. Credit Interlisp.org, Xerox, Venue, John Sybalsky, and other historical
contributors and respective rights holders. No affiliation, endorsement, or sublicense
is implied; the GIF is excluded from repository-wide software and content licenses.
Reassess for any additional placement or new contract evidence. See
[capture and encoding provenance](assets/medley-screenshots/index.md#grapher-border-action-boundaries).

### Medley EDITBM seeded and stroke-and-erase grids

The native-scale [EDITBM seeded baseline](assets/medley-screenshots/editbm-seeded.png) and
[EDITBM stroke-and-erase](assets/medley-screenshots/editbm-stroke-and-erase.png) excerpts
are approved solely for one comparative placement in
[Transactional edit, commit, reopen, and abort](medley/bitmap-editor.md#transactional-edit-commit-reopen-and-abort)
under U.S. fair use (17 U.S.C. § 107) (no duplicate embedding in tours or other pages):

1. **Purpose and character.** The pair serves nonprofit technical scholarship beside the
   source analysis and bit-level guest oracle: the seeded baseline makes erasure (not merely
   pixel addition) directly checkable, while the edited still shows the resulting four-cell
   L and missing `(1,2)` seed alongside the unchanged `(13,6)` reference bit and
   synchronized 1:1 preview; the ordered action journal identifies the held left-button
   stroke and middle-button erase. The stills show only pre-**OK** endpoints; they do not by
   themselves establish pointer motion, **OK** commit, `EQ` return-object identity, or
   **Abort** rollback.
2. **Nature.** Both excerpts display chiefly functional interface elements—the `Bitmap Editor`
   title bar, magnified 16 × 8 working grid, gray margin, and 16 × 8 actual-size preview
   of a museum-authored monochrome bitmap—with historical bitmap typography and window
   framing incidental and no installed source, Help, manual prose, or third-party artwork.
3. **Amount and substantiality.** Two identically bounded, unscaled 266 × 162 native-scale
   crops (`266x162+705+239`) retain solely the compact editor window so the 1:1 preview,
   magnified grid, and unchanged `(13,6)` reference cell remain in register. Both omit the
   `EDITBMMENU` popup, desktop, Exec transcript, Medley logo, startup notices, and Help;
   no third frame or **Abort** pass image is approved here.
4. **Market effect.** Two static native-scale details of a 16 × 8 synthetic bitmap cannot
   provide an interactive pixel editor, simulate pointer semantics, supply reusable font
   assets, or substitute for Medley or its manuals.

**Licenses, attribution, and limits.** Checked against the pinned
[Medley license](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/LICENSE)
(MIT), the pinned
[Maiko license](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/LICENSE)
and [Maiko `NOTICE`](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/NOTICE)
(separate permissive terms), and the local release inventory; no contrary image-specific
contractual restriction was identified. Neither software notice is treated as blanket
clearance for every rendered pixel or bundled asset. Credit Interlisp.org, Xerox, Venue,
John Sybalsky, and other historical contributors and respective rights holders. No
affiliation or endorsement is implied; both PNGs are excluded from repository-wide
software and content licenses and grant no sublicense. Any changed use or new contract
evidence requires reassessment. See
[capture and crop provenance](assets/medley-screenshots/index.md#editbm-stroke-and-erase).

### Medley Rooms Amber Back Door retargeting

The native-scale [Rooms Amber Back Door before Blue](assets/medley-screenshots/rooms-amber-back-door-original.png)
and [Rooms Amber Back Door after returning from Blue](assets/medley-screenshots/rooms-amber-back-door-blue.png)
label-strip excerpts are approved solely for one comparative placement in
[What the guest demonstrated](medley/rooms-workflow.md#what-the-guest-demonstrated) under
U.S. fair use (17 U.S.C. § 107) (do not duplicate the earlier
[Rooms operations submenu](#medley-rooms-operations-menu) here or reuse these stills in
other pages without separate review; earlier larger door-pictogram candidates are not
approved):

1. **Purpose and character.** The pair supports comparative historical and behavioral
   analysis of Rooms's one-step Back Door retargeting: keeping `Amber`'s light fixed
   `Blue` door label visible at left as a simultaneous negative control beside the dark
   inverted Back Door label at right explains how two controls come to display the same
   destination name (`Blue`) after returning from `Blue`. The stills show only those
   rendered labels (`Blue` unchanged at left; inverted `Original` → `Blue` at right in
   `Amber`); the lower fixed `Original` door, route callback, traversal destination,
   materialized label query, shared window placement, and room membership rest on the
   ordered action journal, source, and guest TSV exports.
2. **Nature.** The strips consist chiefly of functional navigation labels (`Blue`,
   `Original`) and inverse-video state signaling on synthetic room names, with incidental
   bitmap lettering and desktop stipple; no door-panel pictogram, knob art, installed
   source, or manual prose is retained.
3. **Amount and substantiality.** Two identically bounded, unscaled 268 × 14 native-scale
   horizontal label strips (`268x14+720+296`, 3,752 pixels each) preserve the genuine
   horizontal separation and opposite contrast between the fixed `Blue` button and the
   retargeting Back Door without compositing (the central stipple is the real workspace
   gap). Both omit the lower fixed `Original` door, all door-panel and knob graphics, the
   `Amber` room banner, sentinel windows, Exec, Medley logo, prompt window, other rooms,
   Help, and manual prose; no third frame or shared-placement/room-local capture is
   approved here.
4. **Market effect.** Two narrow static 268 × 14 text strips cannot switch workspaces,
   operate Rooms, supply reusable door graphics or fonts, or substitute for Medley or the
   historical *ROOMS* manual.

**Licenses, attribution, and limits.** Checked against the pinned
[Medley license](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/LICENSE)
(MIT), the pinned
[Maiko license](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/LICENSE)
and [Maiko `NOTICE`](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/NOTICE),
the pinned [`ROOMS-BUTTONS`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/rooms/ROOMS-BUTTONS)
and [`ROOMS-INTERACTIVE`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/rooms/ROOMS-INTERACTIVE)
`All rights reserved` notices crediting Venue & Xerox Corporation, and the local release
inventory. Copyright reservation is neither a license grant nor an identified contractual
bar for this narrow evidentiary placement, and this review does not treat software notices
as blanket clearance over rendered pixels or claim redistribution permission for the
historical *ROOMS* manual. Credit Venue & Xerox Corporation for the Rooms notices,
together with Interlisp.org, Xerox, Venue, John Sybalsky, and other historical
contributors and respective rights holders. No affiliation or endorsement is implied; both
PNGs are excluded from repository-wide software and content licenses and grant no
sublicense. Any changed use or new contract evidence requires reassessment. See
[capture and crop provenance](assets/medley-screenshots/index.md#rooms-amber-back-door).

### Medley MasterScope Browser stale and redrawn call paths

The native-scale [MasterScope Browser stale stippled graph](assets/medley-screenshots/masterscope-browser-stale.png)
and [MasterScope Browser redrawn graph](assets/medley-screenshots/masterscope-browser-redrawn.png)
excerpts are approved solely for one comparative placement in
[Graphical path browser: invalidation and click-to-redraw](medley/program-analysis.md#graphical-path-browser-invalidation-and-click-to-redraw)
under U.S. fair use (17 U.S.C. § 107) (distinct from the textual Exec transcript in
[Medley MasterScope refreshed callers](#medley-masterscope-refreshed-callers)):

1. **Purpose and character.** The pair documents Browser's visible invalidation and
   click-to-redraw contrast on the pinned `full.sysout` + `BROWSER.LCOM` build: redefining
   synthetic `DD-MID` overlays dense stipple across the stale `DD-ROOT`—`DD-MID`—`DD-OLD`
   graph (captured pre-hover), and a held left click in the blank interior clears the
   stipple and redraws `DD-ROOT`—`DD-MID`—`DD-NEW`. The stills depict those two visible
   endpoints only; hover non-refresh, same-window and replacement-graph identity, outgoing
   adjacency, button callbacks, timing, and omission of a second `SHOW PATHS` or `ANALYZE`
   rest on the ordered action journal and guest exports. Because `DD-OLD` has low contrast
   beneath the native stipple, the prose names the label without altering or enhancing the
   image.
2. **Nature.** Both crops show predominantly functional synthetic call-graph labels
   (`DD-ROOT`, `DD-MID`, `DD-OLD`, `DD-NEW`), plain connecting lines without arrowheads,
   and a short window title (`PATHS FROM DD-ROOT`), with historical bitmap typography,
   framing, and stipple incidental and no vendor source, Help, or manual prose.
3. **Amount and substantiality.** Two identically bounded, unscaled 197 × 82 native-scale
   crops (`197x82+680+380`) retain only the single Browser window, keeping the title bar
   and blank interior so the unchanged window frame and stipple-to-clear transition remain
   legible. Both omit Exec, the synthetic definitions, the transient `TTY window for MOUSE`,
   the Medley logo, startup notices, Help, and surrounding desktop; placement, initial
   unstippled, and hover frames are not approved here.
4. **Market effect.** Two tiny static views of a three-node synthetic call path cannot
   analyze Lisp code, operate Browser or Grapher, supply reusable fonts, or substitute for
   Medley, its manuals, or its source.

**Licenses, attribution, and limits.** Checked against the pinned
[Medley license](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/LICENSE)
(MIT), the pinned
[Maiko license](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/LICENSE)
and [Maiko `NOTICE`](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/NOTICE),
and the local release inventory; no contrary image-specific contractual restriction was
identified, without treating software notices as blanket clearance for rendered pixels.
Credit Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders. No affiliation or endorsement is implied; both PNGs are excluded
from repository-wide software and content licenses and grant no sublicense. Any changed
use or new contract evidence requires reassessment. See
[capture and crop provenance](assets/medley-screenshots/index.md#masterscope-browser-redraw).

### Medley FileBrowser See read-only viewer after metrics restoration

The native-scale [FileBrowser See read-only viewer excerpt](assets/medley-screenshots/filebrowser-see-readonly-after-restore.png)
is approved solely for one embedded placement in
[Paired native See test with one private Courier metrics file](medley/filebrowser-see.md#paired-native-see-test-with-one-private-courier-metrics-file)
under U.S. fair use (17 U.S.C. § 107) (complementing, without duplicating, the earlier
stock failure diagnostic in
[Medley FileBrowser See font error](#medley-filebrowser-see-font-error)):

1. **Purpose and character.** The excerpt provides bounded positive runtime evidence for
   the private-Courier treatment arm: the unpatched native **See** button opened a real
   native read-only TEdit viewer (`See {DSK}<state>see-input>witness.txt;1`) displaying
   both synthetic lines, and after restoring `FONTDIRECTORIES`, pressing `x` inside the
   already-open viewer printed `Text is read only--aborted` in its attached prompt. The
   temporary private-Courier override and subsequent `FONTDIRECTORIES` restoration rest on
   the recorded action journal and guest exports rather than these pixels alone; the still
   does not establish that a fresh post-restore **See** click succeeds, that font caches
   were cleared, or that the stock archive or configuration is repaired.
2. **Nature.** The visible content consists of a one-line functional read-only diagnostic,
   a guest-local synthetic pathname in the title bar (`{DSK}<state>see-input>witness.txt;1`,
   containing no host path or private data), and two short museum-authored ASCII lines
   (`MUSEUM: read-only witness` / `Second ASCII line.`), with bitmap typography incidental
   and no font file, metric payload, installed source, or manual text distributed.
3. **Amount and substantiality.** One unscaled 256 × 72 contiguous native-scale crop
   (`256x72+406+608`) retains only the attached prompt diagnostic, full title string, and
   both synthetic text lines, omitting the blank right half of the 514-pixel-wide viewer
   (including its right border), FileBrowser, the placement prompt, Exec, Medley logo,
   desktop, and Help. The matched stock control capture (`0002-stock-error.png`), placement
   frame, and pre-restore viewer frame are not approved here.
4. **Market effect.** A small static viewer excerpt of two synthetic lines cannot perform
   FileBrowser **See**, display or edit arbitrary files, supply Courier font metrics or
   reusable fonts, or substitute for Medley or its manuals.

**Licenses, attribution, and limits.** Checked against the pinned
[Medley license](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/LICENSE)
(MIT), the pinned
[Maiko license](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/LICENSE)
and [Maiko `NOTICE`](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/NOTICE),
and the local release inventory; no contrary image-specific contractual restriction was
identified. Neither software notice is treated as blanket clearance for rendered pixels or
redistribution permission for the upstream Courier metrics file (which is not distributed
here). Credit Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors
and respective rights holders. No affiliation or endorsement is implied; the PNG is
excluded from repository-wide software and content licenses and grants no sublicense. Any
changed use or new contract evidence requires reassessment. See
[capture and crop provenance](assets/medley-screenshots/index.md#filebrowser-see-readonly-after-restore).

### CADR and Genera captures

The following System 303 captures passed review and are published in the
[curated CADR screenshot catalog](assets/mit-cadr-screenshots/index.md):

| Curated capture | Documentary purpose | Conclusion |
| --- | --- | --- |
| `zmacs-lisp-buffer.png` | Shows the fresh Zmacs Lisp buffer and its mode line after evaluating `(ED T)` | Publish beside analysis of editor entry and initial mode |
| `zwei-help-menu.png` | Shows the result of pressing `Help` twice and the live self-documentation dispatcher | Publish only beside analysis of that dispatcher; do not reuse as a general help-text extract |
| `zmacs-text-mode.png` | Shows the mode-line result of invoking `Meta-X Text Mode` | Publish beside the mode-transition analysis |
| `zmacs-lisp-mode.png` | Shows the mode line after invoking `Meta-X Lisp Mode` | Publish beside the mode-transition analysis |
| `emergency-break-cold-load-evaluation.png` | Shows the degraded cold-load-stream breakpoint accepting the researcher-entered form `(+ 40 2)` and printing `42` over the saved listener display | Publish only beside analysis of the independent recovery console and the present harness limitation; do not reuse as a generic Lisp Machine illustration |
| `lisp-listener-multiple-values.png` | Shows the Listener printing the two values of the researcher-entered form `(values 7 8)` | Publish beside analysis of Listener evaluation and multiple-value display |
| `system-menu.png` | Shows the live three-column System Menu and its functional window-management labels | Publish beside analysis that cross-checks the observed menu against the pinned implementation |
| `inspector-list.png` | Shows the Inspector displaying the researcher-created list `'(museum listener inspector peek)` | Publish beside analysis of Inspector layout, history, and object presentation; do not generalize the synthetic object to other inspected types |
| `peek-processes.png` | Shows Peek's live Active Processes table without opening or operating a destructive action menu | Publish beside analysis of Peek's process-monitoring mode and source-defined columns |
| `screen-editor-menu.png` | Shows the complete 15-item live Screen Editor menu and operation-specific pointer documentation without applying a geometry change | Publish beside the release/source comparison of Screen Editor controls; do not reuse as a generic CADR illustration |
| `describe-flavor-lisp-listener.png` | Shows the first page of Zmacs's source-grounded `Describe Flavor` report for the system's own `TV:LISP-LISTENER` flavor, including component order, state, methods, and pagination | Publish beside the object-system inspection analysis; do not present the first page as a complete dump or reuse it as a generic CADR illustration |
| `error-handler-dynamic-choices.png` | Shows a researcher-created condition in the ordinary Error Handler together with its live context and dynamically computed proceed choices | Publish beside debugger analysis; the synthetic error does not authorize publication of unrelated debugger sessions or user data |
| `window-error-handler.png` | Shows the independent window-oriented Error Handler and its functional proceed interface for a second synthetic condition | Publish only for comparison with the ordinary handler and source-defined window behavior |
| `trace-step-and-who-calls.png` | Shows trace output, entry into and exit from Step, and a `Who Calls` result for researcher-defined functions | Publish beside analysis of the three tools; do not generalize the one call-analysis result to completeness across compiled and interpreted code |
| `compiler-macroexpand-disassembly.png` | Shows compilation, result `81`, a one-step macroexpansion, and CADR disassembly for one researcher-written function | Publish beside the cross-system runtime/compiler analysis; no installed source, Help prose, manual text, or user data is displayed |
| `network-service-registry.png` | Shows the exact thirteen-contact System 303 Chaos registry, two security-sensitive gate values, and six function-presence results without invoking a service | Publish only beside analysis of the service inventory, defaults, and load-band boundary; the screen does not authorize service access, network bridging, or publication of real peer responses |
| `spacewar-game.png` | Shows the complete live Spacewar playfield after loading the public source and public `SHIP` sprite font, with both ships and the central sun | Publish only beside the source/runtime game analysis; the 768-by-770 crop removes an unrelated debugger and retains no source listing, Help prose, manual text, or proprietary Genera material |
| `doctor-conversation.png` | Shows three responses from public CADR DOCTOR source to researcher-written statements about computer preservation and history | Publish only beside the source/runtime conversational analysis; no private conversation, substantial script corpus, manual prose, or licensed Genera material is displayed |
| `qix-live.png` | Shows the public CADR `NQIX` implementation's evolving XOR line trail in the full Listener interior | Publish only beside analysis of QIX and the HACKS suite; the single functional state is not a general screenshot gallery or evidence that the other hardware-, color-, data-, or service-dependent demos ran |
| `edit-buffers.png` | Shows the initial System 303 Edit Buffers list, four action columns, two session-local buffer names, and read-only mode line | Publish beside the D06 architecture and compatibility analysis; do not infer the later mark transitions, `U` defect, destructive effects, or Dired behavior from the image |

The corresponding Genera review covered local sessions `zmacs-research`,
`core-dossiers-20260718`, `layout-tools-20260718`,
`debuggers-d12-genera-20260718`, `d06-d07-genera-20260718`,
`flavors-d16-genera-20260718`, `d13-analysis-genera-20260718`,
`zmail-d08-genera-20260718`, `d11-presentation-inspector-20260718`, and
`d09-converse-notifications-genera-20260718`, `d20-namespace-editor`,
`d22-runtime-compiler-genera-20260718`, and
`d28-d29-ui-clim-20260718`, and `d35-hardcopy-20260718`, with the
generation numbers recorded in the asset catalog, plus
`d46-network-services-genera-20260718`, generation 2, and
`d04-emergency-break-publication-20260719`, generation 1, and
`d06-edit-buffers-genera-20260719`, generation 1, plus
`ink-face-20260726`, generation 1. The first sessions were
captured on 2026-07-18 and the D04 and D06 sessions on 2026-07-19 from the same
identified Genera 8.5 world; the character-style session used that same identified
world on 2026-07-26. This earlier set of thirty-three screens passed review
for publication in the
[curated Genera screenshot catalog](assets/genera-screenshots/index.md). The
separately reviewed D10 Terminal capture and the 2026-07-26 character-style prompt
bring the current catalog total to thirty-five:

| Curated capture | Documentary purpose | Conclusion |
| --- | --- | --- |
| `zmacs-editor-menu.png` | Shows the editor's short functional menu while the right button is held | Publish beside analysis of the editor menu |
| `zmacs-help-dispatcher.png` | Shows that host `F12` reached the Help dispatcher in this harness | Publish beside the harness-bounded Help observation; do not present `F12` as a Symbolics-keyboard fact |
| `zmacs-two-window-layout.png` | Shows the two-pane result of `Control-X 3` and the new lower buffer | Publish beside analysis of window splitting |
| `zmacs-list-buffers.png` | Shows the presentation-oriented List Buffers typeout report and its new/non-file-buffer legend | Publish beside analysis of buffer reporting; do not relabel it as Edit Buffers |
| `zmacs-list-buffers-pointer-documentation.png` | Shows generic bottom-line mouse documentation while List Buffers is visible | Publish only beside the corrected analysis; it does not prove a row-presentation hit or buffer-specific operation |
| `zmacs-list-buffers-generic-operation-menu.png` | Shows a generic Operation menu while List Buffers is displayed | Publish only for the observed context; the image does not prove a row presentation or buffer-specific menu owner |
| `dynamic-lisp-listener-multiple-values.png` | Shows the Listener printing two values from the researcher-entered form `(values 17 23)` | Publish beside analysis of Listener evaluation and multiple-value display; the startup notice is incidental context, not the publication purpose |
| `system-menu.png` | Shows the observed three-column System Menu and its short functional labels | Publish beside the source/runtime menu comparison; the startup notice is incidental context, not the publication purpose |
| `emergency-break-arithmetic-evaluation.png` | Shows the separately targeted cold-load client identifying Emergency Break and the cold-load breakpoint, then evaluating the researcher-entered form `(+ 40 2)` to `42` | Publish only beside the D04 recovery-console analysis and specification; do not reuse as a generic Genera or Lisp Machine illustration |
| `inspector-list.png` | Shows the Inspector displaying the project-owned probe `'(alpha (beta . gamma) #(1 2 3))` | Publish beside analysis of Inspector panes, history, and the observed menu discrepancy; no licensed source is displayed |
| `peek-processes.png` | Shows Peek's live process and timer headings without exposing a Help screen or choosing a process operation | Publish beside analysis of the Processes mode and the source-defined table structure |
| `frame-up-split-layout.png` | Shows the researcher-created two-pane Frame-Up model and short Command Processor transcript after splitting the default pane | Publish beside the source/manual analysis of Frame-Up's pane model and horizontal-split semantics, including the Dynamic Windows program-framework analysis; no licensed source or Help prose is displayed |
| `debugger-dynamic-choices.png` | Shows the ordinary Debugger for a researcher-created condition, its selected frame, two condition-specific restart choices before any proceed operation, and the surrounding Listener's ragged top border with straight side edges | Publish beside the condition-system and Debugger analysis or the source-grounded Dynamic Windows ragged-border analysis; do not reuse as a generic error or Genera illustration |
| `display-debugger-layout.png` | Shows the pane-oriented Display Debugger after the article's explicitly documented internal-entry caveat, with the retained synthetic condition and functional pane arrangement | Publish only beside that caveated layout analysis; do not present the nested history-pane condition as normal supported entry behavior |
| `screen-editor-menu.png` | Shows the complete functional Screen Editor menu reached from the live System Menu before exiting without a geometry change | Publish beside the source/runtime Screen Editor comparison; do not treat it as a reusable Genera menu gallery image |
| `document-examiner-initial.png` | Shows the sparse initial Standard Document Examiner frame, six functional surfaces, short document-family titles, and eight-item menu before Help prose is requested | Publish beside layout and command-surface analysis; richer Help and candidate screens remain untracked |
| `flavor-examiner-three-result-history.png` | Shows three nonmutating inspections of `DW:PROGRAM-FRAME` retained in the Flavor Examiner's source-defined history rotation | Publish beside object-system analysis; do not present the displayed result panes as a complete source or definition dump |
| `clos-standard-object-superclasses.png` | Shows the short result of the separate CLOS superclass command for `CLOS:STANDARD-OBJECT` | Publish beside the Flavors/CLOS boundary analysis; the three-line result is functional evidence, not a class-library extract |
| `trace-and-step-entry.png` | Shows trace entry/exit and the live Step `Eval:` prompt for researcher-owned functions, retaining initial empty breakpoint and callers-mode observations | Publish beside the trace/Stepper integration analysis; do not infer undocumented key behavior from the image |
| `zmail-reader-empty.png` | Shows the empty live Zmail summary/message layout, 20-cell main menu, and three short operational hints after local login, without displaying user mail | Publish beside analysis of the reader architecture and live entry path; the short hints supply necessary functional context and do not authorize publication of message content or fuller Help prose |
| `zmacs-text-mail-template.png` | Shows a blank Zmacs Text Mail template, body separator, and mode line, without a recipient or message body | Publish beside analysis distinguishing the embedded composition mode from the Zmail reader; do not use it as a mail-content illustration |
| `presentation-inspector-integer.png` | Shows the Presentation Inspector's three functional surfaces, complete ten-command menu, copied contexts, and researcher-entered integer `42` | Publish beside analysis of the frame architecture, invocation, and lifecycle; the synthetic object does not authorize unrelated inspection sessions |
| `presentation-inspector-handler-report.png` | Shows the first live all-presentations report page for the synthetic integer, including effective priorities, gestures, menus, and categorized handler candidates | Publish beside the Presentation Inspector or Dynamic Windows handler-matching analysis; do not present it as a general handler database extract or publish the exploratory report sequence |
| `converse-empty.png` | Shows a fresh Converse editor containing only its functional `To:` template, structural separator, scrollbar, and short send/exit mode-line summary | Publish beside analysis of Converse's editor model and entry state; the blank form does not authorize publication of real conversations, addresses, or substantial local Help prose |
| `notifications-synthetic-record.png` | Shows the separate Notifications title/typeout/menu frame containing one researcher-authored `TV:NOTIFY` record | Publish beside analysis of central notification retention and the viewer boundary; do not use it as permission to publish real system, user, network, or service notifications |
| `namespace-editor-empty.png` | Shows the Namespace Editor's empty-object frame, prompt, pane division, and complete thirteen-command menu without any configured object or site data | Publish beside the source/manual analysis of the frame and command surface; do not use it as permission to publish configured namespace records or fuller Help prose |
| `compiler-macroexpand-disassembly.png` | Shows the interpreted-to-compiled transition, result `81`, Common Lisp macroexpansion, and Ivory disassembly for one researcher-written function | Publish beside the compiler comparison; the synthetic form and functional output do not authorize publication of licensed source listings |
| `lisp-context-gc-status.png` | Shows read-only language-context and garbage-collector status, including clearly volatile counts and capacities | Publish beside the runtime architecture analysis; do not generalize the measured values into release constants or use the screen as a decorative system-status image |
| `accepting-values-gc-options.png` | Shows the live typed GC-options form with operational choices, current volatile values, a pointer over its printed Abort presentation, and the resulting context-sensitive mouse documentation | Publish only beside the Dynamic Windows analysis of Accepting Values, typed fields, presentations, redisplay, and abort behavior; do not treat current settings as release defaults or reuse the screen as a general configuration guide |
| `hardcopy-file-options.png` | Shows the complete typed Hardcopy File form and the exact six live format choices while no printer or request is selected | Publish the cropped form only beside analysis of the Hardcopy command and live registry; do not infer successful printer configuration or output from unsubmitted defaults |
| `screen-hardcopy-options.png` | Shows the complete Screen hardcopy option form, including capture sources, cursor inclusion, destination, announcement, and shutter-trigger controls | Publish the cropped form only beside Function-Q analysis; do not infer that a capture, file write, or printer submission occurred |
| `network-service-registry-disabled.png` | Shows a researcher-entered read-only report of server policy, 47 core registrations, and selected registered/enabled pairs, all disabled, with optional Domain and Site-NAMES contacts absent | Publish only beside analysis of service registration, enablement, and the base-world load boundary; no service output, configured site data, installed Help, or network transaction is shown |
| `zmacs-edit-buffers-marked-delete.png` | Shows the true Edit Buffers application after exact recorded `Control-X Control-Shift-B` input and the visible `D` action produced by lowercase `d` | Publish beside D06 analysis of Edit Buffers' row/action model; no deletion was executed, and the image does not establish `Abort`, List Buffers, Dired, or source-to-world identity |
| `zmacs-character-style-prompt.png` | Shows a sparse Zmacs buffer containing researcher-authored text and the live `Change style of character to [default NIL.NIL.NIL]:` prompt | Publish only beside analysis of the semantic character-style system and its editor customization path; it does not establish completion choices, a successful style mutation, font identity, or general Genera appearance |

These screens contain functional interface layout, short labels, status
information, blank forms, and researcher-entered text. Genera captures that retain startup context also
contain the short release copyright and unconfigured-site notices that the world
displayed before the documented interaction; those notices are retained because
the surrounding Listener and menu geometry is part of the runtime evidence, not
to republish the notices as standalone text. The Genera Emergency Break capture
instead contains only a short cold-load-stream announcement, package and breakpoint
status, one recovery instruction, and the researcher-entered arithmetic probe needed
to identify and verify the recovery path. They do
not reproduce source files, fonts, a manual chapter, a demonstration image, or a
useful substitute for the software. These reviewed complete states are the minimum
needed to distinguish Zmail from Zwei Mail mode, to establish both the Presentation
Inspector frame and the report whose implementation the article analyzes, and to
distinguish blank Converse from a Notifications history containing controlled
research input, to establish the Namespace Editor's real empty-object layout
without exposing site data, to compare actual compiler output and read-only
runtime state without showing licensed source, to establish the live typed-form
and presentation-sensitive abort behavior of Accepting Values, and to verify the
Hardcopy registries and option structure without reproducing the unrelated Listener
or exploratory Debugger, and to distinguish a registered service from an enabled
one without publishing any request or response. Their reviewed raw
source names and exact hashes are retained in the
curated catalog.

The Genera full-Help and command-list captures were not approved as a bulk
publication set. A particular screen containing more installed explanatory
prose can still receive a separate review when the prose itself is necessary to
an article's analysis, but convenience or visual interest is not enough.

### Character-style prompt reviewed 2026-07-26

The exact `zmacs-character-style-prompt.png` capture was reviewed for
[Inks, faces, and character styles in Symbolics
Genera](genera/inks-faces-and-character-styles.md). Its purpose is scholarly and
transformative: it makes the source-derived distinction between semantic styles and
concrete fonts checkable against one live editor state. The display is predominantly
functional—a blank editor surface, one researcher-written test line, a mode line,
and a short generated prompt—and contains no source, manual or Help prose, extracted
font sheet, artwork, or user data. One full client frame is used because the editor,
prompt, mode line, and who-line relationship are the visible claim; no interaction
sequence or gallery is published. The image cannot substitute for Genera, its
licensed media, documentation, font assets, or editor functionality. All four
section 107 factors therefore support this limited use. This conclusion does not
approve the other raw captures from the session or decorative reuse.

### Reimplementation-specification reuse reviewed 2026-07-19

The exact `lisp-listener-multiple-values.png` and
`dynamic-lisp-listener-multiple-values.png` files were separately reassessed for
the [Lisp Listeners and editable input reimplementation specification](lisp-listeners-reimplementation-specification.md).
That page uses one frame from each system beside narrower analysis of the visible
Listener regions, input cursor, value-line ordering, and release-specific window
substrate. It adds no pixels, source, Help prose, or decorative use. The two frames
are the minimum needed to make the cross-release visual contract checkable and do
not substitute for either system. The capture-specific conclusions above therefore
support this additional scholarly use. This paragraph approves no other screenshot
for specification reuse.

### Program-selection specification reuse reviewed 2026-07-19

The exact CADR and Genera `system-menu.png` files were separately reassessed for the
[program selection, activities, and window management reimplementation
specification](program-selection-activities-and-window-management-reimplementation-specification.md).
That page uses one sparse frame from each system to compare the visible displayed
menu state: placement, three-column organization, labels, current item box, and
bottom pointer documentation. The Genera frame additionally establishes its title,
border, and drop shadow; those features are not attributed to the CADR frame. The
surrounding startup and Listener text is incidental context. The reuse adds no
pixels, source, Help prose, or decorative use. The images do not establish the
invocation gesture, target-window or registry identity, registry dynamism,
selection/reuse/create order, callback order, destructive-operation results, or
layout identity and persistence; those claims remain action-log-, source-, or
runtime-trace-grounded. These two exact frames are the minimum reviewed images needed
to make the release-specific visual contract checkable. This paragraph approves no
other screenshot for specification reuse.

### Interface style-guide reuse reviewed 2026-07-26

The exact CADR and Genera `system-menu.png` files and the exact Genera
`accepting-values-gc-options.png` file were separately reassessed for the
[CADR and Genera interface style guide](cadr-and-genera-interface-style-guide.md).
The guide uses the two System Menu frames for direct cross-system criticism of
visible typography, popup density, columns, current-item outlines, frame/status
relationships, and the release-specific absence or presence of a hard lower-right
shadow. It uses the Accepting Values frame to make the source-grounded Genera form
language—textual grouping, indentation, inline alternatives, face changes, printed
actions, and stable pointer documentation—visually checkable. The current GC values
are explicitly excluded from the claim.

No new pixels, crop, interaction sequence, source, Help prose, manual text, artwork,
or extracted font asset is added. These three sparse functional frames are the
minimum needed for the article's comparison; the surrounding Listener and startup
text is incidental context. The images cannot substitute for the systems, font
packages, documentation, or operational UI. Their use is analytical and
instructional rather than decorative: the guide expressly forbids treating them as
templates, wallpapers, or a general gallery. The capture-specific conclusions above
therefore support this additional scholarly use. This paragraph approves no other
screenshot or reuse.

### D03 Screen Editor and Frame-Up specification reuse reviewed 2026-07-19

The exact CADR `screen-editor-menu.png`, Genera `screen-editor-menu.png`, and Genera
`frame-up-split-layout.png` files were separately reassessed for the
[Screen Editor and Frame-Up layout design reimplementation
specification](screen-editor-and-frame-up-layout-design-reimplementation-specification.md).
That page uses the two menu frames only to constrain the visible release-specific
operation inventories, ordering, label/styling, current item, short pointer
documentation, and surrounding-screen relationship. It uses the Frame-Up frame only
to constrain the researcher-created two-display-pane model, pane labels, horizontal
divider, short typed command transcript, and title/display/interactor/menu regions.

The reuse adds no pixels, source listing, extracted Help, or decorative gallery use.
The images do not establish input dispatch, raw button precedence, object identity,
snapshot freshness, geometry algorithms, mutation, Undo, cleanup, presentation-menu
contents, generated forms, Preview, or source-to-world/build identity; those claims
remain source-, action-log-, trace-, or explicit-oracle-grounded. These three exact
frames are the minimum reviewed images needed to make the D03 cross-release visual
contract checkable. This paragraph approves no other screenshot for specification
reuse.

### D04 Emergency Break specification and Genera capture reviewed 2026-07-19

The exact Genera `emergency-break-arithmetic-evaluation.png` file was reviewed for
the first time, and the already-published CADR
`emergency-break-cold-load-evaluation.png` file was separately reassessed for the
[Emergency Break and degraded interaction paths reimplementation
specification](emergency-break-and-degraded-interaction-paths-reimplementation-specification.md).
The following four-factor conclusion is specific to those exact files on that D04
page.

1. **Purpose and character.** The D04 specification uses one observed recovery
   frame from each runtime-observed system profile to criticize and explain how
   interaction changes when the ordinary window substrate is unavailable. The
   Genera frame verifies the separate cold-load client, Emergency Break and
   breakpoint identity, cold-stream Break evaluation protocol, and
   researcher-entered arithmetic result. The CADR frame verifies the materially
   different primitive overlay and saved-listener relationship, including the
   documented runtime limitation on Resume delivery.
   This nonprofit historical and compatibility-analysis purpose is evidentiary, not
   decorative or a substitute user interface. This factor strongly favors the two
   reviewed uses.
2. **Nature of the displayed work.** The Genera image is a sparse functional console:
   a short recovery heading, package and breakpoint status, one short operational
   instruction, the project-entered `(+ 40 2)` probe, `42`, a prompt, and otherwise
   blank space. It contains no artwork, source, font sheet, Help page, manual prose,
   user data, or third-party media. The CADR image likewise documents primitive
   recovery text and the same synthetic probe over the functional saved screen. This
   factor favors the reviewed uses, while recognizing that particular screen
   expression may still be copyrighted.
3. **Amount and substantiality.** D04 uses one still for each of its C303 and G85
   runtime-observed profiles; no C46 runtime image is claimed. The complete
   1024-by-768 Genera cold-load client is retained because its independent-client
   boundary, position of the small text region, and overwhelming blank area are part
   of the visual contract; nearly all pixels are empty and cropping to the text would
   erase that evidence. The one existing CADR frame is needed to show the contrasting
   overlay relationship. Neither image is part of a sequence or gallery, and the
   pair is a minute portion of two large interactive systems. This factor favors the
   reviewed uses.
4. **Effect on the market.** Neither still can execute a break loop, provide the
   licensed world or public load band, reproduce source or documentation, expose a
   command corpus, or replace any software or screenshot-licensing product. Their
   value comes from the surrounding provenance, source comparison, and conformance
   analysis. This factor strongly favors the reviewed uses.

On balance, the Genera image may be published and both exact images may be embedded
in D04 under this case-specific fair-use rationale. The approval adds no pixels or
licensed payloads, extends no repository license to either screen, and does not
approve either file as a generic illustration, any additional screenshot, richer
debugger or Help screens, or reuse outside the analyzed purpose.

### D05 editor-family specification reuse reviewed 2026-07-19

The exact CADR `zmacs-lisp-buffer.png`, `zwei-help-menu.png`,
`zmacs-text-mode.png`, and `zmacs-lisp-mode.png` files and the exact Genera
`zmacs-editor-menu.png`, `zmacs-help-dispatcher.png`, and
`zmacs-two-window-layout.png` files were separately reassessed
for the [EINE, ZWEI, and Zmacs editor-family reimplementation
specification](eine-zwei-and-zmacs-editor-family-reimplementation-specification.md).

The D05 page uses the four public-system observations to constrain initial editor
geometry, the staged Help state, and a mode transition. It uses the three Genera
observations to constrain the editor menu, Help state, and two-pane relationship.
The images sit beside source-grounded criticism and conformance requirements;
none is a decorative
illustration or operating substitute. The Help frames contain only the one
functional dispatcher state needed to identify the multistage interface, not a
navigable Help corpus.

Seven complete frames are proportionate because each supplies a distinct visual
state across two release profiles; D05 publishes no full or step-by-step
interaction sequence, EINE facsimile, source listing, font sheet, manual page,
or additional Genera output.
The frames cannot provide the editors, public band, licensed world, source, Help
database, keymap or presentation registry. Their market value derives from the
museum's provenance and analysis. On balance, the existing capture-specific
conclusions support these exact scholarly reuses.

The images establish only the visible anchors named on D05. They do not establish
source-to-band/world identity, hidden table or translator ownership, command
effects, complete Help prose, timing, undo, file mutation, exact fonts, or pixel
identity. This review approves no other D05 screenshot or generic reuse and
extends no project license to the screen displays.

### D06 Edit Buffers captures reviewed 2026-07-19

The exact CADR `edit-buffers.png` and Genera
`zmacs-edit-buffers-marked-delete.png` files were reviewed for the
[directory, difference, and buffer editors reimplementation
specification](directory-difference-and-buffer-editors-reimplementation-specification.md).
This conclusion is limited to those two files on that scholarly page and the
closely linked factual dossier.

1. **Purpose and character.** D06 uses one runtime observation from each selected
   runnable profile to criticize and explain a material implementation change:
   System 303 exposes four independent action columns, while Genera exposes one
   per-row action character. The images make that release-specific visual contract
   independently checkable beside source, manual, and conformance analysis. They
   are not decorative application portraits or operating substitutes. This factor
   strongly favors the reviewed use.
2. **Nature of the displayed work.** Both captures are sparse, predominantly
   functional editor states: a heading, synthetic or default buffer names, status
   columns, a cursor, scrollbar, mode line, and otherwise blank space. They contain
   no source listing, artwork, user file, configured site data, third-party media,
   font sheet, or Help/manual prose. This factor favors the reviewed use while
   recognizing possible copyright in particular screen expression.
3. **Amount and substantiality.** One complete client frame per runtime profile is
   needed to preserve the relationship among heading, row model, action columns,
   mode line, and surrounding blank editor geometry. D06 does not publish the CADR
   Help screen, Dired login prompts, later mark/defect sequence, the Genera unmarked
   baseline, or the post-alias diagnostic frame. Two stills are a minute portion of
   the interactive systems and are not a navigable sequence. This factor favors the
   reviewed use.
4. **Effect on the market.** The two stills cannot execute Edit Buffers, perform a
   buffer action, supply the public load band or licensed world, expose the binding
   tables, reproduce documentation, or substitute for any software or licensed
   publication. Their value comes from the museum's provenance and comparison.
   This factor strongly favors the reviewed use.

On balance, the two exact images may be published for this D06 evidentiary use.
The review does not approve the local CADR Help or `U`-defect captures, any Genera
List Buffers image as a substitute for Edit Buffers, a Dired login prompt as a
directory-listing illustration, destructive action execution, bulk reuse, or a
project license in either screen display. Pixels establish only the visible states;
input dispatch and the Genera `d` transition additionally rely on the recorded
action log, while the older CADR session remains explicitly intermediate evidence.

### D07 Help and Document Examiner captures reviewed 2026-07-19

The exact CADR `zwei-help-menu.png` and Genera `zmacs-help-dispatcher.png` and
`document-examiner-initial.png` files were separately reviewed for the
[Help, self-documentation, and Document Examiner reimplementation
specification](help-self-documentation-and-document-examiner-reimplementation-specification.md).
This conclusion is limited to those three files on that scholarly specification and
the [Help, self-documentation, and Document Examiner evidence dossier](help-self-documentation-and-document-examiner.md).

1. **Purpose and character.** D07 uses the two dispatcher images to compare the
   short, staged, release-specific editor Help surfaces with the source-defined
   effective trees, and the DEX image to make the Standard layout contract
   independently checkable. Each sits beside criticism of behavior manuals omit,
   provenance, nonclaims, and conformance tests. They are evidence, not decoration,
   advertising, operating substitutes, or a screenshot gallery. This factor
   strongly favors the reviewed use.
2. **Nature of the displayed work.** The frames are functional interface states:
   short dispatcher prompts, researcher-created or default editor content, sparse
   panes, candidates, labels, and menu items. They contain no source listing,
   artwork, third-party media, user data, font sheet, substantial Help/manual prose,
   or displayed Sage document body. This factor favors the reviewed use while
   recognizing possible copyright in screen expression and the licensed nature of
   the Genera runtime.
3. **Amount and substantiality.** One dispatcher frame per runnable profile is the
   minimum that preserves each complete staged choice surface; one Standard DEX
   frame is the minimum that preserves pane and menu relationships. The page does
   not publish a full interaction sequence, System/Terminal Help table, pop-up Help
   frame, Small DEX, computed DEX Help, search results, rich documentation, tutorial,
   source, or extracted payload. Three stills are a minute portion of two large
   interactive systems. This factor favors the reviewed use.
4. **Effect on the market.** The stills cannot execute a command, provide the CADR
   band or licensed Genera world, reproduce a manual or Sage corpus, expose complete
   bindings, substitute for software access, or replace a screenshot-licensing
   product. Their value arises from the museum's source/runtime comparison,
   provenance, and reconstruction tests. This factor strongly favors the reviewed
   use.

On balance, these three exact images may be published for this D07 evidentiary use.
The review does not approve physical F12 as a Symbolics-keyboard fact, hidden option
behavior, command effects, boxed DEX menu cells, the 950-pixel threshold, Small DEX,
the pop-up Help frame, optional commands, richer documentation screens, the local
System Help capture, bulk/generic reuse, or a project license in any screen display.
The public CADR and licensed Genera artifact boundaries remain separate.

### D08 ZMail and mail-composition captures reviewed 2026-07-19

The exact Genera `zmail-reader-empty.png` and
`zmacs-text-mail-template.png` files were separately reviewed for the
[ZMail and mail composition reimplementation
specification](zmail-and-mail-composition-reimplementation-specification.md).
This conclusion is limited to those two files on that exact scholarly page.

1. **Purpose and character.** D08 uses the empty reader to make the selected
   Genera 8.5 Zmail layout and menu contract checkable, and the blank Text Mail
   template to distinguish the separate Zmacs composition target from that reader.
   The images sit beside source/runtime comparison, implementation criticism,
   explicit nonclaims, and conformance tests. They are evidentiary research uses,
   not decoration, advertising, an operating interface, or a mail-content gallery.
   This factor strongly favors the reviewed use.
2. **Nature of the displayed work.** Both captures are sparse, predominantly
   functional interface states: empty panes, short labels and operational hints, a
   blank To/Subject form, a body separator, and a mode line. They display no mail
   message, recipient, source listing, artwork, third-party media, user data, font
   sheet, or substantial Help/manual prose. This factor favors the reviewed use
   while recognizing possible copyright in the particular screen expression and
   the proprietary nature of the Genera runtime.
3. **Amount and substantiality.** One complete 1200-by-900 state per target is the
   minimum that preserves the reader's pane/menu relationship and the distinct
   composition template and mode identity. D08 publishes no login, error, Help,
   mail-content, service-configuration, send, save, or transport-result sequence.
   The residual Zmail/dither region beside the Text Mail template is incidental and
   is not used to claim complete frame geometry. Two stills are a minute portion of
   the interactive system and are not a navigable substitute. This factor favors
   the reviewed use.
4. **Effect on the market.** The stills cannot read or send mail, execute commands,
   supply the licensed world or source, reproduce the Help or manual corpus, expose
   complete bindings, configure a site, or replace any software or screenshot-
   licensing product. Their value comes from the museum's provenance, comparison,
   and reconstruction tests. This factor strongly favors the reviewed use.

On balance, these two exact images may be published on the D08 specification for
the uses above. Pixels establish only the named visible relationships; entry,
`Control-X M` dispatch, internal ownership, state transitions, failure order, and
transport behavior rely on the recorded action log and source evidence or remain
named runtime oracles. This paragraph approves no other D08 screenshot, message
content, richer Help or error screen, interaction sequence, generic reuse, or
project license in either screen display, and it does not merge the licensed
Genera evidence boundary with public CADR or LM-3 materials.

### D09 Converse and Notifications captures reviewed 2026-07-19

The exact Genera `converse-empty.png` and
`notifications-synthetic-record.png` files were separately reviewed for the
[Converse, direct messages, and Notifications reimplementation
specification](converse-direct-messages-and-notifications-reimplementation-specification.md)
and its substantive historical evidence dossier, [Converse, direct messages, and
notifications on CADR and
Genera](converse-direct-messages-and-notifications.md). This conclusion is limited to
those two files on those two exact scholarly pages.

1. **Purpose and character.** The two D09 pages use the untouched Converse frame to
   make the selected Genera 8.5 editor entry state and structural layout checkable,
   and the Notifications frame to distinguish the separate retained-history viewer
   after a controlled `TV:NOTIFY` call. The images sit beside source/runtime
   comparison, implementation criticism, exact input and state contracts, nonclaims,
   and conformance tests. They are evidentiary research uses, not decoration,
   advertising, an operating chat interface, or a message gallery. This factor
   strongly favors the reviewed uses.
2. **Nature of the displayed work.** Both captures are sparse and predominantly
   functional. The first contains a blank `To:` template, structural separator,
   scrollbar, cursor, and short mode-line directions. The second contains a title,
   two-item functional menu, scrollbar, and one timestamped record whose substantive
   text was written by this museum. Neither shows a real address or conversation,
   source listing, artwork, third-party media, private data, font sheet, or
   substantial Help/manual prose. This factor favors the reviewed use while
   recognizing possible copyright in the particular screen expression and the
   proprietary nature of the Genera runtime.
3. **Amount and substantiality.** One complete 1200-by-900 state per visible D09
   application is the minimum that preserves the relationship among the panes,
   structural marks, menu, scrollbar, mode line, and surrounding blank space. D09
   publishes no login, Help, real message, reply, delivery, failure, notification
   pop-up, network, or interaction sequence. Two stills are a minute portion of the
   interactive system and are not a navigable substitute. This factor favors the
   reviewed use.
4. **Effect on the market.** The stills cannot send or receive a message, provide
   the licensed world or source, reproduce the Help or manual corpus, expose the
   binding tables or protocol, configure a peer, or replace any software or
   screenshot-licensing product. Their value comes from the museum's provenance,
   comparison, and reconstruction tests. This factor strongly favors the reviewed
   use.

On balance, these two exact images may be published on the D09 specification and
historical dossier for the uses above. Pixels establish only the named visible relationships and the
presence of the researcher-authored record; selection, command dispatch, retention,
delivery order, hidden object identity, polling, networking, and source-to-world
identity rely on the recorded action log and source evidence or remain named runtime
oracles. This paragraph approves no real message content, substantial Help, error or
pop-up screen, additional interaction state, generic reuse, or project license in
either screen display, and it does not merge the licensed Genera evidence boundary
with public CADR or LM-3 materials.

### D10 network-terminal captures reviewed 2026-07-19

The exact CADR `supdup-disconnected.png` and `telnet-disconnected.png` files and
Genera `terminal-disconnected.png` file were separately reviewed for the
[network terminal applications reimplementation
specification](network-terminal-applications-reimplementation-specification.md) and
the substantive historical dossier [SUPDUP, Telnet, and the Genera Terminal
program](network-terminal-applications.md). The Genera image was also reviewed for
its same limited evidentiary use in the normative [System 452.1 Terminal
companion](genera/terminal-bindings-protocols-and-simulators.md). This conclusion is
limited to those exact image-and-page combinations and to the caveated claims stated
there.

1. **Purpose and character.** D10 uses the two CADR images to show the distinct
   source-injected Supdup and static Telnet shell labels and their shared TV
   full-screen relationship while criticizing the mismatch among maintained source,
   compiled band, and obsolete System-key documentation. It uses the Genera image to
   establish the live/manual prompt discrepancy, initial label, scrollbar and chrome.
   The stills sit beside release profiles, source/runtime criticism, complete input
   and protocol contracts, failure semantics, nonclaims and conformance tests. They
   are evidentiary research uses, not decoration, advertising, a remote-login service
   or a terminal gallery. This factor strongly favors the reviewed uses.
2. **Nature of the displayed work.** All three frames are sparse and predominantly
   functional. The CADR images show blank white terminal surfaces, two short labels,
   the generic who-line, and a visible text cursor in the Telnet shell only. The
   Genera image adds one short functional host
   prompt, a scrollbar and label. None shows Help/manual prose, source, a peer
   transcript, credentials, artwork, third-party media, private data, a font sheet or
   a successful connection. This factor favors the reviewed use while recognizing
   possible copyright in the particular screen expression and the proprietary nature
   of the Genera runtime.
3. **Amount and substantiality.** One complete frame for each distinct shell is the
   minimum that preserves each terminal surface, bottom label and who-line, the
   Telnet shell's visible text cursor, and the Genera scrollbar/prompt relationships.
   D10 publishes no login exchange,
   Help, options panel, negotiation, remote output, error sequence, file transfer or
   interaction gallery. Three inert stills are a minute portion of the systems and
   cannot reproduce their interactive behavior. This factor favors the reviewed use.
4. **Effect on the market.** The stills cannot open a connection, emulate a terminal,
   provide the source/load band/VLOD/manual, reveal the binding or protocol tables,
   or replace any software or screenshot-licensing product. Their value comes from
   the museum's provenance, comparison and reconstruction analysis. This factor
   strongly favors publication.

On balance, these exact three images may be published on the D10 specification and
historical dossier for the uses above, and the exact Genera image may additionally
be published on the named normative Genera companion for the same bounded use. The
CADR images establish only explicitly
source-injected/static shell appearance; they do not establish clean application
loading, process startup, a host prompt, connection or source-to-band identity. The
Genera image establishes only the initial disconnected visible state. This review
approves no Help or options screen, connected peer content, error/debugger capture,
future interaction sequence, generic reuse, or project license in the displayed
material. MIT, LM-3, Symbolics and their contributors/rightsholders are identified
for historical attribution only; no affiliation or endorsement is implied.

### CLIM 72 native frame reviewed 2026-12-06

The selected `clim-native-frame.png` supports the observation that the shipped
Open Genera CLIM increment can create a native two-pane application and render
a rectangle and text from a museum-authored display function. Its publication is
limited to the [native frame probe](clim-2-on-genera.md#native-frame-probe-on-the-clim-increment).

1. **Purpose and character.** The crop illustrates an original research probe in
   a nonprofit preservation dossier. The code and surrounding analysis connect
   the observed layout and drawing to the selected CLIM implementation.
2. **Nature.** The screen contains the researcher's short label and rectangle,
   plus functional pane borders, scroll bars, and command prompts from licensed
   Genera and CLIM.
3. **Amount.** A single 320 × 160 crop contains both panes and their borders.
   It omits the unused main canvas and who-line. There is no vendor artwork,
   Help text, installed example content, source, or personal data.
4. **Market effect.** The crop provides evidence of a static drawing and frame
   layout. It supplies no runnable software, binaries, manual, or separately
   licensable asset.

The four factors support this limited fair-use publication. The Open Genera
notice and the separate license agreement it references have the evidence status
recorded below. The review found no capture-specific contract term in the
available media. Symbolics and Genera are identified for historical attribution
without implying endorsement. The image receives no repository software or prose
license. [Capture catalog](assets/genera-screenshots/#clim-72-native-frame-session)

## U.S. fair-use analysis

[17 U.S.C. section 107](https://uscode.house.gov/view.xhtml?edition=prelim&req=granuleid%3AUSC-prelim-title17-section107)
identifies criticism, comment, teaching, scholarship, and research as purposes
that may qualify as fair use and requires consideration of four nonexclusive
factors. No factor supplies a mechanical safe harbor.

### 1. Purpose and character

The museum uses each selected image to establish what a preserved system
actually displayed after a recorded interaction. The nearby prose explains the
behavior, the capture identifies the release-bounded observation, and the
image lets a reader verify details that source or manuals alone do not prove.
The reviewed publication is a free museum knowledge-base use: scholarly and
evidentiary rather than advertising, decoration, or a substitute user
interface.

This factor strongly favors the reviewed uses. In
[*Sony Computer Entertainment America v. Bleem*, 214 F.3d 1022](https://law.resource.org/pub/us/case/reporter/F3/214/214.F3d.1022.99-17137.html),
the Ninth Circuit vacated a preliminary injunction against actual videogame
screenshots used in commercial comparative advertising. Accurate captures were
needed to communicate what the software displayed, even in a less favorable
commercial setting. The Copyright Office provides a concise
[case summary](https://www.copyright.gov/fair-use/summaries/sonycomputer-bleem-9thcir2000.pdf).

The conclusion remains use-specific. In
[*Andy Warhol Foundation v. Goldsmith*](https://www.supremecourt.gov/opinions/22pdf/21-869_87ad.pdf),
the Supreme Court emphasized the purpose of the particular challenged use, not
new meaning in the abstract. That is why this policy requires a screenshot to
sit beside analysis of the exact historical or behavioral claim it supports.

### 2. Nature of the displayed work

A software screen can contain copyrightable text or artwork. It can also be
dominated by functional layout, methods of operation, short labels, status
fields, and researcher-entered text. Section
[102(b)](https://uscode.house.gov/view.xhtml?edition=prelim&req=granuleid%3AUSC-prelim-title17-section102)
does not extend copyright protection to a procedure, process, system, or method
of operation, although a particular expressive depiction can still be
protected.

The Copyright Office's
[Compendium, section 721.10](https://www.copyright.gov/comp3/chap700/ch700-literary-works.pdf),
recognizes potentially copyrightable screen text, artwork, and photographs but
also says registration should be refused where a screen-display claim rests
only on layout or format, blank forms, de minimis menus, or purely functional
elements. The reviewed application screens are primarily functional and factual.
The ZWEI Help dispatcher contains more authored prose, so this factor is less
favorable for that image, but the narrow analytical purpose remains strong.

### 3. Amount and substantiality

Most images reproduce one complete visible state because editor geometry, mode
lines, mouse documentation, menu placement, or surrounding context are part of
their evidence. Cropping those elements would impair those claims. The two
Hardcopy images make the opposite capture-specific judgment: only the complete
form is probative, so the unrelated underlying Listener and exploratory Debugger
were removed. The selected stills are nevertheless a minute part of large
interactive systems, and the site does not publish a navigable sequence or
comprehensive screen catalog.

This factor favors the reviewed set. *Sony v. Bleem* treated a handful of full
software screenshots as an insignificant portion of the interactive works.
The Second Circuit likewise found fair use when complete copyrighted posters
and tickets were reproduced at an appropriate scale as historical artifacts in
an explanatory history in
[*Bill Graham Archives v. Dorling Kindersley*, 448 F.3d 605](https://www.law.berkeley.edu/files/Bill_Graham_case.pdf).

### 4. Effect on the potential market

These stills cannot operate CADR or Genera and cannot replace a world image,
source tree, manual, font, help corpus, or other licensed product. Their value
comes from the museum's provenance and analysis. Publishing this small set does
not supply a substitute screenshot library or a substitute for licensing the
systems themselves.

This factor strongly favors publication. The conclusion does not depend on
copyright abandonment or on Symbolics material being public domain. The
repository continues to treat Genera as proprietary and keeps the world,
source, extracted payloads, and raw sessions local.

## CADR and Genera rights boundaries

The public System 46 source license does not automatically license every pixel
drawn by the later maintained LM-3 System 303 environment. The CADR selection
therefore relies on its capture-specific fair-use analysis, with the exact
source and runtime provenance recorded in the curated catalog. Conflicting or
subsystem-specific notices elsewhere in an LM-3 tree are not silently applied
to unrelated editor pixels, nor are they ignored when the displayed content
actually comes from that subsystem.

The inspected Open Genera media marks its software, data, and information as
proprietary and refers use and copying to a written license agreement that is
not present in the inspected release tree. This review does not infer public
domain status, ownership, or vendor permission from that absence. Fair use is a
limitation on U.S. copyright rights; a separately accepted purchase agreement
could present a contract question depending on its actual language and
applicable law. If such an agreement is located, review it rather than
inventing a restriction or assuming that a generic proprietary notice answers
the contract question.

The same copyright analysis applies to the reviewed Genera screenshots because
their publication purpose, amount, and lack of substitution are independent of
whether the running input was licensed. It does not authorize distribution of
the input itself.

## Publication policy

Before tracking a runtime screenshot:

1. Record the system, release, session, action sequence, capture time,
   dimensions, PNG hash, decoded-pixel hash, and shutdown or forced-stop state.
2. State the precise criticism, scholarship, research, or historical claim for
   which the image is needed. A decorative illustration is not enough.
3. Review the four section 107 factors for that image in that context. Permission
   is one possible basis, but a well-supported fair-use conclusion is also a
   valid copyright basis.
4. Publish only the number and extent needed. Retain the whole client screen
   when layout and context matter; otherwise crop unrelated host framing.
5. Put descriptive alt text and a nearby runtime-observation caption beside the
   analysis. Do not link a public page to an ignored build path.

All raw PNGs, sidecars, action logs, framebuffer dumps, disks, worlds,
credentials, and session state remain under the ignored computer-use build
trees. Copy only separately selected, reviewed images into the appropriate
curated asset directory, such as `docs/assets/mit-cadr-screenshots/`,
`docs/assets/genera-screenshots/`, or `docs/assets/medley-screenshots/`.

Curated screenshot files are excluded from any present or future blanket
software or content license for this repository unless an asset-specific notice
expressly says otherwise. Publication does not grant a sublicense in the
underlying interface or displayed software. The asset catalog should state
that boundary so downstream users do not mistake repository access for a
general reuse license.

### Runtime teaching animations

A guided-tour animation receives the same image- and use-specific review as a still,
plus review of the sequence itself. It must be either a continuous recording or
ordered action-boundary frames from one coherent harness interaction. Alternating
unrelated before and after stills is not a demonstration and must not be published
as one. A staged clip must not imply real-time timing or pointer motion that its
frames do not retain.

Preserve the source pixels and canvas; do not fractionally rescale bitmap fonts or
patterns. Record the session, actions, source-frame or raw-video identity, assembly
tool, frame timing, loop behavior, animation digest, and exact instructional claim.
An animation remains disallowed when it becomes a bulk gallery, reproduces
substantial Help or manual text, or functions as a decorative reel.

#### Coherent linear-tour interactions reviewed 2026-07-26

The corrected linear tours use **ten CADR** and **ten Genera** animations. CADR's
System-menu and QIX clips are continuous 10-frame-per-second recordings. The other
CADR clips and every Genera clip retain ordered action-boundary captures from one
named session. The previous Presentation Inspector and Frame-Up endpoint
alternations were removed; those sections use reviewed stills until their complete
interactions are re-recorded. There are no synthesized screens, annotations, crops,
resizing, or licensed manual/documentation pages.

The image- and use-specific conclusions are recorded in the
[CADR asset catalog](assets/mit-cadr-screenshots/index.md#tour-animation-identities)
and
[Genera asset catalog](assets/genera-screenshots/index.md#tour-animation-identities).
Those catalogs name the session, actions, exact instructional claim, byte count,
canvas, frame count, digest, builder, and sequence limitation for every loop.

The four-factor assessment remains bounded:

1. **Purpose and character:** each loop accompanies nonprofit historical
   explanation of a specific gesture, activity selection, context change, or
   recovery state. It is evidence inside a sequential lesson, not entertainment,
   decoration, or a substitute interface.
2. **Nature:** the selected screens are predominantly functional program,
   development-tool, menu, form, or diagnostic displays. The set excludes artwork,
   user documents, mail content, and substantial Help or Document Examiner prose.
3. **Amount:** staged clips use only the action boundaries needed to understand the
   transaction. Continuous clips use only a bounded launch, visible operation, and
   exit interval. The surrounding frame, mode line, pointer documentation, and pane
   relationship are retained where they are part of the claim.
4. **Market effect:** an inert runtime recording cannot execute a command,
   edit data, inspect a live object, connect to a service, recover a machine, or
   substitute for the software, world/load band, manuals, fonts, or licensed media.

This review does not authorize turning the source stills into arbitrary animations,
adding more frames without review, or extracting the GIFs as a decorative gallery.

#### HACKS, demonstrations, games, and examples

“Full” in the preservation corpus means one complete bounded demonstration:
invocation or start gate, enough ordinary operation to establish the program's
visible behavior, its documented user controls when relevant, and the real stop or
exit path. It does not mean an indefinitely long attract mode, every game state, or
a bulk recording of copyrighted prose or artwork. Each program still requires a
separate content and use review.

The 18-second [`qix-full.gif`](assets/mit-cadr-screenshots/qix-full.gif) is approved
beside the CADR HACKS analysis and guided tour. It shows the public maintained
`NQIX` implementation immediately after the action-recorded invocation, its
functional XOR line trail evolving, Space stopping the loop, and the Listener
returning. The immediate clear makes the typed form illegible in the continuous
frames; the claim is joined to the harness input record. The clip contains no third-party
artwork, user data, manual prose, or licensed Genera payload. Its entire bounded
interval is needed to distinguish an actual running raster algorithm from two
unrelated endpoint stills, and it cannot substitute for the source, emulator, or
interactive program.

No Genera HACKS animation is approved merely from a descriptor or catalog entry.
The current licensed world lacks the referenced source/media path, so those programs
must remain marked runtime-blocked until a real interaction can be reached and each
result reviewed.

## Exclusions and enhanced review

Do not use this policy to publish:

- bulk galleries, full interaction sequences, or decorative hero images;
- substantial manual, tutorial, Help, or Document Examiner prose except when a
  separately reviewed excerpt is necessary to the analysis;
- extracted fonts, font sheets, icons, pictures, scans, sprites, source code,
  documentation databases, or other recovered payloads relabeled as
  “screenshots”;
- third-party artwork, photographs, video, game content, user documents, or
  other material merely displayed inside the system without a separate review;
- credentials, personal or customer data, non-public hostnames or network details,
  license keys, confidential information, or trade secrets; or
- material subject to a known contractual restriction until that restriction
  has been assessed.

Trademarked names may identify the system and application accurately, but the
page and caption must not imply sponsorship or endorsement.

## Attribution and reassessment

Use a caption substantially like:

> Runtime observation: Zmacs on Genera 8.5 after invoking **List Buffers**,
> captured 2026-07-18. Underlying software and display material remain the
> property of their respective rightsholders; reproduced here for criticism,
> scholarship, and historical documentation under 17 U.S.C. section 107. No
> affiliation or endorsement is implied.

Attribution and a fair-use notice are not substitutes for the analysis, but
they make the repository's purpose and license boundary clear.

A rightsholder or depicted person may request reassessment through the
repository's [GitHub issue tracker](https://github.com/htayj/lisp-machine-container-museum/issues).
The request should identify the image, claimed work or interest, and requested
remedy. Preserve the research and provenance record, promptly reassess the
specific use, and correct attribution, crop, temporarily unpublish, or remove
the public asset when the documented basis is mistaken or the image exposes
material outside this policy. A good-faith reassessment process is not an
admission that the reviewed use infringes.

## Sources

- United States Code, [17 U.S.C. section 107](https://uscode.house.gov/view.xhtml?edition=prelim&req=granuleid%3AUSC-prelim-title17-section107),
  fair use, and [section 102](https://uscode.house.gov/view.xhtml?edition=prelim&req=granuleid%3AUSC-prelim-title17-section102),
  subject matter and functional exclusions; verified 2026-07-18.
- U.S. Copyright Office,
  [Fair Use Index](https://www.copyright.gov/fair-use/) and
  [*Sony Computer Entertainment America v. Bleem* summary](https://www.copyright.gov/fair-use/summaries/sonycomputer-bleem-9thcir2000.pdf);
  verified 2026-07-18.
- United States Court of Appeals for the Ninth Circuit,
  [*Sony Computer Entertainment America v. Bleem*, 214 F.3d 1022](https://law.resource.org/pub/us/case/reporter/F3/214/214.F3d.1022.99-17137.html),
  full opinion; verified 2026-07-18.
- United States Court of Appeals for the Second Circuit,
  [*Bill Graham Archives v. Dorling Kindersley*, 448 F.3d 605](https://www.law.berkeley.edu/files/Bill_Graham_case.pdf),
  full opinion, and the Copyright Office's
  [case summary](https://www.copyright.gov/fair-use/summaries/billgraham-dorling-2dcir2006.pdf);
  verified 2026-07-18.
- Supreme Court of the United States,
  [*Andy Warhol Foundation for the Visual Arts v. Goldsmith*, 598 U.S. 508](https://www.supremecourt.gov/opinions/22pdf/21-869_87ad.pdf);
  verified 2026-07-18.
- U.S. Copyright Office,
  [*Compendium of U.S. Copyright Office Practices*, chapter 700, section 721.10](https://www.copyright.gov/comp3/chap700/ch700-literary-works.pdf),
  computer programs and screen displays; verified 2026-07-18.

This is the museum's documented U.S. publication policy, not legal advice or a
claim of worldwide clearance. Reassess it if the publication context, selected
images, governing law, or known contractual evidence changes.

## Newly enabled applications

The December 6 review considered each crop below for the specific educational use in its application dossier. The first factor favors using observed behavior to test historical claims about what the preserved releases can do. Under the second factor these crops principally show functional interfaces, short diagnostic messages, and test results. Under the third factor each includes one state or result, limited to the portion needed to identify it. In particular the Macsyma crop ends before the registration instructions and machine identifier, the NS crop excludes the welcome artwork, and the XL1200 crop excludes the host emulator interface. The mail and namespace records use museum-created identities. Under the fourth factor these small observations cannot replace a working application, licensed world, source distribution, or manual. The existing notice and contract-evidence review, attribution, no-endorsement statement, and project-license exclusion apply. Macsyma identifies Macsyma Inc. and MIT in its runtime notice.

| Reviewed crop | Specific use supporting publication |
| --- | --- |
| [Concordia authoring frame](assets/genera-screenshots/concordia-authoring-frame.png) | Concordia opens an empty Zmacs authoring buffer beside Editor commands and Collected Record Names. Authoring and saving a document remain untested. |
| [Statice Browser before opening a database](assets/genera-screenshots/statice-browser-unopened.png) | The stock 8.5 Statice Browser offers Open Database and Query while Current Candidates and Queries are empty. |
| [Statice database reopened on XL1200](assets/genera-screenshots/statice-xl1200-reopen.png) | On the separate XL1200, the reopened bank example returns Museum with balance 10 alongside the three original sample accounts. |
| [Joshua and Jericho inference result](assets/genera-screenshots/jericho-grandparent-answer.png) | The Jericho grandparent example returns GRAMPS:ME through the stock Listener after Joshua and the example rules load. |
| [Macsyma activation prompt](assets/genera-screenshots/macsyma-password-prompt.png) | Macsyma 421.45 reaches its machine-password check. Algebra could not be exercised in this run. |
| [Schematic-NS interaction pane](assets/genera-screenshots/schematic-ns-interaction-error.png) | On the 8-bit display, Schematic-NS exposes Edit Schematic, but the interaction pane stops at the Chaos-address calculation before a design opens. |
| [CLIM Demo tile move](assets/genera-screenshots/clim-demo-tile-move.png) | In CLIM Demo, tile 15 has moved into the lower-right corner. The gap is now between 14 and 15. |
| [CLIM Tutorial puzzle move](assets/genera-screenshots/clim-tutorial-puzzle-move.png) | In the fifth compiled tutorial stage, a click on 14 moved two tiles. The gap now follows 13. |
| [CLIM Tutorial least-squares plot](assets/genera-screenshots/clim-tutorial-three-points.png) | The second least-squares tutorial displays three researcher-entered points. Fit Curve is available in the menu. The run verified point entry only. |
| [Symbolics C function result](assets/genera-screenshots/symbolics-c-result.png) | The Listener calls the compiled C function in C-USER and receives 42. |
| [Symbolics FORTRAN function result](assets/genera-screenshots/symbolics-fortran-result.png) | The compiled FORTRAN function MUSEUM42 returns 42 through the FTN-USER package. |
| [Symbolics Pascal program output](assets/genera-screenshots/symbolics-pascal-result.png) | PASCAL:EXECUTE runs MUSEUM42. The program prints 42 and the executor returns NIL. |
| [Who Calls lookup](assets/genera-screenshots/who-calls-verified-caller.png) | The Who Calls increment finds SI::WHO-CALLS among callers of the tested lookup function. |
| [Namespace Editor save confirmation](assets/genera-screenshots/namespace-curator-save.png) | The Namespace Editor confirms that the primary saved CURATOR in MUSEUM. The separate cold-boot lookup verifies persistence. |
| [Zmail delivery to CURATOR](assets/genera-screenshots/zmail-delivered-message.png) | Zmail reads one message from CURATOR’s private Unix mailbox. The synthetic subject and body carry the tag sent over SMTP. |
| [S-Record options file](assets/genera-screenshots/s-record-options-file-error.png) | The cropped file-error menu identifies the failed application lookup and available recovery choices. |

## XL1200 maintenance menu

The [maintenance dossier](genera/fsedit-and-file-system-maintenance.md#runtime-and-screenshot-status) uses one [menu crop](assets/genera-screenshots/xl1200-file-system-maintenance.png) to document the 8.3 launch route and compare its controls with the manual and the stock 8.5 registry. Its purpose is historical analysis. The work is a distributed proprietary interface, and the visible content consists of short functional control labels. Two rows from the initial frame suffice to establish membership, grouping and order. The crop excludes the desktop, file listings and user data. Those two rows cannot substitute for the program, its documentation or the disk. This use supports a U.S. fair-use conclusion under section 107. No contrary term was identified for this use. Symbolics and the respective rights holders retain their rights. No endorsement or project license applies. [Provenance](assets/genera-screenshots/index.md#xl1200-file-system-maintenance)

## XL1200 FSEdit directory menu

On December 6, 2026 the [application analysis](genera/fsedit-and-file-system-maintenance.md#tree-entry-and-contextual-menus-on-the-xl1200) compared the installed documentation with the menu actually offered after opening a directory. The specific scholarly purpose is to establish the state-sensitive Close and Decache choices and the additional Dump leaf. The original is a distributed proprietary software interface. This [235 × 232 crop](assets/genera-screenshots/xl1200-fsedit-directory-menu.png) reproduces one functional list of short labels and its identifying title. The order from first to last is evidence for that comparison. The crop excludes the rest of the filesystem listing, file contents, Help and desktop. It supplies neither the functionality nor a substitute for the software, manual or disk. These four factors support U.S. fair use under section 107 for this specific placement. No contrary contract term was identified for this use. Symbolics and the respective rights holders retain their rights. No endorsement is implied and the repository licenses exclude the image. [Capture provenance](assets/genera-screenshots/index.md#xl1200-fsedit-directory-menu)

## Additional Genera applications

These crops support historical analysis of how individual applications operate on the preserved guest. Their functional forms, command labels and synthetic input carry limited expressive content. Each shows one state at the scale and extent needed for the observation in its dossier. The images cannot substitute for running the programs or consulting the manuals. The catalog’s attribution to Symbolics and the respective rights holders, no-endorsement notice, contract-evidence review and project-license exclusion apply to these specific uses.

| Application | Material retained and purpose |
| --- | --- |
| [Distribute Systems](assets/genera-screenshots/distribute-systems-specify.png) | The empty specification appears beside Add System Specs, Generate Plan and Write Distribution. The selected medium is Tape. |
| [Restore Distribution](assets/genera-screenshots/restore-distribution-initial.png) | Restore Distribution offers separate Initialize Restoration and Perform Restoration commands above the empty system list. |
| [Select Key Selector](assets/genera-screenshots/select-key-selector-assignments.png) | Twelve bindings appear on the right. File Server and Keyboard Control appear among the activities on the left without assigned keys. |
| [Keyboard Control](assets/genera-screenshots/keyboard-control-console-check.png) | The Listener reports that Keyboard Control cannot use this unrecognized keyboard. The configuration frame was unreachable on this VLM console. |
| [File Server](assets/genera-screenshots/file-server-idle-status.png) | The idle dashboard reports No Shutdown scheduled beside the three shutdown controls. Its log and error panes contain no entries. |
| [Abacus](assets/genera-screenshots/abacus-value-42.png) | The Abacus displays the researcher-entered value 42 as four raised lower beads in the tens column and two in the units column. |
| [Multiple Hollerith Editor](assets/genera-screenshots/hollerith-card-input.png) | The cut corner orients the simulated card. Punch marks occupy the leading columns after typing MUSEUM. |
| [Address Book](assets/genera-screenshots/clim-demo-address-book.png) | The names pane and selection command identify Museum Curator. |
| [CLIM CAD Demo](assets/genera-screenshots/clim-demo-cad-demo.png) | The Setup circuit displays inputs A through D and their connections. |
| [Thinkadot](assets/genera-screenshots/clim-demo-thinkadot.png) | The left chute is outlined above the updated diverters and left exit marker. |
| [CLIM Lisp Listener](assets/genera-screenshots/clim-demo-lisp-listener.png) | Two return values and the empty-input diagnostic share one CLIM interaction pane. |
| [CLIM Plot Demo](assets/genera-screenshots/clim-demo-plot-demo.png) | The city plot appears above the graph options and their source data table. |
| [Zmacs Dired](assets/genera-screenshots/genera-dired-directory.png) | Dired lists catalog.txt and observations.txt in the private example directory. |
| [Bitmap Editor](assets/genera-screenshots/genera-bitmap-drawing-controls.png) | The lower edge of the blank raster sits above drawing, transform and gray-plane controls. |
| [Stipple Editor](assets/genera-screenshots/genera-stipple-sample-diagnostic.png) | The Stipple editor debugger offers to skip redisplay of pane SAMPLE. |
| [Font Editor](assets/genera-screenshots/genera-font-editor-controls.png) | Font Editor displays its raster controls and character operations beside the empty grid. |
| [Graphic Editor](assets/genera-screenshots/genera-graphic-editor-controls.png) | Graphic Editor opens with drawing, selection, transform and view controls beside the canvas. |
| [Metering Interface](assets/genera-screenshots/genera-metering-empty-history.png) | The empty run history appears above the six command choices and first-run prompt. |

## Listener pause command

The [stock Open Genera pause crop](assets/genera-screenshots/vlm-halt-pause.png) supports a historical comparison of documented command behavior with the default the operator actually saw and the instruction leading to the separate Cold Load window. The image consists of functional command syntax and a brief status message. Four lines from the 1200 × 900 display suffice to establish that observation. The crop omits the rest of the session and contains no site data, extended Help, or artwork. This use supplies neither the software nor a substitute for its manual. The archive notice reserves rights and refers to a separate agreement. The inspected holdings supplied no contrary term for this use. On these four factors the museum relies on case-specific fair use. Attribution, no endorsement and repository license exclusions apply. [Capture provenance](assets/genera-screenshots/index.md#stock-open-genera-pause)

## LEXIPHAGE erasure

The [LEXIPHAGE crop](assets/genera-screenshots/lexiphage-eating-museum.png) documents how the Genera implementation erases a researcher-supplied word as its triangular jaws advance. The historical comparison requires the visible intersection between the mouth and the remaining suffix. The lettering and jaw shape have some expressive character. The crop retains only that intersection, the next two characters and the cleared space immediately to the left, at a single instant. It supplies neither a reusable font nor a substitute for the demonstration, manual or world. The archive notice reserves rights and cites a separate agreement absent from the inspected holdings. No contrary term was identified. The museum relies on case-specific fair use for this evidentiary purpose, with attribution, no vendor endorsement and exclusion from all repository licenses. [Capture provenance](assets/genera-screenshots/index.md#lexiphage-eating-museum)

## CLIM tutorial stage one direction controls

The [stage-one crop](assets/genera-screenshots/clim-tutorial-stage-one-controls.png) supports a scholarly comparison of the first lesson's four direction buttons with tile selection in later lessons. The distributed proprietary tutorial includes expressive interface choices, while the portion reproduced consists of a functional number grid and four short labels. One 320 × 240 crop preserves the spatial relation between the empty cell, tile 15 and the controls. It omits the surrounding desktop, tutorial prose and implementation. A single resulting board position cannot replace an interactive lesson, software distribution or manual. The archive notice reserves rights and refers to a separate agreement absent from the inspected holdings. The museum relies on U.S. fair use for this comparison. Credit and license scope accompany the [capture record](assets/genera-screenshots/index.md#clim-tutorial-stage-one-direction-controls).

## MUNCH indirect drawable diagnostic

The [four-line diagnostic crop](assets/genera-screenshots/munch-indirect-drawable.png) supports a historical comparison between the expected display memory and the object supplied by the preserved X console. The command and functional type diagnostic contain limited expression. Only the initiating call, the object's kind and dimensions, and the expected type are retained; the surrounding session and Help text are omitted. Readers cannot use these lines as a substitute for the software, its manual or a license. The archive notice reserves rights and refers to an agreement absent from the inspected holdings. The museum relies on fair use for this particular evidentiary use, with the catalog's attribution, no-endorsement statement and license exclusion. [Observation and provenance](assets/genera-screenshots/index.md#munching-squares-on-stock-open-genera)

## Reimplementation specification uses

These specifications reuse individually reviewed runtime stills for comparison with implemented behavior. Each entry identifies the observable state under study. The functional interface, extent of the previously reviewed still, and attribution stay as recorded in its curated catalog. Readers need the running program to reproduce the interaction. These uses retain the original per-image license exclusion and no-endorsement notice.

- [D11 — Object Inspector and Presentation Inspector reimplementation specification](object-inspector-and-presentation-inspector-reimplementation-specification.md) uses the [reviewed still](assets/mit-cadr-screenshots/inspector-list.png). Its observable evidence is described by the specification: System 303 Inspector with interaction and history beside each other, a six-item menu below, and the synthetic list in the bottom pane.

- [D11 — Object Inspector and Presentation Inspector reimplementation specification](object-inspector-and-presentation-inspector-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/inspector-list.png). Its observable evidence is described by the specification: Genera Inspector with the synthetic nested list and vector in history and in the bottom pane, and Return visible in the standalone frame menu.

- [D11 — Object Inspector and Presentation Inspector reimplementation specification](object-inspector-and-presentation-inspector-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/presentation-inspector-integer.png). Its observable evidence is described by the specification: Presentation Inspector opened on 42 with its title and contexts above the command listener and three columns of menu commands below.

- [D11 — Object Inspector and Presentation Inspector reimplementation specification](object-inspector-and-presentation-inspector-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/presentation-inspector-handler-report.png). Its observable evidence is described by the specification: First page of the handler report on 42 showing priorities, button assignments, named menu membership and no-gesture entries.

- [D13 — Trace, Stepper, breakpoints, and call analysis on System 46, System 303, and Genera 8.5](trace-stepper-breakpoints-and-call-analysis-reimplementation-specification.md) uses the [reviewed still](assets/mit-cadr-screenshots/trace-step-and-who-calls.png). Its observable evidence is described by the specification: System 303 Listener showing the traced leaf returning 42, a completed Step returning 6, and two interpreted references to the leaf.

- [D13 — Trace, Stepper, breakpoints, and call analysis on System 46, System 303, and Genera 8.5](trace-stepper-breakpoints-and-call-analysis-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/trace-and-step-entry.png). Its observable evidence is described by the specification: Stock Genera Listener showing empty breakpoints, uninitialized callers mode, a traced result of 42, and entry into the Step reader.

- [D13 — Trace, Stepper, breakpoints, and call analysis on System 46, System 303, and Genera 8.5](trace-stepper-breakpoints-and-call-analysis-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/who-calls-verified-caller.png). Its observable evidence is described by the specification: Cropped Genera Listener query on the Who Calls incremental world returning the researcher-defined result FOUND-WHO-CALLS T.

- [D12 — Error Handler and graphical debugger reimplementation specification](error-handler-and-graphical-debuggers-reimplementation-specification.md) uses the [reviewed still](assets/mit-cadr-screenshots/error-handler-dynamic-choices.png). Its observable evidence is described by the specification: System 303 EH shows the evaluator frame, its defaulted argument and the three Super choices for the synthetic error.

- [D12 — Error Handler and graphical debugger reimplementation specification](error-handler-and-graphical-debuggers-reimplementation-specification.md) uses the [reviewed still](assets/mit-cadr-screenshots/window-error-handler.png). Its observable evidence is described by the specification: System 303 graphical EH with FERROR in Inspector and history, split arguments and locals, selected stack row, fourteen commands and interactor.

- [D12 — Error Handler and graphical debugger reimplementation specification](error-handler-and-graphical-debuggers-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/debugger-dynamic-choices.png). Its observable evidence is described by the specification: Genera ordinary Debugger reports the command-loop evaluation frame and two choices, followed by a Previous Frame display of EVAL.

- [D12 — Error Handler and graphical debugger reimplementation specification](error-handler-and-graphical-debuggers-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/display-debugger-layout.png). Its observable evidence is described by the specification: Genera Display Debugger after skipping history redisplay, with command buttons and backtrace on the left, proceed choices, code and frame variables on the right.

- [D15 — Metering and performance analysis reimplementation specification](metering-and-performance-analysis-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/genera-metering-empty-history.png). Its observable evidence is described by the specification: Metering Interface with no history entries, six menu commands, and a prompt offering Meter Form or Meter In Process.

- [D16 — Flavors, CLOS, and the Flavor Examiner reimplementation specification](flavors-clos-and-flavor-examiner-reimplementation-specification.md) uses the [reviewed still](assets/mit-cadr-screenshots/describe-flavor-lisp-listener.png). Its observable evidence is described by the specification: System 303 Zmacs stopped at More during the structural report for TV:LISP-LISTENER.

- [D16 — Flavors, CLOS, and the Flavor Examiner reimplementation specification](flavors-clos-and-flavor-examiner-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/flavor-examiner-three-result-history.png). Its observable evidence is described by the specification: The Flavor Examiner displays Components at top right, Instance Variables in the middle and Functions below.

- [D16 — Flavors, CLOS, and the Flavor Examiner reimplementation specification](flavors-clos-and-flavor-examiner-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/clos-standard-object-superclasses.png). Its observable evidence is described by the specification: The Dynamic Lisp Listener shows the three-class superclass result for CLOS:STANDARD-OBJECT.

- [D14 — Peek and live system observation](peek-and-live-system-observation-reimplementation-specification.md) uses the [reviewed still](assets/mit-cadr-screenshots/peek-processes.png). Its observable evidence is described by the specification: System 303 Active Processes with quantum and idle columns above its Clock Function List.

- [D14 — Peek and live system observation](peek-and-live-system-observation-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/peek-processes.png). Its observable evidence is described by the specification: Genera Processes with priority, idle time and utilization above separate Timers, Old Timers and Clock function list headings.

- [D17 — File systems, Dired-facing operations, and file service](file-systems-dired-facing-operations-and-file-service-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/genera-dired-directory.png). Its observable evidence is described by the specification: Genera Dired header followed by catalog.txt and observations.txt rows with file metadata.

- [D17 — File systems, Dired-facing operations, and file service](file-systems-dired-facing-operations-and-file-service-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/file-server-idle-status.png). Its observable evidence is described by the specification: File Server command menu beside idle shutdown status and empty error area.

- [D19 — Tape systems and the Tape Utility Frame reimplementation specification](tape-systems-and-tape-utility-frame-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/distribute-systems-specify.png). Its observable evidence is described by the specification: Distribute Systems in Specify Systems mode with an empty specification, Tape selected, and separate Generate Plan and Write Distribution commands.

- [D19 — Tape systems and the Tape Utility Frame reimplementation specification](tape-systems-and-tape-utility-frame-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/restore-distribution-initial.png). Its observable evidence is described by the specification: Restore Distribution showing Tape selected, an empty Files to Restore pane, and separate Initialize Restoration and Perform Restoration controls.

- [D21 — Background services and operations dashboards reimplementation specification](background-services-and-operations-dashboards-reimplementation-specification.md) uses the [reviewed still](assets/mit-cadr-screenshots/peek-processes.png). Its observable evidence is described by the specification: System 303 Peek Active Processes table with quantum and idle columns and the Clock Function List below.

- [D21 — Background services and operations dashboards reimplementation specification](background-services-and-operations-dashboards-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/file-server-idle-status.png). Its observable evidence is described by the specification: Genera File Server command menu beside No Shutdown scheduled and an empty File Server Errors pane.

- [D22 — Lisp runtime, compiler, and development environment reimplementation specification](lisp-runtime-compiler-and-development-environment-reimplementation-specification.md) uses the [reviewed still](assets/mit-cadr-screenshots/compiler-macroexpand-disassembly.png). Its observable evidence is described by the specification: System 303 Listener shows 81, WHEN expanded to COND and the three CADR instructions that square the argument.

- [D22 — Lisp runtime, compiler, and development environment reimplementation specification](lisp-runtime-compiler-and-development-environment-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/compiler-macroexpand-disassembly.png). Its observable evidence is described by the specification: Genera Listener shows 81, WHEN expanded to IF and an Ivory listing beginning with an argument-entry record.

- [D22 — Lisp runtime, compiler, and development environment reimplementation specification](lisp-runtime-compiler-and-development-environment-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/lisp-context-gc-status.png). Its observable evidence is described by the specification: Genera reports Common Lisp USER and decimal bases, ephemeral collection on and dynamic collection off in the same Listener.

- [D20 — Site data and Namespace administration](site-data-and-namespace-administration-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/namespace-editor-empty.png). Its observable evidence is described by the specification: The empty Namespace Editor has a large object pane, a No Object title and thirteen menu labels beside the command prompt.

- [D20 — Site data and Namespace administration](site-data-and-namespace-administration-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/namespace-curator-save.png). Its observable evidence is described by the specification: The Namespace Editor identifies CURATOR in MUSEUM and reports a primary save after the operator answered Yes.

- [D59 — CLIM demonstrations and tutorial reimplementation specification](genera/clim-demonstrations-and-tutorial-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/clim-tutorial-puzzle-move.png). Its observable evidence is described by the specification: Tutorial Puzzle 5 after selecting tile 14, with the gap between 13 and 14.

- [D59 — CLIM demonstrations and tutorial reimplementation specification](genera/clim-demonstrations-and-tutorial-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/clim-demo-thinkadot.png). Its observable evidence is described by the specification: Thinkadot frame with the left chute outlined and the left exit marked.

- [D60 — Product and programming examples reimplementation specification](genera/product-and-programming-examples-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/jericho-grandparent-answer.png). Its observable evidence is described by the specification: A stock Genera Listener returns the package-qualified GRAMPS:ME in the wrapped grandparent query result.

- [D60 — Product and programming examples reimplementation specification](genera/product-and-programming-examples-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/statice-xl1200-reopen.png). Its observable evidence is described by the specification: The XL1200 bank listing after a second boot includes the Museum account with balance 10.

- [D57 — CADR HACKS, display, sound, and novelty suite reimplementation specification](mit-cadr/cadr-hacks-display-sound-and-novelty-suite-reimplementation-specification.md) uses the [reviewed still](assets/mit-cadr-screenshots/qix-live.png). Its observable evidence is described by the specification: Monochrome trail of overlapping QIX segments across the System 303 Listener during a direct call.

- [D58 — Genera HACKS 440.0 demonstration suite](genera/genera-hacks-demonstration-suite-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/hollerith-card-input.png). Its observable evidence is described by the specification: Cut corner at the upper left of a simulated card with holes beneath the first six input columns.

- [D58 — Genera HACKS 440.0 demonstration suite](genera/genera-hacks-demonstration-suite-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/abacus-value-42.png). Its observable evidence is described by the specification: Two rightmost Abacus columns encode four tens and two units with the lower beads.

- [D23 — Compiled objects, QFASL, relocation, and UNFASL reimplementation specification](compiled-objects-qfasl-relocation-and-unfasl-reimplementation-specification.md) uses the [reviewed still](assets/mit-cadr-screenshots/spacewar-game.png). Its observable evidence is described by the specification: Two ship outlines and the central sun on the live System 303 Spacewar playfield after loading the maintained SHIP QFASL.

- [D24 — System construction, patches, worlds, bands, and distribution](system-construction-patches-worlds-bands-and-distribution-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/distribute-systems-specify.png). Its observable evidence is described by the specification: Distribute Systems in Specify Systems mode showing an empty specification, Tape and separate Generate Plan and Write Distribution controls.

- [D24 — System construction, patches, worlds, bands, and distribution](system-construction-patches-worlds-bands-and-distribution-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/restore-distribution-initial.png). Its observable evidence is described by the specification: Restore Distribution with Initialize Restoration and Perform Restoration controls and an empty Files to Restore area.

- [D29 — CLIM 2 on Genera reimplementation specification](genera/clim-2-on-genera-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/clim-native-frame.png). Its observable evidence is described by the specification: A thin outlined rectangle encloses CLIM 72 in the application pane, above a separate interactor showing command prompts.

- [D30 — FED and Font Editor generations reimplementation specification](fed-and-font-editor-generations-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/genera-font-editor-controls.png). Its observable evidence is described by the specification: Font Editor's blank grid beside Draw points, Edit font, Rename Char and Save Char controls.

- [D26 — Formatting, spelling, and text-production utilities reimplementation specification](formatting-spelling-and-text-production-utilities-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/zmacs-character-style-prompt.png). Its observable evidence is described by the specification: Genera Zmacs shows the character-style question beneath the edited text, with NIL.NIL.NIL as the default.

- [D31 — Bitmap, stipple, and raster paint editors — reimplementation specification](bitmap-stipple-and-raster-paint-editors-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/genera-bitmap-drawing-controls.png). Its observable evidence is described by the specification: Blank working grid above Bitmap Editor drawing, transform and gray controls.

- [D31 — Bitmap, stipple, and raster paint editors — reimplementation specification](bitmap-stipple-and-raster-paint-editors-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/genera-stipple-sample-diagnostic.png). Its observable evidence is described by the specification: Stipple Editor debugger offers the restart that skips SAMPLE pane redisplay.

- [D25 — Source Comparison, Compare/Merge, and Version Control Reimplementation Specification](source-comparison-compare-merge-and-version-control-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/zmacs-two-window-layout.png). Its observable evidence is described by the specification: Two stacked Genera Zmacs editing windows with a separate buffer selected below.

- [D32 — Genera Graphic Editor and structured drawing reimplementation specification](genera/genera-graphic-editor-and-structured-drawing-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/genera-graphic-editor-controls.png). Its observable evidence is described by the specification: Graphic Editor canvas beside Undo, Redo, Skip, drawing and selection commands, with Box if selected and four No settings highlighted.

- [D37 — Symbolics C, FORTRAN, and Pascal environments reimplementation specification](genera/symbolics-c-fortran-and-pascal-environments-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/symbolics-c-result.png). Its observable evidence is described by the specification: Listener evaluates the case-preserving C-USER call and displays the tagged result 42.

- [D37 — Symbolics C, FORTRAN, and Pascal environments reimplementation specification](genera/symbolics-c-fortran-and-pascal-environments-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/symbolics-fortran-result.png). Its observable evidence is described by the specification: Listener calls FTN-USER:MUSEUM42 and displays the tagged FORTRAN result 42.

- [D37 — Symbolics C, FORTRAN, and Pascal environments reimplementation specification](genera/symbolics-c-fortran-and-pascal-environments-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/symbolics-pascal-result.png). Its observable evidence is described by the specification: Pascal execution line shows 42 at the right and NIL on the following line.

- [D33 — Color systems and Color Editor reimplementation specification](color-systems-and-color-editor-reimplementation-specification.md) uses the [reviewed still](assets/mit-cadr-screenshots/system-menu.png). Its observable evidence is described by the specification: System 303 Windows column with Create through Set Mouse Screen and no Color Window entry.

- [D36 — Concordia 444 structured documentation and book design](genera/concordia-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/concordia-authoring-frame.png). Its observable evidence is described by the specification: Concordia with an empty editing buffer, Editor commands and Collected Record Names.

- [D38 — Compiler Tools, grammars, lexers, and the Syntax Editor](genera/compiler-tools-grammars-lexers-and-syntax-editor-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/symbolics-c-result.png). Its observable evidence is described by the specification: Genera Listener calling the compiled C function museum_answer and returning the tagged list containing 42.

- [D35 — Hardcopy, Press, printing, and plot output reimplementation specification](hardcopy-press-printing-and-plot-output-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/hardcopy-file-options.png). Its observable evidence is described by the specification: Hardcopy File form with a blank printer field and six explicit format choices.

- [D35 — Hardcopy, Press, printing, and plot output reimplementation specification](hardcopy-press-printing-and-plot-output-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/screen-hardcopy-options.png). Its observable evidence is described by the specification: Screen hardcopy form with source, cursor inclusion, destination, announcement and shutter choices.

- [D40 — Joshua rule and inference environment reimplementation specification](genera/joshua-rule-and-inference-environment-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/jericho-grandparent-answer.png). Its observable evidence is described by the specification: Listener evaluation of the Jericho grandparent function, its printed match and the returned list (:ANSWER GRAMPS:ME).

- [D41 — Statice persistent object system reimplementation specification](genera/statice-persistent-object-system-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/statice-browser-unopened.png). Its observable evidence is described by the specification: Statice Browser command pane below an empty viewer, Current Candidates and Queries on Open Genera 8.5.

- [D41 — Statice persistent object system reimplementation specification](genera/statice-persistent-object-system-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/statice-xl1200-reopen.png). Its observable evidence is described by the specification: XL1200 second-boot bank query lists Museum with balance 10 alongside the original accounts.

- [D43 — NS electronic-design family reimplementation specification](genera/ns-electronic-design-family-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/schematic-ns-interaction-error.png). Its observable evidence is described by the specification: The NS command menu offers Edit Schematic above an interaction-pane debugger with a Chaos-address restart.

- [D42 — Macsyma 421 on Open Genera 8.5](genera/macsyma-421-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/macsyma-password-prompt.png). Its observable evidence is described by the specification: Version 421.45 banner and notice that this machine needs a Macsyma password.

- [D45 — Network transports and protocol architecture on System 46, System 303 and Genera 8.5](network-transports-and-protocol-architecture-reimplementation-specification.md) uses the [reviewed still](assets/mit-cadr-screenshots/network-service-registry.png). Its observable evidence is described by the specification: System 303 Listener showing the Chaos contact registry and the result of checking six function cells.

- [D45 — Network transports and protocol architecture on System 46, System 303 and Genera 8.5](network-transports-and-protocol-architecture-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/network-service-registry-disabled.png). Its observable evidence is described by the specification: Genera Listener reporting 47 service registrations and the enablement state of selected services.

- [D47 — RPC, embedding, UX, and Macintosh integration reimplementation specification](rpc-embedding-ux-and-macintosh-integration-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/keyboard-control-console-check.png). Its observable evidence is described by the specification: The Open Genera Listener rejects Keyboard Control because the console keyboard is unrecognized.

- [D56 — Doctor conversational program reimplementation specification](mit-cadr/doctor-conversational-program-reimplementation-specification.md) uses the [reviewed still](assets/mit-cadr-screenshots/doctor-conversation.png). Its observable evidence is described by the specification: Lisp Listener 1 showing three Doctor exchanges about preserving computers and remembering their history.

- [D55 — Spacewar reimplementation specification](mit-cadr/spacewar-reimplementation-specification.md) uses the [reviewed still](assets/mit-cadr-screenshots/spacewar-game.png). Its observable evidence is described by the specification: Two distinct ship silhouettes occupy opposite parts of the System 303 Spacewar window with the SHIP sun between them after the start gate.

- [D52 — Ivory, the FEP, and Open Genera VLM implementation layers](genera/ivory-fep-and-open-genera-vlm-implementation-layers-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/vlm-halt-pause.png). Its observable evidence is described by the specification: Listener echoes Logout No, Shutdown No, Query No and Delay None, then directs the operator to the VLM Debugger Start command.

- [D54 — LEXIPHAGE word-eater reimplementation specification](lexiphage-reimplementation-specification.md) uses the [reviewed still](assets/genera-screenshots/lexiphage-eating-museum.png). Its observable evidence is described by the specification: Open triangular jaw crossing the E of MUSEUM, with the first three letters erased and UM still visible.

## Genera Converse private reply order

The museum may publish the 430 × 125 pixel crop beside its account of the private TCP exchange under U.S. fair use, 17 U.S.C. § 107. The four factors apply to this image and placement.

1. **Purpose.** The article compares the order on the wire with the order CURATOR saw in Converse. The labels on the two outgoing entries and FELLOW's intervening reply let a reader check that interpretation.
2. **Nature.** The screen comes from proprietary Symbolics software. Its letterforms and line layout reflect the original interface. The visible content consists of functional status lines, timestamps and three researcher-written messages exchanged by synthetic identities.
3. **Amount.** The crop keeps just the three entries in their original order, about 5% of the 1200 × 900 capture. All three are needed to place the incoming reply between the two outgoing messages. The surrounding editor, Listener and other session captures are excluded.
4. **Market effect.** The crop supports one observation about ordering. Its few lines cannot replace the software, a licensed world, the manuals or a font product.

The existing Open Genera media review identifies a proprietary notice referring to a separate written agreement. The inspected material disclosed no screenshot-specific restriction on this use. Credit Symbolics and the respective rights holders. No endorsement is implied. The image is excluded from the repository licenses. [Capture and crop provenance](assets/genera-screenshots/index.md#converse-private-reply-order) · [Documented use](converse-direct-messages-and-notifications.md#a-private-conversation-and-reply-on-stock-85)

## Explorer I release and application versions

The [herald crop](assets/ti-explorer-screenshots/release-and-applications.png) accompanies historical analysis of which subsystem versions ran together. The scholarship depends on seeing the installed names and values together, including the distinct numbers for NLMenu and its RTMS interface. The screen comes from commercial TI software. Its selected portion is a functional table of names and version numbers. One 693 × 106 crop omits the logo, site identity, notices, Listener history and remaining desktop. It cannot substitute for the applications, the disk image or their documentation. The guest's legal notice reserves copyright, identifies the Explorer trademark and sets out a U.S. government restricted-rights legend. No separate screenshot restriction was identified in the inspected materials. The museum relies on U.S. fair use for this evidentiary use. Credit Texas Instruments and the respective rights holders. The image is outside the repository licenses and carries no endorsement. [Catalog and capture identities](assets/ti-explorer-screenshots/index.md)

## Explorer NLMenu chooser

The [chooser crop](assets/ti-explorer-screenshots/nlmenu-chooser.png) documents the functional distinction between system commands and the Parts-and-Suppliers entry after repairing local host resolution. Its placement beside a reproducible comparison of two startup outcomes serves historical research. The proprietary application includes expressive type and layout. The single 286 × 232 selection retains just the title, command names, sample and section labels needed to identify that interaction. It omits the desktop, account, application data, menu footer and remaining interaction. The image cannot serve in place of the software, grammar, manual or machine. The guest displays TI's rights notice. We identified no contrary screenshot term in the inspected material. This use relies on US fair use. Credit Texas Instruments and respective rights holders. No endorsement or repository license grant applies. [Provenance](assets/ti-explorer-screenshots/index.md)

## Explorer Parts-and-Suppliers vocabulary

The [frame detail](assets/ti-explorer-screenshots/nlmenu-parts-frame.png) provides direct evidence of the relationship between the restored grammar, its vocabulary and the displayed command groups. The research use compares a working sample frame with the preceding chooser and the failed stock-cache run. TI's commercial UI has expressive layout and typography. The crop shows only three functional groups and the title. It excludes the larger expert and modifier vocabularies, example grammar text, data, desktop and other panes. These labels cannot reproduce the example or substitute for the software or manuals. The inspected guest rights notice reserves rights. We identified no separate term prohibiting this limited use and rely on US fair use. Credit Texas Instruments and respective rights holders. The image is outside the museum's licenses and carries no endorsement. [Provenance](assets/ti-explorer-screenshots/index.md#parts-and-suppliers-frame)

## Explorer NLMenu translation

The [translation detail](assets/ti-explorer-screenshots/nlmenu-find-parts.png) lets readers inspect the result of a controlled native parser test on restored media. The commercial UI uses distinctive type and a split between input and output. The single small crop keeps the researcher-selected input, parse count and its one-line SQL translation in their original spatial relationship. It omits other panes, any database records and the source grammar. It cannot substitute for the application, example files or manuals. The inspected TI rights notice reserves rights and we found no separate restriction on this evidentiary use. The museum relies on US fair use. Credit Texas Instruments and respective rights holders. No endorsement or license grant is implied. [Provenance](assets/ti-explorer-screenshots/index.md#find-parts-translation)

## Connected Terminal label on stock Genera 8.5

1. **Purpose and character.** In the [Terminal protocol specification](genera/terminal-bindings-protocols-and-simulators.md#connected-stock-world-comparison), the crop supports scholarly comparison of the fresh bare label,
   connected label composition and selected simulator. The analytical placement
   gives the one line a verifiable evidentiary purpose.
2. **Nature.** The underlying distributed Symbolics interface is proprietary. This
   line consists of a program name, instance number and short functional state
   identifiers. The original type treatment remains visible.
3. **Amount and substantiality.** One contiguous 564 × 19 rectangle from the
   1200 × 900 client retains the complete label at native scale (under 1% of its
   area). Each field is relevant to the claim. It omits the terminal buffer,
   fixture banner, who-line, login identity, documentation and all other controls.
4. **Market effect.** The strip cannot provide terminal emulation, manuals, a
   usable font, a login service or a substitute for the licensed world. Its
   proposed use is limited to explaining the connected-state evidence.

**Decision.** These factors support fair use under 17 U.S.C. §107 for this exact
crop beside the named museum analysis. The repository's review records a
proprietary notice referring to a written agreement absent from the inspected
release tree. No reviewed term specific to this crop was identified. Reassess if
contrary agreement evidence appears. Symbolics and the respective rightsholders
retain their rights. No affiliation or endorsement is implied. Exclude the PNG
from the repository's software and content licenses. Raw captures remain private.

## Doctor Lisp condition on System 303-0

1. The Doctor dossier uses this still to explain an observable difference between the script form and what the evaluator does with its argument.
2. The region contains a short authored dialogue response and a functional condition message from the historical program.
3. The 600 × 46 rectangle includes one researcher input, the selected response and the condition. Their adjacency establishes ordering. The remaining conversation and debugger display stay private.
4. This excerpt supplies neither the scripted conversation corpus nor a working program or manual. Its use for this comparison presents little risk of substituting for them.

These factors support U.S. fair use for the single comparison in the [Doctor dossier](mit-cadr/doctor.md#the-lisp-response-memory-and-abort-on-system-303-0). No contrary contractual term was identified. Credit the program and script authors and respective rights holders. No endorsement is implied. Exclude the image from repository-wide licenses.

## XL1200 legacy FED control panel

The [FED dossier](fed-and-font-editor-generations.md) uses this single region to distinguish the unsupported FED 1.1 controls from the modern Bitmap-Editor 436.

1. Purpose and character. The museum uses live evidence to identify which application the legacy entry point selected and to let readers compare its distinctive commands to the modern editor. This is a limited historical and technical comparison.
2. Nature. The source is a commercially distributed proprietary software interface. The visible elements are short functional command labels, group dividers, and a selection highlight. They convey the available operations and organization of the program.
3. Amount and substantiality. The 320 × 167 native-scale region isolates the relevant groups. It excludes the surrounding window, alphabet display, register pane, font specimens, Help, artwork, other applications and user data. It is one state and shows no interaction sequence.
4. Market effect. Readers can identify the control panel. The region cannot supply a working font editor, reusable fonts, implementation, or a substitute for the manual or release media. This limited evidentiary use is unlikely to affect the market for those works.

Conclusion: U.S. fair use for this specific museum comparison. No specific contractual restriction on this image was identified in the repository review. Credit Symbolics and the respective rights holders; no affiliation or endorsement. Exclude the pixels from the repository-wide content and software licenses. Reassess changed uses or new contract evidence.

## XL1200 FEP-Tape menu

1. The [tape dossier](tape-systems-and-tape-utility-frame.md#fep-tape-on-the-xl1200) compares a documented activity on two releases and tests which processor-specific command the shipped application actually displayed.
2. The underlying commercial interface includes an expressive tape illustration. The crop retains only the command labels and their functional arrangement.
3. A single native-scale 175 × 192 rectangle contains all twelve labels needed to establish order. The decorative illustration, Listener, file display, host controls and user data are outside it.
4. The list cannot provide the application, restoration logic, release media or manual. A reader can verify the comparison without acquiring a substitute for any of those works.

These factors support fair use for this image beside the named analysis. The inspected holdings identify no contrary contract term specific to this use. Attribute Symbolics and respective rights holders, imply no endorsement, and exclude the pixels from repository-wide licenses.

## TI Explorer RTMS retrieval

The [Explorer database study](ti-explorer.md#a-working-rtms-database-on-the-explorer) uses a single crop to distinguish a working RTMS query from a subsystem name in the load-band herald. Its historical and analytical purpose favors fair use. The underlying program is proprietary, but the visible material consists of functional column layout, labels and researcher-authored sample data. The limited crop contains the submitted retrieval, cardinality, column headers and two records. It excludes unrelated Listener output, the rest of the screen and the implementation. This excerpt cannot supply the database engine, release media or the manual, and has little potential to substitute for any of them.

These factors support U.S. fair use for this specific placement. No contrary contractual restriction on this crop was identified. Credit Texas Instruments and respective rights holders. No endorsement or project license grant applies to the pixels.

## Compiled System 303 FED

The [FED study](fed-and-font-editor-generations.md#system-303-0) uses one frame for historical comparison of a working native build with the source-only launch failure. It records the layout and immediate feedback for drawing on an empty grid. The interface contains predominantly functional labels and status information. The two marks are researcher-made. Showing the relation between the top command strip, edit grid, baseline, mode, registers and bottom prompt requires the application frame. It contains no historical glyph or extended Help. A single state cannot supply reusable fonts, software or a substitute for the manual. These factors support fair use for this placement. No contrary contract term was identified. Credit the original CADR and LM-3 authors and respective rights holders. No endorsement is implied. The PNG is excluded from repository licenses.

## XL1200 Namespace Editor validation

The [Namespace Editor study](genera/namespace-administration-and-editor.md#two-namespace-editors-on-the-xl1200) compares the command set and validation behavior of two shipped editors. The screenshot lets a reader check which editor remained active after the failed Save and which fields it requested together. The underlying application is proprietary. The excerpt consists of functional menu labels, field names and a one-line editing prompt. One contiguous strip records their relationship while omitting the synthetic object's values and the rest of the screen. It supplies neither a working editor nor enough instructional material to replace the manual. These factors support U.S. fair use for this comparison. The inspected holdings identify no contrary restriction specific to this use. Credit Symbolics and the respective rights holders. No endorsement or project license grant applies to the pixels.

## System 303 Tape Utility Frame

The [tape study](tape-systems-and-tape-utility-frame.md#compiling-tframe-on-system-303-0) uses a single historical observation to identify the controls available before connecting a tape server. The image shows a functional LMI interface restored on LM-3, with short command and status labels. Its upper 416 rows capture the relationship between the mode, its commands, the selected objects and the reader. The excerpt omits the remainder of the display and contains no tape content. A single idle state provides little substitute for a working distribution or its documentation. These factors support U.S. fair use for this placement. No contrary contract term was identified in the inspected holdings. Credit the original LMI, CADR and LM-3 contributors and respective rights holders. No endorsement or project license grant applies to the image.

## System 303 Munch at octal 4021

The [Munch comparison](munch-and-munching-squares-reimplementation-specification.md#runtime-evidence-and-screenshot-coverage) uses one crop to show how digit entry affects the numeric, plot and switch panes of a running release. The interface contains graphical expression, including four rendered digits and the switches. The plot is the procedural result of the recorded inputs. One contiguous rectangle keeps the three displays in register and omits the entire Help pane, Listener and system status. It contains no reusable glyph collection or interaction sequence. A single state provides little substitute for the demo, font or manual. These factors support U.S. fair use beside the named analysis. The inspected holdings reveal no contrary term specific to this use. Credit the original CADR and LM-3 contributors and respective rights holders. No endorsement or project license grant applies to the pixels.

## Explorer 6.0 compiler result

The [711 × 124 Listener crop](assets/ti-explorer-screenshots/release-6-compiled-function.png) documents the distinction between reaching a boot herald and executing newly compiled Lisp on a recovered TI release. Its purpose is historical and technical scholarship, with the emulator changes and comparison runs described beside it. The underlying commercial software has expressive elements. This crop consists of functional prompts, researcher-authored input and brief computed answers. One contiguous rectangle is enough to show the definition, compilation, predicate and application together. It omits the desktop, logo, menus and boot sequence. It cannot substitute for the world, compiler, fonts or documentation. The guest displayed a restricted-rights notice, and the project identified no separate term governing this limited screenshot use in the materials inspected. On balance, the museum relies on U.S. fair use for this specific publication. Credit Texas Instruments and the respective rights holders. The crop is outside the repository licenses and implies no endorsement. [Provenance](assets/ti-explorer-screenshots/index.md#release-6-compiled-function)

## Explorer NLMenu query result

The [single output-pane excerpt](assets/ti-explorer-screenshots/nlmenu-rtms-call.png) supports a scholarly comparison of two native Execute outcomes, the distributed SQL-string grammar and a researcher-authored grammar that calls RTMS. Its expressive content consists principally of the functional layout and lettering of published commercial software. The data, command word and call count come from the museum fixture. The crop retains the query, source relation, matching row and completion, omitting the rest of the screen. It supplies neither software functionality nor a substitute for a manual or historical media. This placement relies on U.S. fair use. Texas Instruments and respective rights holders retain their rights. No endorsement or repository license grant applies. [Capture record](assets/ti-explorer-screenshots/index.md#nlmenu-calls-rtms)

## System 303 Lexiphage

The museum publishes one 305 × 81 crop of frame 78 beside its analysis of the System 303 erasure algorithm. Its scholarly purpose is to connect the measured triangle calls to their visible effect where the moving jaw meets the E. The historic lettering and jaw design contain expressive elements. The input word comes from the researcher. The crop retains the erased footprint, part of the E, and the surviving U and M at one instant. It excludes the rest of the screen and animation. It supplies neither a usable font nor a substitute for the application or its display sequence. On these facts the museum relies on U.S. fair use for this placement. No contrary capture-specific term was identified in the materials examined. Credit the historical Lisp Machine and LM-3 contributors and respective rights holders. No endorsement or license grant is implied. [Capture provenance](assets/mit-cadr-screenshots/index.md#system-303-lexiphage)

## Nevermore Listener

The museum uses a single 496 × 54 crop to compare the functioning Explorer Lisp evaluator with the memory limit reported by the same guest. It retains a brief diagnostic, a researcher-authored arithmetic form and its result. The typeface and running interface are drawn from the historic TI system. The crop omits the herald, logo, menu, desktop and wider session. These four lines cannot replace the workstation software, manual or font. The museum relies on U.S. fair use for this scholarly comparison. The running system displays a restricted-rights notice. The reviewed material disclosed no contrary term specific to this limited quotation of the display. Credit Texas Instruments and the respective rights holders. No endorsement or license grant is implied. [Image and guest provenance](assets/ti-explorer-screenshots/index.md#nevermore-listener)

## Statice Browser selected account

The [D41 comparison](genera/statice-persistent-object-system-reimplementation-specification.md#runtime-comparison) uses one frame excerpt as evidence that Control-N at Browser idle selected the second query result and updated the viewer. The four-factor review supports fair use under 17 U.S.C. §107 for that placement. (1) The purpose is historical and technical analysis of input dispatch. (2) The distributed commercial interface contains expressive typography and layout, but the selected material chiefly conveys field values and selection state. (3) The contiguous top 92 rows retain the minimum vertical context for the viewer and its corresponding highlighted candidate. All values belong to a synthetic test database. (4) The excerpt supplies neither the implementation nor an operating sequence and cannot substitute for the software or manual. The inspected notice refers to a separate agreement; no reviewed term specific to this image was identified. Symbolics and respective rights holders retain copyright. No endorsement is implied and the image is excluded from the project licenses. [Capture and crop identities](assets/genera-screenshots/index.md#statice-browser-selected-account)

## Statice Complete Restore form

For the [D41 maintenance analysis](genera/statice-persistent-object-system-reimplementation-specification.md#complete-restore-on-the-maintenance-frame), the museum relies on U.S. fair use under 17 U.S.C. §107. The excerpt documents which parameters still require input and which choices appear selected before any restore occurs. It depicts functional fields in a distributed proprietary interface whose typography and layout include expressive choices. The single 380 × 143 rectangle retains the form and its two completion gestures. It excludes the command menu, prior commands, desktop and database contents. This excerpt cannot operate a restore, supply backup contents, or substitute for the software or manual. The release notice refers to a separate agreement absent from the inspected holdings. No contrary term specific to this use was identified. Symbolics and the respective rights holders retain copyright. No endorsement is implied, and the image is excluded from repository-wide licenses. [Image and capture identities](assets/genera-screenshots/index.md#statice-complete-restore-form)

## NetHack dragon records in Statice Browser

The museum uses the selected-entity crop to explain why the three handles in a Statice result set require selection to reveal their labels and fields. The historic software contributes the pane layout and lettering. The selected record describes an item in the imported NetHack graph. Only the top 132 rows are reproduced, retaining the two visible summary lines and adjacent selection arrow. This excerpt supplies no usable program, art, font or substitute for software documentation. For this scholarly placement the museum relies on 17 U.S.C. § 107. Credit Symbolics and the respective rights holders. No endorsement is implied. The PNG is excluded from repository-wide licenses. [Capture provenance](assets/genera-screenshots/index.md#nethack-dragon-records-in-statice-browser)

## NetHack armor relationship in Statice Browser

This crop documents a different result type. It shows the grant's subject, predicate, object and source together, with its own handle under a separate query heading. The commercial software's functional typography and short form labels accompany factual, imported identifiers. The single rectangle excludes other panes and the query and restore sequence. Neither the software, its manuals nor NetHack's media can be reconstructed from it. For this historical comparison the museum relies on 17 U.S.C. § 107. Credit Symbolics and the respective rights holders. No endorsement is implied. The PNG is excluded from repository-wide licenses. [Capture provenance](assets/genera-screenshots/index.md#nethack-dragon-records-in-statice-browser)

## NetHack premises in the Joshua database

The [Joshua database crop](assets/genera-screenshots/joshua-nethack-stored-predications.png) accompanies an experiment comparing seven stored premises with answers generated on demand. Under 17 U.S.C. § 107, the research purpose depends on showing which beliefs the original command actually lists. The visible material consists of functional command output and short ontology identifiers supplied by the researchers. The 936 × 115 excerpt retains the result and omits the surrounding Listener, desktop, and other activities. It offers no substitute for the Joshua software, documentation, or licensed world. The museum uses this particular image for scholarship on that basis. Symbolics and the respective rights holders retain their rights. No endorsement is implied and the image is excluded from repository-wide licenses. [Runtime and crop provenance](assets/genera-screenshots/index.md#nethack-premises-in-the-joshua-database)

## XL1200 Joshua NetHack dragon derivation

The [XL1200 Joshua derivation crop](assets/genera-screenshots/xl1200-joshua-nethack-dragon-derivation.png) accompanies the [XL1200 dragon inference analysis](genera/nethack-dragon-inference-on-xl1200.md#command-processor-tools-and-two-stage-ltms-explanation). Under 17 U.S.C. § 107: (1) Its purpose is comparative technical scholarship contrasting forward RETE and LTMS belief justification on Genera 8.3 with Statice and demand-driven backward queries over the same NetHack 5.0.0 dragon subgraph. (2) Although Symbolics Genera 8.3 and Joshua 237.3 are proprietary commercial software with expressive bitmap typography, the visible pixels consist of functional command prompts, underlined section headings (`Forward Rules`, `Backward Rules`, `True things`, `False things`), and researcher-supplied rule, predicate, and NetHack ontology identifiers, with no vendor source code, Help prose, artwork, or user data. (3) The single contiguous 906 × 507 native-scale rectangle (35.0% of the 1280 × 1024 capture) retains the four-command verification sequence (`Show Joshua Rules`, `Show Joshua Database`, discriminating query with negative control, and depth-3 `JOSHUA:EXPLAIN` proof tree) while omitting window borders, scrollbars, who-line, startup herald, legal notices, and emulator chrome. (4) This static text excerpt cannot execute Joshua, provide the Genera 8.3 world or fonts, or substitute for licensed media or vendor manuals. The Genera 8.3 boot notice reserves copyright and trademarks; no screenshot-specific contractual restriction on this evidentiary use was identified in the inspected holdings. Credit Symbolics and the respective rights holders. No endorsement is implied, and the PNG is excluded from repository-wide licenses. [Capture and crop provenance](assets/genera-screenshots/index.md#xl1200-joshua-nethack-dragon-derivation)

## XL1200 Joshua NetHack RETE and LTMS graphs

The [XL1200 RETE and LTMS diagram crop](assets/genera-screenshots/xl1200-joshua-nethack-rete-and-ltms-graph.png) accompanies the [graphical trigger and support comparison](genera/nethack-dragon-inference-on-xl1200.md#graphical-rete-trigger-and-ltms-support-views). Under 17 U.S.C. § 107: (1) Its scholarly purpose is to compare Joshua's two structural Dynamic Windows graphers on one forward rule—the oval-bordered `Graph Forward Rule Triggers` RETE topology with live match and merge counts (`3`, `4`, `Merge 4`) versus the rectangular reverse-arrow `JOSHUA:GRAPH-TMS-SUPPORT` justification DAG. (2) The distributed software's graph borders, arrows, and bitmap fonts include expressive elements, while the node contents are functional counts, `:PREMISE` tags, and researcher-authored NetHack rule and predicate identifiers. (3) One contiguous 824 × 396 native-scale rectangle (24.9% of the 1280 × 1024 capture) keeps the two diagrams in spatial register and omits all surrounding chrome, prompts, scrollbars, and desktop context. (4) The static diagram cannot perform RETE matching, LTMS propagation, or Dynamic Windows layout, nor substitute for the software, fonts, or documentation. No contrary screenshot term was identified in the inspected holdings. Credit Symbolics and the respective rights holders. No endorsement is implied, and the PNG is excluded from repository-wide licenses. [Capture and crop provenance](assets/genera-screenshots/index.md#xl1200-joshua-nethack-rete-and-ltms-graphs)


## Typed NetHack relationship in Statice Browser

The [selected relationship](assets/genera-screenshots/statice-bulk-typed-armor-assertion.png) documents the two entity-typed endpoints in the full Statice reconstruction. The scholarly purpose calls for seeing how the original Browser renders each persistent handle. The functional interface displays short field names and a researcher-supplied assertion, without vendor prose or artwork. A 152-pixel strip preserves the selected row and candidate count and excludes the rest of the record and desktop. This still image cannot substitute for the Browser, licensed world or game assets. These factors support this use under 17 U.S.C. § 107. Symbolics and respective rights holders retain copyright. No endorsement is implied, and the PNG is excluded from repository licenses. [Capture and crop provenance](assets/genera-screenshots/index.md#typed-nethack-relationship-in-statice-browser)
