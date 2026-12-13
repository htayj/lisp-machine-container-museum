---
type: Reimplementation Specification
title: Medley XCL top-level evaluation and history reimplementation specification
description: An already-read form contract for the XCL Exec's input, primary-value, multiple-value, and event histories on the pinned Medley full image.
tags: [medley, xerox-common-lisp, evaluation, history, reimplementation]
timestamp: 2026-12-13T04:46:38Z
---

# Medley XCL top-level evaluation and history reimplementation specification

## Status and reconstruction claim

An XCL Exec records an ordinary form before evaluation and records its values only when the evaluator returns normally. The two updates are not atomic: after a failed evaluation, the attempted form is visible in `+` and in the event log, but it does not displace the previous result in `*` or `/`. Zero values are a normal completion, not a failure and not one `NIL` value.

This specification targets one profile, **XCL-FULL**, the ordinary top-level Exec in the Linux x86-64 [Medley `261130-635f9f8f` / Maiko `260319-9259716e` release][release], booted from the verified `full.sysout` with the distributed greet file. Its boundary starts at one ordinary **already-read Lisp form** and ends at the history update and ordered result delivery. The compatibility claim covers this language subsystem only. It does not extend to the Exec application, another Medley release, or Common Lisp in general.

## Compatibility profile and levels

| Level | Compatibility claim | Exclusions |
| --- | --- | --- |
| **L1** | Semantic reconstruction and black-box behavioral compatibility for the exercised ordinary-form paths, including error and zero values | Full interpreter/compiler, conditions and debugger protocols, source/API closure, object layout, binary format, timing, and appearance |
| **L2** | L1 plus the source-defined ordinary-event adapter behavior below; unexercised parts must be tested against pinned source and are not claims of runtime verification | Full Exec command/history language, live profile switching, read/print syntax, concurrent Exec scheduling, persistent-world behavior |

## Normative language and evidence codes

`MUST` marks a requirement at the stated level. `S` cites pinned readable source; `A` identifies a distributed artifact or build record; `R` is direct observation on that artifact; `M` is documentation; `I` is a reconstruction interface, not a historical ABI. A source rule does not become a runtime observation merely because other rules agree with the image. No compiled function body is independently decoded here.

## Evidence ledger

| Subject | Pinned source (`S`) | Artifact, runtime and reference witnesses |
| --- | --- | --- |
| Profile and loop | [PROFILE: Xerox Common Lisp profile][profile]; [CMLEXEC: per-Exec bindings and loop][loop], [binding defaults][defaults] | `A`: `full.sysout`; `R1` and `R2`: booted `Exec (XCL)`, XCL readtable, XCL-USER package; `M1`: Medley manual, chapter 13; `M2`: release launch manual |
| Ordinary forms and history order | [CMLEXEC: noncommand branch and value bookkeeping][event]; [single-form `EVAL-INPUT`][eval-input]; [CMLEVAL: evaluator entry][eval]; [CMLUNDO: undo wrapper][undo] | `A`: `lisp.dribble` identifies bootloaded `CMLEVAL`, `sources/CMLEXEC.LCOM`, and `sources/CMLUNDO.DFASL`; this corroborates load lineage, not an exact compiled/source match. `R1`: input and value history, error, sentinel and cons separation. `R3`: nested `CL:EVAL`, live binding shifts and shared value-list identity. `M3`: Common Lisp reference |
| Retained events | [CMLEXEC: event and history definitions][records], [allocation][allocation], [defaults][history-defaults] | `R2`: failed event retained without values; zero and singleton NIL stored distinctly. `R4`: two Execs and allocation order; `R5`/`R5b`: retention, pending-record predicate and disabled logging. `M1`: history allocation order and retaining failed input |
| Result delivery | [CMLEXEC: completion and `EXEC-PRINT`][event], [output function][printer] | `R1`/`R2`: ordered prints, no result for zero values, one result for singleton NIL. `R6`: delivery failure after commit; `R7`: handled return versus debugger abort. `M3`: primary and all-value variables |

The source witness is `sources/CMLEXEC` at `635f9f8fa16766529d24b1d09987369b2bdfcc57`, not the distinct `CLTL2/CMLEXEC` in the same checkout. The release build transcript names the `sources` path. The [full loadup][full-build] and the release inventory establish the base Lisp loadup lineage; they are not execution traces of the probes.

## Ownership and semantic data model

```text
Exec reader, command dispatch, window and debugger (outside this contract)
    -> already-read ordinary-form submission
        -> event and dynamic history bindings (this contract)
            -> existing Lisp evaluator; optional undo instrumentation
        <- ordered completion values, or abnormal transfer
    <- ordered result delivery to the caller's output sink
```

The input is a Lisp object `F` that the caller has already classified as an ordinary form, not command syntax, a read error, an EOF marker, a blank line, or a bare `NIL` submission. Historically the loop skips the singleton reader batch `(NIL)` before `DO-EVENT`; evaluation of `(values nil)` or `(quote nil)` is different. Parenthesized forms with operators named like commands are not the same input as commands with a leading bare name. Neither reader behavior, batched/eval-quote application input, nor command dispatch and replay are in scope. The analyzed path invokes Lisp evaluation on the supplied object, not on source text. It owns **no gestures or bindings**: window focus, keys and modifiers, prefixes, pointer actions, Help, submission timing and error dialogs belong to the upstream reader, Exec and native Medley window system, not this boundary. No CLIM layer is required by the path from `DO-EVENT` through `EVAL-INPUT`. (`S`: [loop][loop], [reader][reader], [event][event], [eval-input][eval-input])

| State | Meaning | Scope |
| --- | --- | --- |
| `-` | Original current form; from the perspective of the next form this is replaced before evaluation | Per Exec |
| `+`, `++`, `+++` | The three older `-` values, newest first, including attempted forms that fail inside evaluation | Per Exec |
| `*`, `**`, `***` | Three eligible primary results, newest first; zero values contribute `NIL`; `IL:NOBIND` is ineligible as primary | Per Exec |
| `/`, `//`, `///` | Three normal-completion value lists, newest first; list order equals return order | Per Exec |
| Interlisp `IT` | Legacy primary-result cell, updated with `*` on this path | Global, not a substitute for `*` |
| Event | Owner Exec ID and serial, original input, primary slot, and optional ordered results property | One record per occupied ordinary event in `LISPXHISTORY` when enabled |

These are dynamic Lisp variable bindings, not an immutable history service. Bare XCL uses the Common Lisp history symbols, including `CL:+`, `CL:/` and `CL:-` (`R1` verifies those three symbol identities). Function cells, such as arithmetic `+`, are independent. `EXEC` dynamically rebinds its copies from the values visible on entry; declarations default these symbols to `NIL` when uninitialized, but a booted image or an inherited binding can already contain state. Return from the enclosing Exec restores the enclosing dynamic bindings. `IT` is not in the per-Exec list; Medley documents it as global. In `R4`, two live top-level Execs retained separate input and result histories while both read the same latest `IT`. (`S`: [loop][loop], [defaults][defaults], [event][event]; `M1`; `R4`)

An event with a form but no completed results MUST remain distinguishable from one with zero results: the former has the not-yet-evaluated primary marker and no `LISPXVALUES` property from this boundary; the latter has primary `NIL` and a present property whose value is the empty list. Singleton `NIL` has primary `NIL` and a one-element list. Other bookkeeping properties, for instance undo information, may exist independently. (`S`: [records][records], [event][event]; `R2`)

## Normative lifecycle and ordering

1. **Preparation (L2).** The outer loop resolves a current history event before getting input. For an ordinary event, make a separate cons graph first, then store the original form in the event's input slot (historically in a one-item batch). The copy preserves cycles and sharing among conses but does not clone non-cons leaves; the original is the object retained in `-` and subsequently in `+`. With the shipped undo facility enabled, run the undoable-form transformation on the disposable copy after recording the input but before evaluation; exact rewriting rules and later manual undo are out of scope. Make the current event available to the evaluator/undo instrumentation. A setup failure before the input-history update is not an evaluation failure and need not reach that update. (`S`: [loop][loop], [event][event], [`COPY-CIRCLE`][copy], [undo][undo]; `R1` distinguishes the evaluator's quoted cons from the matching cons in `-`.)
2. **Start evaluation (L1).** Shift the input bindings once, then evaluate the prepared form once, in the existing Lisp dynamic environment and normal top-level (null lexical) environment. A nested `EVAL` or function call is not another top-level submission and MUST NOT cause a second shift. Return the entire ordered sequence of evaluator values to the boundary; neither packing them into a single value nor substituting one `NIL` for no values is equivalent. (`S`: [event][event], [eval-input][eval-input], [eval][eval]; `R1`, `R3`)
3. **On normal return (L1).** Shift the all-value history, then shift primary history and assign `IT` unless the first value is the exact symbol `IL:NOBIND`. A same-named keyword or a secondary `IL:NOBIND` is not the guard. Select `NIL` as primary if there is no first value. Set the event's primary (even for `IL:NOBIND`) and mark the all-value property present, if an event is enabled. Use live bindings at this point, not a snapshot taken before evaluation; an explicit in-form write to a history binding is not undone by this boundary. (`S`: [event][event]; `R1`/`R2` for ordinary values, zero, error, and the first-value sentinel; `R3` for live result bindings; other sentinel positions are source-derived.)
4. **Deliver (L1).** Only after bookkeeping, deliver each result independently and in order. Zero values cause no result delivery; form-written output and error messages are not results. Historically `EXEC-PRINT` requests a fresh line and writes an escaped representation to the terminal I/O stream per value. The contract is the order and number of result emissions, not the layout or printed spelling of every object. In L2 the stored list is the value-list object also assigned to `/`, not a second copy. (`S`: [event][event], [printer][printer]; `R1`/`R2`/`R3`)

Equivalent bookkeeping pseudocode (`I`; `shift(new, a, b, c)` reads the old `a` and `b` before overwriting their positions):

```text
working := copy_cons_graph(F)
if event exists: event.input := F
prepared_form := prepare_for_evaluation(working)
shift(read(-), +, ++, +++)
write(-, F)
V := collect_all_values(evaluate(prepared_form))  # may leave abnormally
shift(V, /, //, ///)
primary := first(V) if nonempty(V) else NIL
if primary is not IL:NOBIND:
    write(***, read(**))
    write(**, read(*))
    write(IT, primary)
    write(*, primary)
if event exists:
    event.primary := primary
    event.completed_values := present(V)
for result in V:
    deliver(result)
```

In L2, top-level event allocation uses an enabled history log shared by Execs and ordered newest allocation first, even when the owners complete in the opposite order (`R4`). Look at the newest record for the same owner, skipping records of other owners; reuse it only if both its input and the **entire property tail** are `NIL`. Do not scan past a non-reusable record of that owner. The top-level loop passes `FIRST-ONLY` false; the separate first-entry-only mode of nested Execs is outside this rule. The pinned constructor leaves a dummy cell, so a newly allocated event's property tail is `(NIL)`, not `NIL`. In `R5` an untouched reservation was not reused, even though it had no named properties. A synthetic reservation whose tail was actually cleared to `NIL` was reused, including behind another owner's newer reservation. An occupied failed event is not reusable either. An independent adapter need not expose the historical list layout, but must preserve the distinction between the default dummy tail and an actually absent tail. (`S`: [records][records], [loop][loop], [allocation][allocation], [property-tail][property-tail]; `R5`; `I`)

On new allocation advance the serial and prepend, trimming the oldest entries beyond the capacity (100 in the selected profile). The manual's broader description mentions a modulus of 1000; the source initializes `MOD` to 100 and does not apply it here. `R5` observed the first trim at serial 101, with prompt and stored serial both still 101. This is not a long-run overflow claim or a numbering contract for legacy event types. Once history is disabled and the loop reaches a new prompt, omit event mutations, not the dynamic result histories; the form that disables logging can still complete its already-reserved event. Undo preparation is controlled separately by `*EXEC-MAKE-UNDOABLE-P*`. In `R5b` a direct undo-save recorded a `SIDE` entry with history on; with history off it returned without an event while result bookkeeping and delivery still ran. This does not cover manual undo or every callback. Capacity changes and general reader recovery remain outside scope. (`S`: [loop][loop], [allocation][allocation], [prompt][prompt], [history-defaults][history-defaults], [undo-save][undo-save]; `M1`; `R5`/`R5b`)

### Failure, abort and extension boundary

An abnormal exit from the evaluator does not reach the value commit. Retain the input shift and occupied event without adding a completion; do not roll back side effects already performed by the form or pretend the form returned zero values. The boundary itself leaves the previous result bindings and event completion fields unchanged; explicit form-side writes, including writes through an internal event handle, are not undone. If a condition is handled and execution returns values normally, it takes the normal-completion path. If the sink fails after commit, the source provides no rollback of committed values and can already have delivered a prefix. The default image returned to the top-level prompt after the synthetic `ERROR`; this does not specify every debugger policy or restart. The contract requires ordered single submissions to one context, not locking across arbitrary callbacks or a guarantee of atomic mutation under process interrupts. (`S`: [event][event], [loop][loop]; `R1`/`R2` for pre-return failure, `R6` for post-commit sink failure, `R7` for a handled condition and the debugger's non-returning `^` command. Other restart behavior is outside the contract.)

The selected extension seam is the evaluator call and result sink, which an independent implementation can supply as callbacks (`I`). No general extension registration is required. The source has evaluator/profile and Exec command configuration, but the normal Common Lisp arm of `EVAL-INPUT` explicitly calls `CL:EVAL`; it does not blindly invoke any function stored in `XCL:*EVAL-FUNCTION*`. `IL::EXEC-EVAL` is **not** the interface being reproduced: its separate source body calls `EVAL-INPUT` and records `IT` and event values without the `DO-EVENT` input/star/slash shifts. Raw `CL:EVAL`, `EXEC-EVAL`, command entry, and the ordinary Exec path are not interchangeable. The historical callable signatures, internal event layout and profile package setup are not compatibility requirements. (`S`: [loop][loop], [`EXEC-EVAL`][exec-eval], [eval-input][eval-input])

## Conformance tests

Each list-reading probe is itself a submitted form, so it modifies histories **after** the values it reports have been read. Use the rows as independent fixtures unless noted. Compare semantic Lisp objects, ordered sink calls, and event status, not font or prompt pixels.

| Test | Setup and action | Expected trace |
| --- | --- | --- |
| `T-roll` L1 (`R1`) | Submit `(values 11 12)`, `(values 21 22 23)`, `(values 31 32)`, then `P = (list * ** *** / // /// + ++ +++ -)`. | Initial value deliveries `11,12`; `21,22,23`; `31,32`; `P` reads `(31 21 11 (31 32) (21 22 23) (11 12) (VALUES 31 32) (VALUES 21 22 23) (VALUES 11 12) P)`, where the last item is the form `P` itself. |
| `T-zero` L1 (`R1`, `R2`) | Seed with `(values 41 42)` then `(values 51 52)`; submit `(values)` and then `(list * ** *** / // /// +)`. | No delivery for `(values)`; next result is `(NIL 51 41 NIL (51 52) (41 42) (VALUES))`. Event success with present empty values. |
| `T-nil-value` L1 (`R1`, `R2`) | Seed `(values 61 62)` then `(values 71 72)`; submit `(values nil)` then the same inspection as `T-zero`. | Deliver `NIL` once, then `(NIL 71 61 (NIL) (71 72) (61 62) (VALUES NIL))`. Event success with present singleton list. |
| `T-fail` L1 (`R1`, `R2`) | Submit `(setq med-xcl-flag :before)`, `(values 81 82)`, then `F = (progn (setq med-xcl-flag :mutated) (error "synthetic XCL probe"))`. Inspect with `P = (list med-xcl-flag * ** / // + ++ -)`. | No result for `F`; diagnostic is a separate channel. `P` reads `(:MUTATED 81 :BEFORE (81 82) (:BEFORE) F (VALUES 81 82) P)` where `F` and `P` stand for the actual forms. `F` is still recorded and has no completed values. |
| `T-nobind` L1 (`R1`) | Submit `(values 91 92)`, `(values 'il:nobind 93)`, `(list * / +)`. | The sentinel and `93` are delivered in order; the last form reads `(91 (IL:NOBIND 93) (VALUES (QUOTE IL:NOBIND) 93))`. A white-box variant asserts `**`, `***`, and `IT` did not shift with the sentinel. |
| `T-order` L2 (`S`, `R1`, `R6`) | Instrument a test evaluator and sink; submit an ordinary quoted-cons form. Test on the image with `(eq (quote (med-xcl-marker)) (second (second -)))` for the cons distinction. | Evaluator sees staged input, pre-result histories and a separate cons; image probe returns `NIL`. Sink sees completed values; fail the sink during delivery of a second result and check that history stays committed. |
| `T-nested-live` L1, plus L2 identity check (`R3`) | Submit `A = (values 81 82)`, then `F = (progn (setq * :side / (list :side)) (cl:eval (quote (values 91 92))))`, and inspect using `P` below. | Deliver `91` and `92` once each; `P` reads `(91 :SIDE (91 92) (:SIDE) F A P T)`, where `F`, `A` and `P` stand for the actual forms. The previous primary and all-value history positions reflect writes made by `F`, not the initial values `81` and `(81 82)`. Input history does not contain the inner form as a separate event. For L2 the last `T` confirms object identity between `/` and the immediately previous event's value list. |
| `T-interleave` L2 (`R4`) | Open two Execs; submit A's seed at 5 before B's at 4, then inspect A and B as below. | `*`, `/`, and `+` refer to the respective seed; `IT` is 221 in both. The allocation log still places 5 ahead of 4. |
| `T-retention` L2 (`R5`, `R5b`) | Start with the greet entry and advance through serial 101. Compare default and explicitly cleared reservations on a scratch log, check an occupied failed event, then disable logging. | First trim at 101; no serial or prompt wrap at 100. An untouched default reservation is not reused; one with input and tail both `NIL` is. Failed input remains occupied. With logging off, dynamic histories and result delivery work; the saved log's index does not advance. |
| `T-abort` L1 with L2 event check (`R7`) | Handle an `ERROR` in the form and return `:HANDLED, 63`. Force a separate error into the debugger and take its non-returning `^` command. | Handled form commits and delivers both values. Aborted form is visible in `+` but has no completed event values; `*` and `/` still hold the handled result. |

### Remaining nonclaims

The runtime probes close these selected cases, not arbitrary scheduler interleavings, debugger restarts that resume evaluation, or capacity/serial arithmetic at machine limits.

## Preserved-system comparison procedure

`R1`, `R2` and `R3` were collected 2026-12-13 UTC using the [Medley computer-use harness](../../scripts/medley-computer-use.py), session `med-xcl`, separately started generations `000001-5fabaa13f336`, `000002-e6cbada77faf` and `000003-e16949fe2a3b`. For each, start a fresh verified run with `start med-xcl`, wait for the `Exec (XCL)` prompt, focus via `mouse med-xcl 210 304 --button 1`, and send each parenthesized form as a separate `type med-xcl FORM` action. On this input path the closing parenthesis submits; `key med-xcl Return` was used only for the bare atom `nil` in `R2`. These are harness-driving gestures, not evaluator bindings. Capture the window after each probe with `screenshot med-xcl LABEL` and compare to the table. See the [guided session](../tour/medley/guided-session.md) for the separately reviewed visual example of reusing `*`; no raw probe image is published here.

`R1` ran `T-roll`, an initial zero/singleton inspection using the same full-history inspection as `T-roll`, then `T-zero`, `T-nil-value`, `T-fail`, `T-nobind`, the `T-order` cons probe, and the package identity check `(list (eq '+ 'cl:+) (eq '/ 'cl:/) (eq '- 'cl:-))` → `(T T T)`. It also attempted an event lookup that did not yield evidence. `R2` submitted `(values 11 12)`, `(values)`, `(values nil)`, and `(error "synthetic XCL event probe")` at events 2–5, then checked retained forms and event results. The decisive checks were:

```lisp
(let ((e (find 5 (car il:lispxhistory) :key (function caadr))))
  (list (not (null e)) (consp (car e))
        (equal (caddr e) il::*not-yet-evaluated*)
        (getf (cdddr e) (quote il::lispxvalues) :absent)))
;; (T T T :ABSENT)
(mapcar (function (lambda (n)
                    (getf (cdddr (find n (car il:lispxhistory) :key (function caadr)))
                          (quote il::lispxvalues) :absent)))
        (quote (2 3 4)))
;; ((11 12) NIL (NIL))
```

The event indexes above are from the fresh boot and the initial greet entry; use the observed indices if the fixture changes. Two earlier lookup attempts tried the wrong accessor or a scalar where an event spec list was required; neither is an event-lookup contract. Finally, `R2` sent `(values 101 102)`, bare `nil` plus Return, then `(list * / +)` → `(101 (101 102) (VALUES 101 102))`. This verifies no ordinary history shift for that bare submission, not pending-event ID reuse.

`R3` ran `T-nested-live` at events 2–4. It used the top-level inspection form `P` below: `P` itself is the newest allocated event, so `SECOND` selects `F`'s event while the result bindings still reflect `F`'s completion.

```lisp
(list * ** / // + ++ -
      (eq / (getf (cdddr (second (car il:lispxhistory))) (quote il::lispxvalues))))
```

All three generations used authenticated Xvfb at `1280×960×24`, XTEST enabled, MIT-SHM absent and no TCP listener requested. The selected `Medley` window was XID `2097153` at `0,0`, `1222×822` (each capture is the selected full window); capture pixels are row-major RGB8 with no alpha. The Maiko launcher used Bubblewrap user, PID, IPC, network and UTS isolation, no host-home mount, a read-only release mount and a private writable state directory. Tools: Python 3.14.8, Linux x86-64 7.3.0, Xvfb 21.1.24, Bubblewrap 0.12.0, xdotool 4.20260303.1, xdpyinfo 1.4.0 and ImageMagick 7.1.2-35; exact tool bytes and ordered dispatch actions are in the ignored run records. Run-record schema 1 (`R1`, `R2`): harness SHA-256 `21bfc6ce418a0e91e31a4ebc3dacc81653252cbb7d7e22e815438b3369ee612f`, launcher `00f6ae23df9baabd99ccd54b79fde64dfe4281181eae497779e17d5b1edd4878`. Schema 2 (`R3`): harness `0e61c58282b9fccefee9380e7e952082cf9c017d71a3b847c0ab290aa3bc2650`, launcher `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`.

| Run and local capture ID | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | --- |
| `R1 0002-rolls` | `07893b2ad78b85a96760fcc048ad89df57f52ab9bb9be6e969b3206dce847fdf` | `7a5f641eca98b56e891049bfd58327c58722ec23293b821788576e2e881daea3` |
| `R1 0005-zero-compact` | `dc61960f1ed74d223afbb80b4a752337c806ff3fef6ba948ab8cad1eb5997fa5` | `be0d0b57ba1d942dc3039a8e8505acf9d60f49f1c6e88c3f9919f6c0b351bfa7` |
| `R1 0006-nil-compact` | `11d87c99537091cbfd19ba43df2b7269f2cee544c8ec5424e791815c82239a7b` | `a478b2711f168ddf8e76f4728bb9562d1aa9a018ab5894feb25e9bb274d24769` |
| `R1 0008-recovered` | `315ee917f42683fd617830b2ca85908978c6a5ce53fbc63ed7006e682bfa427f` | `18ee56e82a8e74408ac8164f2dc10508fb6b8ae4eb79411c6934df04a248bebc` |
| `R1 0010-nobind-state` | `586efc8afea9deb5eb7c1df11ed1945e5cd26375cc043c0c088c182d862e56d8` | `2cac32b8681859c814d9d14f79667e7f38c3b997fc1a3cb1da1672a9a8ab900f` |
| `R1 0011-internals` | `fba6997af34fb3f781aec6af7f4fc6e163d24d1b42bf6f43b184b1d963f361d5` | `1f442c1ff65222af6e37d8a201a652e9be0b390271acc2b734c5c9c732234215` |
| `R2 0003-failed-record` | `e1e21dd998962b36028d679d762e5dc968769667ff3c22c7ba038d68cdeaa512` | `5b59000ef9e991cd7ba232a2ee7fbc4d7b502b3fd73962764ba31708becc20d9` |
| `R2 0004-result-records` | `2832c8e3be96789adf2ef4d279bc7b5f81c589dae504a2319822d2561a9c21b6` | `4c2adbf0200bf0fafcfa9c5d1fd3932be45d1bb3f137b6a27e4223b5db7f7265` |
| `R2 0005-bare-nil` | `89dacdaead13878aa6edf430a9c867f0c6e633e6f9a885bbef167df2ff73a040` | `5a1e6a9489b68f3a85fc3b882b796e7c6402b37356230db040bb5492e3134d19` |
| `R3 0001-nested-live` | `5f405652a08d73b7fca7ca68e242b2b73242fd66985578c496bc808e7d9ed5e7` | `d36967c03e92f39204c12df3e1ad23e48bd826f68915ff4960801135381b9b04` |

Finish with in-guest `(il:logout)`, then verify `status med-xcl`. For all three generations the harness recorded `launcher_exited` with launcher return code 0, no host termination sent to the launcher, and Xvfb exit 0 after its own teardown signal. All three recorded `forced_stop=false`, `state_may_be_incomplete=false`, and the unchanged release sysout hash. The newer `R3` record distinguishes `natural_wrapper_exit` with no direct guest exit status, no wrapper kill escalation, and unknown guest-save verification. Private `lisp.virtualmem` after `R1`: 11,549,696 bytes, SHA-256 `14623485b8982d51b9b793e8358d97d4af619e9c3fbd1f9bbae0884330c20d63`; after `R2`: 11,550,720 bytes, SHA-256 `83e03d3d9c4abe8e99c10189609f5d9757cef45f724fce21008781edba74d7f4`; after `R3`: 11,548,672 bytes, SHA-256 `7dd4b51e8fcf9a278bf0b79358c462748cf6a5731a40bad4417ef58cd81c9540`. No output was reopened to verify in-guest persistence. Raw captures, sidecars, logs, credentials and private sysouts remain local under the ignored session tree.

### Follow-up runtime comparisons

**R4 — separate histories and a shared log.** In the initial Exec (A), save its handle with `(defvar *a* (il:this.process))`, then open B with `(defvar *b* (il::add-exec :profile "XCL" :region (il:createregion 640 300 440 320) :id "B"))`. Submit `(progn (il:tty.process *b*) (values 111 112))` in A at prompt 5. The capture before the next submission shows A waiting at 6 and B still waiting at `B/4`. Submit `(progn (il:tty.process *a*) (values 221 222))` in B at `B/4`. Then in A, submit the following on one line:

```lisp
(progn (format t "~&~S~%" (list * / + il:it (mapcar #'caadr (subseq (car il:lispxhistory) 0 4))))
       (il:tty.process *b*) (values 'il:nobind))
```

A reports `(111 (111 112) A-SEED 221 (7 6 5 4))`, where `A-SEED` is the actual form from prompt 5. B's older reservation 4 remains behind 5 even though B completed after A, and B's new reservation 7 precedes A's current event 6. The sentinel leaves `IT` unchanged. Submit `(list * / + il:it)` in B: it reports `(221 (221 222) B-SEED 221)`. The inspected `+` has already shifted from the respective seed's `-`; it is not the pre-inspection value of `+`. No other ordinary form intervened in either Exec between its seed and its inspection. The TTY switches occur **inside** those forms and are not evaluator bindings.

**R5 — retention and reuse.** At prompt 2 check `(list (length (car il:lispxhistory)) (cdr il:lispxhistory) (caadr (caar il:lispxhistory)))` → `(2 (2 100 100) 2)`. At 3–98 submit `(quote n)` for `n` from 1 to 96. At 99, 100 and 101 repeat:

```lisp
(let ((es (car il:lispxhistory)))
  (list (length es) (caadr (first es)) (caadr (car (last es))) (cdr il:lispxhistory)))
```

These read the log after their own reservation and reported `(99 99 NIL (99 100 100))`, `(100 100 NIL (100 100 100))` and `(100 101 2 (101 100 100))`. The oldest greet record was still present at 100 (its legacy ID has no `CAADR` serial), but was gone at 101. At 102 send bare `nil` plus Return; the prompt advances to 103. Submit `(error "retention failure")`, then inspect the second event in the log from the next ordinary form: it is 103, with nonempty input and no `LISPXVALUES`. Find 102 with `FIND` and `:KEY #'CAADR`; it had input `NIL` and tail `(NIL)`.

On a separate scratch history list `(list nil 0 100 100)`, define `NEXT-E` to call `IL::GET-NEXT-HISTORY-EVENT` with this list, the owner argument, `">"`, and false `FIRST-ONLY`. Calls for owners `:A`, `:B`, `:A` produce serials `(3 2 1)` in newest-first order and distinct `:A` objects. In that same scratch log, allocate for `:C`, use `(rplacd (cddr a) nil)` to clear that record's property tail (with `a` bound to the record), allocate for `:D`, then allocate for `:C` again: `EQ` with the first `:C` succeeds and no new serial is allocated. This is a direct allocator probe, not an assertion that ordinary input ever creates a cleared tail. In this run the cleared-tail check was performed in the separate `STACK-OVERFLOW` debugger after printing the restored log; an attempted `SETF` tail assignment was rejected there, then `RPLACD` succeeded. The check calls the allocator directly on the scratch log and does not depend on debugger-specific event allocation.

**R5b — disabled history and undo.** Submit `(progn (il:undosave (list 'identity :probe)) (values))`; `(list (il:listget1 (second (car il:lispxhistory)) 'il:side))` then reports `((1 (IDENTITY :PROBE)))`. Save the log with `(defvar *h* il:lispxhistory)` and disable with `(setq il:lispxhistory nil)` at event 5. At the unnumbered prompt submit `(progn (il:undosave (list 'identity :probe)) (values :one :two))`, which delivers both values; `(list * / (null il:lispxhist) (null il::*current-event*) (cadr *h*))` → `(:ONE (:ONE :TWO) T T 5)`. Restore with `(progn (setq il:lispxhistory *h*) (values))`. Avoid returning the restored log itself to the sink: a separate `R5` restoration attempt printed the log and entered `STACK-OVERFLOW`. The disabled-run observations precede that diagnostic; printing or restoring cyclic logs is not a conformance claim.

**R6 — sink failure after commit.** In a fresh single-Exec run, save the original function cell of `IL::EXEC-PRINT` in `*REAL-SINK*` and initialize `*SINK-WITNESS*` to `NIL`. Define these two functions and seed with `(values 81 82)`:

```lisp
(defun note-sink (v)
  (push (list v * / (getf (cdddr il::*current-event*) 'il::lispxvalues :absent))
        *sink-witness*))
(defun probe-sink (v)
  (note-sink v)
  (if (eq v :reject)
      (progn (setf (symbol-function 'il::exec-print) *real-sink*) (error "sink rejection"))
      (funcall *real-sink* v)))
```

Submit `(progn (setf (symbol-function 'il::exec-print) #'probe-sink) (values :print-me :reject))`. The original sink prints only `:PRINT-ME`; the second call restores the cell and signals. At the next prompt, `(list * ** / // il:it (reverse *sink-witness*))` reports the history state `(:PRINT-ME 81 (:PRINT-ME :REJECT) (81 82) :PRINT-ME ...)`. The trace contains two entries, for `:PRINT-ME` then `:REJECT`, each observing `*` already `:PRINT-ME` and both `/` and event values already `(:PRINT-ME :REJECT)`. This directly tests commit before the **first** delivery and persistence after the second fails.

**R7 — handled condition versus debugger abort.** At event 2 submit `(xcl:handler-case (error "handled probe") (xcl::error (c) (declare (ignore c)) (values :handled 63)))`. Observe both results. At 3 submit `(let ((il:helpflag 'il:break!)) (declare (special il:helpflag)) (error "abort probe"))`. Wait for the `SIMPLE-ERROR` debugger, then type bare `^` and press Return. At the recovered main prompt evaluate `(list * / (car +) (getf (cdddr (find 3 (car il:lispxhistory) :key #'caadr)) 'il::lispxvalues :absent))` → `(:HANDLED (:HANDLED 63) LET :ABSENT)`. The debugger itself had a prompt at event 4; it did not complete event 3. This exercises [the debugger's actual abort path][debug-abort], not a default diagnostic or a resuming restart.

These follow-ups were captured on 2026-12-13 UTC. Use the same focus and one-line form delivery as above, with each session below started fresh. The sandbox, verified release, window geometry, and tool versions match `R3`. Schema 2 records the same launcher hash as `R3`. `R4`, `R5b`, `R6`, and `R7` used harness `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce` throughout. The `R5` harness changed on disk during the session: launch used `f91aa4ab84a5357a51ca2bc2c2351298c373c0f52f00f853f8ae6431e696bb09`; input intents 1–195 and captures 1–2 used `480101f67aa9b77248f10eee61a4037116d575f8bd5d05ce629d2af99364fdb8`; input intents 197–201 used `b0c17edd2573978cc0fba4d12f7258cb5767017a7574ad0e8235929996013e3b`; input intents 203–233 and captures 3–7 used `768b387ad29540a74a4f1b9587611bd7e6b656fa70ba1109ad5aef16f2039258`; input intents 235–249 and captures 8–9 used `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`. Intent ranges refer to the sequence IDs in the action journal; outcome records use the intervening IDs. Join capture sidecars to `run.json` for termination. For each evidence run, `(il:logout)` was followed by natural wrapper exit (code 0), no launcher termination signal or escalation, and Xvfb exit 0 after teardown. `forced_stop=false`, `state_may_be_incomplete=false`, and the base sysout hash was unchanged. Direct guest exit status and guest persistence were not verified. Earlier exploratory generations are not used as evidence below; the first sink and debugger generations needed harness stop after separate reader diagnostics, not after the successful sink or abort probes.

| Run, session and generation | Final private `lisp.virtualmem` bytes | Private SHA-256 |
| --- | ---: | --- |
| `R4 t13c-xcl-interleave 000003-fb87f8ed8e6f` | 11,568,128 | `f48fd3dd0a889501c4df6b74b3553b523bff90796d87be5425e3080e6da4a1cb` |
| `R5 t13c-xcl-retention 000001-4ce7ffdab33d` | 11,661,824 | `ab8e2ac84726c0d2a52290bdd7efb8be30b0e06635c43e9e7477f0abfe573456` |
| `R5b t13c-xcl-undo 000001-7c383c1e792a` | 11,548,672 | `648bfffabc367a0537efd0fb1d32db9ff678e4eebf52ef57963e50d46da626c8` |
| `R6 t13c-xcl-sink 000002-0077cf83bfc9` | 11,549,696 | `1c4f159a409926757ee9ae9a0c69a49146d90a974e54b8cc5e71ec1cf570b1fd` |
| `R7 t13c-xcl-debug 000002-f8ecf67b453a` | 11,557,888 | `81953ac945d91a7f58f93d3c81ae7d3d0c9e398ac13e30676f250961c1c9591e` |

The following are full-window captures kept local, not selected for publication:

| Run and local capture ID | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | --- |
| `R4 0001-both-pending` | `4ca90f2837e9c00d7e73b01423538b48967b6e31144c34568dc39877c741e743` | `a3aca4a2009e9e0b7167d95be4864dfc1b013c61733d4d6a2519aaef517205b6` |
| `R4 0002-paired` | `db914cccc0a4c51408810e053dae75928e7db0868bddbf45c156bc8689a1eeb4` | `7d8a2f2b8f0fc76b5928a7c953bdd49dfe99d0aa08643888a9b0f0fcd3d2fca5` |
| `R5 0003-trim-and-mod` | `e8ea1abc04813ea84143862ead14287064f43fe17334290f096f7e99081fd70a` | `f733b128db13f32dcac85ce867bf630105afd336351af7fe537849b85b1cb81e` |
| `R5 0005-failed-occupied` | `a05d118485b60b3452620a1fea5444e8f8f37bb7ee577aed22b4d063c8ccb769` | `5ff09e233878e58302347af22812983235a28d3aa89c47c273206d85790e7001` |
| `R5 0006-allocator` | `4ecbcc62f76ffb9412af66ff4971699fb9fde361803156d62a587aaa4ff65aa8` | `d71c3b64556ce139e7b025b8eabf0624ce622c288ce04fa85875f14878eb9e3b` |
| `R5 0009-cleared-tail` | `10f41684057b175fb463504d58e53e639a2eb5cbf71a0503a7dd884a96a78cc6` | `1f72dcb6740a5d8723cf77bfbd5f8a7504a830ec4ae24af36708168901cdbde0` |
| `R5b 0001-undo-without-event` | `2582e7e0e8c2da3c1346aec3247de6d645a282b472905eee96e688ca1df7869f` | `fb8547b3420f5b3cac111524764d639418d1ab33c520c920fa403df33fa778bf` |
| `R6 0001-sink-committed` | `305621487315b97f7ab1581a123dc1ebea79721fe032166a6e805538ec037b98` | `7f0161e695ae118d06210adb4a7eb9859678710a1e70a8d075e378627e941dca` |
| `R7 0001-handled-case` | `8ce883beaf5db2d9eb2588bd15915515dc46f08a1146215bdbcd6981db3a6658` | `73dc772e592bd36ec0e87f9a590f08b9b34db62c15778ea6bccff4d27efc60c5` |
| `R7 0002-debugger-entry` | `38a148b6c3072b5404b4482a0ff8bffb190c18393491a35939cef279e8e91448` | `4e81baa0c11bcc629d1ecb8d89c648d70547a545f20f04c8ce5589f05efe5a18` |
| `R7 0003-abort-return` | `5c0220d064a34f7aa72a8c9ebc145dcfce8266ea2d191681153d33d988d5979f` | `230c03d6262aef7c1edbb628f317697a6474aae41f9ca7b379ce72df04a2e2a7` |

## Artifact identities and primary sources

| Artifact (`A`) | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` | 183,306,570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `medley/loadups/full.sysout` | 11,510,272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `maiko/linux.x86_64/ldex` | 1,285,520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| `medley/greetfiles/MEDLEYDIR-INIT.LCOM` | 2,489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |

- **M1:** [*Medley Reference Manual*, chapter 13, “Medley Executives”][med-manual], especially “Multiple Execs” and “Format and Use of the History List.” It describes the wider Exec, including failed input retention and per-Exec `*` versus global `IT`; it is not a release-specific proof of numbering or commands.
- **M2:** [Pinned Medley launcher manual][launch-manual], `--interlisp` option: `-` selects the default XCL Exec. This identifies the configuration choice, not its evaluator semantics.
- **M3:** Common Lisp HyperSpec: [`*`, `**`, `***`](https://www.lispworks.com/documentation/HyperSpec/Body/v__stst_.htm), [`+`, `++`, `+++`](https://www.lispworks.com/documentation/HyperSpec/Body/v_pl_plp.htm), [`/`, `//`, `///`](https://www.lispworks.com/documentation/HyperSpec/Body/v_sl_sls.htm), [`-`](https://www.lispworks.com/documentation/HyperSpec/Body/v__.htm), and [`VALUES`](https://www.lispworks.com/documentation/HyperSpec/Body/f_values.htm). These corroborate the baseline history distinction and zero-value rule, not the Medley-specific sentinel, undo wrapper, or event history.

Last verified: 2026-12-13.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[profile]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PROFILE#L347-L367
[records]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L71-L102
[event]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L226-L321
[loop]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L323-L403
[exec-eval]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L405-L427
[reader]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L475-L538
[copy]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L597-L602
[defaults]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L666-L738
[eval-input]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L787-L893
[eval]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEVAL#L490-L557
[undo]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLUNDO#L438-L439
[allocation]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L928-L954
[property-tail]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L1312-L1313
[prompt]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L1176-L1198
[undo-save]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/UNDO#L108-L110
[debug-abort]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/DEBUGGER#L1370-L1373
[printer]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L1315-L1317
[history-defaults]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L1337-L1338
[full-build]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-FULL#L82-L94
[med-manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/medley-irm/13-EXECUTIVE.TEDIT
[launch-manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/man-page/medley.1.md#L83-L97
