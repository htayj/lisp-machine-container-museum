---
type: Reimplementation Specification
title: Medley 261130 sysout format and Maiko loader subset
description: Bounded reconstruction of the shipped Medley sysout interface page, file-to-virtual page map, and Maiko 3.51 file-loading order.
tags: [medley, interlisp, maiko, sysout, preservation]
timestamp: 2026-12-12T23:27:58-05:00
---

# Medley 261130 sysout format and Maiko loader subset

## Status and reconstruction claim

The three shipped sysouts are page-indexed VM snapshots, not relocatable object
files. Maiko reads an interface page at byte 512, uses it to find a table of file
page to virtual page destinations, then copies pages in file order. Multiple file
pages can target the same virtual page: all three shipped images do this. A
reimplementation that interprets the map as a bijection will reject genuine images.
This specification claims file representation compatibility for the selected
header and page-map subset. It does not claim boot, guest instruction execution,
source compatibility, or writer compatibility.

## Release profile and conformance levels

The single selected profile is the full Linux x86_64 `.tgz` from Interlisp/medley
release [`medley-261130-635f9f8f_260319-9259716e`][release], Medley source
`635f9f8fa16766529d24b1d09987369b2bdfcc57`, paired as distributed with the X11
Maiko executable and with Maiko source pinned for this analysis at
`9259716e9a797fefcdb59b6418b00f434c48dc40`. `RELEASE=351` selects `BIGVM` and
`BIGBIGVM`; little-endian x86_64 uses `BYTESWAP`. The release package tag associates
the source revisions; the packaged `ldex -info` identifies the release class but
prints an empty Git-version field. This is not a bit-identical source build proof.

| Level | Compatibility claim | Status |
| --- | --- | --- |
| Inspect | Interpret the selected on-disk IFPAGE fields and ordered FPTOVP map, enforce bounded parsing rules, report identity and mapping statistics | Reference implementation and synthetic tests; all three shipped images inspected |
| Materialize | From accepted files, reconstruct the image-page overlay in a logical 512-byte page address space, including repeated destinations and cell byte order | Specified from source; not implemented by the inspector; still needs byte-level oracle |
| Boot and execute | Rebuild live machine state, resume Lisp bytecode correctly, or save/reload a running world | Reserved; no ABI, opcode, object-tag, host-interface, or Lisp application compatibility claimed |

## Normative language

`MUST` denotes a requirement on the named subset, not a promise that the historic
loader validates malformed input. This is a file format and loader study, not an
interactive application specification; the format and page-copy operation do not
own keyboard or pointer bindings. Maiko's display, input, and the guest's
application gestures are outside this contract.

## Evidence ledger

| Code | Witness | Establishes and limits |
| --- | --- | --- |
| SRC | Pinned Maiko [loader][loader], [IFPAGE][ifpage], [memory map][memmap], [VM constants][vmconstants], [FPTOVP macros][macros], [byte swap][swap], and [version profile][version] | Layout, guards, and source-visible order; not proof of an exact binary build |
| ART | Hash-identified `lisp.sysout`, `full.sysout`, `apps.sysout`, and `ldex` from the public archive | Observed file format and release identities; not evidence of resident method bodies or live state |
| RUN-INFO | Private authenticated, non-TCP Xvfb, supplied X11/BSD shared libraries, bounded invocation of packaged `ldex -info` with no sysout argument | Reported “Medley release 3.51,” Linux x86_64 64-bit, 256 MB support, no FFI; no announcement that version matching was disabled. Source takes the info exit before loader entry; no image was booted in this probe |
| MAN | Pinned [Medley command manual][manual-profile] and [memory option][manual-memory] | Advertised roles of the basic, fuller, and apps images and CLI defaults; not byte layout or effective loader allocation |
| INF | Inspector and bounded materializer policy described below | Explicit safety corrections and logical representation choices, not native Maiko side effects |

No contemporary paper is used to infer this 2026 format. Source is authoritative
for the selected loader algorithm; packaged bytes independently constrain the file
profile. The `--mem` discussion in the manual and the legacy `run-medley` script
refer to 256 MB, but that is not the bare loader's automatic size for these files.
The pinned [legacy wrapper][legacy] supplies `-m 256` unless overridden. By contrast,
the [modular launcher][modern] only supplies `-m` if it has a nonempty memory
argument. The script's `--vm-mib=0` means bare-loader selection, not a statement
about how every launcher invokes it.

## Disk layout and ownership

The host launch layer chooses the sysout file and optional VM capacity. An image
owns its serialized header, map, and pages; the Maiko loader owns the scratch
header, temporary map, image copy loop, and display boundary. Later VM startup
owns mapped globals, heap/stack interpretation, devices, and control transfer into
Lisp. The inspector owns none of that runtime state.

A file page (`fp`, physical index) and virtual page (`vp`, destination index) are
both zero-based and 512 bytes long. A Lisp `DLword` is 16 bits (256 per page); a
cell is 32 bits (128 per page). A Lisp word address `a` has logical byte offset
`2*a`, page `a >> 8`, and word offset `a & 255`. The image contains **big-endian**
16- and 32-bit values at their canonical offsets. Maiko's x86 native image buffer
reverses the four bytes in each cell (not just the two bytes per `DLword`); the
`BYTESWAP` struct pairs halfwords in the opposite field order to compensate. A
logical materializer may leave pages, halfwords, and cells in canonical order if
its readers use the corresponding canonical addresses. No host pointer belongs
in the page map. (SRC: [types][types], [page constants][vmconstants],
[IFPAGE declarations][ifpage], [native addressing][addressing], [conversion][swap].)

### Interface page

Read its first 176 bytes at file offset `512` (`fp=1`), before using the map. No
leading magic at byte zero is required by this contract. Offsets below are **bytes
relative to 512**; all fields listed are big-endian unsigned 16-bit unless noted.
Unlisted bytes are opaque to this subset, not proven unused. (SRC, ART.)

| Offset | Field | Interpretation in this subset |
| ---: | --- | --- |
| 0 | `currentfxp` | Saved current frame stack offset in `DLword`s; used after load, not by the inspector |
| 16, 18, 20 | `lversion`, `minrversion`, `minbversion` | Lisp version, real-microcode minimum, emulator minimum fields; only `lversion` and `minbversion` enter the selected loader's comparisons |
| 22, 24, 26 | `rversion`, `bversion`, `machinetype` | Version and machine metadata; none is used as a key substitute |
| 30 | `key` | Required value `0x15e3` |
| 92 | `storagefullstate` | `3` (array switched) or `4` (fully switched) prohibits changing recorded capacity |
| 118 | `fptovpstart` | One-based disk page number locating the map's leading cell |
| 160 | `dllastvmempage` (u32) | Saved maximum virtual page number; not the file page count |
| 164 | `nactivepages` (s32) | File page count, **including** skipped entries and repeated destinations |
| 168 | `ndirtypages` (s32) | Recorded dirty-page field; unused for traversal |
| 172 | `process_size` (u32) | Recorded VM capacity in units of 1,048,576 bytes; zero means no recorded size for capacity selection |

The scratch interface page is not the same object as the mapped interface page
later accessed at Lisp word address `0x140000` (`vp=0x1400`). The map's fixed
**virtual** word address is `0x20000` (`vp=0x200`); that does not determine the
table's **file** position. Maiko reads the mapped copies from the resulting live
memory, rather than assigning the scratch metadata buffers to Lisp globals. A
fixture with valid scratch metadata but absent or overwritten mapped control
pages can pass Inspect; it is not established bootable. (SRC: [memory map][memmap],
[mapped global setup][mapped-globals]; INF.)

### File page to virtual page map (FPTOVP)

Let `N` be file size divided by 512 (exact for Inspect). The first entry is at
`T = (fptovpstart - 1) * 512 + 4`; it is preceded by one cell that the loader
skips. Read **N** big-endian unsigned 32-bit entries. For `0 <= fp < N`, entry
`fp` is the word at `T + 4*fp`; its page payload starts at `512*fp`, not at the
map entry or `512*(fp+1)`. If the entry's high 16 bits are `0xffff`, the file
page is skipped; the low half is immaterial for this test. Otherwise the whole
32-bit value is the virtual page number. For example, `0xffff0001` is skipped,
but `0x0000ffff` is a destination if within capacity. The table can span several
file pages. It is consumed from an independent read buffer before replay, even
when some file pages that contain table data also map into Lisp VM. (SRC:
[table read][table], [map macros][macros], [copy loop][copy]; ART.)

## Loader lifecycle and failure semantics

1. **Resolve capacity.** SRC: explicit nonzero requests must lie in 8–256 MiB.
   The loader opens the file read-only, seeks to 512, reads and native-converts
   the IFPAGE, rejects `lversion < 35010` or `minbversion > 35010` in the
   version-checking build, then chooses the explicit request, else the saved
   `process_size` if nonzero, else 64 MiB. If `storagefullstate` is 3 or 4, the
   chosen size must equal the saved size and `Storage_expanded` becomes false;
   otherwise that flag is true (permission to resize, not proof of a changed
   size). Maiko maps anonymous read/write memory and sets `Lisp_world` before
   getting the file size and checking the key and page count. (SRC: [checks][loader].)
2. **Snapshot the map.** Once the key and floored file page count match, Maiko
   reads the map into temporary storage and converts it. On the X11 path the
   loader initializes and clears the display before copying the pages. A pure
   Materialize implementation does not run that display hook; bytes at
   destinations not provided by the file are absent from the overlay, not an
   assertion that every live display/device byte in Maiko remains zero. (SRC:
   [table read][table], [display setup][display]; INF.)
3. **Replay.** Visit every `fp` in increasing order. Validate each unskipped
   `vp` in `[0, effective_mib * 2048)`. Copy exactly 512 bytes as a logical page
   to `vp`; native-x86 reconstruction reverses each group of four bytes in that
   page. If `vp` was already written, replace it, so the **largest** mapped `fp`
   is the winner. Skips leave the destination state unchanged. A sparse
   materializer may use a last-source index instead of performing intermediate
   writes, if it provides only the final overlay. If supplying a separate
   anonymous logical backing memory, initialize it to zero before placing the
   overlay. SRC: the native loop writes directly to the final buffer; it does
   not sort, reject aliases, or relocate stored pointers. (SRC: [page loop][copy]; INF.)
4. **End of subset.** Native Maiko frees the temporary table, flushes the
   display where configured, closes the descriptor, and returns the capacity.
   `main` then builds atom/device pointers, initializes interface/I/O/statistics
   and storage, sets cursor/file/keyboard state, and calls `start_lisp`.
   `init_ifpage` rewrites fields, including effective process size and last
   page; if `Storage_expanded` is false, a mismatching mapped last page aborts.
   `start_lisp` clears selected pending interrupts, uses `currentfxp` to get
   the saved frame, checks and advances across free stack blocks, invokes
   `FastRetCALL`, initializes interrupts, then enters bytecode dispatch.
   These phase boundaries are SRC, not an implementation specification for
   those phases. (SRC: [after loading][startup], [IFPAGE init][init-ifpage].)

### Bounded validation and failure behavior

The inspector takes exactly one uncompressed local regular file; it opens that
file read-only, never loads an image as code, emits no page bytes, and does not
start the emulator. It MUST require a file length of 1024 bytes through 256 MiB
inclusive, exactly divisible by 512; the header and full table must fit and be
read in full. It validates the size request, size/key/version/count, effective
capacity, table extent, and every non-skip destination. It requires the selected
capacity to be 8–256 MiB even when the saved field supplied it. Other header
fields are data, not implicit assertions of validity of the heap. The checker
streams SHA-256 from the same open descriptor, bounded by its initial length;
size and modification/change timestamps must not show changes across the read.
Use a stable copy: metadata comparison is not locking or proof against all
concurrent mutation. (INF.)

On success, stdout contains one JSON object (exit 0) with identity, capacity,
IFPAGE, and FPTOVP summary. `duplicate_writes` counts writes after the first per
destination; `unique_virtual_pages = mapped_entries - duplicate_writes`.
`ifpage_virtual_page_source` and `fptovp_virtual_page_source` are the winning `fp`
for the fixed `vp`s above, or `null` if no write maps there. `min_virtual_page`
and `max_virtual_page` are also `null` if no destination was written. Format
rejection or input I/O failure yields stderr, exit 1, no JSON, and leaves the
input unchanged; CLI syntax errors use the argument parser's exit 2. Output
transport failures are outside this guarantee. A bounded materializer MUST
validate fully and keep any partial result private on failure.
(SRC for successful replay; INF for validation, staging, and reporting.)

The historical loader instead warns about a non-integral page count, compares
against its floor, checks raw reads only for `-1` (not short reads), and does
not expressly bound table span, saved capacity, or destination pages like this
inspector. Native display and VM initialization are not transactional; the
source has exit/error paths after allocation and potential side effects. Do not
reproduce malformed-input behavior or use native Maiko as a parser for untrusted
or deliberately invalid images. (SRC: [loader][loader], [map read][table],
[copy loop][copy]; INF.)

### Save boundary

This profile is read-only. The [native writer][writer] uses the mapped table
past its leading cell, seeks to each file-page position (skipping holes), writes
page runs in disk order and explicitly rewrites the interface page at byte 512.
The selected build does not use the non-BIGVM table-sorting branch. In the Unix
path it writes a temporary sibling, closes it, unlinks the destination, then
renames; this sequence is not an atomic replace contract and does not establish
rollback. Do not infer image freshness or successful save from inspection.
No writer, guest save invocation, or save/restart compatibility is implemented.
(SRC, INF.)

## Conformance tests and comparison procedure

Run `python3 -m unittest discover -s tests -p test_medley_sysout.py -v` for the
synthetic Inspect tests. Fixtures contain no upstream bytes.

| Case | Discriminator and expected result |
| --- | --- |
| Header and table | Separate scratch header, one leading map cell not counted as an entry, signed count fields, big-endian decode, version thresholds distinct from equality |
| Map | `0xffff1234` skips; `0x0000ffff` is a valid in-range VP; `0x00010000` must not truncate to page zero when outside capacity; later file page wins for a duplicate VP; empty map overlay allowed |
| Capacity | Zero/auto, a saved nonzero size, an explicit override, the first out-of-range page, and both locked storage states; allow exact capacity reuse even in locked state |
| Rejection | Short/unaligned/non-regular/oversized files, wrong key, mismatched or negative count, invalid or truncated table, invalid version/size; no partial stdout or changed input |
| Materialize (pending) | Synthetic duplicate with *different* page contents and a page beginning `01 02 03 04 05 06 07 08`. The last payload wins, unassigned pages are absent from the overlay, and native x86 bytes begin `04 03 02 01 08 07 06 05`. Do not run malformed fixtures in historical Maiko |

For artifact comparison, verify the archive digest, unpack it in ignored scratch
storage, and run the [inspector](../../scripts/inspect-medley-sysout.py) on each
`medley/loadups/*.sysout`. The local command was
`python3 scripts/inspect-medley-sysout.py PATH_TO_SYSOUT` (Python 3.14.8);
`sha256sum` independently matched the images' reported digests. Summary counts
exclude the skipped leading map cell from the entry count. Reading pairs of
payload pages that target the same VP showed byte equality for every successive
pair in all three fixtures. That equality is **not** a loader condition and
means these images alone cannot distinguish first-write from last-write wins.

For a runtime comparison, use a disposable copy and isolated X11 environment;
record executable, image, dependency and effective `-m` identities. Never use the
bundle originals as a writable VM destination. Inspect's final-overlay metadata
and a launch reaching a prompt would be different witnesses.

## Known unknowns and nonclaims

- **TODO-RUNTIME-OVERLAY:** Build an instrumented Maiko from the pinned source and
  load the hash-verified public `full.sysout`, stopping at loader return before
  `build_lisp_map`. Compare selected logical pages and hashes (IFPAGE, FPTOVP,
  and one repeated destination) with Materialize; raw x86 bytes will differ by
  cell reversal, but canonical bytes at these mapped destinations should match.
  A second positive synthetic *pure replay* probe should distinguish winners
  with differing contents, without asking native startup to execute the fixture.
- **TODO-RUNTIME-HANDOFF:** With a known-good private public image, record phase
  markers immediately before and after `init_ifpage` and before `dispatch` for
  bare-default and explicit `-m 256`. Compare the reported capacity, mapped
  `process_size`, and last virtual page to distinguish a 64-MiB inherited
  capacity from 256-MiB launcher allocation and prove the handoff without
  extrapolating from the info flag or a screenshot.
- **TODO-SOURCE-CLOSURE:** Object/tag layouts, stack-frame and bytecode restart
  contracts, image-building/loadup provenance, and Lisp-level VM save lifecycle
  need separate study before anything claims boot, save, or binary compatibility.

## Artifact identities and observations

| Artifact (within distribution unless otherwise noted) | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` | 183306570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `medley/loadups/lisp.sysout` | 9193472 | `280a4a3bde7c146f392f0726c940747711f4b8aae81816262d9a89604a060f90` |
| `medley/loadups/full.sysout` | 11510272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `medley/loadups/apps.sysout` | 13567488 | `ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7` |
| `maiko/linux.x86_64/ldex` | 1285520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |

| Image | File pages | Skips | Duplicate writes | Unique mapped destinations |
| --- | ---: | ---: | ---: | ---: |
| `lisp.sysout` | 17956 | 2 | 208 | 17746 |
| `full.sysout` | 22481 | 2 | 215 | 22264 |
| `apps.sysout` | 26499 | 2 | 215 | 26282 |

All three have key `0x15e3`, `lversion=39424`, `minbversion=11008`,
`machinetype=3`, `storagefullstate=0`, `process_size=64`,
`dllastvmempage=131071`, `currentfxp=12148`, and `fptovpstart=1023`. The latter
puts the first map entry at byte 523268. In each, `fp=0` and `fp=2` are skips;
`fp=1` supplies the effective `vp=5120` IFPAGE and `fp=1022` supplies the effective
`vp=512` FPTOVP base. Each image maps no VP below 256 or above 32767, despite
recording a maximum saved VM page of 131071. Those are artifact observations,
not format bounds. The public archive, unpacked worlds, Maiko source and binaries,
and raw evidence remain in ignored research storage. No other image distribution
or restricted collection was used.

## Sources

- Interlisp project, [Medley release and distribution assets][release], GitHub
  release ID `466075193`, `.tgz` asset ID `821612459`. The observed archive digest
  matches the GitHub asset metadata.
- Interlisp project, pinned Maiko [source][maiko], Medley [launch manual][manual-profile],
  [legacy runner][legacy], and [modular runner][modern].
- Packaged [configuration-info branch][info] probed as described in the evidence
  ledger, not through a Lisp session. Source shows X option processing before the
  info exit, explaining the private display requirement.

Last verified: 2026-12-12.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[maiko]: https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40
[loader]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/ldsout.c#L61-L228
[table]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/ldsout.c#L230-L280
[copy]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/ldsout.c#L282-L342
[ifpage]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/ifpage.h#L14-L328
[memmap]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/lispmap.h#L49-L98
[types]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/lispemul.h#L19-L26
[vmconstants]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/lispemul.h#L485-L506
[macros]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/lispemul.h#L584-L593
[swap]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/byteswap.c#L25-L34
[version]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/version.h#L136-L150
[addressing]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/adr68k.h#L30-L60
[display]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/initdsp.c#L169-L218
[mapped-globals]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/initsout.c#L219-L246
[init-ifpage]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/initsout.c#L111-L141
[startup]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/main.c#L722-L817
[writer]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/vmemsave.c#L305-L506
[info]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/main.c#L373-L390
[manual-profile]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/man-page/medley.1.md#L49-L74
[manual-memory]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/man-page/medley.1.md#L184-L193
[legacy]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/run-medley#L39-L45
[modern]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/scripts/medley/medley_run.sh#L213-L220
