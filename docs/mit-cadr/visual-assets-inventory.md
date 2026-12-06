---
type: Artifact Analysis
title: Visual assets in the MIT CADR and LM-3 software
description: An evidence-graded inventory of stored pictures, graphical fonts, paint patterns, hardware drawings, and procedural imagery in public CADR and LM-3 sources.
tags: [mit-cadr, lm-3, graphics, visual-assets, preservation]
timestamp: 2026-12-06T14:01:07-05:00
---

# Visual assets in the MIT CADR and LM-3 software

## Conclusion

The preserved CADR software contains substantially more visual material than its
ordinary text fonts, but almost none of it looks like a modern image file on disk.
The complete public System 46 tree contains no PNG, GIF, JPEG, PBM, or XBM files.
Instead, its visual assets occur as Lisp Machine font objects, serialized Lisp
arrays, XGP scan records, source-defined bit patterns, SUDS drawings and plot
streams, and textual coordinate data.

Two standalone System 46 pictures can be decoded deterministically. `10LEAF`
reconstructs its stored array exactly; `SCANIN CWH3` is normalized to the occupied
black-pixel crop:

- `10LEAF` is a 255 by 255, eight-bit grayscale photograph of leafy branches,
  serialized as a QFASL array;
- `SCANIN CWH3` is a one-bit scan of page 3 of an unidentified mathematics text,
  used as input to the `SCAN` display demo and emitted as a translated crop.

Both recovered images remain local research outputs. Their occurrence in the
released source tree does not by itself establish the authorship or redistribution
rights of the photograph or scanned page. This repository therefore tracks the
non-evaluating decoder and its evidence, not either reconstructed PNG.

The maintained LM-3 System 303 tree contains several graphical font atlases absent from
the public System 46 snapshot, including abacus pieces, an animated beetle, worm
marks, tally marks, pane diagrams, and the MIT *mens et manus* figures. Because the
inspected Fossil check-in has no repository-level license file, this repository does
not copy or publish decoded LM-3 glyph data.

## Scope and classification

This audit compared two public source snapshots:

- the complete `src/` tree of
  [`mietek/mit-cadr-system-software`](https://github.com/mietek/mit-cadr-system-software/tree/8e978d7d1704096a63edd4386a3b8326a2e584af/src)
  at commit `8e978d7d1704096a63edd4386a3b8326a2e584af`, representing System 46;
- the LM-3 Fossil repository's System 303 check-in
  `4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91`.

The search combined a complete filename and extension inventory with binary-aware
string searches, inert QFASL decoding, contemporary file-format documentation, and
inspection of executable consumers. A file is called an asset here when it stores a
reusable picture, symbol, pattern, or drawing. A program such as MUNCH which creates
new imagery at runtime is instead classified as a visual program.

| Class | Examples | Preservation meaning |
| --- | --- | --- |
| Stored raster pictures | `10LEAF`, `SCANIN CWH3` | Pixel content can be reconstructed without running CADR Lisp. |
| Graphical font atlases | `BUG`, `MOUSE`, `SHIP`, LM-3 `ICONS`, `TVBUG`, `WORM` | The font container doubles as a sprite or symbol store. |
| Source-defined patterns | PAINT fills and brushes, label halftone, FED gray tile | The bitmap is a small Lisp constant or is generated deterministically. |
| Structured drawings | SUDS `.DRW` and `.PLT` files | These are drawing or plot command data, not flat screenshots. |
| Text and coordinate diagrams | `figs.texsq1`, `flavor.pictur` | Visual layout survives as numbers or spatial text. |
| Formatted document output | Ten System 46 `.xgp` bodies, LM-3 `menu.press` | Page-description or printer output is visual evidence, but not a reusable runtime picture. |
| Procedural graphics | MUNCH, LEXIPHAGE, PICT, GEB, QIX | Source or compiled-object evidence describes a process, not a stored final image. |

## Standalone System 46 pictures

### `10LEAF`

The media inventory lists both `LMIO1; 10LEAF POINTS` and `LMIO1; 10LEAF QFASL`.
The source program
[`CVPTS`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/cvpts.30#L17-L106)
reads the point representation into a 255 by 255 `ART-8B` array, supplies a
30-element array leader and `PICTURE-HANDLER`, clips values above octal `377`, and
dumps the result. The color display command
[`PUT-UP-PICT`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/color.33#L447-L467)
defaults to `:10LEAF`, installs a gray color map, scales the data to sixteen display
levels, and centers it on the screen.

Inert reconstruction of the QFASL produces exactly 65,025 pixels, with values from
0 through 255 and 91 distinct values. The result is a low-contrast photograph of
leaves and branches, not a generated test gradient.

| Public input | Bytes | SHA-256 |
| --- | ---: | --- |
| `lmio1/10leaf.points` | 82,240 | `04eba7ba8179e54532bf3f356e69ab111cc885077ed201dd2bdee11e8304e1b5` |
| `lmio1/10leaf.qfasl` | 81,524 | `d1f1b12907c79d58685cdbf2f6be9c55352b12a521d07ee0a68848372496f28a` |

### `SCANIN CWH3`

`lmdemo/scanin.cwh3` is not a QFASL. It is a sequence of XGP `SCN` interface
records in evacuated PDP-10 words. The record layout and the switch between
run-length and image modes are documented by the contemporary
[`XGP` interface specification](https://github.com/PDP-10/its/blob/8ea145f42cabccfad054321a35e1493c1c67970c/doc/info/xgp.24#L545-L606);
the System 46
[`XGP` writer](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/xgp.21#L90-L180)
establishes the bit order used by the Lisp Machine.

The file contains exactly 789 records: 714 run-length rows, 74 image-mode rows,
and one final cut record. Its 125,498 black pixels occupy a 1,270 by 1,695 bounding
box. The reconstructed content is page 3 of a mathematics text explaining binomial
coefficients and Pascal's Triangle. Its title, author, publisher, and copyright
status remain **TODO**.

The file inventory dates the named SCANIN artifact to October 14, 1979. It also lists both 10LEAF files on June 19, 1978, with POINTS preceding QFASL by just over three minutes. These dates bound the search for the original pictures. The listing gives neither a book title nor a photographer. [SCANIN entry](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/moon/wall.3#L207) · [10LEAF entries](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/moon/wall.3#L503-L504)

The PNG translates that bounding box to an origin of `(0, 0)` and omits the blank
coordinate space around it. `catalog.json` retains the original line range, cut
coordinate, interface width, and half-open bounding box. The result is therefore a
deterministic normalized rendering of the stored pixels, not an assertion that the
original XGP page canvas had the PNG's dimensions.

The System 303
[`LMTAPE` inventory](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&ln=1394-1409&name=doc%2Flmtape.text)
explicitly maps logical `LMDEMO SCAN` to `LMDEMO SCANIN CWH3` while listing `PICT`
separately. This establishes that the page is input to the `SCAN` demo and prevents
conflating it with the independent procedural `PICT` hack.

| Public input | Bytes | SHA-256 |
| --- | ---: | --- |
| `lmdemo/scanin.cwh3` | 72,987 | `7ea79051ea81d7a3382164a6cf5fdee7f8ee7d4d0393372f70440dbfd421e824` |

## Reconstructing the pictures locally

[`extract-cadr-visual-assets.py`](../../scripts/extract-cadr-visual-assets.py)
verifies the exact System 46 source revision's license and input hashes before it
decodes either picture. It shares the bounded QFASL object parser used by the font
recovery pipeline, recognizes only the exact `CVPTS` named-array conversion form,
and never evaluates Lisp. Its XGP path parses only the reviewed `SCANIN` record
envelope.

From a checkout whose argument is the public repository's `src/` directory:

```sh
python3 scripts/extract-cadr-visual-assets.py \
  /path/to/mit-cadr-system-software/src \
  --output build/visual-assets/mit-cadr

python3 scripts/extract-cadr-visual-assets.py \
  /path/to/mit-cadr-system-software/src \
  --output build/visual-assets/mit-cadr \
  --check
```

When the pinned public source checkout is available, the optional integration test
exercises license and artifact verification, both real decoders, PNG/catalog output,
and the CLI check path:

```sh
MIT_CADR_SYSTEM46_SRC=/path/to/mit-cadr-system-software/src \
  python3 -m unittest -v \
  tests.test_visual_assets.PinnedSystem46IntegrationTests
```

The output directory contains `10leaf.png`, `scanin-cwh3.png`, and a deterministic
`catalog.json`. The entire directory is ignored by Git. Do not move these outputs
into `docs/assets/` unless their content rights are established separately.

## Graphical fonts as sprite and symbol stores

The CADR font representation is also a convenient indexed bitmap container. Several
“fonts” are better understood as small sprite atlases:

- `MOUSE` stores mouse arrows, rectangle corners, scrolling marks, and meter
  indicators;
- `ARROW` stores visible representations of format effectors as well as old window
  system blinkers;
- `TOG` stores switch-register state glyphs used by the display hacks;
- `SHIP` stores a torpedo, a sun, and two sets of 32 rotated ship sprites for
  Spacewar;
- `BUG` stores four 33-row beetle drawings in character positions A through D. A
  contemporary EINE bug report instructs the user to fill continuation lines with
  those characters as a redisplay stress case. It does not establish that the four
  glyphs were animated in System 46;
- `SEARCH` stores ten visibly labeled extended-search operators. Later maintained
  LM-3 source establishes their exact editor functions, from opening and closing a
  nesting level through “any character.”

The tracked [font sheets](../assets/mit-cadr-fonts/) and
[compiled-font sheets](../assets/mit-cadr-qfasl-fonts/) show these public
System 46 artifacts. Their application evidence is maintained in the
[font usage audit](font-usage-audit.md), rather than inferred from appearance alone.

## LM-3-only graphical fonts

The following compiled names are present in maintained System 303 and absent from
the complete public System 46 tree. “Absent” is a snapshot comparison, not a claim
that the LM-3 restoration created them or that they never existed in another earlier
MIT software set.

| Font or data | Established content and use | Evidence grade |
| --- | --- | --- |
| `ABACUS` | Glyph A is an empty vertical rod and B is a diamond bead on the rod; the program draws B for a set bead and A otherwise. | [Direct runtime](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=demo%2Fabacus.lisp&ln=14-96) |
| `TALLY` | A print-base handler emits glyph 5 for complete groups of five and glyph 1 for the remainder. | [Direct runtime](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=demo%2Fdlwhak.lisp&ln=158-180) |
| `TVBUG` and `TVBGAR` | Four beetle frames. The retained code XORs successive 32 by 32 arrays and BITBLTs a walking bug upward; an older commented version cycles `TVBUG` A through D. | [Direct runtime](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=demo%2Fdlwhak.lisp&ln=186-234) |
| `WORM` | Five graphical glyphs survive. Source names and uses four of them, `BLACK`, `GRAY`, `STRIPE`, and `BIG`, to draw recursive wormlets; the purpose of the fifth glyph at code 7 is **TODO**. | [Definitions and loading](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=demo%2Fworm.lisp&ln=20-70), [direct drawing use](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=demo%2Fworm.lisp&ln=148-162) |
| `MIT` | Two standing *mens et manus* figures, separately and combined. Period bug mail identifies the font as a fallback for MIT machines without mugshot art. | [Documented use](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=doc%2Fbug.lispm41&ln=5662-5675) |
| `ICONS` | Arrows, pointing hands, key and lock forms, fill samples, X forms, and a small `1983 MIT` mark. An archived external Viewer listing uses octal 110, the pointing hand, as a mouse blinker. | [Documented external use](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=doc%2Fbug.lispm23&ln=766-833) |
| `PANES` | Eighteen miniature pane-subdivision diagrams. | **TODO:** appearance established; no consumer found. |
| `TIMES.9ROM` | Despite its filename, QFASL magic and the serialized binding identify it as the bitmap font `FONTS:TR9`, not raw ROM firmware. | Container identity only. |

A local row-major comparison found the four `TVBGAR` arrays bit-for-bit identical to
the first 32 raster rows of System 46
[`BUG.KST`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmfont/bug.kst)
glyphs A through D. That 733-byte public input has SHA-256
`ad3ed4d542d5058d44d77dc2102410fbc6b1169403f75f1840e4e94fc68b52b8`.
`TVBUG.QFASL` uses the same motif but changes or adds internal markings. This
cross-check establishes lineage between the public beetle source and the later
animation data without assuming that every artifact is byte-identical.

### LM-3 integrity snapshot

These values describe the exact System 303 check-in inspected on 2026-07-17.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `fonts/abacus.qfasl` | 1,108 | `cf75bcb16dfb293ffaff580aafa80c1adab1955f957107bd6ca2d8a4ea2f30c2` |
| `fonts/icons.qfasl` | 17,352 | `b8ac53bf5e08d2522275e39f9233429dec0db38cd4bf6ab4fcfbd603f6731109` |
| `fonts/mit.qfasl` | 7,840 | `cc05b998c21d0ce77355135369357257aa501c8fbca9800591a7394d771fe05f` |
| `fonts/panes.qfasl` | 5,060 | `a444c2969421bcdfa8cfcd58d62fadf2531e5b37874f4150a19d067a42c1eb9e` |
| `fonts/tally.qfasl` | 3,648 | `7bc36b5323ede27c1e6ec97cd61f7cfd37ca2a6da3e986e873655dd7c281cd6c` |
| `fonts/tvbug.qfasl` | 1,904 | `916245010fea659bd0db28bdc4cc5eb39a164e335a5973443810cc54069efc4b` |
| `demo/tvbgar.qfasl` | 740 | `ed50c226d5d34eabd2420acfd3dd6f03e3470802ca8ba64f9d036f59bbb7af43` |
| `fonts/worm.qfasl` | 1,888 | `4fb028df0b2f2d617b105e639af2220b63a0b923627d8bf856473ba71947a2e9` |
| `demo/wormch.ast` | 607 | `24d48c12a4bd73c8aa1a2a93ccbd037d463ee39bf4329798a99c37c5d5d73b41` |
| `fonts/times.9rom` | 13,728 | `7066fdf16bfeee00cf39eada7d86a5e3d55cb69772684d417dac0728dbed5469` |

## PAINT fills, brushes, and window-system patterns

System 46 PAINT embeds nine repeating four-row paint patterns and eight sixteen-row
brush masks in Lisp source. `INIT-PAINTS` tiles the paint patterns into 32 by 32
selectors and the brush masks into 16 by 16 selectors; the source also identifies
the erasing paint, initial paint, and initial brush by list position. The individual
shape names are **TODO** because the source supplies none. The values and selector
roles are explicit in
[`paint.7`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/paint.7#L571-L669).

Two other source-defined display textures have exact UI roles:

- [`LABELS-HALFTONE`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm2/window.217#L659-L688)
  is a 50 percent alternating checker tile NORed over old-window labels when
  `HALFTONE-LABELS-FLAG` is active;
- the font editor's
  [`GRAY-ARRAY`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwin/fed.73#L170-L177)
  is a generated 40 by 4 checker tile XORed over a selected grid point.

These are patterns, not hidden picture files. The separate
[color inks and raster patterns](color-inks-and-raster-patterns.md) article explains
the indexed color maps and named monochrome stipples in their display context.

## SUDS drawings and plot streams

The System 46 tree contains a large hardware-design corpus:

| Extension | Files | Bytes | Established interpretation |
| --- | ---: | ---: | --- |
| `.drw` | 324 | 4,776,539 | SUDS drawing/editor material. |
| `.plt` | 86 | 669,231 | 36-bit plot streams containing vector, text, and diamond commands. |
| `.patxy` | 3 | 20,195 | Ordered Multiwire run coordinates in mils. Each archived run omits its final named pin. |
| `.ray` | 3 | 575,360 | Raytheon from–to wire-wrap cards, with two physical endpoints and a wrap level. |
| `.augat` | 2 | 412,671 | Augat from–to cards. Both decks match the corresponding Raytheon decks wire for wire. |

The
[`README`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/README#L26-L30)
records that one SUDS file for the Chaosnet board may have been lost from a damaged
tape and later says that the surviving SUDS files
[`appear to be CADR4 schematics`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/README#L69-L74).
The
[`DPLT` reader](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/dplt.63#L121-L185)
explicitly describes `.PLT` as 36-bit files from SUDS and decodes vector, text, and
diamond items for Dover output.

Eight particularly useful `lmdoc` drawings survive as `CHOD1`, `CHODAM`, `CHODI`,
`CHODTM`, `FIG1`, `FIG2`, `FIG3`, and `FIG5`. Their labels and placement in the CADR
documentation identify data paths, microinstruction fields, timing, memory/PDL/VMAP
structure, and system or network topology. System 46 has companion `.PLT` exports
for all of those names except `FIG5`; System 303 has the eight `.DRW` revisions but
no companion `.PLT` files. These are structured technical drawings, not runtime
screen assets.

### Reading the editor drawings

The [inert SUDS reader](../../scripts/inspect-cadr-suds.py) parsed 323 of the 324 System 46 drawings through their trailing zero words. The remaining file, `cadr/amem0.drw`, ends at word 1,024 inside the points section. This establishes where that copy stops. A complete copy or another revision is needed for the remaining records. Run the reader on an individual file, or use `--details` to inspect its records locally.

```sh
python3 scripts/inspect-cadr-suds.py "$MIT_CADR_SYSTEM46_SRC/lmdoc/fig1.drw"
python3 -m unittest discover -s tests -p test_suds_drawings.py
```

All but one begin with drawing format 27 octal. The older `cadr1/busses.drw` uses 25 octal and decodes to a socket-side ground-plane detail map. Version 25 uses a combined board/nomenclature setting and lacks the later type package field. The record order is header, required library types, library references, local type definitions, saved keyboard macros, bodies, points, sets and title information. Type definitions hold pin triples, drawing words and properties. Body instances carry an orientation, an optional location, a type name and properties. Points have ordered down/up/left/right neighbor references and may carry a text label or connector. Pin references use the pin and body IDs in the two halves of the word. Saved sets have a center and separate lists of body and point IDs. The reader preserves the packed words of keyboard macros without executing them. The original reader tests the low eight bits for string termination, which matters when the same reader consumes nine-bit macro keys. [File writer](https://github.com/PDP-10/its/blob/f036013539366d98db22723a50315aff58d1a166/src/draw/out.318#L189-L552) · [Original string reader](https://github.com/PDP-10/its/blob/f036013539366d98db22723a50315aff58d1a166/src/draw/in.501#L3358-L3377) · [Macro input](https://github.com/PDP-10/its/blob/f036013539366d98db22723a50315aff58d1a166/src/draw/mac.502#L1708-L1715)

**Comparison with the plot files.** FIG1 contains 17 bodies, 56 points, four saved sets and the title *Processor Data Paths*. To compare text, collect the point-label strings, then read text-mode continuation words from each companion PLT stream using the seven-bit character positions in DPLT. Intersect the two multisets of strings, retaining exact spelling and multiplicity. The numbers of matching labels out of the DRW point labels are FIG1 2/3, FIG2 0/0, FIG3 1/3, CHOD1 63/69, CHODAM 26/30, CHODI 37/43 and CHODTM 23/34. Plot text can also come from bodies and other sources. These findings compare the archived pairs without assuming exact revision or pixel parity. [DPLT text and vector modes](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/dplt.63#L162-L279)

**Geometry across all 73 native drawing/plot pairs.** Of 8,854 distinct point-neighbor segments in these DRW files, 8,783 have an exact endpoint-for-endpoint counterpart in their PLT file under the per-sheet scale and translation below. All segments match on 72 sheets. On the remaining sheet, CHAOS QBUS, 147 of 218 match. Its directory lists the DRW on August 8 and the PLT on September 25, 1980. The different dates support treating them as separate artifacts; they do not identify which edits produced the other 71 segments. [QBUS directory entries](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/moon/wall.1#L597-L598)

| Mapping from signed DRW halfwords to decoded PLT coordinates | Sheets | Example |
| --- | ---: | --- |
| Multiply both coordinates by 8 | 57 | FIG1 matches all 63 segments, FIG2 all 182 |
| Multiply by 7 | 10 | FIG3 matches all 119 |
| Multiply by 16 | 3 | CHOD1, CHODI, CHODTM |
| Multiply by 20 | 1 | CHODAM matches all 52 |
| Multiply by 8 and add (4096, 2048) | 1 | CADR DRAM0 matches all 243 |
| Multiply by 8 and add (−2048, 1024) | 1 | CADR DRAM1 matches all 243 |

To reproduce the comparison, unpack each point's position as two signed 18-bit coordinates. Use the point ID table to resolve its four neighbor fields and retain each unordered pair of endpoint positions once. For each PLT vector start, remember the signed position after shifting each half right one bit. Only a vector-mode continuation draws a segment to the next position. Text, diamonds and moves contribute no segments to this test. For a candidate scale, group PLT segments by the difference between their lexicographically sorted endpoints. For each scaled DRW segment in the same group, subtract its start from the plot start. The most frequent translation counts exactly the distinct segments present at that translation. This checks wire geometry before the Dover printer's separate page rotation, font selection and page positioning. [Original coordinate conventions](https://github.com/PDP-10/its/blob/f036013539366d98db22723a50315aff58d1a166/src/draw/lowcor.520#L344-L359) · [Plot reader and line drawing](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/dplt.63#L162-L242)

The maintained System 303 files need a separate input profile. For example, projecting each System 46 FIG5 word to its five seven-bit characters discards 205 set low bits. The resulting 6,750 bytes match the maintained FIG5 file except for twelve octal 15 characters represented there as uppercase M. FIG3 has the same pattern at seventeen positions. Recovering the original 36-bit drawings from the maintained bytes alone is ambiguous. [Maintained FIG5 artifact](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=doc%2Ffig5.drw)

### The missing tail of AMEM0 and the printed sheet

The native `mit1.tpc` settles whether the AMEM0 truncation arose during conversion to a host file. Its CADR AMEM0 DRW group contains two nonempty records of 5,120 and 30 bytes. Subtract the six-word file header and exactly 1,024 data words remain. A tape mark separates it from CADR AMEM1 DRW. Re-extracting this image therefore cannot supply the missing points. [Native tape identity and record format](font-sources-and-recovery.md#the-dates-in-the-original-dump-volumes)

Page 6 of the 97-page CADR4 schematic is the complete printed **A Memory Left** sheet. Its title block identifies AI:CADR;AMEM0 and gives January 31, 1978 at 23:41. The System 46 directory lists CADR AMEM0 DRW at 23:41:38 on that date. The sheet has nine 93425A one-bit memory chips across its upper row and eight across its lower row. The upper row connects parity and bits 31 down to 24. The lower row connects bits 23 down to 16. For example, 3B06 connects LPARITY to AMEMPARITY, and 3A10 connects L16 to AMEM16. [Schematic, page 6](https://www.unlambda.com/download/cadr/CADR4_schematic.pdf#page=6) · [Contemporary file list](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/moon/wall.1#L9)

The damaged DRW contains all 17 body records and 85 complete point records before the reader encounters EOF. Every body is type 93425A. The surviving labels include all sixteen L and AMEM data pairs, the parity pair, the ten active-low address lines, both write enables and ground. Parker's SUDS-derived Verilog independently retains seventeen AMEM0 instances, including the same input and output at each of the seventeen chip locations on page 6. Inspect module instances named `i_AMEM0_` in `cadr.v`, keeping the DO and DI pins distinct. The schematic supplies the printed geometry and the Verilog supplies the wiring for comparison. Neither preserves the missing DRW point identities, set memberships or trailer. [Generated Verilog archive](https://www.unlambda.com/download/cadr/cadr_orig_verilog.tar.gz)

Verified December 6, 2026. The schematic PDF is 5,375,774 bytes, SHA-256 `71cd8d8c86ba7cc39528b966f56bae7109a269f410bab9039ca0e4979bfccf13`. The compressed Verilog archive has SHA-256 `737230a65bf3d015c509bb8c112669efa010efeaf7f784c67952ae4aaadceee4`.

### Reading the fabrication decks

The original board instructions give the card layout in one-based columns. Raytheon uses 15–22 and 23–30 for the endpoints, 31–67 for the signal comment, 68 for the wrap level and 72–80 for sequence. Augat uses 20–28 and 40–48 for endpoints, 2–13 for the comment, 55 for the level and the same sequence field. Right-pad short archived lines with spaces to column 80. A row describes one physical wire. Preserve the given order and level. The shop instructions say signal names may repeat and must not be used to regroup wires. The SUDS router selects a distinct formatter for each deck after computing the endpoints. [Board instructions](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/cadrm/mem.wwinfo#L78-L125) · [Historical from–to writer](https://github.com/PDP-10/its/blob/f036013539366d98db22723a50315aff58d1a166/src/wl/wlrout.523#L1574-L1741)

Reading the decks in order, the TV pair has 2,373 matching wires and the memory pair has 2,751. Both endpoints, signal comment, wrap level and sequence agree on every row. For a socket, Raytheon `A06   07` and Augat `A  06 007` identify row A, column 6, pin 7. For an edge connector, `F     1T` and `FJ 01 0T1` identify paddle F, side 1, contact T. These two endpoint forms account for all 10,248 endpoints across the paired wires. The unpaired `dc.ray` has 2,068 wires, of which 1,357 are level 1 and 711 level 2. These observations concern the ASCII archive representations. Tape densities, record blocking and EBCDIC encoding are separately documented manufacturing outputs.

**Multiwire coordinates.** Read MW3 and MW4 as newline-separated records and MW5 as consecutive 80-character records. The first field is the decimal run number, which repeats across continuation cards. Group the remaining tokens by that number, preserving order. In each of the three revisions, the PATCH file has 526 named positions in 14 runs. Its PATXY counterpart has 512 coordinate pairs. Applying the original board geometry to every named pin except the last in each run reproduces **all 512 pairs in each revision**. For example, the first capacitor `5A1C` maps to (2400, 7700) mils and DIP pin `6A1` maps to (2500, 7700). Run 1 ends its named list with `29A1C`; the coordinate list ends one position earlier at (14000, 7700). A reconstruction of the as-preserved route must keep that endpoint discrepancy visible. The surviving converter exposes the pin geometry, scaling and optional routing. The match establishes the coordinate interpretation independently of which converter revision wrote the files. [Pin conversion and mil scaling](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/cadrmw/mwconv.35#L141-L243) · [Memory-board files](https://github.com/mietek/mit-cadr-system-software/tree/8e978d7d1704096a63edd4386a3b8326a2e584af/src/cadrmw)

## Other bounded candidates

- [`lispm1/figs.texsq1`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm1/figs.texsq1)
  is a 9,179-byte ASCII file containing two named coordinate
  sets, `LH24` and `RH24`, with 382 and 385 distinct points. They occupy adjacent fields. The left field spans x = 12–511, the right x = 512–1012, and both span y = 264–762. One strip is an exact quarter-turn copy. Take every left point with x ≥ 314 and map (x, y) to (1274 − y, x − 50). The 153 results equal the entire set of right points with y ≤ 461. Applying the same transformation to the other 229 left points gives no further matches. This supplies an exact check on a reconstruction of both fields. The [file inventory](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/moon/wall.2#L272) dates the artifact to August 25, 1980. Its consumer and the intended purpose of the shared strip remain unknown. SHA-256:
  `4906646490f0d6776b43e2723aeb096d6f6a36994bdbfcc6ff713fd2fd655d01`.
- [`lmwind/flavor.pictur`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwind/flavor.pictur)
  is a 726-byte spatial ASCII diagram of window flavor
  relationships, not a bitmap. SHA-256:
  `1f804bb67f631fc384c3ff0b7b6bec16092059f26b01db75ca4547002f1d999c`.
- an archived
  [Color-Ad source payload](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/moon/arc.smldir#L614-L659)
  constructs a 10 by 10 diagonal color cursor at load time. It is a procedural
  archive fragment rather than stored raster data.
- the System 46
  [`lmwind/` directory](https://github.com/mietek/mit-cadr-system-software/tree/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmwind)
  contains ten formatted `.xgp` document bodies:
  `baswin`, `choice`, `frame`, `operat`, `sheet`, `stream`, `tscrol`, `typout`,
  `window`, and `winman`, totaling 382,258 bytes. They preserve visual/document
  output and even supply font-use evidence, but they are not reusable runtime image
  assets;
- [`window/menu.press`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=window%2Fmenu.press)
  in System 303 is likewise a formatted Press document rather than a runtime screen
  image.

## Procedural imagery is a separate category

Several visually important CADR programs contain no recoverable final picture:

- [MUNCH](munch.md) generates its XOR pattern from arithmetic and an interactive
  switch register;
- [LEXIPHAGE](lexiphage.md) animates jaws erasing text rendered in `43VXMS`;
- `PICT` survives in System 46 only as the 9,773-byte compiled artifact
  [`lmdemo/pict.qfasl`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmdemo/pict.qfasl), SHA-256
  `441432ea110f2e14a646053f62611976a79c55e30647278feb43d6a013527dbc`.
  Non-evaluating symbol and string inspection exposes `RANDOM-POINT-VECTOR`,
  `DRAW-LINE`, `CIRCLE`, `HYPERBOLA`, `CYCLE`, `POLY-CYCLE`, and `WARP`; that is
  enough to classify it as procedural, but not to claim recovery of its original
  source;
- the GEB/GODEL/ESCHER/KUPFER material, QIX, Spacewar, and many display hacks
  similarly generate frames from code and state.

Preserving these requires source, runtime behavior, and interaction semantics rather
than merely exporting an image. A screenshot can illustrate one run, but it is not a
substitute for the program.

## Open questions

- Identify the book, edition, and rights status of the `SCANIN CWH3` page.
- Establish the photographer and publication rights of `10LEAF`.
- Find a consumer or documentation for `figs.texsq1` and determine what its two
  coordinate fields represent.
- Locate a complete native AMEM0 DRW to recover the missing point and set identities. Page 6 of the printed schematic and the Verilog establish the visible chip layout and its data connections. The 73 paired-file comparisons above resolve the wire geometry for 72 complete matches. QBUS differs on 71 segments, and body artwork, lettering and printer placement require independent comparisons.
- Find an executable consumer for the LM-3 `PANES` font and establish whether the
  full `ICONS` atlas had a standard system role.
- Locate authoritative license or provenance metadata for the maintained LM-3
  Fossil corpus before tracking derived glyph sheets from its LM-3-only artifacts.

Fabrication decks verified December 6, 2026.
