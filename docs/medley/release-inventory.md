---
type: Artifact Analysis
title: Medley Linux x86-64 release inventory
description: An offline, metadata-only inventory of the selected Medley release's images, programs, fonts, documentation, and module files.
tags: [medley, interlisp, maiko, preservation]
timestamp: 2026-12-13T03:34:00-05:00
---

# Medley Linux x86-64 release inventory

The selected upstream Medley archive for 64-bit x86 Linux ships **2,959 regular
files** (325,957,434 bytes) and **seven symbolic links** across three top-level
directories: `medley/` (2,727 files), `notecards/` (225 files), and `maiko/`
(seven files). Inside are saved Lisp memory images (`.sysout` files), their
build transcripts (`.dribble` logs), compiled Interlisp and Common Lisp modules
(`.lcom` and `.dfasl`), source files, 310 display fonts, and documentation trees.

Four findings stand out from this offline inspection:

1. **Three upstream repositories, two tag IDs.** Although the release tag encodes
   only the Medley and Maiko commits, the release build pulls a third repository
   (`Interlisp/notecards`) separately and bundles it under `notecards/`.
2. **Four saved images, not one.** Alongside the three release loadups
   (`lisp.sysout`, `full.sysout`, and `apps.sysout`), the tarball carries a
   separate internal `starter.sysout`.
3. **Nearly every compiled module sits beside a source candidate.** Under
   filename-only rules, 783 of 786 compiled modules have a matching `.lisp` or
   extensionless sibling in the same directory; three `.LCOM` files do not.
4. **Display fonts only, and two well-known systems are absent.** The archive
   ships only `medleydisplayfonts/`, omitting the Interpress and PostScript font
   trees present in the Medley source repository. Neither LOOPS nor the
   historical Xerox Grammar Writer's Workbench (LFG) is bundled here.

This page catalogs **what is shipped on disk**, not which programs or resources
are resident in a given Lisp image, initialized at startup, or verified in a
running session. The [software census](software-census-data.md) groups all 786
compiled module paths and separately reconciles loadup records and selected
source declarations. For interactive checks, see the [software guide](software.md);
for deeper offline format studies of the bundled
fonts and manual index, see [display fonts](display-fonts.md) and
[online help](online-help.md).

## Inspected distribution

| Artifact or source | Identity |
| --- | --- |
| [Upstream release](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e) | `medley-261130-635f9f8f_260319-9259716e`, published 2026-12-02 UTC |
| [Full Linux x86-64 archive](https://github.com/Interlisp/medley/releases/download/medley-261130-635f9f8f_260319-9259716e/medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz) | `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz`, 183,306,570 bytes; SHA-256 `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`, matching the GitHub asset digest |
| [Medley source](https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57) | `635f9f8fa16766529d24b1d09987369b2bdfcc57` |
| [Maiko source](https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40) | `9259716e9a797fefcdb59b6418b00f434c48dc40` |
| [NoteCards source](https://github.com/Interlisp/notecards/tree/3596e769bc9f8682f865d2bdec99fbd1cb5438b3) | `3596e769bc9f8682f865d2bdec99fbd1cb5438b3`; `apps.dribble` records `NOTECARDS 3596e76`, and the bundle's `notecards/` matched that checkout in a recursive comparison excluding `.git` |

**Sourced build provenance:** The pinned
[build workflow](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/.github/workflows/buildLoadup.yml)
checks out NoteCards separately and archives its `main` branch with
`git archive`. Because the Medley and Maiko IDs in the archive filename do not
encode that third commit, the NoteCards revision has to be pinned from
`apps.dribble` and verified against the checkout. The pinned
[tar-building script](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/scripts/release-make-tars.sh)
also packages standalone loadup and runtime tarballs separately; the counts
below apply strictly to this combined full `.tgz`, not to those standalone
assets, a Git checkout, or another platform's distribution.

## Files and bytes

**Local observation:** Across the extracted release, `medley/` holds 2,727
regular files, `notecards/` holds 225, and `maiko/` holds seven. The catalog
script classifies each regular file conservatively by its filename suffix or
enclosing directory, without parsing Lisp code, font containers, or document
formats. A recognizable suffix therefore records a naming convention, not proof
that a file is well-formed or loadable.

| File class | Files | Bytes | Classification boundary |
| --- | ---: | ---: | --- |
| Saved Lisp images | 4 | 43,545,600 | `.sysout`, including the internal starter image |
| Loadup companions | 9 | 7,434,826 | Other regular files under `medley/loadups/`: six `.dribble` logs, `exports.all`, `whereis.hash`, and `fuller.database` |
| Compiled modules | 786 | 15,476,015 | 648 `.lcom` and 138 `.dfasl`, ignoring suffix case |
| Lisp source by suffix | 43 | 978,885 | `.lisp` |
| Extensionless source candidates | 740 | 36,480,071 | Same-directory names matching a compiled basename, case-insensitively |
| Display fonts | 310 | 9,631,313 | `.medleydisplayfont`, all under `medley/fonts/medleydisplayfonts/` |
| Documentation candidates and companions | 495 | 176,996,515 | `.tedit`, `.ted`, `.pdf`, `.md`, and remaining regular files under a `docs/` directory; includes indexes and examples, not just prose |
| Other | 572 | 35,414,209 | Includes host executables, shell scripts, character tables, example notefiles, and extensionless files without a same-directory compiled match |
| **Total regular files** | **2,959** | **325,957,434** | One SHA-256 per regular file; links are separate |

Interlisp traditionally stores many source files without filename extensions
(for example, `FILEBROWSER` beside `FILEBROWSER.LCOM`). Pairing each compiled
file against same-directory `.lisp` or extensionless siblings finds at least one
source candidate for **783 of the 786 compiled modules**. The three compiled
files without a candidate under these rules are:

- `medley/internal/MSX.LCOM`
- `medley/lispusers/DIR-TREE.LCOM`
- `medley/lispusers/migration/IL-SIM.LCOM`

That result means only **no matching sibling in the same directory under these
rules**—not that source code has been lost. For the 388 directory-fallback
modules, the [Medley fallback module index](module-index.md#source-exceptions)
subsequently locates the shipped, pinned gzipped Lisp source
`lispusers/migration/IL-SIM.gz` for `IL-SIM.LCOM` (excluded by the sibling rule
because it ignores `.gz`), while confirming no same-directory extensionless or
`.LISP` source at the Medley pin for `DIR-TREE.LCOM` (companion
`DIR-TREE.TEDIT` only). Conversely, a candidate match does not establish that
the compiled file was built from that exact source file, that it is up to date,
or that source and binary are behaviorally equivalent.

### Saved images and selected artifact identities

| Archive-relative pathname | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley/loadups/lisp.sysout` | 9,193,472 | `280a4a3bde7c146f392f0726c940747711f4b8aae81816262d9a89604a060f90` |
| `medley/loadups/full.sysout` | 11,510,272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `medley/loadups/apps.sysout` | 13,567,488 | `ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7` |
| `medley/internal/loadups/starter.sysout` | 9,274,368 | `40d99fe7c955fe0e8dd0f6c7d3488f377ec13d69c3ed7d9a29640a7ca348b296` |
| `medley/fonts/medleydisplayfonts/CLASSIC12-MRR.MEDLEYDISPLAYFONT` | 479,730 | `3ca6596fadfe8572aadd17da7c61996b7e52f8cc7b424f340f704eb7e70ed176` |
| `medley/docs/dinfo/IRM.DINFOGRAPH` | 47,688 | `2a09e40a6237c14411d0eeef8110a16500e9955ffd0247af34ef0df44a0dcfa6` |
| `notecards/system/NOTECARDS.LCOM` | 12,533 | `c76f49de0344b12a53cfeb8c135e7d478cc936436fb1f560e428eda9ef157ae9` |

### Application, help, and font waypoints

The generated catalog includes a `waypoints` section as a curated path index for
navigating major subsystems. Every regular file remains searchable in the full
`files` array; an empty waypoint entry is never a test for whether a program is
implemented. Representative starting paths in the combined archive are:

- **Editors and drawing:** `medley/sources/SEDIT*`, `medley/library/tedit/`,
  and `medley/library/sketch/` carry both source candidates and compiled files.
  TEdit and Sketch also ship PDF guides under their `docs/` subdirectories.
- **Tools, communication, and workspaces:** `medley/library/FILEBROWSER`,
  `medley/library/GRAPHER`, `medley/library/MASTERSCOPE`,
  `medley/sources/INSPECT`, `medley/library/CHAT`, the `medley/library/lafite/`
  mail tree, and `medley/rooms/` provide clear entry points. `medley/clos/` and
  the separate `notecards/` tree likewise contain both source and compiled
  candidates; NoteCards also bundles example notefiles and
  `docs/user-guide-v2.0/`.
- **Help and manuals:** `medley/lispusers/` contains `DINFO` and `HELPSYS` in
  extensionless, `.LCOM`, and `.TEDIT` forms. `medley/docs/dinfo/` contains 33
  `.TEDIT` files, `IRM.DINFOGRAPH`, `IRM.HASHFILE`, a README, and `.skip`. The
  pinned
  [DInfo README](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/dinfo/README.md)
  explains how to load those two packages and point them at the chapter
  directory. That is upstream guidance, not evidence that on-line Help is
  preconfigured in the museum launcher or in a delivered sysout; see
  [online help](online-help.md) for the offline index study.
- **Fonts:** Under `medley/fonts/`, this archive contains only
  `medleydisplayfonts/`. The pinned Medley source repository also contains
  [Interpress](https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57/fonts/medleyinterpressfonts)
  and
  [PostScript](https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57/fonts/medleypostscriptfonts)
  font directories, neither of which appears in the shipped `.tgz`. The
  [display-font format analysis](display-fonts.md) inspects each packaged font's
  container and charset dispatch without extracting glyph assets. File counts
  are not counts of available font families, glyphs, or font instances in
  memory.

Two well-known historical systems sit outside this archive:

- **LOOPS:** A standalone
  [LOOPS repository](https://github.com/Interlisp/loops/tree/8508dd0d9af4b237c4f18c05d6655fefc621dfa3)
  exists upstream, but this archive has no bundled LOOPS subtree. The archive's
  migration files `IL-LOOPS` and `H-LOOPS.HKB` do not establish a bundled LOOPS
  installation.
- **Xerox LFG Workbench:** The separately preserved
  [Xerox LFG Workbench image and license](../lisp-machine-preservation-web.md#the-grammar-writers-workbench-system-image)
  are not part of this release.

These are observations of archive contents, not tests of compatibility with
external software.

## Reproduce the inventory

Use the [pinned fetch helper](../../containers/medley/fetch.py) to verify the
archive digest and extract the release under ignored
`build/research/medley-dist/`. Pass `--archive /path/to/local-copy.tgz` to
import an already downloaded tarball instead of fetching from GitHub. The helper
prints the top-level directory **containing** `medley/`, `maiko/`, and
`notecards/`; pass that enclosing directory (not its `medley/` child) to the
[catalog script](../../scripts/catalog-medley.py). From the repository root:

```sh
release=$(python3 containers/medley/fetch.py) || exit
python3 scripts/catalog-medley.py "$release" > build/research/medley-release-inventory.json
sha256sum build/research/medley-release-inventory.json
TMPDIR="$PWD/build/research" PYTHONDONTWRITEBYTECODE=1 MEDLEY_CATALOG_RELEASE="$release" \
  python3 -m unittest discover -s tests -p test_medley_catalog.py
```

**Verified result:** With Python 3.14.8 on Linux, schema version 1 produced the
report SHA-256
`87ef168ef1e1e7613455b7146cca08d8834a7eecc10170bea4050b15373a4ddd`. As an
independent cross-check, reading the `.tgz` directly with Python's `tarfile`
module matched the extracted inventory's regular-file paths, sizes, SHA-256
hashes, and symlink paths and targets.

**How the scanner stays inert and deterministic:** `scripts/catalog-medley.py`
opens files only to compute sizes and SHA-256 digests. It does not load any
`.sysout` as a Lisp system, does not parse or evaluate Lisp or document
contents, and does not launch Maiko or access the network. Its JSON output uses
sorted relative paths and omits absolute scan roots, file timestamps, and
permissions. It records symlink targets as stored without following them, and
does not count directory entries themselves. Run it on a quiescent directory tree:
the script detects mid-scan entry changes, but it is not an atomic filesystem
snapshot or an archive extractor. The unit tests exercise the offline classifier
and error paths on synthetic trees; setting `MEDLEY_CATALOG_RELEASE` also checks
the pinned release's report digest.

## What this inventory does and does not establish

- **What it establishes:** The exact regular-file tree, byte sizes, SHA-256
  digests, symlink targets, and conservative path/suffix breakdown of the pinned
  full Linux x86-64 release archive, verified both on disk and against the raw
  `.tgz`.
- **What it does not establish:** Whether any individual file parses cleanly or
  loads in Medley; which programs are preloaded into `lisp.sysout`,
  `full.sysout`, or `apps.sysout` or initialized at startup (see the
  [software guide](software.md)); whether source candidates match compiled
  `.lcom`/`.dfasl` binaries; how many font families or glyphs are available in a
  live session; or whether external packages such as LOOPS or LFG work with this
  release.
- **Open questions:** Whether readable source files exist outside the inspected
  pins for `MSX.LCOM` and `DIR-TREE.LCOM` (the
  [fallback module index](module-index.md#source-exceptions) already locates
  pinned gzipped Lisp source `lispusers/migration/IL-SIM.gz` for `IL-SIM.LCOM`,
  without establishing compiler-input equivalence); how closely shipped
  `.lcom`/`.dfasl` binaries correspond to their source siblings; which bundled
  applications work end-to-end when exercised interactively; and what
  redistribution rights govern bundled NoteCards files, bitmap fonts, and
  third-party examples or documents.

## Availability and rights

Upstream publishes this archive publicly, but a single tarball does not mean
every file inside shares the same license:

- The pinned
  [Medley license](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/LICENSE)
  and
  [Maiko license](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/LICENSE)
  state MIT terms for their respective covered materials; see also the
  [Maiko notice](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/NOTICE).
- The pinned NoteCards checkout has no top-level license file.
- This inventory establishes no separate rights basis for republishing the
  bundled NoteCards material, individual bitmap font assets, or third-party
  document and example contents. The separately preserved LFG image carries its
  own license.

Accordingly, this repository tracks only paths, sizes, hashes, and original
observations. The downloaded archive, extracted files, and generated local JSON
catalog stay in ignored `build/research/`. No upstream sources, images, glyphs,
help text, documents, or example notefiles are republished here.

Last verified: 2026-12-13.
