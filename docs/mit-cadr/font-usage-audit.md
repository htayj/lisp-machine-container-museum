---
type: Artifact Analysis
title: MIT CADR font usage audit
description: Evidence-graded uses and explicit unknowns for every source-backed and compiled-only font in System 46, with release-specific LM-3 and ITS printer evidence.
tags: [mit-cadr, fonts, source-analysis, user-interface, preservation]
timestamp: 2026-12-06T15:07:00-05:00
---

# MIT CADR font usage audit

## Conclusion

The audit identifies a role for **37 of 88 source-backed names** and **11 of 17 compiled-only names**. The System 46 tree records executable consumers for 17 source-backed names, three printer-name matches and three uses described in period documents. Maintained System 303 code supplies six further screen roles and five Dover translation rules. ITS printer workflows account for three more source-backed names.

For the compiled-only names, System 46 code selects two fonts. Dated reports identify two more uses, in System 32.1 and a 1982 report referring to system 218. System 303 code selects three fonts and translates one TV font name for Dover output. ITS documents select three printer resources. A reference to a logical name alone leaves the historical raster version open.

The System 99 partition confirms three of those screen consumers in an earlier preserved source collection. The German number printer selects `S35GER`, the Zmail universe editor selects `HL12BI`, and ZWEI extended search uses `SEARCH`. The check leaves 51 source-backed names and six compiled-only names without a specific application purpose. [System 99 records](#system-99-application-records)

The machine-readable companion is the
[`font-usage-catalog.json`](font-usage-catalog.json). It has one entry for every
source-backed logical name and every compiled-only logical name. Where later evidence establishes a role, `primary_snapshot_status` preserves the narrower System 46 tree finding. The 62 retained
alternate source representations inherit the result of their logical name; the
snapshot contains no evidence that an application selected one recovered source
variant rather than another.

## Scope and method

The audit uses the complete `src/` tree of
[`mietek/mit-cadr-system-software`](https://github.com/mietek/mit-cadr-system-software/tree/8e978d7d1704096a63edd4386a3b8326a2e584af/src)
at commit `8e978d7d1704096a63edd4386a3b8326a2e584af`, the same revision used by the
[source recovery](font-sources-and-recovery.md). The later-source comparison uses LM-3 Fossil check-in
`4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91`. A program in this checkout supplies System 303 source evidence. Mail preserved alongside it is attributed to the release named by the sender.

For each of the 88 logical names in the tracked asset catalog, the audit searched
case-insensitively for:

- exact symbols, including `FONTS:<name>`;
- ITS filenames such as `LMFONT;<name>` and QFASL load declarations;
- editor mode lines, document-font directives, generated XGP font tables, manuals,
  bug mail, and source comments;
- binary files treated as text, which exposed otherwise missed evidence in an
  archived editor environment and generated document output;
- plausible aliases only when another source established the mapping.

The follow-up searched all 79 then-unresolved logical names (65 source-backed and 14 compiled-only) in both source trees, including versioned files, physical QFASL names and names assigned by the System 303 equivalence file. The literal scan used case-insensitive name boundaries with letters, digits and hyphens as constituents. In System 46, 193 files outside `lmfont/` shared the first five bytes of `lmdemo.qfasl`. After unpacking them into little-endian 16-bit units, inspection of candidate short symbol and string groups (opcodes 3 and 44) recovered the known NONS and NONM references. Neither older physical filename (N43XMS or NTOG) nor any unresolved logical name appeared in those printable literals. This check omits other binary formats, extended groups and constructed names.

The ITS comparison checked named KST files, formatter source, control-F font changes in documents, and the printing guide against the program manual. ITS examples establish printer roles in their own environment. [Pinned ITS tree](https://github.com/PDP-10/its/tree/f036013539366d98db22723a50315aff58d1a166)

Candidate matches were checked in context. Common-word collisions such as `BUG`,
`MOUSE`, `SEARCH`, and `SHIP` were rejected unless the context was font-specific.
The `ST6`, `ST8`, and `ST10` strings in `cadr/stat.drw` are hardware signal labels,
not font uses. The ordinary word “pronto” is not evidence for `PRONTO`.

The zero-hit boundary is necessarily limited. The window system can
[construct and load an `LMFONT` filename from a symbol](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/sheet.382#L483-L504),
and ZWEI can
[read an arbitrary font ID from the minibuffer](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/nzwei/font.22#L69-L85)
or load names computed from
[buffer font metadata](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/nzwei/font.22#L101-L120).
This is why the negative result is “no specific use established by preserved
literal references,” never “unused.”

Two shared references define important negative boundaries:

- [`fcmp.xfile`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmfont/fcmp.xfile#L1-L92)
  calls its list essentially the archive directory, copies out the AST members, and
  compiles them. Presence there proves a source-build operation, not an application
  role.
- [`pkgdcl.230`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm/pkgdcl.230#L61-L81)
  declares the standard `FONTS` package files. Presence there proves planned system
  loading, not why a font was loaded.

## Evidence classes

| Evidence class | Source-backed | Compiled-only |
| --- | ---: | ---: |
| System 46 executable | 17 | 2 |
| System 303 executable | 6 | 3 |
| System 303 Dover translation | 5 | 1 |
| Printer resource | 6 | 3 |
| Documented use | 3 | 2 |
| Reported use only | 0 | 0 |
| Standard load only | 0 | 0 |
| Source build only | 39 | 0 |
| Source only | 12 | 0 |
| Compiled inventory only | 0 | 6 |
| **Total** | **88** | **17** |

## Direct runtime uses

Fifteen selectors survive as Lisp source. The two additional consumers below survive as compiled demo code.

| Logical name | Established role | Direct evidence |
| --- | --- | --- |
| `43VXMS` | Numeric/current-value display in `MUNCH`; text in `LEXIPHAGE`. | [`hacks.188`, `MUNCH`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/hacks.188#L207-L222), [`hacks.188`, `LEXIPHAGE`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/hacks.188#L470-L484) |
| `5X5` | Tiny text in compact boxed screen elements and labels in the system-menu layout. | [`shwarm.160`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/shwarm.160#L864-L881), [`sysmen.104`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/sysmen.104#L564-L572) |
| `ARROW` | Glyphs for otherwise invisible format-effectors; old-window mouse and rectangle-selection blinkers. | [`tv.347`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio/tv.347#L140-L160), [`mouse.139`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm2/mouse.139#L168-L203) |
| `BIGFNT` | SUPDUP's conspicuous machine-in-use message, prominent questionnaire buttons, and the `PRINT-BIG` helper. | [`supser.66`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/supser.66#L684-L710), [`quest.42`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/quest.42#L391-L401), [`hacks.188`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/hacks.188#L527-L539) |
| `CPTFON` / `CPTFONT` | Default font of the cold-load, CPT, and main screens and their initial text-output structures. `CPTFON` is the source/QFASL artifact name whose cold load provides runtime `FONTS:CPTFONT`; this is an operational name mapping, not evidence for a separate runtime `FONTS:CPTFON` alias. | [`coldut.22`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm/coldut.22#L957-L965), [`tv.347`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio/tv.347#L487-L507), [`shwarm.160`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/shwarm.160#L887-L900) |
| `HL10` | Unselected choice text in the choose-variable-values interface. | [`choice.12`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/choice.12#L751-L763) |
| `HL10B` | Selected choice text in the choose-variable-values interface. | [`choice.12`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/choice.12#L757-L763) |
| `HL12B` | The inspector window's `Empty` label. | [`inspct.80`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/inspct.80#L26-L39) |
| `HL12I` | Special choices displayed at the top of multiple-choice menus. | [`menu.29`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/menu.29#L782-L802) |
| `MEDFNT` | Default screen-menu font and questionnaire button text. | [`menu.29`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/menu.29#L101-L116), [`quest.42`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/quest.42#L198-L207) |
| `METS` | Default label font of the questionnaire frame. | [`quest.42`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/quest.42#L78-L84) |
| `MOUSE` | Standard mouse, rectangle-selection, and scrolling blinkers; also meter indicator strings. | [`mouse.149`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/mouse.149#L141-L148), [`ppk.2`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/moon/ppk.2#L100-L110) |
| `TOG` | Switch-register state glyphs in the display hacks. | [`hacks.189`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/hacks.189#L307-L333) |
| `TR10I` | Default font for new-window-system margin-scroll messages such as `More above` and `More below`. | [`choice.12`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/choice.12#L201-L211) |
| `TVFONT` | Formatted numeric tick labels on an SB dial face. | [`ppk.2`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/moon/ppk.2#L82-L96) |

Two additional build-list entries have identifiable consumers in the compiled System 46 demonstration driver. At zero-based 16-bit units 206 and 254 of `LMDEMO QFASL`, guarded load forms request NONS and NONM from MC or AI when the corresponding FONTS symbol is unbound. The compiled `DEMO-INTRODUCTION` frame at unit 2002 references NONS together with its introduction text window. The `MACSYMA-DEMO` frame at 2583 references NONM together with its title window. This identifies application consumers for both fonts. The selected raster variants and visible rendering still need a matching world. [Binary identity and inspection method](software-areas-and-applications.md#what-the-system-46-demo-binaries-install)

## Document-output name matches

These references establish use of a printer or formatter resource with the same
name. They do **not** establish that the XGP or Dover resource is byte-for-byte or
glyph-for-glyph identical to the recovered `LMFONT` screen source.

| Logical name | Qualified finding | Evidence |
| --- | --- | --- |
| `25FR3` | The Lisp Machine progress report switches to slot 0 for its abstract text. The CADR document switches to slot 5 for instruction-register descriptions, including the odd-parity bit and source address. Both slots name `25FR3 KST`. The exact print-time raster remains unknown. | [`paper.105` slot map](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmdoc/paper.105#L1-L10), [abstract](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmdoc/paper.105#L49-L60), [`cadr.164` slot map](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmdoc/cadr.164#L1-L10), [instruction-register text](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmdoc/cadr.164#L184-L187) |
| `GACHA8` | The preserved editor environment assigns it to normal text when reformatting Interlisp prettyprinter output for Dover. Which recovered AST or Alto raster variant corresponds to the printer font is unknown. | [`lunar.:ej`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/moon/lunar.%3Aej#L492-L505) |
| `MATH10` | Generated XGP output actually selects slot 9 twice for an error-handler right-arrow prompt and once for a greater-than-or-equal relation; the other eight preserved XGP bodies only declare it. Exact recovered raster-variant identity is unverified. | [`operat.xgp`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwind/operat.xgp#L883), [`stream.xgp`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwind/stream.xgp#L238), [XGP font-selection format](https://github.com/PDP-10/its/blob/8ea145f42cabccfad054321a35e1493c1c67970c/doc/info/xgp.24#L427-L432) |

## Contemporary use without a surviving selector

| Logical name | Evidence boundary | Evidence |
| --- | --- | --- |
| `BUG` | A contemporary EINE report identifies `LMFONT;BUG` characters A through D as unconventional insect glyphs used to fill continuation lines and reproduce redisplay failures. This establishes a stress-test use, not animation in System 46. | [`bugs.old`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/nzwei/bugs.old#L4057-L4063) |
| `PRT12B` | A bug report reproduces variable-width wrapping with `PRT12B` menu text. This establishes menu use, but not a specific application's role. | [`bug.omail`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwind/bug.omail#L2465-L2478) |
| `TR12I` | Old-window-system option documentation names it as the default for top and bottom margin-scroll legends. The retained new-window implementation instead uses `TR10I`. | [`option.info`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwind/option.info#L219-L225), [`choice.12`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/choice.12#L201-L211) |
| `HL12` | A user reported using `HL12`, `HL12I`, and `HL12B` frequently in multi-font files. The report leaves the role unspecified, and the later Site Data Editor supplies a specific selection below. | [`bugs.old`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/nzwei/bugs.old#L2693-L2703) |

## ITS printer uses

| Name | Printer workflow | Evidence |
| --- | --- | --- |
| `13FG` | The ITS VERSA formatter maps its size-13 LPT family entry to 13FG KST. | [`src/dcp/versa.212`](https://github.com/PDP-10/its/blob/f036013539366d98db22723a50315aff58d1a166/src/dcp/versa.212#L2217-L2222), [`src/lmfont/13fg.ast`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmfont/13fg.ast#L1-L5) |
| `16FG` | The ITS VERSA formatter maps its size-16 GACHA family entry to 16FG KST. | [`src/dcp/versa.212`](https://github.com/PDP-10/its/blob/f036013539366d98db22723a50315aff58d1a166/src/dcp/versa.212#L2189-L2197), [`src/lmfont/16fg.ast`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmfont/16fg.ast#L1-L5) |
| `40VSHD` | Default font zero for the ITS BANNER line-printer utility. | [`src/sysen2/banner.92`](https://github.com/PDP-10/its/blob/f036013539366d98db22723a50315aff58d1a166/src/sysen2/banner.92#L90-L96), [`doc/_info_/banner.info`](https://github.com/PDP-10/its/blob/f036013539366d98db22723a50315aff58d1a166/doc/_info_/banner.info#L58-L70) |
| `20VR` | The ITS restoration guide configures the third font in a Wumpus source listing. The @ manual assigns comments to that position. | [`doc/printing.md`](https://github.com/PDP-10/its/blob/f036013539366d98db22723a50315aff58d1a166/doc/printing.md#L58-L71), [`doc/info/@.22`](https://github.com/PDP-10/its/blob/f036013539366d98db22723a50315aff58d1a166/doc/info/%40.22#L602-L616) |
| `31VR` | Font used for the byline and body of the XGP document The Lisp Window Slave after the title switches back to slot 1. | [`doc/libdoc/window.info`](https://github.com/PDP-10/its/blob/f036013539366d98db22723a50315aff58d1a166/doc/libdoc/window.info#L1-L24) |
| `40VR` | Slot 3 selected for the word SCHEME in the title of the December 1975 interpreter memo. | [`doc/gjs/schdoc.52`](https://github.com/PDP-10/its/blob/f036013539366d98db22723a50315aff58d1a166/doc/gjs/schdoc.52#L1-L30) |

The System 46 AST headers for 13FG, 13FGB, 16FG, 25FR3 and 40VSHD name their ITS KST counterparts. The table compares both sets of pinned files by character code. All nine pairs agree on line height and baseline and include every KST character code. The fourth column compares advance and set-pixel coordinates relative to the glyph origin. Full AST record equality also requires identical stored widths and offsets.

| Name | System 46 form | KST codes | Equal advance and pixels | Equal full AST records | Extra System 46 codes |
| --- | --- | ---: | ---: | ---: | ---: |
| 13FG | AST | 122 | 122 | 0 | 0 |
| 13FGB | AST | 123 | 123 | 1 | 0 |
| 16FG | AST | 94 | 94 | 3 | 0 |
| 25FR3 | AST | 127 | 125 | 125 | 0 |
| 40VSHD | AST | 53 | 53 | 53 | 0 |
| 20VR | QFASL | 121 | 121 | — | 7 |
| 31VR | QFASL | 127 | 126 | — | 1 |
| 40VR | QFASL | 121 | 121 | — | 7 |
| S35GER | QFASL | 53 | 53 | — | 75 |

For 25FR3, decimal character 94 differs in advance and 96 in pixels. For 31VR only character 94 differs in both. The ITS font directory also records a replacement of the file called 31VR. The version actually used to print the 1975 document remains open. For 13FGB, every recovered character matches the printer resource in advance and pixels, but an application selection is still missing. [ITS directory changes](https://github.com/PDP-10/its/blob/f036013539366d98db22723a50315aff58d1a166/doc/fonts/fonts.news#L58-L64)

To reproduce the comparison, decode each ITS KST with `evacuated_words` and `parse_kst`, then write it with `write_bdf`. Decode the same-named System 46 AST or QFASL and pass that font and the KST-derived BDF to `compare_with_bdf`. For full AST records, compare the two decoded `Glyph` objects at each character code. The JSON records both input hashes for each pair. [ITS KST files](https://github.com/PDP-10/its/tree/f036013539366d98db22723a50315aff58d1a166/bin/fonts) · [System 46 font files](https://github.com/mietek/mit-cadr-system-software/tree/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmfont) · [Source decoder](../../scripts/extract-cadr-fonts.py) · [Compiled decoder and glyph comparison](../../scripts/extract-cadr-qfasl-fonts.py)

## System 303 source-backed uses

| Name | Selection | Evidence |
| --- | --- | --- |
| `HL12` | Unselected choices in the System 303 Site Data Editor. | [`network/edit/window.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=network%2Fedit%2Fwindow.lisp&ln=54-63), [`network/edit/attribute.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=network%2Fedit%2Fattribute.lisp&ln=423-431) |
| `TR12` | Attribute names in the System 303 Site Data Editor. | [`network/edit/window.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=network%2Fedit%2Fwindow.lisp&ln=54-63), [`network/edit/attribute.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=network%2Fedit%2Fattribute.lisp&ln=77-79) |
| `TR12B` | Default command-menu text in the System 303 Site Data Editor. | [`network/edit/main.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=network%2Fedit%2Fmain.lisp&ln=149-157) |
| `TR10` | Unselected choices in the Options and Variables pane of the System 303 tape utility. | [`tape/tframe-window.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=tape%2Ftframe-window.lisp&ln=153-165) |
| `TR10B` | Selected choices in the Options and Variables pane of the System 303 tape utility. | [`tape/tframe-window.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=tape%2Ftframe-window.lisp&ln=153-165) |
| `METSI` | Startup and version labels on the System 303 LMI Tape Utility frame. | [`tape/tframe-window.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=tape%2Ftframe-window.lisp&ln=57-82) |

When a file supplies TV font names, PRESS looks each one up before generating Dover output. The conversion pairs that resolve previously open names are HL6 → Helvetica6, HL7 → Helvetica7, TR8 → TimesRoman7, TR8B → TimesRoman7B, TR8I → TimesRoman7I and TR12B1 → TimesRoman10B. These are conditional substitutions. A specific print job still needs its own evidence. [`io1/press.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=io1%2Fpress.lisp&ln=7-27) · [`io1/press.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=io1%2Fpress.lisp&ln=556-565) · [`io1/press.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=io1%2Fpress.lisp&ln=937-945)

A System 46.1 user also describes editing HL7 in FED and reports that writing it replaced the original file. The report identifies an edited artifact but gives no text-display purpose. [`src/lmdoc/bug.lispm`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmdoc/bug.lispm#L346-L358)

## System 99 application records

Unlambda's `FILE.sys99` is a 134,217,728-byte source partition with SHA-256
`867caaa1abc8cc84c40b956cd471380eae4eb218b3ac461349bf18867935064d`.
The supplied directory reader was used in memory to walk live entries and validate
the selected file headers, parent links, page markers and logical lengths. The
catalog gives decimal directory slots and header records, plus SHA-256 digests of
the logical payloads before normalization. Source line numbers treat Lisp Machine
newline as a line break. [FILE partition archive](https://www.unlambda.com/download/cadr/disks/FILE.sys99.tar.gz) · [Partition provenance](cadr-microcode-microassembler-and-console-debugger.md#the-system-99-file-partition) · [Record metadata](font-usage-catalog.json)

| Font | System 99 source record | Direct application selection |
| --- | --- | --- |
| `S35GER` | `>DEMO>deutsc.lisp.1`, slot 20, record 684, lines 80–98 | The `:GERMAN` printer selects slot 0 in a one-font map, writes the number in words, then restores the stream's font state. The normalized source matches the pinned LM-3 `deutsc.lisp.34`. The compiled sibling contains the `S35GER` symbol at decoded halfword 1308. [Version .34](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=demo%2Fdeutsc.lisp.34&ln=80-98) |
| `HL12BI` | `>ZMAIL>filter.lisp.1`, slot 12, record 17168, lines 1735–1746 | Zmail's universe-definition frame assigns it to the Primary, Current and All menu entries. [System 303 implementation](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=zmail%2Ffilter.lisp&ln=1737-1749) |
| `SEARCH` | `>ZWEI>screen.lisp.1`, slot 83, record 19178, lines 928–935. `>ZWEI>search.lisp.1`, slot 85, record 19261, lines 865–904. | The extended-search minibuffer places it in slot 1. The corresponding commands insert ten operator characters with that slot encoded. The normalized command source matches the pinned LM-3 `search.lisp.86`. [Version .86](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=zwei%2Fsearch.lisp.86&ln=865-904) |

The System 99 font files for these three names unpack to halfword streams identical
to the pinned LM-3 copies. Their streams differ from the decoded System 46 files.
Stream equality identifies the later preserved files. The selections above establish
the logical names used in code. The raster loaded on a particular historical machine
remains open. System 46 also supplies distinct `GERM35` and `S35GER` bindings, with
line heights of 40 and 35 pixels respectively. The German printer names `S35GER`.
[System 46 font metrics](compiled-qfasl-font-recovery.md) · [System 99 file comparisons](font-usage-catalog.json)

The read-only follow-up recovered all **41 previously rejected files**, comprising
34 eight-bit mail files and seven QFASLs. Each primary directory slot agrees with
the file header on identity and logical length, and the file header links back to
that slot. In all 41, `hdfm` names two records and the header spans 1,260 words.
Blocks 1–3 of the primary record retain their original data check words (UID
and offsets 0, 252 and 504). Their contents now include the continuation of
`fmap`, starting at header word 252. The actual first three data blocks are
blocks 1–3 of the extension record. Its block 0 is marked as header word 1,008.
The original reader expected header check words throughout the header and
stopped at the first of the retained markers. The preserved 78.48
`tree/lmfs/files.lisp` (`grow-file-header`, `get-record-address-for-io`) and
`buffers.lisp` (`file-buffer-clear-from-address`, `check-the-actual-words`)
explain the layout. Header growth moves the data, clears the old block
interiors, and leaves the original check words in the first record, where the
source checker tests only the UID. [System 78.48 source archive](https://www.unlambda.com/download/cadr/src-tree-78.48.tar.gz)

The corrected reader followed the maps and checked the UID and word offset
at both ends of each required data block. A separate Python 3.14.8 pass over
the archive's tar member indexed blocks by UID and logical word offset and
excluded each primary header record by its directory identity. This pass
reproduced all 41 logical payload SHA-256 digests independently of the file
maps. After newline, tab and form-feed normalization, eight entire mail
files also matched the pinned LM-3 collection. [Record identities and hashes](font-usage-catalog.json)

The literal search now covers **914 eight-bit files and 418 QFASLs** outside
`FONTS` and `UBIN`. For the wrapped QFASLs, take the low byte of each
little-endian 16-bit storage unit, map octets `8D` and `8A` to `0A` and
`0D`, then pack groups of five low-seven-bit values at shifts 29, 22, 15, 8
and 1. Read bits 20–35 and 4–19 as the two QFASL halfwords. A final group
of three or four units yields one complete halfword. An independent bit-string
decoder reproduced all seven recovered halfword digests. The scan checked
printable symbol and string candidates. Complete loader validation, indirect
selection and other encodings remain open.

The recovered `>WINDOW>menu.qfasl.1` corroborates the known menu selections
of `MEDFNT` and `HL12I`. Their symbols occur at zero-based halfwords 18014
and 18022. The source sibling sets a two-font map and explicitly assigns
`HL12I` to special choices. The seven compiled files and 34 mail files
supplied no new direct CADR application selection for an unresolved font.
The October 1982 `LCHESS` report in `>DOC>bug.lispm14.1` repeats the
`S30CHS` binding and the Display Font result in system 218. A May 1987
Genera 7.1 message in `>DOC>bug.lispm41.1` uses `HL8` in slot 1 for the
parenthesized Show System Plan prompts. This is evidence for that message's
formatting on Genera. The corresponding CADR use and raster identity remain
open. [Menu source](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=window%2Fmenu.lisp.105&ln=975-1010) · [Genera-era message](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=doc%2Fbug.lispm41.1&ln=7925-7972)

The equivalence file gives five Helvetica aliases for unresolved names.
Outside the font directory, only `Helvetica8` and `Helvetica8B` appeared,
as Dover output names for `HL10` and `HL10B` in PRESS. CADR screen selection
for `HL8` and `HL8B` remains open. [System 303 equivalence source](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=fonts%2Fequivalence.lisp)

Live font records for `13FGB`, `APL14`, `ARR10`, `BIGVG`, `CYR12`,
`GACH10`, `GACH12`, `HL18`, `SAIL12` and `TR18` also unpack byte for byte
to their pinned LM-3 counterparts. No direct consumer for those ten surfaced.
The partition contains a `S30CHS` font record and no live file named `LCHESS`.
The `TIMES.9ROM` entry was checked at directory level only.

## No application purpose established

The following names still lack a specific use in the checked sources. Interactive selection and user files remain possible.

### Present only in the source-build list

These 39 names are entries in the System 46 compilation list. The audit found no consuming program or document.

| Font | Font | Font |
| --- | --- | --- |
| `APL14` | `ARR10` | `BLKF10` |
| `CHA` | `CHAS` | `CLAR` |
| `CLAR12` | `CLAR14` | `CLARB` |
| `CLARGK` | `CLRE14` | `GACH10` |
| `GACH12` | `GATES3` | `GATS3A` |
| `HIP10A` | `HIPO10` | `HL14` |
| `HL18` | `HL7I` | `HL8` |
| `HL8B` | `MAT10A` | `MATH16` |
| `MUSC10` | `PLNK16` | `PRNT10` |
| `SMT10` | `SMT10A` | `SMT14` |
| `SMT14A` | `ST10` | `ST6` |
| `ST8` | `TNTO14` | `TNTOB` |
| `TONTO` | `TR14` | `TR18` |

### Present only as recoverable source

These 12 names have recovered System 46 source. The surviving build lists and the cross-checks above supply no application selection.

| Font | Font | Font |
| --- | --- | --- |
| `13FGB` | `14FR3` | `CM10` |
| `CM12` | `CYR12` | `GLS7X9` |
| `HAFONT` | `HL7B` | `HL7BI` |
| `PRONTO` | `SAIL10` | `SWFONT` |

## Compiled-only fonts

These names are not among the 88 source-backed derivatives. They survive only as
compiled font files in this snapshot and must not be silently merged with a
similarly named source-backed font. All 19 physical artifacts, comprising these 17
names plus the two older compiled versions below, are now decoded and rendered in the
[compiled QFASL font recovery](compiled-qfasl-font-recovery.md) and its
[machine-readable catalog](../assets/mit-cadr-qfasl-fonts/catalog.json). Recovery
establishes their runtime font data. The table records application evidence separately.

| Logical name | Classification | Established finding |
| --- | --- | --- |
| `MEDFNB` | Direct runtime | Selected for the `Any`, `Do It`, and `Abort` system-menu entries. [`sysmen.105`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/sysmen.105#L121-L128) |
| `SHIP` | Direct runtime | Spacewar character-blinker glyphs for torpedoes, suns, and differently oriented ships. [`load.swar`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/load.swar#L1-L5), [`swar.2`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/swar.2#L267-L274) |
| `CPT-TR10I` | Documented use | First text run in a System 32.1 ZWEI overprinting reproducer. Following it with CPTFONT on the same line reproduces the fault. Reversing the order does not. [`src/lmwind/bug.omail`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwind/bug.omail#L1507-L1516) |
| `S30CHS` | Documented use | An October 1982 report identifies the chess font supplied by LCHESS and its use with Display Font in system 218. The chess application selector and System 46 raster identity remain unknown. [`doc/bug.lispm14`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=doc%2Fbug.lispm14&ln=7986-7995) |
| `HL12BI` | System 303 executable | Primary, Current and All choices in the System 303 Zmail universe-definition frame. [`zmail/filter.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=zmail%2Ffilter.lisp&ln=1737-1749) |
| `SEARCH` | Cross-version direct runtime | The System 46 font's first ten glyphs are visibly labeled extended-search operators. Maintained System 303 source inserts font-1 codes 0 through 9 for open nesting, close nesting, OR, AND, negation, whitespace, repetition, delimiter, alphabetic, and any-character operators, and assigns `FONTS:SEARCH` to that minibuffer. The System 46 and System 303 compiled files have different bytes. [`search.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=zwei%2Fsearch.lisp&ln=870-908), [`screen.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=zwei%2Fscreen.lisp&ln=884-938) |
| `20VR` | Printer resource | The ITS restoration guide configures the third font in a Wumpus source listing. The @ manual assigns comments to that position. [ITS printer evidence](#its-printer-uses) |
| `31VR` | Printer resource | Font used for the byline and body of the XGP document The Lisp Window Slave after the title switches back to slot 1. [ITS printer evidence](#its-printer-uses) |
| `40VR` | Printer resource | Slot 3 selected for the word SCHEME in the title of the December 1975 interpreter memo. [ITS printer evidence](#its-printer-uses) |
| `BIGVG` | Inventory only | **TODO:** no purpose established. |
| `CPT-13FG` | Inventory only | **TODO:** physical file `3213FG`; no purpose established. |
| `CPT-HL10` | Inventory only | **TODO:** physical file `32HL10`; no purpose established. |
| `CPT-HL10B` | Inventory only | **TODO:** physical file `3HL10B`; no purpose established. |
| `GERM35` | Inventory only | **TODO:** no purpose established. |
| `S35GER` | System 303 executable | System 303 GERMAN-PRINC temporarily selects font slot zero to spell a number in German on a stream with a font map. [`demo/deutsc.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=demo%2Fdeutsc.lisp&ln=80-98) |
| `SAIL12` | Inventory only | **TODO:** no purpose established. |
| `TR12B1` | System 303 Dover translation | System 303 PRESS translates TR12B1 in a file or TV font list to TimesRoman10B for Dover output. [`io1/press.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=io1%2Fpress.lisp&ln=19-21) |

The common compiled-file evidence is the preserved
[`LMFONT` media inventory](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/moon/wall.3#L314-L392).
`N43XMS` and `NTOG` are older compiled files corresponding to the source-backed
`43VXMS` and `TOG` names. The files bind the newer logical names. No checked consumer selects either older physical file, so the artifact-specific uses remain open.

## Alias and identity decisions

- `CPTFON` is the source/QFASL artifact whose cold load provides runtime
  `FONTS:CPTFONT`. This is an operational artifact-to-object mapping, not evidence
  that two runtime Lisp symbols are aliases. This specific mapping is directly
  evidenced; it is not a general rule for similar names.
- `HIPO10` is not equated with `HIPPO10`, which occurs in generated XGP font tables.
  The System 46 snapshot supplies no alias declaration, and the checked XGP bodies do not
  select the `HIPPO10` slot.
- `CPT-HL10`, `CPT-HL10B`, and `CPT-TR10I` are distinct compiled logical names, not
  aliases for the source-backed `HL10`, `HL10B`, and `TR10I` rows.
- System 46 supplies separate TR12B1 and TR12B files. In System 99 and System 303 the equivalence source sets the value of `TR12B1` to the symbol `TR12B`. PRESS lists both names as inputs mapped to TimesRoman10B. These records establish an alias and printer translation. The choice of raster in an earlier world remains open. [`fonts/equivalence.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=fonts%2Fequivalence.lisp&ln=1-3)
- `MAT10A` and `MATH10` are separate archive entries.

## Open questions

- Search additional period load bands, user files, source tapes, manuals, and
  application QFASLs for the remaining 51 source-backed and six compiled-only names whose
  purpose remains `TODO`.
- Compare the running System 46 `FONTS` package and editor font maps with this static
  source audit. That can discover dynamically loaded names, but a single running
  world still would not prove every historical use.
- Identify the exact printer resources used by the cited 25FR3, GACHA8 and MATH10 documents. For 25FR3, compare the two unequal KST/AST records with a contemporaneous printer version.

Original audit verified 2026-07-17. Rechecked the LMDEMO references and outstanding names, including the System 99 partition pass, on 2026-12-06.
