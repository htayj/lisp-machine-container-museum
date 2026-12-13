---
type: Reimplementation Specification
title: Medley File Package scratch source and selective load reimplementation specification
description: Bounded native File Package contract for typed filing, versioned symbolic writes and remake, selective loading, full source loading, and the XCL compiler boundary.
tags: [medley, interlisp, file-package, source, reimplementation, preservation]
timestamp: 2026-12-13T06:12:00Z
---

# Medley File Package scratch source and selective load reimplementation specification

## Status and compatibility target

Implement the selected File Package's **mutation and loading behavior**, not just
its pathname syntax. A live callable definition, a declaration of what belongs in
a file, a durable source version, and code loaded into a different process are
independent states. In particular, a selective load can install a function
without making `WHEREIS` report its source file, and a missing selection does not
undo a successful selection from the same call.

### Compatibility profiles and levels

| Level | Target profile and claim | Reserved |
| --- | --- | --- |
| `FP-S` | Pinned Linux x86-64 `full.sysout` + `MEDLEYDIR-INIT.LCOM`, Maiko `9259716e`, classic X11 `ldex` (`RELEASE=351`, `LDEKBDTYPE=X`). Observable behavioral and limited callable-surface compatibility for a scratch `{DSK}` root, ordinary zero-argument XCL functions, explicit `FUNCTIONS` filing, initial `MAKEFILE`, `REMAKE`, mixed-hit `LOADFNS`, and full symbolic `IL:LOAD`. | Other typed commands, full File Package API, exact source serialization, host path/version internals, malformed arbitrary input, and other releases. |
| `FP-C` | Same profile, `FP-S` plus standalone `CL:COMPILE-FILE` of the remake and the compiled loader boundary for this generated scratch artifact. | General DFASL representation/ABI, compiler fidelity, `MAKEFILE C`/`RC`, and exact refiling behavior beyond the selected witnesses. |

Exact archive tag: [medley-261130-635f9f8f_260319-9259716e][release], Medley
[`635f9f8fa16766529d24b1d09987369b2bdfcc57`][source], Maiko
[`9259716e9a797fefcdb59b6418b00f434c48dc40`][maiko]. The launcher ran a fresh
read-only packaged base with a different writable guest `/state` per generation;
no resume, networking, site files, external programs, or historical sysout.

## Normative language

`MUST` denotes the stated compatibility level; the cited evidence governs only
its described grain. Source-only rules below explain extensions and failure
boundaries; they are not a claim of behavioral closure for untested paths.

## Evidence ledger

| Code | Class and location | What it does not establish |
| --- | --- | --- |
| `S-FP` | Readable pinned [`FILEPKG`][filepkg]: typed filing, file command membership, registration/upgrade, source writer, remake decisions, and independent query. | That every branch is resident or has been executed in the shipped image. |
| `S-P` | Pinned [`PRETTY`][pretty] (`PRETTYDEF`, `PRINTDATE1`), source formatting, prior source and reader-environment selection, and protected output. | Exact bytes, timing, or any particular cache hit. |
| `S-L` | Pinned [`LOADFNS`][loadfns] and [`BOOTSTRAP`][load]: requester/scanner, missing selection, managed source and FASL load paths. | Unknown or malformed input behavior beyond named cases. |
| `S-C` | Pinned [`XCLC-TOP-LEVEL`][compiler], `COMPILE-FILE`/`START-COMPILATION`: default compiled path, reader selection, explicit compile lifecycle and abort cleanup. | The DFASL ABI or the runtime representation of arbitrary compiled definitions. |
| `S-I` | Pinned [`WHERE-IS`][index] and [`MEDLEYDIR`][init], configured Cash File lookup. | That a particular answer came from the archive index rather than in-memory file commands. |
| `ART` | `full.sysout`, `MEDLEYDIR-INIT.LCOM`, native `ldex` verified before execution; scratch source and compiled files inspected as artifacts separate from the screen. | Source-to-image byte-for-byte equivalence or another profile. |
| `R0` | [Earlier independent bare symbolic load](file-package.md#restore-from-the-source-file-alone), carrying only one 581-byte file. | Remake, `LOADFNS`, or compiled behavior. |
| `R1` / `R2` / `R3` | Fresh writer / source-only reader / binary-only reader in the [native oracle](../../tests/test_medley_file_package.py), detailed below. | Timing, filesystem crash consistency, or other files. |
| `M` | Xerox [*Interlisp-D Reference Manual* chapter 17][manual], pp. 17.5, 17.9–10, 17.13, 17.43 (respectively load, make, locate, file). | Later deviations, in particular the dual `FNS`/`FUNCTIONS` default and XCL Cash File augmentation. |

## Layer and state model

The File Package owns symbolic file roots, typed command lists, source/version
provenance and pending write state. The evaluator owns definitions; the
[host file layer](host-files-reimplementation-specification.md) owns stream I/O
and `{DSK}` version selection; the XCL compiler and FASL loader own code generation
and compiled-code installation. An implementation can keep different internal
structures but MUST preserve these distinctions (`S-FP`, `S-L`, `R0`–`R3`).

| State | Observable identity and lifetime |
| --- | --- |
| Definition | A package-qualified Lisp function name and live definition, e.g. `XCL-USER::FP-SELECT-A`. Defining or calling it does not create membership or bytes. |
| File root and command list | Under the selected defaults the upper-case root is an `IL` symbol; `FILECOMS` resolves a command-list variable (here `MUSEUMFPSELCOMS`). A `FUNCTIONS` command records both XCL names. `FILELST` makes the root eligible for ordinary `WHEREIS` when the commands are present. A load-properties record alone is not proof of discoverable membership. |
| Source lineage and changes | Date/path pairs associate a root with written or loaded source versions; recorded changes and the last source file inform remake. The pending-dump set is distinct from live definitions and from the header's historical change list. |
| Artifact | Here a symbolic `{DSK}` root with an empty extension and guest versions `.;1` and `.;2`; `.DFASL` is a different artifact, not a new version of the symbolic file. Copying bytes into an empty receiver exposes them as a local first `{DSK}` version without changing the embedded original header. |

The selected **noninteractive API** owns no effective application key table,
pointer bindings or menu accelerators. The native `Exec (XCL)` window submitted
calls in the witness; [`WHATIS`/`ASKUSER` in the filing adapter][add] provides the
observed new-root confirmation (the test types `y`), not an independent editor or
CLIM frame. The programmable slice treats this as an affirmative response from
its caller; no portable guarantee about answer keys, focus, abort chords, or any
inherited Exec binding follows. See [startup Exec input](exec-input-reimplementation-specification.md)
for the separately profiled reader and [File Package dossier](file-package.md#how-the-manual-source-and-ui-substrate-align)
for positive native Interlisp input-path evidence (`S-FP`, `R0`, `R1`).

## Callable surface and operation order

### `IL:ADDTOFILE` and `IL:WHEREIS`

- `ADDTOFILE(name, type, file [, near [, listname]])`: this profile passes the
  package-qualified function symbol, explicit `IL:FUNCTIONS`, and the root
  symbol with both optional arguments omitted. Source resolves the type, resolves
  or obtains approval of the target root, modifies the appropriate command list
  (or creates an entry), invokes `WHENFILED` callbacks, and registers a previously
  unregistered root. Return the root, not a pathname. No bytes are written by the
  two default filings: `WHEREIS` changes while there is no `MUSEUMFPSEL` file.
  Source orders a declined new-file answer before the command-list mutation;
  `WHATIS` exits by `ERROR!` if no admissible target is accepted. No rollback of a
  customization that faults after mutation is promised (`S-FP` [filing][add],
  `R0`, `R1`).
- `WHEREIS(name [, type [, files [, fn]]])`: with `files` and `fn` omitted,
  inspect typed commands on known roots, not selected function cells and not
  scratch directory contents. Match the symbol including its package; return
  `NIL` or a list of matching root symbols, without a version suffix. A nil type
  selects both `FNS` and `FUNCTIONS` in this source, unlike the older single `FNS`
  manual default. `R1` compares explicit `FUNCTIONS` and implicit type. Scope is
  empty/single-root outcomes, not multi-root list order (`S-FP` [query][whereis],
  `M`, `R1`, `R2`).
- Source also maps `TYPE=T` to `VARS`, rejects `NAME=T` from the command scan, and
  supports passing a candidate list, an optional callback, and `FILES=T`. The
  latter unions in-memory discoveries with the optional XCL hash index after
  translating the requested type and upper-casing returned file names to atoms.
  `R2` calls `FILES=T` on an already-known scratch root: the answer checks the
  observable root result, not whether the read-only packaged index was consulted.
  Keep index-dependent augmentation `S-I` only (`TODO-RUNTIME-FP-INDEX`).

### Initial `IL:MAKEFILE` and remake

`MAKEFILE(file [, options [, reprintfns [, sourcefile]]])`: `file` is a managed
root symbol, not a `LOAD` pathname string. Select nil options for the first
write, or the symbol `IL::REMAKE` for the witnessed repeat; leave the last two
parameters nil. The workflow uses the default editable scratch source environment
and no custom file properties or formatter hooks. `FP-S` MUST do the following
(`S-FP` [make][make], `S-P`, `R0`, `R1`):

1. Resolve or register the root and its commands; update File Package changes
   after resolving the root. For a new managed file with no loaded or dumped
   version, serialize the current definitions described by those commands. A
   valid initial result is the new versioned filename atom, here
   `IL:|{DSK}<state>MUSEUMFPSEL.;1|`.
2. After replacing only the live A definition, honor explicit `REMAKE` with the
   previous valid source as an input. The source selects a prior pathname whose
   date matches a remembered file-date pair, can fall back to the original
   source, and can instead request `NEW` if neither version is usable. The
   witnessed valid-previous case writes `.;2`: A is 3347, B remains 2219, and
   the first version's bytes remain available with A=1127. Do not interpret
   `:CHANGES-TO` as a proof that only A was emitted or copied; both names are
   present in the observed change metadata. The reader contract and previous-date
   reference matter; the test does not distinguish copy-from-prior from
   equivalent reprinting of unchanged source text.
3. The generated original source includes the reader header, `FILECREATED`,
   `PRETTYCOMPRINT`, typed `COMS` declaration, package-qualified definitions,
   file-map metadata, and `STOP`. The remake adds previous-date lineage. A
   conforming implementation MUST preserve the callable functions and package
   identity and the two versions, not every timestamp, font escape, byte offset,
   or printer format. Successful source writing precedes clearing `TOBEDUMPED`
   and optional compile/list dispatch (`S-P` [write][pretty], `S-FP`
   [post-write][after], `ART`, `R1`).

### Failure and recovery

The separate `R0` control passed a pathname string to
`MAKEFILE` and observed a not-a-symbol diagnostic with no source artifact.
Source distinguishes an explicitly canceled write from a late error: the `OUT`
path returns a filename plus a not-performed marker; `PRETTYDEF` installs abort
cleanup around its unfinished output and temporary printing state, whereas
unrecognized options may signal *after* the source has been written. Neither an
undocumented transaction nor filesystem crash safety is promised. `MAKEFILEFORMS`
pre-write hooks and the command list are distinct extension points; no ordering
against concurrent setters or behavior of arbitrary callbacks is specified
(`S-FP` [make][make] and [post-write][after], `S-P` [abort][pretty-abort], `R0`).

### `IL:LOADFNS` and `IL:LOAD`

`LOADFNS(fns, file [, ldflg [, vars]])`: the selected form supplies a list of
ordinary XCL symbol names and an explicit existing local random-access source
path, nil trailing arguments and disabled DWIM in the scratch reader. Match
requested functions under the saved reader environment (name identity includes
package). The pinned [`SCANFILE1` mapped-source path][loadfns-map] seeks to a
matching entry, checks that the read form names that function, and evaluates a
matching `CL:DEFUN` in normal load mode. With `vars=NIL` do not evaluate
unrequested variable/COMS forms to simulate a full load. Return installed names
and, for a missing requested name under the observed default missing tag, the
nested marker `(IL:NOT-FOUND\: FP-ABSENT-Z)`. Missing is not an abort of the
successful installation. The exact mixed result is
`(FP-SELECT-A (IL:NOT-FOUND\: FP-ABSENT-Z))`, with A callable at 3347, B and the
absent function unbound, and `WHEREIS` of A still `NIL`. This does not assert
that file maps, dates or partial load properties were untouched: source calls
`ADDFILE` with a partial load marker, and `ADDFILE0` needs file commands before
inserting a root into ordinary `FILELST` (`S-L` [select][loadfns],
[missing and registration][loadfns-end], `S-FP` [registration][reg], `R2`).

`LOAD(file [, ldflg [, printflg [, package]]])`: here an explicit pathname with
all optional arguments omitted, not a root-creation operation. A generated
symbolic file resolves its saved reader environment, evaluates successive forms,
and at normal termination registers the file under the default File Package
settings before returning its resolved filename. Both definitions and their
`FUNCTIONS` command become observable in the receiver. Following the partial
call with a full symbolic load installs B and makes `WHEREIS` return the shared
root for both names. `R0` additionally proves a separate pure cold full load
with no preceding selective call. Definitions can have effects before normal
registration: no rollback of arbitrary top-level evaluation, invalid offsets,
read errors, or side effects of callbacks is part of this slice. `LOADFNS`'s
`VARS`, `GETDEF`, `EXPRESSIONS`, inferred-file and spelling-correction modes are
outside it (`S-L` [load][load] and [symbolic loop][load-loop], `R0`, `R2`).

### Separate `CL:COMPILE-FILE` boundary (`FP-C`)

Given the explicit `.;2` scratch source pathname and default keyword arguments,
`CL:COMPILE-FILE` detects the File Manager source format and produces a sibling
`.DFASL`, returning a pathname (the selected successful call yielded one value).
The source chooses the default output type, derives reader settings, emits a
compiled file and closes its streams; on abnormal completion it asks the FASL
handle to abort, rather than promising a usable output. The FASL loader branch
of `IL:LOAD` is selected by the stream signature, before the symbolic reader
loop. The selected `FP-C` test boots a binary-only receiver separately and transfers
only the generated DFASL. After load the receiver exports
`(3347 2219 (IL:MUSEUMFPSEL) T)`: the two call results, `WHEREIS` for A, and
`COMPILED-FUNCTION-P` of A's installed function. Before transfer and load, both
names were unbound and A had no membership. Do not treat this result as a
specification of the FASL encoding or conflate this independent compiler call
with `MAKEFILE`'s source-then-optional-compile dispatch (`S-C` [compiler][compiler]
and [cleanup][compiler-end], `S-L` [signature dispatch][fasl], `R1`, `R3`).

## Conformance and comparison

| Case | Setup and action | Discriminating result |
| --- | --- | --- |
| `FP-1` | Define two ordinary functions in a cold writer; approve creation of the root for A; file B. | `WHEREIS` changes from `NIL` to the root for both functions; no source leaf at the end of filing. |
| `FP-2` | First `MAKEFILE`; redefine A only; call `MAKEFILE` with `REMAKE`. | Distinct guest versions and byte identities; former source still available, remake holds A=3347/B=2219 and prior-date metadata. |
| `FP-3` | Source-only receiver starts with neither function nor root; transfer only remake bytes, request A plus a nonexistent name. | A installed and missing marker returned; B and missing name unbound, root not discoverable. |
| `FP-4` | Full `IL:LOAD` after `FP-3`; query both functions and `WHEREIS`. | Both return expected values and are discoverable at the root. The copied source is byte-identical after exit. Earlier `R0` verifies a pure cold full-load variant. |
| `FP-5` | Separately compile the remake and transfer only resulting binary to a third cold process before `IL:LOAD`. | Expected callable behavior, compiled predicate, and measured metadata; no source present in receiver; binary identity unchanged after exit. |

To compare an implementation to the preserved guest, run the default unittest
case (skip without opt-in), then opt in with the pinned release locally prepared
and the tools from the [harness guide](runtime.md#target-profile-and-prerequisites):

```sh
MEDLEY_FILE_PACKAGE_LIVE=1 python3 -m unittest discover -v -s tests -p test_medley_file_package.py
```

The oracle uses uniquely named sessions, sends forms through `medley-computer-use.py`,
checks the fixed base, Maiko and greet hashes, and exports only synthetic result
forms to each session's scratch. The `FP-DONE` trailer confirms complete exports;
only the named source or compiled leaf crosses processes. Compare symbols, list
shape, version lineage, and artifact identity across transfer—not timestamps,
file offsets, historical printer whitespace, or absolute paths. Each generation
ends with guest `IL:LOGOUT`, passive harness `wait`, and cleanup `stop`; host exit
codes are wrapper statuses, not direct Maiko return codes or a verified restorable
saved image. No guest checkpoint is used as input to any case.

## Known unknowns and obligations

- `TODO-RUNTIME-FP-REMAKE`: Prove previous-body reuse versus reprinting for an
  unchanged unloaded definition, fallback when the last source version is absent
  or date-incompatible, and runtime `NEW`/partial-load remake prompt/abort rules.
  Use synthetic roots/versions and distinguish writer side effects from version
  retention; test broken printer hooks and output stream errors separately.
- `TODO-RUNTIME-FP-SELECT`: Exercise all-miss, duplicates and mixed entry types,
  implicit file inference, variable loading, and `LOADFNS` on selectable compiler
  formats. For stream/reader failure, distinguish successful prior definitions
  from final registration and inspect cleanup with an independently recoverable fixture.
- `TODO-RUNTIME-FP-INDEX`: Find a known packaged index-only hit with no live
  membership, compare `FILES=NIL` versus `FILES=T` and missing control, and verify
  it does not change `FILECOMS`; the scratch test cannot distinguish the union path.
- `TODO-RUNTIME-FP-COMPILER`: Exercise `MAKEFILE C`/`RC`, compile diagnostic and
  partial artifact cleanup, default versus `:LOAD` changes, and malformed-DFASL
  behavior. Do not generalize the single artifact into ABI or byte-level format
  closure. Alternate sysouts and period releases need their own profiles.

## Artifact and runtime provenance

All historical source links below are pinned. Archive `183,306,570` bytes, SHA-256
`c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`; base
`full.sysout` `11,510,272` bytes,
`895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b`; `ldex`
`1,285,520` bytes, `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc`;
`MEDLEYDIR-INIT.LCOM` `2,489` bytes,
`73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034`.

The schema-2 harness `medley-computer-use.py` was 45,756 bytes, SHA-256
`6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a`;
`run.py` and `fetch.py` were respectively
`7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac` and
`2ec9f5237d5dea21891c48e1f51ee8e5c1f7d53615457791f7ae2b268d385358`.
The launch plan verified separate Bubblewrap user, mount, PID, IPC, network and
UTS namespaces, read-only release, and private writable `/state`. Xvfb advertised
XTEST but not MIT-SHM, refused cookieless connections, and requested no TCP
listener (`1280 × 960 × 24`). Each capture targets the window `Medley`, screen
`0`, `1222 × 822` at `(0,0)`, XID `2097153` on its own display. This is recorded
launch-plan and Xvfb evidence, not a fresh trace of the kernel namespace calls.

The live oracle passed in 43.868 s with test SHA-256
`2d4186f74c8fa5895e126cadea184e298bba37897554767bc42d7631ba20f306`.
Launch, input and capture records identify the same harness bytes across all
three generations. Host Linux `7.3.0` x86-64, Python `3.14.8`, Bubblewrap
`0.12.0`, Xvfb `21.1.24`, `xdotool` `4.20260303.1`, `xdpyinfo` `1.4.0`,
ImageMagick `7.1.2-35`.

| Code | Session / generation | UTC interval (2026-12-13) | Journal entries | `run.json` SHA-256 | `actions.jsonl` SHA-256 |
| --- | --- | --- | ---: | --- | --- |
| `R1` | `med-fp-917d5cfbae-writer` / `000001-c51d6dddb0f2` | `06:09:47.016`–`06:10:05.471` | 46 | `a0d1eb34f32f0b4c84ce2599db2d2e0b866c475e48b3c8b3c1fb3df9321ea0f4` | `b83292644183854c375c0e230fe8beb210df35e1624ae8740a86ed0cfa9f85f7` |
| `R2` | `med-fp-917d5cfbae-source` / `000001-6a14bcaba3c6` | `06:10:05.664`–`06:10:21.517` | 34 | `f9dc2f7099baf76373febac203c887c710b85afa0d635a77a7f9ba000b44602b` | `17b1004067afaebc64788a8a8e9939b671a3128c1c870411e04bc59e051ac21b` |
| `R3` | `med-fp-917d5cfbae-binary` / `000001-b493e851340a` | `06:10:21.680`–`06:10:30.428` | 18 | `7dafa48b43fb35bd33eec1046f932a253f845243eb9d80b4825cf9fe843f69cd` | `54aec95e71e97319ed2a10b85a0bfa5be9e52d299f865629cc4d8df0be3b4e26` |

Key actions (intent sequence numbers, full forms in the oracle): each session
left-clicked the Exec at `(156,300)` (intent 1). `R1`: define A/B (3/5), cold
query (9), file A and answer `y` (13/15), file B (19), verify membership (21),
first write (27), redefine A (31), remake (35), compile (41), logout (45).
`R2`: cold query (5), copy only remake bytes, disable scratch DWIM (9),
`LOADFNS` (13), verify partial state (15), `LOAD` (21), verify both paths (23),
`WHEREIS` with `FILES=T` (29), logout (33). `R3`: cold query (5), copy only
DFASL bytes, `LOAD` (11), check compiled result (13), logout (17). Each
intent had one `dispatched` outcome; guest result exports are separate evidence.

All three run states report `launcher_exited`, `natural_wrapper_exit`, wrapper
and Xvfb return codes `0` (Xvfb after teardown `TERM`), and no directly observed
Maiko status, forced stop, escalation, or incomplete-state flag. Base SHA-256
was unchanged. Private `lisp.virtualmem` files were present but unused and
unverified (`guest_save_verified=null`, `guest_persistence_verified=false`).

| Scratch evidence | Bytes | SHA-256 |
| --- | ---: | --- |
| First symbolic version `MUSEUMFPSEL.~1~` | 639 | `1754bf32b7201ebd943f9045d86f74452aa92f4ca0bae69ad8ba1e10edc7ed0d` |
| Remake `MUSEUMFPSEL`, byte-identical transfer to `R2` | 711 | `5fbca149e8391a149967496347265ebcfe19ea86989973d923f7326ff8b5edfa` |
| `MUSEUMFPSEL.DFASL`, byte-identical transfer to `R3` | 729 | `299b2b07414bbf6129e2575d2b4836d71e4ddb76e1b17d56f67eb04ce5ac9181` |
| `R2` selective result `selective.out` | 70 | `a21a02612add2487c7d7b914758d54e9bf0f780ebb8e7ac5fb61a777bf71d35e` |
| `R2` full source result `loaded.out` | 54 | `7e8af77532504830b9e4e7a9b6f19f5fb87eccfac47f0208c1045c2ac5e52ee4` |
| `R3` cold compiled result `compiled-load.out` | 39 | `f01a2cb26444ec5b80db09efca64653357f0d7712629dc9588bb81de5a34ce9f` |
| `R1` unused private `lisp.virtualmem` | 11,588,608 | `406c888e9e0d28ead1cf4a65aa34816502333454576e8bbbe01bd197110e99e9` |
| `R2` unused private `lisp.virtualmem` | 11,551,744 | `b50ae1dfa38fc7eff0a52e568648603adca4b9334729831822c5ccb62129e32a` |
| `R3` unused private `lisp.virtualmem` | 11,556,864 | `36cdce76c54ae00a481be81a64beaa6e28548acacb8fb6f470e67930b53c218b` |

| Unpublished capture / final intent | Bytes | PNG SHA-256 | Decoded RGB8 SHA-256 |
| --- | ---: | --- | --- |
| `R1` `0001-create-confirmation.png` / 13 | 6722 | `21d45644f7f93b4d69b50431282f18cd23b1b7a6aa66d47bfb7a4c722101fc6d` | `e9c1813fdcfaec0fdd6f8b68be6801282ca7fa27ff7aaa9bf2030722e886a083` |
| `R1` `0002-remake.png` / 37 | 7446 | `fee72c3da9b8c2bfc55d90292e941d1369d274f2ca366bcf7bee6f91cd6edefc` | `441d5ec64f6afb5945b00a379a178c5a056875d480a1908babbda48abcd3bc3e` |
| `R1` `0003-compile.png` / 43 | 7412 | `c6339fdd26af2d623015e983601827baa0ab9b6eb472b64bc73f8e59011eb221` | `561eccc44d4d95b31ae9984e872ea68908f51ddeb04e6c6bb874ec7130e5b7bf` |
| `R2` `0001-loadfns.png` / 17 | 6936 | `a3c9ecb3291ee7a5cd05d95d3845e458a8e03ed104cdefe882df8921febb8a20` | `cc7941a3155e4629d14eec7392090d76b29d21bd38ba1c35e5368242b17491e9` |
| `R2` `0002-full-source-load.png` / 25 | 7070 | `4674af0496de879c5fb7f39af5724bcf329e414c5359dad455901094da426702` | `1433a598fb26398479ae19c71df719e977ff8138b1440b3f6cef4f937f54e4a7` |
| `R3` `0001-compiled-load.png` / 15 | 7430 | `7b5f972e3560987b01f1c5062e4a43ab2da75fc19269baacfb1cdc0d80ee7f2a` | `171a5c081834e2cccc6276e9a93ddafb075b44cecc5ce4a6e08a3d4dfe6d48c2` |

**Screenshot TODO:** The reviewed [earlier source-reader crop](file-package.md#restore-from-the-source-file-alone)
supports `R0` only. New captures remain local pending image- and use-specific
rights review; screen content alone cannot prove byte-identical transfer,
source membership, or process isolation. Result exports and ordered journals
are distinct from those images. No raw captures, logs, paths, or generated
scratch files are published.

Last verified: 2026-12-13 UTC.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[source]: https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57
[maiko]: https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40
[filepkg]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FILEPKG
[add]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FILEPKG#L1800-L1848
[whereis]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FILEPKG#L1072-L1101
[make]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FILEPKG#L435-L571
[after]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FILEPKG#L571-L613
[reg]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FILEPKG#L798-L900
[pretty]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PRETTY#L94-L303
[pretty-abort]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PRETTY#L278-L317
[loadfns]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LOADFNS#L106-L220
[loadfns-end]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LOADFNS#L255-L297
[loadfns-map]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LOADFNS#L711-L807
[load]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/BOOTSTRAP#L341-L364
[load-loop]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/BOOTSTRAP#L435-L529
[fasl]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/BOOTSTRAP#L414-L435
[compiler]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/XCLC-TOP-LEVEL#L186-L341
[compiler-end]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/XCLC-TOP-LEVEL#L330-L348
[index]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/WHERE-IS#L50-L105
[init]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/MEDLEYDIR#L58-L59
[manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/medley-irm/17-FILEPACKAGE.TEDIT
