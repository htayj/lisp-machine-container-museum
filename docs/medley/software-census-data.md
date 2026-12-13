---
type: Release Inventory
title: Pinned Medley software census data
description: Generated area rollup and reconciliation of compiled modules, loadup records, and selected literal source declarations.
tags: [medley, interlisp, inventory, reproducibility]
timestamp: 2026-12-13T00:44:00-05:00
---

# Pinned Medley software census data

All **786 regular `.LCOM`/`.DFASL` paths** in `medley-261130-635f9f8f_260319-9259716e` are
assigned exactly one primary area. This is artifact ownership, not an application count
or a dependency graph. The three build dribbles and selected source declarations
are counted independently; neither establishes startup activation, load success,
UI substrate, or use. See [software profiles](software.md) for runtime evidence.

## Area rollup

Dribble columns count occurrences uniquely attributed to the area, not unique modules
or cumulative sysout contents. A name-only match is a candidate even when only one
module with that name remains. `Fallback` counts artifacts grouped only by directory.

| ID | Area | Module paths | Fallback | `lisp` log | `full` log | `apps` log | Source targets |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | Exec and dialect profiles | 6 | 0 | 10 | 0 | 0 | 5 |
| M02 | Desktop and window menus | 14 | 0 | 18 | 8 | 0 | 14 |
| M03 | SEdit | 22 | 0 | 17 | 0 | 0 | 2 |
| M04 | TEdit | 30 | 0 | 0 | 26 | 0 | 5 |
| M05 | DEdit | 2 | 0 | 0 | 0 | 0 | 0 |
| M06 | HelpSys and DInfo | 2 | 0 | 0 | 4 | 0 | 2 |
| M07 | Inspector and Describe | 5 | 0 | 7 | 0 | 0 | 3 |
| M08 | FileBrowser | 2 | 0 | 0 | 3 | 0 | 2 |
| M09 | Grapher | 2 | 0 | 0 | 2 | 0 | 2 |
| M10 | MasterScope | 5 | 0 | 0 | 7 | 0 | 3 |
| M11 | File Package and file utilities | 8 | 0 | 6 | 7 | 0 | 6 |
| M12 | Rooms | 24 | 0 | 0 | 0 | 15 | 15 |
| M13 | NoteCards | 69 | 0 | 0 | 0 | 26 | 20 |
| M14 | CLOS and class browser | 40 | 0 | 0 | 0 | 41 | 39 |
| M15 | BUTTONS | 1 | 0 | 0 | 0 | 1 | 1 |
| M16 | PSW and processes | 2 | 0 | 3 | 0 | 0 | 1 |
| M17 | Debugger and backtrace | 4 | 0 | 8 | 0 | 0 | 4 |
| M18 | Trace, Break, Advise and Stepper | 3 | 0 | 6 | 0 | 0 | 3 |
| M19 | Spy and Breakdown | 2 | 0 | 2 | 2 | 0 | 2 |
| M20 | DWIM, CLISP, history and undo | 9 | 0 | 17 | 0 | 0 | 8 |
| M21 | Session lifecycle and memory management | 3 | 0 | 4 | 0 | 0 | 2 |
| M22 | Bitmap editor, Paint and Snap | 2 | 0 | 2 | 2 | 0 | 2 |
| M23 | Sketch | 8 | 0 | 0 | 0 | 0 | 0 |
| M24 | Chat and terminal clients | 12 | 0 | 0 | 8 | 0 | 3 |
| M25 | Lafite | 19 | 0 | 0 | 0 | 0 | 0 |
| M26 | Hardcopy and printing | 7 | 0 | 4 | 7 | 0 | 5 |
| M27 | Sysout, loadup and greetings | 10 | 0 | 2 | 0 | 2 | 2 |
| M28 | Host file interfaces | 9 | 0 | 15 | 2 | 0 | 9 |
| M29 | Display fonts | 7 | 0 | 7 | 0 | 0 | 2 |
| M30 | Maiko VM and URaid | 6 | 0 | 6 | 0 | 0 | 1 |
| M31 | External LOOPS | 0 | 0 | 0 | 0 | 0 | 0 |
| M32 | Grammar Writer's Workbench | 0 | 0 | 0 | 0 | 0 | 0 |
| M33 | Physical D-machines and period releases | 0 | 0 | 0 | 0 | 0 | 0 |
| M34 | Lisp runtime and language substrate | 142 | 142 | 195 | 0 | 0 | 69 |
| M35 | Compiler, FASL and code generation | 30 | 0 | 38 | 0 | 0 | 13 |
| M36 | Display, graphics and character support | 15 | 0 | 16 | 0 | 1 | 7 |
| M37 | Network protocols and remote device substrate | 18 | 0 | 26 | 0 | 0 | 13 |
| M38 | General bundled libraries | 19 | 19 | 4 | 4 | 0 | 3 |
| M39 | LispUsers contributions | 204 | 204 | 0 | 0 | 1 | 1 |
| M40 | Internal and documentation tooling | 23 | 23 | 0 | 0 | 0 | 0 |

## Input reconciliation

A path record is stronger evidence than a load notice, but neither is a live
function probe. `bootloaded`, `already loaded`, and CLOS notices are named
records, retained separately from exact compiled paths. An extensionless file
record can document a source load without claiming the compiled sibling was used.

| Stage | Compiled paths | Noncompiled paths | Loading | Already loaded | Bootloaded | CLOS notices |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `lisp` | 179 | 0 | 147 | 13 | 76 | 0 |
| `full` | 55 | 0 | 22 | 5 | 0 | 0 |
| `apps` | 48 | 1 | 0 | 0 | 0 | 38 |

| Input | Bytes | SHA-256 | Records | One area | Multiple areas | No area |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| `medley/loadups/lisp.dribble` | 29107 | `53ed6024c0b320c72c31da008ef34eabb50014ad88ee151e1365100907e74e4f` | 415 | 413 | 2 | 0 |
| `medley/loadups/full.dribble` | 8299 | `bc6d602eb730a0ede66c202e6b211c9af4306c11233f9b35ff661a34f14faea4` | 82 | 82 | 0 | 0 |
| `medley/loadups/apps.dribble` | 12255 | `076605a778ad520077a17ad9a32e64c741229cc616ba8935f2ab8b7b54c76139` | 87 | 87 | 0 | 0 |
| `internal/loadups/LOADUP-LISP` | 8169 | `7ca25dea46b61e05f08f06a3bed62449e9e8eedd2f16a6258b0745adafe643a4` | 161 | 159 | 2 | 0 |
| `internal/loadups/LOADUP-FULL` | 6112 | `dfad3297ac38aa0caec21cd97772b2d37c29104dbfe927d218a3af551d38e51c` | 27 | 27 | 0 | 0 |
| `internal/loadups/LOADUP-APPS` | 3445 | `bc8ecb7949520b7936aa24f60018544541ef0f590259ba37982a9408e36d5590` | 3 | 3 | 0 | 0 |
| `internal/loadups/LOADUP-CLOS` | 656 | `1a508e864c29714798aa69bbeccfe6a3d258f4a3c0abe872273412e1ad7ffcc3` | 1 | 1 | 0 | 0 |
| `clos/defsys.lisp` | 29577 | `71e6d2f5c4d9a617c8220fdfe4ad92934679e05b3e830b6cf2fc0883bf416957` | 38 | 38 | 0 | 0 |
| `rooms/ROOMS` | 2541 | `9a73c134cf78aa0a9c50e92c249c70b986e0c9c54a73f6b9e9523bebf9cf4e18` | 14 | 14 | 0 | 0 |
| `greetfiles/MEDLEYDIR-INIT` | 3457 | `b06a06e831d621f5fe7d2bc38e53aee5db92d76919598cf1873b59abbc6b171a` | 1 | 1 | 0 | 0 |
| `greetfiles/APPS-INIT` | 23893 | `259338010ba687ee56547f8415064666ef224d2c518d3f762237ce366dde9649` | 1 | 1 | 0 | 0 |
| `notecards/system/NOTECARDS` | 26980 | `4905ec6f37267fe1714b9007991a8c8ab889b7689e3e69ba12c5327e1b6f14da` | 10 | 10 | 0 | 0 |
| `notecards/system/NCCONFIG` | 12014 | `dbd8e41e1ca495a0fedda06a066c31df820dce6f4db8a1079c054763708390d5` | 15 | 15 | 0 | 0 |

Entries with multiple or no area remain in the JSON with their line number,
selector kind, and candidate paths. The `lisp` name notices for `MACROS` and `DLAP`
have both base Lisp and CLOS candidates; the separate literal file records identify
their paths. A file record joins on its release-relative path when possible. Build-host path
prefixes are dropped. Auxiliary `exports`, `fuller`, and `whereis` dribbles, font batch
messages, non-module log text, and declarations outside the listed source selectors
are not part of this census. Literal declarations include `LOADUP` lists, selected
`DOFILESLOAD` roots and `FILESLOAD` lists, CLOS `DEFSYSTEM` members, Rooms loader
references, and NoteCards core-list references. Dynamic loader forms, transitive dependency
closure and the live registries are not inferred. See the generator for exact selectors.

## Regenerate or inspect

The [release inventory](release-inventory.md) is verified by its schema-1 JSON
digest `87ef168ef1e1e7613455b7146cca08d8834a7eecc10170bea4050b15373a4ddd`. Source selectors read exact Medley Git
objects at `635f9f8fa16766529d24b1d09987369b2bdfcc57`, not checkout edits. NoteCards source comes
from the verified bundled tree (`3596e769bc9f8682f865d2bdec99fbd1cb5438b3`).

With an already extracted pinned release (`release`) and a local Medley Git
repository containing the pin (`source`), run from the repository root:

```sh
python3 scripts/medley-software-census.py "$release" --source "$source" --check
python3 scripts/medley-software-census.py "$release" --source "$source" --format json
MEDLEY_CENSUS_RELEASE="$release" MEDLEY_CENSUS_SOURCE="$source" \
  python3 -m unittest discover -s tests -p test_medley_software_census.py
```

`--format markdown` re-emits this page. The JSON is a metadata-only audit trail;
keep full generated reports local. The generator is offline and never boots a guest.
