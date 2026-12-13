---
type: Artifact Analysis
title: Medley display-font containers and charset dispatch
description: Static evidence from the pinned Lisp reader and all 310 shipped display font files, without extracting glyphs or replaying indirect references.
tags: [medley, interlisp, fonts, preservation]
timestamp: 2026-12-12T23:29:00-05:00
---

# Medley display-font containers and charset dispatch

The selected [Medley release](release-inventory.md) ships **310 display font
files** (`.MEDLEYDISPLAYFONT`) under `medley/fonts/medleydisplayfonts/`: **306
labeled version 2** and **four labeled version 1**. Medley parses these files in
Lisp itself rather than in a Maiko host-font loader.

Instead of storing one flat table of characters, each font file dispatches by
indexed **character set (charset)** slots. Any slot can hold a one-bit bitmap
directly, delegate indirectly to another font specification, request a
missing-character fallback placeholder (a **slug**), or remain
**uninstantiated**. Because delegation and fallback dominate the shipped tree,
neither a count of font files nor a count of charset slots measures how many
glyphs are available on screen.

Four discoveries summarize the static inspection across all 310 files:

1. **Mixed text/binary framing.** Items combine ASCII labels with binary type
   tags and raw byte payloads; a `0x0a` (line feed) byte inside binary data or
   as the list type tag is not an item delimiter.
2. **Indirect references outnumber direct bitmaps.** The archive contains 4,455
   indirect charset records against 2,050 direct records (every direct record
   carries a one-bit bitmap), alongside 71,835 slug slots and four
   uninstantiated slots.
3. **Two format versions coexist.** All four version 1 files are Dancer faces
   with a two-slot dispatch and legacy `\SF*` metric names, while all 306
   version 2 files in this archive have 256 slots.
4. **One stored header anomaly is tolerated by the Lisp reader.**
   `HELVETICA18-BRR.MEDLEYDISPLAYFONT` stores `CHARSETNO` as `0xffff` inside a
   record dispatched as charset `0`; the pinned Lisp reader overwrites that
   field on load.

## How the container format works

**Sourced fact (pinned Lisp source):** Medley's display-font reader and writer
live in
[`sources/MEDLEYFONTFORMAT`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/MEDLEYFONTFORMAT),
not in Maiko. `MEDLEYFONT.FILEP`, `MEDLEYFONT.WRITE.FONT`, and
`MEDLEYFONT.GETCHARSET.INTERNAL` define the file framing and lookup rules.
`MEDLEYFONT.READ.ITEM`, `MEDLEYFONT.WRITE.ITEM`, and `MEDLEYFONTTYPES` define
item encoding, and `MEDLEYFONT.READ.CHARSET` separates direct charset records
from indirect ones.
[`sources/FILEIO`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FILEIO)
provides `\WIN`/`\WOUT` and `\FIXPIN`/`\FIXPOUT`; the shipped files match
big-endian 16-bit words and signed big-endian four-byte pointers. Note that the
Lisp implementation invokes the Lisp reader for some properties and can resolve
an indirect charset by opening another font file; the museum's offline inspector
does neither.

**Observed container layout (shipped bytes):** Every inspected file begins with
`Medley font` and a line feed, followed by labeled header items for `VERSION`,
`DATE`, `OTHERFONTPROPS`, and `MAXCHARSET`. Immediately after `MAXCHARSET` sits
a signed four-byte charset-section pointer. Font descriptor properties follow,
terminated by a `STOP` item and the literal signpost `CHARSET LOCATIONS` plus a
line feed. In this profile, the absolute value of the signed four-byte pointer
lands immediately past that signpost.

Each item mixes text and binary framing: an ASCII label and a single space
precede a raw one-byte type tag, the type tag governs how many bytes belong to
the value, and a trailing line feed closes the item. Consequently, a `0x0a` byte
inside a numeric word, inside a bitmap, or serving as the `LIST` type tag (`10`)
is **not** an item delimiter—treating the file as newline-delimited text breaks
parsing.

| Charset section | Meaning in the pinned Lisp implementation |
| --- | --- |
| Positive section pointer | Vector of `MAXCHARSET + 1` signed four-byte offsets. Zero means uninstantiated, −1 means slug, and a positive offset locates the charset record. |
| Negative section pointer, nonnegative first four-byte cell | Single charset at the named index. A one-byte flag marks all other slots as slug (`1`) or uninstantiated (`2`); the charset record follows immediately. |
| Negative section pointer, first cell −1 or −2 | Uniform dispatch: all slots are slug (−1) or all are uninstantiated (−2), with no charset record. Source-supported, but not observed in this archive. |
| Charset record | Starts with a `CS` item identifying its index. `ICS` indicates an indirect reference to another font specification; otherwise a property list terminated by `STOP` describes the local charset and may include a `BITMAP` item. |

For a `BITMAP` item,
[`\READBINARYBITMAP` and `\PRINTBINARYBITMAP` in `sources/LLDISPLAY`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LLDISPLAY#L1517-L1552)
read or write three 16-bit words for width, height, and bits per pixel, followed
by one raster block. Because `BITMAPCREATE` pads every scanline to a 16-bit word
boundary, the stored raster length for the one-bit bitmaps in this release is
`2 * ceil(width / 16) * height`. That width and height describe the **whole
charset bitmap**, not an individual glyph's bounding box. Per-character
width/offset arrays and slug bitvectors are stored as separate items whose
contents the offline inspector validates for framing and skips.

## Coverage of the pinned archive

**Local observation:** Running the
[font inspector](../../scripts/inspect-medley-font.py) across all 310 files in
`medley/fonts/medleydisplayfonts/` parsed every file cleanly, with no
unsupported item tag and no trailing bytes. Across the archive:

- **Dispatch layouts:** 243 vector-layout files and 67 single-charset files (no
  uniform-layout files).
- **Charset slots:** 2,050 direct charset records (all 2,050 included a one-bit
  bitmap), 4,455 indirect records, 71,835 slug slots, and four uninstantiated
  slots.
- **Format versions:** The four version 1 files are all Dancer faces with a
  two-slot dispatch and legacy `\SFAscent`, `\SFDescent`, and `\SFHeight`
  metric labels—aliases accepted alongside the newer `FONTASCENT`,
  `FONTDESCENT`, and `FONTHEIGHT` names by `MEDLEYFONT.READ.VERIFIEDFONT`. All
  306 version 2 files in this archive have 256 slots. Both facts are
  observations of this shipped archive, not universal version invariants.

| Example file | Bytes | Inspection result |
| --- | ---: | --- |
| `DANCER08-MRR.MEDLEYDISPLAYFONT` | 3,167 | Version 1 single layout: charset 0 direct, other slot uninstantiated. SHA-256 `de950b8f3e1aa529c5881dd96ea0b3c6a061aa947ed28572ed7656806ea2af55`. |
| `CLASSIC12-MRR.MEDLEYDISPLAYFONT` | 479,730 | Version 2 vector: 101 direct, 155 slug; this filename's SHA-256 is in the [release inventory](release-inventory.md#saved-images-and-selected-artifact-identities). |
| `GACHA12-MRR.MEDLEYDISPLAYFONT` | 10,138 | Version 2 vector: one direct, 102 indirect, 153 slug. SHA-256 `6e32a8e603287d061004a87455392e002533879547185944231faa83fd552195`. |
| `HELVETICA18-BRR.MEDLEYDISPLAYFONT` | 4,850 | Version 2 single layout: dispatch and `CS` agree on 0, but the stored `CHARSETNO` word is `0xffff`. This is the only such disagreement in the archive. SHA-256 `6b8516b24af7b1b00656df899c7cfc4bcf67822773fdab27b48f61c4c127b303`. |

**Why Medley tolerates the Helvetica mismatch:** In the pinned Lisp source, the
reader checks the `CS` item against the requested charset index, then overwrites
`CHARSETNO` with that requested index when returning direct charset information.
The offline inspector therefore logs the stored `0xffff` mismatch rather than
retrying or rejecting the file. Why `0xffff` was written into that file is not
established. No font in this study was loaded into a running Medley guest or
compared against a rendered screen.

## Reproduce and interpret the report

First obtain `release` using the
[release inventory instructions](release-inventory.md#reproduce-the-inventory).
From the repository root:

```sh
python3 scripts/inspect-medley-font.py \
  "$release"/medley/fonts/medleydisplayfonts/*.MEDLEYDISPLAYFONT \
  > build/research/medley-font-report.json
sha256sum build/research/medley-font-report.json
TMPDIR="$PWD/build/research" PYTHONDONTWRITEBYTECODE=1 MEDLEY_CATALOG_RELEASE="$release" \
  python3 -m unittest discover -s tests -p test_medley_font.py
```

**Verified result:** On Python 3.14.8, schema version 1 produced report SHA-256
`c7305067f2bb893d6aaa6cf435ebbf1441507585ddbd943511047d7f0197229a`. The sorted
JSON report records each file's basename, byte length, SHA-256 hash, selected
descriptor metrics, charset-section offset, dispatch counts, item-type counts,
and aggregate bitmap geometry. Note that item counts include nested items inside
containers and pointer arrays; they are neither Lisp object counts nor glyph
counts.

**Bounded parser profile and test coverage:** `scripts/inspect-medley-font.py`
is a bounded, fail-closed parser for this **display-font file profile**, not a
drop-in replacement for Medley's Lisp reader. It accepts versions 1 and 2,
single-line ASCII printed items, simple descriptor atoms, `SMALLP`, `FIXP`, word
blocks, bitvectors, one-bit bitmaps, recursively framed lists (`ALIST`, `PLIST`,
`LIST`), and pointer arrays. It requires contiguous, non-overlapping charset
records with no trailing bytes; unknown item tags, non-`DISPLAY` font devices,
malformed pointers, and bitmaps with depths other than one bit fail closed. To
keep offline inspection bounded, it enforces hard caps of 512 regular files per
run, 16 MiB per file, 4,096 charset slots, 65,536 items, 4,096-byte printed
values, and 12 levels of item nesting per file.

Synthetic unit tests exercise direct, indirect, slug, and uninstantiated slots,
both single-charset remainder flags, source-supported uniform dispatch, broken
framing, every truncated prefix of a fixture, and file/input bounds. Setting
`MEDLEY_CATALOG_RELEASE` enables the opt-in archive test that checks all 310
bundled display font files against the verified report digest.

## What this establishes, open questions, and rights

- **What it establishes:** Container-level framing, format-version split,
  dispatch-table structure, aggregate one-bit bitmap geometry, and the sole
  stored `CHARSETNO` mismatch across all 310 shipped display font files,
  cross-referenced against the pinned Lisp implementation.
- **What it does not establish:** Semantic validity of glyph widths or offsets
  inside a charset raster, character-set encodings, whether indirect (`ICS`)
  references resolve to valid target fonts, Medley's runtime font-selection
  behavior, or visual equivalence on a live screen.
- **Open questions:** What produced the stored `0xffff` `CHARSETNO` value in
  `HELVETICA18-BRR.MEDLEYDISPLAYFONT`; how indirect charset chains resolve at
  runtime across the shipped font set; and how rendered guest text compares
  against these packaged bitmaps.
- **Rights and non-extraction boundary:** The inspector emits no glyph bytes,
  font conversions, specimen sheets, width/offset arrays, slug bitvectors, or
  indirect font specifications. All checked-in test fixtures are synthetic. Keep
  downloaded fonts and generated JSON reports under ignored `build/research/`;
  see the [release rights boundary](release-inventory.md#availability-and-rights).

Last verified: 2026-12-12.
