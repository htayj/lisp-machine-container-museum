---
type: Reimplementation Specification
title: Medley development tools reimplementation specification
description: Behavioral contract for MasterScope queries, synonym registration and Browser redraw, and for the witnessed debugger, Trace, Step, and Advice workflows in the pinned full.sysout.
tags: [medley, reimplementation, masterscope, debugger, trace, step, advise]
timestamp: 2026-12-13T08:09:05Z
---

# Medley development tools reimplementation specification

## Reconstruction claim

Reproduce the scratch Common Lisp workflows in [MasterScope program analysis](program-analysis.md)
and [Debugging, tracing, stepping, and advising](debugging-and-tracing.md), plus the
Interlisp `FNS` case for MasterScope's optional native Browser, on the
clean Linux x86-64 [Medley release `medley-261130-635f9f8f_260319-9259716e`][release],
`full.sysout`, startup `Exec (XCL)` in `XCL-USER` with the `XCL` readtable. The
contract is semantic and behavioral for the declared fixtures. It does not
claim a complete Lisp debugger, MasterScope grammar, historical API, loadup,
or binary, pixel, timing, or source compatibility. Do not extrapolate to other
sysouts, non-XCL profiles, different break conditions, or historical images.

## Compatibility profile and conformance levels

- **L0 (semantic):** static direct-call index plus deferred refresh, suspended
  call and continuation channels, non-pausing Trace, before/around/after advice, and a
  hook-driven interpreted Step. For the selected MasterScope cases, maintain a
  mutable parser synonym dictionary distinct from the relation index, and keep
  the Browser's stale drawing, cached graph and pending relation work distinct.
  Exact implementation storage is not required.
- **L1 (bounded interaction):** L0 plus the routes, scope and order below, and
  the witness tests. Debugger command and menu registration and Step's five
  application-owned leaves are enumerated; registering a leaf is not evidence
  that all of its side effects or all effective device paths have been tested.

## Normative language and evidence

`MUST` denotes behavior required within this boundary. `RUN-M` and `RUN-D` are
original runtime observations in the linked dossiers; `RUN-T` denotes the baseline
fixture and `RUN-C` the bounded follow-up harness cases on this page. `RUN-B`
is the native Browser redraw witness; `RUN-X` is the public synonym lifecycle
witness. `IMG` means guest table or resident bytecode inspection (not proof that its source was used to build the image). `SRC` means
pinned readable source; rules derived solely from that source are marked as
such. `MAN` is historical documentation; it does not override the exercised
profile (e.g., the Primer opens a backtrace on demand; this image auto-attaches
one). `TODO` names an unclosed oracle, not an alternate compliant result.

## Architecture and ownership

| Layer | Witness and ownership |
| --- | --- |
| Exec line reader, Lisp reader, history, keyboard modifiers and interrupts | [`CMLEXEC`][exec]; incorporate the startup [Exec input specification](exec-input-reimplementation-specification.md) for inherited input. It is not an oracle for debugger-local TTY deltas. |
| MasterScope | [`MSPARSE`][msparse], [`MASTERSCOPE`][msrun], `MSANALYZE`, [`MSCOMMON`][mscommon]; grammar, static relations and edit handoff. Public `SETSYNONYM` changes the parser, not the Exec command table. `RUN-M`, `RUN-T`, `RUN-C`, `RUN-X`. |
| Optional MasterScope Browser | Explicit load of [`BROWSER.LCOM`][browser-load] adds the Browser path dispatcher and Interlisp `FNS` change callback. Browser owns the cached graph and saved query; [native Grapher][grapher-show] hosts it in an Interlisp window, not CLIM. `RUN-B`. |
| Break wrapper, inferior debugger Exec and attached stack | [`BREAK-AND-TRACE`][break], [`DEBUGGER`][dbg-entry], [`DEBUGEDIT`][dbg-edit]; stop context and continuations. `RUN-D`, `RUN-T`, `IMG`. |
| Trace and Advice | [`BREAK-AND-TRACE`][trace] ([registration][trace-install]), [`ADVISE`][advise]; instrumentation, not command/gesture layers. `RUN-D`, `RUN-T`. |
| Step | [`CMLSTEP`][step] owns the choice table; [`ASKUSER`][ask] owns matching/help. `RUN-D`, `RUN-T`, `IMG`. |
| Guest display and pointing | Native Interlisp `CREATEW` / `WINDOWPROP`, `TTYDISPLAYSTREAM` and `MENU`, not CLIM; Maiko [X11 event loop][event] and [bitmap blit][blit] carry input and pixels, not these application commands. |

## MasterScope: parse, refresh, answer or hand off

**Input contract.** Focus the startup guest Exec by left-clicking; submit a
space-delimited `.` command with Return. The Exec reads Lisp objects, not a
MasterScope sequence of physical keys. `.` does not capture the next keystroke
or install a new keyboard/pointer/menu map. Exec looks up the leading name by
string/symbol name (case-insensitive table), and `.` passes the remaining
objects, unevaluated, as the query. A parenthesized Lisp form instead goes
through normal evaluation. `? .` is inherited documentation lookup, not a
MasterScope query (`Masterscope query (COMMANDS)` in `RUN-M`). Empty operand
list goes through `MASTERSCOPE`'s advice-to-use-`.` branch, not into a persistent
subshell (`SRC`, [`MASTERSCOPE`][msentry]); `MASTERSCOPE1` is a separate legacy
route outside this profile. No MasterScope-owned accelerator, modifier variant,
repeat/numeric key argument, pointer chord or presentation translator exists in
the selected textual path. `. EDIT` takes over no additional bindings: region
placement and selection belong to the native window system, `Ctrl+X` to SEdit.

```text
Exec line
  .                                 -> print usage, remain at Exec
  . ANALYZE (<name> ...)             -> index the given definitions
  . REANALYZE <name>                 -> explicitly replace its indexed relations
  . FORGET <name>                    -> remove its index entry, not its definition
  . WHO CALLS <name>                -> inverse direct-call query
      OUTPUT <filename>             -> redirect accepted query output
  . WHO CALLS (<name> ...)          -> inverse list query (RUN-C direct call)
  . WHO DOES <name> CALL            -> forward direct-call query
  . WHO DO <name> CALL              -> same forward query (RUN-C direct call)
  . WHO IS CALLED BY <name>         -> same forward query (RUN-C direct call)
  . SHOW PATHS FROM <name>          -> path query; native graph with Browser loaded
  . MSX-SCAN <operand>              -> scratch synonym, only while registered (RUN-X)
  . MSX-SCAN FROM <name>            -> distinct scratch synonym, only while registered (RUN-X)
  . EDIT <name>                     -> inherited editor handoff
  . WHO <name>                       -> witnessed parse rejection (no relation)
  ? .                                -> inherited Exec help for the line command
```

This is a subset grammar, not a description of what all other sentences do.
`SRC` ([parser engine][msengine]): the parser tries `MSCOMMAND`, optionally
consumes `OUTPUT` and its destination, rejects leftover input or an unresolved
adverb, fixes types and resolves pending conjunctions before interpretation.
Ordered top-level alternatives in `MSCOMMAND` are `DESCRIBE`;
`ANALYZE`/`REANALYZE`; `ERASE`/`FORGET`; `SHOW` (first `PATHS`, then verb `OF`
set, then optional `WHERE` with set/predicate); `EDIT` (optional `WHERE`,
set, optional predicate and `-` tail); `FOR`; `CHECK`; `ARE`/`IS`; then the
question fallback. For the selected questions, `WHO` is a set-word; the ordinary
active predicate parses `CALLS <set>`, while the `MSDOES` branch consumes
`DOES`/`DO`, the other set and the bare verb and marks the relation as reversed.
The grammar uses its dictionary, synonyms and backtracking, not abbreviation
of Exec commands. Failed initial parsing can retry with a correction before
printing `Sorry, couldn't parse that!` and aborting the command. This failure
precedes analysis and returns to Exec in `RUN-M`; do not create an entry just
because a failed sentence named it.

### Public parser extension: synonym lifecycle

`MAN` ([Interlisp Reference Manual §19.7][irm]) documents `SETSYNONYM` for
rewriting a word or phrase into another word or phrase, and `MASTERSCOPE` for
submitting command objects. In this profile, treat the scratch synonym as a
parser rule activated by a Lisp call, not an Exec command, key prefix, UI mode,
or new relation. The leading `.` and Return remain the same. The documented
`MASTERSCOPE` callable route was used as `IL::MASTERSCOPE` with a nonempty
command list and its tested second argument `T`; do not infer an exact historical
API for its other arguments or an interactive subloop for `NIL`.

For `RUN-X`, index `MSX-LEFT → MSX-A` and `MSX-RIGHT → MSX-B` first. A call
`(il::setsynonym '(msx-scan il::&) '(who calls 1))` MUST activate the
inbound query on the next submission, passing the captured Lisp object as
operand 1, not reparsing it as raw text. Independently register
`(il::setsynonym '(msx-scan from il::&) '(who does 1 call))`. At `FROM`,
the exact continuation MUST win over the wildcard: `MSX-SCAN FROM MSX-LEFT`
answers `(MSX-A)`, while `MSX-SCAN MSX-A` answers `(MSX-LEFT)`. For the
callable route `MSX-SCAN (MSX-A MSX-B)` answers the same caller set as the
literal `WHO CALLS (MSX-A MSX-B)` (`MSX-LEFT` and `MSX-RIGHT`, sorted only
for comparison). `OUTPUT` after the short typed route MUST still apply to the
expanded command and write the **original** typed query echo and the answer.

Overwrite the short leaf with `(who does 1 call)`; the next short query with
`MSX-LEFT` MUST now answer `(MSX-A)` without another `ANALYZE` command.
Supplying `NIL` as the meaning disables that leaf; it MUST NOT disable the exact `FROM` sibling or
change the canonical `WHO CALLS MSX-A` answer. `RUN-X` observed parse rejection
for the unregistered and cleared short spellings; the trapping wrapper's bare
`NIL` is distinct from `(NIL)` for a valid empty-answer query. This establishes
selected semantic rewrite outcomes, not structural parse-tree equality,
internal flag layout, or an exhaustive correction/fallthrough test.

`SRC`: [`SETSYNONYM`][ms-syn-register] stores the meaning on the matching phrase
leaf (a `NIL` meaning clears that value, not the entire phrase subtree);
[`CHECKSYNONYM`][ms-syn-match] tries an exact continuation before the leaf
meaning and that before `&`, and substitutes the numbered capture in the
selected meaning before the parser consumes the expansion. More general
rewrites, correction, `*` and multiple captures are source leads only here.

### Static index and query order

**State and order.** Keep current function definitions, analyzed-definition
identities, forward outgoing edges, inverse edges, and pending reanalysis
separate. Indexed coverage is not whole-world coverage. In this fixture:

1. `ANALYZE` MUST resolve the target set and analyze each member's current
   definition without invoking it; replace its recorded edges and maintain the
   inverse view. Source checks for changes, resolves the set, validates an
   explicit analyzable set type if supplied, rejects an indeterminate set,
   then runs the updates in set iteration order; it specifies no whole-set
   rollback. The pinned runtime shows one progress dot per fixture definition.
2. The inbound query MUST find the analyzed caller. A new `DEFUN` replaces the
   callable definition; the file-package hook marks reanalysis pending, not an
   immediate guarantee that every table was rewritten. `SRC`: [`MSCOMMON`][mscommon],
   [`MSMARKCHANGED`][mschanged], [`MSSTOREDATA`/`STORETABLE`][mstable].
3. The next applicable query MUST refresh before solving; report `NIL` for the
   old inbound edge and `(CONS)` for the revised outbound edge, without
   another `ANALYZE` or calling either function. Do not equate this `NIL` with
   a proof about unindexed callers. `CHECKFORCHANGED` selects and updates the
   relevant changes; for an all-known dependency it can walk the changed set.
   In `RUN-C`, the separate raw relation lookup still returned the **old** edges
   after `DEFUN`, with a non-null pending flag. Typed `REANALYZE` changed both
   directions and cleared the flag; typed `FORGET` removed the new edges in both
   directions without undefining the caller. None of these steps ran the body.
   The redirected inverse line query wrote both its query echo and the result
   list to the scratch file. A leftover nonsense word was rejected in a trapped
   direct parser call; that check did not drive the Exec line reader.
4. `EDIT <name>` refreshes and resolves the name, prints its label and invokes
   `MSEDITF`; `SRC` traps a failing handoff per item and can print `failed`.
   In `RUN-M` the region selector then opens the active SEdit definition, and
   SEdit's Done returns to Exec without edits. Do not hard-code DEdit or
   treat initiation of region selection as an already open editor.

### Native Browser: invalidate the cache, then redraw on input

`RUN-B` enables this route explicitly by loading `{MEDLEY}/library/BROWSER.LCOM`;
this is not a required startup Browser. Issue `. SHOW PATHS FROM DD-ROOT` with
a graph built from Interlisp `DEFINEQ` definitions for `DD-ROOT → DD-MID → DD-OLD`
and separate `DD-NEW`. `SRC`: the [`PATHS` branch][ms-paths] checks updates and
dispatches to [`MSPATHS.DISPATCH`][browser-load] after the Browser load;
`NUMSPATHS` is selected when defined, in `WINDOWWORLD`, with `OUTPUT` equal to
`T`. The `OLDMSPATHS` fallback (including redirected output) is source-visible
but not part of this exercised Browser result.

| State or gesture | Required transition in the selected fixture (`RUN-B`) |
| --- | --- |
| First `. SHOW PATHS FROM DD-ROOT` on the native route | Enter native placement; held button 1 places the graph with title `PATHS FROM DD-ROOT`. Install the normal node-event handler (`APPLYTOSELECTEDNODE`). Outgoing adjacency is `DD-ROOT → DD-MID → DD-OLD`; the visible links have no arrowheads. `SRC`: Browser record and graph window refer to the active graph. |
| Replace displayed `DD-MID` with `DEFINEQ` calling `DD-NEW` | Mark `DD-MID` pending in the relation index, clear the Browser cached graph slot and put `REDRAWBROWSEGRAPH` in `BUTTONEVENTFN`. Preserve the old graph in the actual window property and draw the stipple over it. Do not confuse a stale Browser record with a nonexistent window or an already updated graph. |
| Enter and leave blank graph interior, no button | Preserve the stale window graph and redraw handler. |
| Held button 1 in blank graph interior | Use the saved path arguments to refresh the affected callable path and construct a new graph. Reuse the same single window, replace its graph property and the cached Browser graph with the new graph, clear the stipple, restore normal node routing and leave `DD-MID` no longer pending. Adjacency is now `DD-ROOT → DD-MID → DD-NEW`, with no `DD-OLD` node. No second Exec command or explicit reanalysis is needed. |

`SRC`: [`BROWSER.WHENFNSCHANGED`][browser-load] handles changed matching
`FNS` nodes; [`BRPATHS1`][browser-edges] records outgoing node IDs;
[`REDRAWBROWSEGRAPH`/`STBROWSER`][browser-redraw] replay saved arguments,
reuse a window by matching the `FROM`/`TO` discriminant, then route to the
ordinary node handler. [`SHOWGRAPH`][grapher-show] owns placement and graph
window properties. This is replacement of the graph after targeted index work,
not a claim of in-place edge mutation or atomic paint on error. Placement cancel,
redraw failure, node-menu dispatch, and other input paths are reserved below.

The [Browser library manual][browser-manual] says to reissue `SHOW PATHS`
after changing a function. The old drawing was indeed not updated on its own;
reissuing the command was **not** needed in this profile once the stale graph
received the witnessed click. See the [reviewed runtime crops and full visual
provenance](program-analysis.md#graphical-path-browser-invalidation-and-click-to-redraw)
for the stale/redrawn states. The crops alone do not establish cache or window
identity, handler replacement or pending state: those come from guest exports.
Do not infer the same change hook for Common Lisp `DEFUN` (`FUNCTIONS`) from
this Interlisp `FNS` result.

## Breakpoint and debugger

**Entry and exit.** `(xcl:break-function 'name)` wraps a scratch function and
returns a list naming it. It is not `CL:BREAK`, which signals a break where it
is evaluated. Invoke the wrapped function normally; in the selected context
it MUST suspend the pending body, attach a `BREAKPOINT` terminal and stack
pane, and wait. Track break-entry frame, current inspection frame, pending
form/environment, cached values (distinguish none yet from zero values), and
exit disposition separately. `SRC`: save/rebind terminal and stack state,
create native window when `WBREAK` and image stream allow it, report condition,
attach auto-backtrace as configured (`IMG`: startup `IL:ALWAYS`), then enter an
inferior Exec over the debugger table followed by the ordinary Exec table. An
actual `ERROR` entry can clear typed input; do not generalize that path to the
breakpoint. Release windows and temporary stack references on exit before
performing the final disposition. [`DEBUGGER`][dbg-entry], [`BREAK-AND-TRACE`][break].

| Exit channel | Required result in the selected breakpoint |
| --- | --- |
| `OK`, typed or via middle menu | Evaluate pending body if uncached, then resume with its values; if a prior bare `EVAL` cached them, reuse rather than execute again. Do not remove breakpoint. |
| `RETURN <expression>` | Evaluate replacement in debugger context and return its values from break-entry frame, not selected inspection frame. No implicit call of suspended body; omitted expression defaults to `NIL` (`SRC`). |
| `^` / `STOP`, or closing the active owning debugger window (`SRC` for close) | Unwind the suspended evaluation via `ERROR!`, no fabricated return value or rollback of prior effects; debugger close only exits when its process/terminal ownership test passes. |
| Remove via `(xcl:unbreak-function 'name)` in Exec | Change installed instrumentation, not an alternative way to resume a particular waiting call. In `RUN-D` returns the name list; next call runs directly. |

### Failure and recovery

A failure while evaluating in the debugger is not a successful continuation:
`DEBUGGER-EVAL` has an abort-to-previous-debugger path and `EVAL`/`RETURN`/`OK`
can report `:ABORTED` plus condition. Non-breakpoint `OK` tries the `CONTINUE`
restart then offers proceed selection; it is not unrestricted error recovery.
`RUN-C` exercises non-breakpoint `OK` at `CL:BREAK`: its `CONTINUE`
returns to the caller. Other error/recovery combinations are outside L1.

### Effective debugger command and pointer bindings

At the debugger prompt, use text + Return for command lines; `^` is a literal
caret token, not shorthand for the Control key. **Ordered dispatch:**
applicable debugger command → inherited Exec command → inherited evaluator
(no command match, including ordinary Lisp forms). No debugger-specific physical
key prefix or numeric/repeat argument is registered by these tables; numerical
operands below belong to command syntax. The live breakpoint exported the expected active two-table order (`IMG`).
Debugger supplies its own copy of a terminal table, so runtime
keyboard/interrupt deltas cannot be inferred merely from sharing
`EXEC-READ-LINE`. `?` or `? <command>` is Exec help in this context.

The following are **all 20 names in the resident debugger table** (`IMG`), with
source-derived action where not behaviorally confirmed. Brackets denote optional operands;
commands with no operand shown take none. `@` and `REVERT` accept a trailing
place sequence, not a keyboard prefix tree. Command argument, lexical selection
and error details outside the exercised subset are not promoted to L1.

| Input | Leaf / source-visible behavior |
| --- | --- |
| `@ [place ...]` | Set and display current inspection frame. Place tokens include `@` (reuse current frame as origin), `= <expression>` (evaluate a frame designator), signed relative integers, or frame names; default starts at entry search; missing frame signals. |
| `REVERT [place ...]` | Use current selected frame or resolve supplied place; unwind there and reenter debugger for the frame's saved call. Not a continuation equivalent to `OK`. |
| `?=` | Print arguments for selected frame. |
| `EVAL [expression]` | Evaluate supplied expression without changing the cached pending-body values, or evaluate pending body and cache its values when omitted. |
| `VALUE` | Show cached values; report not yet evaluated when uncached. |
| `UB [function]` | Unbreak the indicated function (default current breakpoint target). Does not itself choose a continuation. |
| `BT`, `BT!`, `BTV`, `BTV!` | **Print** from the selected frame: filtered external frames; all frames; frames with special bindings; frames with variables and extra frame information, respectively. |
| `DBT`, `DBT!` | **Attach** display backtrace, with filtering or without the skip flag, respectively. |
| `EDIT` | `DEBUGEDIT` searches outward from selected frame for editable interpreted source; reports inability if none. Not MasterScope `EDIT`. |
| `OK`, `RETURN [expression]`, `STOP`, `^` | Continuation/abort channels above. |
| `PROCEED [name-or-number]`, `PR [name-or-number]`, `PR! [name-or-number]` | Same restart dispatcher; `PR!` keeps shadowed restarts, other two remove duplicate names (anonymous entries not equivalent). With argument, select symbol by identity or 1-based displayed number. Without argument, list choices and read a confirmed decimal number or `N` decline; no active choices diagnoses instead of prompting. |

`SRC`: [command bodies][dbg-cmd], [backtrace commands][dbg-bt], [continuations
and restart selectors][dbg-exits]. Restart choices come from the suspended
context, in computed order, then `N` in the textual selector; digits may share a
prefix and require confirmation. `RUN-C`: with the ordered restarts `CONTINUE`,
inner `DVT-PICK`, `DVT-OTHER`, outer `DVT-PICK`, and Exec `ABORT`, `PR` hides
the outer duplicate while `PR!` retains it. `N` followed by Return declined
without leaving the debugger. Invalid positive ordinal and absent name also
left the called form suspended. Named `PR DVT-PICK` chose the inner one,
interactive `PR!` choice 4 chose the outer one, and `PROCEED 3` chose `DVT-OTHER`.
With more active restarts, the explicit `PROCEED 10` selects the tenth
one without opening the selector. This verifies the multi-digit line operand,
not the two-character route through `ASKUSER`. With active choices, an unknown symbol or
out-of-range positive integer diagnoses; zero, negative integers, and other
operand types fail the selector's type dispatch. This is a parameterized leaf
family, not fixed numbered keybindings. The graphical
restart menu has one `PRINC` label per active unshadowed restart and no `N` leaf;
cancel selection or decline without invoking the restart.

```text
BREAKPOINT window / middle button held -> transient debugger menu
  EVAL | EDIT | REVERT | ^           -> clear pending input, inject label + CR
  PROCEED                           -> Ways to proceed... menu (dynamic, above)
  OK                                -> clear pending input, inject OK + CR (witnessed hold/move/release)
  BT | BT!                          -> attach stack pane filtered | unfiltered
  ?=                                -> clear pending input, inject label + CR
  no selection                      -> no debugger command
attached backtrace pane
  middle                           -> inspect/edit menu for selected frame, no reselection
  non-middle accepted frame choice  -> change current frame, lexical context and inspector
  release-only / no menu / no selection -> no frame activation
```

The menu lines above preserve the **resident registration order** `EVAL`,
`EDIT`, `REVERT`, `^`, `PROCEED`, `OK`, `BT`, `BT!`, `?=`. The debugger
builds and caches the menu object on demand from `XCL:*DEBUGGER-MENU-ITEMS*`;
the export enumerates the registration variable, not a preexisting menu
object. Text `BT` and menu `BT` are not interchangeable. Menu hold help uses command documentation; there are no
application-assigned mnemonic keys or keyboard accelerators in its item list.
`RUN-C` distinguishes the real text `DBT` and `DBT!` pane updates: the
unfiltered pane includes the synthetic `(:BROKEN DVT-BREAK)` frame omitted by
the filtered pane. The direct pane handler ignores up-only events, raises the pane, prioritizes
middle state, and otherwise delegates to `MENU.HANDLER`; do not assume a right
button or chord is identical to left selection simply from the non-middle
branch. Frame activation updates the live frame pointer, menu selection and
break environment before creating/attaching its inspector. Source for menu,
close and fallthrough: [window handlers][dbg-ui], [backtrace handler][dbg-pane],
[native menu input][menu]. Generic title controls, inspector and editor menus
have their own bindings. The runtime table is structural evidence; only the
recorded menu and terminal sequences are behaviorally confirmed. In `RUN-C`,
`@` selected the broken frame and `?=` printed its `N = 7` argument; this did
not establish `N` as a lexical variable usable by an arbitrary input form.
`VALUE` reported that the body had not run; explicit `EVAL` of a scratch
expression left the cache empty and counter zero; bare `EVAL` populated the
cache with both values and advanced the counter once **before** `OK`. `VALUE`
then printed both values. `UB DVT-BREAK` removed the wrapper without leaving
the stop: the following `OK` consumed the cache, and the next call entered the
body directly. Reinstalling and typing `STOP` aborted without another body call.

## Trace, Advice and Step

**Trace.** `(trace name)` / `(untrace name)` are Lisp forms with an unquoted
name in XCL, not a line-command keymap. Source defines these as `NLAMBDA`
operators, not ordinary evaluated calls. In the one-name case successful
install and removal each return a singleton name list. The source also supports
explicit call-site operands, querying installed traces with bare `(trace)`,
and removing traces with bare `(untrace)`. `RUN-C` covers one explicit
`:IN` call site, not bare listing/removal: the direct call is silent and the
call via the selected caller logs entry and both returned values. A `THROW`
through that call logs entry without exit. Unbreaking that trace site via
`XCL:UNBREAK-FUNCTION` stops the records without suppressing later calls.
At a traced call the wrapper resolves
`*TRACE-OUTPUT*`, prints entry and arguments, calls the target once with a
higher dynamic trace depth, then prints exit and returns the original values.
Exit output follows normal completion, not an unwind cleanup. Preserve the
stream distinction: first output to the default display stream opens
`*Trace-Output*`; a nonwindow stream is possible; removing the trace stops new
records, not the window or its previous transcript. Window output is not an
input prompt and has no Trace-specific keys, prefixes, menus or abort gestures
in this path. The window inherits its native window handling (`SRC`: the
constructor creates the window and enables scrolling, not a Trace callback).
Generic Lisp interruption is not trace removal.

**Advice.** `(xcl:advise-function 'name 'form :when :before)` and
`(xcl:unadvise-function 'name)` use the evaluator and install/remove a wrapper;
no Advice-owned key, pointer, prefix, menu, Help map or abort handler is installed.
The selected before advice receives `XCL:ARGLIST`, not the target's lexical
parameter bindings. It MUST execute before the body on each advised call;
removal restores a direct call with the original value and no further advice
side effect. `SRC`: a null advice form or unsafe target is rejected without
installation, undefined targets signal, and the installer removes a matching
breakpoint before adding advice. The reverse direction is not symmetric:
`BREAK-FUNCTION` explicitly unadvises in its `:IN` branch, whereas the global
branch saves the current definition and wraps it, without that explicit
unadvise. Trace unbreaks a matching entry before replacing it; untrace uses
unbreak machinery. Do not assume instrumentation combinations commute. Advice construction
runs before forms, then the around-composed body, then after forms over its
captured `IL:!VALUE`/`IL:!OTHER-VALUES`; after forms are not unconditional
cleanup. Priorities, `XCL:INNER`, retained registries and installation failures
are source leads, not claims of witnessed behavior. `RUN-C` establishes the
ordinary order for one installed before/around/after chain: before → around
entry → body → around return → after, with both body values preserved. A
nonlocal exit from the body leaves the first three effects intact but runs
neither the around suffix nor after advice; after removal, a direct call
records only its body. [`ADVISE`][advise],
[wrapper construction][advise-body], [`BREAK-AND-TRACE`][break].

**Step.** `(step form)` installs a dynamic evaluator hook and writes inline on
`*QUERY-IO*` independently of the trace stream. Starting state is enabled with
zero indentation. With stepping active, a symbol or constant prints/evaluates
without waiting for a command; a stepped compound form prints and enters
`ASKUSER` at `: `. This prompt shadows ordinary Exec line submission. The ordered
resident five-entry table (`IMG`, `CL::STEP-COMMAND` disassembly) and its complete
application-owned key tree are:

```text
Step prompt (one guest character; no trailing Return)
  Space       -> Step: evaluate with hook enabled; increase nested indent; report values
  n / N       -> Next: evaluate current form without descending, report values, resume parent
  f / F       -> Finish: disable hook for remainder of this STEP; evaluate current form
  d / D       -> Debugger: break on this form in its environment; on normal return prompt again
  ^           -> ERROR!: abort the stepped evaluation, not a synthetic result
  ?           -> inherited ASKUSER help, same prompt (no step taken)
  other       -> inherited ASKUSER completion/no-match path (no application leaf)
```

`ASKUSER` supplies case-insensitive character matching and its own terminal
context. Space is a real Step leaf before fallback completion. At initial empty match,
Return is consumed by inherited `ASKUSER`; Escape attempts common completion,
which cannot select among these distinct first characters. For unmatched input,
source takes the wrong-input/bell path (with its terminal-buffer behavior), not
Exec self-insert. One unmatched `z` was injected before the successful
Space/Next/Finish sequence; no raw device modifier or repeat semantics are
claimed beyond these guest characters. No nested key prefixes, numeric/repeat
arguments, pointer choices or menu accelerators are installed by `CMLSTEP`.
Preserve command gating: finishing does not mean skip evaluating the selected
form, and Next does not disable stepping for the parent. `D` with debugger
`OK` can evaluate the same form once in the debugger and again when Next is
selected at the reprompt; the debugger's ordinary result is not used for the
Step result. In contrast, `RUN-C` used `d` → `RETURN 99`: `RETURN` bypassed
the reprompt, returned `99` to the surrounding call, and did not run the
selected form. This is a nonlocal debugger exit, not another normal return
from the debugger to `CMLSTEP`. `F` need not print its own `= ...` line: an enclosing previously
stepped frame can still report the returned values. [`CMLSTEP`][step],
[`ASKUSER`][ask], `RUN-D`, `RUN-T`.

## Conformance tests

Run `MEDLEY_DEVTOOLS_LIVE=1 python3 tests/test_medley_development_tools.py` with
private-harness prerequisites from [the runtime guide](runtime.md). This
[executable test](../../tests/test_medley_development_tools.py) launches a fresh
verified `full` session per case through the harness; it tests preserved behavior,
not a candidate implementation or a Python mock of the contract. Replay the same
UI inputs and compare structured semantic results against a candidate; do not
compare prompt serial numbers or window pixels. The guest exports only small
scratch data inside the private writable state; a failed assertion stops the
session and leaves its evidence there. The test is skipped by default.

| Test surface | Discriminating oracle |
| --- | --- |
| Registration | Compare all 20 live debugger names and all nine ordered menu labels; verify Exec contains `.`, the live auto-backtrace flag is `IL:ALWAYS`, and the breakpoint activates `[Debugger, Exec]` by table identity. Missing, extra and reordered debugger menu leaves are detectable. The baseline Step check spot-checks the five expected choices; the `RUN-C` Step test additionally matches the complete ordered compiled result-key constant, rejecting extra keys in that constant. This is not an exhaustive device replay. |
| Static refresh | Drive line analysis, malformed line, inbound lookup and redefinition, then inbound and outbound lookups. Guest exports from the direct command evaluator must be `(DVT-ROOT)` then `NIL (CONS)`, not a stale caller or an empty index. The screen witnesses the line route; the export does not alone prove what that line printed. |
| Suspension | With a target body counter, typed `OK` returns `14`; the full `EVAL` → `VALUE` → `OK` sequence returns `12`. `RETURN 99` returns `99`; `^` leaves no result binding. The cumulative counter is 2, unbreak names the function, and the next call returns `18`. This rejects duplicate execution across the three-command sequence but does not independently check when the body ran or what `VALUE` printed. The original dossier witnesses the middle-menu `OK` route separately. |
| Trace and Advice | Trace to a string stream checks a single argument-entry/result-exit pair across two calls, of which the latter has been untraced; visible default stream is a separate probe. Before-advice records exactly `((7))` across the advised `(7)` and post-removal `(8)` calls, which return `14` and `16`. |
| Step | Help, unmatched key, then Space → Next → Finish return `6`; `D` → debugger `OK` → `N` yields `8` with two body evaluations, and `^` leaves no result binding or additional evaluation. |

### Follow-up cases (`RUN-C`)

These executable cases address the six former `TODO-RUNTIME-…` obligations
for bounded scratch fixtures, not for the entire reachable application.
Assertions compare guest exports; named captures are separate visual witnesses,
not screen assertions.

| Original obligation | Follow-up test and discriminating outcome |
| --- | --- |
| `MS-GRAMMAR` | `test_masterscope_grammar_and_index`: `DO` and passive queries agree; singleton list syntax finds two callers; extra tail is rejected; `CALL` is installed in the resident dictionary. Bare `.` remains at Exec; typed `OUTPUT` writes the query and answer to the selected file. |
| `MS-INDEX` | Same test: raw forward/inverse edges are stale with pending set, both directions change on explicit reanalysis, and both are cleared by `FORGET` without undefinition or invocation. |
| `DEBUG-LEAVES` | `test_debugger_command_effects`: `@`/`?=` frame and argument display; empty cache → explicit `EVAL` (unchanged) → bare `EVAL` (two cached values, one body run) → `VALUE`/`OK`. Filtered and unfiltered display backtraces differ; `UB` preserves active suspension, and `STOP` aborts without binding a result. |
| `RESTART` | `test_restart_selection`: unknown name and out-of-range number stay suspended; decline, named and numeric selectors, distinct inner/outer duplicate targets, explicit ordinal 10, and `OK` via `CONTINUE` yield the indicated scratch outcomes. |
| `STEP-DEVICE` | `test_step_device` plus baseline: complete compiled result-key list; Return, Escape, unmatched key and Help before a valid Space → Next → Finish sequence; opposite-case examples for Next, Finish and Debugger; uppercase `D`/`OK` reprompts, lowercase `d`/`RETURN` escapes and does not evaluate the form. |
| `WRAPPERS` | `test_wrapper_order_and_unwind`: trace only the selected call site, reporting both values on return and no exit record after `THROW`; advice before/around/after ordering and suppression of post-body work on unwind; calls after removal are uninstrumented. |

### MasterScope extension and Browser cases (`RUN-X`, `RUN-B`)

Both are opt-in preserved-system oracles on fresh private `full` boots. Run
with the [Medley harness tools](runtime.md) on `PATH`:

```sh
MEDLEY_MS_EXTENSIONS_LIVE=1 python -m unittest discover -v -s tests -p test_medley_ms_extensions.py
MEDLEY_MASTERSCOPE_UPDATE_LIVE=1 python -m unittest discover -v -s tests -p test_medley_masterscope_update.py
```

| Case | Discriminating oracle |
| --- | --- |
| `MS-EXTENSIONS-SYNONYM` | [Public synonym lifecycle](../../tests/test_medley_ms_extensions.py): canonical nonempty/empty results versus trapped parse failure; literal child wins over wildcard; two-target list passes intact; typed `OUTPUT` echoes and answers; overwrite changes the next result; clearing one leaf does not disable its sibling or alter the canonical answer. |
| `MS-BROWSER-INVALIDATION` | [Native Browser update](../../tests/test_medley_masterscope_update.py): place graph, verify old edges and normal handler, redefine midpoint and inspect the divergent window and cached graph states, test pointer motion without refresh, then held blank-area left-button redraw. Assert same window, different graph object, revised adjacency, restored handler and cleared dirty entry. |

## Known unknowns and closure probes

The inventory is not certified as an exhaustive effective binding test. The
following cases reserve stronger compatibility; the bounded results above do
not predict equivalent behavior in these regimes:

| Reserved probe | Setup, action and evidence needed |
| --- | --- |
| `TODO-RUNTIME-MS-EXTENSIONS` | Synonym lifecycle with a single captured object is covered by `MS-EXTENSIONS-SYNONYM`. Still install a disposable type alias, probe spelling-correction retries and conflict/fallthrough, and test multiple captures, optional tokens, composed Boolean sets and the legacy subloop. Compare public results, correction and abort boundaries, not assumed parser trees. |
| `TODO-RUNTIME-MS-BROWSER-INPUT` | With a synthetic graph, exercise `TO`/inversion, filters and textual output fallback; enumerate node-menu leaves, alternate buttons, modifiers, chords, cancellation on placement/menu and window close. Check visible state, selected node/action and cleanup after each gesture. Blank-interior redraw does not certify those branches or redraw failure behavior. |
| `TODO-RUNTIME-MS-INVALIDATION` | Use undefined, compiled-only and higher-order targets, then deletion, failed multi-target operations and undo; read both directions and the pending table after each. File sets and database persistence require separate fixtures. |
| `TODO-RUNTIME-DEBUG-OTHER-INPUT` | Test `REVERT`, `EDIT`, invalid frame and operand shapes, verify output differences of all textual backtraces, and enumerate real debugger Help/edit/interrupt settings. Replay remaining menu leaves, cancel, frame/inspector selection, right-button and chords, and generic close; compare selected-frame identity, callback effects and cleanup. |
| `TODO-RUNTIME-RESTART-OTHER-INPUT` | Repeat the wide and nested fixtures with physical shared-prefix digits (an exploratory `1` → `0` → Return remained at the prompt), anonymous restarts, targeted evaluation-abort recovery and graphical cancel/selection; compare displayed order and returned values. |
| `TODO-RUNTIME-STEP-MATRIX` | Enumerate normalized character classes under the active `ASKUSER` table, including modifier, repeat, buffered input, focus and interrupt effects; replay compiled callees and nondefault `STEP-SLEEP` separately. |
| `TODO-RUNTIME-WRAPPER-COMPOSITION` | Probe duplicate/undefined installs, conditional breaks, mixed wrapper order, redefinition, registry changes after failure, optional/keyword/rest arguments, concurrent processes and advice priorities. Assert the target and registry state before and after each branch. |

## Artifact and runtime identities

Source: Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57`, Maiko
`9259716e9a797fefcdb59b6418b00f434c48dc40` (verified pinned checkouts). The
artifact ledger below distinguishes release bytes from resident tables and live
results. The two companion dossiers retain their own independent session and
capture provenance; no new raw image is published by this specification.

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` | 183306570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `full.sysout` | 11510272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `MEDLEYDIR-INIT.LCOM` | 2489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |
| Maiko Linux `ldex` | 1285520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| `medley/library/BROWSER.LCOM` (`RUN-B` explicit load) | 11692 | `ca6f91cae8e63c4f9c17c0404737d0603af35bb87cac05576de5558298f1b6e2` |
| `medley/library/GRAPHER.LCOM` (distribution file; resident load origin not independently identified) | 64990 | `55d707e56a63b3b215660f14128c9c458c602d81567e18394589610596159f37` |

### Harness session and provenance

`RUN-T`/`IMG`: `devtools-test-d7ff2d2d10`, generation `000001-1e17a4174618`,
2026-12-13 05:22:04–05:23:09 UTC, schema 2 `verified-launch-plan`.
The `Medley` X11 client was `2097153`, 1222 × 822 at `(0,0)` on screen 0.
Private Xvfb 21.1.24 (`1280 × 960 × 24`, no TCP, cookie required, XTEST
advertised, MIT-SHM absent) and Bubblewrap 0.12.0 isolated user, mount, PID,
IPC, network and UTS namespaces, with read-only release and private writable
guest state (launch-plan evidence, not a separate kernel trace). Host Linux
x86-64 7.3.0, Python 3.14.8, xdotool 4.20260303.1, xdpyinfo 1.4.0, and
ImageMagick 7.1.2-35. Harness `medley-computer-use.py` (45756 bytes) SHA-256
`6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a`;
launcher `run.py` `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`,
fetch module `2ec9f5237d5dea21891c48e1f51ee8e5c1f7d53615457791f7ae2b268d385358`.

Ordered inputs are reproducible from the test. Actions `1–20` focus Exec at
`(156,300)` and export tables and Step bytecode; `21–62` define, analyze, query,
redefine, and check direct query results; `63–120` exercise breakpoint entry,
active tables, `OK`, cached `EVAL`/`VALUE`/`OK`, `RETURN`, `^` and unbreak;
`121–138` exercise default-window and redirected Trace; `139–180` exercise
Step Help, unmatched key, Space/Next/Finish, debugger round trip, and Step
abort; `181–192` exercise Advice; `193–194` perform `(il:logout)`. Each odd
intent has a matching even `dispatched` outcome (host transport, not proof of
guest dispatch). `actions.jsonl` SHA-256
`8485daebdaf9dbb438a6b0910c3dc9d4d3a66f3fa3fe3347b1cf0420be1b09e0`;
`bindings.out` `31f665861bc38487d51d13edcc7a2a617ebb2f4c2834c1c5d66837f12838d03f`;
`step-code.out` `3024d5cdc692f619db801ef03204c2b46465bd99d46c9fc25312fbabeb17c6ed`.

Natural launcher exit, return code 0, no TERM or KILL sent to launcher;
Xvfb returned 0 after teardown TERM. `forced_stop=false`,
`wrapper_kill_escalated=false`, `state_may_be_incomplete=false`, base image
hash unchanged. Direct Maiko exit status was not separately observed.
Private `lisp.virtualmem` remained (11701760 bytes, SHA-256
`5a6531498b540c5b2fad7750b992723550b01b478b16e1912ece2e9ddd1ebcdc`); no
resume; `guest_save_verified=null`, `guest_persistence_verified=false`.
Final `run.json` SHA-256
`bb1268dde412da4cb9a55ccbbf712d4f31e11a23206b161b9669d21498ba6d6a`.
The exploratory `t29-devtools-sol` generation `000001-dccb1fd38a88` used
identical artifact and tool hashes, rediscovered the table after a failed
unquoted-lambda probe, exercised Step Help, debugger entry/retry and abort,
and ended naturally without forced stop or incomplete-state indication.
Its initial failed probe is not counted as a behavior of the tools.

Local witnesses below remain unpublished pending capture-specific review;
pixels are RGB8 row-major without alpha. The existing dossier crops provide
reviewed visual evidence for caller refresh and the held breakpoint menu.

| Local capture | Outcome | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | ---: | ---: | --- | --- |
| `0001-masterscope.png` | 54 | 5547 | `f80cb1d51b1d25f63c00008efcb78b1f5761f0a3eac49fa603d96f8dbda95e14` | `73abe5498ae90d2fc906d75897a61208b57a880932fa619cc09d1fd3abd21d37` |
| `0002-breakpoint.png` | 68 | 6982 | `c7fba888f5c3610d64a469d1231999f615d5f3a4a219013ed9347b61c7971865` | `21c90d86b368b3a8047ef840bb7853d112096d2e87bfea5593cef07d17452c88` |
| `0003-trace-window.png` | 128 | 6560 | `9e9e6ea4deeae19656dff995e4d9c200aa4318337642c0f2b9ad4aa2901bb892` | `c8c3b428a022cd24c9b4e0a06f80123790ecc05d9e35e228c18061025ca22eca` |
| `0005-step-help.png` | 142 | 6421 | `943e4b2e33d92b8fbe2db35ee8cc118e11767521c0c5d611fc569343c67475e2` | `8c1a4df9dc5d67131372c58c6010d38cf0fcec497d7609c0dfa10c4fd916aa5b` |
| `0007-step-debug.png` | 162 | 6530 | `81c9631e33b4de42e21958c04370fcc953bd8fb065f891ca429eabfaf2862a82` | `f130be9c3db9f77cad9b7525386bff9a9534d0f8fe2b1d932fcba4c383b6af26` |
| `0008-step-reprompt.png` | 166 | 5742 | `8f811fd9c8c6497db25e2be58ce8a1be005adb3206232f77727a577cfc5c2927` | `e73f47847d8d1b10ffafae633a562e23669504b96928c5db51f53e1092a4346e` |

### Follow-up runtime provenance (`RUN-C`)

The 2026-12-13 UTC sessions used the same four release component identities,
Medley and Maiko source revisions, launcher/fetch bytes, and isolation and
window geometry as above. Harness revision `e3129fabc6495cbd1c9205125709778ef5dd68df`
(last commit touching the script), with the same `6cd73ad9…` bytes; no harness,
release or source revision change. Fresh `full.sysout` boots; private scratch
exports only, no resume or verified guest save. Coordinates are client-relative.
`actions.jsonl` joins each input intent to its dispatch outcome; the test method
supplies the exact ordered texts and keys. Counts are final record sequence numbers,
not counts of distinct physical input events. The first action focuses the Exec;
the last pair requests `(il:logout)`. All listed runs ended with natural wrapper
exit 0 and Xvfb teardown TERM, no launcher TERM or KILL, unchanged base hash,
`forced_stop=false`, `wrapper_kill_escalated=false`, and
`state_may_be_incomplete=false`. None established a direct VM exit status or a
verified guest save. Files named below are relative to their ignored session or
generation directories, not downloadable archive links.

| Witness | Session / generation | UTC interval | Actions | `actions.jsonl` SHA-256 | Final `run.json` SHA-256 |
| --- | --- | --- | ---: | --- | --- |
| MasterScope | `devtools-test-a58d45880b` / `000001-c083953ce588` | 05:43:54–05:44:27 | 82 | `ecfb65210bc7767aeaf3162ab7b6becf823bdc33bab2ab07024ebc4fa7a0f4d1` | `a812126a22e95ed7a9b2fd7bc0e531022af486514db0e8b842b3da3518e0a252` |
| Debugger | `devtools-test-0a65aa5c62` / `000001-3c52ac653dc7` | 05:46:39–05:47:45 | 106 | `ffd45cabbf000889881d91aeea0191eb0401df734e4319a6de40e2320cbc756f` | `c396064ca94baef7caaca3582dffe0131087f19cca8191edd5ca2478c32276e9` |
| Restarts | `devtools-test-11d2ed98ba` / `000001-68b0a66f7b28` | 05:48:24–05:49:15 | 96 | `4b7e5e3194a562acda4bb487b62e8100e69b47e97888726b2456ad6a36c49f4e` | `9fd57b1b167c8c99e52c6c293f743a0324dcc69baca25ea8a4322f031aeec55e` |
| Step | `devtools-test-0253ba14e5` / `000001-977d1a337078` | 05:43:54–05:44:15 | 50 | `e179151ee83de1ad922a8f948d3c13e187126952d6da8d0facae63a4f874229b` | `f165f3a62130af98fa1a2f465d589ad0d91e01d9618e702bf4d6d9a867c2af0e` |
| Wrappers | `devtools-test-c2ac61a24b` / `000001-2fb9683da547` | 05:43:54–05:44:20 | 48 | `48f1cad728415186253cff8b0721ed8f5ecd1622906f46aa3366a8803e2e2fba` | `6580888c270a3f86384c4367e95457453b1783069690609e1c462ae81014509f` |

The final private `lisp.virtualmem` identity is also in each `run.json`:
MasterScope 11549696 bytes (`48a06649f9980e7f148289a28e86c358367ceccf730a9c61fb5bd60d775dd5ab`),
Debugger 11720192 (`fe55a2bdc59a73121996c8c23fe031f5427973f1ebe1bc0401d82feeb25a14e9`),
Restarts 11798016 (`fa585f435c7b254ccdf6487b9f0f9852ee3e3d4576c06e6178770bb7146d179d`),
Step 11638272 (`389e6459e1c559a15dfeaa1aa38495f66e575209613e4b3f334842fb2d8886d1`),
and Wrappers 11602432 (`7d4cada7d5edc740f3620f8bc18003e2a51b8f83a306f737bba9fc35e1e55a85`).

Selected scratch semantic exports:

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| MasterScope `grammar.out` | 38 | `8a1f95bb8aa59328ed7f78cb42888d4f186961a0c34e49421e350d93c4721e98` |
| MasterScope `query.out` | 62 | `2159743684f53454f6772ead57e879d68d4581f60bcf47ec68f89f2b0762beb6` |
| MasterScope `pending.out` | 42 | `a1a89c2351e048125bab03b064cbf6e332597a9be25f180708a57cab6a7914ac` |
| MasterScope `reanalyzed.out` | 42 | `1d88d2a6a69319fd0761bb96008cb3f46ef3145c20dba409239efae556a45fd8` |
| MasterScope `forgotten.out` | 32 | `59d194e943bfe18d871b2b3e89f0c00032723318ada4c8fb977a7924ebeacebe` |
| Debugger `debug-uncached.out` | 8 | `1efeaf7b1eb54ef79679e121a78a5f27b8cc9278e78cfbfd1695ea8f3623ced5` |
| Debugger `debug-cached.out` | 13 | `19bf14c3f41ae033efe080a0c14081e551d967ece75dd3be7b61647c7185275f` |
| Debugger `debug-filtered.out` | 1700 | `a1bc4d5b5f7a6038e798676783b361cc97124f2ae25390aaa16c0f7b8a3be155` |
| Debugger `debug-all.out` | 1944 | `344e343afa618bdeeaee81d7ecd4df79c02ec68cae9744eb1d2f4fe7015fe338` |
| Debugger `debug-resume.out` | 20 | `9bcc906fc4154003b60c1d1178643dc528b4dd28a5989a3c760403fe5e993ea5` |
| Debugger `debug-stop.out` | 8 | `87ef7a533db56c362652cc9d2dcb04bfe3e38b34aa29ad317f93568b5087bb71` |
| Restart `restart-results.out` | 34 | `0796f1d238fdac93bc2da24d7e998395ece49049fb7f387b4adbbd71193a3852` |
| Restart `restart-wide.out` | 3 | `917df3320d778ddbaa5c5c7742bc4046bf803c36ed2b050f30844ed206783469` |
| Step `choices.out` | 6924 | `3024d5cdc692f619db801ef03204c2b46465bd99d46c9fc25312fbabeb17c6ed` |
| Step `step-device.out` | 18 | `92e310c9a6851f2db7014d6feaad81fed49a931a0e8531f6719d39312a8ca5d6` |
| Step `step-return.out` | 13 | `3c30a9c3b3262094d435e85071bc91ce355be91b79edc5a733a268941ff2e814` |
| Trace `wrappers.out` | 201 | `f06b74197c34fc8a5c033cf662dd86e2916cc4791900c92771ebdabfc59c409d` |
| Advice `advice-order.out` | 139 | `15dc13c86abc04ca8618e0e21b0a78cd2b208347884775a78fcbf706fde4dc3f` |

Representative local screenshots are 1222 × 822 RGB8. Screenshot TODO: these
captures include unrelated desktop and console regions and have not had
capture-specific crop and publication review; the raw media remains local.

| Local capture | Outcome | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | ---: | ---: | --- | --- |
| MasterScope `0001-empty-query.png` | 44 | 7401 | `9e067b7e6694b70c0311eda450d0e74edc742387584cdffb79a7609231581305` | `2ce97f5f9da6f8ab42516d4c7992545cae6a330f785048d44c4e07e42ef81388` |
| Debugger `0001-debug-uncomputed.png` | 14 | 7274 | `9c55ea9718d419cd7f66222efbd8b74623ec1d6077a4fe820df18097b38b22a2` | `a744e833014bf23977ba47a093b7fbcb9363cd52a2d02afbcc4d573d01dc606d` |
| Debugger `0002-debug-frame-args.png` | 22 | 7444 | `06dd609eee2f3bddb1865cc5eb4412a5c183f0f5e7648c5b8ff169213832b435` | `3f3b3c2d117963d3c80685a34a2207de77ec931bceb1504ebd808d7afe41bbb8` |
| Debugger `0003-debug-explicit-eval.png` | 26 | 7504 | `d864fab39a2f964158d4185b553f19e11333eefcc9ed2d01b3d39e5fdf21e2dd` | `2fcd268ade26cb8a06fa14ba429046ada817d3fee2993d9b8cb6441db2f4d20b` |
| Debugger `0004-debug-cached-value.png` | 46 | 7723 | `a6a2146d6000dd62627a9b9f09b294805d175dd882a4e4b8eeacf6b383467b64` | `f33205ff45f3e413a13b24b99a506bd5b409db141b1c089b20c12be21494a229` |
| Debugger `0005-debug-filtered-pane.png` | 58 | 8371 | `1fa9824fed45b77cb2f0291d2cd803b02af8f84aa88861140a395fc9edc28a53` | `6c13089c120ef9c2b21495e6c3bb38cafb9933ee3e13dfbc0d3f007104022caf` |
| Debugger `0006-debug-all-pane.png` | 68 | 8003 | `f2b0759186a90446cf8a5336ffe980118cc78f3c5cd285223e3f42a4757e3caa` | `51521262f85b81e0c2ee24ff7b64103cc906dcbcc04c80487204f6521f84f9a0` |
| Restart `0001-restart-invalid.png` | 18 | 7747 | `fa1a3b54cbd5c7d7c0c42ca01d163ee396fe2e82d78aa7f6ed89b13b2b5645a9` | `e4b6a28b854c605e74b06c9c80d95e1602ff994d65b39cc2d1a032810518b680` |
| Restart `0002-restart-shadowed.png` | 22 | 8235 | `7fefdba4b7be0dccceed9ac308d50f66d5709644c32a90f27c1747754bef5f2d` | `c2a34ca9cb814d71c6666418e910e6a92a4d5d2eda55016fdd8a9549253fdfa3` |
| Restart `0003-restart-all.png` | 36 | 8450 | `0c80cb8e87f1933a3d9463fd180d1be941e9adc45d870ce4f5e80bc5dd45972f` | `d058b63156057776513d026cbeb9fe192ed38467262a964a71de3e5c5de5b692` |
| Step `0001-step-unmatched-help.png` | 22 | 5865 | `c6f9c96d8af6e494e1e25932fbd953cd864ce266600fce3bd1328384fa5e7c60` | `ee07b3ed64db9a8e75b3cf09d660d4626355b83360cf2ba836d9f4486354b196` |

### Browser and synonym runtime provenance (`RUN-B`, `RUN-X`)

Both used the four pinned release artifact identities above (`full`, schema 2,
`verified-launch-plan`), Linux x86-64 7.3.0, Python 3.14.8, private Xvfb 21.1.24
(`1280 × 960 × 24`, MIT-SHM absent, XTEST advertised, cookie required, no TCP),
Bubblewrap 0.12.0 isolated user/mount/PID/IPC/network/UTS namespaces, xdotool
4.20260303.1, xdpyinfo 1.4.0 and ImageMagick 7.1.2-34. Selected X client
`Medley` `2097153`, 1222 × 822 at `(0,0)`, screen 0. Launcher and fetch helper
hashes as in `RUN-T`; updated harness (47135 bytes) SHA-256
`b9b04201c9119221b3dba050ac6e46c6277423ba9fa356fd1ca08bd4ed9bf273`.
Both took the natural wrapper exit after `(il:logout)`; wrapper return code 0,
Xvfb return code 0 after teardown TERM, no launcher TERM or KILL, base sysout
hash unchanged. `forced_stop=false`, `state_may_be_incomplete=false`,
`wrapper_kill_escalated=false`. No direct guest exit status, verified guest save,
or persistence result. UTC on 2026-12-13:

| Witness | Session / generation | UTC interval | Action journal rows | Journal SHA-256 | Final `run.json` SHA-256 |
| --- | --- | --- | ---: | --- | --- |
| `RUN-B` | `deep-devtools-01f516ec90c9` / `000001-1c73c2de1602` | 07:42:40–07:43:21 | 98 | `2ddd505dbc5ef5e94f90b7ad9f6be5d5b58b885789a87b7c72ba74c52e31e1b8` | `b0829aac8e224745b2f9acb5044e390e467e3d21a64a23dd3289fee6c145c2b3` |
| `RUN-X` | `bind-ms-extensions-c5320d329df0` / `000001-00262fd065f2` | 08:08:31–08:09:05 | 84 | `80488b3046d7d8aa318999c1fa822faa8b239c0682e55c7f783a351021069545` | `a054f659244759d511d13f05db4b25a0cb7f21e7da76264d26bb624dee7ded26` |

The ordered gestures, state exports and capture provenance for `RUN-B` are in the
[companion dossier](program-analysis.md#graphical-path-browser-invalidation-and-click-to-redraw)
and [asset catalog](../assets/medley-screenshots/index.md#masterscope-browser-redraw).
For `RUN-X`, records 1–32 focus Exec, define and analyze the scratch functions,
check valid and rejected queries, and install both synonym leaves. Records 33–54
exercise the two typed commands and callable equivalents; records 55–82 replace
and clear the short leaf and check their effects. Records 83–84 deliver logout.
Each intent has a corresponding `dispatched` outcome. The private
`lisp.virtualmem` hashes were `0a525ea511ad15559766f80f70d1bc7f10d6717eb2429efac7a1e20edd96c81e`
(11564032 bytes, `RUN-B`) and `4532e53532c7733c95447b1fe50da09f9a299652e4a14a175d00afc6445867ac`
(11549696 bytes, `RUN-X`). Selected scratch exports for `RUN-X`:

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| `before.out` | 25 | `d8ce3d831e581a8b0f3388cb498dd2d23a2a153b42753edbb6754b070a342a67` |
| `line.out` | 57 | `c21a8772423957043bb2f5e49cf271df17faa7b55149b6adc5fa9bce608701f0` |
| `installed.out` | 63 | `e757f48d675093be6aff207bed030e65a774b71b191e26ae0a446b9debbfd902` |
| `replaced.out` | 29 | `af52f9f1c439b7ff230b6ed54a34d2b7792a453e2a061d89b5182a011c99f09b` |
| `removed.out` | 25 | `ee59b402c71cc7bf1b62f01e91605ccddfa34ee4fc1fd3c541c5f1b0dd12238b` |

Screenshot TODO (`RUN-X`): `0001-synonym-forward.png` visually verifies the
ordinary Exec line route and `(MSX-A)` result after record 54, at 08:08:54.428
UTC. The full console image includes unrelated windows and researcher probe forms;
it stays local pending a minimized crop and a use-specific rights review. Raw PNG
(7622 bytes, 1222 × 822) SHA-256
`c511528ca4f2bd748e58d792b313900500b4d329bb3ac877a0cd490079499e21`, RGB8
row-major pixel SHA-256
`6eafd66603bb5e24131b8b7b54503ac8a01ba34ef629ef0333a811f5fac20ad7`.

## Primary sources

Last verified: 2026-12-13 UTC. Primary historical references: Xerox's
[*Interlisp Reference Manual*, ch. 19][irm] for change notification; Venue's
[*An Introduction to Medley*, release 2.0][intro], ch. 18, for analysis commands
and the explicit historical load step; Xerox's [*Interlisp-D: A Friendly Primer*][primer],
ch. 14, for debugger controls; and the [*Medley 1.0 release notes*][notes],
§§15.1–15.2, for Trace/Break separation and Advice argument handling. These
manuals are separate witnesses, not selectable runtime profiles of this contract.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[exec]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L448-L552
[msparse]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MSPARSE#L684-L764
[msengine]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MSPARSE#L258-L376
[ms-syn-register]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MSPARSE#L1215-L1246
[ms-syn-match]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MSPARSE#L1046-L1156
[ms-paths]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L3392-L3454
[browser-load]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/BROWSER#L14-L153
[browser-edges]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/BROWSER#L155-L201
[browser-redraw]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/BROWSER#L419-L501
[browser-manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/BROWSER.TEDIT
[grapher-show]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/GRAPHER#L1854-L1923
[msentry]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L2578-L2644
[msrun]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L3220-L3395
[mscommon]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MSCOMMON#L45-L130
[mschanged]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L2411-L2434
[mstable]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/MASTERSCOPE#L817-L892
[dbg-entry]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/DEBUGGER#L133-L266
[dbg-ui]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/DEBUGGER#L359-L520
[dbg-cmd]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/DEBUGGER#L523-L705
[dbg-bt]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/DEBUGGER#L886-L918
[dbg-pane]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/DEBUGGER#L1079-L1167
[dbg-exits]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/DEBUGGER#L1365-L1498
[dbg-edit]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/DEBUGEDIT#L18-L67
[menu]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/MENU#L394-L518
[break]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/BREAK-AND-TRACE#L410-L558
[trace]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/BREAK-AND-TRACE#L61-L114
[trace-install]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/BREAK-AND-TRACE#L324-L403
[advise]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/ADVISE#L195-L280
[advise-body]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/ADVISE#L511-L540
[step]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLSTEP#L34-L122
[ask]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/ASKUSER#L134-L515
[event]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xwinman.c#L181-L237
[blit]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xbbt.c#L29-L83
[irm]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/dinfo/CHAPMASTERSCOPE.TEDIT
[intro]: https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/199202_Medley_2.0/An_Introduction_to_Medley_Release_2.0_Feb92.pdf
[primer]: https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/198510_Koto/3102300_Interlisp-D_A_Friendly_Primer_Nov86.pdf
[notes]: https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/198809_Medley_1.0/400006_Lisp_Release_Notes_Medley_Release_1.0_Sep88.pdf
