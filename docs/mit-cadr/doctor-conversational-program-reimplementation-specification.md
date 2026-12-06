---
type: Reimplementation Specification
title: Doctor conversational program reimplementation specification
description: Specifies the LM-3 System 303 Doctor engine and Listener interface, with bounded System 46 and System 99 profiles and verified conversation and reload probes.
tags: [mit-cadr, lm-3, doctor, eliza, reimplementation]
timestamp: 2026-12-06T15:56:19-05:00
---

# Doctor conversational program reimplementation specification

## Reconstruction claim and release profiles

A reconstruction of **LM-3 Doctor** can reproduce the conversation by preserving three things across turns: the properties of interned words, the position within each rule's response list, and the pending memory responses. Restarting the conversation prints the greeting again. It does not put those structures back into their initial state.

| Profile | Compatibility target | Evidence boundary |
| --- | --- | --- |
| 303 source | Semantic engine and observable text with `demo/doctor.lisp.14` and `demo/docscr.lisp.6` from the maintained `system-303` check-in | Source controls the algorithm and the ordered vocabulary. The exact script is a normative input. An implementation may import it inertly. |
| 303 Listener | Adds line submission, synchronous stream output, and the recorded exchange in Experimental System 303.0, microcode 323, after loading those files | The July transcript begins in an already exercised conversation. The December probe establishes three state transitions from a fresh source load and one seed turn. |
| 99 source and artifact | Historical input and dispatch deltas from the `DOCTOR LISP 10` and `DOCSCR LISP 6` source/compiled pairs on `FILE.sys99` | The engine QFASL records System 99.0, the script QFASL records 98.60. The profile covers the source-visible stream and dispatch contract and identified compiled records. Guest bindings, runtime effects and binary loading remain open. |
| 46 reader | Selectable historical private-reader behavior and documented engine differences at `LMDOC; DOCTOR 5` | The matching script is missing. This profile excludes a historical transcript claim. |

Normative language: MUST denotes a required effect for the selected profile. Exact Lisp calling conventions outside the entry point, concurrent independent conversations, compiled HACKS compatibility, serialized world state, font metrics and timing are reserved. No Genera profile is established.

## Evidence and artifact identities

| Code | Witness | Use |
| --- | --- | --- |
| S | [System 303 engine](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=demo/doctor.lisp), 6,525 bytes, SHA-256 `8690bcba90b721f49b20295eeae94b5018e7d1b53c616a4c3b96037156cf15fa` | Lines 10–79 define entry, word and clause selection. Lines 81–152 match and reconstruct. Lines 154–248 dispatch, maintain memory, print and initialize shared state. |
| D | [System 303 script](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=demo/docscr.lisp), 18,705 bytes, SHA-256 `1d899b060ebe0111f7f799b47c7952982b83c3e87eb97a9daef2477eb08bb7d2` | Ordered declarations supply every alias, decomposition, response, priority, translation, word class and memory rule. |
| H | [HACKS system declaration](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys/sysdcl.lisp) and [stream reader](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=io/qio.lisp) | `sysdcl.lisp.200` line 367 orders the files. `qio.lisp.218` lines 923–946 and 994–1029 define READLINE's delimiter and input-editor boundary. |
| E | [System 46 engine](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmdoc/doctor.5), 7,088 bytes, SHA-256 `538799a09abeaecf9b84e093017ec23b492a8aa5ff2da0652d493098450e6d72` | Private keyboard dispatch at lines 252–271 and earlier analysis and readtable behavior. The [inventory](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/moon/wall.3#L240) dates the file to February 1977. |
| N | [System 99 partition source identities](doctor.md#system-99-sources-and-compiled-counterparts) | DEMO source matches the pinned [engine .10](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=demo/doctor.lisp.10) and D after text normalization. DOC matches the preserved older engine copy. In the partition `sysdcl.lisp.1` lines 330–340 declare HACKS load order. `qio.lisp.1` lines 905–928 and 970–1011 define the stream contract below. |
| Q | [System 99 compiled records](doctor.md#what-the-compiled-files-establish) | The engine and script name OZ source generations 10 and 6 respectively. The engine has 20 compiled frames, with call operands confirming `READLINE` in `READIN` and `QUIT` in `ANALYZE`. The script has 185 ordered `DEFPROP` forms that match D. Inspection consumed both streams inertly. |
| R | [Residency test and FILE-bridge conversation](doctor.md#runtime-probes-system-303-0), 18 July 2026 | Direct observation in two private Xvfb runs. The base load band returned NIL for Doctor function residency. The successful run loaded source. |
| R2 | [Re-entry and reload probe](doctor.md#re-entry-script-reload-and-engine-reload), 6 December 2026 | Private System 303-0 Xvfb runs with synthetic turns and Listener readback of cursor positions, the memory queue and fallback identities. |
| W | [Saved compilation warnings](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=patch/cwarns-hacks.lisp&ln=62-76) | The undefined `HACKS::QUIT` warning describes a call present in N and Q and removed at .11. The warning's newest-version pathname identifies neither a version nor the compile that produced Q. |

The [1966 ELIZA paper](https://doi.org/10.1145/365153.365168) supplies the engine/script distinction. No release-specific operator manual for this program was identified in the [dossier's manual and source review](doctor.md#evidence-boundary). Source, script structure and curated capture were rechecked on 6 December 2026.

## State model and load contract

S, D and H define a synchronous Lisp function in package HACKS, normally called from a TV Lisp Listener. Its interface consists of the invoking streams and standard line editor. Doctor creates no TV window, ZWEI buffer, Dynamic Windows frame or CLIM frame. It registers no presentation translators and needs no display assets. A file service may be necessary to load the two sources. Once loaded, conversation requires only stream input, stream output and Lisp state.

1. Load the engine, then the script. Engine initialization installs break and punctuation properties, a 16-element capture array, a private readtable, a zero-valued flip-flop and two fresh anonymous symbols under the MEM and LASTRESORT properties of NONE. Each anonymous symbol owns a rule matching the whole sentence. LASTRESORT owns four ordered responses. MEM initially redirects to LASTRESORT. Script loading installs word properties in file order.
2. On entry to `(HACKS:DOCTOR)`, bind the HACKS package and the engine's readtable. Emit a newline, `Tell me about your problem.`, and a newline. Clear the sentence and keyword list before each read. Keep the capture array, properties, cursors and flip-flop across a new call. Reinstall the properties named in D on a script reload. In R2 this replaced the MY RULES and MEMR groups and reset their cursors, preserving the flip-flop, the fallback symbols and the queued reply. Reloading S before D also replaced both fallback symbols and initialized their cursors and the flip-flop, discarding the pending reply from active state.
3. For an empty effective sentence, read again immediately. For a nonempty sentence, analyze it, then emit two newlines on ordinary return from analysis, including ZAP. Only the entry prints the greeting. Recursively print each non-NIL response atom with PRINC followed by one space, traversing lists from left to right. Preserve punctuation attached to printed symbols.

An importer MUST preserve Lisp symbol identity, declaration order, slash escapes, list nesting and the file's base-eight numeric syntax (a trailing dot selects decimal). Properties replace earlier values for the same symbol and key. Retain cursor cells per group and resolve aliases to the target's actual mutable groups. Input uses the **original** word for priority and the **translated** word for matching. Neither channel applies translation recursively. Zero priority is present and eligible.

As an independent check on an importer, an inert list parse of D yields 185 DEFPROP forms: 71 PRIORITY, 73 RULES, 23 TRANSLATION, ten FAMILY, five BELIEF and three MEMR. The 42 inline RULES values contain 93 groups and 313 alternatives; 31 other definitions have one-symbol list values. MEMR adds three groups and eleven alternatives. These counts precede property replacement. Interpret cursor initializers structurally: the BAG rule has a one-element initializer whose spelling differs from the usual `(NIL)`. Both wrap to the first alternative on first advance. The licensed Genera media supply no part of this corpus.

## Line selection and keyword order

S lines 31–79 and 106–115 define the following operation on a submitted line.

1. Uppercase the string and append a newline sentinel. Accumulate characters up to a break, intern each nonempty word in the current package, and process it when READWORD returns a non-NIL word. Spaces, tabs and the newline break words. The additional breaking punctuation is period, comma, left and right parenthesis, exclamation mark, question mark, colon and semicolon. Apostrophe and hyphen remain in a word. Numeric-looking input is made into a symbol by name.
2. Append the translated word, or the original when its TRANSLATION is NIL, to the logical sentence in encounter order. For a word with a non-NIL PRIORITY, insert it at the head only if it strictly exceeds the current head. Otherwise append it. Duplicates remain. For priorities 5, 2, 4, 7 in that order the resulting priorities are 7, 5, 2, 4.
3. At punctuation with no keywords yet, discard the sentence accumulated so far and continue. At punctuation with a keyword already present, consume the rest of the line without interning its words. End at the newline. Thus a high-priority word after a selected clause cannot take it over. With no punctuation, a nonempty keywordless line goes to fallback. With final punctuation and no keyword, the discarded clause can leave the effective sentence empty.

## Matching, dispatch and memory

S lines 81–208 and D specify ordered whole-sentence matching. A rule group contains a decomposition, a mutable response cursor and one or more ordered alternatives. A new match attempt starts with the entire current sentence and capture index zero. Each successful pattern element fills the next slot, starting at one. The input must be exhausted at the end.

| Element | Consumption and capture |
| --- | --- |
| Literal symbol | Consume one identical symbol into a singleton capture. |
| List whose head is non-NIL | Consume one member at the current position. Capture the actual member. |
| List headed by NIL | Consume one word having a non-NIL value for any property named in the tail. |
| Positive integer | Consume exactly that many words into one capture, in order. Insufficient input fails the group. |
| Zero at end | Capture all remaining words, including an empty suffix, and succeed. |
| Zero before another element | Scan forward to the first word satisfying the next element's literal, alternatives or property predicate. Capture the preceding span, possibly empty. Leave the matching word for the next element. There is no search for a later split if the rest subsequently fails. Numeric lookahead is tested as an atom here. |

On mismatch try the next group with the sentence restored. Slots beyond the latest capture count are not cleared by TEST. In an ordinary response a numeric template element splices the indicated slot into the output sequence. Capture references are absolute within the latest match, including slots occupied by literals. S allocates octal 20 slots, of which 1–15 can be written by this convention. D's longest rule decomposition has eight elements.

For every nonempty analyzed turn, even one answered by a keyword, update the flip-flop to `2 − previous` and append one fallback symbol to the keyword list. With an initial zero, the first turn appends LASTRESORT, the second MEM. Start at the head keyword's RULES. A group match advances its cursor **before** interpreting the response: select the next tail while it exists, otherwise wrap to the first declared response. A redirect therefore consumes a rotation position too.

| Selected value or rule state | Transition |
| --- | --- |
| Rule list begins with a symbol | ZAP returns true from ANALYZE, which the outer loop ignores. Otherwise fetch that symbol's RULES for decomposition. The implementation does one lookup at this point and expects a group structure. |
| Ordinary response list | Reconstruct and print, then run MEMORY for the current keyword at the head of the stack and return from analysis. |
| Atomic response naming a rule | Continue at the named rules with the same sentence and current keyword. The keyword's own memory eligibility survives an alias. |
| NEWKEY response | Drop the head keyword and restart with the next. Exhausting a group's candidates is not an implicit NEWKEY operation. |
| PRE response | Reconstruct the replacement sentence, then dispatch through the target named in PRE's remaining tail. Keep the existing keyword list. Do not tokenize or prioritize again. |
| EVAL response | Print its optional reconstructed text, then execute the trusted script forms in sequence and return their result from ANALYZE. D supplies one such branch for the translated pattern `(YOU WANT 0 LISP)`: print the response, emit a newline, evaluate the break form. On the source-loaded System 303-0 guest, evaluating its DOCTOR argument signals the undeclared free-variable condition before BREAK is entered. User input is processed only as words. |

MEMORY looks up MEMR on the current head, tests its first group against the current (possibly rewritten) sentence, advances that group's own cursor and reconstructs one response on success. Append the constructed response to the **current cursor list** of the anonymous MEM fallback group. Its next advance may reach a remembered response before wrapping to the permanent LASTRESORT redirect. This is neither a random sample nor permanent addition to LASTRESORT's four alternatives. A fresh run with `MY ARCHIVE` followed by `QUARTZ` should first print the ordinary YOUR reassembly and then the first MY memory reassembly containing ARCHIVE. Simply alternating on keywordless turns would miss the remembered answer here.

## Input bindings and ownership

For the 303 Listener profile the [System 303 standard and fallback input-editor inventories](lisp-listener.md#buffered-listener-input-editor) and the [Lisp Listeners specification](../lisp-listeners-reimplementation-specification.md) are normative for inherited editing. For global dispatch use the [C303 keyboard prefix tree](../program-selection-activities-and-window-management-reimplementation-specification.md#cadr-keyboard-prefixes) and [pointer routing](../program-selection-activities-and-window-management-reimplementation-specification.md#pointer-and-application-local-trees). Select the actual rubout handler. H supplies Doctor's caller-specific delimiters, Newline (Return on the recorded keyboard) and End, to READLINE. Self-delimiting Lisp forms do not submit themselves during Doctor input. The submitted string excludes the delimiter. S consumes the primary value only.

| Context | Complete application-owned dispatch |
| --- | --- |
| Before entry | Evaluate the no-argument entry in the invoking Listener. Doctor has no selection key or menu accelerator. |
| While editing | Empty application keymap. Printable input, modifier-sensitive editing, quoting, numeric arguments and repetition, prefix leaves, Help, unbound gestures, pointer buttons/chords, System and Terminal commands follow the selected substrate. There are no Doctor pane overrides, prefix maps, mouse gestures or application Help. Right click exposes the TV System Menu. |
| Submitted line | Analyze once under S and D. The ordinary word `10-4` has priority zero and RULES `(ZAP)`. Its special effect requires that dispatch reach it. A line matching the script's Lisp break rule also requires that rule to win dispatch. Neither is an immediate key gesture. |
| During a break or abort | The Lisp debugger or enclosing Listener owns input. Doctor defines no recovery key, cancellation handler or menu. |

The **46 reader** instead calls KBD-TYI on its private string buffer of octal 200 elements. Start with fill length zero. The complete source-code dispatch, in octal, is: `202` prints QUIT and a newline and restarts the buffer; `203` requests BREAK with CALL and, upon return, restarts the buffer; `207` removes the last character, backspaces and clears its cell, doing nothing if empty; `215` prints a newline and returns the accumulated line. Ignore every other code at least `200`. Echo each lower code and fill the array. There are no local prefix or modifier tables. The System 46 old-keyboard table maps the four codes to Clear, Call, Rubout and Return. Check decoder output separately from application dispatch because the keyboard supervisor can intercept Call. Overflow behavior remains open. [Historical reader and keyboard evidence](doctor.md#historical-private-line-reader) In E the ZAP path calls QUIT, and CEVAL is recognized separately from EVAL. E also folds ASCII lowercase via character properties and tests clause punctuation inside the pending-word branch. For punctuation immediately after a word with a keyword present, the early return bypasses the normal sentence reversal. These are selectable historical differences. D is not evidence for the missing System 46 script.

### System 99 input and dispatch

N and Q require a synchronous no-argument call to the stream's `READLINE`.
At the application boundary the Newline and End delimiters are equivalent.
N specifies one returned string without the delimiter and supplies the
ordinary stream EOF behavior. `READIN` uppercases that string, appends a
newline sentinel, and uses the same clause-selection order described above for
S. Check punctuation even after a word-read attempt produces no word. When a
keyword has already been seen, consume the suffix without interning more
words, then reverse the accumulated sentence. The historical private
`KBD-TYI` buffer and its four special codes belong to E.

The complete application-owned dispatch in N consists of the Lisp entry,
processing submitted lines, and D's rule-triggered actions. It defines no
keymaps, modifier overrides, prefix leaves, numeric arguments, repeats, pointer
gestures, menu accelerators, presentation translators or Help command. An
unbound gesture falls through to the invoking stream and its enclosing
dispatcher. The 303 Listener inventories describe that later profile.
The effective System 99 inherited bindings and supervisor interception remain
open under TODO-99-STREAM.

When N reaches `ZAP`, invoke the no-argument `QUIT` link after the analysis
flip-flop advances. If a replacement binding returns normally, continue at
the alias lookup for `ZAP`; the historical engine supplies no success return
at this point. Preserve an undefined call or nonlocal exit from the selected
host binding if encountered. The call's actual binding and outcome on a
preserved System 99 guest are open. S instead returns true immediately from
`ANALYZE` at `ZAP`, which the outer loop ignores. For custom trusted rule
scripts N distinguishes `CEVAL`, which passes the tail wrapped in `PROG`
to `CEVAL`, from the ordinary `EVAL` branch, which uses `PROGN`. D contains
one `EVAL` response and zero `CEVAL` forms. Its Lisp response's 303
runtime condition supplies no historical result for that branch.

## Failure, abort and recovery

In S, failure of a *pattern* advances to the next group. A missing or malformed rule property, an alias where a full group was expected, and a reference beyond the capture array have no Doctor recovery protocol. For example, the final Multics alias in D can replace its own target under case folding. Inspect the loaded property and the shape expected by CAAR before assigning an error or a looping disposition. A whole-line or rule-attempt transaction would be historically misleading: interning, flip-flop advancement, cursor writes and stream output can precede a break or failure. There is no application rollback. The engine shares its captures and properties and specifies no locking.

READLINE defaults to an error on EOF at the beginning of a line. EOF after characters can deliver a final partial line. Doctor has no EOF shutdown branch. A global abort unwinds through the enclosing environment. Re-entry prints the prompt with whatever shared state survived. In R the normal logical-path load prompted for a file host and failed to connect; Control-Z returned that Listener to top level. This is a load failure before entry. The source-loaded session separately verified that submitting `10-4` alone gives no answer and leaves the same Listener reading.

## Runtime comparison and image-specific reuse

![Lisp Listener 1 showing three Doctor exchanges about preserving computers and remembering their history](../assets/mit-cadr-screenshots/doctor-conversation.png)

*Runtime observation, 18 July 2026.* The researcher cleared old Listener output and submitted three synthetic statements to Doctor in System 303-0. The first and third replies occupy consecutive positions three and four in D's COMPUTER response list. The middle reply reflects the words about history. Clearing the display supplies a readable transcript without establishing fresh rule state. Underlying CADR display and program text are attributed to their respective contributors and rightsholders. No endorsement is implied. [Doctor and QIX capture catalog](../assets/mit-cadr-screenshots/index.md#doctor-and-qix-session)

For this article's U.S. fair-use analysis, the purpose is scholarly comparison of the printed evidence with the source's cursor semantics. The image contains a functional Listener display and brief expressive scripted text. One exact framebuffer shows the order of three exchanges and their common Listener context; it reveals only a few replies from the rule corpus. It supplies neither an executable program nor a substitute for the script or a manual. The review supports this particular use. The PNG is excluded from repository-wide licensing. [Capture-specific rights review](../screenshot-publication-rights-review.md#capture-specific-conclusion)

The catalog and [successful source-loading record](doctor.md#successful-raw-file-bridge-conversation) are the provenance companions for this figure. Session `hacks-doctor-d56-d57-20260718`, generation 1, loaded through LOCAL-BRIDGE. The unchanged 768 × 963 capture is `0015-doctor-clean-conversation.png`, SHA-256 `8b98e85838d96c5b86ff1e51d8174c963c9c81f8ea41e53161390e6856609e8e`; its 8-bit RGB pixel SHA-256 is `cfc6572b2e0472bc784ff35a1b6ca8defa912ed78b9a2968af886db693e84391`. The private session started from base disk SHA-256 `bb16e46ad81decfe1efe691d36b6aa4ce3fd4ffb82474365de3520989d397cb5`. Both usim hashes were `707a77d23e28ea1c45ae0eb0145dc181fa7ba649b9defc30044d4f847ac2c5be`, with the execution value joined from the run record. Both processes exited zero, both incompleteness and forced-stop flags were false, and the public disk remained unchanged.

## Conformance tests

For source conformance use a fresh engine and D for each independent fixture unless prior state is specified. Trace the consumed sentence, original keyword queue before fallback, selected group and response index, captures, changed cursors, memory cursor and stream characters. The trace is an inferred comparison interface. For preserved-system comparison boot a private copy of the catalogued band, load the two exact files in order via the successful dossier procedure, and capture the Listener text and event sequence. Record all preparatory turns, final process status and base integrity. Rows marked R or R2 have guest observations for the stated scope.

| Test | Input and discriminating result |
| --- | --- |
| Script identity and selection | Verify S and D hashes and parse D without executing it. Compare ordered property records and the counts above. With `COMPUTER`, `MACHINES`, then `COMPUTERS` from fresh load, compare against D's first three COMPUTER alternatives in order. The aliases share one cursor. |
| Clause routing | Submit `QUARTZ, MY ARCHIVE! COMPUTER`. Expect translated sentence YOUR ARCHIVE, head MY and no lookup of the suffix word during tokenization. Then submit `QUARTZ.` and a blank line. Neither advances the flip-flop. |
| Match boundary | Against pattern `(0 A B 0)`, sentence X A X A B fails at the first A, while A B yields four captures: empty, A, B, empty. Also exercise an alternative list, a NIL-headed property test and exact length two with one and two remaining words. |
| PRE and NEWKEY | Fresh input `IF I HAD TIME` must dispatch back to IF with the reconstructed sentence IF YOU MIGHT HAVE TIME and reach its second group. With `REMEMBER SORRY`, REMEMBER's fallback consumes NEWKEY and SORRY supplies the first apology response. |
| Memory | Use MY ARCHIVE, QUARTZ, QUARTZ, QUARTZ in that order. Match the first MY MEMR alternative on turn two. Turns three and four reach successive LASTRESORT alternatives, the fourth via MEM wrapping to its redirect. Check that the remembered phrase is absent from LASTRESORT's permanent list. |
| Re-entry and reload (R2) | Independently load S then D for each branch, enter Doctor, submit `MY ARCHIVE` and Control-Abort. Expect flip-flop 2, ordinary MY and MY MEMR at alternative 1, LASTRESORT unadvanced, and the first archive reply pending. For greeting-only re-entry, abort and verify all five values persist. For D alone, expect both MY cursors unadvanced with the same pending reply, fallback symbols and flip-flop. For S followed by D, expect fresh fallback symbols, unadvanced cursors, an empty pending queue and flip-flop 0. Now enter and submit `QUARTZ`. The first two branches use MEM and recall the archive, leaving flip-flop 0. The last uses LASTRESORT's first reply, leaving flip-flop 2. Abort, re-enter and submit `MY ARCHIVE`. Expect the second ordinary alternative in the re-entry branch and the first in both reload branches. Verify ordinary and MEMR cursors advance together for this fixture. |
| Stream behavior (R) | Compare the three ordered input/output pairs with the figure and dossier using their recorded starting context. As a separate source fixture, advance COMPUTER twice before comparing its next two responses. Verify the one-time greeting on entry, word separators and two trailing newlines on analysis return with an instrumented stream. |
| ZAP (R) | Submit `10-4` alone and then a normal conversation line in the same Listener. R establishes silence and continued reading after ZAP. In the source fixture verify flip-flop advancement and outer-loop newlines even on ZAP. |
| 46 raw keys | Feed every code 0–377 octal to the private-reader dispatcher in both empty and nonempty states. Compare echo, fill length, erase operations, break, restart and return with the six cases above. Do not use the 303 rubout handler for this fixture. |
| 46 / 99 / 303 clause boundary | Supply deterministic fixture properties giving COMPUTER priority and no translations for these words. For `COMPUTER ARCHIVE,`, E passes the reversed sentence, while N and S pass COMPUTER ARCHIVE in encounter order. For `COMPUTER ARCHIVE , TAIL`, E reaches and interns TAIL, while N and S stop tokenizing at the comma. |
| 99 submitted line | With an instrumented stream using N's reader contract, supply the same text with Newline and End, then partial text followed by EOF, then EOF before any characters. Compare primary strings, delimiter suppression and the initial EOF error. Supply a Lisp-looking form followed by more text before the delimiter and verify a single submission. |
| 99 QFASL identification | Verify the five raw payload hashes and both decoded hashes in the dossier. Walk both streams to EOF. Resolve the two source pathname records and check the 185 ordered property forms against the script. Follow the function-cell stores for `READIN` and `ANALYZE` and verify the call operands for `READLINE` and `QUIT`. |
| 99 ZAP source fixture | Load one fresh set of D's properties, submit `10-4`, and instrument a `QUIT` binding to record the call and return. Check the flip-flop update before the call and the subsequent `ZAP` alias lookup. Repeat with a nonlocal-exit fixture. The 303 source fixture should make no `QUIT` call. |

## Open questions and closure probes

- **TODO-RUNTIME-BINDINGS.** In separate private runs with the standard and fallback handlers, compare every live editor association and modifier variant to the normative inventories with Doctor waiting in READLINE. Exercise numeric and quoted input, each global prefix leaf under the inherited dispatcher, unbound keys, Help, pointer contexts, and both activation delimiters. Compare dispatch with an ordinary call to READLINE on the same stream. Doctor should introduce zero additional bindings. R proves Return and ordinary text on the exercised path.
- The [System 303-0 condition and memory checks](doctor.md#the-lisp-response-memory-and-abort-on-system-303-0) establish the self-alias, printed Lisp reply, debugger condition and successful abort. Resuming with either dynamic-binding recovery choice remains untested.
- **TODO-46-SCRIPT.** Identify the original `DLW; SCRIPT >` paired with E before extending the 46 profile to full conversations. For effective Call delivery, feed the four mapped positions in all ordinary, Shift and Top variants through a matching keyboard supervisor and trace interception before the private reader.
- **TODO-99-STREAM.** In a matching historical environment, enumerate key, modifier, numeric, repeat and prefix dispatch, Help, unbound handling and pointer contexts while the selected input stream edits. Exercise Newline, End and old Clear, Call and Rubout delivery. Compare with an ordinary no-argument `READLINE` on the same stream and record every effective association before claiming a historical Listener binding inventory.
- **TODO-99-LOAD-ZAP.** Identify a matching load band and its HACKS package setup. Load the two exact QFASLs in declaration order, inspect the resolved `QUIT` function cell, then submit isolated `10-4` and trace exit, condition or continued dispatch. This would establish guest loadability and the disposition of the call. The inert check provides no System 99 screenshot or guest transcript.
- **Compiled ZAP comparison.** System 125.1 and Bogodyne 500.0 HACKS binaries both compare the rule with ZAP and return T from ANALYZE. Both READIN frames call READLINE. The embedded source generations are .13 and .14 respectively. Apply the System 99 QUIT expectation only to the older profile. Native loading of the two Lambda artifacts on the selected System 303 band remains unverified. [Exact binary identities, instructions and table offsets](doctor.md#two-compiled-lambda-engines-return-from-analyze-on-zap)
