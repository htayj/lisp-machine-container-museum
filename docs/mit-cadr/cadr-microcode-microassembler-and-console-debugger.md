---
type: Architecture Note
title: CADR microcode, microassembler, and console debugger
description: A source-grounded guide to the CADR microcode build pipeline, incremental microassembly, microload artifacts, and the complete release-bounded console-debugger interface.
tags: [mit-cadr, lm-3, microcode, microassembler, console-debugger, preservation]
timestamp: 2026-12-06T14:42:12-05:00
---

# CADR microcode, microassembler, and console debugger

The CADR engineering environment is a closed loop rather than three unrelated
utilities. Lisp source describes the processor's microprogram; the `CONS-LAP`
microassembler turns that source into control-, dispatch-, and A-memory images plus
symbols and error metadata; the microload writer packages those images for the CADR;
and the `CC` console uses the same register map and symbols to inspect, control, and
diagnose a second machine. The maintained LM-3 tree makes this relationship explicit:
the released `CADR` system consists of `CADR-MICRO-ASSEMBLER` and
`CADR-DEBUGGER`, while `UCODE` is a separate Make-System description for the
machine's microprogram.

The companion
[System 303 macroinstruction and microarchitecture reimplementation specification](cadr-macroinstruction-and-microarchitecture-reimplementation-specification.md)
is the normative contract for what the resulting 48-bit control-store words do and
for the 16-bit Lisp instructions interpreted by `UC-MACROCODE`. This page remains
the build, tooling, and operator dossier.

This is not a normal source-level debugger running inside the program it examines.
`CC` is a DDT-like hardware console on one Lisp machine for a separate CADR
*debuggee*. Depending on the release and configuration, it reaches that target through
the bus interface, a serial path, or Chaosnet. It can stop and reset the processor,
rewrite its memories and maps, patch microinstructions, alter its mode register, and
start scope loops. Those powers explain both its historical value and why opening a
window in the museum's single-machine harness would not constitute a meaningful or
safe runtime demonstration.

## Evidence boundary

The following sources preserve different stages of the toolchain’s development.

| Evidence | What it establishes | Important limit |
| --- | --- | --- |
| MIT CADR System 46 source at revision `8e978d7` | The monolithic `UCADR` microprogram, two-pass assembler, MCR/ULOAD writers, incremental image machinery, and an earlier `CC` command loop | The public snapshot is a historical file collection, not a reconstructed running System 46 band. Its `cc.516` file does not contain every later crash-analysis command. |
| Unlambda System 99 FILE partition | Directory-linked CC source, the ordered UCODE inputs, a version-322 error table and dated CADR patches | This 2006 filesystem copy preserves historical source and artifacts. No System 99 debugger or microload was run for this comparison. |
| LM-3 System 303 source at Fossil check-in `4df393c` | The split 23-module `UCODE` system, released component declarations, later console transport and crash-analysis layers, and the complete source-installed command surface audited below | Source presence does not prove that a configured second debuggee or its physical interfaces exist in the runnable museum environment. |
| Local System 303 load band | A runnable ordinary Lisp Machine environment under the CADR harness | It is the would-be *debugger host*, not an isolated second debuggee. No debug cable, synthetic peer, or reversible target-memory fixture has yet been established. |

The detailed command inventory is therefore source-complete for the maintained
System 303 files named by the `CADR-DEBUGGER` system declaration. It also calls out
the observable System 46 differences. It does not claim every personal diagnostic
function in every historical file revision, and it leaves the hardware test programs
to [CADR diagnostics, checkout, and hardware tools](cadr-diagnostics-checkout-and-hardware-tools.md).

## The released system composition

System 303 declares the top-level `CADR` system as two components:

- `CADR-MICRO-ASSEMBLER`, in package `MICRO-ASSEMBLER` with nicknames `UA` and
  `MICRO-ASSEMBLER`, compiles `CADRLP`, `CDMP`, `QWMCR`, `FREAD`, and `USYMLD`
  after reading the common register, microinstruction, and assembler symbol
  definitions from `QCOM`, `DEFMIC`, and `CADSYM`;
- `CADR-DEBUGGER`, in package `CADR` with nickname `CC`, loads the console and
  QF remote-object machinery together with symbol loading, low-level access,
  diagnostic, disk, crash-analysis, patch-location, and salvage modules. It reads
  `CADREG` so the console and assembler agree on the processor's register-address
  space.

The separation is meaningful. The assembler can build and manipulate an image without
executing it. The console can load or compare a microcode image, select the symbol table
matching a debuggee's microcode version, and use those symbols to turn raw hardware
state into microinstruction names, Lisp objects, stack frames, and crash explanations.

The System 46 tree has the same architectural pieces but normally presents the main
microprogram as the 734,408-byte monolithic `src/lcadr/ucadr.694`. The maintained
System 303 `UCODE` declaration instead lets Make-System microassemble 23 ordered source
modules:

| Order | Module | Principal responsibility indicated by its name and source organization |
| ---: | --- | --- |
| 1 | `UC-PARAMETERS` | Global machine and assembly parameters; it must precede `UC-CADR`. |
| 2 | `UC-CADR` | Core CADR definitions and common microcode. |
| 3 | `UC-MACROCODE` | Macroinstruction interpreter. |
| 4 | `UC-CALL-RETURN` | Calling, return, and frame machinery. |
| 5 | `UC-STORAGE-ALLOCATION` | Allocation paths. |
| 6 | `UC-FCTNS` | General microcoded functions. |
| 7 | `UC-ARRAY` | Array operations. |
| 8 | `UC-LOGICAL` | Logical operations. |
| 9 | `UC-ARITH` | Arithmetic operations. |
| 10 | `UC-STRING` | String operations. |
| 11 | `UC-TRANSPORTER` | Data-type and garbage-collector transport. |
| 12 | `UC-STACK-CLOSURE` | Stack-closure support. |
| 13 | `UC-METER` | Microcode metering support. |
| 14 | `UC-HACKS` | Miscellaneous specialized routines. |
| 15 | `UC-TV` | Display operations. |
| 16 | `UC-TRACK-MOUSE` | Pointer tracking. |
| 17 | `UC-PAGE-FAULT` | Paging faults and recovery. |
| 18 | `UC-DISK` | Disk operations. |
| 19 | `UC-INTERRUPT` | Interrupt handling. |
| 20 | `UC-CHAOS` | Chaosnet support. |
| 21 | `UC-STACK-GROUPS` | Stack-group switching. |
| 22 | `UC-COLD-DISK` | Cold-start disk path. |
| 23 | `UC-MC` | Final microcompiler/microcode support layer. |

`UC-PUP` appears as a commented-out component. That is evidence of a contemplated or
older Pup layer, not evidence that the maintained System 303 `UCODE` build includes
it.

### Comparing the split sources with UCADR.694

The 23 maintained files contain 22,830 nonblank lines. Of these, 14,313 occur byte-for-byte somewhere in UCADR.694. For example, the stack-group module preserves a 199-line run starting at its line 94 and monolith line 16,298. Arithmetic preserves a 195-line run, but it also defines a ratio constructor absent from the monolith. The newer entry takes two stack arguments and writes the numerator and denominator into a newly allocated extended-number object. The comparison therefore exposes both source movement and a specific change in the machine operations available to Lisp. [Stack-group module](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=ucadr%2Fuc-stack-groups.lisp&ln=94-292) · [Ratio constructor](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=ucadr%2Fuc-arith.lisp&ln=1290-1317) · [System 46 monolith](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lcadr/ucadr.694)

Read the unsuffixed module files in the order above and concatenate their literal bytes. The result is 1,031,804 bytes, SHA-256 `92ce1c5e3560420422e85e917f171373dd871c67f8d702788a4c0069fc746eb8`. Split each input at LF only. For the nonblank counts, discard whitespace-only lines and count each remaining module occurrence once if the monolith contains that exact byte string. The longest run includes comments, whitespace and blank lines and must be contiguous in both inputs. The start columns are one-based line numbers. Shared lines can recur in unrelated routines, so these figures measure textual continuity only.

| Module | Nonblank | Exact lines found | Longest exact run | Module start | Monolith start |
| --- | ---: | ---: | ---: | ---: | ---: |
| UC-PARAMETERS | 2024 | 1469 | 80 | 363 | 267 |
| UC-CADR | 218 | 159 | 49 | 136 | 8271 |
| UC-MACROCODE | 718 | 546 | 82 | 4 | 2366 |
| UC-CALL-RETURN | 2838 | 1369 | 47 | 3008 | 8835 |
| UC-STORAGE-ALLOCATION | 1512 | 1215 | 182 | 380 | 3033 |
| UC-FCTNS | 2110 | 918 | 49 | 1334 | 7910 |
| UC-ARRAY | 1725 | 671 | 36 | 1105 | 7193 |
| UC-LOGICAL | 408 | 305 | 113 | 209 | 10302 |
| UC-ARITH | 3729 | 2900 | 195 | 646 | 9643 |
| UC-STRING | 326 | 156 | 26 | 265 | 10177 |
| UC-TRANSPORTER | 507 | 359 | 51 | 231 | 12935 |
| UC-STACK-CLOSURE | 697 | 86 | 3 | 250 | 7399 |
| UC-METER | 259 | 93 | 36 | 203 | 15268 |
| UC-HACKS | 705 | 592 | 87 | 641 | 9158 |
| UC-TV | 702 | 623 | 72 | 537 | 13702 |
| UC-TRACK-MOUSE | 300 | 26 | 2 | 127 | 6943 |
| UC-PAGE-FAULT | 1472 | 1015 | 83 | 1487 | 16122 |
| UC-DISK | 383 | 290 | 51 | 301 | 15619 |
| UC-INTERRUPT | 318 | 185 | 32 | 4 | 2584 |
| UC-CHAOS | 207 | 182 | 96 | 62 | 15890 |
| UC-STACK-GROUPS | 475 | 453 | 199 | 94 | 16298 |
| UC-COLD-DISK | 935 | 442 | 120 | 5 | 16709 |
| UC-MC | 262 | 259 | 108 | 109 | 5946 |

## How `CONS-LAP` represents microinstructions

Microcode source is Lisp data. An assembler symbol's value is itself a small
expression evaluated by `CONS-LAP-EVAL`; field names, instruction classes, addresses,
and composed byte specifications can consequently participate in the same symbolic
calculation. The fixed symbol vocabulary comes from `CADSYM`, while source files add
user symbols during an assembly.

The assembler recognizes four localities:

- `I-MEM` for control-memory microinstructions;
- `D-MEM` for dispatch-memory words;
- `A-MEM` for A-memory words and constants;
- `M-MEM` for the small M-memory view, whose hardware locations overlap the first
  part of A memory.

An instruction is built by composing symbolic fields. The major instruction contexts
are ALU, byte, jump, and dispatch. A supplied destination constrains the instruction
to a class that can write it; an I-memory address context implies a jump; a D-memory
context implies a dispatch; M- and A-memory sources together imply an ALU operation.
After composition, the assembler checks incompatible indicators, supplies defaults,
allocates constants, and applies CADR-specific transformations such as byte-field
rotation.

The source-level pseudo-operations fall into these complete functional families:

| Family | Forms or mechanisms | Effect |
| --- | --- | --- |
| Layout and symbols | bare labels, `LOCALITY`, `LOC`, `LOC-MODULO`, `DEF-DATA-FIELD`, `DEF-NEXT-FIELD`, `SET` | Select a memory, position its location counter, and define symbolic values or fields. |
| Dispatch construction | `START-DISPATCH`, `END-DISPATCH`, dispatch arms and constants | Allocate and populate aligned dispatch-memory blocks while connecting them to control-memory instructions. |
| Source generation | `REPEAT`, `IF`, `BEGIN-COMMENT`/`END-COMMENT` | Repeat or conditionally include assembly forms and deliberately ignore bounded regions. |
| Entrypoints and linkage | `MISC-INST-ENTRY`, `MC-LINKAGE`, `MC-LINKAGE-VALUE`, `MC-ENTRY-ADR`, `MISC-ENTRY-ADR` | Publish microcoded instruction entrypoints and allow later incremental modules to refer to earlier memory locations or values. |
| Errors and reserved locations | `ERROR-TABLE`, `MICRO-CODE-ILLEGAL-ENTRY-HERE` | Associate trap sites with error-table records and mark an intentionally illegal entry. |
| Field expressions | `FIELD`, `BYTE-FIELD`, `LISP-BYTE`, `ALL-BUT-LISP-BYTE`, `BYTE-MASK`, `BYTE-VALUE`, arithmetic composition, and `I-ARG` | Construct and position instruction fields and literal values. |
| OA modification | `OA-LOW-CONTEXT`, `OA-HI-CONTEXT` | Assemble a microinstruction as data suitable for the CADR's output-address mechanism, which modifies the following instruction. |

This table is complete at the language-family grain. `CADSYM` defines a much larger
machine-specific vocabulary of register, function-source, destination, ALU, jump,
dispatch, and byte-operation names; treating each symbolic field value as a separate
user command would obscure rather than describe the assembler language.

## The two passes

`CONS-LAP-SYSTEM` performs two passes over the ordered inputs.

1. Pass one assigns symbols and memory locations, allocates dispatch ranges, records
   linkage, and measures each module's control-memory extent. Only after layout does it
   set the M- and A-constant bases.
2. Pass two replays the sources from the initial state, evaluates each storage word,
   writes the I-, D-, and A-memory arrays, records entrypoints and error-table data,
   and verifies that the constant bases and memory limits remained consistent.

The assembler then stores the deduplicated M and A constant lists into A memory and
records the exact memory ranges contributed by the assembly. Errors retain the last
label and word offset, which gives an engineer a source-relative failure position
without a separate textual assembler listing.

The Make-System integration is more than a convenience wrapper. The
`:MICRO-ASSEMBLE` transformation collects all component pathnames and defers one
combined assembly until the system's files have been considered. It chooses the next
MCR version from the existing output, supports the fast reader declared by `UCODE`,
and preserves the ordered module boundary while producing one machine image.

## Outputs and preservation formats

The normal system build can write three mutually supporting artifacts:

| Artifact | Writer | Contents and purpose |
| --- | --- | --- |
| `MCR` | `WRITE-MCR-FILE` | The loadable microcode image: section 1 control memory, section 2 dispatch memory, section 3 main-memory microcode-symbol area, and section 4 A memory. An optional leading section-3 record identifies a base microcode version. |
| `SYM` | `WRITE-SYMBOL-TABLE-FILE` | Symbolic memory names and assembler state used by the console and incremental assembler. Negative record markers distinguish assembler state (`-4`), symbols (`-2`), and end of file (`-1`). |
| `TBL` and error-table output | `WRITE-TBL-FILE` and `WRITE-ERROR-TABLE` | Location/linkage information and the mapping from microcode trap points to Lisp error descriptions. |

MCR is a structured load image, not a serialized Lisp heap. Its writer emits words as
16-bit pieces. A control-memory word occupies four such pieces; A-memory words use two;
dispatch words include the value plus computed odd parity. The section-3 record points
to a page-aligned array of tagged fixnums containing the microcode entrypoint image.
This is why a debugger can load raw machine state and still recover symbolic meaning.

`CONS-DUMP-MEMORIES` provides a separate textual `ULOAD` path. It writes addressed
I-, D-, and A-memory records, the microcode-symbol area's origin and contents, and a
symbol list terminated by negative markers. It is a loader interchange artifact, not
an alternate source language and not a world snapshot.

For preservation, the source, MCR, SYM, TBL, and error table answer different
questions. The source explains intended behavior; the MCR preserves the executable
machine state; SYM makes it intelligible; and the table/error files connect that state
to entrypoints and failures. Keeping only the MCR would preserve effects but discard
much of the recoverable engineering vocabulary.

## Incremental microassembly

System 303's `USYMLD` layer treats the running microcode plus later assemblies as a
stack of modules. `ADD-ASSEMBLY` reads the current machine's microcode version,
assembles a source file against the previous assembler state, merges only its occupied
I-, D-, and A-memory locations into an in-memory `UCODE-IMAGE`, and records the
module's source, definitions, linkage table, symbols, entrypoints, and post-assembly
state.

The corresponding operations are:

| Operation | Meaning |
| --- | --- |
| `ADD-ASSEMBLY` | Assemble and merge a new module against the current image. A newer version of the same generic pathname first replaces the top module. |
| `DUMP-MODULE` | Write a QFASL whose loading reconstructs the module rather than rerunning its source assembly. It includes enough CADR register constants for the first user module. |
| `RELOAD-MODULE` | Recreate a dumped module, rejecting a mismatched base microcode version or predecessor-module chain. |
| `UNLOAD-MODULE` | Remove the top module from the loaded-machine view while retaining its image record. |
| `FLUSH-MODULE` | Remove the top module from both the loaded view and the image's module stack. |

Unload and flush are deliberately last-in, first-out: the source rejects removal of a
non-top module. This is a small linker's dependency rule embedded in the development
environment. The `MC-LINKAGE`, microcoded-instruction entry, and misc-instruction
mechanisms let a later module refer to stable meanings rather than baking in
unexplained addresses.

## What the console debugger controls

Calling `CC` initializes an octal command loop in the `CADR` package. Its fixed status
region shows the target PC, output bus, symbolic PC, decoded instruction register,
processor error status, bus-interface status, and up to eight user-selected RAID
registers. It then parses DDT-style expressions rather than Lisp forms.

The register-address namespace is intentionally flat even though the hardware is not:

| Syntax | Address space |
| --- | --- |
| `n@C`, `n@D`, `n@P` | Control memory, dispatch memory, and PDL buffer. |
| `n@1`, `n@2` | First- and second-level maps. |
| `n@A`, `n@M`, `n@U` | A memory, M memory, and micro-return stack. |
| `FS n`, `FD n` | Functional sources and destinations. |
| `CC n`, `CSW n` | Special console registers and control switches. |
| `RAIDR n`, `CIB n`, `OPC n` | Persistent status-display selections, console instruction buffers, and the eight old-PC slots. |
| `200000+n` | Physical main-memory location `n` in the pinned CADR register map. |
| `1000000+n` | Virtual main-memory location `n`. |
| `n@G` | Set the starting PC/address. |
| `@Q` or `Q` | Reuse the last value, optionally adding a prefix. |

The prose header still says that physical memory begins at octal `100000`; both the
System 46 `cadreg.10` and System 303 `cadreg.lisp` constants set it to octal `200000`.
The constants and actual range decoder are authoritative here. This is a concrete
source/manual-comment discrepancy.

### Word display and editing modes

An underscore followed by a mode decodes the accumulated value. A backquote invokes
the same descriptor language as type-in from zero; an apostrophe edits the fields of
the previous value. In field input, Escape completes, `?` lists completions, Space
accepts a syllable or default, and apostrophe-mode Space can retain the old field.

| Suffix | System 46 | System 303 | Meaning |
| --- | :---: | :---: | --- |
| `_nn` | yes | yes | Rotate the 32-bit value left by octal `nn`. |
| `_H` | yes | yes | Two halfwords. |
| `_B` | yes | yes | Four bytes, right to left. |
| `_Q` | yes | yes | Decode a tagged Lisp Q. |
| `_A` | yes | yes | Decode an array header. |
| `__` | yes | yes | Decode a console register address symbolically. |
| `_U` | yes | yes | Decode the current assembler-style microinstruction format. |
| `_V` | yes | yes | Decode the older microinstruction format. |
| `_S` | yes | yes | Print a remote Lisp object with bounded print level and length. |
| `_#` | yes | yes | List set-bit numbers. |
| `_I` | yes | **no** | Decode a macroinstruction in `cc.516`; the System 303 header still advertises it, but its live descriptor table omits `I`. |
| `_T` | no | yes | Show four bytes as characters. |
| `_N` | no | yes | Show a signed word. |

The missing System 303 `_I` entry and inactive Control-T binding below are findings
from comparing the parser's live tables with its inherited introductory comments.
They should not be silently restored on the authority of the comments alone.

The System 78.48 source installs all three letter modes together. In `tree/lmcons/cc.lisp`, the table at line 477 pairs `I` with the instruction descriptor, `T` with the ASCII byte descriptor and `N` with the signed word descriptor. Line 1855 still installs the remote console on literal Control-T (byte 20 decimal). A source-compatible 78.48 debugger therefore needs all four choices. The 105,878-byte member has SHA-256 `383dac2a331099cf471e3c70600067a74029e3663801268348d0852dd56f6890`. All four numbered LM-3 copies, `cc.lisp.48` through `.51`, omit the instruction descriptor from this table and comment out the relay binding. Those copies bound the observed change but give no reason for it. [System 78.48 source archive](https://www.unlambda.com/download/cadr/src-tree-78.48.tar.gz) · [LM-3 generation 48](https://tumbleweed.nu/r/lm-3/file/l/sys/cc/cc.lisp.48?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91)

### The System 99 FILE partition

Unlambda’s System 99 source partition places the successor of 78.48’s `tree/lmcons/cc.lisp` at **`>CC>cc.lisp.1`**. The active root has 25 directory entries, including `CC`, `UCADR`, and `UBIN`. It has no `LMCONS` entry. The `CC` directory has 51 live entries. Slots 4, 5 and 6 distinguish `cc.help.1`, `cc.lisp.1` and `cc.qfasl.1`. The source has 121,337 eight-bit bytes. The compiled sibling has 85,190 sixteen-bit units. The partition also contains System 99 patch sources through 99.32. Their presence establishes what this collection carries. It cannot identify the patches installed on a running machine. [Unlambda disk README](https://www.unlambda.com/download/cadr/disks/README) · [FILE partition archive](https://www.unlambda.com/download/cadr/disks/FILE.sys99.tar.gz)

Verified on 2026-12-06, the downloaded archive and local copy are both 20,590,672 bytes, SHA-256 `656ec29ebdd5de6de86472a03a1f32a70956a819eb2640261b113573b714cd1d`. Its sole tar member, `FILE.sys99`, has owner/group `brad/brad` and mtime 2006-07-07 10:36:45 UTC. Streaming that member yields the same SHA-256 as the loose 134,217,728-byte partition, `867caaa1abc8cc84c40b956cd471380eae4eb218b3ac461349bf18867935064d`. The CC source entry records author `brad`, creation 1984-09-11 22:22:33 UTC and modification 2006-07-06 20:46:45 UTC. These are filesystem metadata from the distributed copy. Attribution or dating of a particular source edit requires separate evidence.

**Read-only extraction.** The 78.48 archive supplies the disk declarations in `tree/lmfs/fs-dcls.lisp`, the directory slot calculation in `dirs.lisp`, the record mapper in `files.lisp` and the block check-word logic in `buffers.lisp`. The following procedure was checked with Python 3.14.8 and a read-only mapping of the loose partition. Numbers here are decimal unless marked otherwise. [78.48 archive](https://www.unlambda.com/download/cadr/src-tree-78.48.tar.gz)

1. Read the little-endian 32-bit primary root record at partition byte 44. Record 32748 identifies `root`, UID `0xc857f525`. Each record contains four 1,024-byte blocks. In the first block of record zero of each file, read the named header parts, whose offsets are measured in four-byte words from block byte 8. The root’s file map continues at record 14530.
2. For these directories, slot indices start at 1, the index offset is 0, and each block holds seven 140-byte directory entries. For index *i*, use directory data block `i // 7` and payload byte `140 * (i % 7)`. Root slot 1 points to directory record 32749, UID `0xc857f52a`. Its continuation records are 211 and 357. Its slot 5 points to source record 32763, UID `0xc857f530`. The child header’s `dire` agrees on name, type, generation, UID and record address. Its `info` points back to the parent UID, record and slot.
3. Follow the source header and its `fmap` in logical order. The 31 records run **32763–32767, then 11–36**, inclusive. Skip the first block of record 32763, which contains the header. For each required data block, check the first and last eight bytes against each other. They contain the file UID and the logical word offset, starting at zero and advancing by 252 per block. Append block bytes 8 through 1015 inclusive, then trim to the entry length. The raw source SHA-256 is `7ad2ec19714714aa32061f3351697a56716c4dfae7ebfb8319af68249f74d291`.
4. For host text comparison only, translate hex `8d`, `89`, `8c` to LF, Tab and Form Feed respectively, preserving all other bytes. The result matches the entire pinned LM-3 `cc.lisp.50`, SHA-256 `b6809d2183a7579c5b699745de1ffaf491d3c286b15b089f2975d6a4c149c146`. Removing the 15 apostrophes immediately before colons gives the exact bytes of generation 51, the selected 303 source. The LMFS generation 1 and Fossil filename suffix 50 identify the same text in different collections. [LM-3 generation 50](https://tumbleweed.nu/r/lm-3/file/l/sys/cc/cc.lisp.50?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91) · [Generation 51](https://tumbleweed.nu/r/lm-3/file/l/sys/cc/cc.lisp.51?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91)

**What changed after 78.48.** Partition offset 134215503 is the `D` of `DEFCONST CC-MODE-DESC-TABLE`, source byte 16967, line 511. The opening parenthesis is one byte earlier. The table retains `T` and `N` and omits `I`. In 78.48, `CC-CODE-INSN` used the same `CC-INST-DESC` as the underscore command. In the recovered source, `CC-DISASSEMBLE-INSTRUCTION` asks for the instruction length at a particular FEF and PC and fetches a second word when required. The older introductory comment still advertises `_I`.

The semicolon disabling the Control-T property installation is at partition byte 90348, source byte 63732, line 1895. Byte 90370 is inside that same line. The relay itself remains reachable from the proceed path when `CC-REMOTE-CONSOLE-MODE` is true (lines 2391–2392). The partition thus places both binding changes before the maintained 303 edits. A case-insensitive search of all 123 Lisp source entries directly under `>PATCH` found no mention of `CC-INST-DESC`, `CC-MODE-DESC-TABLE` or `CC-REMOTE-CONSOLE`. The reason for either binding change and the first revision to make it remain unknown.

### System 99 evidence for the microcode build

The recovered `>UCADR>ucode.lisp.1` has the same 23-component declaration as 303, including the commented-out `UC-PUP`. Under the text conversion above, 19 component files match the current pinned 303 files byte for byte. The other four match numbered copies in the same Fossil tree, namely `uc-arith.lisp.34`, `uc-macrocode.lisp.29`, `uc-stack-closure.lisp.12` and `uc-storage-allocation.lisp.16`. For example, the older macrocode puts `POPJ-AFTER-NEXT` on the transport dispatch. The maintained file moves it to a separate no-op after the locative push and adds a trailing no-op. This supplies a source-level instruction change alongside the address comparisons below. [Numbered and current UCADR sources](https://tumbleweed.nu/r/lm-3/dir?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=l/sys/ucadr)

The error table in `>UBIN>ucadr.tbl.1` identifies microcode **322** (octal 502). Its 24,932 raw bytes have SHA-256 `a3594be5286369bb78b8881fbddc9c1b2efbbf76d0ca5aa35a1eca90efb48c0d`. Pair each of its 704 error records in file order with the corresponding 323 record, reading the leading address in octal. All 704 remaining error names and operands agree. The address differences fall into three contiguous ranges. [Microcode 323 error table](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=ubin/ucadr.tbl.323)

| Record positions (one-based) | Count | 323 address minus 322 address | First address pair (octal) |
| --- | ---: | ---: | --- |
| 1–12 | 12 | 0 | 33 → 33 |
| 13–644 | 632 | +2 | 273 → 275 |
| 645–704 | 60 | +1 | 21225 → 21226 |

The partition’s SYM and the 323 SYM both place `QMLP` at I:164, `OPDTB` at D:2300 and `A-MAIN-DISPATCH` at A:533 (octal). The partition also preserves two different I-memory usage figures. Its `ucadr.loc.1` and SYM state give 30240, while `ucadr.locs.1` gives 30206. The 323 LOCS gives 30241. The partition entry `ucadr.mcr.1` has 69,924 eight-bit bytes and opens with a Lisp mode line. Comparing executable control words still requires establishing its binary representation. [303 release artifacts](https://tumbleweed.nu/r/sys/dir?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=ubin)

Patch source supplies a separate dated observation. `>PATCH>cadr-4-3.lisp.1`, dated 22 October 1985, records System 99.27, CADR 4.2 and microcode 320 as its authoring environment. Its image definition allocates octal 2000 entries (1,024 decimal) for microcode entry points, and the patch updates the SYM reader. The patch header and the version-322 table therefore answer different provenance questions. Neither establishes which microload a particular System 99 host booted.

### Direct command keys

These are all direct operations installed by the System 303 command loop, plus the
parser-level exits and selectors required to use them:

| Input | Effect |
| --- | --- |
| `/` | Open and examine the accumulated register address; remember it as the open location. |
| Return | Deposit a supplied value into the open location, close it, and end the line. With no value it only closes. |
| Line Feed | Deposit if needed, close, then open the next register. |
| Up Arrow | Deposit if needed, close, then open the preceding register. |
| Space or `+` | Preserve the accumulated argument so another number or operator can extend the expression. |
| Page / Control-L | Clear the page and request a status-display refresh. |
| `=` | Save a supplied value as the last value, then print it numerically. |
| `G` | Write the starting-address register from the accumulated value. |
| Control-N | Single-step once by default; a prefix supplies the step register's count or stop address. |
| Control-R | Reset the target with zero or the supplied value. |
| `Q` | Return the last value plus zero or the supplied prefix. |
| Control-S | Stop the target, invalidate cached saved state, refresh Q-field interpretation, and redisplay status. |
| Control-P | Run until the target stops or input arrives, then stop it and refresh cached state. |
| Tab | Treat the supplied or last value as a Lisp pointer and open its virtual-memory address. |
| `105 FOOBAR` | Historical bootstrap shorthand: reset, set start address 1, and proceed. Other arguments print an error. |
| Altmode | Leave the CC loop for Lisp. |
| `.` | Reuse the last open register address. |

System 46 additionally binds Control-T to a remote-console relay; Control-S leaves
that relay. In System 303 the function remains but its `CC-COMMAND` property form is
commented out. `:HERE` and `:THERE` still choose which console path `:P` uses.

### All System 303 colon commands

The audit found 44 unique colon commands across the released System 303 debugger
modules. Type colon followed by question mark (`:?`) for Help. The slash in the Lisp source escapes the question mark. The command derives its own listing by scanning the live `CC-COLON-CMD` properties,
so this is the same namespace the program intends to expose.

| Command | Behavior and argument |
| --- | --- |
| `:?` | Print the installed colon-command names. |
| `:AREAS` | Enumerate active areas, region chains, origins, lengths, free and GC pointers, representation, and space type. |
| `:AREA` | Identify the area containing the prefix or last value. |
| `:ATOM name` | Find a remote symbol in an explicit or current package and show its value, function, property list, and package cells. |
| `:MAPS` | Decode first- and second-level map entries for the prefix or last virtual address, including access, status, meta bits, and physical page. |
| `:CHECK-MAP` | Compare hardware map contents with the remote page-hash table. |
| `:MEMSTAT` | Summarize resident pages in contiguous groups with area and mapping attributes. |
| `:PHYS-MEM-WORD-SEARCH` | Search physical words for the prefix value. The implementation stops at 128K and permits keyboard abort; its own comment labels that bound temporary. |
| `:FLAGS` | Decode the prefix or remote `M-FLAGS`, including trap, MAR, paging, interrupt, scavenger, transporter, and stack-group state. |
| `:DESCRIBE-REGION-BITS` | Decode map access/status, oldspace and extra-PDL meta bits, representation, space type, scavenging, and swap-in quantum. |
| `:PCHECK` | Calculate the parity-checker outputs expected for the last examined value/control-memory word; the module says other memories remain future work. |
| `:STKP` | Print stack-frame information. A positive count limits frames; no count prints all; a negative count reads directly from the PDL buffer. Input aborts a long listing. |
| `:BAKTRACE`, `:BACKTRACE` | Synonyms for a backtrace without arguments. |
| `:TRACE` | Trace the selected/current stack group and print frame arguments. A count limits frames; a negative count selects direct PDL-buffer access. |
| `:TRACEN` | The same traversal without printing arguments. |
| `:RELPC` | Print the function referenced by `M-AP` and the location counter relative to that FEF when possible. |
| `:CODE` | Disassemble the currently executing FEF, normally centered around its relative PC; argument 1 suppresses centering. |
| `:DISASSEMBLE`, `:DISASSEMBLE-FEF` | Synonyms in System 303: if the last value is a FEF pointer, ask for a center PC or `NIL` and disassemble it. System 46 exposes only the latter name in `cc.516`. |
| `:PF` | Interpret the open register as a frame's LP-FEF word and decode its function, call, exit, entry, and additional-data-information words. |
| `:DESCRIBE` | Decode the last value when it is a stack group, closure/entity, FEF, or instance, including remote object metadata and instance slots. |
| `:HERE` | Arrange for `:P` to connect the target to the debugger host's ITS-style console path. |
| `:THERE` | Arrange for `:P` to use the debuggee's own console. |
| `:LISTB` | List permanent and temporary control-memory breakpoints. |
| `:B` | Set a permanent breakpoint at the prefix or open control-memory location. |
| `:TB` | Set a temporary breakpoint there. |
| `:TBP` | Set a temporary breakpoint and proceed. |
| `:G` | Set starting address 1 and continue through the selected console path. |
| `:P` | Proceed; afterward remove all temporary breakpoints. |
| `:UB` | Remove the breakpoint at the prefix or open location. |
| `:UAB` | Remove all permanent and temporary breakpoints. |
| `:INTOFF` | Disable target hardware interrupts and sequence breaks. |
| `:INTON` | Re-enable them. This command is absent from the public System 46 `cc.516` base file. |
| `:START` | Reset the target, write the supplied PC, issue startup clocks, and run. |
| `:EX` | Clock the machine once to execute the debug instruction register. |
| `:LOWLEVEL` | Prompt for `NIL`, `T`, or `VERY`. `T` favors current hardware over saved state; `VERY` tries to avoid save-modify-restore perturbation and exposes only passive state. |
| `:MODE` | Symbolically decode the target mode register or supplied argument. |
| `:CHMODE` | Interactively edit and write the mode register through the field descriptor. |
| `:RESTORE` | Restore the full saved software state into hardware. |
| `:SCOPE` | Repeatedly execute the debug instruction register at full speed until input, then leave debug mode stopped. |
| `:WHY` | Classify processor, parity, bus, main-memory, disk, PROM, or software-stop evidence; print the micro-PC history and a targeted analysis when possible. |
| `:WHYSOFT` | Analyze PROM or software crash state directly, including micro- and macrocode backtraces when recoverable. |
| `:MAIL` | Compose a hardware bug report containing generated crash analysis and a place for the operator's account. It is a reporting command, not a repair. |

Breakpoints demonstrate how close this console is to the machine. `CC-SET-BREAKPOINT`
does not maintain an abstract debugger table alone: it reads a control-memory word and
sets its two-bit MF field to the breakpoint form, refusing locations outside C memory
or instructions already using an incompatible MF value. Removing the breakpoint
restores the instruction. Likewise, `_U`, `:CHMODE`, and `:SCOPE` share a symbolic
field-description language that can both display and *write* hardware state.

## Remote Lisp inspection and crash analysis

The QF layer gives CC a constrained object reader for the other machine. It can walk
remote conses, symbols, arrays, FEFs, stack groups, page tables, and selected structure
layouts without asking the failed Lisp environment to execute a normal inspector.
This is how `:TRACE`, `:ATOM`, `:DESCRIBE`, and `:CODE` can produce Lisp-level output
from raw memory.

Later System 303 crash analysis combines several evidence streams:

- processor error flags and the eight old-PC registers;
- bus-interface status reached through the selected Busint, serial, or Chaos path;
- disk-controller status and error-log words;
- the matching MCR symbol and microcode error tables;
- the micro-return stack and the macrocode stack group;
- known bootstrap-PROM halt locations and selected instruction patterns.

`WHY` can therefore distinguish a main-memory parity event, internal processor parity,
a disk error, a PROM halt, and certain software `ILLOP` paths. It can identify memory
board and bank from an address, offer a parity sweep, recognize errors signalled through
the microcode trap path, and report cases it does not understand. The frequent guarded
operations and explicit apologies on analysis failure are important: the program is a
heuristic assistant over possibly corrupt state, not a proof-producing oracle.

The historical hardware guide also names `CC:SALVAGE-EDITOR`, which copies editor
buffers across the debug cable from a failed machine. That unusual feature illustrates
the value of separating debugger and debuggee: useful user state can sometimes be
recovered even when the target cannot run Zmacs or its error handler.

## Runtime and screenshot status

No screenshot is published for this dossier. The present Xvfb harness operates one
System 303 environment. A substantive CC screen requires that environment to control
a second, disposable debuggee with a defined Busint, serial, or Chaos debug transport.
Without that fixture, a CC entry failure, empty status display, or ordinary Listener
probe would not verify the application described here.

The console's normal operations are also state-changing: even status acquisition can
save, clock, and restore machine state; stop, reset, breakpoint, map, interrupt, mode,
load, and scope commands act directly on the target. The safe follow-up is a synthetic
second CADR instance or transport mock with a discardable disk and recorded initial
memory, followed by read-only address/format probes and an image-specific screenshot
rights review. Until then, visible layout and live command behavior remain an explicit
`TODO`, not inferred runtime fact.

The selected MCR1 disk payload matches the published version 323 MCR after halfword conversion. In a separate System 303-0 session all 704 resident error records matched the released error table. [Disk and guest comparisons](cadr-microcode-microassembler-and-console-debugger-reimplementation-specification.md#selected-disk-microload-and-resident-error-table)

## Preservation implications

- Preserve the microcode sources *and* their ordering. A flat concatenation loses the
  System 303 module and incremental-build boundaries.
- Preserve MCR, SYM, TBL, and error-table versions together. A runnable microload
  without its matching symbols is materially harder to analyze.
- Treat ULOAD and MCR as load images, not worlds. They encode processor memories and
  loader metadata rather than a complete Lisp heap or VM snapshot.
- Keep `CADREG` with both assembler and debugger evidence. Its constants define the
  shared address vocabulary and resolve stale prose comments.
- Record which command inventory belongs to which release. System 46's active
  Control-T and `_I` mode, and System 303's omitted bindings plus added crash-analysis
  commands, should not be flattened into a fictional timeless interface.
- Never test disk, interrupt, mode, bootstrap, or scope operations against the only
  preservation copy. A CC runtime study needs a disposable debuggee by design.

## Open questions

- Build a two-instance, discardable CC fixture and determine which debug transport can
  be emulated faithfully without changing the preserved base disk.
- Capture a reviewed status-display screenshot after verifying only bounded read paths,
  then test deposit, stepping, and breakpoint behavior on known synthetic words.
- Determine from change history why the maintained System 303 descriptor table dropped
  `_I` while its introductory comment retained it, and why Control-T was disabled.
- Match individual assembled control words across relocated routines to separate address changes from instruction changes. The System 99 comparison above supplies corresponding 322 and 323 error locations and identifies four differing source modules. The 46 comparison identifies exact source runs and the independently added ratio constructor.


## Local artifact records

These checksums identify the public files inspected locally; paths are portable names
within the cited source trees.

| Release | File | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| System 46 | `src/lispm/cadrlp.119` | 61,698 | `ae714e0cfbdb7f47df8a4e316c234c098fd08b2015596beba9ac269ab2b915a4` |
| System 46 | `src/lispm/cdmp.42` | 4,209 | `c646b63ae83078ae0f6e3748635d9cd041234cd26867a3dab78c03c46af5868e` |
| System 46 | `src/lcadr/qwmcr.13` | 4,974 | `e36c45899b3a8b9d0c0e83762e764d25ed2da693ee7d856fd116ccbfc1dede16` |
| System 46 | `src/lispm2/usymld.151` | 39,683 | `74b9a0ea2c1901b9d880af44b78c7e0b97c2059eecb4a43cbbec80ab9245cf93` |
| System 46 | `src/lispm/cadsym.23` | 17,649 | `153769d886a346fc9af35c06d698e431d6eda70624cb80193b859f166be4d7c5` |
| System 46 | `src/lmcons/cc.516` | 101,897 | `e81c03f764a6e7e6840c476508b25276fc91eefaae854ca474285c62e63e2b9e` |
| System 46 | `src/lcadr/ucadr.694` | 734,408 | `b9a175471817769b7e984e4e8d034671d8c6e86743204d11482b3957df138dc7` |
| System 303 | `l/sys/sys/cadrlp.lisp` | 72,401 | `1e4373d9fee4d273e95cc30ad3ff184e6f1d79294ba7df56c0d27436c3b0b848` |
| System 303 | `l/sys/sys/qwmcr.lisp` | 5,299 | `b6ec6e0f92d39c9c81a931ba889f5abf829b381daa84ded7c04cd04204f30521` |
| System 303 | `l/sys/sys2/usymld.lisp` | 50,362 | `03c44095b3cde0a64f26c08034fa0fd6a416ba93f65ffae991a92c32295634b4` |
| System 303 | `l/sys/ucadr/ucode.lisp` | 957 | `9c971c0fcde57aeb7186ca5146bd15d8b8e7431152095d50f8fc2cc122985aa9` |
| System 303 | `l/sys/cc/cc.lisp` | 121,322 | `5fc56a38592eff66f0d7d4cab632d80a3af82f827af3e49d1a3bdf1e551b836c` |
| System 303 | `l/sys/cc/lcadrd.lisp` | 61,952 | `7b4b46abf8245062cd5da659d2dcfd408ad3ead15c291a2cdedd43e54bdac2ad` |
| System 303 | `l/sys/cc/ccwhy.lisp` | 20,801 | `72b8718faa0f8dfa73206588d2c457b9f9cc2604de02b075c2f2e796a112ab2c` |
| System 303 | `l/sys/cc/cc.help` | 11,791 | `5239dc3a478659f801eb9adf08a90b69363ed150abea5de6c71457a70fc4b030` |

## Sources

- MIT CADR System 46, [`CADRLP`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm/cadrlp.119),
  [`CDMP`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm/cdmp.42),
  [`QWMCR`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lcadr/qwmcr.13), and
  [`USYMLD`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm2/usymld.151),
  revision `8e978d7`; verified 2026-07-18.
- MIT CADR System 46,
  [`UCADR.694`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lcadr/ucadr.694),
  [`CADSYM.23`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm/cadsym.23),
  [`CC.516`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmcons/cc.516), and
  [`CADREG.10`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmcons/cadreg.10),
  revision `8e978d7`; verified 2026-07-18.
- LM-3 System 303,
  [`sysdcl.lisp`](https://tumbleweed.nu/r/lm-3/file/l/sys/sys/sysdcl.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  [`ucode.lisp`](https://tumbleweed.nu/r/lm-3/file/l/sys/ucadr/ucode.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91), and
  [`cadrlp.lisp`](https://tumbleweed.nu/r/lm-3/file/l/sys/sys/cadrlp.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  check-in `4df393c`; verified 2026-07-18.
- LM-3 System 303,
  [`qwmcr.lisp`](https://tumbleweed.nu/r/lm-3/file/l/sys/sys/qwmcr.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  [`usymld.lisp`](https://tumbleweed.nu/r/lm-3/file/l/sys/sys2/usymld.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91), and
  [`cadsym.lisp`](https://tumbleweed.nu/r/lm-3/file/l/sys/sys/cadsym.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  check-in `4df393c`; verified 2026-07-18.
- LM-3 System 303,
  [`cc.lisp`](https://tumbleweed.nu/r/lm-3/file/l/sys/cc/cc.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  [`lcadrd.lisp`](https://tumbleweed.nu/r/lm-3/file/l/sys/cc/lcadrd.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  [`ccwhy.lisp`](https://tumbleweed.nu/r/lm-3/file/l/sys/cc/ccwhy.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  [`chploc.lisp`](https://tumbleweed.nu/r/lm-3/file/l/sys/cc/chploc.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91), and
  [`cc.help`](https://tumbleweed.nu/r/lm-3/file/l/sys/cc/cc.help?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  check-in `4df393c`; verified 2026-07-18.

Original audit verified 2026-07-18. Rechecked the 323 artifact identities on 2026-12-06.
