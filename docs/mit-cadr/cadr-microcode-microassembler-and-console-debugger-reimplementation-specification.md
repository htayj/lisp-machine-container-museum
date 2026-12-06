---
type: Reimplementation Specification
title: CADR microcode, microassembler, and console debugger reimplementation specification
description: A System 303 contract for assembling control-store words, reading microload 323 and its symbols, and interpreting the CC hardware console on a local register model.
tags: [mit-cadr, lm-3, microcode, microassembler, console-debugger, reimplementation]
timestamp: 2026-12-06T13:21:16-05:00
---

# CADR microcode, microassembler, and console debugger reimplementation specification

A CADR engineer can follow one address through the whole toolchain. In microload 323 the assembler places the macroinstruction dispatch at octal 166, the MCR supplies its control word, and the error table associates the same address with an illegal instruction. CC needs the corresponding symbols and processor state to interpret such an address. These three independent records provide a comparison that can run entirely on files.

## Reconstruction claim and release profiles

The target is maintained LM-3 System 303 at Fossil check-in `4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91`. The three conformance levels below are cumulative. In the normative language below, MUST denotes a requirement within the named level. Numbers identified as addresses in source examples are octal. Image offsets and counts in the binary table are decimal.

| Level | Observable contract |
| --- | --- |
| Image 323 | Decode the preserved MCR, SYM, LOCS and TBL, including the relation among addresses in different memories. |
| Assembly 303 | Add the pass ordering, placement, word formation, incremental-module and error behavior below. The field vocabulary and 23 ordered module names come from the pinned CADSYM and UCODE declarations. |
| Console 303 | Add the source-installed CC input grammar and the specified console transitions on an inert register model. Live transport, clock timing and pixel equivalence require separate witnesses. |

Historical comparison uses System 46 at Git commit `8e978d7d1704096a63edd4386a3b8326a2e584af`. Select that comparison explicitly for the monolithic source and parser differences described below. Its `ucadr.694` and archived `ucadr.692mcr` have different versions. Neither is a golden output for assembling the other. Drop-in Lisp source compatibility, all historical file encodings and a byte-identical rebuild from the maintained tree are out of scope.

## Evidence and normative companions

| Class | Witness and authority |
| --- | --- |
| S303, readable source | `ucadr/ucode.lisp` and `uc-macrocode.lisp` define build order and instruction dispatch. `sys/cadrlp.lisp`, `qwmcr.lisp`, `cdmp.lisp` and `sys2/usymld.lisp` define assembly, output and module state. `cc/ccgsyl.lisp`, `cc.lisp`, `cadreg.lisp` and the released debugger modules define input and register interpretation. |
| B323, compiled artifacts | Four `ubin/ucadr.*.323` files decoded or read directly. Their checksums and independent cross-checks appear below. |
| R303, runtime | The cataloged System 303-0 compiler session exercised the macroinstruction layer on microcode 323. Its recorded private symbol file has the B323 SYM digest. [Compiler session provenance](../assets/mit-cadr-screenshots/index.md#runtime-and-compiler-session) |
| M, manual | The contemporary format note `doc/mcrdoc.text` describes the bootstrap PROM, section-3 block units and termination after section 4. The writer and B323 settle the physical byte order. |
| S46, historical source | `src/lcadr/ucadr.694`, `src/lispm/cadrlp.119` and `src/lmcons/cc.516` supply a separate historical comparison. The design-report and processor-manual evidence for the underlying machine is identified in the processor contract. |
| Inference | A memory-backed register fixture can stand in for a second CADR to test parser dispatch and local state transitions. Its trace is an implementation test, never an observation of a debug cable. |

The **processor companion** defines the 48-bit instruction classes, sequencing, maps, registers and the macroinstruction interpreter. The **operator dossier** is normative here for its ordered module inventory, register-space table, word display and editing modes, direct keys and all 44 colon-command leaves with arguments. The token-level refinements below govern how to reach those entries. [System 303 processor contract](cadr-macroinstruction-and-microarchitecture-reimplementation-specification.md) · [CADR engineering and operator dossier](cadr-microcode-microassembler-and-console-debugger.md)

## Assembly state model

The build host owns the Lisp forms, fixed assembler symbols, per-assembly symbols, four location counters, dispatch free list, constant pools, error records and sparse output memories. CC and the microload writer share register and symbol conventions. Neither needs to rerun the microprogram to name a word. The top-level CADR system provides the assembler and debugger. UCODE invokes the assembler on the ordered components, starting with UC-PARAMETERS then UC-CADR and ending with UC-MC. The commented UC-PUP component contributes no words.

1. Initialize user symbols and allocation state. Without predecessor state, counters start at zero and the dispatch free list has one block of octal 4000 words at zero. With predecessor state, resume I and D at their supplied counters and A and M at the greater of their supplied data and constant counters when a data counter exists. Preserve the distinction between an unused slot and an explicitly assembled zero.
2. Walk every module in declaration order in pass one. A bare symbol binds the current locality and address-field multiplier. It consumes no word. A storage form advances its own counter by one. Fixed symbols take lookup precedence over user symbols. Identical repeated definitions are accepted. A conflicting definition produces a diagnostic. LOCALITY selects I, D, A or M. LOC sets a forward position. MODULO rounds the current counter upward to a multiple of the operand. Skipped A locations from octal 40 upward can be allocated to constants.
3. START-DISPATCH in D locality requests a block of size two to the supplied exponent. Take the first exact fit. Otherwise split the smallest larger block, inserting its upper half at the head and leaving the lower half in place. Repeat the search. This choice affects emitted addresses. END-DISPATCH diagnoses overflow or warns on underfill. A D-locality LOC reserves a single address, splitting the free space around it. An argument call or jump embedded in an instruction reserves one D word associated with that I address.
4. At end of layout, set M and A constant bases to their respective counters. Reset the location counters from the initial state and replay the modules with the layout symbols available. Check label positions again. In a START-DISPATCH group the next D label supplies the allocated address. Emitting a word while that address is pending is a diagnostic. Add the group's dispatch constant to each arm, then pack the 14 address bits starting at bit 12 into low bits and the three bits starting at bit 7 into bits 14–16.
5. Within a word, evaluate terms and **add** their field contributions while tracking source, destination and class indicators. Apply class defaults after combination. For an ALU word lacking an output selector, set bit 12. Without an explicit ALU operation, select A alone, M or functional source alone, or zero if neither is present. Two sources without an operation produce a warning. For a byte instruction, default the A source to slot 2, complement the SR bit, and reflect the five-bit rotation for the extract cases. Dispatch likewise reflects rotation and sets I-LONG. The processor companion defines the resulting word's execution. The exact expression and default tables are CONS-WORD-EVAL, CONS-LAP-EVAL and CONS-LAP-DEFAULT-AND-BUGGER.
6. M writes store in the first 32 entries of the A array. A-locality declarations below 32 advance A without overwriting those entries. Zero and 32-bit minus one use constant slots 2 and 3. Reuse an existing M constant for an A request when there is no matching A constant. Otherwise A constants consume skipped A slots before extending the pool. Verify the pass-two A/M data counters against the pass-one bases, store both pools in A memory, then record occupied ranges and the difference between initial and final dispatch free lists.
7. A base MISC-INST-ENTRY records the current I address at opcode minus octal 200 in the entry image. An incremental assembly records the entry for later installation. ERROR-TABLE appends the current I counter minus one followed by the supplied description. Multiple descriptors at one address retain source order.

REPEAT binds REPEAT-COUNT starting at zero and restores its former value afterward. IF assembles the third element for a true condition and the remaining forms for a false one. A bounded comment must end within its file. ASSIGN binds an expression, ASSIGN-EVAL binds its evaluated argument. These distinctions matter to layout in both passes. CADSYM supplies named fields and operations. For arbitrary Lisp evaluation embedded in source, host Lisp behavior is an additional dependency. [Assembler source](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys/cadrlp.lisp)

## Microload format and binary oracle

Each 32-bit word in B323 consists of **two little-endian 16-bit pieces, high piece first**. Thus the first four bytes `00 00 01 00` encode section type 1. A control-store slot occupies two of these 32-bit words, most significant first. Preserve the container width when reading. For assembly output, trim trailing absent I slots, emit zero for interior holes, and emit the full D and A arrays. A D entry has 17 data bits and bit 17 makes the total population count odd.

| 32-bit word offset | Record in ucadr.mcr.323 | Required interpretation |
| ---: | --- | --- |
| 0 | 1, 0, 12449 | Start I at zero. Read 12449 pairs. The first pair is hexadecimal 800 and 4a7. |
| 24901 | 2, 0, 2048 | Start D at zero. All 2048 words pass the 18-bit odd-parity check. |
| 26952 | 3, 4, 110, 768 | Copy four pages of 256 words from file page 110 to physical word address 768. The data resides elsewhere in the file. |
| 26956 | 4, 0, 1024 | Start A at zero. After its payload the PROM section scan ends. |
| 27983 | 177 zero words | Padding through the end of page 109. |
| 28160 | 1024 tagged words | Microcode entry image. The first word is hexadecimal 0a0007d9. File ends at word offset 29184. |

When supplied a base version, the writer prepends a type-3 record with zero block count, zero file page, and the required version in the address field. A PROM skips the transfer. A module-aware reader can check that version. The section-3 writer predicts the end of A in **halfwords**, checks the actual position, pads to the page boundary, and writes fixnum-tagged entries. An implementation MUST distinguish this trailing payload from another header. [MCR writer](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys/qwmcr.lisp) · [PROM format note](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=doc/mcrdoc.text)

SYM is an octal Lisp-readable token stream. Read marker −4 and one assembler state list, then −2 and name/locality/address triples through −1. A marker can share a line with a record. LOCS gives A, M, I and D usage as octal 1176, 40, 30241 and 3615. The Lisp writer named WRITE-TBL-FILE produces these **locations**. WRITE-ERROR-TABLE produces the actual `.tbl` with version octal 503 (decimal 323). Read its forms as data. ULOAD is a separate textual interchange. CDMP emits occupied I/D/A addresses and three 16-bit limbs per value, symbol-area data with the optional −3 origin marker, then −2 for symbols and −1 for end. It has no MCR page headers.

### Artifact identities and instruction comparison

| File in System 303 ubin | Bytes | SHA-256 |
| --- | ---: | --- |
| ucadr.mcr.323 | 116736 | `c62169b8ce3d675eedcdde3d989747fed7764b5b79dac63447d387823257466e` |
| ucadr.sym.323 | 83270 | `9071decf16fa8f11d7970c4662db0d6e95600fe43ec86ac41c77b37dbd7caa2a` |
| ucadr.locs.323 | 72 | `9b076b7c2a24b7635680d61ac1d374ffd96e2ada677d5f30902a783e2583e9de` |
| ucadr.tbl.323 | 24889 | `2011a5fb25d712be973b4d5084c90ac9a3737c43423b73a6ac3f11eb9db1fea0` |

UC-MACROCODE uses MODULO 4 immediately before QMLP. SYM places QMLP at I:164, OPDTB at D:2300 and A-MAIN-DISPATCH at A:533. MCR slots 164 through 167 contain respectively hexadecimal `0800000781a6`, `0000a8065018`, `3000644c0cb7` and `015b00681028`. The third word is the dispatch with execute-next. Its error-table entry is at 166 even though the following microinstruction pushes a return address. Moving the annotation one word forward breaks the debugger's interpretation. [Microcode source](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=ucadr/uc-macrocode.lisp) · [Release artifacts](https://tumbleweed.nu/r/sys/dir?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=ubin)

### Selected disk microload and resident error table

The public System 303-0 disk and the museum disk both select MCR1. The current microload name occupies bytes 24–27 of the label. Its descriptor at byte 520 names MCR1, starts at block 17 and spans 148 blocks of 1,024 bytes. The identifier reads UCADR 323. Both disk extents have SHA-256 `5e1fd85286afdb2345bb1fe079b0f715be951743f98ff8b6e252e7300557360e`. The first 116,736 bytes hash to `7d34ccaa3c39168a3814e2e64b01d402e1d1ad2653dcb105b49630753afe7d46`. Exchange the two halfwords of every four-byte group in that prefix. The result matches the entire published MCR 323 file in the table above. The final 34,816 bytes of the extent are zero. The two whole-disk identities and the circumstances of the LBA 1 change are recorded in the [UNFASL session](../compiled-objects-qfasl-relocation-and-unfasl.md).

The error table also has a direct guest comparison. In System 303-0 session `tv-oracles` generation 1, the resident version was 323 and the table held 704 entries. In the EH package with input radix 8, the probe read the two top-level forms from the identified TBL file as data and compared the literal list with the resident value. EQUAL returned T, with no differing index. In decimal the first entry starts at 27 with BAD-INTERNAL-MEMORY-SELECTOR-ARG, the last at 11,688 with WRONG-SG-STATE. This establishes the contents present in the guest. Recovering the historical act of loading them would require a trace from the original build.

The comparison report SHA-256 is `670cf93832272c450182d6cace21f2f36e8558c9684718d1916a6f517eb60633`. Final capture `0082-resident-table-final`, 768 × 963, has PNG SHA-256 `45fe4fca2fdd270e2de0b38a55971af4e6f716766cab51c1a98d651269e0ca1a` and decoded pixel SHA-256 `c8ce2de4306280b3e33717e01cb637e1d1acafded76080e8c67bf61283c672ba`. The recorded start and execution-time emulator hashes agree at `c1fbc3d7fe0122a9cd76988897f01703030354701db67be360aebd23ad9b946f`. Both processes exited zero, with forced stop and possibly incomplete flags false. The display and machine evidence belong to the [native TV probe session](tv-window-system-reimplementation-specification.md#native-probes-on-system-303-0-december-2026).


## Module lifecycle, failure and recovery

An image has a base version, a newest-first module stack and a separate pointer to its loaded suffix. Each module retains its generic and specific pathname, sparse memory contributions, post-assembly state, entry index, symbol index, definitions and error data. ADD-ASSEMBLY refreshes a stale base, flushes a same-generic-name top module **before** assembling the replacement, uses the resulting top's state, merges occupied I/D/A entries, then pushes the module. DUMP-MODULE records reload data and predecessor identities. RELOAD-MODULE checks the dumped version against the running version first, refreshes the image if needed, compares the ordered predecessor list, handles same-name replacement, applies definitions, merges memories and pushes the reconstructed record.

UNLOAD and FLUSH both reject a non-top module. UNLOAD advances the loaded pointer only when it equals the assembled stack head. FLUSH additionally removes the assembled head. Neither operation in these routines walks the arrays restoring old words. A failed replacement can therefore leave its predecessor already flushed. Concurrent or transactional replacement and rollback after a merge failure have no historical guarantee. CONS-LAP-BARF prints the last label, offset and diagnostic. WARN returns, while other severities enter a Lisp break. The MCR writer opens with supersede and emits SYM after the main file closes. A failed write can leave an unmatched set. [Module source](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys2/usymld.lisp)

## Console grammar and state transitions

CC runs a DDT-style character reader on standard input and writes text and a cursor-positioned status region on the host. The model being examined belongs to the debuggee. The selected loop uses neither a CLIM command table nor a ZWEI keymap. It installs no pane overrides, pointer chords, presentation translators, menu accelerators or universal repeat binding. The assembler takes forms and file paths through Lisp. It owns no interactive keymap.

The host binds the CADR package, input and output radix eight, current argument, open register, last open register and last value. CC reserves the bottom nine character rows for status (first row equals terminal height minus nine), initializes eight RAID register selections to zero on first allocation, prepares Q fields on fresh state, displays status, then enters an abort-restartable token loop. The symbol table indexes names and addresses in the shared CADREG space. A saved status can outlive an invocation. Distinguish the displayed state, the cached object interpretation and the actual register fixture.

| Input context | Effective mapping |
| --- | --- |
| Token reader | Fold ASCII lowercase to uppercase. Letters, digits, period, question mark and hyphen accumulate. A separator becomes a symbol named with a leading number sign and its editor character name. When it terminates a token it is retained for the next read. Numeric tokens go to the Lisp reader under the bound radix. Rubout removes one pending character. Empty Rubout returns an over-rubout and the main loop prints two question marks. |
| Main loop | Numeric tokens and resolved name values add to an existing numeric argument. A standalone period supplies the last open address. Built-in prefix forms precede symbol lookup, then an exact symbol-table match precedes a direct CC-COMMAND property. Space and plus return the argument. Numeric command results replace the accumulator and continue the expression. Other results end it. Requested status refresh happens after the handler returns. |
| Direct command leaves | Slash, Return, Line, caret, Space, plus, Page, equals, G, Control-N, Control-R, Q, Control-S, Control-P, Tab and FOOBAR map to the 16 handlers in the dossier's direct-key inventory. Altmode exits at parser level. Page and caret refer to guest characters. Host keyboard translations are external to this map. A control modifier has meaning only through the resulting token. |
| At sign | Read and uppercase **one character**. C, D, P, 1, 2, A, U and M add their register bases. Otherwise try the CC-COMMAND property on the resulting single-character symbol, including G and Q. An unknown suffix follows the main loop's unknown-token diagnostic. Multi-character bases such as RAIDR are ordinary names, never a multi-character at-sign suffix. |
| Colon | Read one token and look up **only** its CC-COLON-CMD property. The 44 leaves and aliases in “All System 303 colon commands” in the operator dossier are normative. The spelling `/?` there is Lisp source escape notation for the symbol named `?`. The typed Help path is colon, question mark, delimiter. The help function enumerates installed properties. Unknown colon names print two question marks. |
| Underscore | A signed numeric suffix rotates the low 32 bits left by the count modulo 32 and continues expression reading. Otherwise consult the descriptor table for H, B, Q, A, underscore, T, U, V, S, number sign or N, with meanings from the dossier's mode table. Decode the argument or last value and retain it as last value. An unknown mode prints the mode and two question marks. |
| Grave accent or apostrophe | Each takes the same eleven descriptor letters/symbols. Begin input from zero or edit the last value respectively. Within a descriptor, question mark lists matches, Escape extends the common prefix, Space accepts an unambiguous syllable or default, empty Space in edit mode preserves the old field, and Rubout edits a syllable or cancels an empty one. Impossible and ambiguous syllables prompt again. The descriptor supplies the next alternatives, including symbol-table-dependent register names. A CALL descriptor lacking an INPUT handler terminates that edit with NIL. |
| Proceed and subprompts | The colon command can select the host or target console path as detailed in the dossier. Control-S exits the host relay when that context is active. Prompts for Lisp data, paged output and termination on pending input belong to the individual handlers. Main-loop abort returns to the command loop. No general undo of completed effects occurs. |

For a slash with an address, set both open and last-open before examining the register. Successful examination sets the last value. A bare slash returns without opening. Return stores only if both an open address and an argument exist, then closes. Zero is a supplied Lisp value. Line and caret do the Return action first, then open last-open plus or minus one. The numeric argument to Control-N defaults to one and is supplied once to the step register. Status and Q-field refresh follow. In the local model, track these as ordered effects independently of rendering.

A breakpoint records an address in a permanent or temporary list. For a C word with MF zero, set MF to one. One already present elicits a warning and still inserts the address. Other MF values and non-C addresses are refused. Removal re-reads the current word and clears only MF if it is still one. A changed MF produces a clobbered diagnostic, leaves the word intact and removes the list entry. A static crash report interprets old PCs, parity/status bits, microstack, version-matched symbols and error descriptions as available. An unrecognized stop remains unclassified. [Console source](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=cc/cc.lisp) · [Token reader](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=cc/ccgsyl.lisp)

The System 46 base file installs Control-T for the relay and descriptor I for macroinstructions. The 303 descriptor table drops I, adds T for characters and N for signed output, and leaves the Control-T property commented out. A definition of the relay function alone does not bind the key. For both trees, use the octal 200000 physical-memory base from CADREG over the stale prose value of 100000. [System 46 console](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmcons/cc.516)

## Console runtime evidence

A CC status display requires a host and a separately modeled debuggee. The existing single-machine harness observation concerns compiled Lisp execution. No verified CC status image, transport behavior or physical clock result is available for this profile.

## Conformance tests and open runtime obligations

Record the release, input artifact digests, ordered logical inputs, results and final state for each comparison. Use immutable files for binary tests and memory-backed fixtures for console commands. The article's verified results are the section scan, parity check, symbol/error/word comparison and source registration count. The tests of executing a replacement assembler or console below are obligations.

| Test | Fixture and pass condition |
| --- | --- |
| Image reader | Read high-half-first words from the pinned MCR. Walk sections to the offsets in the table, verify parity on every D word, check all 177 pad words, and resolve the four QMLP words using SYM. LOCS I extent equals the MCR count. LOCS D occupancy is smaller than the serialized capacity. |
| Layout | From a free D block of eight words at zero, allocate blocks of two then four. The split ordering gives addresses 6 then 0. Fill the first with two arms and leave the second one short. Observe an underfill warning. Repeat with an exact fit and with an unlocated pass-two arm, checking distinct diagnostics. |
| Two passes | Place a forward jump to an aligned label, two references to one M constant and a subsequent A reference to that value. Verify the jump target, one allocated constant slot and reuse in all three operands. At low shared address 4 assemble distinct M and A words and verify that M supplies the emitted value. Place an error record immediately after the jump and compare its address to the jump's own address. |
| Output boundaries | Compare a trailing absent I slot with an explicitly assembled zero at that position. Only the second extends the I section. Empty D entries encode odd parity for zero. For a base-version record verify that a zero-block transfer consumes its four header words and leaves the following I header aligned. |
| Module and abort | Construct base, X, Y. Reject unload of X. Unload Y and check loaded suffix and unchanged assembled head. Flush Y and check both pointers. Reject a dumped module with a wrong base and one with reversed predecessor order. Interrupt a same-name replacement immediately after flush and observe that its old head has already been removed. |
| Console grammar | Enumerate every direct, colon, at-sign and descriptor leaf above and in the dossier, including aliases, modifier tokens, missing Control-T and absent I. Feed logical characters and terminators through the token reader with inert handler spies. Compare ordered calls, retained terminator, argument and refresh. Compare the Help set against all 44 properties. Exercise empty Rubout, each missing-prefix fallback, shadowing by a synthetic symbol, input-only and output-only descriptor behavior, completion and edit cancellation. Enumerate descriptor alternatives from the pinned descriptor data using a fixed symbol table. Record unreachable branches. |
| Register semantics | Open an inert A word, deposit zero with Line and verify store-before-close-before-next-read. Return with no argument performs no store. Set and remove a breakpoint on a synthetic C word while changing an unrelated field. Verify that removal preserves that field. With a changed MF verify list removal and unchanged word. Decode a local stop record referencing octal 166 and report the matching table entry and symbolic offset. |
| Release discrimination | Select S46 then S303 for the mode table and Control-T registration. Verify both differences before invoking any handler. Keep the source registration result separate from observed image behavior. |

## Open questions and closure probes

**TODO-RUNTIME — assembly.** Run the 23 components on a disposable build host with the exact precursor symbols and readtable. Compare each module extent, both constant pools, all memory words, SYM and error records with B323. A discrepancy requires locating the first pass or artifact that differs. It cannot establish a historical patch level by itself.

**TODO-RUNTIME — console.** Run the actual 303 reader and property enumeration against an inert local register backend. Capture a bounded status view and compare the entire reachable input tree, including name-dependent completions and pending-input behavior. Record the guest character translation and abort result before claiming effective runtime bindings. A live two-machine status display, device timing, dynamic completion vocabulary on other symbol tables and publication of a new console image remain open.

Source and artifact checks for this article were performed on 2026-12-06. The operator dossier supplies additional pinned sources and the System 46 file identities.
