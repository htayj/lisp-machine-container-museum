---
type: Editorial Guide
title: Medley Interlisp native interface style guide
description: Evidence-grounded visual, typographic, layout, chrome, and interaction guidance for recreating Medley Interlisp's native X11 monochrome interface without importing CADR, Genera, or generic retro conventions.
tags: [medley, interlisp, maiko, interface-design, web-design, typography, windows, menus]
timestamp: 2026-12-13T05:46:00Z
---

# Medley Interlisp native interface style guide

## Conclusion

This guide defines an evidence-grounded interface profile for **Medley Interlisp**—the
living continuation of Xerox PARC's Interlisp-D workstation environment—under the
editorial identifier **`MEDLEY-261130-X11-MONO`** (an editorial label, not a historical
product name). Just as the companion
[CADR and Genera interface style guide](../cadr-and-genera-interface-style-guide.md)
refuses generic "retro" clichés for MIT's and Symbolics's Lisp machines, this guide
forbids importing CADR TV, Genera Dynamic Windows, modern desktop widgets, or CRT
nostalgia into Medley.

The characteristic Medley appearance on the pinned classic X11 monochrome profile comes
from a specific, tightly coupled visual and behavioral grammar:

- **pure one-bit guest raster drawing** (`#000` and `#fff` only across all inspected
  monochrome captures and cataloged excerpts);
- **a 4 × 4 staggered 25%-black desktop stipple** (`0x8822`) filling open root space;
- **independent overlapping native guest windows** with crisp black title bands, light
  proportional raster lettering, square corners, and no title-bar close/minimize
  buttons;
- **bitwise reverse-video full-cell highlights** in transient popup menus (flipping
  every interior pixel of the active row rather than drawing CADR's or Genera's 1 px
  current-item outline), paired with a distinct shaded-selection convention for
  attached command panels;
- **a compact, closeable, top-center `Who-Line` guest window** (`Pkg`, `Rdtbl`, `Tty`,
  `Dir`, `VMem`, `Time`) rather than a permanent full-width top bar or CADR/Genera's
  bottom status and pointer-documentation region;
- **press-and-hold popup tracking** (`hold → move → release`, cancel outside) and
  reversible square-edged placement outlines; and
- **independent pointer hit-testing and guest keyboard (`TTY`) ownership**, where
  window title-bar polarity does **not** indicate which process owns keyboard input.

Medley's UI substrate is Interlisp-D's native `WINDOW`/`SCREEN` layer, display streams,
`BitBlt`, `MENU`/`FREEMENU`, and `WINDOWPROP` callbacks—**not** CLIM, **not** Genera
Dynamic Windows, **not** CADR TV, **not** X11 toolkit widgets, **not** a tiled OS
workbench, and **not** a terminal document
([CLIM boundary](history-and-architecture.md#the-clim-boundary),
[workstation comparison](comparing-lisp-workstations.md#window-systems-and-ui-substrates)).
Always separate **Maiko's host X11 client frame and outer rails** from **guest Lisp
windows**: never replicate host Maiko scrollbars around individual Interlisp windows,
and do not add traffic lights, permanent global menubars, generic floating tooltips,
phosphor glow, or a CADR-style lower who-line.

## Evidence profile, labels, and non-extrapolation rules

Every statement in this guide belongs to one of four explicit evidence classes:

| Label | Meaning |
| --- | --- |
| **Observed** | Directly measured from private Xvfb captures or reviewed excerpts of the pinned Linux x86-64 release. |
| **Source-grounded** | Established by pinned Medley (`635f9f8f`) or Maiko (`9259716e`) source code linked below. |
| **Artifact-grounded** | Measured offline from packaged `.MEDLEYDISPLAYFONT` containers ([display fonts](display-fonts.md)), without claiming runtime font-object identity on every screen. |
| **Implementation mapping** | A modern HTML, CSS, or Canvas way to preserve an established Medley relationship (including accessibility adaptations); never attributed to historical Medley. |

### Target profile and out-of-profile boundaries

| Profile | Evidence boundary | What it covers—and what it does **not** cover |
| --- | --- | --- |
| **`MEDLEY-261130-X11-MONO`** (primary baseline) | Cold, default-greet packaged `full.sysout` + `MEDLEYDIR-INIT.LCOM` of [Medley release `medley-261130-635f9f8f_260319-9259716e`][release] (Medley `635f9f8f`, Maiko `9259716e` classic X11 `ldex`) in `1200 × 800` guest viewport (`1222 × 822` X11 client) | Quantified monochrome desktop, `Exec (XCL)`, `PromptWindow`, `Who-Line`, `SEdit`, `TEdit`, `FileBrowser`, `Inspector`, `Grapher`, `DInfo`, `Sketch`, and Background/Window popup geometry. |
| `apps.sysout` corroboration (non-default) | Separate `apps.sysout` + `APPS-INIT.LCOM` witnesses ([application profiles](application-profiles.md), [apps desktop spec](apps-desktop-reimplementation-specification.md)) | Corroborates a shared monochrome window/menu vocabulary (for example the [Rooms submenu](../assets/medley-screenshots/index.md#rooms-operations-menu)), but is **not** evidence of the `full.sysout` boot menu or that Rooms/NoteCards appear in `full.sysout`. |
| Out-of-profile systems (excluded) | Historical Xerox Koto, Lyric, Medley 1.x–2.0, physical Alto/D-machines, Maiko 8-bit/color branches, SDL backend, native multiwindow mode, and alternate FontSets | Modeled separately where documented ([historical release profiles](historical-release-profiles.md)); **do not** extrapolate `MEDLEY-261130-X11-MONO` measurements or two-color observations onto these configurations. |

Reviewed Medley screenshots remain embedded beside their full provenance and
capture-specific fair-use notices in the
[curated Medley screenshot catalog](../assets/medley-screenshots/index.md) and their
approved dossiers rather than being re-embedded here
([rights review](../screenshot-publication-rights-review.md)).

## Measured visual anatomy (`MEDLEY-261130-X11-MONO`)

All raster coordinates below use zero-based top-left X11 client coordinates inside the
selected `1222 × 822` `Medley` host window, with rectangles written as `(x, y, w, h)`
and pixel ranges inclusive. Do **not** translate these integer raster measurements into
CSS point (`pt`) units or modern outline `font-size` rules.

### One raster pixel is one device pixel—and strictly two colors here

**Observed + Source-grounded:** Across all 22 curated Medley PNG excerpts verified on
`2026-12-13` (covering all 16 stills indexed in the
[curated catalog](../assets/medley-screenshots/index.md) at measurement time plus the
six additional Medley PNG excerpts in the same asset tree), the measured raw private
Xvfb frames, and the five decoded frames of the
[background-menu gesture animation](../assets/medley-screenshots/index.md#background-menu-gesture),
every pixel is strictly RGB `(0, 0, 0)` or `(255, 255, 255)`. In Maiko's
[`src/xinit.c`][ximage], the monochrome path drives a 1-bit `XImage` independently of
the surrounding 24-bit Xvfb visual (distinct from Maiko's separate 8-bit branch). Treat
two-color monochrome as a verified fact of **`MEDLEY-261130-X11-MONO`**, not a claim
about every Medley display depth or color device.

Preserve hard pixel edges in any exact reproduction: lay out on an integer coordinate
grid, scale bitmap layers only by an integer factor with nearest-neighbor sampling,
avoid fractional transforms and half-pixel borders, and keep square corners throughout.

### Host Maiko frame versus guest Lisp viewport

**Observed + Source-grounded:** On `1280 × 960 × 24` Xvfb with `-g 1200x800
-sc 1200x800`, the selected `Medley` client measures `1222 × 822` at `(0, 0)`:

- **`1200 × 800`** (`x = 0..1199`, `y = 0..799`) is the guest Interlisp display
  surface.
- **The rightmost and bottommost `22 px`** belong to **Maiko's host X11 shell**—not to
  Interlisp windows. In Maiko's [`inc/xdefs.h`][host-width] and
  [`src/xlspwin.c`][host-rails], those `22 px` consist of an `18 px` host scrollbar
  rail plus two `2 px` internal borders, paired with corner gravity controls.

**Style rule:** Never wrap individual Interlisp windows in Maiko's `22 px` outer frame.
When recreating Medley's interface for the web, model the guest desktop surface cleanly
and keep any outer viewport scrolling conceptually separate from guest windows.

### Desktop substrate: the 4 × 4 staggered stipple

**Observed + Source-grounded:** Uncovered desktop space is filled with a uniform
repeating `4 × 4` one-bit stipple. Sampled at `(600, 100)` (`1` = black, `0` = white):

```text
Medley desktop stipple (4x4, 4/16 = 25% black; pinned shade 34850 = 0x8822)
#...   (1000)
#...   (1000)
..#.   (0010)
..#.   (0010)
```

Paired two-pixel vertical black dots shift horizontally by two pixels every two rows,
matching the pinned initial background shade `34850` (`0x8822`) in
[`sources/WINDOW`][boot-window] (exact bit ordering and phase depend on screen origin).

- **Do:** Render a real device-pixel `4 × 4` repeating mask.
- **Do not:** Substitute flat `#bfbfbf`, antialiased gray, CSS blur, or random noise
  texture.
- **Do not confuse `PromptWindow` with dark mode:** `PromptWindow`'s solid black body
  (`2 px` border, black texture with erased white lettering in
  [`sources/WINDOW`][boot-window]) is a single intentional system component, not a
  desktop-wide dark theme.

### Boot arrangement as a reference composition

**Observed + Source-grounded:** On a cold `full.sysout` boot in `1200 × 800`, four
regions occupy the upper desktop while most of the lower screen stays open, pointable
stipple:

| Boot element | Measured X11 geometry `(x, y, w, h)` | Source / visual notes |
| --- | --- | --- |
| **`Exec (XCL)`** | `(8, 92, 550, 330)` | Source guest bottom-origin `(8, 378, 550, 330)`. `2 px` left/right/bottom border bands (`x=8..9`, `x=556..557`, `y=420..421`); `15 px` inverse black top band (`y=92..106`, title ink `y=95..104`); white body from `y=107`; transcript lines spaced roughly `14 px` (e.g., ink starts at `y=154, 168, 182` and `y=210, 224, 238, 252, 266`, with descenders shifting extrema); mixed input/output weights; no close/minimize buttons. |
| **`PromptWindow`** | `x = 8..557`, visible bottom `y = 80` | Nominal guest bottom-origin `(8, 719, 550, 89)` places its upper `8 px` above the `800 px` viewport. `2 px` border, black body, white text ([`sources/WINDOW`][initial-regions]). |
| **`Who-Line`** | `(272, 0, 671, 16)` in ready frame | White background, dark ink `y=3..13`, single line (`Pkg`, `Rdtbl`, `Tty`, `Dir`, `VMem`, `Time`). Overlaps part of `PromptWindow`'s top edge and changes width dynamically with its values. |
| **Medley logo panel** | Starts `(974, 6)`, bottom `y = 176` | Right edge meets the `1200 px` viewport boundary; do **not** infer unclipped width from the frame or propagate this brand mark into new interfaces. |

Treat these coordinates as a **reference composition for `1200 × 800`**, not as fixed
responsive constraints or universal geometry across all Medley releases.

### Window chrome, title bands (`15 px` vs. `17 px`), and why shading is NOT focus

**Observed + Source-grounded:** Medley draws window titles via per-screen `SCTITLEDS`
in [`sources/WINDOW`][title]: inverted text (`INVERT`), `FONTPROP HEIGHT`/`DESCENT`
sizing, native clipping, a fillable texture (default black, overridable via
`WINDOWTITLESHADE`), and a leading border inset (with optional centering). Nominal
`WBorder` is `4 px` (falling back to `2 px` when non-numeric), and individual windows
frequently specify `0`, `1`, `2`, or `4 px` borders.

Two measured observations prevent common reimplementation errors:

1. **`15 px` versus `17 px` top bands reflect configured font and window layout/chrome—not
   focus or a single universal header constant.** Boot **`Exec (XCL)`** shows a `15 px`
   black top band (`y = 92..106`, `10 px` title ink `y = 95..104`). In `med-input-t12d`
   gen 3 `0001-sedit-direct` (nominated `(700, 380, 420, 200)`), **SEdit** has a
   measured `2 px` left side border (`x = 700..701`) alongside a `17 px` black title
   band (`y = 400..416` at `x = 1000`, title ink `y = 404..414`, white body from
   `y = 417`, `(+ 2 3)` ink `y = 423..433`), matching the `17 px` band in
   [`tedit-scratch-text.png`](../assets/medley-screenshots/index.md#editor-details).
   Do **not** assume SEdit uses a `4 px` side border or apply one identical widget
   metric across every window; derive title height from the configured font and
   window layout/chrome.
2. **Inverse title shading does NOT indicate keyboard focus.** In `med-input-t12d` gen 3
   `0001`, **SEdit** owns the guest keyboard, yet **`Exec (XCL)`'s title bar remains
   solid inverse black at the exact same time**. What changes is the top **`Who-Line`**
   `Tty` field (switching from `EXEC` to `SEdit`). Do **not** dim inactive Medley title
   bars as a focus cue; report keyboard ownership independently.
3. **Local prompt lines and dirty markers are per-application conventions.** Both SEdit
   (a light one-line local prompt band directly above its black title bar) and TEdit
   (seen in [`tedit-put-completed.png`](../assets/medley-screenshots/index.md#tedit-put-completed))
   attach local status/prompt strips to their own windows rather than sharing one
   universal message pane. Likewise, a leading `*` in a TEdit or SEdit title bar marks
   application-specific unsaved edits, not focus or universal close state.

### Top-center `Who-Line`: closeable guest window, not a bottom status bar

**Observed + Source-grounded:** Unlike CADR's and Genera's permanent two-line bottom
who-line and mouse-documentation strip, Medley's `Who-Line`
([`lispusers/WHO-LINE`][who-options], [dispatch][who-dispatch]) is an **ordinary,
closeable native guest window**:

- **Default placement and chrome (source):** `(:CENTER :TOP)`, `2 px` border, no title
  bar, white background, `100 ms` update interval; field names in `Helvetica 8 Bold`,
  values in `Gacha 8`.
- **Observed geometry and lifecycle:** Measured `(272, 0, 671, 16)` in the ready frame,
  overlapping part of `PromptWindow`'s title and flexing width as fields update. In
  `obs-t14c` ([system observation](system-observation.md#who-line-preview-a-live-setting-without-mutating-it)),
  clicking `Rdtbl` opened the `Select readtable` chooser (clicking outside canceled
  without changing `Rdtbl XCL`), border Right → `Close` dismissed the strip without
  disabling `Exec (XCL)`, and `(il::install-who-line-options)` restored it.

Do **not** turn Medley's Who-Line into a permanently locked full-width OS menu bar or
relocate it to the bottom edge as pointer documentation.

### Menus, exact full-cell inversion, and attached command families

**Observed + Source-grounded:** Medley does **not** use one visual primitive for every
menu or selection. Keep transient popups, attached command strips, and object-level
highlights distinct:

| Control family | Measured / sourced visual rule | Curated reference (linked, not embedded) |
| --- | --- | --- |
| **Background popup menu** | `(684, 149, 99, 145)` in `med-visual-xcl-tour-t13g`: square `1 px` black outline on all four sides, white body, eleven `13 px` rows, no internal horizontal dividers, no title strip, no drop shadow, centered proportional labels (`8–10 px` ink height). Reserves a rightmost subitem-mark column only when at least one item has subitems—do **not** place chevrons on every row. | [`background-menu-gesture.gif`](../assets/medley-screenshots/index.md#background-menu-gesture) |
| **Inherited Window menu** | `73 × 132` (`x = 880..952`, `y = 277..408` inclusive) on SEdit's title bar in `med-input-t12d` gen 3: ten `13 px` rows (`Close`, `Snap`, `Paint`, `Clear`, `Bury`, `Redisplay`, `Hardcopy`, `Move`, `Shape`, `Shrink`) inside a `1 px` outline—distinct from SEdit's larger `Commands` menu on Middle-hold at the same coordinate. | [SEdit title-bar contrast](input-and-windows.md#sedit-which-layer-owns-a-binding) |
| **Transient popup active highlight** | **Exact bitwise reverse video of the entire interior row cell**, excluding the `1 px` outer border. Comparing raw `0003-menu-pressed` and `0004-menu-held-exec` shows **precisely `1,261` changed pixels** (`97 × 13` at `(685, 254, 97, 13)`), every changed RGB channel summing to `255` (`a + b = 255`), with zero pixel changes anywhere else in the frame. Moving outside (`0005`) restores `0003` bit-for-bit inside the `113 × 160` menu crop; releasing (`0006`) restores no-menu `0002` bit-for-bit inside that crop. *(Whole-frame identity is not claimed because Who-Line clock/Prompt/Exec can change.)* | [`background-menu-gesture.gif`](../assets/medley-screenshots/index.md#background-menu-gesture) (establishes open, track, clear, and cancel only—no cursor image, no submenu opening, no command execution) |
| **General `MENU` image layout** | [`sources/MENU`][menu-layout] lays out one column by default (`MENUBORDERSIZE=0`, `MENUOUTLINESIZE=max(1, border)`), adding a font-height black title strip only when a title is supplied, and automatically splitting/reordering columns if the menu exceeds screen height (suppressed by explicit grid dimensions). Never hard-code `99 × 145` or 11 rows as a universal menu formula. | [Window/menu dispatch spec](window-menu-reimplementation-specification.md#input-and-menu-inventories) |
| **Attached command menus & palettes** | Compact attached panels beside a parent window rather than a global toolbar. [`MENUSELECT`/`MENUDESELECT`][menu-shade] shades selected attached-menu items using `MENUSELECTSHADE=32800` via `SHADEITEM`—do **not** fill every attached selection with opaque black. | [`filebrowser-recomputed.png`](../assets/medley-screenshots/index.md#filebrowser-recomputed), [`sketch-palette-rectangle.png`](../assets/medley-screenshots/index.md#sketch-palette-rectangle) |
| **Local title menus & object highlights** | Applications combine local title popups and domain-specific object cues: Inspector highlights a selected value in inverse video and prefixes a title tag; Grapher's `Border` draws an explicit rectangular box around a chosen node (an edit command, not generic hover); `apps.sysout`'s Rooms submenu reuses the same inverse-row popup vocabulary without implying Rooms exists in `full.sysout`. | [`dinfo-lookup-menu.png`](../assets/medley-screenshots/index.md#dinfo-lookup-menu), [`inspector-tagged-value.png`](../assets/medley-screenshots/index.md#inspector-tagged-value), [`grapher-boxed-root.png`](../assets/medley-screenshots/index.md#grapher-boxed-root), [`rooms-operations-menu.png`](../assets/medley-screenshots/index.md#rooms-operations-menu) |

## Typography roles and packaged display-font metrics

Do **not** identify fonts on screenshots by visual guesswork, and do **not** confuse
measured ink spans (`8–10 px` on a single word) with a font's line metrics. Keep
**source role assignments** and **packaged `.MEDLEYDISPLAYFONT` container metrics**
strictly separate:

| Logical role | Source-grounded assignment (`STANDARD` fontset) | Packaged container descriptor (height / ascent / descent px) | Observed screen pitch / notes |
| --- | --- | --- | --- |
| **Default output / transcript body** | `DEFAULTFONT` = Gacha 10 ([`FONTPROFILE`][font-defaults], [roles][font-roles]) | `GACHA10-MRR`: **14 / 11 / 3** | Matches ~`14 px` transcript row pitch in `Exec (XCL)` ([`exec-label.png`](../assets/medley-screenshots/index.md#exec-label)); `CMLEXEC` switches input/ordinary/result fonts across evaluation paths ([`CMLEXEC`][exec-font]). |
| **Menus and window titles** | `MENUFONT` & `WINDOWTITLEFONT` = Helvetica 10 ([`FONTPROFILE`][font-defaults], [roles][font-roles]) | `HELVETICA10-MRR`: **13 / 10 / 3** | Matches `13 px` Background Menu and Window Menu row pitch and `13 px` title region inside `15 px`/`17 px` bordered top bands (`8–10 px` ink height). |
| **Bold input / emphasis** | `BOLDFONT` (Exec input) = Helvetica 10 Bold ([`FONTPROFILE`][font-defaults], [roles][font-roles]) | `HELVETICA10-BRR`: **13 / 10 / 3** | Same `13 px` line box as `HELVETICA10-MRR`—preserve weight distinction without changing row pitch. |
| **Small prompts** | `LITTLEFONT` (prompt role) = Helvetica 8 ([`FONTPROFILE`][font-defaults], [roles][font-roles]) | — | Prompt role defined in `STANDARD`; individual file not queried live. |
| **`Who-Line` field names** | Helvetica 8 Bold ([`lispusers/WHO-LINE`][who-options]) | `HELVETICA08-BRR`: **12 / 9 / 3** | Sits inside `16 px` measured `Who-Line` window (`2 px` borders + `12 px` interior). |
| **`Who-Line` field values** | Gacha 8 ([`lispusers/WHO-LINE`][who-options]) | `GACHA08-MRR`: **12 / 9 / 3** | Shares `12 px` cell height with `Who-Line` field names so one horizontal baseline holds across all six fields. |

**Artifact-grounded boundaries:**

- Container metrics above come from the offline parser report
  (`c7305067f2bb893d6aaa6cf435ebbf1441507585ddbd943511047d7f0197229a`) documented in
  [Medley display-font containers and charset dispatch](display-fonts.md), where all 310
  shipped `.MEDLEYDISPLAYFONT` files were checked without extracting glyphs or
  resolving indirect (`ICS`) charset chains.
- Packaged faces such as `CLASSIC10-MRR` (`13 / 10 / 3`) and `CLASSIC12-MRR`
  (`16 / 12 / 4`) are archive facts only—do **not** claim an observed TEdit capture
  rendered those specific files.
- Live guest font objects were not queried for every application, and Medley supports
  alternate FontSets; treat the `STANDARD` role map as the pinned default baseline, not
  an eternal invariant.

## Interaction grammar: pointer, focus, placement, cursors, and scrolling

### Independent pointer hit-testing and guest TTY ownership

**Source-grounded + Observed:** In [`sources/WINDOW`][window-dispatch],
`WINDOW.MOUSE.HANDLER` walks the guest window stack top-down via `WHICHW`. Pointer
entry, leave, motion, copy, and button callbacks fire on the uppermost window under the
cursor **regardless of which Lisp process owns the guest TTY**
([`sources/PROC`][tty]).

- **Hover never moves keyboard focus.** Moving the pointer over an inactive window
  leaves keystrokes going to the current TTY owner (`Tty` in `Who-Line`). Clicking an
  inactive window may run `WINDOWENTRYFN`, transfer TTY ownership, and consume that
  button transition.
- **Host X focus is only an outer envelope.** Focusing the `Medley` X11 client merely
  delivers events into Maiko; internal process scheduling determines who reads them.
- **Three buttons, distinct layers (red/yellow/blue = Left/Middle/Right, NOT accent
  colors):** On the exact same SEdit title-bar coordinate `(880, 408)` in `med-input-t12d`
  gen 3, Middle-hold opens SEdit's `Commands` menu while Right-hold opens Medley's
  generic Window menu ([`sources/SEDIT-WINDOW`][sedit-dispatch],
  [`sources/WINDOW`][window-commands]). Inside SEdit's editing body, Right routes to
  SEdit selection rather than the generic Window menu (source also defines conditional
  guest `Ctrl+Left` for SEdit `Commands`).

### Hold → move → release popups and reversible placement outlines

**Observed + Source-grounded:** Classic Medley popups are press-and-hold interactions
([`sources/MENU`][menu-handler]): pressing down opens the menu, sliding while held
updates the bitwise-inverted current row (with submenu edge/hold and delayed/marked
`POPUP` branches), releasing over an eligible item dispatches it, and releasing outside
cancels cleanly. Full popup callback and failure lifecycles are specified normatively
in [Medley native window menu dispatch](window-menu-reimplementation-specification.md#popup-lifecycle-failure-and-recovery).

When a command asks you to position a new window—witnessed for `PSW` in `med-input-t12d`
gen 2 (`0003-psw-selected` → `0006-psw-confirmed`)—Medley draws a **crisp, square-edged
reversible outline** tracking the pointer over the stippled desktop (and crossing the
logo panel) until an explicit Left press/release commits placement
([`sources/HLDISPLAY`][placement]). Do **not** replace that outline with a translucent
blurred preview card.

### Cursors (unseen in catalog crops)

**Source-grounded:** Maiko defines a `16 × 16` monochrome cursor bitmap
([`inc/display.h`][cursor-size]) and installs an X11 Pixmap cursor separately from
framebuffer `XImage` drawing ([`src/xcursor.c`][x-cursor]); X motion passes
`Visible.x`/`Visible.y` plus hotspot ([`src/xwinman.c`][x-events]), and Lisp restores
the hotspot and flips Y ([input and windows](input-and-windows.md#x-pointer-to-guest-window-and-menu)).
Because the curated screenshots and GIF omit the X11 hardware/pixmap cursor, **do not
reverse-engineer cursor silhouettes from cursor-free catalog images**; model cursors as
bounded integer-hotspot `16 × 16` one-bit states that change contextually.

### Guest conditional scrollbars versus Maiko host rails

**Source-grounded:** Keep two completely different scroll mechanisms separate:

- **Maiko host rails (`22 px`, permanent on client edge):** The `18 px` scrollbar +
  two `2 px` borders on the right and bottom of the `1222 × 822` `Medley` client belong
  to Maiko's outer viewport ([`inc/xdefs.h`][host-width],
  [`src/xlspwin.c`][host-rails]).
- **Medley guest scrollbars (`24 px`, conditional and on-demand):** In
  [`sources/WINDOWSCROLL`][guest-scroll] ([geometry][guest-scroll-geometry]), guest
  scrolling activates only when the pointer enters a precomputed outside margin
  (**left** edge for vertical scroll, **bottom** edge for horizontal scroll) and dwells
  for `100 ms` (`SCROLLWAITTIME`), opening a `24 px` (`SCROLLBARWIDTH=24`) scroll
  window shaded with `SCROLLBARSHADE=32800` and switching among entering/tracking,
  directional left/right, and middle-thumb cursors—subject to content extent/`SCROLLFN`,
  `NOSCROLLBARS`, and screen-edge clipping. (These guest scrollbars and timing are
  source-grounded and were not re-exercised at runtime in this pass.)
- **Scroll wheels:** Core X buttons 4–7 map into keyset encodings, while bundled
  [`lispusers/WHEELSCROLL`][wheel] installs guest wheel interpretation and SEdit
  handlers. Do **not** assume either universal absence of wheel scrolling or one
  universal wheel rule from Maiko's X11 layer alone.

**Style rule:** Do not attach permanently visible modern scrollbars to every guest
window; reserve scroll tracks for on-demand left/bottom margin interaction when content
actually extends past the viewport.

### Window stacking, overlap, and shrunk icons

**Observed + Source-grounded:** Medley windows overlap freely (`Who-Line` over
`PromptWindow`, popups over content, reversible underlay restoration inside the tested
menu crop). [`sources/WINDOW`][stack] separates raising (`TOTOPW`), burying, closing,
reshaping, moving, repainting, and shrinking. Shrinking a window
([`sources/WINDOW`][shrink]) produces a small linked guest **icon window** (generated
from title, bitmap, or custom specification; vetoable by `SHRINKFN`; expanded by
default Middle-click)—not a modern desktop dock or OS taskbar.

## Web implementation mapping and accessibility

Keep visual fidelity and web accessibility strictly separate: preserve Medley's
monochrome geometry and roles while exposing every operation to keyboard and assistive
technology. Label every accessibility deviation explicitly as an **implementation
mapping**, never as a historical Medley binding.

### Recommended CSS tokens (`MEDLEY-261130-X11-MONO` mapping)

```css
[data-lm-profile="medley"] {
  /* Core 1-bit monochrome polarity */
  --lm-paper: #fff;
  --lm-ink: #000;
  --lm-rule: #000;
  --lm-radius: 0;
  --lm-shadow: none;

  /* Observed & sourced pixel geometry (integer px, not pt) */
  --lm-menu-outline: 1px;
  --lm-window-border-default: 2px; /* Boot Exec/Prompt/Who-Line; source nominal WBorder=4 */
  --lm-menu-row-height: 13px;      /* HELVETICA10-MRR container height 13 (10 asc / 3 desc) */
  --lm-transcript-leading: 14px;   /* GACHA10-MRR container height 14 (11 asc / 3 desc) */
  --lm-wholine-height: 16px;       /* 2px borders + 12px interior (HELVETICA08-BRR / GACHA08-MRR) */
  --lm-guest-scroll-width: 24px;   /* Source SCROLLBARWIDTH=24; conditional left/bottom margin */

  /* Project-local font aliases (disclose substitutions; do not equate px cell to CSS pt) */
  --lm-font-body: "Local Medley Gacha 10", ui-monospace, monospace;
  --lm-font-ui: "Local Medley Helvetica 10", sans-serif;
  --lm-font-small: "Local Medley Helvetica 8", var(--lm-font-ui);
}
```

### Desktop stipple and popup highlight recipes

Encode the `4 × 4` `0x8822` desktop stipple as a real 1-bit repeating pattern anchored
to integer pixels (for example a `4 × 4` unsmoothed SVG `data:` image with
`image-rendering: pixelated` at `4px 4px` repeat—not a flat gray hex value):

```css
[data-lm-profile="medley"] .lm-desktop {
  background-color: var(--lm-paper);
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='4' height='4' shape-rendering='crispEdges'%3E%3Crect x='0' y='0' width='1' height='2' fill='%23000'/%3E%3Crect x='2' y='2' width='1' height='2' fill='%23000'/%3E%3C/svg%3E");
  background-size: 4px 4px;
  background-repeat: repeat;
  image-rendering: pixelated;
}

/* Transient popup: 1px outer rule, no shadow, full-cell reverse video inside */
[data-lm-profile="medley"] .lm-popup-menu {
  background: var(--lm-paper);
  color: var(--lm-ink);
  border: var(--lm-menu-outline) solid var(--lm-rule);
  border-radius: 0;
  box-shadow: none;
  padding: 0;
  font-family: var(--lm-font-ui);
}

[data-lm-profile="medley"] .lm-popup-menu [role="menuitem"] {
  min-height: var(--lm-menu-row-height);
  line-height: var(--lm-menu-row-height);
  padding: 0 6px;
  text-align: center;
  background: var(--lm-paper);
  color: var(--lm-ink);
}

/* Transient held/pointer highlight: full interior cell inverts; outer 1px border stays black */
[data-lm-profile="medley"] .lm-popup-menu [role="menuitem"][data-highlighted="true"] {
  background: var(--lm-ink);
  color: var(--lm-paper);
}

/* Accessible roving keyboard focus kept distinct when pointer tracking and keyboard focus differ */
[data-lm-profile="medley"] .lm-popup-menu [role="menuitem"]:focus-visible {
  outline: 1px solid var(--lm-ink);
  outline-offset: -1px;
}

[data-lm-profile="medley"] .lm-popup-menu [role="menuitem"][data-highlighted="true"]:focus-visible {
  outline: 1px dotted var(--lm-paper);
  outline-offset: -1px;
}
```

**CSS cautions (do not skip):**

- **Do not use `aria-current="true"` for transient popup highlighting.** `aria-current`
  marks the current item in a static set or navigation trail, not held pointer
  tracking; use a transient attribute such as `data-highlighted="true"` and keep a
  separate `:focus-visible` indicator whenever pointer hover/hold and roving keyboard
  focus can diverge.

- **Do not apply full-black inversion to attached command panels by default.** Use a
  distinct stippled shade token (`MENUSELECTSHADE=32800` equivalent) for selected
  attached-menu items, ensuring legible contrast when adapted for accessibility.
- **Do not conflate CSS `font-size: 13px` with Medley's `13 px` bitmap cell height.**
  Outline web fonts carry different ascent/descent ratios and internal leading; set
  explicit line heights and disclose any outline substitution.
- **Keep keyboard/TTY ownership explicit and accessible:** Mirror the top-center
  `Who-Line` `Tty` field with a live status indicator (`aria-live="polite"`) and
  visible keyboard focus styling—do not rely on dimming inactive Medley title bars,
  which contradicts the observed interface.
- **Accessible menu and motion adaptations:** Support click-to-open and Arrow/Enter/Esc
  keyboard navigation alongside press-and-hold popups (explicitly documented as modern
  accessibility adaptations), provide a user-selectable high-legibility mode when
  native `12–14 px` bitmap text is too small, and honor `prefers-reduced-motion` for
  documentary gesture animations without fractionally scaling native frames.

## Why Medley stays a separate profile from CADR and Genera

Do **not** blend Medley with `CADR-303-MONO` or `GENERA-85-MONO`
([CADR and Genera interface style guide](../cadr-and-genera-interface-style-guide.md),
[workstation comparison](comparing-lisp-workstations.md)):

| Dimension | `MEDLEY-261130-X11-MONO` (this guide) | `CADR-303-MONO` | `GENERA-85-MONO` |
| --- | --- | --- | --- |
| **UI substrate** | Native Interlisp-D `WINDOW`/`SCREEN`/`MENU`/`FREEMENU`/`WINDOWPROP` (not CLIM) | Flavors `TV` sheets and `TV:MENU` | Layered `TV` + Dynamic Windows (`PRESENT`/`ACCEPT`, output histories; CLIM 2 separate) |
| **Desktop backdrop** | Open `4 × 4` `0x8822` stippled desktop with overlapping windows | Near-full-screen selected window; no stippled root desktop | Framed application surfaces; no stippled root desktop |
| **Window title & focus** | Black top title band (`15`/`17 px` depending on configured font and layout/chrome); title polarity stays inverse when inactive; `Who-Line` `Tty` reports TTY owner | Bottom/top labels inside sheet geometry; active window fills main screen | Framed panes with bottom labels, scroll margins, and selected activity state |
| **Popup highlight** | **Full-cell bitwise reverse video** (`97 × 13` interior cell), `1 px` outer border, no shadow | `1 px` rectangular outline around current item, no drop shadow | `1 px` outline around current item, title strip, heavier lower-right shadow |
| **Status & documentation** | Closeable **top-center** `Who-Line` guest window (`Pkg`/`Rdtbl`/`Tty`/`Dir`/`VMem`/`Time`); no bottom pointer-doc band | Permanent two-row bottom who-line (black-on-white pointer doc + status) | Permanent two-row bottom who-line (reverse-video pointer doc + black-on-white status) |
| **Scrollbars** | Conditional on-demand `24 px` guest left/bottom scroll window (`100 ms` dwell) — distinct from Maiko's `22 px` host rails | Thin TV window-margin scroll region | `14 px` Dynamic Windows left/bottom margin (outlined end boxes, two `50%-GRAY` cables, `33%-GRAY` car) + ragged overflow borders |
| **Shrunk state** | Small linked guest icon window (`SHRINKW`) | Deexposed windows selectable via `System`/`Select` | Activities managed via `Select` / `Select Activity` |

## Conformance levels, common failure modes, and review checklist

### Conformance levels

- **Level 1 (structural conformance):** Preserves monochrome polarity, `4 × 4` stippled
  root surface, overlapping square-cornered windows with top inverse title bands,
  independent TTY ownership reporting via a compact top-center `Who-Line`, full-cell
  reverse-video popup highlights without shadows, distinct attached panels, and absence
  of host-rail chrome on guest windows. Discloses any substituted outline fonts.
- **Level 2 (visual conformance):** Adds exact integer-grid layout matching the
  `STANDARD` role metrics (`14/11/3`, `13/10/3`, `12/9/3`), unsmoothed `4 × 4` `0x8822`
  stipple, exact `1 px` popup outlines with zero padding bleed on full-cell inversion,
  distinct `32800` attached-panel shading, and bounded `16 × 16` integer-hotspot
  contextual cursors—without extracting or redistributing packaged Medley font glyphs
  or the Medley brand logo.
- **Level 3 (behavioral conformance):** Adds `WHICHW` hit-testing, independent guest
  TTY acquisition (`WINDOWENTRYFN`), press-hold-move-release popup tracking and
  submenu/cancel lifecycles, Middle-vs.-Right title-bar layer dispatch, reversible
  placement outlines, and conditional `24 px` left/bottom guest scroll activation. Use
  the normative
  [window/menu specification](window-menu-reimplementation-specification.md),
  [Exec input specification](exec-input-reimplementation-specification.md),
  [SEdit/TEdit input specification](editor-input-reimplementation-specification.md), and
  [`apps.sysout` desktop specification](apps-desktop-reimplementation-specification.md)
  at this level.

### Common failure modes

| Shortcut | Why it fails `MEDLEY-261130-X11-MONO` |
| --- | --- |
| Wrapping every Lisp window in Maiko's `22 px` right/bottom rails | Confuses the outer Maiko X11 host viewport with guest Interlisp windows |
| Dimming inactive window title bars to signal keyboard focus | Contradicts observed runtime (`Exec (XCL)` stays inverse black while SEdit holds `Tty`) |
| Hard-coding one fixed title-bar height (`15 px` or `17 px`) | Ignores per-window configured font and layout/chrome differences (for example SEdit's `2 px` side border with a `17 px` top band vs. Exec's `15 px` top band) |
| Outlining the hovered popup menu item instead of inverting the row cell | Imports CADR/Genera menu grammar in place of Medley's verified `97 × 13` bitwise full-cell inversion |
| Filling attached command-panel selections with solid black | Conflates transient `MENU` inversion with attached `MENUSELECTSHADE=32800` shading |
| Adding a permanent full-width top bar or CADR/Genera bottom who-line | Replaces Medley's compact, closeable, top-center `Who-Line` guest window |
| Drawing permanent modern scrollbars on every window | Ignores Medley's conditional `100 ms`-dwell `24 px` left/bottom `WINDOWSCROLL` design |
| Using flat `#bfbfbf` desktop gray or rounded/shadowed cards | Destroys the crisp `4 × 4` `0x8822` one-bit raster substrate |
| Treating red/yellow/blue mouse names as UI accent colors | Historical Xerox button labels map to Left/Middle/Right, not visual ink colors |
| Mixing `apps.sysout` Rooms/NoteCards menus into a `full.sysout` baseline | Conflates separate boot profiles and optional feature activation |

### Review checklist

- [ ] Is the target explicitly `MEDLEY-261130-X11-MONO` (not CADR, Genera, or an
  unlabeled hybrid), with `apps.sysout` and historical releases kept distinct?
- [ ] Are Maiko's outer `22 px` host rails separated from guest Interlisp windows?
- [ ] Does the desktop use a crisp `4 × 4` `0x8822` repeating mask rather than flat
  gray or antialiasing?
- [ ] Are title bands derived from the configured title font and per-window layout/chrome,
  without using title-bar dimming as a focus marker?
- [ ] Is keyboard/TTY ownership reported independently (such as via a compact,
  closeable top-center `Who-Line`)?
- [ ] Do transient popups use a `1 px` outline, no shadow, subitem marks only when
  needed, and full-cell bitwise reverse video on the active row—while attached panels
  use a distinct shaded selection?
- [ ] Are press-and-hold popups paired with explicitly disclosed keyboard/click
  accessibility adaptations?
- [ ] Are packaged font metrics separated from unverified runtime face claims, with no
  extracted Medley glyph payloads, brand logo copies, or unreviewed screenshot embeds?

## Portable provenance, measurement method, rights, and open limits

### Pinned release and environment identities

All runtime measurements and reviewed excerpts derive from Linux x86-64
[Medley release `medley-261130-635f9f8f_260319-9259716e`][release] (Medley
`635f9f8fa16766529d24b1d09987369b2bdfcc57`, Maiko
`9259716e9a797fefcdb59b6418b00f434c48dc40`):

| Pinned artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` | 183,306,570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `full.sysout` | 11,510,272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `maiko/linux.x86_64/ldex` | 1,285,520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| `MEDLEYDIR-INIT.LCOM` | 2,489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |

Recorded capture environment across all measured sessions: Linux `7.3.0` x86-64, Python
`3.14.8`, Xvfb `21.1.24` (`1280 × 960 × 24`, XTEST enabled, MIT-SHM absent, no TCP
listener, cookie-less connections rejected), Bubblewrap `0.12.0` (user, mount, PID,
IPC, network, and UTS namespaces, read-only release mount, generation-private writable
`/state`—launch-plan evidence where recorded, not a kernel trace), `xdotool`
`4.20260303.1`, selected top-level client `Medley` (window ID `2097153`, screen 0,
`(0, 0)`, `1222 × 822`). Harness captures used ImageMagick `7.1.2-35`; offline RGB8
pixel decoding and scanline verification used ImageMagick `7.1.2-34`.

### Measured session witnesses (raw captures remain local and unpublished)

1. **Background menu geometry & exact `1,261`-pixel inversion:** Session
   `med-visual-xcl-tour-t13g`, generation `000001-64d6b7f66499` (`2026-12-13`
   `04:41:58.704`–`04:42:15.908` UTC), captures `0002-menu-ready.png` through
   `0006-menu-released.png` (`0003` PNG `6fe3f5ad...`, RGB8 `24263bd1...`; `0004` PNG
   `18c8014a...`, RGB8 `82a47d08...`). Actions: move `(683, 293)`, Right-down, move
   `(731, 260)` held, move `(683, 293)` held, Right-up. Host `SIGTERM` (`-15`), Xvfb
   `0`, `forced_stop=true`, no wrapper escalation, no private sysout. Full five-frame
   digests and crop `(677, 141, 113, 160)` matching GIF `dc789b5d...` bit-for-bit are
   recorded in the
   [curated catalog `#background-menu-gesture`](../assets/medley-screenshots/index.md#background-menu-gesture).
2. **SEdit title band, simultaneous inverse Exec title, Middle vs. Right title dispatch,
   and `PSW` placement outline:** Session `med-input-t12d`, generation
   `000003-853ab5078ea7` (`0001-sedit-direct.png`, PNG
   `4954fa334ce8afc2537931ffcbd276c05640d842c109993f6031f486539ec9e1`, RGB8
   `5cc233ecc00762960ccd46d59cb31087b040d49408edd8193f3e32ba6afe3e3e`; guest logout,
   launcher `0`, Xvfb `0`) and generation `000002-b14038f5de35` (`0003-psw-selected`,
   `0006-psw-confirmed`; host-terminated `-15`, older gen-2 sidecar format noted
   separately). Full provenance in
   [input and windows](input-and-windows.md#artifact-and-capture-identity).
3. **`Who-Line` chooser, close, and restore:** Session `obs-t14c`, generation
   `000001-33f9c2bfd39d` (`2026-12-13` UTC; captures `0001`, `0011`, `0013`–`0015`).
   Full action sequence, mid-run harness revision, and shutdown record in
   [system observation](system-observation.md#ui-substrate-runtime-provenance-and-limits).

### Reproducing the pixel and font measurements

From any named local raw capture (without resizing or color normalization):

```sh
magick SOURCE -alpha off -depth 8 rgb:- | sha256sum
# Coalesced native GIF frames (each 113*160*3 bytes):
magick docs/assets/medley-screenshots/background-menu-gesture.gif -coalesce -alpha off -depth 8 rgb:-
```

Read row-major RGB triples at byte offset `3 * (y * width + x)`, verify palette
cardinality via `set(triples)`, compute horizontal/vertical runs and changed-pixel
bounding boxes directly, and assert exact bitwise inversion by checking `a + b == 255`
across every changed RGB channel. For offline `.MEDLEYDISPLAYFONT` container metrics,
run `scripts/inspect-medley-font.py` per
[display fonts](display-fonts.md#reproduce-and-interpret-the-report).

### Rights and publication boundary

No screenshots, font glyphs, brand logos, raw frames, or Help prose are embedded or
redistributed on this page. Curated Medley excerpts linked in the
[curated catalog](../assets/medley-screenshots/index.md) rely on capture-specific U.S.
fair use ([rights review](../screenshot-publication-rights-review.md))—not transferred
rights—remain excluded from repository-wide software and content licenses, and credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders without implying affiliation or endorsement. Any future
re-embedding of a catalog image in a new article requires its own rights review.

### Open limits

The following remain outside current verified measurements and must not be guessed as
profile constants:

- exact runtime cursor artwork (`16 × 16` cursor pixmaps are absent from catalog frames);
- live guest font-object queries across every application, charset indirection
  resolution, and alternate FontSet side effects;
- live runtime exercise of conditional `WINDOWSCROLL` margins, `100 ms` dwell timing,
  scroll cursors, and `WHEELSCROLL` behavior;
- complete timing beyond witnessed action order, hidden application states, and
  arbitrary multi-window overlap interactions; and
- non-`MEDLEY-261130-X11-MONO` configurations: Maiko's 8-bit/color branches, SDL and
  native multiwindow backends, historical Xerox Koto/Lyric/Medley releases, physical
  Alto/D-machine monitors, and `apps.sysout`-only activation surfaces beyond shared
  monochrome vocabulary.

## Primary sources and museum companions

Last verified: 2026-12-13 (UTC).

- Interlisp Project,
  [Medley release `medley-261130-635f9f8f_260319-9259716e`][release] (Medley `635f9f8f`,
  Maiko `9259716e`).
- Pinned Medley sources (`635f9f8fa16766529d24b1d09987369b2bdfcc57`):
  - Windows, desktop shade, titles, dispatch, stacking, and icons:
    [`sources/WINDOW` (boot & initial shade)][boot-window],
    [`sources/WINDOW` (initial regions)][initial-regions],
    [`sources/WINDOW` (title drawing)][title],
    [`sources/WINDOW` (mouse dispatch)][window-dispatch],
    [`sources/WINDOW` (window commands)][window-commands],
    [`sources/WINDOW` (stack operations)][stack], and
    [`sources/WINDOW` (shrink/expand)][shrink].
  - Fonts, Exec, and Who-Line:
    [`sources/FONTPROFILE` (STANDARD fontset)][font-defaults],
    [`sources/FONTPROFILE` (role assignments)][font-roles],
    [`sources/CMLEXEC` (Exec font switches)][exec-font],
    [`lispusers/WHO-LINE` (options)][who-options], and
    [`lispusers/WHO-LINE` (dispatch)][who-dispatch].
  - Menus, SEdit, TTY, placement, and scrolling:
    [`sources/MENU` (image layout)][menu-layout],
    [`sources/MENU` (popup inversion)][menu-highlight],
    [`sources/MENU` (attached shading)][menu-shade],
    [`sources/MENU` (menu handler)][menu-handler],
    [`sources/SEDIT-WINDOW`][sedit-dispatch],
    [`sources/PROC` (TTY ownership)][tty],
    [`sources/HLDISPLAY` (placement outlines)][placement],
    [`sources/WINDOWSCROLL` (scroll activation)][guest-scroll],
    [`sources/WINDOWSCROLL` (scroll geometry)][guest-scroll-geometry], and
    [`lispusers/WHEELSCROLL`][wheel].
- Pinned Maiko sources (`9259716e9a797fefcdb59b6418b00f434c48dc40`):
  [`inc/xdefs.h`][host-width], [`src/xlspwin.c`][host-rails],
  [`src/xinit.c`][ximage], [`src/xwinman.c`][x-events],
  [`inc/display.h`][cursor-size], and [`src/xcursor.c`][x-cursor].
- Museum companions:
  [CADR and Genera interface style guide](../cadr-and-genera-interface-style-guide.md),
  [Comparing Lisp workstations](comparing-lisp-workstations.md),
  [Medley display-font containers and charset dispatch](display-fonts.md),
  [Medley input, window dispatch, and menu selection](input-and-windows.md),
  [Medley native window menu dispatch specification](window-menu-reimplementation-specification.md),
  [Observing processes and performance in Medley](system-observation.md),
  [What Medley's lisp, full, and apps images can do at boot](application-profiles.md),
  [Medley `apps.sysout` desktop activation and input dispatch](apps-desktop-reimplementation-specification.md),
  [Curated Medley runtime screenshots](../assets/medley-screenshots/index.md), and
  [Publishing runtime screenshots for museum documentation](../screenshot-publication-rights-review.md).

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[boot-window]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L206-L271
[initial-regions]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L486-L488
[title]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L1580-L1730
[font-defaults]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FONTPROFILE#L188-L225
[font-roles]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FONTPROFILE#L370-L428
[exec-font]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L1090-L1176
[who-options]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE#L1497-L1534
[who-dispatch]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE#L1697-L1749
[menu-layout]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/MENU#L813-L1016
[menu-highlight]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/MENU#L1217-L1263
[menu-shade]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/MENU#L1604-L1659
[menu-handler]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/MENU#L417-L581
[window-dispatch]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L510-L750
[window-commands]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L3945-L3998
[stack]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L3250-L3339
[shrink]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L2993-L3175
[sedit-dispatch]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-WINDOW#L133-L320
[tty]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PROC#L876-L944
[placement]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/HLDISPLAY#L901-L1101
[guest-scroll]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOWSCROLL#L338-L488
[guest-scroll-geometry]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOWSCROLL#L667-L714
[wheel]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHEELSCROLL#L158-L245
[x-events]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xwinman.c#L181-L258
[ximage]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xinit.c#L330-L364
[host-width]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/xdefs.h#L20-L21
[host-rails]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xlspwin.c#L220-L300
[cursor-size]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/display.h#L16-L17
[x-cursor]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xcursor.c#L55-L187
