---
type: Artifact Analysis
title: Compiled objects, QFASL, relocation, and UNFASL
description: A source and runtime dossier on CADR QFASL and QFASL-REL, Genera L-BIN, their inspection tools, load-time effects, and realistic source-recovery limits.
tags: [mit-cadr, lm-3, genera, qfasl, rel, l-bin, unfasl, unbin, compiled-code, preservation]
timestamp: 2026-12-06T15:42:17-05:00
---

# Compiled objects, QFASL, relocation, and UNFASL

## Conclusion

CADR QFASL and Genera L-BIN files are neither ordinary archives nor whole-machine
snapshots. Each is a compact loader program: a typed stream can construct Lisp
objects, compiled functions, and arrays, then install definitions or perform other
load-time actions. A cautious parser can recover meaningful structure—names,
packages, constants, aggregate data, function boundaries, machine-code
disassembly, and sometimes source-file metadata—but cannot in general recreate the
original Lisp source.

`UNFASL` and `UNBIN` are consequently best understood as structural disassemblers,
not decompilers. Their output can retain the operational effect of parts of a file,
but comments, macro invocations, formatting, compiler decisions, and much
high-level lexical structure have already been erased. Even the vendor inspection
tools are not a safe sandbox for hostile input: they create live Lisp objects and
reuse parts of the loader. Preservation extraction should use a closed,
non-evaluating parser where possible and an isolated disposable world otherwise.

The names also need care. Genera's `L-BIN` is its compiled-file substrate. The
separate `SYS:BIN` string/object encoding, Zmail `KBIN`, and
`C+LISP-SUPPORT`/`OCTET-STRUCTURE` are not alternate spellings or versions of that
compiled-file format.

## Evidence boundaries

| Boundary | Evidence inspected | What it establishes |
| --- | --- | --- |
| MIT System 46 | Public QFASL constants, loader, dumper documentation, and early `UNFASL` at Git commit `8e978d7d1704096a63edd4386a3b8326a2e584af` | The early 52-slot loader language, 16-bit group encoding, load-time effects, and an early disassembler |
| Maintained LM-3 System 303 | Public `QFASL`, `QFASL-REL`, `QC-FILE`, and `UNFASL` sources at Fossil check-in `4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91` | The evolved 56-slot language, selectable QFASL/REL compiler output, relocation representation, and maintained inspection interface |
| Genera 8.5/Open Genera | Licensed `L-BIN` definitions, dumper, loader, and `UNBIN` source, inspected locally without reproducing proprietary source | The version-5 command language, architecture-specific compiled-function paths, live loader effects, and limits of `UNBIN` |
| Empirical recovery | The repository's public 19-file CADR font recovery and private System 303 guest sessions | That a restricted, non-evaluating QFASL parser can recover complete data objects, that the resident inspector printed the maintained SHIP file through the local FILE bridge, and that a private compiler and area mapping repair enabled a paired QFASL and REL comparison |

The word *complete* below has a precise grain. The QFASL inventory covers every
entry in the inspected System 303 `FASL-OPS` vector and identifies every changed or
added slot relative to System 46. The L-BIN inventory covers every opcode defined
by the inspected version-5 definitions file. It does not claim that either format
is unchanged in every historical release.

## What kind of artifact is this?

| Property | QFASL / L-BIN | Conventional archive | World or VM snapshot |
| --- | --- | --- | --- |
| Primary unit | Loader operation and constructed Lisp value | Named member plus bytes | Address space, device, and execution state |
| Can install definitions? | Yes | Not by itself | Definitions are already resident |
| Can execute a form while loading? | Yes | Not by itself | Execution resumes from saved state |
| Contains an entire running system? | No | Usually no | Ordinarily yes, within the snapshot boundary |
| Supports selective structural extraction? | Yes, if its operation language is decoded | Usually yes | Only through snapshot-aware object/memory analysis |
| Equivalent to original source? | No | Only if source was stored as a member | No |

The closest ordinary analogy is an object file with a richer, Lisp-aware linker
script. QFASL and L-BIN do not merely carry instruction bytes: they can allocate
objects, refer back to previously decoded values, intern names, initialize cells,
and invoke load-time behavior. QFASL-REL moves still closer to a relocating heap
image, but it remains a particular compiled-file representation rather than a
saved machine.

## CADR QFASL

### Stream and group encoding

A QFASL stream is read as 16-bit units historically called *nibbles*. The stream
begins with two octal magic values, `143150` and `071660`. A normal operation begins
with a group header containing:

- a check bit that must be set;
- an operation-specific flag bit;
- an eight-bit count of following units, with an extended-length escape; and
- a six-bit operation number.

Operations can consume raw 16-bit units and can recursively request values from
nested groups. A value-producing group enters its result in a FASL table and returns
that table index. Later `INDEX`, `MOVE`, fetch, store, aggregate, and compiled-frame
operations can refer to it. A file contains one or more independently loadable
*whacks*; the working FASL table is discarded and reinitialized at a whack boundary.

This is a small virtual machine for object construction. The format is not a flat
sequence of printed s-expressions, and a symbol name inside it need not correspond
to a recoverable source definition.

### Complete System 303 operation inventory

The maintained System 303 table has 56 positions. The following grouping is
explanatory; the actual numeric opcode is the operation's zero-based position in
the source vector.

| Role | Count | Operations |
| --- | ---: | --- |
| Framing and references | 8 | `ERR`, `NOOP`, `INDEX`, `MOVE`, `END-OF-WHACK`, `END-OF-FILE`, `SOAK`, `LARGE-INDEX` |
| Names and scalar values | 9 | `SYMBOL`, `PACKAGE-SYMBOL`, `STRING`, `FIXED`, `FLOAT`, `NEW-FLOAT`, `CHARACTER`, `RATIONAL`, `COMPLEX` |
| Lists and arrays | 9 | `LIST`, `TEMP-LIST`, `LIST-COMPONENT`, `ARRAY`, `ARRAY-PUSH`, `NULL-ARRAY-ELEMENT`, `INITIALIZE-ARRAY`, `INITIALIZE-NUMERIC-ARRAY`, `STOREIN-ARRAY-LEADER` |
| Evaluation and Lisp state | 12 | `EVAL`, `EVAL1`, `APPLY`, `STOREIN-SYMBOL-VALUE`, `STOREIN-FUNCTION-CELL`, `STOREIN-PROPERTY-CELL`, `STOREIN-SYMBOL-CELL`, `FETCH-SYMBOL-VALUE`, `FETCH-FUNCTION-CELL`, `FETCH-PROPERTY-CELL`, `REMOTE-VARIABLE`, `FILE-PROPERTY-LIST` |
| Compiled layout, addresses, and relocation | 9 | `FRAME`, `FUNCTION-HEADER`, `FUNCTION-END`, `QUOTE-POINTER`, `S-V-CELL`, `FUNCELL`, `CONST-PAGE`, `SET-PARAMETER`, `REL-FILE` |
| Reserved slots | 9 | `UNUSED10`, `UNUSED11`, `UNUSED12`, and `UNUSED1` through `UNUSED6` |

`FUNCTION-HEADER` and `FUNCTION-END` delimit compiled regions for file-editing and
inspection operations; they do not themselves recreate a `DEFUN`. `FRAME` carries
boxed and unboxed components used to construct compiled frames. Array construction
is similarly split: one operation makes an array object, other operations populate
its elements or leader.

### System 46 to System 303 evolution

System 46 has 52 table positions. Most positions retained their meanings, but these
changes prove that the common magic number alone is not a compatibility guarantee:

| Slot | System 46 | System 303 |
| ---: | --- | --- |
| 12 | `UNUSED7` | `LIST-COMPONENT` |
| 26 | `MAKE-MICRO-CODE-ENTRY` | `NULL-ARRAY-ELEMENT` |
| 27 | `SAVE-ENTRY-POINT` | `NEW-FLOAT` |
| 28 | `MICRO-CODE-SYMBOL` | `UNUSED10` |
| 29 | `MICRO-TO-MICRO-LINK` | `UNUSED11` |
| 30 | `MISC-ENTRY` | `UNUSED12` |
| 37 | `UNUSED` | `CHARACTER` |
| 52–55 | absent | `RATIONAL`, `COMPLEX`, `LARGE-INDEX`, `STOREIN-SYMBOL-CELL` |

The retired entries reflect an earlier path for linking PDP-10-style microcode
artifacts. The later table instead adds language data types and larger table
references. A preservation parser therefore needs a release-specific opcode table,
not a single guessed “CADR QFASL” dialect.

### Loading can execute and mutate

The full loader is intentionally active. `EVAL` and `EVAL1` evaluate reconstructed
forms. `APPLY` invokes a reconstructed function with reconstructed arguments.
Store operations change value, function, property, symbol, or array-leader cells;
fetch operations depend on the current world. A relocation escape transfers control
to another loader. Compiled-frame and older microcode operations construct code or
link it into the running environment.

Consequences for preservation are direct:

- file extension and magic bytes do not make an arbitrary QFASL passive;
- loading in a historically valuable world can redefine functions or corrupt state;
- a parser that implements only data constructors is safer than a loader with
  “evaluation disabled” after parsing, because other mutation operations remain;
- an unknown opcode, malformed size, incompatible slot table, or unexpected
  load-time form should be a hard rejection, not a best-effort skip.

### `QC-FILE`, QFASD, and output choice

The file compiler reads source forms, compiles definitions, and sends the resulting
objects and top-level effects to a dumper. In System 303, `QC-FILE` can select
ordinary QFASL or REL output (`:FASL` and `:REL` in the inspected implementation).
It records macros expanded while compiling and can include file property data, but
that metadata is not a reversible record of every macro invocation or source form.

This distinction explains why “decompile the QFASL” is not an inverse compiler
operation. The dumper serializes the compiler's chosen runtime objects and required
effects. Multiple source programs can produce equivalent loader streams, and the
stream does not record which of those programs was the original.

## QFASL-REL

### Container and five-operation sublanguage

A REL file starts like a QFASL, then uses `FASL-OP-REL-FILE` to escape into a
different halfword stream. The inspected System 303 loader defines this complete
five-entry operation vector:

| Value | Operation | Function |
| ---: | --- | --- |
| 0 | stop / `NIL` | Leave the REL subloader and permit ordinary QFASL data to continue |
| 1 | `READ-STORAGE-FORMAT-VERSION` | Compare the file's storage representation version with the loader |
| 2 | `READ-PACKAGE-NAME` | Select the package context encoded by the file |
| 3 | `READ-SYMBOLS` | Read and intern referenced symbols and cell locatives |
| 4 | `READ-DATA` | Read the section dictionary and section contents, relocate them, then process section 1 |

The storage-format version is independently checked and is `1` in the inspected
loader. This is a second compatibility boundary beyond the outer QFASL opcode
table.

### Sections and relocatable pointers

The dumper divides objects by area and representation into contiguous sections.
A relocatable pointer uses its high ten bits for a section number and its low 14
bits for the index within that section. The loader chooses a destination area for
each section, loads its words, identifies pointer-bearing data types, and adds the
appropriate relocation base.

Two sections have special semantics:

- Section 0 stands for interned symbols and references to their value and function
  cells. Its actual data is reconstructed from the symbol table rather than loaded
  as an ordinary section.
- Section 1 contains forms to evaluate and optimized store commands. References to
  its results become fixup lists; after an entry is processed, its value is written
  to every referring location.

Other sections contain list or structure storage placed into an area chosen through
the format's area-code map. The representation therefore preserves a larger portion
of the compiler's connected object graph than a sequence of independent QFASL
constructors. It is reasonable to describe REL as a relocating Lisp heap fragment
inside a loader container. It is still not a world snapshot: it excludes unrelated
memory, process state, devices, and the rest of the running system.

## `UNFASL`

### Maintained user interface

System 303 exposes two user-callable entry points:

```lisp
(si:unfasl-file input-file &key output-file verbose terse)
(si:unfasl-print input-file &key verbose terse)
```

`UNFASL-FILE` writes a textual description. It merges the supplied output pathname against the input and then sets its type to `UNFASL`, even if the supplied pathname had a different type. `UNFASL-PRINT` writes the description to the current
output stream. Both default the input type to `QFASL`, verify the two magic units,
reinitialize the table at each whack, and accept `verbose` and `terse` controls.

The maintained implementation deliberately represents decoded names as
`unfasl-symbol` objects printed with angle brackets. Its source says this extra
syntax prevents the output from misleading a reader into treating them as ordinary
interned symbols. That design is a useful warning about the entire output: it is a
description of loader structures, not a source file ready to compile.

### What it retains and what it cannot restore

| Often visible or inferable | Usually lost or not reliably reversible |
| --- | --- |
| package and symbol names | comments and source whitespace |
| literal strings, numbers, lists, and array contents | original macro calls after expansion |
| function-region boundaries | original `LET`, local-function, and declaration spelling |
| compiled constants and linkage targets | names optimized away or never emitted |
| some file properties and source-path references | exact top-level form organization |
| disassemblable instruction words | portable high-level control flow and data types |
| explicit load-time forms and cell stores | authoring history and intent |

A separate decompiler could build control-flow graphs and higher-level pseudo-Lisp
from compiled frames. That would be a new analysis tool, not a mode already supplied
by `UNFASL`, and its output would remain a semantic approximation.

### Fresh System 303 observation

An isolated System 303-0 session on 2026-07-18 evaluated
`(fboundp 'si:unfasl-print)` and returned `T`. A subsequent attempt to inspect
`SYS:FONTS;5X5.QFASL` reached the UNFASL pathname-opening path, then requested a
login for the unconfigured `ED-FILE` host and entered the error handler. No file was
opened or loaded. This establishes that the inspected load band contains the
maintained entry point, while also showing that its logical pathname defaults depend
on a configured file-service environment.

The local session was `d23-qfasl-unfasl-20260718`, generation 1. It used load band
`System 303-0`, base disk SHA-256
`bb16e46ad81decfe1efe691d36b6aa4ce3fd4ffb82474365de3520989d397cb5`, and `usim`
SHA-256 `707a77d23e28ea1c45ae0eb0145dc181fa7ba649b9defc30044d4f847ac2c5be`.
The base disk was unchanged and the emulator exited normally without a forced stop.
The ignored run record is 6,888 bytes with SHA-256
`4d54aed2992fcdc917bb9106f5c604167cdabbcb183925a4bf6e5f627a5203ec`.

No screenshot is published. The successful result was a single listener return and
the failed pathname attempt was an error backtrace; neither visible state adds
enough explanatory value to justify another curated image. The raw run remains
local with its provenance.

### A complete SHIP inspection through the local FILE bridge

On 2026-12-06 the guest completed a listing of the 10,136-byte maintained
`fonts/ship.qfasl` (SHA-256 `3a659de8e98c1ea337785fae1ddca3c8a9446246e3ea00cdec1db2e48e680b24`).
The Listener banner identified Experimental System 303.0, ZWEI 129.0 and microcode 323.
After the local `LISPM` login, the probe opened this pathname and redirected
`*STANDARD-OUTPUT*` to a separate scratch character stream for each call.
[Bridge pathname and login procedure](mit-cadr/cadr-computer-use-harness.md#loading-public-source-through-the-isolated-file-bridge)

```lisp
(fs:make-pathname :host "LOCAL-BRIDGE" :raw-directory '("tree" "fonts")
                  :raw-name "ship" :raw-type "qfasl")
```

| Call on that pathname, in order | Listener result | Output bytes | SHA-256 of bridge file |
| --- | --- | ---: | --- |
| `SI:UNFASL-PRINT`, defaults | `T` | 17,628 | `d29616e724f20285cfaba610b990253af0e0927ab493b117eb251e8a391d6a93` |
| `SI:UNFASL-PRINT :verbose t :terse nil` | `T` | 18,060 | `c274591a3528f1e57719e78b7a877f7082ae0a4057b17401e8617566c4ecd800` |
| `SI:UNFASL-PRINT :verbose nil :terse t` | `T` | 14,338 | `e204f4749aedfd29ff587e1d82218b4b226123c6ba4831d34db313365aaa1b60` |
| `SI:UNFASL-FILE`, supplied scratch `/d23/outfile.wrong` | Bridge pathname for `/d23/outfile.unfasl` | 17,628 | Same bytes as default print |

All three print modes identified the input truename and reached
`END-OF-WHACK` followed by `END-OF-FILE`. The verbose listing annotated the
first empty string with working-table index 32. Terse reduced the number of LF
separators from 109 to 32 while retaining both closing operations. A first default
call returned `T`. Repeating it alongside the verbose and terse calls returned
`(T T T)`. The fourth call returned a pathname object and created the corresponding
Unix file.

**Compiler comparison in the same guest.** A 107-byte scratch Lisp file defined
`(defun d23-pair () (let ((x '(d23-tag 7))) (list x x)))`.
With the file-format override enabled, `COMPILER:QC-FILE` produced a 538-byte
ordinary QFASL. The inert System 303 inventory consumed all 269 halfwords,
including one frame, one function-cell store and one end-of-file. With the
REL selector enabled the guest instead entered the debugger at
`QFASL-REL:DUMP-LAP-FSET` on an unbound `COMPILER::QC-FILE-FILE-GROUP-SYMBOL`.
The maintained dumper reads this variable when writing the function's file
association. After returning to the Listener with Super-E, a separate retry
dynamically bound it to NIL. Compilation then reported a NIL package while
reading an unqualified `T`. Neither attempt completed a REL file. The scratch
source and ordinary output had SHA-256 `e6a7732f4af8fd390d93bd9ce5ba1d6ee2cd3771879b539e51c8db1155e52d28`
and `42f30820fdb4a8055e583ae8bce1ab134894d444453f0dd68b6f9b6bc614b2a4`,
respectively. [Maintained REL function writer](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=io1/reldmp.lisp&ln=220-231)

**Run identity.** Xvfb session `d23-public`, generation 1, booted a private
copy of the public 269,562,880-byte System 303-0 distribution disk. The base and
private start SHA-256 was `4e2ddb91e0f71b70fcc80aff1a8484594251f4765d7f94a5b429b64cca136a00`.
After shutdown the base retained that digest. The private disk now hashed to
`bb16e46ad81decfe1efe691d36b6aa4ce3fd4ffb82474365de3520989d397cb5`,
the *starting* digest in the July session. A byte comparison found all 444
changed bytes in 1,024-byte block 1, which was zero throughout after this run.
Both usim and Xvfb exited with status 0. The final 6,627-byte run record
(SHA-256 `340ce812cad29adf44746970d44f80b6c6d36deb7604766506d1bc93dee35a61`)
records `forced_stop=false` and `state_may_be_incomplete=false`.
[Public distribution disk](https://tumbleweed.nu/system-303-0-release/disk-sys-303-0.img.gz)

| Input or runtime witness | Identity for this run |
| --- | --- |
| Emulator | Upstream usim `330d8248ec2e12af071e287920e681600f75df9ffd854aada5f8a64c9adad64d`, compiled with the local Chaos FILE backend, GCC 14.4.0 and SDL 3.4.18 in release mode. Both `usim_sha256_at_start` and `usim_sha256_at_exec` in the run record equal `c1fbc3d7fe0122a9cd76988897f01703030354701db67be360aebd23ad9b946f`. |
| System | Source archive for `4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91`. Private tree SHA-256 at copy and start `d4be27063996748b155ed64c55317fe252db96c3f153de0f9f4fcdda36827ac7`. |
| Site | Source archive for `8f717978b458b40adf1e238aaf177f5bc54ef46881268e03b787ba57b0d30a0e`. Private tree at copy and start `748caf4149849687e01860aab3e27f5ec15e3259b22595b3c6cb1c03a26a6b4b`. |
| Chaos | Source archive for `db2953fde68d726a605d1d1699bab6c926ef252bd4991f692bae6ee5a634764e`. Private tree at copy and start `d596d67fe8ba1fcb9b6473e2a07dedd9be40730a52cf342dab4d6d976665e13a`. |
| Private machine files | `promh.mcr` `2c667f99f014a7130a55b255d31df02588d9396beace78abfe9325269e4ff3e6`, `promh.sym` `e9e3dd6a541511dd9541ae96b99dae19cb185d8b79fa09959f21fa52224f233d`, `ucadr.sym` `9071decf16fa8f11d7970c4662db0d6e95600fe43ec86ac41c77b37dbd7caa2a`. |
| Host harness | Repository Python harness, Python 3.14.8, Xvfb 21.1.24, xdotool 4.20260303.1 and ImageMagick 7.1.2-35 from Nix. The archive layout had no Fossil checkout databases. Current and copy-time revision fields in the run record are null. |

The 768 × 963 private captures include `0016-outfile-result` (PNG
`afb501f69b775b7eea82535a008f1aac2e87e41ff34e14acdf65d99e6605cdaa`,
RGB `a3fbb546d2370d442792096d74476be0419783910835501c694024c9532d4da6`)
and `0018-compiler-result` (PNG
`29740d9e7d5059d2bce2b1a299cde705a140c5b01abeba99ed5550f778613780`,
RGB `159a9566bab0e2e9bb509905f880e14c2315b5e1b95df3da7fd335ce21f1a8f7`).
They include the login dialogue or debugger history. The call results and file
identities above supply the evidence without publishing either full screen.

## Paired System 303 compilation and REL load

On December 6, 2026, a private System 303-0 guest produced an ordinary QFASL and
two REL variants from the same 115-byte source. Both formats retained the same
six instruction halfwords and the local-variable map. The ordinary binary
loaded in the stock band. The REL writer required a corrected package handoff
and an explicit file association. The REL loader also needed an explicit area
mapping before it could install and run the function.

```lisp
;;; -*- Mode:LISP; Package:USER; Base:10.; Readtable:T -*-
(defun d23-pair () (let ((x '(d23-tag 7))) (list x x)))
```

### Source comparison

The pinned Fossil raw files, public harness copies and private guest-visible
copies matched byte for byte. The resident functions recorded
`SYS: SYS; QCFILE` and `SYS: IO1; RELDMP` as their source pathnames. The exact revisions used to build those resident functions remain unknown. The
guest's failure sequence supplies independent behavioral evidence.

| Source file in the private System tree | Bytes | SHA-256 |
| --- | ---: | --- |
| `sys/qcfile.lisp` (also `.325`) | 36,112 | `4b9d8970349ef9c3339d94f99302df315d72650f752750d9f9eef01fd35dc290` |
| `io1/reldmp.lisp` (also `.15`) | 18,048 | `1c2682725b4131f35918688f4d364fbc2831b290b8d54244c18bd9694d91729a` |
| `io1/relld.lisp` (also `.14`) | 20,490 | `8f89c1d7df74123deea3a8fe0eca018f6a0a7308beef50aadfe74f0c89f35c2a` |

System 46's `qcfile.172` gets a file-group symbol via `FS:GET-FILE-SYMBOLS`.
Its REL writer uses symbolic provenance for the function store. The separate
special that the writer reads is already visible in both S46 files, with no
assignment to it in that compiler source. The maintained compiler switched to
generic pathnames and uses `FDEFINE-FILE-PATHNAME` for normal bookkeeping.
The maintained REL function writer still reads `QC-FILE-FILE-GROUP-SYMBOL`.
The REL branch also gives `COMPILE-STREAM` a NIL FASD stream, so the stream
compiler skips its file-property dump. The branch binds `QC-FILE-PACKAGE` to
NIL and never captures the effective reader package there. It then binds
`*PACKAGE*` to that NIL when calling the writer. The archived LM-3
`.307` uses `PACKAGE` at this last handoff, while `.321`, `.323`, `.324` and
`.325` use `*PACKAGE*`. In the maintained package implementation the old value
cell forwards to the new one. The spelling change supplies no package value.
[System 46 compiler](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm2/qcfile.172) ·
[System 46 REL writer](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/reldmp.6) ·
[Maintained compiler](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys/qcfile.lisp&ln=271-355) ·
[Maintained writer](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=io1/reldmp.lisp) ·
[Package value cells](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys/clpack.lisp&ln=12-17)

### Compiler profiles and artifacts

Use a raw `LOCAL-BRIDGE` pathname with directory `("d23pair")`, name `"pair"`
and type `"lisp"`. After accepting the guest date and using the [local
login](mit-cadr/cadr-computer-use-harness.md#loading-public-source-through-the-isolated-file-bridge),
select the output through a dynamic binding of `COMPILER::QC-FILE-REL-FORMAT`.
The fixture has a normal USER package attribute and no `:FASL` override. Leave
the compile-in-core and compile-and-install flags NIL. In each failed profile,
the output path was private and no complete REL file was produced.

| Profile | Action and result |
| --- | --- |
| Resident compiler, normal defaults | `QC-FILE` with selector NIL produced `pair.qfasl`. With selector T it stopped in `DUMP-LAP-FSET` on the unbound file-group special. Binding that special to NIL and passing `"USER"` as the fifth QC-FILE argument still gave the NIL-package error when an internal read tried to resolve unqualified `T`. |
| Compiled package handoff repair | Copy just `QC-FILE` from the maintained file into a COMPILER-package helper named `D23-QC-FILE`. Replace its final REL `LET` with `(QFASL-REL:WRITE-REL-FILE OUTFILE (IF PACKAGE-SPEC (PKG-FIND-PACKAGE PACKAGE-SPEC) *PACKAGE*))`. At this point the file's attribute bindings are still in force. Build and install the helper with `QC-FILE-LOAD` using an ordinary QFASL output pathname. With the file-group special dynamically bound to NIL and the default package, the helper wrote `pair.rel` through the resident REL dumper. |
| Historical symbol association adapted to the maintained compiler | With the same compiled helper, bind the file-group special to the USER symbol `D23-PAIR-FILE` and pass `"USER"` explicitly. It wrote `symbol-assoc.rel`. Supplying the actual generic pathname object instead stopped in `AREA-SECTION` on the unbound `QFASL-REL::FASL-CONSTANTS-AREA`. That test reached the object dumper before the writer opened the output. |
| Source-loaded package handoff repair | Cold-boot, load the helper Lisp source directly, and repeat the NIL-association compile. The helper's function object was a cons. The resulting `pair-source.rel` matched `pair.rel` byte for byte. |

These are private experimental repairs informed by the historical source. The 4,005-byte helper `qcfix.lisp` had SHA-256
`db105de824ae945f1a9286f3112d5d18328427befe4418a74b0953a2f77e79b3`.

| Private FILE bridge artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| `pair.lisp` | 115 | `1aa3cbe193874dc7827a37a0f5e4e6b277060030814e7e24c6afcab25d46adb3` |
| `pair.qfasl` | 574 | `e184c89cc379446c17c8bc3ff312e2962a0ddbc9f69093e131119d39ce2cd19e` |
| `pair.rel` and `pair-source.rel` | 204 each | `9bfed49699fa2dcbfa5f6fba0b5ad897abae20c308844589d935611d5a064526` |
| `symbol-assoc.rel` | 214 | `8880eb35f62749060a08fc9b96d83c98e354fb324aa90ebbef16477464db169b` |

### Read-only comparison

The host inventory used `inventory-cadr-qfasl.py --profile system303` for the
ordinary file and the session-local `inspect-pair.py` walker for REL. Both walked
little-endian 16-bit units without interning symbols in the guest or running
loader actions. The REL walker checked the dictionary length, section spans,
reference bounds and both terminators. Its `structure.txt` comparison has
SHA-256 `f924680bd3cd75b4f0202ed364b8f636116ccec0ba922ae3c1392cd757b16727`.

- Ordinary QFASL consumed all 287 halfwords. Its top-level offsets were 2
  (`FILE-PROPERTY-LIST`), 208 (`FUNCTION-HEADER`), 215 (`FRAME`), 280
  (`STOREIN-FUNCTION-CELL`), 284 (`FUNCTION-END`), 285 (`END-OF-WHACK`) and 286
  (`END-OF-FILE`). The leading property list includes compile data, source file
  identity, readtable, numeric base and package. The frame has nine boxed and
  three unboxed words. It names `D23-PAIR`, `D23-TAG`, `LIST`, `LOCAL-MAP`
  and `X`.
- Both REL variants use version 1 and package USER. The ordered symbol entries
  are `D23-PAIR`, `D23-TAG`, `LIST`, `COMPILER::LOCAL-MAP`, `X` and the
  association (`NIL` or `D23-PAIR-FILE`). Only `LOCAL-MAP` carries the serialized
  package prefix `COMPILER`. The dictionary entries, as (length in words, area
  code, kind), are (24, 0, synthetic symbol slots), (3, 0, list), (12, 0,
  structure) and (7, 4, list). The two variants differ only in the last
  symbol's encoded name. The data sections are identical.
- Section 1 contains exactly one code-2 function store. Its three words point
  to section 0 offset 0, section 2 offset 0 and section 0 offset 20. In the
  frame, offsets 2, 6, 7 and 8 refer to `D23-PAIR`, the literal list at section 3
  offset 0, the `LIST` cell at section 0 offset 10, and the local map at
  section 3 offset 2. The literal list is `(D23-TAG 7)`, and the local map
  refers to the symbol `X`. This stream has no references to a future
  section-1 evaluation result and no separate property-list command.
- The REL frame header also divides nine boxed words from three unboxed words.
  Both encodings carry the exact same raw halfwords at the end of the frame
  (`4406 f740 8007 4540 c540 0000`, hexadecimal). The 204-byte REL has the
  REL stop at halfword 100 and ordinary QFASL EOF at 101. The 214-byte variant
  has them at 105 and 106.

### Loader profiles

- **Stock ordinary.** In generation 2, `FBOUNDP` was NIL before `LOAD` of
  `pair.qfasl`. The ordinary loader returned the pathname. Calling the function
  returned `((D23-TAG 7) (D23-TAG 7))`. The two inner lists were `EQ`, and
  the tag was `EQ` to the Listener's USER symbol.
- **Stock REL.** Remove the ordinary function binding, then run
  `(SI:FASLOAD D23-R)`, where `D23-R` is the raw pathname of `pair.rel`.
  `FASL-OP-REL-FILE` reached `REL-LOAD-STREAM`, which stopped while populating
  the area vector on unbound `QFASL-REL::FASL-CONSTANTS-AREA`, before reading
  the REL commands. The resident area list has eight entries. Slots 0–4 were
  bound, slots 5 and 6 both named the unbound constants area, and slot 7 named
  the unbound `QFASL-REL::DEBUG-INFO-AREA`. The function remained unbound.
- **REL with area aliases.** An undeclared Listener `LET` of the two names
  did not supply the values to the loader. In the private guest, `SETQ` the
  constants name to `WORKING-STORAGE-AREA` and the debug name to
  `SI::DEBUG-INFO-AREA`. This supplied vector `(38 37 35 32 33 32 32 43)`
  in decimal. The same load then trapped on a write to read-only memory in
  `SIMPLE-MAKE-ARRAY`, called by `ALLOC-SPACE-IN-AREA` for the length-three
  section-1 array in area 38, `MACRO-COMPILED-PROGRAM`.
- **REL with area aliases and slot 0 remapped.** Keep the two globals and
  dynamically replace the first element of `QFASL-REL::AREA-CODE-LIST` with
  the symbol `WORKING-STORAGE-AREA` around `SI:FASLOAD`. This also places the
  section-2 frame in area 32. With residual ordinary-file provenance present,
  declining the definition prompt still let `FASLOAD` return a pathname
  without installing the function. After removing that scratch provenance,
  the load installed the function and reachability of the ordinary EOF was
  confirmed by successful return. The call returned the same list and both
  `EQ` checks as the ordinary binary. The relocated frame had nine boxed
  and twelve total words. Its name, literal and local map were readable at
  offsets 2, 6 and 8.
- **Independent cold load and symbol association.** In generation 3 the
  function cell and source property were both absent before loading the same
  `pair.rel` with the last mapping. It returned the same values and frame
  sizes at a different FEF address (6,348,388 vs. 6,351,867, decimal). Then
  remove the function and source property, load `symbol-assoc.rel` with the
  same mapping, and invoke it. The call gave the same sharing and tag checks.
  The function's `:SOURCE-FILE-NAME` property was `D23-PAIR-FILE`.

The remap is specific to this probe. The decoded file uses area codes 0 and 4.
It does not test placement for writer code 8, fixups to section-1 evaluation
results, or a nonterminal ordinary group after the REL stop.
[Maintained allocation and relocation](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=io1/relld.lisp&ln=297-456)

### Private run record

Session `d23-paired-20261206` used Xvfb and System 303-0, ZWEI 129.0 and
microcode 323. Generation 1 was a fresh disk copy. Generations 2 and 3
cold-booted the same private disk with no saved-state resume. The public
269,562,880-byte distribution disk and generation-1 start hash were
`4e2ddb91e0f71b70fcc80aff1a8484594251f4765d7f94a5b429b64cca136a00`.
The private disk at the start of generations 2 and 3 and after final stop
hashed to `bb16e46ad81decfe1efe691d36b6aa4ce3fd4ffb82474365de3520989d397cb5`.
All three stops recorded `forced_stop=false`, `state_may_be_incomplete=false`,
exit status 0 for both processes and an unchanged public disk.

The [earlier d23-public identity table](#a-complete-ship-inspection-through-the-local-file-bridge)
gives the same public archive check-ins, private System/site/Chaos tree
hashes, private PROM and symbol-file hashes, and Nix tool versions used here.
Each was checked against the three run records. The private source copy was made
at 15:30:49 Eastern and the three copy-time tree digests matched all start digests.
The public and private revision fields are null in the harness records because
these are archive trees. The compiler and REL reader/writer files were also
checked individually against the pinned Fossil raw files. Both
`usim_sha256_at_start` and `usim_sha256_at_exec` were
`c1fbc3d7fe0122a9cd76988897f01703030354701db67be360aebd23ad9b946f`
in all runs. The latter comes from the run state. The executable harness copy
matched `scripts/cadr-computer-use.py` at SHA-256
`3b11f7a13557a3a95a9da4e566a47b3dc05647d202ac63f11f7a640c1b75e5cd`.
The host manifest SHA-256 was
`3adae999bbe420182f22adc2499fcc82449a46eaf580a362de9c0e718fa6b37d`.

The chronological input log `actions.log` has SHA-256
`6ebfffcdc6bc0bf508620c4ec58be2621db095565c042f5ba7a39eb2fd5fb293`.
The final `run.json` has SHA-256
`c2172d80267928ac9b72de42f5af035c8b06a4e18c4cf7d45850c55b10f7f609`.
The following 768 × 963 private terminal captures identify the visible results.
They include prior account dialogue or unrelated debugger text. The narrow
transcriptions and artifact observations supply the evidence here, and the raw
screens have not undergone a publication review.

| Generation and capture | PNG SHA-256 | RGB SHA-256 |
| --- | --- | --- |
| 1, `0008-stock-result` | `1dd995db390ba6fd54a4824f3da762bd0dcbe1c25855082197deb031de51365a` | `db5dab7c07a416fe8ce74f28dc9c443e1c882e411fcaaa6472221caa90785fc0` |
| 1, `0010-explicit-result` | `60e90e025be64b83e9808cfe8bf79f7c59f5c292a95e131d32ab555e18065389` | `a695f74999c15917419b2a3c5b6cccf8553fc5d05ff09ad2be3af297a14f58b1` |
| 2, `0014-repair-nil` | `fd6b5c35e10fe4c3a9fd66f118535a99e8e19d4487469208fba88c41c7319eba` | `23cfca765f19f0a4d43fad57ed1656d2c634951dc77f8ef2d88e7e2a4e42161e` |
| 2, `0015-path-assoc` | `7c6d78b99fde9366c47253603126b23481c543a0d2c76de29d571e8d5368a6ba` | `b0ec41a95ddb007e5cf8e871b80634d4f51b2f8ea9fb7fdcb3e87d5ebc821990` |
| 2, `0016-ordinary-loaded` | `65460c869b1ab6c1a21a0b2509b2bccbd276bf38f1839ea06a4afbe2c034bca2` | `3208a5b54e9ee41db6ca301cff0b22ed22fe148b3a1444b4cd93b3cb7a669ac6` |
| 2, `0017-stock-loader` | `8baac0544a7dbc556f2308cfd7b06251a46c52aeeccde81478e99a9ccfc1b719` | `784c5d60a9592076d55ad1119707de1dfbc113a41d72e80b33abf86f19dc6303` |
| 2, `0019-area-globals` | `18402e0562e9f0f58a66a2d45fd5ff5ea01d1b850269af2b1ebe5e1a0f99ac6c` | `8f92aba31421d3eab849e250299ff3d077823db957b3911417df61b54b67ae60` |
| 2, `0022-rel-witness` | `b4b8962f0fa8dc2b03c8a940098d6159ced4d5bf4934ad92fcdca3ff09483326` | `dc32f4d942eb11ca86b40f9ffac07d3b37034156d05d6c33b3b2d807af972c21` |
| 3, `0024-source-writer` | `e97df8bc7c4f25f21ac7615a915fd81006e92a8f47469ff6a3f041475d311135` | `7386ab3e264b983ccf2e6bab0ce08ddce0842cbb3269bfc9a5056f230f82175d` |
| 3, `0025-cold-rel` | `b39589adfdb31a64f30cdc50a1e39349b3ac99b40152048ca0aa27f04fb595bc` | `8c9621a93bd5b0f14424771c1b386bce118d4e600765fa603507144048f17b17` |
| 3, `0028-symbol-invoked` | `71eb0b56119af1cc12ee732e4fee2d0d1bbab3666bb2b9b1f773a91958ec105f` | `77103a8e3022da45a3901662e2d662e529734e9976c41288c8170dc072e9733a` |

## Empirical QFASL recovery: the CADR fonts

The repository's [compiled CADR font recovery](mit-cadr/compiled-qfasl-font-recovery.md)
is a concrete counterexample to the claim that every compiled file must be run. All
19 reviewed public font QFASLs use a closed 14-operation subset consisting of name,
number, list, array, table, initialization, and termination operations. None uses
evaluation, application, compiled-function construction, relocation, or microcode
linkage.

[`extract-cadr-qfasl-fonts.py`](../scripts/extract-cadr-qfasl-fonts.py) implements
only that observed subset, verifies a closed input manifest, validates the exact
runtime `FONT` object shape, and rejects every other opcode. It recovers usable BDF,
normalized JSON, and raster specimen sheets without running Lisp. Those are complete
exports of the serialized runtime bitmap objects, but they are not the missing
authoring files from which those objects were produced.

This pattern generalizes carefully: one may recover an asset or data structure when
the encountered operations and target object schema are both understood. It does
not justify treating arbitrary QFASL as inert data.

## Genera L-BIN

### Version-5 command encoding

The inspected L-BIN definitions say each command is a 16-bit word. The high four
bits select a main dispatch and the low 12 bits carry an immediate operand. One
high-field value escapes into a larger command table. Format version `5` is current
in these sources; the loader accepts version 4 directly, offers a condition/restart
path for obsolete version 3, and rejects other unsupported versions.

There are 55 named definitions: 12 immediate operations, including the command
escape, and 43 escaped command operations.

### Complete immediate inventory

| Operation | Function |
| --- | --- |
| `NUMBER-IMMEDIATE` | Decode a sign-extended small integer from the immediate field |
| `TABLE-FETCH-IMMEDIATE` | Refer to a nearby object-table entry |
| `STRING-IMMEDIATE` | Construct a short immediate-length string |
| `LIST-IMMEDIATE`, `LIST*-IMMEDIATE` | Construct short proper or dotted lists |
| `ARRAY` | Construct an array whose short size is carried immediately |
| `DEFCONST`, `DEFVAR` | Encode short defining forms/effects |
| `MAKE-INSTANCE-IMMEDIATE` | Reconstruct an instance from a flavor name and short init plist |
| `EMBEDDED-CONSTANT-IMMEDIATE` | Refer to a tagged constant embedded in an Ivory compiled function |
| `INITIALIZE-LIST-IMMEDIATE` | Initialize a short list payload |
| `COMMAND-IMMEDIATE` | Escape the low 12 bits into the command dispatch table |

### Complete escaped-command inventory

| Role | Count | Operations |
| --- | ---: | --- |
| Framing and file metadata | 4 | `FORM`, `EOF`, `FILE-ATTRIBUTE-LIST`, `FORMAT-VERSION` |
| Object table | 6 | `TABLE-FETCH`, `TABLE-STORE`, `TABLE-FETCH-MEDIUM`, `TABLE-FETCH-LARGE`, `TABLE-STORE-INITIALIZER`, `INITIALIZE-LIST` |
| Names, packages, and strings | 6 | `SYMBOL`, `PACKAGE-SYMBOL`, `PACKAGE`, `STRING`, `CHARACTER-STYLE`, `CHARACTER-SET` |
| Lists and arrays | 8 | `LIST`, `LIST*`, `INITIALIZE-ARRAY`, `INITIALIZE-NUMERIC-ARRAY`, `INITIALIZE-AND-RETURN-ARRAY`, `INITIALIZE-AND-RETURN-NUMERIC-ARRAY`, `CONVERT-ARRAY-TO-FLOATING`, `SMALL-CHARACTER` |
| Numbers and characters | 11 | `INTEGER`, `NEGATIVE-INTEGER`, `RATIO`, `FLOAT`, `NEGATIVE-FLOAT`, `CHARACTER`, `EXTENDED-NUMBER`, `32-BIT-FIXNUM`, `IEEE-SINGLE-FLOAT`, `IEEE-DOUBLE-FLOAT`, `COMPLEX` |
| Definitions and locations | 5 | `VALUE-CELL-LOCATION`, `FDEFINITION-LOCATION`, `FDEFINE`, `SETQ`, `PUTPROP` |
| Compiled representation | 3 | `L-COMPILED-FUNCTION`, `I-COMPILED-FUNCTION`, `NATIVE-INSTRUCTION` |

The table records both 3600-family “L” and Ivory “I” compiled functions. Their load
and disassembly paths are architecture-conditional; the wrong machine family does
not silently reinterpret the code. Styles and character sets in the command
language also show that L-BIN can serialize more than executable functions.

### Loading effects

The L-BIN loader evaluates a `FORM`, installs definitions through `FDEFINE`, sets
variables through `SETQ`, changes property lists through `PUTPROP`, interns or looks
up packages and symbols, creates arrays and instances, and constructs compiled
functions. The file-attribute list can change source-path metadata used for
definition records. As with QFASL, loading is an operation with effects in the
current Lisp world, not archive extraction.

## `UNBIN`

The inspected interfaces are:

```lisp
(unbin-file file &optional outfile)
(unbin-file-to-stream file)
```

`UNBIN-FILE` defaults its textual output to type `UNBIN`. It prints a `FORM` as a
synthetic `(**EVAL** form)` marker and disassembles architecture-appropriate compiled
functions. It consumes but deliberately does not reproduce the actual installing
effects of `FDEFINE`, `SETQ`, and `PUTPROP` as executable forms.

That makes the output safer to read, not proof that the inspector is a pure byte
parser. `UNBIN` shares loader routines for arrays and compiled functions, constructs
objects, interns bookkeeping symbols, looks up packages, character styles, and
character sets, and creates symbolic `MAKE-INSTANCE` descriptions. It should be run
on untrusted media only in an isolated, disposable world with no useful network or
writable preservation input attached.

The same source-recovery limits apply as with UNFASL. Disassembly can preserve the
effect of instruction sequences for the original architecture. It does not recover
the exact Lisp forms, macros, declarations, or comments that led the compiler to
emit them.

## Similar names that are different systems

| Name | Inspected role | Relationship to compiled Lisp |
| --- | --- | --- |
| `L-BIN` | Genera compiled-file dumper, loader, and `UNBIN` disassembler | The relevant Genera compiled-object format in this dossier |
| `SYS:BIN` | Separate string/object serializer with 12 opcodes for simple, run-length, 16-bit, general, and displaced strings plus fixnums, symbols, styles, `NIL`, keywords, and ratios | General binary object/string transport, not the L-BIN compiler loader |
| Zmail `KBIN` | Mail-store buffer, dump, load, and tracing subsystem | Application data persistence, not a compiled Lisp dialect |
| `C+LISP-SUPPORT` | Distribution name for the embedding/RPC `OCTET-STRUCTURE` facility | Interoperability support, not a compiled-object format |

The prior grouped catalog row that placed all four names beside QFASL was therefore
too broad. Future application dossiers should cover `SYS:BIN` with data interchange,
`KBIN` with Zmail storage, and `C+LISP-SUPPORT` with embedding/RPC rather than
claiming a common compiled-file lineage.

The [D08 ZMail and mail-composition specification](zmail-and-mail-composition-reimplementation-specification.md#mail-file-and-persistence-contracts)
now owns KBIN's application-level buffer registration, capability, host-recognition,
reparse/upgrade boundary and licensed-oracle tests. It deliberately reserves exact
KBIN bytes, so this correction does not turn KBIN into a closed compiled-object or
redistributable-format claim.

### Stock Genera serializer byte tests

The stock Open Genera 8.5 Listener wrote the following files through `BIN::WITH-CHARACTER-DUMPER` on an `(UNSIGNED-BYTE 8)` output stream. Each case closed the file, reopened it for successive `READ-BYTE` calls, then reopened it with the original character loader. The private NFS peer retained the same octets. The generated data came from synthetic Lisp values. All integer inputs and decoded lengths below are decimal.

| Object or string | Octets in file (hex) | Guest readback |
| --- | --- | --- |
| Simple string `"ABC"` | `00 03 41 42 43` | `"ABC"` |
| `NIL` | `10` | `NIL` |
| `:XY` | `14 02 58 59` | `:XY` |
| `CL:CAR` | `0C 04 4C 49 53 50 03 43 41 52` | `CAR` (the package field spells `LISP`) |
| 0 | `08 00` | 0 |
| 4660 | `48 34 12` | 4660 |
| −4660 via `:DUMP-FIXNUM` | `4A 34 12` | −4660 |
| 1193046 | `88 56 34 12` | 1193046 |
| 305419896 | `C8 78 56 34 12` | 305419896 |
| One A in a `CHARACTER` array | `02 01 00 01 00 41` | `"A"` |
| 255 As in a `CHARACTER` array | `02 FF 00 FF 00`, then 255 copies of `41` | Length 255 |
| 256 As in a `CHARACTER` array | `42 00 01 00 FF 00`, then 255 copies of `41`, then `01 00 41` | Length 256 |

The object writer rejected −4660 and 1/2 with `SYS:WRONG-TYPE-DATUM` in `BIN:DEFAULT-CHARACTER-DUMP-OBJECT`. Calling `:DUMP-FIXNUM` directly encoded −4660 successfully. Calling `:DUMP-RATIO` directly reached `BIN:INTEGER-BYTES`, which rejected 1/2 with the same condition class. The aborted output opens left no completed binary file for those three cases. These observations distinguish a reachable negative-number encoding from the default writer's accepted input domain.

The two long arrays expose the run-count convention. One run of 255 characters carries count `FF`. The next character starts a second run with count `01` and type index `00`. The dimensions of the two arrays also show the transition from one length octet to two. The released source's run diagram labels the count as length minus one, while the method body and guest bytes agree on the literal count. [Conformance rules and remaining cases](compiled-objects-qfasl-relocation-and-unfasl-reimplementation-specification.md#stock-genera-serializer-conformance)

**Reproduction.** Session `stock-bin-byte-20261206`, generation 5, used a fresh stock world with the harness's private application-media option. Log in as `LISP-MACHINE` on `DIS-EMB-HOST` without an init file, disable More processing and evaluate the cases in the Listener. Use `:DUMP-STRING` and `:LOAD-STRING` for strings. Use the default object writer for NIL, the keyword, CAR, zero and 4660. Use `:DUMP-FIXNUM` for the remaining successful integers and the default object reader for all scalar cases. Read back the ASCII, positive and negative files in the Listener after the batch. Generation 1 independently wrote and read the five ASCII octets. Their file SHA-256 was `97f905ba0270ecfffc47359f0d8483be3b77a51932695a35886a02443982944c`. The 260- and 264-byte run files had SHA-256 `f53829e00b83c8695255f10a99b774b9d9b8a837970c8f68452cebed5e27fc0e` and `9bdcadcbcebf682053992606260eead095bcca2f778fe23c2a244ab470a9d801`.

### Runtime provenance for the serializer and tutorial arithmetic

Generations 3 and 4 used the two compiled LSQ tutorial stages on the CLIM increment. Generation 5 returned to the stock parent. Each cold boot used Bubblewrap filesystem, process and network isolation, a private TAP with no external route, a read-only release export and the session's writable work export. All three used the main window `Genera on DIS-LOCAL-HOST`, ID 4194310, 1200 × 900 at (72,55). The guest data files establish the byte and numerical results. Listener captures remain private pending image review. [Tutorial arithmetic and inputs](genera/clim-demonstrations-and-tutorial-reimplementation-specification.md#least-squares-coefficients-and-failure-state)

| Generation and capture | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | --- |
| 1, `0001-stock-first` | `8e791fcb4fec39ee41bdc86b4676258f80588bf22b46399ebb649eee0fa02699` | `7c530ca2e742cd953cb13bc1f7177727f5f0ad918dae62d4731dbea9082eb82d` |
| 3, `0005-1-result` | `1ede3b4dfd317b74ce49194d31496900668fef9ef545270a5dd614bb9111db9c` | `709c8cef06e475618aeb3a78824fc78c23e758d45ed138011aea490e5389fc0f` |
| 4, `0006-2-result` | `2bd976382243042697a1282870edb941bde0f4492cf868e2ae13d0fb0e497700` | `be0b03fcad2e2afcfd5efd8979498371c79ee888e4e853296905b70fe831dd14` |
| 5, `0008-stock-file-readback` | `4a1f411371f000c3bbb0b1d537c3cd6c792e6445a73f38e8d5e7339cdbd33065` | `4d6b21054b2ff9e511a3747deaf69602e35816304ff2fbc7384ce98f36d8ec98` |

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| Open Genera 2.0 archive | 206,213,430 | `89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e` |
| Stock VLOD, base and private | 54,804,480 | `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` |
| VLM debugger, base and private | 346,880 | `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| VLM executable | 1,533,760 | `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7` |
| Interface preload | 15,248 | `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7` |
| X compatibility preload | 21,280 | `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1` |
| RFC 868 responder | 10,032 | `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb` |
| Runtime configuration | 285 | `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086` |
| `sys.sct/bin/string-defs.lisp.~9~` | 16,753 | `1eb8ffd09b82ed5eb499ee31337afb22ce3468186ff3b14afa79467e37c5b1fe` |
| `sys.sct/bin/string-dump.lisp.~8~` | 33,064 | `8d167ef8ab71676e455743e6106731fcefee07aadeaf379895d518db1b12c902` |
| `sys.sct/bin/string-load.lisp.~9~` | 50,214 | `45387025f4652218f1c5fc0c2f06a911bba9281df7fd77f5fa641a45f412d0fd` |

Guix 1.5.0 ran Python 3.11.14 with manifest SHA-256 `3adae999bbe420182f22adc2499fcc82449a46eaf580a362de9c0e718fa6b37d` and Guix channel commit `230aa373f315f247852ee07dff34146e9b480aec`. The ordered intent/outcome logs for generations 3, 4 and 5 have SHA-256 `e099dd1e83309c10b2968830ce6264d50947880748b9a7e6ea6b5963346df41b`, `b65f267e356bb72e1827cdaa58d691340dc4c39aa3addb09ca82d82acd4f0c40`, `2a052e9f358db73da4ef6f3a0c5e4aec64831054c0e0724eb33b197b2f162702`, respectively. Each recorded the shutdown prompt, confirmation sent and accepted, cleanup progress, then a forced stop after the confirmed stall. Launcher exit was 137 and Xvfb exit was 0. The harness marked state potentially incomplete. Generation 1 used a shorter stop timeout and recorded cleanup progress and forced fallback without confirmed acceptance. All four private world hashes matched at start and stop. In-guest Save World and checkpoint status remain unknown.

## Practical recovery model

### Recoverable at high confidence

- a documented, closed data-only opcode subset;
- exact scalar, list, string, array, and named-structure contents when the runtime
  schema is known;
- package and symbol spelling carried by the file;
- function-region boundaries and architecture-specific instruction streams;
- explicit source pathname or file-attribute metadata still present in the artifact;
- explicit load-time forms, with the warning that their subforms may already be
  compiler-generated or macro-expanded.

### Recoverable only as a semantic reconstruction

- control-flow graphs and pseudo-code inferred from machine instructions;
- approximate Lisp expressions reconstructed from calls, branches, constants, and
  stack/dataflow analysis;
- definition relationships inferred from cell stores and linkage records;
- data types inferred from operations or runtime conventions rather than preserved
  source declarations.

### Not recoverable in general

- comments, whitespace, and editorial layout;
- the exact macro calls and reader syntax used by the author;
- names or abstractions erased by optimization;
- dead source that produced no serialized effect;
- a unique original program when multiple programs compile to the same result.

## Inspecting a compiled file before loading it

From the checkout, run the [QFASL inventory reader](../scripts/inventory-cadr-qfasl.py) on a preserved file. It detects little-endian 16-bit storage or ITS evacuated PDP-10 storage, hashes the original bytes, then tries both release tables. For example:

```sh
python3 scripts/inventory-cadr-qfasl.py /path/to/src/lmdemo/lmdemo.qfasl
```

The public System 46 LMDEMO stream reaches its end at unit 4,808 under both tables. It contains 14 compiled frames, 14 function-cell stores and 23 EVAL operations. PICT reaches its end at 3,917 units with one padding unit, 22 frames and 10 EVAL operations. Both binaries use a common subset, so historical attribution comes from the source snapshot. The report counts the operations without calling EVAL or disassembling instructions embedded in a frame. [Independent inspection of the demo binaries](mit-cadr/software-areas-and-applications.md)

Using the releases pinned above, the System 46 profile reached END-OF-FILE on all 240 lowercase `*.qfasl` paths under `src/`. The System 303 profile reached it on all 84 unversioned `*.qfasl` paths in the maintained source tree. This includes data files such as 20VR and the CVPTS numeric-array encoding used in 10LEAF. A completed walk establishes group boundaries for the selected profile. Loadability, table-reference validity, and which release produced the file are separate questions. A REL escape, an unrecognized layout, a computed array initialization count, and incomplete input produce a diagnostic. `--profile system303` restricts the check when provenance identifies the release.

## Preservation procedure

For a newly found compiled artifact:

1. Hash it and identify the release and rights boundary before decoding.
2. Determine the dialect from provenance and version fields, not extension alone.
3. Inventory every encountered opcode before implementing effects.
4. Prefer a parser that never calls the historical evaluator, loader, package
   system, or compiled-function constructor.
5. Whitelist expected operation sequences and target schemas; reject everything
   else, including trailing data.
6. Separate exact serialized values from inferred pseudo-source in the output.
7. If the vendor inspector is required, use a disposable world with copied inputs,
   no credentials, no useful writable disks, and no network service.
8. Retain input checksum, tool revision, command, output checksum, and every warning
   needed to reproduce the result.

For licensed Genera artifacts, keep recovered code, data, and disassembly in ignored
local output. A tracked tool may describe how to perform an analysis without
committing the proprietary result.

## Open questions and deferred work

- **TODO:** Extend the [paired QFASL and REL probe](#paired-system-303-compilation-and-rel-load) with deferred section-1 fixups, a writer code-8 section, and a nonterminal ordinary group after the REL stop.
- **TODO:** Extend the [stock serializer byte tests](#stock-genera-serializer-byte-tests) to the remaining string and stream cases, and complete byte-level specifications for
  Zmail `KBIN` and embedding/RPC octet-structure facilities. D08 now specifies
  KBIN's application-level integration, while its licensed byte oracle remains open.
- **TODO:** A high-confidence compiled-function decompiler would require complete
  instruction semantics, control/dataflow recovery, and tests against known source;
  neither `UNFASL` nor `UNBIN` supplies that transformation.

## Artifact records

### Public System 46 files

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `src/lispm/qdefs.328` | 10,329 | `c61a3a6337906886182f0333690de79ea62482e24fb07e9e33c976568ec2130c` |
| `src/lispm/qfasl.283` | 29,575 | `8cf64af3a06dc2182444b9f6af2cd52f50cbf98f4cc60eabc8ac75adfcf24aeb` |
| `src/lmcons/unfasl.60` | 15,561 | `aabac9d4312a7e19dee8d4fcbddd9bf07e0eb733b0e226399419eedd52ed39dc` |

### Public System 303 files

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `cold/qdefs.lisp` | 12,041 | `d7236a1194492b50b4599163bfb4a6eddb0595419c620267ea72d1f33c78e632` |
| `sys/qfasl.lisp` | 45,184 | `14b8924ea809697df54ff2c5c9f12f0b3b7c0bd6ea0d476aac7e08403d38efc9` |
| `sys2/unfasl.lisp` | 23,197 | `f67c2efb7889a0e193e75ca014295bcde9f94b6eaa7891b6cb7a6ff52743c5e7` |
| `io1/reldmp.lisp` | 18,048 | `1c2682725b4131f35918688f4d364fbc2831b290b8d54244c18bd9694d91729a` |
| `io1/relld.lisp` | 20,490 | `8f89c1d7df74123deea3a8fe0eca018f6a0a7308beef50aadfe74f0c89f35c2a` |

### Licensed Genera files

The following are portable records of local licensed inputs; the source files and
their contents remain untracked.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `sys.sct/l-bin/defs.lisp.~97~` | 10,641 | `f1f25b75ec26e308fb4309f63620f7bd7d0ca598d0e05e73731cea7188ab61fd` |
| `sys.sct/l-bin/dump.lisp.~186~` | 38,936 | `a1131e0e5003be508c7ae23de4a81f110f77426ead8928e72a6b5bad29592478` |
| `sys.sct/l-bin/load.lisp.~310~` | 50,295 | `0edc78081aaebde6bbeef62096085ed87ae84f1f0ff017eae60893e4c1d48f3e` |
| `sys.sct/l-bin/unbin.lisp.~85~` | 15,783 | `a56824c724fca243196c71de233df67ef1e0b6ad6f1705d6c60be5a4483f9158` |

## Sources

- MIT System 46, pinned [`FASL-OPS` and group fields](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm/qdefs.328),
  [`QFASL` loader](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm/qfasl.283),
  [format documentation](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmdoc/fasld.1), and
  [early `UNFASL`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmcons/unfasl.60).
- LM-3 project, pinned System 303 [`FASL-OPS`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=cold%2Fqdefs.lisp),
  [`QFASL` loader](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys%2Fqfasl.lisp),
  [`QC-FILE`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys%2Fqcfile.lisp),
  [`UNFASL`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys2%2Funfasl.lisp),
  [REL dumper](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=io1%2Freldmp.lisp), and
  [REL loader](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=io1%2Frelld.lisp).
- Symbolics Genera 8.5 licensed source files recorded in the artifact table above,
  inspected locally on 2026-07-18; no proprietary source is reproduced here.
- Repository analyses, [compiled CADR font recovery](mit-cadr/compiled-qfasl-font-recovery.md)
  and [VLOD world-image format](genera/world-loads-and-vlod.md).

Last verified: 2026-07-18.
