---
type: Reimplementation Specification
title: Maiko VM stack, small-integer and branch reimplementation specification
description: A release-pinned contract for 70 Maiko bytecodes, traced to the upstream dispatch, arithmetic and pre-service failure paths.
tags: [medley, interlisp, maiko, virtual-machine, preservation]
timestamp: 2026-12-12T23:41:22-05:00
---

# Maiko VM stack, small-integer and branch reimplementation specification

## Reconstruction claim

Implement this slice to step 70 Maiko opcodes on a prepared operand stack. The
contract covers the selected bytecode encodings, tagged immediate values, arithmetic
results and successful boxing requests, control flow, and the state handed to
fallback or interrupt processing. In particular, `POP.N 0` discards one value;
integer zero is true in a branch; and a failed two-operand integer primitive hands
**both original operands** to the fallback path at the **original opcode PC**.

The profile is `Maiko-9259716e/351-le/operand-step`: source revision
`9259716e9a797fefcdb59b6418b00f434c48dc40`, `RELEASE=351` (`BIGVM`, `BIGATOMS`,
`BIGBIGVM`), little-endian C dispatch with `BYTESWAP` and compiler overflow builtins.
The associated distribution is [Medley `261130-635f9f8f` / Maiko `260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e),
with Medley source revision `635f9f8fa16766529d24b1d09987369b2bdfcc57`. `351` is a
Maiko build setting, not the date-based Medley distribution version.

Compatibility is at the **single-instruction state boundary** and for compositions
that stay inside this boundary. The profile does not attempt source/API or host ABI
matching, full instruction-set execution, guest compilation, or historical SYSOUT
loading. Guest frames, function calls, heap inputs to arithmetic, GC, I/O, display,
and guest interrupt or fallback execution are not part of the target.
Maiko's display backends are not used by these instructions or by the oracle; this
is a VM subsystem, not an interactive application with input bindings.

## Evidence and architecture

Normative language: `MUST` denotes a constraint of this profile. Rules about legal
fixtures and names for boundary outcomes are reconstruction choices (`R`), not
Maiko's public API.
Opcode behavior is derived from pinned source (`S`) and spot-checked by executing
portions of it (`X`). The released system also supplies a public Exec result (`E`),
not an opcode trace. Neither that result nor the artifact inventory establishes
which instructions the released executable ran.

| Evidence | Witness | What it establishes |
| --- | --- | --- |
| `S-dispatch` | [`xc.c`: PC and stack caches, UFN entry and dispatch](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xc.c#L138-L300); [operand cases and branches](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xc.c#L594-L903); [arithmetic cases and interrupt handler](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xc.c#L960-L1264); [opcode names](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/opcodes.h#L124-L278) | Selection, operand lengths, branch order, and destinations of service handoffs. |
| `S-stack` | [`tos1defs.h`: cache, spill, pop and reload](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/tos1defs.h#L16-L90); [`inlineC.h`: fetch, check and PC advancement](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/inlineC.h#L28-L99), [short branches](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/inlineC.h#L205-L238), [`POP.N`](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/inlineC.h#L665-L670) | Why a cached top and a backing-stack cursor together represent one logical stack. |
| `S-arith` | [`arithops.c`: binary addition/subtraction/comparison and immediate forms](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/arithops.c#L59-L301); [`arith.h`: coercions and result selection](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/arith.h#L18-L128); [`inlineC.h`: adapters](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/inlineC.h#L909-L924) and [failure restoration](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/inlineC.h#L1023-L1087); [`lispemul.h`: error exit and atom identities](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/lispemul.h#L450-L476) | Arithmetic payloads, allocation boundary and fallback state. |
| `D` | [Maiko README](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/README.md), [build defaults](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/CMakeLists.txt#L48-L58) and [profile flags](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/version.h#L136-L150) | Project architecture and selectable implementation profile; not a historical instruction manual. No manual or paper is used to infer instruction semantics. |
| `A-bin` | Distribution `maiko/linux.x86_64/ldex` (identity below); `readelf -h`, `nm` | ELF64 little-endian x86-64 executable; exposes `dispatch` and the five selected `N_OP_` integer routine symbols. Neither symbols nor release labels establish equivalence of the compiled routine bodies. |
| `A-image` | Distribution `medley/loadups/full.sysout` (identity below); `stat`, `sha256sum` | Identifies one saved guest image, not its active opcode vocabulary, contents of its UFN table, or behavior. The source-execution oracle (`X`) does not use image bytes as test inputs. |
| `X` | [Local source-execution oracle](../../tests/test_medley_vm.py) | Observed step-boundary traces from freshly compiled upstream cases and helpers with synthetic fixture state. Not a boot of `ldex` or a run of the SYSOUT. |
| `E` | [Public Exec smoke observation](#public-exec-smoke-observation) on the pinned `ldex` and `full.sysout` | Printed Common Lisp arithmetic, comparison and conditional results only. |

The division is between guest code and data (a distribution can supply them in a
SYSOUT), Maiko's instruction dispatcher and fast paths, and services called from
those paths. A boxed integer allocation is a service request from the VM arithmetic
path. An unsupported operand type in these handlers is a transfer into Maiko's
**UFN** path (the per-opcode fallback call), not an exception delivered directly to a
Lisp program by the arithmetic helper. The target ends at those service boundaries
rather than fixing their implementation. For adjacent layers, see
[Medley history and architecture](history-and-architecture.md) and the
[SYSOUT reimplementation specification](sysout-reimplementation-specification.md).
(`D`, `S-dispatch`, `S-arith`)

## State and invariants

- **Code and PC.** Code is a sequence of logical bytes; `p` is the byte index of the
  current opcode. Every width and offset below is in bytes, measured from `p`.
  In the C interpreter `pccache` points one byte ahead; in little-endian storage
  byte selection reverses the four byte lanes in each aligned 32-bit word. Use
  logical byte order at the reimplementation's test boundary, not the host byte
  order or `pccache` as a virtual address. Multibyte operands below use high byte
  first. (`S-dispatch`, `S-stack`, [`Get_BYTE`/`Get_DLword`](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/lispemul.h#L230-L252))
- **Operand stack.** A nonempty vector `S`, bottom first; `top` is its last cell,
  `left` is the next cell below top, `right` is top. In Maiko a 32-bit cell is one
  `LispPTR`; `CSTKPTR` points to the backing-array slot reserved for the cached
  top, not the slot of the last spilled cell. A push spills the old top there and
  increments the cursor; a pop decrements the cursor before reading the new top.
  Contents of no-longer-live cells are not part of the contract. (`S-stack`)
- **Values.** `NIL` is `0x00000000`, `T` is `0x0000004c` (octal `0114`, not the
  host C constant `T` defined as 1). Immediate `SMALLP` encodes `0..65535` as
  `0x000e0000 + n` and `-65536..-1` as `0x000f0000 + (n + 65536)`.
  For decode, use the low 16 bits for the positive segment, and subtract 65536
  from that field for the negative segment. Only the literal `NIL` word is false;
  the word for integer zero is `0x000e0000`. `FIXP` is a boxed signed 32-bit
  integer; a successful service supplies an opaque non-`NIL` reference, not an
  immediate numeric word. Do not require host address equality for fresh boxes.
  (`S-arith`, [`lispmap.h`: immediate segments](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/lispmap.h#L285-L308))
- **Interrupt check.** As an input at a branch, supply the result of the comparison
  `unsigned cursor address > unsigned interrupt-check threshold`. Equality does
  not request a check. A triggered check is entry into a handler that can also
  handle stack or I/O work; it does not guarantee a guest interrupt is delivered.
  (`S-stack`, `S-dispatch`)
- **Domain (`R`).** Start with enough live cells and capacity to perform the
  operation, including at least one live cell after any discard; assume readable
  operand bytes and valid instruction entry points for successors. The test driver
  may stop at a successor boundary without decoding it. Allowed input cells are
  the two atoms, canonical `SMALLP` words, and valid opaque boxes produced by the
  service, but the arithmetic operand domain is restricted further below. Model
  a single dispatcher with no concurrent changes to code, stack, or fixture
  threshold inside a step. There is no specified result for a truncated instruction,
  underflow, invalid pointer, exhausted heap, misaligned entry into another
  instruction, or opcode outside the table. A harness may reject such inputs before
  dispatch, but that rejection is not evidence of a Maiko diagnostic.

## Normative instructions and transition order

Opcode columns use decimal; `u`, `hi`, `lo` are unsigned operand bytes in code order.
Except for an explicit handoff, the result is `Next(next PC, resulting stack)` (`R`).
All instructions not marked as branches advance by their listed width; none of the
nonbranch instructions in this profile performs the branch interrupt comparison.

| Opcode | Instruction | Width | Stack effect (`S-dispatch`, `S-stack`) |
| --- | --- | --- | --- |
| 100 | `COPY` | 1 | Append a second reference to the old top. |
| 104–107 | `NIL`, `T`, `0`, `1` | 1 | Append respectively `NIL`, `T`, `SMALLP(0)`, `SMALLP(1)`. |
| 108 | `SIC u` | 2 | Append `SMALLP(u)` (0 through 255). |
| 109 | `SNIC u` | 2 | Append `SMALLP(u - 256)` (−256 through −1), even when `u < 128`. |
| 110 | `SICX hi lo` | 3 | Append `SMALLP(256 × hi + lo)`. |
| 191 | `POP` | 1 | Discard the old top. |
| 192 | `POP.N u` | 2 | Discard **`u + 1`** cells, leaving the next deeper value as top. |
| 254 | `NOP` | 1 | Do not change the stack. |

### Branches

For conditional branches, decide taken/not taken from the old top before changing
it. For any **taken** branch, including an unconditional one, test the interrupt
threshold before the stack effect or the PC update. If triggered, return
`CheckInterrupt(p, original stack)` (`R` boundary name); do not consume a condition
or commit the jump. Otherwise perform the listed stack effect, then set the PC to
`p + offset`. On a **not-taken** branch, do not check the threshold; discard the
condition and advance by width. `s8(u)` is `u` for `u < 128`, otherwise `u - 256`.
A zero displacement denotes the same opcode, not the next instruction.
(`S-dispatch`, `S-stack`)

| Opcode | Instruction | Width | When taken | Offset from `p` | Taken stack effect |
| --- | --- | --- | --- | --- | --- |
| 128 + `k`, `k=0..15` | `JUMPk` | 1 | Always | `k + 2` | Unchanged |
| 144 + `k`, `k=0..15` | `FJUMPk` | 1 | Top is `NIL` | `k + 2` | Discard top |
| 160 + `k`, `k=0..15` | `TJUMPk` | 1 | Top is not `NIL` | `k + 2` | Discard top |
| 176 | `JUMPX u` | 2 | Always | `s8(u)` | Unchanged |
| 177 | `JUMPXX hi lo` | 3 | Always | `256 × hi + lo` for `hi < 128` | Unchanged |
| 178/179 | `FJUMPX u` / `TJUMPX u` | 2 | Top is `NIL` / not `NIL` | `s8(u)` | Discard top |
| 180/181 | `NFJUMPX u` / `NTJUMPX u` | 2 | Top is `NIL` / not `NIL` | `s8(u)` | **Retain** top |

`JUMPXX` with `hi >= 128` is outside this profile. Its C expression left-shifts a
negative signed value, which is undefined in the source language used by Maiko.
Signed-16-bit backward displacement is a candidate interpretation, not a portable
source guarantee or an observation of the distributed binary. (`S-dispatch`)

### Integer operations

For each row, the arithmetic stack operands must be canonical `SMALLP` words or
one of the two nonnumeric fixture atoms (`NIL`, `T`). On the success path decode the
`SMALLP` operands, compute the table result, replace the one or two inputs with the
single result, and advance. Preserve the prefix below the inputs. For the immediate
forms the byte is an unsigned integer operand; it is never a stack cell. (`S-arith`)

| Opcode | Instruction | Width | Success result |
| --- | --- | --- | --- |
| 216 | `IPLUS2` | 1 | `left + right` |
| 217 | `IDIFFERENCE` | 1 | `left − right` |
| 221 | `IPLUS.N u` | 2 | `top + u` |
| 222 | `IDIFFERENCE.N u` | 2 | `top − u` |
| 241 | `IGREATERP` | 1 | `T` exactly if signed `left > right`, otherwise `NIL` |

For addition/subtraction, an integer in −65536 through 65535 inclusive is an
immediate. Otherwise request one `FIXP` cell, write the exact signed 32-bit result,
and put the returned reference on the stack. There is no saturation, wrap to
`SMALLP`, or fallback at these immediate-range boundaries. No two legal numeric
inputs in this profile can overflow signed 32-bit arithmetic. The upstream numeric
conversion helper has separate `FIXP` and `FLOATP` paths; the `I` prefix alone does
not prove the full handler accepts only small integers. Neither those inputs nor
later consumption of boxes by arithmetic are covered here. A box can still be
copied, discarded or tested for non-`NIL`. (`S-arith`, `S-stack`)

### Failure and service handoff order

- **Arithmetic nonnumeric atom:** no allocation and no PC advance. On a binary
  call Maiko had temporarily moved the cursor down to pass the left input, then the
  helper saves the right input and reports a negative internal sentinel. The
  wrapper restores the cursor and top and clears `Error_Exit` before `op_ufn`.
  On the immediate form no cursor restoration is needed; the wrapper still restores
  top and clears `Error_Exit`. `IPLUS2` probes the right operand before the left;
  `IDIFFERENCE` and `IGREATERP` probe left first. Within this domain the probes are
  side-effect free. The contract output is `Fallback(p, original stack)` with
  `Error_Exit` cleared. Do not expose the sentinel as an operand, preconsume the UFN
  arguments, or advance to the following opcode. The subsequent upstream `op_ufn`
  indexes the UFN table by current opcode and passes its arity, instruction size
  and target to common function-call machinery; the target's identity and behavior
  are deliberately outside the contract. (`S-arith`, `S-dispatch`)
- **Interrupt branch handoff:** `CheckInterrupt` leaves the branch PC and stack
  intact at **entry** to `check_interrupt`. The actual handler can relocate stack
  state or enter guest work. This spec does not promise that clearing the threshold
  and retrying alone correctly emulates Maiko's handler or that no guest state would
  change. The downstream handler is not executed by the oracle. (`S-dispatch`)
- **Allocation:** success result contains the box's reference only after writing
  the payload. Exactly one allocation request is in scope for an out-of-immediate
  result, none for the other cases. No allocator exhaustion, reentry, reclamation
  or rollback rule is specified. Allocator internals are not part of the one-step
  contract. (`S-arith`)

## Conformance test suite

Run the [oracle](../../tests/test_medley_vm.py) with a **local** Maiko Git checkout
that contains the pinned object, a little-endian Linux host, GCC or Clang with
integer overflow builtins and a linker supporting section garbage collection:

```sh
MAIKO_SOURCE=/path/to/local/maiko CC=cc python3 tests/test_medley_vm.py
```

The test takes `inc/`, `src/xc.c` and `src/arithops.c` from that Git object rather
than the working tree. It compiles the selected switch arms verbatim in a thin
one-step adapter, expands the real stack/PC/failure macros and links actual Maiko
arithmetic. The adapter supplies synthetic code and stack arrays, a nonnumeric atom
page, and a one-cell test allocator. It stops at `nextopcode`, `op_ufn`, or
`check_interrupt`, before their bodies execute. Results are compared with independent
expected traces for outcome, PC, error flag, exact live stack order, allocation count
and boxed payload; the fixture's box address itself is synthetic. Temporary files
are under the repository's ignored `build/research/med-vm/` and removed on exit. No
release payload or upstream implementation body is tracked by this test, and tests
do not download anything. Without an explicit checkout, the test tries the local
ignored `build/research/med-vm/maiko` checkout and skips if that checkout or a C
compiler is absent.

| ID | Fixture family and discriminating verdict |
| --- | --- |
| `VM-STACK` | Push/copy/pop/NOP above distinctive deeper values; all byte immediates for `SIC`/`SNIC`, representative word immediates in every byte lane and `POP.N` at 0 and 255. Distinguishes unsigned operands from sign extension, byte-swapped operands and off-by-one live depth. |
| `VM-BRANCH` | Every compact branch opcode, representative signed offsets and forward word offsets; test `NIL`, `T`, and non-`NIL` numbers including zero. Distinguishes opcode-relative from successor-relative destinations, retained versus discarded conditions, and inclusive versus strict interrupt thresholds. On a forced check, compare the unchanged taken-path state and the normally committed not-taken path. |
| `VM-NUM` | Cross-product of signed boundary values for binary arithmetic/comparison and immediate cases including 0, 128 and 255. Check noncommutative subtraction, equality in `IGREATERP`, the exact small-to-box transition, and preservation of the deeper prefix. |
| `VM-FALLBACK` | Put each nonnumeric atom in the left, right, both or only stack-operand slots. Check the original PC, restored operands and cleared flag, with no allocation. |

`X` result on 2026-12-12: 1,663 step traces passed on Linux x86-64 with GCC 14.4.0
(`-std=gnu11 -O2 -DRELEASE=351`, function/data sections and linker GC); the process
exited successfully and no saved image was opened or changed. This establishes the
exercised source paths, not compiler invariance or coverage of every input vector.

### Public Exec smoke observation

On the pinned release, Exec (XCL) printed `(65536 -65537 NIL 42 99)` for:

```lisp
(list (+ 65535 1) (- -65536 1) (> -1 0)
      (if 0 (+ 19 23) 99) (if nil (+ 19 23) 99))
```

This confirms the public results for this form: arithmetic crossed the two
immediate-range endpoints without visibly wrapping, `-1 > 0` was false, and zero
and `NIL` selected opposite arms. It does **not** show that Exec ran `IPLUS2`,
`IDIFFERENCE`, `IGREATERP` or any particular jump; no compiler emission or execution
PC was observed. It cannot establish value tags, allocator calls, operand-stack
states, UFN dispatch, or interrupt continuation. `E` does not close any of the
internal obligations below.

To repeat offline with the verified local release, start a fresh named session with
the [Medley computer-use harness](../../scripts/medley-computer-use.py); use `mouse`
to click `(210, 304)` in the default Exec, `type` to send the form on one line,
then `key Return` and `screenshot`. Compare the printed result, not pixels.
Afterward type `(IL:LOGOUT)`, send Return only if the form still awaits submission,
and use `stop` to check the final process state. See [Medley runtime](runtime.md)
for tool prerequisites and the sandbox boundary.

The witness is session `vm-t135-proto`, generation `000001-673c318db645`, on Linux
x86-64, recorded 2026-12-13 UTC. The harness started Xvfb 21.1.24 with MIT-SHM
absent, TCP listening disabled and cookie-less access rejected; Bubblewrap 0.12.0
ran the shipped `ldex` using the read-only release and private writable state in
separate user, PID, IPC, network and UTS namespaces. The start harness SHA-256 was
`f91aa4ab84a5357a51ca2bc2c2351298c373c0f52f00f853f8ae6431e696bb09`;
the click, type, Return and capture used
`480101f67aa9b77248f10eee61a4037116d575f8bd5d05ce629d2af99364fdb8`.
Action intents 1, 3 and 5 and their outcomes precede capture
`0002-public-arithmetic.png` (window `Medley`, `1222 × 822`, PNG SHA-256
`42a264b59fb25ec0d38c850f6459d2b465eb2a5419272281efa47044b264e229`, RGB8 pixel
SHA-256 `d9899957b65b5f668d0da773f0eaf45ad2146c016130ee5f0f6561bbde50ee2d`). The
raw capture and its sidecar remain local; no image-specific publication review
was performed. Action 7 typed `(IL:LOGOUT)`; the launcher exited with status 0
before another key action could be dispatched. No process remained live and
`forced_stop` and `state_may_be_incomplete` were both false. The base SYSOUT and
`ldex` still matched the release hashes below. A private `lisp.virtualmem` was
left behind (11,548,672 bytes, SHA-256
`fe8a42140db421a9fe0500ba1b2a38f05782e86595053e74fd0de58611de2aeb`); neither direct
guest exit status nor persistence after reload was verified.

### Runtime closure probes outside this profile

| Obligation | Next discriminating probe | Claim it would close |
| --- | --- | --- |
| `TODO-RUNTIME-RELEASE-OPCODE` | On an isolated copy of `full.sysout`, compile or install a disposable arithmetic-plus-branch function; record its actual bytecode, then trace one taken and one not-taken execution in the identified `ldex`. Compare the emitted opcodes and entry/exit PC and value result, not just Lisp output. | Compiler emission and released dispatcher agreement for those paths. |
| `TODO-RUNTIME-UFN` | In that isolated image, inspect the selected UFN entries and trace an instruction with a synthetic nonnumeric atom in each operand position through fallback frame creation and return/abort; observe incoming argument order and whether control returns to the original or successor PC. | Image-dependent fallback identity, argument protocol, and Lisp-visible condition/resumption. |
| `TODO-RUNTIME-JUMPXX-BACK` | Trace a well-formed, bounded backward `JUMPXX` in the distributed x86-64 executable with a checked backward target and a step limit; compare opcode PC and destination for e.g. logical bytes `b1 ff fc` (candidate displacement −4). Do not infer a cross-compiler rule from that result. | Actual negative word displacement for the specified binary. |
| `TODO-RUNTIME-BOX-AND-IRQ` | Separately trace an immediate-boundary allocation through the real allocator and a forced taken-branch check through interrupt dispatch. Record allocation identity/payload, or check-entry, handler and resumed PCs and condition depth, respectively. | Heap/service and interrupt continuation behavior beyond the step boundary. |

## Artifact identities and sources

| Artifact relative to the release root | Bytes | SHA-256 |
| --- | ---: | --- |
| `maiko/linux.x86_64/ldex` | 1,285,520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| `medley/loadups/full.sysout` | 11,510,272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |

Primary sources are the [pinned Maiko repository](https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40),
the [pinned Medley repository](https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57)
and the public distribution named above. Record source revisions and artifact hashes
independently: release pairing is not a proof of build reproducibility. Release
files and upstream source remain local research inputs; the tracked deliverables
contain original descriptions and synthetic fixtures. Last verified: 2026-12-13 UTC.
