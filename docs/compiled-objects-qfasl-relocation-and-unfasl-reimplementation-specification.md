---
type: Reimplementation Specification
title: Compiled objects, QFASL, relocation, and UNFASL reimplementation specification
description: Release-specific contracts for decoding CADR loader groups, fixing up LM-3 REL sections, inspecting compiled functions, and interpreting Genera L-BIN commands.
timestamp: 2026-12-06T15:41:26-05:00
---

# Compiled objects, QFASL, relocation, and UNFASL reimplementation specification

## Reconstruction claim

A QFASL reader needs a release-specific instruction table, a table of constructed objects, and a cursor shared by nested operations. REL temporarily replaces that interpreter with a section loader. Genera L-BIN has its own command encoding and rules for entering values in its table. An inspector can recover which objects share a reference, where a compiled function begins, and which operations would install definitions. Several source programs can produce the same stream.

This specification targets representation compatibility for the public System 46 font corpus, and structural and behavioral compatibility for the decoding, relocation and inspection operations specified below. Arbitrary binary execution, machine-code ABI, exact printer transcripts, source recovery, performance and drop-in historical API compatibility are out of scope. A result must identify its profile and whether its evidence is a decoded file, source prediction or runtime observation.

## Release profiles and evidence

In the normative language below, MUST denotes a requirement for the selected profile and operation. The cited handlers define operand order for their profile. A missing handler is meaningful. A consumer reporting a subset MUST identify the first unsupported operation and its position.

| Profile | Witness and boundary |
| --- | --- |
| S46 | MIT System 46 public Git commit `8e978d7d1704096a63edd4386a3b8326a2e584af`. The historical loader and host UNFASL have distinct calling environments. The contemporaneous format notes describe intent. [Group definitions](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm/qdefs.328) · [Loader](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm/qfasl.283) · [Host UNFASL](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmcons/unfasl.60) · [Format notes](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmdoc/fasld.1) |
| S303 | Maintained LM-3 System tree, Fossil check-in `4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91`. The compiler offers ordinary QFASL and REL selection. The following source contract covers this restoration revision, with separate stock-band and repaired runtime outcomes below. [Group definitions](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=cold/qdefs.lisp) · [Loader](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys/qfasl.lisp) · [File compiler](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys/qcfile.lisp) |
| G85 | Symbolics Genera 8.5 distribution, licensed `sys.sct/l-bin/` revisions `defs.97`, `dump.186`, `load.310`, `unbin.85` (Lisp source version numbers). L-BIN version 5 with separate 3600 and Ivory handler selections. Identities verified against the dossier. [Byte sizes and SHA-256 identities](compiled-objects-qfasl-relocation-and-unfasl.md#licensed-genera-files) |
| FONT46 | Museum inert-recovery profile limited to 19 identified S46 files. The named normative inventory is the [closed corpus manifest and opcode counts](assets/mit-cadr-qfasl-fonts/catalog.json). The [font recovery specification of packing, leader and raster](mit-cadr/compiled-qfasl-font-recovery.md) and [reference decoder](../scripts/extract-cadr-qfasl-fonts.py) define this projection. |
| Runtime | System 303-0 D23 Listener and FILE bridge probes, including an authored QFASL and REL pair with explicit writer and loader profiles, plus the Spacewar run below. The G85 handler behavior here is source evidence, supplemented by the two on-media framing observations below. |

The pinned sources control the state transitions below. The file corpus supplies a byte oracle and the Xvfb records supply bounded runtime observations. The S46 format notes serve as reference documentation. No manual or contemporary paper supplies an independent oracle for the maintained REL loader or the G85 machine-specific bodies. File-level provenance for the original sources is collected in the [D23 dossier](compiled-objects-qfasl-relocation-and-unfasl.md#artifact-records).

## QFASL stream and state model

First identify the physical representation. S46 files in the font snapshot require ITS tape de-evacuation. From each resulting 36-bit word take bits 35–20, then 19–4, as two unsigned halfwords. FONT46 requires the bottom four bits to be zero. In contrast, the inspected S303 `fonts/ship.qfasl` starts with bytes `68 c6 b0 73 32 80`, little-endian halfwords giving the two magics and a zero-count group of type 50 decimal. Apply transport conversion once. An extension alone cannot distinguish the releases.

The logical stream begins with octal `143150 071660`. For each header halfword, bit 15 MUST be set, bit 14 is the handler flag, bits 13–6 give the raw operand count and bits 5–0 select a handler. Count 255 consumes a further unsigned halfword giving the actual count. Each group has its own remaining-count register. A raw operand read decrements it and errors on underflow. A nested value read recursively executes a new group and looks up the returned index in the shared table. The child's header and raw operands do not spend the parent's count. Several handlers explicitly install a new raw count. Seeking past a group by adding the initial count would lose synchronization.

Start a whack (an independently indexed part of a file) with working allocation at index 32 decimal. Below that index are parameters, including NIL at 0, the transient evaluation result at 1, temporaries and area selectors. A normal constructor appends an object and returns its index. INDEX returns its raw argument without allocation. MOVE reads source and destination indices in order, copies the reference, and returns the destination. Destination 65535 appends a new reference to the same object. END-OF-WHACK releases local table state and starts another whack at the next header. END-OF-FILE ends the loader loop. External bindings installed before either terminator survive it. These transitions are visible in S303 `FASL-WHACK`, `FASL-GROUP` and `FASL-OP-MOVE`.

### Numeric dispatch inventory

Each cell lists consecutive names in increasing **decimal** slot order, omitting the common `FASL-OP-` prefix. The S303 inventory and S46 substitutions specify the mapping including reserved entries.

| Start | S303 operations |
| ---: | --- |
| 0 | ERR, NOOP, INDEX, SYMBOL, LIST, TEMP-LIST, FIXED, FLOAT |
| 8 | ARRAY, EVAL, MOVE, FRAME, LIST-COMPONENT, ARRAY-PUSH, STOREIN-SYMBOL-VALUE, STOREIN-FUNCTION-CELL |
| 16 | STOREIN-PROPERTY-CELL, FETCH-SYMBOL-VALUE, FETCH-FUNCTION-CELL, FETCH-PROPERTY-CELL, APPLY, END-OF-WHACK, END-OF-FILE, SOAK |
| 24 | FUNCTION-HEADER, FUNCTION-END, NULL-ARRAY-ELEMENT, NEW-FLOAT, UNUSED10, UNUSED11, UNUSED12, QUOTE-POINTER |
| 32 | S-V-CELL, FUNCELL, CONST-PAGE, SET-PARAMETER, INITIALIZE-ARRAY, CHARACTER, UNUSED1, UNUSED2 |
| 40 | UNUSED3, UNUSED4, UNUSED5, UNUSED6, STRING, STOREIN-ARRAY-LEADER, INITIALIZE-NUMERIC-ARRAY, REMOTE-VARIABLE |
| 48 | PACKAGE-SYMBOL, EVAL1, FILE-PROPERTY-LIST, REL-FILE, RATIONAL, COMPLEX, LARGE-INDEX, STOREIN-SYMBOL-CELL |

For S46 replace 12 with UNUSED7, 26–30 with MAKE-MICRO-CODE-ENTRY, SAVE-ENTRY-POINT, MICRO-CODE-SYMBOL, MICRO-TO-MICRO-LINK and MISC-ENTRY respectively, and 37 with UNUSED. Stop after 51. Both pinned vectors put INITIALIZE-ARRAY at 36. Slot numbers in this table start at zero. A defined slot describes a dispatch position. Historical backend support must be checked separately.

### Object construction, compiled frames and effects

* FIXED reads magnitude halfwords most significant first, then negates if flagged. LIST reads one raw operand giving the number of elements, then reads that many nested values in order. Its header raw count is one regardless of the number of elements. The flag makes the last supplied object the dotted tail. TEMP-LIST uses the temporary list area. S303 LIST-COMPONENT returns the list through slot 1, saving a working-table entry.
* Separate array allocation from population. Object-array initialization reads nested values. Numeric initialization uses packed halfwords of the array's element type. STOREIN-ARRAY-LEADER reads three raw table indices (array, subscript, value), then updates that leader element. All aliases see the update. The FONT46 profile permits exactly the 14 slots 2, 3, 4, 5, 6, 8, 14, 21, 22, 36, 44, 45, 46 and 48. It models the FONTS binding in a private dictionary and validates the named FONT structure. The decoder allows at most one final zero padding halfword.
* In S303, FUNCTION-HEADER consumes two nested values (function and hash) and returns index zero. FUNCTION-END returns zero. FRAME is the constructor. Read boxed word count, unboxed word count and a replacement raw count. Allocate the frame for the sum, using the first nested value as its header and consuming its modifier. At each remaining boxed word, read a nested object and modifier. Apply the low four offset bits, store the object and its CDR code, then apply external-value-cell, locative and self-reference tag overrides in that order when their respective octal masks 20, 400 and 1000 are set. Unboxed words consume low then high halfwords. The last boxed word can hold debugging information. The loader checks recorded macro hashes on that path. Perform the selected legacy destination-code conversion before entering the frame. This order matters when comparing a raw instruction listing to the loaded frame.
* In S303 EVAL reads a raw table index, evaluates its object, updates slot 1 and returns NIL from the handler. EVAL1 reads a nested value, evaluates it and appends the result. APPLY reads an argument count, a nested function, then nested arguments in order and writes the result to slot 1. FETCH operations append the current cell contents. Legacy value/function/property stores read a raw data index followed by the nested symbol. STOREIN-SYMBOL-CELL reads a raw selector, then nested data, then nested symbol. Selectors 1, 2 and 3 set the value, function and property list respectively. The legacy function store uses the careful definition setter, whereas selector 2 uses FSET. A semantic trace MUST record effects in stream order.
* For an inert inspection, record requests to evaluate, apply, install or fetch as descriptions with unresolved world-dependent operands. This is a reconstruction policy. A structural result can carry literal constants, sharing, machine instructions and recorded file properties. Decompiling optimized code to a unique macro call or lexical spelling exceeds that result.

## S303 REL format and relocation order

Unless the format override is active, QC-FILE reads the file property `:FASL`. Value `:FASL` selects ordinary groups, `:REL` selects sections, NIL preserves the existing selection and another value signals an error. REL-FILE switches the same logical cursor to a halfword interpreter. Its five dispatch entries are 0 return, 1 read storage version, 2 read package name, 3 read symbols, 4 read data. The normal dumper emits 1, 2, 3, 4, 0. On return restore the advanced stream buffer, index and count and resume ordinary groups. The independent storage version is 1. The source dispatch loop accepts operations as encountered. Treating the normal sequence as a validation grammar is an additional reader policy. [REL writer](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=io1/reldmp.lisp) · [REL reader](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=io1/relld.lisp)

The writer groups objects by area and list/structure representation, reuses a section-0 entry when it sees the same symbol, and preserves the displacement of an interior reference from its object header. Non-pointer payloads pass through. For other objects it reserves a contiguous extent, copies the object, then recursively replaces addresses in boxed words. It emits each data word low halfword first. Once an allocation pushes a section past octal 2000 words, the writer retires that section from its area lookup for subsequent allocations.

The writer and loader area lists in this check-in differ. Writer codes 0–8 denote dump temporary, macro compiled program, symbol, print-name string, working storage, permanent storage, FASL constants, FASD temporary and debug info. The loader's active vector at indices 0–7 contains macro compiled program, symbol, print-name string, working storage, permanent storage, FASL constants, FASL constants and debug info. Its temporary-area entry is commented out. Thus a writer area code of 8 exceeds this loader's vector. Preserve both maps in source-profile comparisons. The stock band reports this eight-entry loader list and fails to resolve three entries during area-vector construction. The private area mapping below enables the authored fixture's used codes 0 and 4.

1. Compare the version before processing the following symbols. Read strings as a halfword giving one plus the number of bytes, then character bytes low first within each halfword, discarding final padding. An explicitly specified load package takes precedence over the encoded package. For each of the counted symbols, read its name and a sequence of package reference names ending in a zero halfword. Resolve those names successively from the current package before interning.
2. Build section 0 as four slots per symbol. Offsets 0, 1 and 2 contain the symbol and the locations of its value and function cells. Offset 3 is unused. The on-stream section dictionary gives the section count and two halfwords per section, length in words and area/representation. The latter's low 12 bits index the area vector and octal bit 10000 indicates structure storage. Require fewer than 1024 sections, each shorter than 16384 words, valid area indices, and a section-0 length of four times the symbol count. Section 0 consumes no section payload.
3. Allocate destination bases before relocating any section. Give section 1 contiguous storage and a fixup-list head per entry. Read sections 1 onward in order. The historical loader inhibits scavenging across the raw read and relocation. In list sections examine every word. In structure sections examine only each structure's boxed prefix and step to the next object by total size. Consult the tag classifier in `INIT-DATA-TYPE-TABLES` before interpreting the 24-bit payload as a reference.
4. Split a reference into section (high 10 bits) and word offset (low 14). For section 0 substitute the pointer from the symbol vector. For sections above 1 replace the address by destination base plus offset. For section 1 link the referring location onto the fixup list for that offset. Two references to the same future result MUST both survive this pass.
5. After relocation, resume normal GC and walk section 1 in order. CDR code 0 evaluates one form and writes the result through every link at its index. Code 1 consumes the following word and sets the indicated symbol's value. Code 2 consumes two more words, definition then file identity, binds that provenance for the careful function setter, and installs the definition. Only the evaluation branch walks a result fixup chain. A symbolic inspector can emit these events without performing them.

### Authored pair conformance and restored-band profiles

Use the USER-package `pair.lisp` recorded in the dossier. Treat the resident
ordinary compiler, the resident REL attempt, the package handoff repair and the
loader area remap as separately selectable profiles.

- In the resident compiler profile, the ordinary selection must emit one
  frame and one function-cell store. REL selection must reproduce the
  unbound file-group special. Supplying NIL provenance and an explicit USER
  package must reach the NIL-package failure. An explicit source package
  does not populate the separate writer package binding.
- In the repaired writer profile, pass the effective package explicitly to
  the resident writer and supply NIL or the historical-style symbol as the
  third word of the function store. For the reference fixture require the REL
  package USER, six symbol entries, the four dictionary entries and the
  relative references in the dossier. The only binary difference between the
  two REL association variants is the last encoded section-0 symbol name.
  Require boxed/unboxed counts of 9 and 3 and identical unboxed halfwords in
  both container formats. The ordinary file should carry its leading property
  list. The REL should carry one code-2 command and no file-property command.
  Source loading and ordinary compilation/loading of the helper produced
  identical NIL-association REL bytes in two cold boots.
- The resident loader must report the missing constants-area binding before
  it processes REL commands. In the alias-only profile it must reach the
  read-only write while allocating section 1 in area 38. In the alias and
  slot-0 remap profile, require successful return through the outer EOF and
  a defined function. Invoke it and check both inner-list identity and
  USER tag identity. Across distinct FEF addresses compare the frame size,
  function name, constants and local-map relationships. In the symbol
  variant also check the `:SOURCE-FILE-NAME` value. A pathname return alone
  is insufficient because a declined redefinition can return a pathname.

[Fixture, exact repairs, structure, and runtime provenance](compiled-objects-qfasl-relocation-and-unfasl.md#paired-system-303-compilation-and-rel-load)

## Inspector interfaces and input bindings

S46 host `UNFASL` is a filespec-taking FEXPR. It merges against the Lisp Machine QFASL file defaults, opens block/fixnum input, splits host words into halfwords, checks the magic and directs textual output to the merged UNFASL filespec. The maintained S303 interface has two functions. [S303 UNFASL source](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys2/unfasl.lisp)

| Call | S303 contract |
| --- | --- |
| `(si:unfasl-print input-file &key verbose terse)` | Merge input against the load pathname defaults with type QFASL, open for 16-bit input and verify both magic units before emitting the working file's truename and group listing to standard output. Return T on completion. |
| `(si:unfasl-file input-file &key output-file verbose terse)` | Merge an explicit output path against the input and **force its type to UNFASL**, even when the caller supplied a type. Validate input magic before opening the character output stream. Return the output pathname on completion. |

Both switches default to NIL. Terse suppresses selected nested detail. Verbose enables working-table index annotations and frame operand detail. The top-level listing separates groups. Cache symbolic stand-ins per whack by name, package and internal/external status. Angle brackets enclose the printed name and a supplied named package uses one or two colons according to visibility. The inspector also constructs live objects, including frames for disassembly. A transcript of a frame shows the instructions recovered by that tool as well as the enclosing groups.

S303 constructs the inspector dispatch vector by deriving a handler name for each slot and substituting a generic printer for missing functions. That fallback describes the unhandled group, consumes its *declared raw* operands and returns zero. It cannot infer an unknown nested grammar. Leftover count after a handler produces a warning. EVAL and SET-PARAMETER explicitly signal decommissioned operations in the inspector. EVAL1 builds a representation of the evaluation request. Loader and inspector failure behavior therefore require separate tests.

**Binding inventory.** No D23-specific direct keys, modifiers, prefix leaves, numeric arguments, repeat keys, mouse chords, presentations, menu accelerators, Help dispatch or unbound-key fallbacks occur in these entry points. Input consists of Lisp call arguments and stream words. The S303 Listener owns expression editing and submission. S46 host Lisp owns the FEXPR reader. G85 UNBIN uses a pathname and a text stream. None of the selected inspector modules defines a TV, Dynamic Windows or CLIM application frame or command table. Control in the Spacewar run below belongs to the consumer application. The profile-specific opcode vectors above and below are the binary input dispatch inventories.

## G85 L-BIN format and UNBIN

Read a 16-bit command. The high four bits choose an immediate operation, the low twelve give its operand. High nibble 15 instead dispatches on the low twelve bits. The following table gives **octal** codes from the base-eight definitions file. Each row enumerates successive codes in its stated space. The dossier's [immediate and escaped command descriptions](compiled-objects-qfasl-relocation-and-unfasl.md#complete-immediate-inventory) accompany this numeric inventory.

| Space and first code (octal) | Successive operations |
| --- | --- |
| Immediate 0 | NUMBER-IMMEDIATE, TABLE-FETCH-IMMEDIATE, STRING-IMMEDIATE, LIST-IMMEDIATE, LIST*-IMMEDIATE, ARRAY, DEFCONST, DEFVAR |
| Immediate 10 | MAKE-INSTANCE-IMMEDIATE, EMBEDDED-CONSTANT-IMMEDIATE (IMach), INITIALIZE-LIST-IMMEDIATE |
| Immediate 17 | COMMAND-IMMEDIATE |
| Escaped 20 | FORM, EOF, FILE-ATTRIBUTE-LIST, FORMAT-VERSION, TABLE-FETCH, TABLE-STORE, SYMBOL, PACKAGE-SYMBOL |
| Escaped 30 | STRING, LIST, LIST*, INTEGER, NEGATIVE-INTEGER, RATIO, FLOAT, NEGATIVE-FLOAT |
| Escaped 40 | VALUE-CELL-LOCATION, FDEFINITION-LOCATION, FDEFINE, SETQ, PUTPROP, L-COMPILED-FUNCTION, INITIALIZE-ARRAY, INITIALIZE-NUMERIC-ARRAY |
| Escaped 50 | TABLE-FETCH-MEDIUM, INITIALIZE-AND-RETURN-ARRAY, INITIALIZE-AND-RETURN-NUMERIC-ARRAY, SMALL-CHARACTER, CHARACTER, EXTENDED-NUMBER, CONVERT-ARRAY-TO-FLOATING, TABLE-FETCH-LARGE |
| Escaped 60 | CHARACTER-STYLE, CHARACTER-SET, 32-BIT-FIXNUM, IEEE-SINGLE-FLOAT, IEEE-DOUBLE-FLOAT, COMPLEX, I-COMPILED-FUNCTION, PACKAGE |
| Escaped 70 | TABLE-STORE-INITIALIZER, INITIALIZE-LIST, NATIVE-INSTRUCTION |

* Allocate a file-local table with its insertion index at zero. Require FORMAT-VERSION as the first command. Its operand is a nested value. Version 5 and 4 proceed. For 3 the loader signals the obsolete-version condition unless warnings are suppressed and permits resumption. Other versions fail. Read the optional file attributes before choosing the file's package and syntax bindings. Restore dynamic bindings on leaving the load.
* Sign-extend NUMBER-IMMEDIATE from 12 bits. TABLE-FETCH-IMMEDIATE uses an absolute index. Medium fetch reads one raw halfword, large fetch reads low then high halfwords, and general fetch decodes a nested index value. TABLE-STORE reserves the next index before decoding its nested result, then fills the reserved slot. Value handlers use the same reserve-before-construction convention, so nested table entries can have higher indices than their enclosing object. TABLE-STORE-INITIALIZER enters it **before** reading the initialization command, then returns the entered value. This lets initialization refer to an object already under construction.
* Commands can produce values, implicitly enter results via value handlers, or perform effects. Nested value reads dispatch the next command once. FORM can evaluate, FDEFINE installs a definition, SETQ sets a binding and PUTPROP updates a property. Preserve package and file attribute context on definitions. Logical EOF terminates by a nonlocal exit. A physical EOF while more input is required signals premature termination.
* Select the compiled-function handler by machine family. The 3600 L-function and Ivory I-function paths decode different objects. On either family the historical loader signals an error for the other family’s compiled function. An inspection-only reader MUST preserve an unsupported family as an explicit limitation. Architecture-specific instruction decoding, native code installation, and embedded constant tag reconstruction require separate machine oracles.
* In the SI package, `UNBIN-FILE (file &optional outfile)` defaults the output to the input with type UNBIN. A supplied outfile is used directly. It returns the output stream's truename. `UNBIN-FILE-TO-STREAM (file)` uses the current output stream. UNBIN shares the load driver and substitutes its dispatch function. It reports names and nesting (three columns per level), can invoke array constructors and family-specific disassemblers, and represents FORM as a request to evaluate. Never infer that a printed request ran. Exact output and restart interaction await runtime comparison.

**On-media framing oracle.** Two licensed inputs in this distribution were inspected as little-endian 16-bit words. In both, the first three words decode as FORMAT-VERSION, immediate integer 5 and FILE-ATTRIBUTE-LIST. The final word has the logical EOF command encoding. These are boundary observations only. Full interior parsing, loading and machine-family dispatch remain separate obligations.

| Media-relative input | Bytes | SHA-256 |
| --- | ---: | --- |
| `sys.sct/patch/define-vbin-for-8-3.ibin.~1~` | 1,280 | `30ed7a0e03e0a9c1fb00f566cc7985a699ba9a0b17874e8e9f878772e4ddd56b` |
| `sys.sct/doc/patch/doc-440/doc-440-1.bin.~1~` | 7,244 | `335f4065302791fcbee9b2be8e39258c1bf4fb57b4a8057b6a119a908d83f0b4` |

## Stock Genera serializer conformance

For the separate `SYS:BIN` string and object stream, the stock 8.5 profile MUST produce the exact synthetic octets in the [guest byte table](compiled-objects-qfasl-relocation-and-unfasl.md#stock-genera-serializer-byte-tests) for the indicated writer entry points on an unsigned-byte-8 stream. Compare the complete file after closing it, then read each file with its indicated guest reader. The low header bit selects an extended string header. Bits 1–5 select the opcode and bits 6–7 encode integer width minus one. The tested scalar payloads encode magnitude low octet first. The negative opcode carries a positive magnitude. The default object reader recovered the original signed integer from the direct writer's bytes.

Conformance includes three failure cases. At the default object entry, −4660 and 1/2 MUST signal a wrong-type condition. At the direct ratio entry, 1/2 MUST reach the integer-width calculation and signal there. For the homogeneous character-array fixtures, verify the entire 255-character run, then its 256-character counterpart. Splitting after 254, decrementing the run count, or omitting the second run's type index changes the observed file.

**TODO-RUNTIME-SYS-BIN.** Exercise a typed 16- or 32-bit underlying stream, distinct character styles, multi-dimensional and displaced strings, leader contents, and a supplied object callback on separate synthetic fixtures. Record complete output and the loader result at each entry before claiming broader interchange compatibility.

## Failure and recovery

Historical live loading has externally visible intermediate effects. Package interning can precede a bad REL dictionary. An early completed value store can precede an error in a later group. Closing streams or returning a table resource does not undo interning or cell writes. On retry the current binding and package environment matter. The source supplies no whole-file rollback contract. UNFASL output may already contain a prefix when a later handler signals. The G85 UNBIN file wrapper opens its output before the input traversal, unlike the S303 UNFASL file wrapper's magic check.

For an independent inert reader, failure MUST report profile, stream position, enclosing operation and reason. Validate table references, raw counts and section spans before resolving them. Decode to private descriptors, retaining sharing, then expose a completed result. This all-or-nothing publication rule is an inferred preservation policy. Preserve the historical inspector's distinct warning or error when comparing transcripts. Extend a reader by explicitly selecting a profile and implementing an operand grammar. Assigning an unknown command the semantics of a similarly named operation in another release invalidates the comparison.

## Runtime evidence and image-specific reuse

In session `d23-qfasl-unfasl-20260718`, generation 1 on System 303-0, the Listener returned T for `(fboundp 'si:unfasl-print)`. Attempting the documented `SYS:FONTS;5X5.QFASL` path reached an ED-FILE login request and error before the file opened. The recorded run ended normally with the base disk unchanged. This verifies entry-point presence and the path dependency. That July attempt ended before producing a transcript. [D23 harness observation and run identity](compiled-objects-qfasl-relocation-and-unfasl.md#fresh-system-303-observation)

A separate run exercises a real consumer of a compiled data object. The System 46 SHIP input is 13,059 bytes (SHA-256 `385a8bd82f4d3d0edf35a341fefba0259c30d773230460376a4ae1875a7af553`). The maintained `fonts/ship.qfasl` used by Spacewar is 10,136 bytes (`3a659de8e98c1ea337785fae1ddca3c8a9446246e3ea00cdec1db2e48e680b24`). They require separate artifact identities. The runtime record identifies the loaded file. The visible hulls establish that the game reached its rendering path. Counting pixels in the game cannot recover the array leader or establish identical underlying font files. [Spacewar artifact record and implementation](mit-cadr/spacewar-on-the-lisp-machine.md)

![Two ship outlines and the central sun on the live System 303 Spacewar playfield after loading the maintained SHIP QFASL](assets/mit-cadr-screenshots/spacewar-game.png)

*Runtime observation, System 303-0, 2026-07-18.* In `spacewar-d55-20260718` generation 1 the operator loaded the game source and SHIP QFASL through the private FILE bridge, called `SPACEWAR:INIT` and pressed left Control. The emulator and Xvfb exited cleanly. The [catalog record](assets/mit-cadr-screenshots/index.md#spacewar-session) supplies machine, disk, toolchain, raw frame and crop provenance. The reviewed 768 × 770 crop has PNG SHA-256 `c61ba8b27ae2bc50e50de89ea58b35e8825d96fc5daebc24cc2244f2417584c6`.

**Reuse decision for this figure.** The purpose is scholarship comparing a serialized asset's identity with its observed use in a game. The underlying MIT Lisp Machine and Spacewar contributors retain their interests in the screen and sprites. The frame shows a functional display containing expressive ship outlines. One previously reviewed crop retains both users of the font in playfield context and omits the unrelated debugger. The still cannot substitute for the font file, its glyph collection, the game or the interactive machine. On these four factors this use qualifies as U.S. fair use. No endorsement is implied and the image is excluded from repository-wide licenses. [Image-specific review](screenshot-publication-rights-review.md#capture-specific-conclusion)

## Conformance tests and remaining oracle gaps

Compare representations in logical halfwords after transport conversion. Record offsets, parent group, raw count, returned index, created identities, alias edges, requested effects and final cursor. For relocation compare relative addresses and referenced identities across allocations. For a historical printer compare operation order, printed package qualification, warnings and termination separately from whitespace.

| Test | Input and distinguishing result | Evidence status |
| --- | --- | --- |
| Dispatch inventory | Enumerate 0–63 for both CADR profiles. Check 36 and 37 separately, all five changed microcode slots, new slots 52–55 and the out-of-vector tail. Enumerate 16 immediate selectors and escaped codes through octal 72 for G85, distinguishing named codes, holes and machine-conditional bodies. | S303 numeric row order mechanically compared with all 56 source slots. Other entries checked against source. |
| Nested QFASL | After magic, emit a LIST with raw count 1, operand 2, then two one-word FIXED children, magnitudes 7 and 8. With no flag expect working entries 32=7, 33=8, 34=(7 8). MOVE 34 to 65535 aliases entry 35. End whack, build FIXED 9, end file. Expect 9 at 32 in whack two. Repeat using extended-count encoding for a child. | Nested list, both count encodings and whack reset tested with the inert parser. MOVE is a source-derived oracle. |
| Failure boundaries | Clear the header check bit in a synthetic FIXED; expect failure before construction. Give INDEX no raw operand; expect count underflow. In inspector mode use a missing handler with one declared raw operand; expect the diagnostic, consumed operand and index zero. Distinguish it from explicit failure at SET-PARAMETER. | Check-bit and underflow cases tested with the inert parser. Inspector outcomes are source-derived. |
| S46 FONT | Decode the 19 hash-identified originals with default font-only grammar and compare catalog, normalized glyphs, BDFs and sheets byte for byte with the tracked tree. In particular retain the recorded differences across the six source-font comparisons. | Reran extractor with reference assets in a fresh directory; recursive comparison equal. Catalog SHA-256 `8c45a90482a9399e5f66378107517c2124b020d9b93566c2867a42e1dac38ad3`. |
| S303 UNFASL | Print the maintained SHIP file in default, verbose and terse modes. Then request a scratch output pathname with type `wrong`. | Guest returned `(T T T)`. Each listing reached end-of-file. The file call returned a pathname with type `unfasl` and wrote the same bytes as default print. [Inputs, transcript hashes and shutdown](compiled-objects-qfasl-relocation-and-unfasl.md#a-complete-ship-inspection-through-the-local-file-bridge) |
| S303 REL deferred-result fixups | Use a synthetic symbol, two references to the same section-1 form yielding a fresh list, and a structure with unboxed payload. Decode twice at different bases. Both links must acquire the same result each time and unboxed bits must stay identical. A bad section-0 length must fail before section allocation. Follow stop with an ordinary group to check cursor handoff. | Source-derived fixture |
| G85 values | Use version 5, a stored aggregate, then an initializer fetching its already-entered index. Check identity. Also test immediate `0xfff` equals −1 and large fetch halves 2 then 1 designate 65538. Use EOF, truncated input and version 3 with warning enabled as three separate termination cases. | Source-derived fixtures |
| Interface ownership | Enumerate the designated entry points and dispatch tables in the pinned modules. For each distinct reachable inspector handler compare the printed group or explicit fallback. Any key, prefix or pointer binding claimed as D23-owned requires an installing definition and runtime route. | Source inventories; successful end-to-end inspector enumeration open |

## Open questions and closure probes

* **TODO-RUNTIME-REL.** The paired writer, structural comparison, ordinary
  load and remapped REL load are covered by the authored pair above. Extend
  the oracle with two references to the same deferred section-1 evaluation
  result, a writer code-8 section, and a nonterminal ordinary group after the
  REL zero command. The authored pair exercises the cursor handoff to EOF
  and static symbol/storage relocation only. It has no deferred-result
  links and requests no code-8 area. Test the destination and error behavior
  of those additional cases in separate cold boots.
* **TODO-RUNTIME-LBIN.** In a disposable licensed G85 world compile and inspect a researcher-written constant-returning function with a shared literal. Compare UNBIN table references, initialization order, family dispatch and output truename against actual load observations. Exercise version 3 resumption on synthetic data. Keep binaries and full tool output local. A machine-specific comparison remains open for each family lacking a runnable matching world.
* **TODO-RUNTIME-S46.** Locate a matching host environment for the early FEXPR and run one manifest font through it. Compare printed table indices and the resolved output filespec. System 303 results cannot establish the host inspector's completion or cleanup behavior.

Sources and artifacts last verified on 2026-12-06.
