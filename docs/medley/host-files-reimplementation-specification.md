---
type: Reimplementation Specification
title: Medley host-file name and version mapping
description: A release-bounded contract and executable Maiko oracle for UNIX and DSK name recognition, version selection, and local file round trips.
tags: [medley, interlisp, maiko, file-system, reimplementation]
timestamp: 2026-12-13T04:46:16Z
---

# Medley host-file name and version mapping

## Status and reconstruction claim

Medley's `{UNIX}` and `{DSK}` devices can address the same POSIX directory, but they do not name files the same way. `{UNIX}` does not select numbered versions: `;12` is filename text, as is a canonical `.~12~` suffix. `{DSK}` interprets an Interlisp `;12` and recognizes a POSIX `.~12~` version. On DSK, the name returned to Lisp is not always the host name that will be opened. A bare host file can be *recognized* with a version before a corresponding numbered host filename exists. Creating a new version can then preserve the bare file's old bytes under a numbered hard link and reassign the bare name to a newer inode.

The target is Linux x86-64 release [`medley-261130-635f9f8f_260319-9259716e`][release], with [Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57`][medley] and [Maiko `9259716e9a797fefcdb59b6418b00f434c48dc40`][maiko]. The compatibility boundary is host-name representation, selected recognition modes, and regular-file open and mutation behavior, corroborated by executing original Maiko routines. Runs of the shipped guest corroborate the five recognition modes on the selected fixture families and distinguish binary byte I/O from text character I/O at the page boundary. They do not establish complete guest pathname grammar or general stream-codec compatibility.

## Normative language and compatibility levels

“MUST” identifies an observable requirement in the declared profile, not a requirement on how to structure a reimplementation. Source evidence governs unexercised source-profile branches; the executable oracle closes only the branches actually exercised. Keep source, release artifacts, runtime, and historical documentation distinct.

| Level | Required behavior | Evidence and exclusions |
| --- | --- | --- |
| `N1`: name representation and recognition | C-boundary directory, quote, period and version conversion; reported name versus selected host path; DSK version ordering and UNIX literal lookup | `M-CODEC`, `M-RECOG`; `O-C` for the listed fixtures |
| `N2`: open/close and local byte round trip | `N1` plus `INPUT`/`OUTPUT` open of the selected regular-file path and zero-date close; preservation of earlier version bytes and final inode/link effects when creating or overwriting with no competing writers and fresh version-family data at each lookup | `M-OPEN`, `M-REPAIR`, selected `O-C`. The C adapter does not exercise `BOTH` or `APPEND`; see the separate shipped guest append observation. |
| Guest integration, not a conformance level | Device registration, defaulting, result wrapping, second lookup at open, stream state | `L-SRC`, bounded `O-GUEST`; no claim of complete guest pathname grammar, drop-in Lisp source/API compatibility, binary ABI, or exact stream semantics |

The normative input domain is short thin ASCII names on a single case-sensitive, hard-link-capable local filesystem, with quiescent fixtures and no symlinks. Use ordinary regular files, unique ASCII case-folded directory components, at most one unnumbered entry per folded basename, unique positive version numbers within a family, and byte counts comfortably below the pinned buffers (conformance fixtures use fewer than 200 bytes for the entire expanded path, fewer than 64 bytes per component, and versions 1–999). The quote/period cases below extend that domain only where meaningful for this profile. DOS/Windows, IFS, remote hosts, wildcard enumeration, delete/rename, special files, aliases across file families, duplicate case-folded entries at the same version, and hostile or malformed strings are outside the reconstruction claim. This is infrastructure, not an interactive application; the inspected dispatch has no key, pointer, menu, Help, or CLIM binding surface (`L-SRC`, `M-DISPATCH`).

## Evidence ledger

| Code | Witness | Establishes, and does not establish |
| --- | --- | --- |
| `L-SRC` | Pinned Medley [`DSK`][lds], [`UFS`][lufs] (`\UFSOpenFile`, `\UFS.RECOGNIZE.FILE`, `\UFS.REMOVE.HOST.FIELD`, `\UFS.FULLNAME`, `\UFSCloseFile`, device/default macros); [`UFSCALLC`][lc], [`FILEIO`][lfileio] (`\GETFILENAME`, `\OPENFILE`) | Readable Lisp dispatch, wrappers and stream records; not the loaded bodies in `full.sysout` |
| `M-DISPATCH` | Maiko [`subr.c`, 124–138][md1], [500–504][md2]; [`locfile.h`, 15–28][mcodes] | Connects guest calls to the C entry points and their recognition/access operands |
| `M-CODEC` | Maiko [`ufs.c`, 449–1196][mcodec]; [`dsk.c`, 2334–2449][msplit] | Actual ordering of translation, quote handling, suffix splitting and joining |
| `M-RECOG` | Maiko [`ufs.c`, 159–224][muget]; [`dsk.c`, 807–1075][mdget], [2469–2709][mtrue], [2956–3224][marray], [3459–4477][mselect] | Current recognition, family discovery and raw path selection |
| `M-OPEN` | Maiko [`dsk.c`, 220–523][mopen], [691–779][mclose], [2727–2811][mmkdir]; [`timeout.h`, 26–30 and 62–71][mtimeout] | POSIX file open, close, directory creation and operation order; no guest PMAP/stream flush proof |
| `M-REPAIR` | Maiko [`dsk.c`, 3248–3530][mrepair] | Hard-link inspection and maintenance; no atomic transaction or race guarantees |
| `O-C` | [Executable oracle](../../tests/test_medley_host_files.py) | Direct execution of unmodified upstream C file routines built from Git objects, with synthetic thin-string storage on disposable POSIX fixtures. Not the shipped `ldex`, VM dispatch, or a booted sysout |
| `A-REL` | Local public release archive, executable and `full.sysout` identities below | Artifact identity, not a static inspection of the loaded guest bodies |
| `O-GUEST` | Museum harness session `host-io-oracle`, generation `000001-ca0d11eec822` | Release `ldex` and `full.sysout` running together: selected lookup, open, version mutation, byte I/O, append, and a case-setting discrepancy |
| `O-GUEST-2` | Museum harness session `t29-host-files-probes`, generation `000001-2f97aa238b08` | Recognition and open fixtures, direct case-switch assignment, and text/binary page-boundary I/O in the same shipped pair |
| `H-SUN` | [Medley for the Sun User's Guide][manual], chapter 5, especially “Version Numbering” and “{UNIX} Naming Conventions” | Historical documentation of the dual naming model and hard-link convention. Not proof of every current recognition or failure branch; no paper is needed for this boundary |

## Architecture and state

```text
Lisp file-device client → DSK or UNIX FDEV → UFSCALLC / Maiko SUBR
                      → name conversion and recognition → POSIX names and inodes
```

- **Guest spelling**: a `{DSK}` or `{UNIX}` selector, directory/default information, and leaf spelling. Lisp removes the host for recognition, repacks the remaining fields, and converts its string to its system string representation. The C recognition result is a host-free Lisp spelling. Lisp adds the device for public presentation; the saved stream name for C is separate. The readable wrapper has a `*DSK-UPPER-CASE-FILE-NAMES*` switch (default `NIL`); direct global assignment affects returned Lisp names in the shipped guest, but the tested XCL dynamic binding does not (see the runtime comparisons below; `L-SRC`, `O-GUEST`, `O-GUEST-2`).
- **Actual path (`A`) versus display candidate (`V`)**: these are two absolute POSIX spellings in DSK's selector. `A` is used for `stat` and `open`; `V` is converted to the returned Lisp name. `V` can name a file that does not exist; recognizing it MUST NOT create it. Do not replace this pair with a single normalized string (`M-RECOG`, `M-OPEN`).
- **Version family**: keyed by actual parent directory and ASCII case-folded leaf stem (including extension); values are the stored host spelling, positive numeric version or sentinel 0 for a bare entry, and host file identity. A bare entry is an ordinary POSIX file name, not a symlink or a separately stored version object. When checking association, Maiko first checks the bare entry's link count; if greater than one, it compares inode numbers with numbered members (same filesystem in this profile). Equal bytes alone do not establish association (`M-RECOG`, `M-REPAIR`).
- **Open state**: a selected native descriptor with metadata returned by `fstat`, and guest stream state that includes name, descriptor, length/position bookkeeping and EOL convention. Opening does not preserve the input spelling as canonical, and recognition does not reserve a path or version (`L-SRC`, `M-OPEN`).

Read source outside the selected domain before adding an extension. In particular, `get_version_array` keeps a process-local last result keyed by directory inode, lowercase stem and directory mtime seconds/nanoseconds. It scans directory entries, not a persistent catalog, and sorts versions descending by numeric value. It seeds the fallback spelling from the first matching `readdir` entry **before** sorting. Quiescence alone is not a freshness guarantee: pre-repair, native open, and post-repair may share a cache key if the filesystem reports equal directory mtimes across namespace mutations. The alias predictions below require a cache miss or a still-valid result at each scan, including across mutations inside one call. Equal-mtime stale-cache behavior is outside `N2`; the cache probes below demonstrate both stale lookup and stale post-open maintenance. Do not assign a stable tie-break independent of enumeration order for deliberately ambiguous directory contents. Lisp uses separate UFS and DSK monitors; source shows no interprocess lock on the host directory and no version reservation spanning calls (`L-SRC`, `M-RECOG`).

## Name representation contract (`N1`)

### Guest preparation and host encoding

1. For a simple host-qualified guest input, the Lisp device uses `UNPACKFILENAME.STRING` and repacks with `PACKFILENAME.STRING`, removes the host and removes a leading `<` on non-root C input. A wholly omitted directory uses the device default (`~>` for DSK and `.>` for UNIX); a relative directory without its own metacharacter also uses that default. For DSK, an empty parsed version drops out and a nonempty version must pass the Lisp `FIXP` check on `MKATOM` of the parsed value, or the Lisp code signals `XCL:INVALID-PATHNAME`. Treat the selected positive decimal domain as a restriction, not a complete description of that check (`L-SRC`).
2. At the C converter, `<` on its own becomes `/`. Otherwise supply the host-free spelling with no opening `<`. An ordinary first component starts at `/`. A leading `.>` or `..>` starts at the host working directory or its parent; a leading `~>` or `~user>` starts at the passwd home for the invoking user or named user, not a substitution of the `$HOME` environment variable. After a delimiter, whole `.` and `..` components skip or remove a component, respectively, without stepping above root. A quoted character is not acted upon as a delimiter or as a component-opening metacharacter. At the start of a component, an unquoted `..` followed by a non-delimiter is neither a parent step nor literal: the scanner skips its first period. For example, `Folder>..hidden.txt` encodes `/Folder/.hidden.txt`. A leading quoted period avoids the metacharacter branch (`M-CODEC`, `O-C`).
3. For DSK, before removing quotes, find the last `;` not immediately preceded by `'`. Split off that suffix: an empty or all-zero field produces no encoded version; otherwise remove leading zeros and append `.~n~` to the stem. This C helper itself does not verify that the suffix contains only digits; do not confuse the preceding Lisp check, or later host suffix parsing, with a check inside the encoder. On UNIX skip this version conversion altogether (`L-SRC`, `M-CODEC`).
4. An unquoted `>` becomes `/`; an apostrophe consumes itself and copies the next character literally. On the non-enumerating file path, strip the unquoted final stem period denoting an empty extension; for that check, first separate a recognized `.~n~` suffix, then rejoin it. The code tests a preceding apostrophe and a nearby paired apostrophe, not a general arbitrary-length escaping grammar. In particular, `foo.;3` on DSK maps to `foo.~3~`, whereas on UNIX it maps to the literal `foo.;3`: that period is not final. This cleanup runs on UNIX too: a host-style `foo.~0003~` is rejoined as `foo.~3~` even though UNIX performs no numbered-version selection. A lookup can therefore miss a host file whose actual suffix is zero-padded. This is a current source/oracle qualification to the historical UNIX naming description. Do not run the ordinary file conversion rules over enumeration patterns (`M-CODEC`, `O-C`, `H-SUN`).

### Host decoding and normalization

- `/` alone decodes to `<`. The root slash becomes `<`, other directory separators become `>`, and host `>`, `;` and `'` are quoted by prefixing `'`. The first `<` immediately after the host root slash is quoted. A directory result ends in unquoted `>` unless it is root. For a leaf with periods, the converter uses the original Lisp spelling as an in/out hint: scan its ordinal periods after the last unquoted `>` (the source's scan advances once past the start of that leaf when a separator is present); record ordinals immediately preceded by `'` and quote matching ordinals in the host leaf. Consequently decoding is **not** a unique host-path-to-Lisp function independent of the query (`M-CODEC`, `O-C`).
- For ordinary files, emit a final `.` when there is no unquoted period in the leaf stem. On DSK, peel a trailing `.~digits~`, normalize its digits, and insert that empty-extension marker *before* the version. Emit `;n`; if there is no recognized numbered suffix, emit `;1`. On UNIX, do not add any version or strip `.~n~`; the `;` of a literal host name is quoted in the result. Decoding `/Folder/foo.~003~` directly preserves `003`; encoding that spelling instead produces the unpadded host path. Thus, given only `Padded.txt.~003~`, UNIX `OLD` misses the original spelling while DSK `OLD` can return `Padded.txt;3` and reopen its bytes (`O-C`). A malformed suffix such as `.~12x~` is part of the name, not a numbered version. Exclude `%`, nonpositive numbered host suffixes and overflow cases from the family model: the helper has further special cases (`M-CODEC`, `H-SUN`).

| Device | C input or host leaf | Result at the opposite boundary |
| --- | --- | --- |
| DSK encode | `Folder>foo.;0003` | `/Folder/foo.~3~` |
| DSK decode | `/Folder/foo.~3~` | `<Folder>foo.;3` |
| DSK encode then decode | `Folder>foo.;0` | `/Folder/foo` then `<Folder>foo.;1` (codec, not lookup) |
| DSK quote round trip | `Folder>a';b'>c''d.txt;2` | `/Folder/a;b>c'd.txt.~2~` then `<Folder>a';b'>c''d.txt;2` |
| UNIX codec | `Folder>foo.;2` | `/Folder/foo.;2` then `<Folder>foo.';2` |
| UNIX decode with two hints | `/Folder/a.b.c` | `<Folder>a'.b.c` with hint `Folder>a'.b.c`; `<Folder>a.b.c` with hint `Folder>a.b.c` |

These examples give a normalized spelling, not a reversible serialization of every guest input. Identity round trips compare the selected file/inode and bytes; spelling round trips compare the expected canonical form, never the untouched user input (`M-CODEC`, `O-C`).

## Recognition state machine (`N1`)

**UNIX.** For `OLD` and `OLDEST`, check POSIX existence on the translated spelling, with case preserved and no case-folded retry. For `NEW`, `OLD/NEW` and `NON`, return the translated-and-decoded spelling without testing existence. None of these modes promises it can be opened. `;2` in an encoded UNIX leaf is text, not a selection operand (`M-RECOG`, `O-C`).

**DSK parent and family discovery.** Resolve each existing parent component in order: try exact spelling, then all lowercase, then all uppercase, then first ASCII case-insensitive directory match qualifying as a regular file or directory. The selected parent must be a directory. For an absent parent, `OLD`, `OLDEST`, `NON` fail; `NEW` and `OLD/NEW` return the converted proposed name, without a scan (`;1` is the decoder fallback). Ordinary recognition rejects a directory result; `NON` bypasses version selection, uses the requested bare stem in an existing resolved parent, allows a directory result, and disables version formatting. In the ordinary branch, build the family of entries with a matching folded stem; choose by numeric version rather than lexical filename, or modification time. `OLD` and `OLDEST` verify that the actual result exists and is a regular file rather than merely trusting the scan (`M-RECOG`).

For an existing parent and the supported regular-file domain, use this table. A numbered result uses the stored numbered path as both `A` and `V`, unless the table says otherwise. `bare as n` means `A=bare` and `V=bare.~n~`. “Propose n” returns matching `A=V=stem.~n~`, except for the empty-family/version-1 rule. `max` and `min` are extrema of positive numbered entries, not the bare sentinel (`M-RECOG`, `O-C`).

| Family before recognition | `OLD` without number | `OLDEST` without number | `NEW` without number | `OLD/NEW` without number |
| --- | --- | --- | --- | --- |
| Empty | fail | fail | bare as 1 (use request spelling) | bare as 1 |
| Only bare | bare as 1 | bare as 1 | propose 2 with bare spelling | bare as 1 |
| Numbered, no bare | `max` | `min` | propose `max+1` with `max` spelling | `max` |
| Numbered plus bare associated with a numbered member, whether or not it is `max` | `max` | `min` | propose `max+1` with `max` spelling | `max` |
| Numbered plus unassociated bare | bare as `max+1` | `min` | propose `max+2` with bare spelling | bare as `max+1` |

With an **explicit positive version**, all four modes select an existing matching numbered member. Also treat `1` on a bare-only family and `max+1` on an unassociated-bare family as existing virtual versions, including under `OLDEST`. For the only-bare case with explicit `1`, the display stem uses the *request's* case, though `A` retains host case. With an empty family and explicit `1`, `NEW` and `OLD/NEW` use the bare path with request spelling and return `;1`. Otherwise, when the explicit version is absent, `OLD` and `OLDEST` fail whereas `NEW` and `OLD/NEW` propose that exact number, not a sequential substitute. For this proposal choose the request spelling in empty/bare-only families, the highest numbered stem in an associated-bare family, and the first scanned matching stem in a numbered-only or unassociated-bare family. `NEW` does **not** guarantee nonexistence or protect an explicit existing version (`M-RECOG`, `O-C`).

## Open, close and byte round trip (`N2`)

Lisp's `\UFSOpenFile` recognizes first, keeps the case-correct host-qualified result for C, and supplies that name and a recognition/access pair to `COM_openfile`. With default recognition the open-mode selection is `INPUT → OLD`, `OUTPUT → NEW`, `BOTH` or `APPEND → OLD/NEW`; the internal recognition helper separately defaults unrecognized selectors to `OLD/NEW`. The C call then resolves again on DSK to obtain the actual host path. A reimplementation MUST preserve the separation of those two calls; treating the first result as a raw POSIX pathname would break bare/virtual versions (`L-SRC`, `M-DISPATCH`, `M-OPEN`).

| C recognition mode | Input | Output | Both | Append |
| --- | --- | --- | --- | --- |
| `OLD` or `OLDEST` | read-only | read/write, truncate | read/write | read/write |
| `NEW` | refuse | read/write, create, truncate | read/write, create | read/write, create |
| `OLD/NEW` | read-only, no create | read/write, create, truncate | read/write, create | read/write, create |
| `NON` | refuse | refuse | refuse | refuse |

`APPEND` here is not POSIX `O_APPEND`; the Lisp `\OPENFILE` instead initializes the guest current page and offset from the stream end for `APPEND`, and zero for the other modes (`L-SRC`, `O-GUEST`). `NEW`/`OLD/NEW` write-capable opens first ensure the parent path exists (`mkdir` requests `0777`, subject to umask), even in the UNIX branch; UNIX subsequently uses the literal encoded path, so a case mismatch corrected during the parent check need not be corrected on the actual UNIX `open`. DSK re-resolves the parent and family for the actual path, rejects an existing non-regular target, and tolerates an absent target only in a creation-capable branch. `open` requests mode `0666`, subject to umask (`M-OPEN`).

### DSK creation and repair ordering

1. Select `A` *before* repair. For `NEW`/`OLD/NEW` with write capability, if `A` is missing, run version maintenance with **force** first. Use the same maintenance transitions as in step 3, plus the force-only rule to link a lone bare file to version 1. In particular, pre-repair can install an absent bare name for the existing highest version, move a stale bare link from a lower version to the highest, or preserve an unassociated bare file under `max+1`. These mutations are visible even if the subsequent native `open` fails. Do not allocate a second version by re-running implicit selection after pre-repair (`M-OPEN`, `M-REPAIR`, `O-C`).
2. Open `A` using the flags above. If this is the first file and `A` is bare, the only physical name created is initially bare even though the result is `;1`. If an explicit existing version is opened for output, `O_TRUNC` affects that inode, including any other hard-linked name (`M-OPEN`, `O-C`).
3. After successful open, all DSK creation-capable branches run maintenance **without force**, even when `A` existed. An empty family or lone bare file needs no link. If there are numbered files and no bare file, create a bare hard link to the highest version using its stem spelling. If a bare name is associated with that highest entry, leave it. If associated with a lower numbered member, unlink only the bare name and recreate it with the highest version's stem and inode. If unassociated, create a hard link under `max+1`, using the bare stem. A read open does not repair. After maintenance, fetch descriptor metadata and return the descriptor on success (`M-OPEN`, `M-REPAIR`, `O-C`).
4. The alias can be visible in the host before client writes or closes the descriptor. For the selected zero-date C close, close the descriptor and report success/failure; no deferred version publication happens here. Lisp `\UFSCloseFile` separately clears its map, attempts truncate for a dirtyable stream, and clears the stored file id and date on successful C close. The C-oracle payload checks deliberately use native byte `read`/`write` on the returned descriptor. The guest probes exercise `BIN`/`BOUT`, `READ-CHAR`/`WRITE-CHAR`, and append across the 512-byte page boundary in the selected default EOL setup. They do not establish other EOL conventions, character encodings, or nonzero-date close (`L-SRC`, `M-OPEN`, `O-C`, `O-GUEST`, `O-GUEST-2`).

### Failure, abort, and recovery

C recognition failure is `NIL` and does not supply a valid returned-name length. Some branches update a separate errno cell from POSIX or length checks; not all failures set it, and a successful case-insensitive probe can follow one or more failed `stat` calls. Neither `errno` alone nor a successful recognition proves openability. The Lisp mapping `\UFSError` signals for selected numeric codes, not every failed lookup (`L-SRC`, `M-CODEC`, `M-OPEN`, `M-RECOG`).

Creating directories, linking, opening/truncating, and relinking are separate observable actions, not atomic or rolled back. A failed open can leave completed parent creation or pre-repair links. After successful open, failed maintenance or `fstat` attempts to close the descriptor and returns failure without undoing creation/truncation; failure between unlink and link can leave no bare alias. The pre-repair failure branch attempts to close a descriptor variable before assignment; exact behavior of that source defect, failure errno after cleanup and any unspecified descriptor effects are **not** in the conformance domain. Do not reproduce an uninitialized-descriptor close in a safe implementation or advertise the resulting corrected failure route as historically exact. In the observed Linux adapter faults after a successful native open, cleanup closed the descriptor and the returned errno cell was zero: `TIMEOUT(close(fd))` clears `errno` before the successful close, and `COM_openfile` copies that value. This observation does not generalize to unsuccessful closes or to guest condition handling. On retry rescan/revalidate rather than rolling back unknown host changes. No concurrency or crash-durability guarantee is inferred (`M-OPEN`, `M-REPAIR`; retry guidance is reconstruction policy).

## Conformance and comparison procedure

| ID | Level | Fixture and action | Required result |
| --- | --- | --- | --- |
| `HF-CODEC` | N1 | Run both directions with the table spellings, padding/zero/quote cases and the two dot hints | Compare the exact host bytes and returned Lisp spelling independently |
| `HF-UNIX` | N1/N2 | Make `Camel.txt.~3~`; look it up in both cases, recognize a missing file, open and read the literal version-looking name, then write to `Camel.txt` | Correct case only; no version creation, numeric selection or aliasing; exact input payload including NUL and CR/LF |
| `HF-EXT` | N1/N2 | Create `Camel.txt.~2~` and `.~10~`, then inject independent bare `Camel.txt` bytes | Numeric oldest/newest, virtual 11 and proposed 12; explicit oldest 11 recognized; reading 11 creates no link; creating 12 preserves external bytes at physical `.~11~` and bare shares `.~12~`'s inode |
| `HF-ROUND` | N2 | Recognize missing `Fresh`, write `;1`, save its inode, then write `;2` and save its separate inode. Explicitly `NEW`/output on `;1` with a third payload | First output is bare only; pre-repair preserves that inode and old bytes at `.~1~`; overwrite changes only its bytes to `rewrite old` plus LF, with link count 1. `.~2~` and bare keep `new` plus LF and share the second inode, with link count 2. |
| `HF-STALE` | N1/N2 | Make `Test` a hard link to `Test.~2~` with separate `Test.~4~`; read newest and run `NON`, then write `;5` | Old selection is 4, `NON` is unversioned, read does not repair, creation leaves bare attached to 5 and old version 2 intact |
| `HF-PRE-FAIL` | N2 | With versions 2 and 4 and either no bare name or bare linked to 2, request `;5` for `NEW`/output; substitute `EACCES` at the native `open` call | Return `NIL`, no `.~5~`, but bare now aliases 4 and version 2's content remains intact. This distinguishes pre-open repair from a repair performed only after successful open. |
| `HF-POST-FAIL` | N2 diagnostic | With bare linked to version 2 and a separate version 4, open explicit 2 for `NEW`/output. Refuse the post-open replacement link, or exit the adapter at that same link boundary. Separately, inject final `fstat` failure when creating version 2 under a new nested directory | In both relink variants version 2 is truncated, bare is absent, and version 4 is intact. The returned link failure closes the descriptor and gives `NIL` with errno cell zero; the interruption has no in-process return. In the metadata case, `NIL` and zero errno follow descriptor close, but the nested directories and empty bare/numbered hard-link pair survive. |
| `HF-MATRIX` | N1 | Empty, bare-only, numbered-only, associated bare on a lower version, and unassociated-bare fixtures; implicit, present/virtual and absent explicit versions, plus missing parent | Compare exact spellings or `NIL` for `OLD`, `OLDEST`, `NEW`, `OLD/NEW`, and `NON`. Recognition must not change the alias or materialize the virtual version. |
| `HF-CACHE-CALLS` | N1 diagnostic, not a stale-cache compatibility requirement | In one adapter process, recognize version 2, create `.~4~`, then use `utimensat` to advance directory mtime by 10 ns within the same second or restore it exactly before recognizing again | Advancing yields `;4`; restoring yields stale `;2`. A fresh process sees `;4` in either fixture. |
| `HF-CACHE-OPEN` | N2 diagnostic, outside the fresh-cache domain | Create `Frozen.~2~` and `Frozen.~4~` without bare; make the adapter return a fixed `st_mtim` for the fixture directory while opening explicit `;5` for `NEW`/output | Pre-repair installs bare linked to 4; native open creates empty `.~5~`. Post-repair reuses the old array and tries the link to 4 again instead of moving the alias to 5. The open returns `NIL`: version 5 exists and is found by a fresh recognition, but bare remains linked to 4. |

Run from the museum repository with a local Git repository containing the Maiko object (no checkout at that revision required), a C compiler, and glibc 2.38+ or development `libbsd` (`MAIKO_ORACLE_LIBBSD=1`):

```sh
MAIKO_SOURCE=/path/to/local/maiko CC=cc python3 tests/test_medley_host_files.py -v
```

The test exports pinned Git objects to ignored per-run storage; it builds the original `dsk.c` and `ufs.c` using `-std=gnu11 -O0 -DRELEASE=351`, and links only reachable functions with section garbage collection. Its original adapter supplies a thin-string heap, cells, and a subprocess timeout rather than booting the emulator. Each invocation sets `LC_ALL=C` and gets a controlled working directory. The filesystem persists within each fixture. Normally the adapter exits between operations; `HF-CACHE-CALLS` deliberately does two lookups in the same process, and `HF-CACHE-OPEN` uses a linker wrapper around `stat` for the fixture directory only. Compare exact strings, byte payloads and `samefile` (device/inode equality), not absolute fixture paths or descriptor numbers. Test cleanup removes the synthetic files and isolated build. The original six test groups passed with GCC 15.3.0, glibc 2.44 and Python 3.14.8 on Linux x86-64. An independent rerun with GCC 15.3.0 passed the expanded eleven-group suite. The real-mtime case in `HF-CACHE-CALLS` requires a nanosecond-capable fixture filesystem. No release files were written by the oracle (`O-C`). To test another implementation, substitute the target's codec, recognition, open and close at the corresponding interfaces, run both on freshly made equivalent fixtures, and compare each call and its host mutation before proceeding to the next one.

### Shipped guest run (`O-GUEST`)

The museum harness booted the shipped pair with the release tree read-only, private session state writable at `/state`, and private temporary storage, using Bubblewrap 0.12.0 (isolated user, PID, IPC, network, and UTS) and Xvfb 21.1.24 (MIT-SHM disabled and verified absent). In session `host-io-oracle`, generation `000001-ca0d11eec822`, create `HF` in that private state and place `Camel.txt.~2~` = ASCII `two`, `Camel.txt.~10~` = `ten`, and an independent `Camel.txt` = `external` (no newline). Select the XCL Exec at window-relative `(120,305)` in the `1222×822` Medley window. Type each form or its equivalent and press Return; inspect the POSIX fixture between operations.

| Ordered intent in captured run | Action and observed result |
| --- | --- |
| 3–9 | `(IL:INFILEP "{DSK}<state>hf>camel.txt")` returned the pathname atom with spelling `{DSK}<state>HF>Camel.txt;11`; UNIX `INFILEP` of `{UNIX}<state>HF>Camel.txt.~10~` returned the literal suffix. `IL:OPENSTREAM` on DSK `;11` with `'IL:INPUT 'IL:OLD`, eight `IL:BIN` calls, then `IL:CLOSEF` returned `external`; no `.~11~` existed yet. |
| 11–13 | `OPENSTREAM` explicit DSK `;12`, `'IL:OUTPUT 'IL:NEW`, then a client `MAPC` form with an unevaluatable lambda inside `UNWIND-PROTECT` errored before writing. Its cleanup called `CLOSEF`. Host `.~11~` now had the original bare inode and bytes; a distinct empty `.~12~` already shared the bare name's new inode. This is a client error **after open**, not an injected device failure. |
| 15–21 | Retry the same explicit output with `(DOLIST (B '(0 13 10 255 88)) (IL:BOUT S B))` inside the cleanup that closes `S`. Host `.~12~` and bare then contained `00 0d 0a ff 58` on that same inode; reopen `;12` for `'IL:INPUT 'IL:OLD`, read five `BIN`s and close: `(0 13 10 255 88)`. |
| 23–41 | An XCL `LET` experiment and then `PROGV` around `INFILEP` did not uppercase. `OPENSTREAM` explicit DSK `;12` with `'IL:APPEND 'IL:OLD/NEW`, `BOUT` of 89, and close yielded host bytes `00 0d 0a ff 58 59` (SHA-256 `d9e4e9e703e473adef566500e67b65f241567baae3e37ab3d9575d017e4e65c7`). Direct `IL::|\\GETFILENAME|` with `'IL:OLD`, then repeated under `PROGV` binding `IL:*DSK-UPPER-CASE-FILE-NAMES*` to `T`, still returned the mixed-case pathname atom, even though `SYMBOL-VALUE` in the same bound form returned `T`. |

Here `IL::|\\GETFILENAME|` uses two backslashes in the XCL input to quote the one in the symbol name. For the case-setting experiment, this is a discrepancy between the readable conditional and the behavior reached by this exact XCL binding and dispatch. It did not identify the cause. The follow-up below distinguishes this dynamic binding from a global assignment in the shipped guest.

Local captures (no images published): `0002-lookup.png` SHA-256 `faf7311cf47f7f7ab5ea20ea61f4be40c84093c773d3ab6d178462814f897d0b`, pixel SHA-256 `9d965b0b7fcade9d185b4f5790d97a9c1e12b5a21bad97d23a92ba11de33b476`; `0006-result.png` SHA-256 `5ecd2fddfd947c0c9d882050fdef50aca77a3993744ba99232a6abf8ec68d5c6`, pixel SHA-256 `4400b495d97aaf5be1ac5c4cec492f131831677e95fd0f0479d378d66e51496d`; `0009-upper-getfilename.png` SHA-256 `11f2158f02e47cfb55b3b92ec80307674db2c31c7f4a02592f5143faa978872b`, pixel SHA-256 `90d50987324048ed6644efe5c457675b990aedca138e36a366f9bdd96ce1bba5`. Toy payload bytes and inode associations were verified directly on the private host fixture, not inferred from captures. `MEDLEYDIR-INIT.LCOM` SHA-256 was `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034`. Harness snapshot SHA-256 was `21bfc6ce418a0e91e31a4ebc3dacc81653252cbb7d7e22e815438b3369ee612f`, launcher snapshot `00f6ae23df9baabd99ccd54b79fde64dfe4281181eae497779e17d5b1edd4878`. The harness stopped the guest from the host, **not** by guest logout. It sent SIGTERM to the launcher (launcher return code `-15`, Xvfb `0`, no wrapper SIGKILL escalation); this does not identify a signal received by the guest itself. State may be incomplete; no private sysout was present and the base sysout hash was unchanged. Only the closed fixture files were inspected afterward.

### Shipped guest follow-up (`O-GUEST-2`)

In a fresh session with the same release artifacts, use the default XCL Exec and only the private `HF` directory under `/state`. In the successful run, intent 1 moved the pointer over the already-default Exec at `(120,305)` without clicking, 3–5 evaluated `name-probe.lisp`, 7–9 evaluated `stream-probe.lisp`, 11–13 ran the append phase, and 15–17 invoked the direct pathname-preparation check. The synthetic input files were read as Lisp forms from `IL:OPENSTREAM` `{UNIX}` input using XCL `READ` then `EVAL` until EOF, with `IL:CLOSEF` in `UNWIND-PROTECT`. This is not the Interlisp `LOAD` path. Results were written to closed `{UNIX}` report files under `HF` for host-side comparison.

**Case switch.** Use `CaseFile.~2~` containing `case`. With query `{DSK}<state>HF>casefile;2`, compare `IL:INFILEP`, the direct FDEV method `IL::|\\UFSGetFileName|` with `IL:OLD` and `IL::|\\DSKdevice|`, and `IL::|\\UFS.FULLNAME|` directly on `<state>HF>CaseFile.;2` with the same device and `NIL` for the string return. At baseline, they all yield the mixed-case spelling `{DSK}<state>HF>CaseFile.;2`. `PROGV` leaves all three spellings unchanged even though `SYMBOL-VALUE` returns `T` inside the bound form. In a separate form, `(SETF (SYMBOL-VALUE 'IL:*DSK-UPPER-CASE-FILE-NAMES*) T)` makes all three yield `{DSK}<STATE>HF>CASEFILE.;2`; restoring the prior `NIL` in `UNWIND-PROTECT` restores mixed-case results. POSIX retains `CaseFile.~2~`, length 4 and one link. This closes the assignment-versus-binding question without inferring the compiled variable-access instruction or a change to host filename storage.

**Recognition.** Reproduce `HF-MATRIX` with `Ext` in place of `External` and `not-here>leaf` in place of `absent>leaf`, using the absolute guest prefix `{DSK}<state>HF>` and `IL::|\\GETFILENAME|` with the five mode operands in table order. Numbered versions 2 and 10 contain `two` and `ten`; `Bare` contains `bare`, `Ext` contains `external`, and `Alias` starts linked to `Alias.~2~`. Ignoring the fixture directory prefix, the mode results agree with `HF-MATRIX`. Read the explicit versions using `OPENSTREAM` `'IL:INPUT 'IL:OLD` and `BIN`: `bare;1` gives `bare`, Number/Alias versions 2 and 10 give `two` and `ten`, `ext;11` gives `external`, and `Padded.txt;3` gives `padded` from `Padded.txt.~003~`. `Alias` still linked to version 2, and `Ext.~11~` was not created. The fixture checks establish these associations separately from the printed names; a guest descriptor-to-inode trace was not taken.

The same guest entry point exercised the representative codec edges: DSK `foo.;0003` returns `foo.;3` against `foo.~3~`, `bare.;0` selects the implicit version, the quoted input `a';b'>c''d.txt;2` returns the same leaf spelling, and `Malformed.~12x~` returns `Malformed.~12x~;1` under `OLD` against the malformed-suffix bare fixture. With UNIX, `foo.;2` returns `foo.';2`, `foo.~0003~` returns `foo.~3~`, and `Padded.txt.~003~` under `OLD` fails if only the padded host spelling exists. Using the same file `a.b.c`, queries `a'.b.c` and `a.b.c` preserve their different dot hints. UNIX `..hidden.txt` returns `.hidden.txt`; `'.hidden.txt` returns `'.hidden.txt` against that same host leaf. `{UNIX}<` is recognized as root by `OLD`; `{DSK}<` yields `NIL` under `OLD` but returns root under `NON`. These are round trips through the guest wrapper, not an independent Lisp test of every direct C codec input.

**Defaulting.** For the same private fixture, the direct Lisp host-field removal function `IL::|\\UFS.REMOVE.HOST.FIELD|` on DSK yields `~>bare`, `~>HF>bare`, and `.>HF>bare` for `{DSK}bare`, `{DSK}HF>bare`, and `{DSK}.>HF>bare`, respectively. `OLD` finds only the last under this fixture layout. `{UNIX}Bare` yields `NIL` under `OLD` and `{UNIX}<state>Bare.` under `NON`; `{UNIX}HF>Bare` and `{UNIX}.>HF>Bare` both resolve to `{UNIX}<state>HF>Bare.` under `OLD`. This distinguishes source-visible DSK home defaulting from UNIX working-directory defaulting and does not test named-user lookup or a changed connected directory.

**Stream I/O.** For DSK `Bin511.lcom;1`, `Bin513.lcom;1`, `Text511.txt;1`, and `Text513.txt;1`, pass `((IL:TYPE IL:BINARY))` or `((IL:TYPE IL:TEXT))` as the fourth argument of `IL:OPENSTREAM`, matching the extension. Open with `OUTPUT/NEW`, write 503 or 505 ASCII `A` bytes/characters followed by decimal inputs `13 66 10 67 13 10 0 88` (isolated CR, isolated LF, CRLF, NUL and a final `X`), record `GETFILEPTR` and `GETEOFPTR`, then close. Reopen with `INPUT/OLD`, read through EOF, and close. Repeat with `APPEND/OLD/NEW`, writing `89 10` (`Y` and LF) before reopening for input. For binary use `BOUT`/`BIN`; for text use `WRITE-CHAR` of `CODE-CHAR`/`CHAR-CODE` of `READ-CHAR`. The append starts with pointer and EOF both equal to the previous length and ends with both increased by two; the stored files remain bare, without numbered hard links.

| I/O path | Host tail before append, hex | Returned guest tail before append, decimal | Additional host bytes / guest values after append |
| --- | --- | --- | --- |
| Binary | `0d 42 0a 43 0d 0a 00 58` | `13 66 10 67 13 10 0 88` | `59 0a` / `89 10` |
| Text | `0a 42 0a 43 0a 0a 00 58` | `13 66 13 67 13 13 0 88` | `59 0a` / `89 13` |

In this setup, text output maps an input CR to a host LF; text input presents a host LF as CR. The two bytes representing the input CR/LF pair are neither collapsed nor expanded. The NUL and the `A` counts are unchanged. The read counts and host sizes match: 511 and 513 before append, 513 and 515 after append. These results separate translation from length/page bookkeeping in this one route; they do not cover text `READ-LINE`, nondefault EOL settings, or wide characters.

| Local witness | SHA-256 | Pixel SHA-256, where applicable |
| --- | --- | --- |
| `0001-name-probe.png` | `acf5fa7a83e534f9044722583b1d384b59da9e51d5f73d02e4240732025c46ed` | `383f4f6401309a3e36022099beea9bdb72acee67e9dea6426a85a1d97b2c6693` |
| `0004-guest-defaults.png` | `11d5a68dc289240150376cbed9f5b72a8024f404dda7314584315e69a9a11017` | `a721b44dd41b765824ab95f4f20b1a614cacdccf935bc553eb5d6643afaf3b04` |
| `case-report` | `14998eb899593a495114d185512d72d627b28d7c76f16a4b1fe17f3cc7253951` | — |
| `name-report` | `6769cfa4b6d10b5ffc6ade261941fcf67309285a5f31364da5144ee3eb1d5050` | — |
| `open-report` | `960425ede6ac2fc03bc6238fae7dbea10e1e46fa6457b5fd23c380813dbd4383` | — |
| `stream-write` | `44d0ae68242944b755b0357fa2a06e32e9c951aea7d8c3d012f393ef02c6fe3b` | — |
| `stream-append` | `9349fe6f62c1389ec068731e72f1368acb5c44b47c7dc7fa26113e1017749bc6` | — |

The captures are local, unpublished `1222×822` Medley window captures. This run used Xvfb 21.1.24 with MIT-SHM absent and Bubblewrap 0.12.0 with the release read-only and fixture writable at `/state`. Startup harness SHA-256 `768b387ad29540a74a4f1b9587611bd7e6b656fa70ba1109ad5aef16f2039258`, also recorded on input intents 1–9; input intents 11–17 record harness SHA-256 `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`. Captures 0001–0002 were made with the first revision, and 0003–0004 with the second. Launcher SHA-256 `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`; greet-file and release identities are as above and below, respectively. The harness stopped the session from the host (launcher `-15`, Xvfb `0`, no SIGKILL escalation); direct guest exit was not observed. `forced_stop` and `state_may_be_incomplete` are true, no private sysout exists, and the base sysout hash was unchanged. The two preliminary sessions, `t29-host-files-closure` and `t29-host-files-results`, were stopped in the same way and contribute no additional successful observations here.

### Known unknowns and remaining runtime probes

- `TODO-RUNTIME-GUEST-FAILURE`: the C fixture closes the chosen post-open failure cases at the `COM_openfile` boundary, not in the shipped guest. If guest failure compatibility is required, use a disposable guest fixture where recognition succeeds but write-capable native open fails; record the Lisp condition/restart, stream registration and remaining host entries. Compare with the equivalent C fixture. No such released-guest failure probe was run. Pre-repair's uninitialized-descriptor branch remains outside the compatibility domain.
- The C cache probes do not show how frequently a real filesystem and shipped guest hit an equal-mtime window. Guest tests do not exhaust grammar, error/restart propagation, alternative encodings or EOLs, random seeks, `BOTH`, or nonzero-date close. Any extension needs separate release-matched fixtures and recorded guest lifecycle evidence.

## Artifact identities and sources

| Role | Identity | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| Public archive | `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` | 183306570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| Released Maiko executable (`O-GUEST`) | `maiko/linux.x86_64/ldex` | 1285520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| Released image (`O-GUEST`) | `medley/loadups/full.sysout` | 11510272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |

Primary witnesses: the pinned [Medley sources][medley], [Maiko sources][maiko], [release tag and archive][release], and the historical [Sun User's Guide, chapter 5][manual]. The repository test contains an original adapter and synthetic fixtures; it does not vendor upstream bodies, manual payloads, images, compiled artifacts or host fixtures.

Last verified: 2026-12-13 (UTC).

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[medley]: https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57
[maiko]: https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40
[manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/html-sunguide/Sun-Users-Guide_files/content.htm
[lds]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/DSK
[lufs]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/UFS
[lc]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/UFSCALLC
[lfileio]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FILEIO
[md1]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/subr.c#L124-L138
[md2]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/subr.c#L500-L504
[mcodes]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/locfile.h#L15-L28
[mcodec]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/ufs.c#L449-L1196
[msplit]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/dsk.c#L2334-L2449
[muget]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/ufs.c#L159-L224
[mdget]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/dsk.c#L807-L1075
[mtrue]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/dsk.c#L2469-L2709
[marray]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/dsk.c#L2956-L3224
[mselect]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/dsk.c#L3459-L4477
[mopen]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/dsk.c#L220-L523
[mclose]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/dsk.c#L691-L779
[mmkdir]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/dsk.c#L2727-L2811
[mrepair]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/dsk.c#L3248-L3530
[mtimeout]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/timeout.h#L26-L71
