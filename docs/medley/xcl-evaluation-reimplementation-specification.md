---
type: Reimplementation Specification
title: Medley XCL top-level evaluation and history reimplementation specification
description: An already-read form contract for the XCL Exec's input, primary-value, multiple-value, and event histories on the pinned Medley full image.
tags: [medley, xerox-common-lisp, evaluation, history, reimplementation]
timestamp: 2026-12-13T04:27:21Z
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
| Retained events | [CMLEXEC: event and history definitions][records], [allocation][allocation], [defaults][history-defaults] | `R2`: failed event retained without values; zero and singleton NIL stored distinctly. `M1`: history allocation order and retaining failed input |
| Result delivery | [CMLEXEC: completion and `EXEC-PRINT`][event], [output function][printer] | `R1`/`R2`: ordered prints, no result for zero values, one result for singleton NIL. `M3`: primary and all-value variables |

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

These are dynamic Lisp variable bindings, not an immutable history service. Bare XCL uses the Common Lisp history symbols, including `CL:+`, `CL:/` and `CL:-` (`R1` verifies those three symbol identities). Function cells, such as arithmetic `+`, are independent. `EXEC` dynamically rebinds its copies from the values visible on entry; declarations default these symbols to `NIL` when uninitialized, but a booted image or an inherited binding can already contain state. Return from the enclosing Exec restores the enclosing dynamic bindings. `IT` is not in the per-Exec list; Medley documents it as global. This scope rule is source/manual-backed, not a claim that multiple running Execs were compared. (`S`: [loop][loop], [defaults][defaults], [event][event]; `M1`)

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

In L2, top-level event allocation uses an enabled history log shared by Execs and ordered newest allocation first. Reuse a pending event of the same owner when both its input and properties are absent, even if another owner's pending event is newer; do not reuse an occupied event. On a new allocation advance the serial and prepend, trimming the oldest entries beyond the configured capacity (initialized to 100). The allocation code increments the serial; it does not apply the `MOD` field. With history disabled, omit event mutations, not the dynamically bound result histories. Capacity changes, display numbering and exactly how bare-NIL/read failures affect pending events are outside this scope. The manual's broader description mentions a modulus of 1000; the pinned source initializes `MOD` to 100 and the selected allocator does not wrap on it. No long-run rollover claim is made. (`S`: [records][records], [loop][loop], [allocation][allocation], [history-defaults][history-defaults]; `M1`)

### Failure, abort and extension boundary

An abnormal exit from the evaluator does not reach the value commit. Retain the input shift and occupied event without adding a completion; do not roll back side effects already performed by the form or pretend the form returned zero values. The boundary itself leaves the previous result bindings and event completion fields unchanged; explicit form-side writes, including writes through an internal event handle, are not undone. If a condition is handled and execution returns values normally, it takes the normal-completion path. If the sink fails after commit, the source provides no rollback of committed values and can already have delivered a prefix. The default image returned to the top-level prompt after the synthetic `ERROR`; this does not specify every debugger policy or restart. The contract requires ordered single submissions to one context, not locking across arbitrary callbacks or a guarantee of atomic mutation under process interrupts. (`S`: [event][event], [loop][loop]; `R1`/`R2` for pre-return failure; sink failure and restart behavior beyond the boundary are not runtime-verified.)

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
| `T-order` L2 (`S`, part `R1`) | Instrument a test evaluator and sink; submit an ordinary quoted-cons form. Test on the image with `(eq (quote (med-xcl-marker)) (second (second -)))` for the cons distinction. | Evaluator sees staged input, pre-result histories and a separate cons; image probe returns `NIL`. Sink sees completed values; fail the sink during delivery of a second result and check that history stays committed. |
| `T-nested-live` L1, plus L2 identity check (`R3`) | Submit `A = (values 81 82)`, then `F = (progn (setq * :side / (list :side)) (cl:eval (quote (values 91 92))))`, and inspect using `P` below. | Deliver `91` and `92` once each; `P` reads `(91 :SIDE (91 92) (:SIDE) F A P T)`, where `F`, `A` and `P` stand for the actual forms. The previous primary and all-value history positions reflect writes made by `F`, not the initial values `81` and `(81 82)`. Input history does not contain the inner form as a separate event. For L2 the last `T` confirms object identity between `/` and the immediately previous event's value list. |
| `T-retention` L2 (`S`) | With capacity 100 and known seed, submit 101 ordinary constant forms; inspect log before a new prompt reservation or account for it separately. Separately repeat a reservation with no input/properties and try one after a failed form. | Oldest allocation evicted; unused same-owner event reused; occupied failed event not reused. Repeat with history disabled; histories still shift, log does not. |

### Runtime closure probes

- `TODO-RUNTIME-INTERLEAVE`: Open two XCL Execs from the same fresh image. Seed different results and inspect `*`, `/`, `+` and `IT` in each without intervening ordinary forms; check distinct per-Exec values versus shared `IT`, and inspect global event order with one pending prompt in each. This distinguishes allocation order from completion order and shared versus inherited values.
- `TODO-RUNTIME-RETENTION`: Run `T-retention` on a disposable image including the first trim and serials crossing the source `MOD` field. Distinguish physical history capacity, presentation numbering and serial reuse. Repeat disabling the event log, and observe any special-case callback/undo interaction.
- `TODO-RUNTIME-SINK`: With a disposable output sink that can signal after the first value of a two-value return, inspect history after recovering; distinguish commit-before-output from commit-after-print. Separately exercise an in-form handled condition that returns a value and a non-returning debugger abort; do not infer those paths from a default `ERROR` diagnostic.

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
[printer]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L1315-L1317
[history-defaults]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L1337-L1338
[full-build]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-FULL#L82-L94
[med-manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/medley-irm/13-EXECUTIVE.TEDIT
[launch-manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/man-page/medley.1.md#L83-L97
