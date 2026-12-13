---
type: Artifact Analysis
title: Medley online help and the IRM DInfo index
description: Explains how HelpSys connects the Interlisp-D Reference Manual index, DInfo navigation graph, and TEdit files, with a bounded offline index inspection.
tags: [medley, interlisp, documentation, help, dinfo, tedit]
timestamp: 2026-12-13T04:51:00Z
---

# Medley online help and the IRM DInfo index

Medley's online **Interlisp-D Reference Manual (IRM)** is not stored in one
monolithic help database. Instead, it separates term lookup, topic navigation,
and formatted text across three artifacts:

1. **`IRM.HASHFILE`** — a binary expression hashfile indexing lookup terms to
   reference records;
2. **`IRM.DINFOGRAPH`** — a DInfo navigation graph mapping topic nodes to
   document files and character ranges; and
3. **Separate TEdit files** (33 `.TEDIT` files in `medley/docs/dinfo/`) —
   Medley's native formatted-text documents holding the manual prose.

Two LispUsers modules—**HelpSys** (term lookup and the `man` command) and
**DInfo** (graph navigation and TEdit display)—tie these layers together, and
HelpSys's `man` command can also dispatch to documentation sources outside the
IRM.

Three discoveries come out of combining pinned source inspection with a bounded
offline scan of `IRM.HASHFILE`:

1. **Native Medley/TEdit UI substrate, not CLIM.** DInfo builds its menus,
   navigation controls, and document display on Medley's `WINDOWPROP`, native
   menus, and TEdit window/stream operations.
2. **A clean 10,007-bucket index on disk.** The shipped `IRM.HASHFILE` uses
   expression format `E` with 3,328 occupied buckets, 6,679 free buckets, and
   zero deleted buckets, with live payload offsets spanning bytes 40,037–331,421.
   Occupied buckets are hash slots, not necessarily 3,328 distinct manual
   articles or functions.
3. **Archive and source match byte-for-byte; live `full.sysout` setup is
   verified separately.** `IRM.HASHFILE`, `IRM.DINFOGRAPH`, and `IRMTOP.TEDIT`
   in the release tarball are byte-identical to the pinned Medley source
   checkout. This offline inspection does not boot Medley, but the companion
   [live HelpSys and DInfo workflow study](help-workflow.md) independently
   verifies that `HELPSYS`, `DINFO`, and `IRM.HOST&DIR`
   (`{MEDLEY}<docs>dinfo>`) are already active on a fresh `full.sysout` boot
   (while `lisp.sysout` and `apps.sysout` remain untested).

The offline inspector verifies `IRM.HASHFILE`'s header, bucket table, and offset
bounds without decoding lookup terms, reading Lisp forms, parsing
`IRM.DINFOGRAPH`, or rendering TEdit prose.

## What the source establishes

The selected profile is the full Linux `x86_64` archive of
[Medley `medley-261130-635f9f8f_260319-9259716e`][release] (archive SHA-256
`c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`; see the
[release inventory](release-inventory.md)), with Medley source pinned to
`635f9f8fa16766529d24b1d09987369b2bdfcc57`. The upstream
[DInfo setup note][setup] instructs users to load the LispUsers modules
`HELPSYS` and `DINFO`, set `IRM.HOST&DIR` to the document directory, and then
open DInfo from the right-button menu. That note is published setup guidance,
not by itself an observation of every sysout profile; for live `full.sysout`
boot registration and lookup behavior, see
[Looking up the Interlisp-D Reference Manual in Medley](help-workflow.md).

- **HelpSys resolves references.** On its IRM path, HelpSys opens `IRM.HASHFILE`
  from `IRM.HOST&DIR` unless an explicit hash filename is configured. Before
  calling `GETHASHFILE`, it uppercases the keyword and converts it to an atom.
  Source shows an optional type filter, primary-reference preference within that
  filter, and a choice menu when multiple references match. Smart lookup can
  also route an unescaped `*` to wildcard matching or consult a cached keyword
  list for spelling correction, so lookup is more than a case-insensitive hash
  probe. A chosen reference names a DInfo node; its reference record describes
  `CH#` as the character position or, when unspecified, a name search.
  ([Index open][open-index], [lookup][lookup], [reference record][ref-record],
  [display reference][display-ref].)
- **DInfo handles navigation and rendering.** Its graph reader loads the saved
  graph properties and node list via `READFILE`, then derives default host,
  device, and directory values from the graph file's own location. Navigation
  resolves a node's target file, opens a TEdit text stream over the node's
  range, and positions the document view. The graph menu and navigation controls
  use Medley's `WINDOWPROP`, native menus, and TEdit stream/window operations.
  That observed source substrate is native Medley/TEdit, not evidence of CLIM.
  Runtime outcomes of individual gestures were not tested by this offline
  format study; see
  [Looking up the Interlisp-D Reference Manual in Medley](help-workflow.md) for
  live `Lookup` and `HELPSYS` observations on `full.sysout`.
  ([Graph read][graph], [node display][node-display],
  [file resolution][resolve].)
- **The generic `man` route is broader.** The `DEFCOMMAND` entry point calls
  `GENERIC.MAN.LOOKUP`, which routes a query according to the kind of argument.
  In its string branch, the candidate sources are IRM, Common Lisp HyperSpec,
  repository lookup, and other documentation lookup; the code does not imply
  that every query consults every source. Only the IRM hashfile is inspected
  here. Source files and shipped `.LCOM` binaries are also distinct witnesses:
  having compiled modules on disk in the archive does not prove which
  definitions are resident in a running image. ([Command][command],
  [dispatch][dispatch].)

## What the offline reader checks

[`scripts/inspect-medley-help.py`](../../scripts/inspect-medley-help.py) checks
one local regular expression hashfile against the on-disk layout established by
`library/HASH`'s [creation][create], [open][open], [enumeration][map],
[replacement][update], [deletion][delete], and [pointer/status macros][macros].
It stays strictly inert: it never invokes a Lisp reader, never follows payload
pointers, never parses `IRM.DINFOGRAPH`, never opens TEdit files, and never
executes document callbacks. In particular, native Lisp reader syntax in
companion files is never treated as an instruction to the offline tool.

| Byte position | Disk metadata in this profile |
| --- | --- |
| 0–2 | Big-endian unsigned 24-bit count of occupied buckets |
| 3–5 | Big-endian unsigned 24-bit bucket count `N` |
| 6, 7 | ASCII `E` for the selected expression format, followed by the saved item-length byte. The inspector reports this byte, but does not use it to size a record |
| `8+4*i`, `0 <= i < N` | Status byte (`0x00` free, ASCII `U` used, ASCII `D` deleted), followed by a big-endian unsigned 24-bit file offset for a used bucket; the other statuses do not name a current value |
| `8+4*N` | Reserved zero byte created after bucket storage; not a bucket |
| `9+4*N` to end of file (exclusive) | Opaque record storage. The native writer appends a printed key and value; replacement can leave old records behind. Offsets need not be ordered by bucket number |

**Inspector policy versus historical behavior:** The checker enforces a 16 MiB
maximum file size, checks that the entire bucket table and every used offset fit
within bounds, requires the header's occupied count to match a full table scan,
and requires the zero separator and known status bytes. These are fail-closed
inspector policies, not claims that historical `OPENHASHFILE` rejects every
malformed input in the same way. Its SHA-256 digest covers all opaque record
bytes. Output is restricted to aggregate structural metadata and, when requested
with `--bucket`, one bucket's status and live file offset—never a key, value,
manual excerpt, or page image. On error, the script writes a message to stderr
and emits no partial JSON.

## Shipped artifact observations

**Local observation:** The three key DInfo files in the pinned full Linux
`x86_64` archive (archive SHA-256
`c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`) each
compared byte-identical to their counterparts in the pinned Medley source
checkout:

| Public archive member | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley/docs/dinfo/IRM.HASHFILE` | 331,476 | `bcd8fd8f4c322d8ced3d6b11fb24b9bbeabd247bd7ce67151ec7903c5375284f` |
| `medley/docs/dinfo/IRM.DINFOGRAPH` | 47,688 | `2a09e40a6237c14411d0eeef8110a16500e9955ffd0247af34ef0df44a0dcfa6` |
| `medley/docs/dinfo/IRMTOP.TEDIT` | 2,635 | `ec94f0230b29d56be87a1f2b6129738264be3a48ffea9d9fe61970ce505eda45` |

- `medley/docs/dinfo/` contains **33 `.TEDIT` files**, including `IRMTOP.TEDIT`.
  That is a file inventory, not the number of DInfo graph nodes.
- Scanning `IRM.HASHFILE` confirms expression type `E`, item-length byte `0`,
  **10,007 buckets** (`3,328` used, `6,679` free, `0` deleted), a record region
  beginning at byte **40,037**, and live payload offsets spanning bytes
  **40,037–331,421**.
- Inspecting `--bucket 1` demonstrates one occupied bucket pointing to file
  offset **208,104**, without emitting any record contents.

No manual text or decoded help payload is tracked in this repository.

## Reproduce the inspection

Obtain the extracted release directory using the
[release inventory instructions](release-inventory.md#reproduce-the-inventory),
then pass the extracted `medley/docs/dinfo/IRM.HASHFILE` (shown below as
`PATH_TO_IRM.HASHFILE`) to the inspector (verified locally on Python 3.14.8):

```sh
python3 scripts/inspect-medley-help.py PATH_TO_IRM.HASHFILE
python3 scripts/inspect-medley-help.py PATH_TO_IRM.HASHFILE --bucket 1
python3 -m unittest discover -s tests -p test_medley_help.py -v
```

The synthetic unit test suite requires no downloaded Medley archive or running
emulator. It tests free, used, and deleted bucket states, count validation and
24-bit non-native integer widths, a bucket table crossing the reader's
read-chunk boundary, the shortest valid empty table, header/format/offset
errors, FIFO rejection, and the 16 MiB file-size cap. Deliberately non-Lisp
opaque bytes in the fixture record region verify that structural acceptance
neither promises valid Lisp record bodies nor reads them as Lisp.

## What this establishes, limits, and next checks

- **What it establishes:** Source-level architecture of HelpSys, DInfo, and
  `library/HASH` in the pinned commit (including the native Medley/TEdit UI
  substrate rather than CLIM); byte-for-byte identity of `IRM.HASHFILE`,
  `IRM.DINFOGRAPH`, and `IRMTOP.TEDIT` between the release archive and pinned
  source checkout; and structural consistency of `IRM.HASHFILE`'s header,
  10,007-bucket table, separator byte, and in-bounds live offsets.
- **What it does not establish:** Hash or probe consistency, valid record starts
  inside the opaque data region, key or value syntax, whether DInfo targets
  resolve to valid TEdit files and ranges, compatibility with the separate
  native text-hashfile format, or live HelpSys/DInfo behavior in a booted
  sysout (for live `full.sysout` registration, hits, silent misses, and the
  unconfigured-directory control, see
  [Looking up the Interlisp-D Reference Manual in Medley](help-workflow.md)).
- **Next checks (open questions):** No live HelpSys/DInfo UI behavior is claimed
  by this offline study itself. For `full.sysout`, the companion
  [live help workflow dossier](help-workflow.md) now establishes preconfigured
  `HELPSYS`/`DINFO`/`IRM.HOST&DIR` registration, direct and menu-driven IRM
  hits opening the target DInfo node and positioning the read-only TEdit view,
  silent compact-menu misses, and the unset-directory `HELPSYS` guard. Live
  checks remain open for alternate sysout profiles (`lisp.sysout`,
  `apps.sysout`), wildcards, spelling correction, multi-hit choice menus,
  `Find!`, and `?` + Return / `HELP` / `man`.
  Before implementing any offline resolver, establish the actual accepted
  key/value syntax and cross-reference structure from bounded fixtures; never
  evaluate arbitrary Lisp forms or grant document-embedded filenames host
  filesystem access. Full `IRM.DINFOGRAPH` parsing, the TEdit file format, and
  native compiled helper behavior remain outside this reader.
- **Rights boundary:** Keep extracted release files under ignored
  `build/research/`; see the
  [release rights boundary](release-inventory.md#availability-and-rights). No
  manual prose or decoded payloads are republished here.

Last verified: 2026-12-13.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[setup]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/dinfo/README.md
[open-index]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/HELPSYS#L1690-L1718
[lookup]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/HELPSYS#L1555-L1629
[ref-record]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/HELPSYS#L78-L90
[display-ref]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/HELPSYS#L1371-L1414
[graph]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/DINFO#L270-L313
[node-display]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/DINFO#L1008-L1082
[resolve]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/DINFO#L1095-L1111
[command]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/HELPSYS#L97-L99
[dispatch]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/HELPSYS#L163-L198
[create]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/HASH#L145-L167
[open]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/HASH#L307-L340
[map]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/HASH#L285-L305
[update]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/HASH#L449-L475
[delete]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/HASH#L385-L391
[macros]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/HASH#L559-L594
