---
type: Artifact Analysis
title: Genera 8.5 resident font catalog
description: Evidence-graded inventory of all 89 distinct fonts resident in the inspected Genera 8.5 base world, with unknown application uses left as TODO.
tags: [genera, open-genera, fonts, catalog, preservation]
timestamp: 2026-12-06T14:23:00-05:00
---

# Genera 8.5 resident font catalog

## Bottom line

The inspected Genera 8.5 base world contains 89 distinct resident `FONT` objects and
90 symbol bindings. The extra binding is an alias: `TV:*DEFAULT-FONT*` and
`FONTS:CPTFONT` point to the same `CPTFONT` object. Exact resident `FONT-SPECS`
mappings establish a style or character-set role for 86 objects. No such mapping was
found for `40VR`, `EINY8`, or `VT100`. The release system definition explicitly
groups exactly those three in a module for fonts without character-style mappings.

A character-style mapping is not proof that a particular application uses a font.
The table therefore keeps resident style or role separate from application-specific
use. Application entries identify a named-font reference or a source operation
requesting an exact style that resolves to the listed font on the stock monochrome
screen for the standard character set. The latter use is marked `A+B`. A `TODO`
in that column means a dedicated use beyond the generic font chooser is still open. This avoids inferring purpose from a suggestive font name
or appearance.

## Evidence grades

| Grade | Meaning |
| --- | --- |
| `A` | Decoded directly from the identified VLOD. |
| `B` | Established by a direct call site or mapping in the matching licensed Genera source tree. |
| `A+B` | VLOD evidence corroborated by the matching licensed source tree. |
| `TODO` | Purpose was not established at the requested confidence. |

The tuple notation in the resident column is `family/face/size`, decoded from the
world's `FONT-SPECS` properties. It records how Genera can select a resident font; it
does not assert where an end user would encounter it. “Standard,” “symbol,” “mouse,”
“arrow,” and similar character-set statements are included only where the decoded
mapping and matching font-selection source establish that role.

## What the Graphics Toolkit font chooser does

Each time a symbolic font menu item opens its chooser, the Toolkit enumerates the
interned symbols in the FONTS package and retains those bound to a font object.
For an ordinary entry it uses the object twice, as the menu value and as the
font for drawing its own name. It orders these entries by raster height. Its
explicit non-text list includes eight resident fonts, EDSYMBOL12, HIPPO10,
HIPPO12, MATH10, MATH12, MOUSE, SYMBOL10 and SYMBOL12. Those entries go into
a submenu sorted by font name, without a per-item label font. On selection the
caller takes the name of the returned object. The source rebuilds the list each
time, so adding a font can change the next menu.

This explains a specific consequence for EINY8. Its FONTS binding in the stock
world satisfies the ordinary-entry test, so the chooser would display its name
in EINY8 and allow it to be selected. This is a prediction from source and
world data. The chooser was not exercised in this investigation. A dedicated
use of EINY8 by name remains open.

## Complete inventory

| Font object | Resident style or role | Grade | Application-specific use | Grade |
| --- | --- | --- | --- | --- |
| `40VR` | Loaded by name outside the character-style mappings. | `A+B` | The distributed color-demo `DRAW-DATE` function selects `FONTS:40VR` to render the current date; this was not observed as an active base-world style mapping. | `B` |
| `5X5` | FIX/UPPERCASE/VERY-SMALL | `A` | TV requests this style for the text inside a character lozenge. | `A+B` |
| `BIGFNT` | FIX/ROMAN/VERY-LARGE | `A` | Graphics Toolkit labels the submenu of non-text fonts with BIGFNT. | `B` |
| `BIGFNTB` | FIX/BOLD/VERY-LARGE | `A` | TODO | `TODO` |
| `BIGFNTBI` | FIX/BOLD-ITALIC/VERY-LARGE | `A` | TODO | `TODO` |
| `BIGFNTI` | FIX/ITALIC/VERY-LARGE | `A` | The time parser’s test corpus assigns BIGFNTI to a whole relative-date input. This is a styled parser fixture. | `B` |
| `BOXFONT` | Stand-in font for undefined styles on the standard and symbol character sets. | `A+B` | TODO | `TODO` |
| `CPTFONT` | World default font and FIX/ROMAN/NORMAL screen-style font; also bound as `TV:*DEFAULT-FONT*`. | `A` | Graphics Toolkit uses CPTFONT for the echoed response to a text menu item. The [Munching Squares number pane](../munch-and-munching-squares-reimplementation-specification.md) returned CPTFONT in a stock 8.5 runtime query. | `B` |
| `CPTFONTB` | FIX/BOLD-EXTENDED/NORMAL | `A` | Graphics Toolkit defaults the font of a monochrome command menu item to CPTFONTB. | `B` |
| `CPTFONTBI` | FIX/BOLD-ITALIC/NORMAL | `A` | TODO | `TODO` |
| `CPTFONTC` | FIX/CONDENSED/NORMAL | `A` | TODO | `TODO` |
| `CPTFONTCB` | FIX/BOLD/NORMAL | `A` | Graphics Toolkit sets CPTFONTCB on paging menu items whose action differs from :DISPLAY. | `B` |
| `CPTFONTCC` | FIX/EXTRA-CONDENSED/NORMAL | `A` | Graphics Toolkit sets both Create and Abort in CPTFONTCC when a new project directory is missing. | `B` |
| `CPTFONTI` | FIX/ITALIC/NORMAL | `A` | Graphics Toolkit defaults the label of a monochrome base menu item to CPTFONTI. | `B` |
| `DUTCH14` | DUTCH/ROMAN/LARGE | `A` | Concordia measures record header line height in this style. | `A+B` |
| `DUTCH14B` | DUTCH/BOLD/LARGE | `A` | The Joshua Queens demo requests this style for its title pane. | `A+B` |
| `DUTCH14BI` | DUTCH/BOLD-ITALIC/LARGE | `A` | TODO | `TODO` |
| `DUTCH14I` | DUTCH/ITALIC/LARGE | `A` | NSage selects this screen style for large italic Century Schoolbook body text. | `A+B` |
| `DUTCH20` | DUTCH/ROMAN/VERY-LARGE | `A` | Zmail backtranslates DUTCH20 to supply missing character-type mapping 0 when decoding the old Japanese header (48 or the default 24 branch). | `B` |
| `DUTCH20B` | DUTCH/BOLD/VERY-LARGE | `A` | Zmail backtranslates DUTCH20B to supply missing character-type mapping 1 when decoding the old Japanese header (48 or the default 24 branch). | `B` |
| `DUTCH20BI` | DUTCH/BOLD-ITALIC/VERY-LARGE | `A` | TODO | `TODO` |
| `DUTCH20I` | DUTCH/ITALIC/VERY-LARGE | `A` | TODO | `TODO` |
| `EDSYMBOL12` | Editor-symbol character set and SYMBOLS-IN-EDITOR-BUFFER faces, including FIX and body-family mappings. | `A+B` | NSage maps its editor-buffer symbol face to EDSYMBOL12 at normal size, including the fixed and body families. | `B` |
| `EINY7` | FIX/ROMAN, ITALIC, BOLD, BOLD-ITALIC, BOLD-EXTENDED, CONDENSED, and EXTRA-CONDENSED at VERY-SMALL. | `A` | The Joshua circuit demo requests this style for a label at the output wire of an adder or multiplier. | `A+B` |
| `EINY8` | Loaded by name outside the character-style mappings. | `A+B` | TODO | `TODO` |
| `EUREX21I` | EUREX/ITALIC/VERY-LARGE | `A` | TODO | `TODO` |
| `EUREX24I` | EUREX/ITALIC/HUGE | `A` | Flavor Examiner requests this style for its title pane. | `A+B` |
| `HIPPO10` | GREEK/SMALLBODY for FIX, CENTURYSCHOOLBOOK-BODY, and SANS-SERIF-BODY. | `A` | NSage selects HIPPO10 for Greek in its sans-serif small-body screen mapping. | `B` |
| `HIPPO12` | GREEK at NORMAL, SMALL, LARGE, and title sizes for FIX and body families; also DEVICE-FONT/HIPPO12/NORMAL. | `A` | NSage’s window output device selects HIPPO12 for the em dash. | `B` |
| `HL10` | SWISS/ROMAN, CONDENSED, and CONDENSED-CAPS at SMALL. | `A` | Graphics Toolkit selects HL10 for the save and load choices in its library menu. | `B` |
| `HL10B` | SWISS/BOLD, BOLD-EXTENDED, and BOLD-CONDENSED-CAPS at SMALL. | `A` | The Queens demo requests this style for the Statistics, N Queens Commands and Solutions margin labels. | `A+B` |
| `HL10BI` | SWISS/BOLD-ITALIC/SMALL | `A` | Document Examiner requests this style for its Current Candidates margin label. | `A+B` |
| `HL10I` | SWISS/ITALIC/SMALL | `A` | The small Distribution frame requests this style for its Default Parameters margin label. | `A+B` |
| `HL12` | SWISS/ROMAN/NORMAL | `A` | Flavor Examiner requests this style for its command menu. | `A+B` |
| `HL12B` | SWISS/BOLD/NORMAL | `A` | The Terminal frame requests this style for its bottom margin label. | `A+B` |
| `HL12BI` | SWISS/BOLD-ITALIC/NORMAL | `A` | Flavor Examiner requests this style for the instruction above its command interactor. | `A+B` |
| `HL12I` | SWISS/ITALIC/NORMAL | `A` | Zmail’s filter processor assigns HL12I to the NOT-PROCESSED entry when constructing its selection menu. | `B` |
| `HL14` | SWISS/ROMAN and CONDENSED at LARGE. | `A` | The Queens demo requests this style for its command menu and solutions display. | `A+B` |
| `HL14B` | SWISS/BOLD and BOLD-EXTENDED at LARGE. | `A` | Presentation Inspector requests this style for its title pane. | `A+B` |
| `HL14BI` | SWISS/BOLD-ITALIC/LARGE | `A` | Document Examiner requests this style for its title pane. | `A+B` |
| `HL14I` | SWISS/ITALIC/LARGE | `A` | The Joshua Samaritan example requests this style for the subtitle of the Jericho logo. | `A+B` |
| `HL8` | SWISS/ROMAN/VERY-SMALL | `A` | The system herald sets this style around its legal fine print. | `A+B` |
| `HL8B` | SWISS/BOLD/VERY-SMALL | `A` | TODO | `TODO` |
| `HL8BI` | SWISS/BOLD-ITALIC/VERY-SMALL | `A` | TODO | `TODO` |
| `HL8I` | SWISS/ITALIC/VERY-SMALL | `A` | TODO | `TODO` |
| `JESS11` | JESS/ROMAN/SMALL | `A` | TODO | `TODO` |
| `JESS11B` | JESS/BOLD/SMALL | `A` | TODO | `TODO` |
| `JESS11I` | JESS/ITALIC/SMALL | `A` | TODO | `TODO` |
| `JESS13` | JESS/ROMAN/NORMAL | `A` | TV requests this style for the confirmation prompt prefix. | `A+B` |
| `JESS13B` | JESS/BOLD/NORMAL | `A` | TODO | `TODO` |
| `JESS13I` | JESS/ITALIC/NORMAL | `A` | TODO | `TODO` |
| `JESS14` | JESS/ROMAN/LARGE | `A` | The default branch of the TV mouse confirmation function sets its Yes and No choices in JESS14. | `B` |
| `JESS14B` | JESS/BOLD/LARGE | `A` | TV requests this style for the message in its confirmation prompt. | `A+B` |
| `JESS14I` | JESS/ITALIC/LARGE | `A` | Peek’s mode command menu mixin gives its entries this default style. | `A+B` |
| `MATH10` | MATH/SMALLBODY for FIX, CENTURYSCHOOLBOOK-BODY, and SANS-SERIF-BODY. | `A` | NSage selects MATH10 for math in its sans-serif small-body screen mapping. | `B` |
| `MATH12` | MATH at NORMAL, SMALL, LARGE, and title sizes for FIX and body families. | `A` | NSage selects MATH12 for math in its normal sans-serif body screen mapping. | `B` |
| `MEDFNT` | FIX/ROMAN/LARGE | `A` | Zmail requests this style for its medium and big button panes. | `A+B` |
| `MEDFNTB` | FIX/BOLD/LARGE | `A` | Trace Options requests this style for Abort and Do It. | `A+B` |
| `MEDFNTBI` | FIX/BOLD-ITALIC/LARGE | `A` | TODO | `TODO` |
| `MEDFNTI` | FIX/ITALIC/LARGE | `A` | TODO | `TODO` |
| `MOUSE` | FIX/ROMAN/NORMAL for the mouse character set. | `A+B` | The Screen Editor measures and draws the directional arrow in an exit target with MOUSE. | `B` |
| `NARROW` | FIX/ROMAN/NORMAL for the arrow character set. | `A+B` | The TV choice-window mixin selects NARROW for its default current-item mark. | `B` |
| `SWISS12-CCAPS` | SWISS/CONDENSED-CAPS/NORMAL | `A` | Flavor Examiner requests this style for its command interactor and output display. | `A+B` |
| `SWISS12B-CCAPS` | SWISS/BOLD-CONDENSED-CAPS/NORMAL | `A` | TV initializes its mouse documentation area style to this triple. | `A+B` |
| `SWISS20` | SWISS/ROMAN/VERY-LARGE | `A` | TODO | `TODO` |
| `SWISS20B` | SWISS/BOLD/VERY-LARGE | `A` | The Joshua planning demo requests this style for the label of a drawn block. | `A+B` |
| `SWISS20BI` | SWISS/BOLD-ITALIC/VERY-LARGE | `A` | NSage selects this screen style for italic and bold-italic level-five titles. | `A+B` |
| `SWISS20I` | SWISS/ITALIC/VERY-LARGE | `A` | TODO | `TODO` |
| `SYMBOL10` | SYMBOL/SMALLBODY for FIX, CENTURYSCHOOLBOOK-BODY, and SANS-SERIF-BODY. | `A` | NSage selects SYMBOL10 for symbols in its sans-serif small-body screen mapping. | `B` |
| `SYMBOL12` | Symbol character set and SYMBOL faces at normal, small, large, and title sizes across FIX and body families; also SWISS/ROMAN/NORMAL. | `A+B` | NSage’s window output device selects SYMBOL12 for its paragraph and limited-paragraph signs. | `B` |
| `TINY` | FIX/ROMAN, ITALIC, BOLD, and BOLD-ITALIC at TINY. | `A` | The Hollerith Editor draws its small card numbers with TINY. | `B` |
| `TR10` | DUTCH/ROMAN/SMALL | `A` | The small Distribution frame requests this style for its top-level and recast command menus. | `A+B` |
| `TR10B` | DUTCH/BOLD/SMALL | `A` | NSage selects this screen style for small bold Century Schoolbook body text. | `A+B` |
| `TR10BI` | DUTCH/BOLD-ITALIC/SMALL | `A` | NSage selects this screen style for small bold-italic Century Schoolbook body text. | `A+B` |
| `TR10I` | DUTCH/ITALIC/SMALL | `A` | TV supplies this style when a margin scroll region omits its message style. | `A+B` |
| `TR12` | DUTCH/ROMAN/NORMAL | `A` | Zmail backtranslates TR12 to supply missing character-type mapping 2 when decoding the old Japanese header (16, 48 or the default 24 branch). | `B` |
| `TR12B` | DUTCH/BOLD/NORMAL | `A` | Zmail backtranslates TR12B to supply missing character-type mapping 3 when decoding the old Japanese header (16, 48 or the default 24 branch). | `B` |
| `TR12BI` | DUTCH/BOLD-ITALIC/NORMAL | `A` | The Joshua Factory Simulator requests this style for the Production Model margin label. | `A+B` |
| `TR12I` | DUTCH/ITALIC/NORMAL | `A` | Zmail backtranslates TR12I to supply missing character-type mapping 4 when decoding the old Japanese header (16, 48 or the default 24 branch). | `B` |
| `TR8` | DUTCH/ROMAN/VERY-SMALL | `A` | Concordia measures environment header line height in this style. | `A+B` |
| `TR8B` | DUTCH/BOLD/VERY-SMALL | `A` | TODO | `TODO` |
| `TR8BI` | DUTCH/BOLD-ITALIC/VERY-SMALL | `A` | TODO | `TODO` |
| `TR8I` | DUTCH/ITALIC/VERY-SMALL | `A` | Show Flavor Handler uses a control string that names TR8I for the abbreviated method-call label in a combined-method listing. | `B` |
| `TVFONT` | FIX/ROMAN, CONDENSED, and EXTRA-CONDENSED at SMALL. | `A` | The Hollerith Editor draws the typed character above its punched column with TVFONT. | `B` |
| `TVFONTB` | FIX/BOLD-EXTENDED/SMALL | `A` | Graphics Toolkit labels its scrolling group’s up and down controls with TVFONTB. | `B` |
| `TVFONTBI` | FIX/BOLD-ITALIC/SMALL | `A` | TODO | `TODO` |
| `TVFONTCB` | FIX/BOLD/SMALL | `A` | TODO | `TODO` |
| `TVFONTI` | FIX/ITALIC/SMALL | `A` | Graphics Toolkit uses TVFONTI for the choice to create a project in its project menu. | `B` |
| `VT100` | Loaded by name outside the character-style mappings. | `A+B` | The ANSI terminal simulator selects `FONTS:VT100` as its alternate graphic character set for VT100-compatible terminal handling. | `A+B` |

## Specimen sheets

Run the tracked extractor as described in
[Extracting resident fonts from a Genera world](extracting-resident-fonts.md) to
produce one PNG sheet per table row under `build/fonts/genera/sheets/`. The filename
is the lowercase font object name plus `.png`; `SWISS12-CCAPS`, for example, becomes
`swiss12-ccaps.png`. Sheets label character codes in octal and mark each decoded
baseline with a pale horizontal line.

The direct licensed-world PNGs remain intentionally absent from this repository and
under ignored `build/fonts/genera/`. The separate public [Genera Fonts specimen
gallery](https://github.com/htayj/genera-fonts/blob/892fa057622389b43cdd8f725dc5a2384ab656f8/SPECIMENS.md)
provides one deterministic specimen for each of the same 89 resident objects under
that repository's bounded U.S. “typeface as typeface” publication notice. This
separation keeps the local extraction rule intact while providing a reviewed public
visual/font reproduction.

## Limits and next research steps

Dedicated uses are identified for 63 of the 89 fonts. For the other 26, the
Toolkit chooser provides a general use but a dedicated application use remains open. Raising
confidence requires a broader cross-reference of compiled functions and source call
sites, or tracing style selection in a running world. Appearance, naming conventions,
and analogous CADR uses are not sufficient evidence for a Genera application claim.

In the NSage monochrome screen definitions, lines 705 and 719–720 of `defs-io.lisp.~51~` select the three Dutch styles by body size and face. Lines 573–575 and 774–776 select the Swiss style by title level and face. The resident mappings identify the corresponding four font objects. Actual document display on a particular device requires a separate observation.

Two further identifications come from character-style escapes embedded in executable string literals. In `flavor/examine.lisp.~4032~`, lines 1842–1860, Show Flavor Handler passes the styled label to GFORMAT when displaying an ordinary method call in abbreviated code. In `io1/timpar.lisp.~123~`, line 1956, the styled text is a time-parser test input among several cases that vary the typography of date words. The test driver iterates the corpus at line 2015. This use establishes which font the fixture names. Whether a particular test session rendered those glyphs is unknown.

Other style escapes occur in editable source headings and comments. For example, BIGFNTB marks a heading in the Variable Monitor source, and CPTFONTBI marks a compiler comment. Those locations establish the authors’ use of the fonts in source text. An application-display attribution for these two fonts remains open.

The system declaration and the resident property scan agree on three exceptions:

- `EINY8`: a case-insensitive whole-name search of all 1,794 regular
  `*.lisp.~N~` members of the inspected release tar found the name only in
  `sys/sysdcl.lisp.~1059~`. The Toolkit chooser reaches it by enumeration;
- `40VR`: its source call site is known, but no active base-world style mapping was
  found; and
- `VT100`: its terminal role is established even though it has no resident
  `FONT-SPECS` mapping.

The separate [extraction note](extracting-resident-fonts.md#validation-result) records
the BDF differences for `EUREX21I` and `TVFONTI`; those format-comparison findings do
not change the style mappings recorded here.

## Reproducibility record

- artifact: licensed `Genera-8-5.vlod`;
- size: 54,804,480 bytes;
- SHA-256: `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672`;
- inventory method: direct offline traversal of named rank-two one-bit `FONT` arrays,
  followed by a symbol-binding and `FONT-SPECS` property scan;
- result: 89 distinct objects, 90 bindings, 86 objects with exact resident style
  mappings, and three without such mappings.

Licensed Genera 8.5 source evidence was inspected locally and is identified here only
by artifact-relative path, without quotation or redistribution:

- `sys.sct/sys2/character-styles.lisp.~214~` for character-style font selection;
- `sys.sct/nsage/defs-io.lisp.~51~` and
  `sys.sct/nsage/sage-defs.lisp.~417~` for character-set roles;
- `sys.sct/network/telnet.lisp.~1600~` for the ANSI/VT100 alternate graphics use;
- `sys.sct/color/demo/testpat.lisp.~36~` for `DRAW-DATE` and `40VR`; and
- `sys.sct/sys/sysdcl.lisp.~1059~` for system font declarations.

The following application call sites were checked on 2026-12-06 in the 8.5
release tree. The entries identify either a named font or a style requested by the application.
Whether the corresponding application ran in the stock VLOD is a separate
runtime question. Paths are relative to `sys.sct/`.

| Source | Bytes | SHA-256 |
| --- | ---: | --- |
| `color/graphics-toolkit/menu-items.lisp.~225~` | 143924 | `077dca8895731f6ea2e04a27df97d9efc69e7c014b17b19b5e7c02cdc7327265` |
| `demo/hcedit.lisp.~4011~` | 12687 | `1fb43a7c57bcf8d87ab873c42eac5371d8595a1571dffa219bd0dccefd377bb4` |
| `zmail/rule.lisp.~1504~` | 13078 | `c8916147921c14b21980568ec589935b7cb9197ca01cbb9908bd1a6b8d25b09c` |
| `window/sysmen.lisp.~250~` | 52798 | `2f54fdb15335fc7f9f9f5c47a03f1ad2a5803d86787267949825f23853363f4c` |
| `window/scred.lisp.~181~` | 94187 | `d0756bb5102789ad748a08bb1087166c9e13f071ec233adbeca1730107d1e542` |
| `window/choice.lisp.~304~` | 141498 | `39402085e534848c418a451f307df4072d4dc4cbce4ad98685aed0d45995e635` |
| `nsage/devices.lisp.~115~` | 19156 | `580e3e20e46aca2364ab3eb45afa6c91269dee426653e45ccfc0dfc662b924d2` |

The following source lookup identifies the additional named-font and exact-style
uses above. Paths are relative to `sys.sct/`.

| Application entries | Source | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| DUTCH20, DUTCH20B, TR12, TR12B, TR12I | `zmail/fat-strings.lisp.~1524~` | 42622 | `f108a30547a5a74705ad6e1465920de40bad369ced4a1e6b12155d892d17edc7` |
| BIGFNTI | `io1/timpar.lisp.~123~` | 80342 | `8544c63ed636745318dcde9d6d4ef77bc5fa9ec888158276fc7db09cfc7a34f1` |
| TR8I | `flavor/examine.lisp.~4032~` | 116658 | `a77cce235d5e58daba7fae09921ce6ade746948741dfb7317f46e5435c0bd649` |
| DUTCH14I, EDSYMBOL12, HIPPO10, MATH10, MATH12, SWISS20BI, SYMBOL10, TR10B, TR10BI | `nsage/defs-io.lisp.~51~` | 41282 | `8f46dddbf78127dcf240b08db9acea8a913659281dc95afe5253c5c5f03326ec` |
| CPTFONTCC | `color/graphics-toolkit/menu-items.lisp.~225~` | 143924 | `077dca8895731f6ea2e04a27df97d9efc69e7c014b17b19b5e7c02cdc7327265` |
| JESS13, JESS14B, MEDFNTB | `window/sysmen.lisp.~250~` | 52798 | `2f54fdb15335fc7f9f9f5c47a03f1ad2a5803d86787267949825f23853363f4c` |
| EUREX24I, HL12, HL12BI, SWISS12-CCAPS | `flavor/examine-window.lisp.~4012~` | 11939 | `dad4ec739d436bff81d46f0bb435092bb954647c8c3d7cd0a7220ad2a47b58eb` |
| DUTCH14B, HL10B, HL14 | `joshua/examples/tms-examples.lisp.~207~` | 30857 | `87c68d4f78e80436db10ec985ec7130ddff09beeea4cf5d3b422235f4315278c` |
| DUTCH14, TR8 | `concordia/markup-diagrams.lisp.~315~` | 146469 | `d716632f0e10cfe23a4bf6b3dacd474e8a7c4e4da3f12ee643ac643784bb09cd` |
| HL14BI, HL10BI | `nsage/ddex/examiner.lisp.~81~` | 31580 | `dece335c917703acf440812d857af0e3e1d03dfe2b8118d21efcf6bfe4c22654` |
| TR10, HL10I | `distribution/distribute-frame.lisp.~4040~` | 56321 | `a9aba96d2e276d4ff5d18e617c55ab9033e1ccf3e3086b8c23d5dc296ba07adc` |
| SWISS12B-CCAPS | `window/wholin.lisp.~361~` | 86567 | `8898577e729d1353d49c8ca990d229abe387c39e53d1b8b3ce1a8e5d806bbadb` |
| 5X5 | `window/shwarm.lisp.~491~` | 87747 | `86835ffd3b3baff996d57b6ebdc93ca902a9c592d02778a4c326090b58d5ee06` |
| HL8 | `sys2/herald.lisp.~149~` | 39993 | `5fecb8a9a54f7fbe38e34ae61b35f0c07935101446d11861cdb3c9906df96f40` |
| HL12B | `network/telnet.lisp.~1600~` | 142464 | `8560d82fc6327e1638769d200c6b9aa32b47a486de4ecdeb7484b1715e8239e5` |
| HL14I | `joshua/examples/samaritan.lisp.~222~` | 76437 | `63954b44d0237b071317e759e106bd5d4805be2d6c34254d56385ed345afe984` |
| SWISS20B | `joshua/examples/planning-examples.lisp.~211~` | 67206 | `66adc8471050693ef7ee3c0669d8e47ad8faa0894912e090f2b13c26c7873685` |
| MEDFNT | `zmail/button-panes.lisp.~1505~` | 9966 | `79a815ad174a986df7d52cdaa1fd59a566b960d609e1053f68a6c74700305b8b` |
| JESS14I | `window/peek.lisp.~4073~` | 53972 | `5e77404cbd17c26b21d457a99354da3c0a755b696597e35e8749b37596b56bcf` |
| TR10I | `window/choice.lisp.~304~` | 141498 | `39402085e534848c418a451f307df4072d4dc4cbce4ad98685aed0d45995e635` |
| EINY7 | `joshua/examples/ht-example.lisp.~207~` | 66441 | `73431bc415344dddcc63f1e1aa9432bbf24dedd5a6eab03a968e78389a26bf1b` |
| HL14B | `dynamic-windows/presentation-inspector.lisp.~4053~` | 45825 | `9f20e13acd39201e73fee30d6890275aaf9d0b745f6b2089dfad0e05869f494d` |
| TR12BI | `joshua/examples/widget-factory.lisp.~11~` | 25692 | `5b79248e6eb60239c19df845fefa7ee40dce69e5f890fe8e8c704c84e1b4fe77` |

The three exceptional fonts occur together in the serial fonts subsystem of
`sys/sysdcl.lisp.~1059~` (39,497 bytes, SHA-256
`3bb5fad39feb2d174c53b94ea7b726a6f3fa3de1ec18a1293352bb68027c1584`).
The searched release tar containing `symbolics/sys.sct/` has SHA-256
`07bf8e17cd1fa6d83dcc068ce21757edb1ef78a3ead7160ac51b8e160c541897`.
