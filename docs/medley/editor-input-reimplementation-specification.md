---
type: Reimplementation Specification
title: Medley SEdit and TEdit input reimplementation specification
description: Native scratch-editor input, live binding inventories, rich-document Put, and SEdit completion and compiler recovery in the pinned Medley release.
tags: [medley, sedit, tedit, input, reimplementation]
timestamp: 2026-12-13T06:27:29Z
---

# Medley SEdit and TEdit input reimplementation specification

## Status and reconstruction claim

**SEdit and TEdit do not share a command table.** The pristine Full startup image's native SEdit has a hash keyed by guest character codes and Lisp symbols; the native TEdit scratch document dispatches guest character codes through its text stream's readtable. The compatibility boundary is their **startup scratch editor lookup maps**, with a live enumeration of all 65,536 guest character codes in each context. The native SEdit command loop and TEdit function dispatcher were also replayed across that whole domain with inert handlers. Stock-handler witnesses distinguish TEdit input filtering, actual mixed character weights from Buttons, filename prompt cancellation and acceptance, rich-file reopen, and the effects of early and late Put failures. SEdit Done & Compile installs the edited live definition before the compiler can fail; aborting that debugger break leaves the installed definition available to compile again. This does not close every command body, physical keyboard mapping, modal prompt, field interaction, pointer chord, or cross-editor transfer. Neither the lookup inventory nor the inert replay proves that every leaf can be reached on a PC keyboard or that its real handler executes as current source suggests.

## Profiles, normative language and evidence

| Profile / grain | Target | Required scope |
| --- | --- | --- |
| `M26-Full/Scratch/L0` lookup | [Release `medley-261130-635f9f8f_260319-9259716e`][release], packaged Linux x86-64 Maiko `ldex`, `full.sysout` with packaged greet, fresh login directory, `LDEKBDTYPE=X` | Exact enumerated rows and default routes below. SEdit expression starts in the XCL read/print profile; TEdit starts with the ordinary writable blank stream and its default table. |
| `M26-Full/Scratch/L1` dispatch behavior | Same | Preserve L0, the controlled command-loop/dispatcher results, native menu descriptor projection, and the named stock input, formatting, prompt, abort and commit branches. The named closure probes limit behavioral claims. |

`SRC` is Medley revision `635f9f8fa16766529d24b1d09987369b2bdfcc57` and Maiko revision `9259716e9a797fefcdb59b6418b00f434c48dc40`; it does not prove installed behavior. `ART` identifies files by bytes/hash, not code provenance. `LIVE` reads tables or control descriptors from running scratch editor objects; it proves installed state, not method bodies. `REPLAY` invokes native routing with inert handlers in copied state. `RUN` is an observed Xvfb input/action/result. `MAN` is historical manual corroboration, not a release oracle. `TODO-RUNTIME` is an unclosed claim. `MUST` denotes a requirement of the declared reproduction scope; lookup conflicts prioritize `LIVE` for the selected image, and source-only behavior stays so labeled. No historical source-level, file-format, timing, or pixel compatibility is promised.

## Architecture and interaction state

`SRC`: [Maiko/Medley input and windows](input-and-windows.md) supplies the X11-to-guest route: startup X keysym assignment, modifier/down state, active guest keyboard actions, interrupt interception, then guest character input to the current TTY owner. Keep guest TTY ownership separate from hover, the Maiko X window's focus, and editor window exposure. Use guest decimal charcodes in the maps below; `Control` can collapse case, but Meta retains distinguishable upper/lower codes where the keys actually produce them. Host `Alt_L` is not a portable spelling of guest Meta. In the captured Xvfb mapping, `Scroll_Lock+m` produced the observable SEdit attachment; do not generalize this across hosts.

`SRC`: These are **native Interlisp-D** window applications: SEdit installs window/process/scroll callbacks and uses native `MENU` and `FREEMENU` ([SEDIT-WINDOW][sw], [SEDIT-COMMANDS][sc]); TEdit has native pane-window callbacks, a display/text stream, native menus, and in-stream menu fields ([TEDIT-WINDOW][tw], [TEDIT-MENU][tm]). Neither observed editor path uses a CLIM application frame, port, presentation translator, or CLIM command table. “Pane,” “menu,” and an embedded object's callback do not establish CLIM use. The native window manager, guest TTY, scrollbars, and prompt input subsystem remain separate owners; see the [native window and menu specification](window-menu-reimplementation-specification.md) for inherited dispatch.

| Owner | Mutable state relevant to routing (`SRC`) |
| --- | --- |
| SEdit edit context | Typed structural/atom/string caret, source and destination selection state (including pending delete), open lexical node, undo and undo-of-undo lists, read/print profile, monitor, process type-ahead, and completion hook. Environment holds the table, Help description, and default handler. |
| TEdit document | Text stream, selection and secondary selection, word-break table distinct from command readtable, read-only and protection state, edit-active and finished flags, optional `CHARFN`/`LOOPFN`, history, backing file/pieces, and dirty state. Split panes share the document/command table but hold per-pane display and selection geometry. |

## SEdit dispatch and lookup inventory

`SRC` ([command loop][sb], [key acquisition][st], [table construction][sc-build]): consume queued process type-ahead before waiting on the guest TTY for a charcode. An externally enqueued list is already a command descriptor; invoke it with no charcode and clear the escape latch. Otherwise, if the latch is armed, invoke the default character handler and clear it on normal return. Otherwise choose **one** leaf: direct code first, then the effective readtable classification (`GETSYNTAX`) only if the direct lookup missed. If the selected leaf returns `NIL`, use the default character handler, **not** the shadowed syntax command or another window. Commands run under the context monitor. On a caught command-loop error, the loop re-updates; this does not promise rollback of changes made before error. Normal processing lowers the caret/selection first; update can wait while input remains queued. The table's second field requests scrolling/normalization; the probe retains the exact field, not merely the command name. Non-Undo/Redo input normally clears the undo-of-undo list. The command loop captures its table at setup; adding a command rebuilds the environment and Help descriptions, so don't assume a running process swaps its local table immediately.

A conforming L0 implementation MUST reproduce the `LIVE` maps below. They group codes only where the entry has the same command and arguments. A single code is one logical event, not a sequence of key presses. Wheel pseudocharacters are present even though lower-level handling can route wheel motion outside character input. See [WHEELSCROLL][wheel].

### Direct guest codes

```text
0 -> NULL placeholder (not a Help accelerator)
1,8 -> backspace
3 -> Done + Compile
12 -> verify structure, keyboard variant
23 -> backward word delete
24 -> Done
27 -> expand selection (physical Escape code is not a prefix in this table)
35 -> insert special character (#)
39 -> quote input
44 -> comma quote input
46 -> dot input
59 -> start comment
64 -> comma-at input (qualifies a comma quote when appropriate)
96 -> backquote input
127 -> delete selection
259 -> Done + Compile + Close
262 -> reverse find
268 -> verify structure, Meta variant
269,288 -> normalize/scroll to caret or selection
271 -> edit selected object's current definition
275 -> remove selected structures
280 -> Done + Close
283 -> comment out selection
291,307 -> function-quote selection
295 -> quote selection
296,313 -> parenthesize selection
297,304 -> parenthesize selection, alternate (right-side) variant
300 -> comma-quote selection
302 -> comma-dot-quote selection
303 -> extract one structure level
306,320 -> comma-at-quote selection
315 -> convert old comments
321,353 -> Abort
322,354 -> set print base
323 -> clipboard copy (normalization field NIL)
325,357 -> evaluate selection
326,358,515 -> find structure
328,360,513 -> show argument list
329,361 -> inspect selection
330,362 -> join selected structures
333,365 -> attach SEdit command menu
334,366,530 -> next gap
335,367 -> edit definition of selection
336,368 -> set package
338,370,520 -> redo
339,371,547 -> substitute
341,373,516 -> undo
344,376,532 -> expand selection
346,378 -> apply mutation function to selection
352 -> backquote selection
355 -> clipboard copy (normalization field is the non-NIL string M-c)
668,669,670,671 -> SEdit wheel handler, receives the individual direction code
```

`LIVE`/`SRC`: `Meta,Escape` (283) is how the live code encodes the source specification `Meta,^;`, not a claim that physical Control+semicolon maps to it. Similarly 12/268 can display as Page/Meta-FF, 296/313 as Meta-`(`/Meta-Nine, and 304/307 as Meta-Zero/Meta-Three. Preserve the installed integer keys, do not normalize case or punctuation by interpreting the Help labels. The live clipboard entries and wheel rows are accounted for by [CLIPBOARD][clipboard] and [WHEELSCROLL][wheel], not by the base table alone. The clipboard registration passes the string `M-c` in the `ADD-COMMAND` third slot (scroll flag); the observed Help popup in fact had no clipboard row. Do not reinterpret that string as an accelerator declaration.

### Readtable keys, symbol routes, escape and fallback

`LIVE` additional startup XCL numeric keys after direct lookup (only these 26 codes resolve through syntax there):

```text
2,4,5,6,7,9,10,11,13,14,15,16,17,18,19,20,21,22,26,32 -> token delimiter
34 -> string delimiter
40 -> insert or wrap with list
41 -> close list
58 -> package delimiter (insert special character)
92 -> input escape (arm next-input latch)
124 -> multiple escape delimiter
```

The syntax-key subset of the symbol table is `LEFTPAREN`, `RIGHTPAREN`, `LEFTBRACKET`, `RIGHTBRACKET`, `SEPRCHAR`, `STRINGDELIM`, `ESCAPE`, `MULTIPLE-ESCAPE`, and `PACKAGEDELIM`. Both bracket keys point at the square-bracket rejection handler; neither has a matching startup XCL charcode through syntax. The other 19 live symbol keys are `ABORT`, `ARGLIST`, `COMPILE`, `DONE`, `EDIT`, `EVAL`, `EXIT`, `EXPAND`, `EXTRACT`, `FIND`, `INSPECT`, `JOIN`, `PAREN`, `QUOTE`, `REDO`, `SET-PACKAGE`, `SET-PRINT-BASE`, `SUBSTITUTE`, `UNDO`. Their meanings match the direct leaves above; `COMPILE` means Done + Compile and `EXIT` means Done + Close. A bare symbol name in this list is not a printable keyboard command. Their package and exact argument descriptors can be checked against [table source][sc] and the live export.

`SRC`: The single escape transition is `code 92 (XCL) -> next logical char -> ordinary handler, without either lookup`; a queued menu/external command clears the latch instead. In ordinary input, `256..511` not handled by a command is reported as an unknown Meta command, not inserted; otherwise the handler treats input as lexical text at the current caret type, respecting possible pending-delete selection, escaping, and profile case rules. The escape path uses the **same** handler, so it does not imply even escaped Meta self-inserts. Input of `.` or quote punctuation can decline a structural command and insert text, depending on the point; `SEPRCHAR` closes an atom in atom mode but may insert into a string/escaped atom or preserve a pending structural gap. There is no separate generic numeric-argument or prefix-key table in the enumerated command loop: digits can be text, and Meta digits above are direct commands. Repeated delivered events each revisit routing, not a new argument parser. Exact physical repeat/coalescing and prompt rebindings remain `TODO-RUNTIME`.

## TEdit dispatch and lookup inventory

`SRC` ([TEDIT-COMMAND][tc], [readtable lookup][tk-get], [binding installation and enumeration][tk]): `LOOPFN`, when present, runs via an error guard before the type-in batch. A stream's optional `CHARFN` receives each input; `NIL` suppresses it, `T` preserves the original, and any other non-NIL result substitutes a code. Read the stream **command readtable**, not a global action list or its word-break table. Invoke a function entry only when the code has the `FN` syntax and its macro function is non-NIL. A form entry evaluates under the current stream, text object, and charcode; a callable receives stream, object, and selection. The wrapper returns handled after evaluation even when the command itself returns NIL, unlike SEdit's fallback. No active leaf means pass the code to TEdit insertion, which still checks selection, read-only/protection, paragraph characters and history. It is not permission to insert every code or send it to the XCL Exec. `RUN` (stock dispatch): The scratch hook receives `(stream, code)`; typing `A!?` with `! → NIL`, `? → #` and other codes preserved leaves `A#`; typing `~` with `~ → 8` invokes the real backward-delete binding and leaves `A`. The fixture does not replace the readtable or the command implementation. This distinguishes replacement before lookup from a filter that can replace only inserted text. An app can install/remove bindings and replace readtables, customize character filtering, or embed a text stream in a control surface. The profile does not claim compatibility for arbitrary user replacements.

`LIVE` entire leaf list for the pristine writable stream, grouping codes by reported semantic action:

```text
1,8 -> CHARDELETE.BACKWARD
15 -> GET.OBJECT
16 -> PAGENUMOBJ
21 -> WORDDELETE.FORWARD
23 -> WORDDELETE.BACKWARD
24 -> EXPAND (abbreviation, not SEdit Done)
127 -> CHARDELETE.FORWARD
258,354,578 -> BOLD.ON
259,577 -> QUAD
260 -> OVERLINE.ON
262 -> OVERLINE.OFF
263,317,581 -> STRIKEOUT.ON
264,299,613 -> STRIKEOUT.OFF
265,361,579 -> ITALIC.ON
266 -> LINE.DOWN
267,351,614 -> UNDERLINE.OFF
270,322,610 -> BOLD.OFF
271,329,611 -> ITALIC.OFF
278,589,621 -> DEFAULTS
283,584 -> SMALLER
285,616 -> LARGER
286,588 -> SUBSCRIPT
287,587 -> SUPERSCRIPT
290 -> WRAP.NEUTRAL.DOUBLEQUOTES
295 -> WRAP.REAL.DOUBLEQUOTES
296,313 -> WRAP.PARENS
300,316 -> ONECHAR.BACKWARD
301,582 -> UNDERLINE.ON
302,318 -> ONECHAR.FORWARD
305,306,307,308,309,310 -> FAMILYN (uses the passed code)
321,353 -> ALL
323,355 -> CLIPBOARD-COPY
324,356 -> MANPAGE
326 -> FIND.BACKWARD
327 -> FIND.BACKWARD-AGAIN
334,366,530 -> NEXT
335,367 -> OPEN.SEDIT
336,368 -> PRINT.MENU
338,370,520,552 -> REDO
339,371 -> SUBSTITUTE
341,346 -> UNDO.UNDO
342,374 -> CLIPBOARD-PASTE
344,376 -> CLIPBOARD-EXTRACT
347 -> NEST
349 -> UNNEST
350 -> LINE.UP
358,515,547 -> FIND.FORWARD
359 -> FIND.FORWARD-AGAIN
373,378,516,548 -> UNDO
513 -> SHOW.CHARLOOKS
580 -> UCASE
612 -> LCASE
668 -> WHEELSCROLL-UP
669 -> WHEELSCROLL-DOWN
670 -> WHEELSCROLL-LEFT
671 -> WHEELSCROLL-RIGHT
```

`SRC`/`LIVE`: These are effective bindings, not the action registry. For example, no key runs `OPENLINE`, document-start/end, or line-delete in this table just because the source has implementation functions. Action names are associated by comparing the installed implementation to the registry; the oracle separately reads the raw function/form for every code, including an unnamed installed implementation if one appears. `Meta,u` and `Meta,U` are not interchangeable: Undo vs Undo Undo. Numeric aliases `Meta,One` to `Meta,Six` select indexed font-family slots, not a repeat count. No generic TEdit keyboard prefix table or numeric argument parser is present in this body-loop witness. Legacy bindings deliberately suppressed in the [source binding lists][tk-map] include Meta-`^J` underline (the effective action is Line Down), Meta-`^` subscript (Line Up wins), and historical Meta-`c`/`x` formatting/expansion aliases (the installed codes operate the clipboard). One stroke from either scratch body can enter a new prompt or pane, not a sequence that retains the body map.

## Controlled replay of the installed lookup domain

`REPLAY`: The oracle enters the real SEdit command loop with a copied edit environment, logging direct/syntax sentinels or counting calls to an inert default handler. It supplies the decimal codes `0..65535` in place of `GETKEY` for that scratch context and suppresses its `UPDATE`. It preserves 84 direct hits and 26 syntax hits, with **65,426** default calls; the sparse trace records keys at each hit, not each default argument. No stock body command is run in the exhaustive sweep. In a separate six-input tail, a synthetic direct handler for `40` returns NIL; the native loop then calls the default with `40`, not the left-parenthesis syntax leaf. Arming the original, nonmutating `INPUT-ESCAPE` with `92` makes the following `40` take only the default. Arming again, then supplying an external list descriptor, runs the synthetic queued handler and clears the latch; the subsequent `40` resolves as `LEFTPAREN`. The fixture restores the substituted Lisp function definitions on exit.

`REPLAY`: The TEdit stream is assigned a [copy of its command readtable][atbl-copy]. Each active function entry is replaced and verified as a single log-only callback; the syntax classes and unbound codes remain. Calling the native `\\TEDIT.COMMAND.FUNCTION?` for every code gives **106 handled** with one callback returning NIL per leaf and **65,430 unhandled** with no callback. This tests the command classifier and its return, not the enclosing `CHARFN`/outer loop, text insertion, guest interrupt filtering or PC-to-guest delivery. The oracle restores the stream's table before teardown. Both replays MUST preserve the pinned sparse-route result, not just the counts.

## Pointer, menus, Help and subordinate contexts

The following routes are `SRC` except where individual `RUN` witnesses are listed below. Button words denote guest left/middle/right. Generic window-frame actions are inherited, not duplicated as editor-owned commands.

| Context | Initial gesture / qualifier | Dispatch and precedence |
| --- | --- | --- |
| SEdit inactive live window | Unmodified button, except right in title/border | Bring to top and acquire guest TTY only; no selection from that click. Right title/border instead gets generic window operations. |
| SEdit title | Active middle or Control-left | Native **Commands** popup, except an earlier focus/copy path wins. A selection enqueues the descriptor in the editor process. Popup rows are generated from nonempty Help entries, not an exhaustive key map. |
| SEdit title | Copy+left | Copy edited name to the active destination if the title gesture completes there. |
| SEdit body | Left/middle, repeated click and drag; right | Select/place point or grow through larger grammatical units; right extends. Point type, hit coordinates, timing and previous selection govern extent. `MOVE` key outranks `COPY`; otherwise Shift+Control is Move, Shift is Copy, Control is Delete, and the unmodified case is normal selection. Meta is not a selection modifier. Source releases/rechecks mode keys, and can scroll while tracking. |
| SEdit dead window | Right | Generic window commands; no native edit dispatch. |
| TEdit title | Left or middle; right | Left/middle invokes the pane's `TEDIT.TITLEMENUFN` unless disabled; right opens generic window operations. Shift/COPY with left instead tries to copy the attached file name or item identifier out of the pane. |
| TEdit active writable body | Left or middle; right | Native selection tracks smaller/larger units respectively; right extends. Text area, line/paragraph bar and embedded object hit tests affect the unit. Document controls, title, inactive, split and COPYONLY cases win before ordinary tracking. Under Control use Delete, or Move if Shift is also down; otherwise Shift or COPY is Copy, otherwise Meta is Copy Looks, otherwise Normal. Read-only excludes Move/Delete, not all copying. |
| TEdit secondary selection | Right with no secondary to extend | No new Move/Copy/Copy Looks selection from this extension. Leaving the pane may suspend normal tracking; a handler on entering can resume the secondary operation. |
| TEdit inactive window | Right; other click | Right can invoke the generic window menu in the body; another eligible click can reestablish editing if not select-only. The installed `RIGHTBUTTONFN` is not an unconditional popup in an active text body. |
| Either editor | Wheel or native scroll regions | Guest/native scroller can consume it before body dispatch. A wheel code in the table only establishes the editor's response if delivered; no universal button or repeat geometry is claimed. |

`SRC`: SEdit attached **SEdit Command Menu** (`Meta,m`/`M`, codes 365/333) has explicit direct routes: `EXIT`, `DONE`, `ABORT`, `UNDO`, `REDO`, `ARGLIST`, `PAREN`, `QUOTE`, `EXTRACT`, `EDIT`, `EVAL`, `EXPAND` via corresponding symbol descriptors; `PRINT-BASE`, `PACKAGE`, `FIND:`, `SUBSTITUTE:` use their linked fields and callback-specific arguments. The popup exposes Abort, Done variants, Undo/Redo, Find/Reverse Find/Remove/Substitute/Find Gap, Arglist, Convert Comment, Edit/Edit Fast, Eval/Expand/Extract/Inspect/Join/Mutate, Parenthesize/Quote, Set Print-Base/Package and Attach Menu. Labels like `C-X` describe keyboard equivalents and do not show another accelerator parser. `Meta,h/H` invokes selected-function argument help, not the title popup. SEdit prompts can inherit TTYIN; print-base accepts 2 through 36, package lookup can fail, and the corresponding operations close the open lexical node before prompting. These are context changes, not another root-level keymap. See the [Exec input specification](exec-input-reimplementation-specification.md) for the underlying startup TTYIN contract; the Exec context does not itself prove a prompt's effective bindings.

`SRC`/`RUN`: TEdit's title popup has this top-level native tree ([default menu and dispatch][tm]):

```text
Put -> default Put, or Put Formatted Document / Plain-Text subitems
Get -> default Get, or Get Formatted Document / Unformatted Get subitems
Include -> prompt to insert a file at point
Find -> search; Substitute -> search-and-replace
Buttons -> action-button window
Split Window / Unsplit Window -> change the active pane arrangement
Quit -> finish guard, not an implicit Put
Expanded Menu -> Expanded Menu / Character Looks / Paragraph Formatting / Page Layout
```

### Installed menu descriptors

`LIVE`: The companion oracle (`--menus`) is a positional tree inventory of the stock controls under these constructors. It intercepts SEdit's temporary native menu call to read the actual Help object without dispatching a selection; it reads the real FreeMenu item records used for attachment, the TEdit title menu and its recursive subitems, the actual menu of the on-screen Buttons window, and image objects in constructed TEdit text-menu streams, including each `SUBOBJECTS` choice. Parent/child paths, order, identifiers, labels where stored as text, field types, initial state and available callback identifiers are retained. The inventory itself does not execute a leaf. Functions with no inspectable symbol and bitmap/other objects are deliberately opaque; the pinned digest compares this projection, not hidden callback bodies or pixels. A runtime-provided submenu callback is refused rather than executed by the oracle.

| Installed context | Rows in projection | Binding tree / interpretation |
| --- | ---: | --- |
| SEdit Help / attached FreeMenu | 33 / 20 | Help root plus 32 entries including blank separators. Attached 12 direct command items, 4 prompts/field-launch commands and their 4 fields, as named above. |
| TEdit title | 20 | Pane route and selected callback metadata plus 10 root items and 8 subitems in the tree above; no pane-specific title-menu override on this fixture. |
| TEdit Buttons | 12 | Menu callback plus 11 ordered operand pairs. Bitmap labels are not decoded by the dump. The captured window and paired leaf codes identify the buttons below. |
| TEdit Expanded Menu | 33 | Quit; Page Layout/Char Looks/Para Looks; Select All; Get/Put/Include plus filename fields; Unformatted; Find/Substitute with pattern/replacement; Confirm and Use New Looks; Hardcopy and server/copies/duplex/message controls. Fields may own more than one image object. |
| TEdit Character Looks / Paragraph Formatting / Page Layout | 31 / 31 / 124 | Includes embedded fields and alternatives of native multi-choice controls. Character includes device, family, offset and character styles; paragraph includes justification, leading, spacing, tabs and margins; page includes paper, folio, geometry, columns, headings/footings. This is the descriptor inventory, not a record of their post-selection state transitions. |

`LIVE`/`SRC` ([TEdit Buttons][tk-buttons]): the displayed order and operand pairs are **Bold** `578/610`, **Italic** `579/611`, **Case** `580/612`, **Strikeout** `581/613`, **Underline** `582/614`, **Super/Sub** `587/588`, **Larger/Smaller** `616/584`, **Justify** `577/577`, **Defaults** `589/589`, **Show** `513/513`, **Redo** `370/370`. The callback takes the first without Shift and second with Shift, checks that the current TTY is a TEdit editor, then calls its function dispatcher directly. A source comment says it injects characters, but the inspected body calls the dispatcher instead; do not route this through the text body `CHARFN` or fallback insertion. These are menu gestures, not additional keyboard accelerators.

`RUN`/`REPLAY`: In the controlled Xvfb menu fixture, plain left reached the active scratch stream with `578`; Shift-left reached it with `610`. The stock selection callback samples live Shift state when it runs, not a modifier snapshot taken at button-down. With immediate Shift release after mouse-up, a successfully dispatched stroke can still produce `578`. The current probe neutralizes only those two command effects and requires one actual `610` with a fixed 0.25-second post-mouse-up Shift hold. This changes harness timing, not guest dispatch; the journal alone never proves the guest sampled Shift.

`RUN` (stock Buttons): On `Sparrow`, selecting characters 1–3 and clicking the same Button changes only those characters from `MEDIUM` to `BOLD`. Shift-left restores all seven weights to `MEDIUM`, and plain left restores the mixed run. The frozen action journal has one Shift stroke and no alternate Bold Off input before the guest weight trace. A historical trial without a post-release hold used a keyboard fallback, which does not certify the Shift-button branch. The current stock probe uses exactly one delayed-release Shift stroke and no keyboard fallback. Other modifier combinations and Buttons with a non-TEdit TTY remain source-only.

`SRC`: The top-level menu callback allows pane-specific replacement, refuses while the document is busy and catches errors. `Meta,d/D` enters manpage lookup, not the generic Help interrupt; the editor disarms selected interrupts while editing and rearms on exit.

### Prompt input belongs to a separate process

`SRC` ([TEdit prompt wrapper][tw-prompt], [TTYIN adapter][tty-prompt]): `TEDIT.GETINPUT` assigns TTY to a `TTYINPROMPTFORWORD` process while temporarily suppressing the body caret and making the body `COPYONLY` and `READONLY QUIET`. It requests `EOL`, `LF`, Tab, Escape and `^X` unless the caller supplies a list. The adapter can reduce this list to a TTYIN mode instead of treating every requested key as a terminator. Do not turn the wrapper's requested list into a prompt keymap.

`RUN`: With startup `TTYIN.USE.EXACT.CHARS=NIL`, the default prompt **retains Tab and Escape** as codes 9 and 27 respectively until Return. `Ctrl+X` returns the typed value immediately; it is **not** cancellation in this prompt. With an explicitly requested semicolon terminator, semicolon was retained (code 59) until Return. In all four cases the probe logged the new prompt owning TTY while its body was `COPYONLY`/`QUIET`, then the document owning TTY with both flags restored; scratch text and dirty state remained unchanged. These results cover `TEDIT.GETINPUT` itself, not every caller's policy. `RUN` (stock root Put): The prompt owns TTY with the document `COPYONLY`/`QUIET`; blank Return aborts the unbacked document's Put without an After hook, persistent target, or dirty-bit change. Reopening the same prompt, typing a private filename and pressing Control-X accepts it and takes the real write path. Both outcomes restore ordinary document ownership and flags. `TODO-RUNTIME-PROMPT` retains LF, exact-char mode, other callers (including search), and SEdit prompt trees. A body `Ctrl+X` still means abbreviation expansion in TEdit or Done in SEdit, not TTYIN acceptance.

## Failure, abort and commit semantics

The [editor workflow dossier](editor-workflows.md) exercises the positive paths independently: `Ctrl+X` installs a changed live function without a source-file write, and a titled TEdit **Put** followed by **Get** in a new window preserves the test document. Those observations do not establish the aborted/failed paths below.

- **SEdit (`SRC`, [completion][sb-complete]):** Close the open lexical node before asking for Abort confirmation. A non-confirmation returns without draining undo or invoking completion, but the lexical close may already have published a change to the editing model. A confirmed Abort undoes accumulated changes before calling completion. Other completion modes capture the changed marker and clear local history/dirty bookkeeping **before** invoking the completion hook with the current root and change marker. Compilation is attempted afterward if requested; compilation failure stops the close/shrink/Done tail, not a transactional rollback of a completed hook. Done leaves the window open and gives up the TTY; close/abort disintegrate the context and end its process; shrink ends the process after shrinking. Binding names do not guarantee a filesystem save. Editing an expression, installing a live function, and writing a source file are distinct boundaries.
- **SEdit Done & Compile (`RUN`):** Physical Control-C commits an edit of an interpreted scratch function whose value at `8` changes from `25` to `66`. A scratch callback delegates to the stock `FNS` completion; the value is already `66`, with dirty and undo cleared, before the compile hook starts. On the first attempt the hook calls the installed compiler with a malformed scratch lambda list `(17)` instead of the edited body. The stock compiler's argument check enters the guest debugger; `^` and Return abort that break, not the live definition. The command leaves the window open and SEdit owning the TTY, with the uncompiled definition still returning `66`. A second Control-C passes the real edited body to the installed compiler, leaves the window open, hands off the TTY, and the callable still returns `66` but now satisfies `COMPILED-FUNCTION-P`. The compiler-input injection bounds the test: the editor did not accept a malformed edit into the live function, and no source file was written.
- **SEdit dirty Abort (`RUN`):** The issue of `41` with `17` initially selected made the live scratch expression `(17 41 23)`. The hook observed an undoable dirty root before `MOUSECONFIRM`. Right release returned NIL to the editor, left the same dirty root and history in place, and invoked no completion callback. Left release on the next Abort returned true; the completion callback then received `(:ABORT (17 23) NIL NIL)` (reason, restored root, has-undo, changed flag). The SEdit window closed. This distinguishes lexical closure before the prompt from undo and completion after confirmation.
- **TEdit ordinary typing and Quit (`SRC`, [TEDIT][t]):** A text change and an updated dirty flag do not write a file. Quit checks the active-operation gate and quit hooks; an explicit `DON'T` veto leaves editing active. Dirty non-menu text requires left confirmation or dispatch returns `DON'T`. A successful finish sets the finished flag; do not equate it to a save. Source also has a `Quit!` path that clears dirty before finish, but it is not a leaf on the startup title popup. Right/frame-close and explicit Quit must not bypass the guard merely because the pane is no longer selected.
- **TEdit dirty finish (`RUN`):** The fixture invokes the native guard underneath Quit directly. Right returned `DON'T` with the window open, body intact and still dirty, and TTY still owned by TEdit. Left returned true and the window closed; the retained scratch stream still reported dirty. The guard performed no Put. This is not evidence that Quit saves or clears the dirty bit in all callers or that a closed stream can resume editing.
- **TEdit Put (`SRC`, [TEDIT-FILE][tf]):** Read-only, a before-save callback veto, an unconfirmed empty save, and no valid output filename can abort before opening a named output. The ordinary Put path marks the operation active, opens a new output with the selected format, writes text and optionally format data, closes/handles the stream and its backing state, then calls finished forms and `PUTFN` After. On a reset the wrapper has cleanup for output it opened; this is not a general atomic rename or rollback guarantee, particularly with caller-supplied streams or hooks. Plain-Text explicitly discards format data in the output. Default/formatted requests are still subject to stream type and format/caller options. A failing After callback can be later than a write. The save path can change backing and dirty state before executing After; cleanup of a file on error is not rollback of the stream's backing state.
- **TEdit rich Put and Put faults (`RUN`):** Root Put saves `Sparrow` with weights `BOLD BOLD BOLD MEDIUM MEDIUM MEDIUM MEDIUM`. A separate text stream opened from that file in the same guest reads the same text and weights. This observes a formatted run, not just a formatted-file trailer. On the now-backed stream, append `!` and call the same stock `TEDIT.PUT` directly with named scratch destinations. A Before `DON'T` returns NIL without writing or running After. A regular scratch file used as the parent of an output pathname makes the real output open raise an error; After does not run, and the dirty text and prior backing remain. A nonexistent directory by itself is not the fault fixture: the guest device can create that directory. Finally, the After callback reads the new backing name, sees an existing target and a **clean document while Put is still active**, then signals an error. After the caller catches it, the document still reads `Sparrow!`, is clean and inactive, and still reports the late filename. An explicit Put to a new private filename succeeds. The late target is absent from the final private directory after host stop, consistent with the native reset cleanup; the probe does not sample the instant of deletion. An implementation MUST distinguish this path from a rollback that restores the dirty bit or the earlier backing. The error was injected at the supported callback; serialization and native reset/cleanup were not replaced. No claim is made about already-existing output, supplied destination streams or other resets.

## Conformance tests and unknowns

| ID | Setup and action | Distinguishing condition |
| --- | --- | --- |
| `EDITOR-L0-LIVE` | Use the tracked oracle on the precise Full release; open both scratch editors, enumerate the SEdit environment and XCL syntax fallback and every TEdit readtable code. | Require SEdit 84 numeric + 28 symbolic hash entries and 26 additional numeric syntax mappings, and TEdit 106 raw leaves with 106 named code entries. Compare canonical digest of every row, not counts alone. No command executes during enumeration. |
| `EDITOR-L1-FOCUS` | In the two scratch windows, target the TEdit body with left down/up, type `alpha`, press BackSpace; focus SEdit, use middle title click and then guest Meta-m. | TEdit shows `alph` and the dirty indicator. SEdit popup and attached menu are separate UI contexts; initial focus capture can take a click without selection. |
| `EDITOR-L1-REPLAY` | Replace only the dispatch leaves and selected SEdit input/redraw helpers in disposable editors; exercise all 65,536 guest codes in each with the six-input SEdit shadow/escape/external tail. | Match replay digest, exact sentinel routes and default counts, TEdit handled despite a NIL leaf, and special-case control rows. |
| `EDITOR-L1-PROMPT` | In a dirty TEdit scratch document, ask as a separate process, send Tab/Escape/Control-X and a caller-requested semicolon, then issue two dirty finish confirmations. | Retained literal codes vs acceptance distinctions above, ownership and body flag restoration, right refusal and left close without save. |
| `EDITOR-L1-ABORT` | Dirty the SEdit expression, Meta-a right release, Meta-a left release, log around native confirmation and at completion. | First result retains dirty root/undo with no completion; second results in `:ABORT` with restored root and reset history. |
| `EDITOR-L1-MENUS` | Enumerate both native popup paths and each real FreeMenu/action/image control tree. Focus the scratch document and activate the Bold button plain and with Shift, with inert command effects. | Match the exact positional tree digest and counts and reject orphan child paths. Require plain `578` and `610` from exactly one physical Shift-left stroke on the selected stream, holding the button for 0.20 seconds and Shift for another 0.25 seconds after mouse-up. Fail on missing or unexpected results; do not retry or substitute a keyboard binding. |
| `EDITOR-L1-STOCK-SEDIT` | Type `41` with the scratch function's `17` selected; Control-C, abort the real compiler debugger with `^`, then Control-C again. | Compare the edited form, hook/compile order, dirty/undo flags, TTY ownership and callable value/compiled status before failure, after unwind, and after successful retry. |
| `EDITOR-L1-STOCK-TEDIT` | Type filtered inputs; select three characters and use plain/shifted Bold; cancel root Put with blank Return, then deliver a private filename using Control-X and reopen the result; veto, obstruct, fail After and retry on private destinations. | Compare real insertion/delete, per-character weights, prompt/TTY state, return/error outcomes, Before/After ordering, backing and dirty state, absent failure outputs and readable native formatted file. Use the same one-shot delayed-release Shift stroke as `EDITOR-L1-MENUS`; never use the keyboard to substitute for the stock gesture effect. |
| `TODO-RUNTIME-DISPATCH` (remaining) | Compare stock SEdit unbound/escape and syntax effects across structure, atom and string; test TEdit `LOOPFN`, interrupt, pointer hold and X11 repeat separately. | Distinguish event delivery from handler choice and mutation. The exact map and neutralized replay do not close stock effects across arbitrary contexts. |
| `TODO-RUNTIME-MENU` (remaining) | Exercise nested popup/linked fields, remaining Button effects, copy/move chords, split/read-only panes and embedded objects. | Require a discriminating real effect per claim; submenu/control records alone are insufficient. |
| `TODO-RUNTIME-PROMPT` (remaining) | Send LF and a mouse/cancel gesture in TEdit search and SEdit find/substitute/package/base prompts; toggle exact-char mode on a fresh session. | Establish termination and each caller's return policy; separate startup from `TTYIN.USE.EXACT.CHARS`. |
| `TODO-RUNTIME-COMMIT` (remaining) | Fail during serialization after opening but before rebinding, fail on caller-supplied streams or when replacing an existing file, and exercise the SEdit compile-and-close variant. | Distinguish failure staging and ownership; neither the blocked-open nor After error proves intermediate writer rollback. |

### Preserved-system comparison and provenance

From the repository root, with the tools listed in [runtime setup](runtime.md) on `PATH`, run:

```sh
python3 scripts/medley-editor-bindings.py med-editor-binding-witness
python3 scripts/medley-editor-bindings.py --prompts med-editor-prompt-witness
python3 scripts/medley-editor-bindings.py --abort med-editor-abort-witness
python3 scripts/medley-editor-bindings.py --replay med-editor-replay-witness
python3 scripts/medley-editor-bindings.py --menus med-editor-menu-witness
python3 scripts/medley-editor-bindings.py --stock-sedit med-editor-stock-sedit-witness
python3 scripts/medley-editor-bindings.py --stock-tedit med-editor-stock-tedit-witness
MEDLEY_EDITOR_BINDINGS_LIVE=1 python3 -m unittest discover -s tests -p test_medley_editor_bindings.py
```

The [oracle](../../scripts/medley-editor-bindings.py) uses only `medley-computer-use.py` for keyboard and capture. It writes a single, independently authored Lisp form to the session's guest directory. At the fresh XCL prompt it types `(with-open-file (s "{UNIX}/state/museum-editor-bindings.lisp") (eval (read s)))`, then Return. The form loads only the packaged `SEDIT-DECLS.LCOM` (record access metadata and shared declarations, not replacement editor commands); opens the scratch expression `(museum-scratch "text" (17 23))` and a writable blank TEdit; reads the actual environment and stream tables; outputs guest rows. The lookup fixture does not instrument the event loop; only `--replay` does so, in a separate generation with new state. Native `LOAD` on earlier drafts produced an EOF/STOP loader break **after** the export; the single-form read avoids that and independently reproduced the same digest. The [test](../../tests/test_medley_editor_bindings.py) rejects duplicate/out-of-range rows, shadowed syntax in the effective table, missing completion markers, and counts inconsistent with the guest. Only comparing the canonical digest to the pinned witness detects a missing row with otherwise valid metadata or an altered handler at unchanged counts. To inspect an existing local TSV without starting a guest, run `python3 scripts/medley-editor-bindings.py --dump TSV`; this emits counts and both raw and canonical digests. The stock lookup test does not inject inputs or compare the effect of executing a real editor command. `--replay-dump TSV` and `--menu-dump TSV` validate corresponding offline projections. Complete equality in each case requires comparing the digest, not only passing structural validation.

`LIVE`/`RUN` final enumeration: session `med-editor-bindings-t13f-single`, generation `000001-9ac6517959ef`, X window `Medley` (`2097153`, at `(0,0)`, 1222×822). Probe form: 2,667 bytes, SHA-256 `ca3d5f32b7185b7e9c1802b533bb52b8d2e8b1154154a02769b9a27964a84936`; raw TSV: 16,930 bytes, SHA-256 `ff4ed01b25d66e5be3bd02a23ea0e209b611891bbac8c67d47930f61bbfc4c72`; sorted-body UTF-8 TSV digest `f40a1293adcc61a031effaa1d00915f4e1aa1e524a8f3470cfd04a77cabd69a4`. `0001-startup-scratch-contexts.png`, 1222×822, PNG SHA-256 `2511bf2476c7835c0d301c873e682b0bbcbef006ea7b25baa5605853d1b81946`, RGB8 pixel SHA-256 `9185ffaacbe90a3942afe0398e0aad7b324a4fd1deb1bf1305665a36d65f3716`. The screenshot only shows the window context; the table export supplies lookup evidence.

`RUN` gesture trial `med-editor-gestures-t13f-final`, generation `000001-e30a36c8e023`, same window geometry: the 2,729-byte native LOAD variant (SHA-256 `c6700481a27c0b9b3c9e858633bf18f42b45d856405efb5b1666b6addb33bfeb`) left an unrelated Exec break after the scratch editors were initialized. The gesture outcomes below are limited to these active editor panes. Coordinates are the harness's X-view pixels. After opening the two editors: left down/up at `(608,465)`, type `alpha`, BackSpace; middle down `(800,445)` for TEdit title menu, release outside at `(1120,460)`; middle down/up `(800,128)` to acquire SEdit focus, middle down again to show Commands; release outside at `(1110,360)`, then `Scroll_Lock+m` to attach the menu. No save/compile commands were selected.

| Capture | Observed result | SHA-256 (PNG / decoded RGB8) |
| --- | --- | --- |
| `0002-tedit-backspace.png` | `alph` and dirty title marker | `1a18e52b22b65b7a683432d622bd925fa1389f018bccfb47e37f7b2f43f544cb` / `bf61b325ba95c9a4d8ef2b4256a8e69ce7ab78765b0365a33c993a30891b3219` |
| `0003-tedit-menu.png` | Native title menu | `7370ce6d715cdf46ab00ceb9e4a03d844a2afca9926a538dee59a0dd613bde6e` / `7347b47f3ae32da07be68829b4f646b90140095df06d699a76ae0a9e2755bd3b` |
| `0004-sedit-help.png` | Commands popup | `56bdf940e3504e0b691fecb9ec0e5004d6ac31d8a90f7646a8415c69c51dca17` / `9e91aedb917513daa86a48cc82765942aec723d61e6ac665d67e3b087e436a22` |
| `0005-sedit-attach.png` | Persistent SEdit Command Menu with fields above editor | `e0b16cd37d289650fa5afbc956ad0981b5f3069bd77868d281b0ac158c6d3a55` / `fdbfefe249977bdc23b9a68afd68ef787475e444c69955d5c5e622f0d3826e45` |

Both generations used a cookie-authenticated, private Xvfb (`1280×960×24`, no TCP or MIT-SHM, XTEST enabled) in the [Medley harness](runtime.md), with Maiko under Bubblewrap (read-only release and writable private state, no external network). Tools: Xvfb 21.1.24, Bubblewrap 0.12.0, Python 3.14.8, xdotool 4.20260303.1, xdpyinfo 1.4.0 and ImageMagick 7.1.2-35. Harness SHA-256 `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`, launcher `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`. Both used harness stop: wrapper `SIGTERM`/−15, Xvfb exit 0, no kill escalation, `forced_stop=true`, `state_may_be_incomplete=true`; no direct guest exit or save verified, private sysout absent, original `full.sysout` unchanged. Captures and raw TSV remain ignored and are not published; menu frames include unrelated debugger/session state and have not been selected or reviewed for publication.

### Prompt, abort, replay and menu witness generations

All four follow-up generations used a fresh session, the final gesture-capable harness SHA-256 `6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a`, the same pinned release/launcher and native 1222×822 `Medley` view. All started the probe using the balanced Exec form above, without an extra Return. Replay had no other XTEST inputs. The menu mode focused the TEdit body with left down/up at `(608,465)`, then used plain left down/up and `Shift_L`+left at the Bold button `(230,772)`. The prompt mode typed `tabbed` then Tab/Return; `alpha` then Escape/Return; `beta` then Control-X; `saw;` then Return; right and then left down/up at `(800,465)`. The SEdit mode typed `41` in the initialized expression, used `Scroll_Lock+a` (guest Meta-a), then right down/up at `(820,210)`, repeated the key, and left down/up there. Prompt and abort witnesses use in-guest rows to establish ownership, values and state; a screenshot does not establish those facts.

| Fixture | Session / generation | Probe form SHA-256 | Result identity |
| --- | --- | --- | --- |
| TEdit prompt/finish | `med-prompts-t13f-b2` / `000001-034ce25b1135` | `dd2d9939b75086b6a466d7d6746f63f644710ddc4eace24c2c3dc116bae12f26` (2,332 bytes) | Thirteen small S-expression traces compared by the live test; action journal `723dd268675584a609180ac9c4d6fbd4c4ba988392ccd2f1f9186afb58169585`. |
| SEdit Abort | `med-abort-t13f-c4` / `000001-bd55279637e3` | `67387cb40d62ffd1ad159c2a0406555260d2c64b1f6fc68837dae456d63df8ea` (2,268 bytes) | Four before/after confirmation rows plus one completion row; action journal `4ff8a8d0635066387b998001ed75885c6dfad060ef3792a726f67f302edaf8c7`. |
| Controlled replay | `med-replay-t13f-b2` / `000001-ccf8b9d6495a` | `bf31839b95378f7ae4b3a0082cb852b1ae19f1abdd184e282db2bc7f2e5e31a7` (5,415 bytes) | Ordered replay TSV SHA-256 `5f6782ce49ed8016e4e6b5c502887e272e4f1d7eb02c82b34af9367ae61a43fa`. |
| Menu tree projection / Bold dispatch | `med-menu-t13f-c4` / `000001-5f17aec3ac7c` | `b38a400e28fc10c0e4729c6c17638b393d01cc647d7170c9a9ff93749e0abb7d` (5,297 bytes) | Ordered menu TSV SHA-256 `87dc66209707f93bff6d1fe61688cbca3dcc3c7ee8c48dd35d916ebab958e724`; journal `1bf62260530c1f52f82443fbc53b7cbc546e4d8c8daf778a6bdd3b188eb17122`; two in-guest code records `578`, `610`. |

| Private capture | What it shows | SHA-256 (PNG / decoded RGB8) |
| --- | --- | --- |
| `0001-escape-still-in-prompt.png` | TEdit prompt remains displayed after Escape | `2249393e4ef13db891c834bf7264d6b59a8a1138ae7698eb7ccf6f45039afe46` / `82458c5e650fcd5f835d6da189fa6e4f8a93ab3ed539d2b154b0f40ef0093788` |
| `0002-dirty-finish-confirmation.png` | TEdit displays dirty confirmation | `b02a1d5cc995f04ed8f10260f6525aac2aeb99565c1456a63fca4b451c946d41` / `8b038d930b411fa136563bed7a4afbe84a2c8b7d746bb3da255eec687befe9b9` |
| `0002-sedit-after-right.png` | Declining dirty Abort leaves the changed window visible | `7c25ddb11095adb98b462258ac63f955521f22b0bba38ff4958266476de945cd` / `684c9806fe7131000861d0b5f4a0bb137d8cbe3ca597be9d4367228f1e3b0ca0` |
| `0004-sedit-after-left.png` | The SEdit window closed after confirmation | `18e8377f7a6e0476abbec593272cf563717b63beb59c447737c97abf44c17e02` / `8ee69af66589ce3f685b0715ebc9c0fe05f310cfbc9422c460d4ac0f127674a8` |
| `0001-editor-menu-inventory.png` | Button window with its 11 labels; other built menu streams need not be drawn | `eef6876835d3e1cdf1fc1afac81d2a51ee9cc13f2ccf71a395d0a6042a5b380d` / `e31a754821059420f7281348831e6bfa18cae6b8c0aba25ce198be1e8a9f40b8` |

All four ended with bounded host stop (launcher −15, Xvfb 0, no escalated kill, `forced_stop=true`, `state_may_be_incomplete=true`); no guest save, direct guest exit or private sysout was observed. Base hash after stop still matches the pinned release. Test reports check no live process and no private sysout. Intermediate experiments, raw journals and frames are not publication assets.

### Historical Shift sampling without a post-release hold

The original Menu/Buttons witness above is a distinct fixture. In serial QA
session `editor-test-e5d7eb20da0b` / `000001-f2aaa3c3e2ce`, its one Shift-left
stroke was dispatched (journal intent/outcome 11/12), but the two recorded
codes were `578, 578`. The menu digest was unchanged. This is consistent with
sampling Shift after its release, not evidence that the `610` leaf was absent.

The recorder introduced for bounded retries, retained by the current `--menus`, restores the original dispatcher after
observing `610` following the baseline click, not unconditionally after the
second sample. It does not change the stock Buttons selection callback. The
historical host probe allowed up to eight attempts, retrying only a sampled
`578`. This eventually worked in the run below, but all eight Shift strokes in
serial QA run `editor-test-55832ff5d736` / `000001-fcea3557e94e` recorded `578`
again after the plain `578`, and correctly failed the test. That failed run's
`actions.jsonl` SHA-256 was `7db010ecd689b49c0aa699903c5ba79396d11d63edb70ce0b530e2e6fea0bf37`;
its final `run.json` SHA-256 was `449580074ae1720c5525ee035853ec58ff491759603f6f22c3d8f3ae630ddc91`.
The pinned base sysout remained unchanged. Neither retry count nor host dispatch
success can substitute for the guest observing `610`.

Successful bounded-retry sample (historical): `editor-t14z-menu-retry-1797142310-1` /
`000001-71f1f256bd76`, museum checkout `49082d9`, same verified Full artifacts,
isolation, toolchain and 1222×822 `Medley` window (`2097153`, at `(0,0)`) as above.
Harness and launcher unchanged. After the balanced Exec loader (intent 1) and
left focus at `(608,465)` (intents 3/5), plain left down/up at `(230,772)`
(intents 7/9) recorded `578`. Five physical `Shift_L`+left strokes there
(intents 11, 13, 15, 17 and 19, each with a dispatch outcome; holds 0.20,
0.23, 0.31, 0.27 and 0.37 seconds) recorded `578, 578, 578, 578, 610`.
No keyboard fallback ran. The captured inventory precedes those strokes; the
per-click in-guest records are the routing witness.

- Amended guest form: 5,316 bytes, SHA-256
  `01f8acd1a4fc334ec3f06ff1d939cba4442345aea616ba77db78ee6d2e833bf0`.
  Raw and canonical menu TSV SHA-256 both remain
  `87dc66209707f93bff6d1fe61688cbca3dcc3c7ee8c48dd35d916ebab958e724`.
- `actions.jsonl` SHA-256 `675205f28a964f42dc35ce7481a28a91bc9c9e5ae66b75a230cb6e6a9a77fa66`;
  final `run.json` SHA-256 `c47d7a3f5cc06bff6f34aa49c1f6c85286f743880b14b7dc0d83cd574035cd36`.
- Private `0001-editor-menu-inventory.png`, PNG SHA-256
  `d8efca8329b0a71ab60b9d0257b6bfb6a9df07b11caf2b9d0cd5399b50e88e2f`, decoded
  RGB8 SHA-256 `c0ebe35539280d3776e082fb7eb701c50579b21ff870f3f1e2779dbeea8f5686`.
  No publication or modifier-state claim from the image.
- Host stop ended the wrapper (−15) and Xvfb (0) without escalation. No live
  tracked process or private sysout remained; both `forced_stop` and
  `state_may_be_incomplete` were true. The base sysout hash was unchanged.

### One-shot Shift routing and formatting with delayed key release

The current harness SHA-256 is
`b9b04201c9119221b3dba050ac6e46c6277423ba9fa356fd1ca08bd4ed9bf273`. It adds
opt-in `--post-release-hold`; previous zero-delay callers retain their old
plan shape. Both editor probes use `--hold 0.20 --post-release-hold 0.25` once,
at `(230,772)`. The intent records `keydown Shift_L`, left-down and 0.20-second
hold, `mouseup 1`, host `sleep 0.25`, then `keyup Shift_L`. The linked outcome
records both releases dispatched; it does not independently time the guest
callback. The controlled case requires `578` from the preceding plain click and
`610` from that single Shift-left. The stock case requires the selected prefix's
weights to change from `MEDIUM` to `BOLD`, back to `MEDIUM` on Shift-left, and
back to `BOLD` on the final plain click, without changing characters 4–7. No
retry or keyboard fallback is used in either case.

Two serial QA passes each passed all 12 editor tests, including both Shift
fixtures. They used museum checkout `68a638f`, the same launcher and Full
artifacts, schema-2 verified launch plans, private Xvfb and Bubblewrap described
above, and `Medley` window `2097153`, 1222×822 at `(0,0)`. The menu recorder
form is unchanged from the historical retry witness (`01f8acd1…83bf0`); the
stock TEdit form is unchanged from the historical stock witness (`a49c2cb9…1889a`).
Every controlled run retained the exact menu TSV digest and all descriptor
counts. Every stock run also read back `Sparrow` and the mixed weights from the
native saved document. Each run stopped through the host harness (wrapper −15,
Xvfb 0, no escalation or live process, no private sysout, unchanged base,
`forced_stop=true`, `state_may_be_incomplete=true`).

| QA pass / fixture | Session / generation and Shift intent | SHA-256 (`actions.jsonl` / final `run.json`) |
| --- | --- | --- |
| 1 / controlled menu | `editor-test-7d447cd6d235` / `000001-301c730f9ed4`, 11 | `231b5ec71b48a3a7269bdf2ff391e22f800ad7312066c9a7c06f7432603143c9` / `98db69a4242cfcd6d6d19243a05d833ec406c4143720722ee840e6a0f614db3b` |
| 1 / stock formatting | `editor-test-4acbedc0eb1c` / `000001-dee5a536cf38`, 15 | `ade2ccf8371e0be62a0e9e7d9a8a37d4f811c1c6ef657649bb21362686096f3b` / `1a46c095285df4c59b4f2ee23e5b1c1817d31e41b29dcdf803c667916de69722` |
| 2 / controlled menu | `editor-test-63e0db930e56` / `000001-8235d94c835a`, 11 | `2b06b47160713ad8ce0641dc2d55eca390941ca95958214c63dbd22033074180` / `01bb8b78896a1fefcb07e2797c4c8214a20e1cb292976e3f8b95624df8e528ba` |
| 2 / stock formatting | `editor-test-77a45fb86870` / `000001-369eceb6448a`, 15 | `ec1f87c718e7eccfb3e933ea9aca43a0aeeff7ba63f67f0b8266a6a31a30052f` / `7c59bcbba5c01095c1336f3fbcecffdb2990171da0837eef86480b025d2d4f99` |

Representative private QA pass 1 frames (1222×822) are
`0001-editor-menu-inventory.png` (PNG SHA-256
`90d90b4d9a6f40640248f63efa031d31aed2a460b0709b95e9b97cb548c65394`, RGB8
`0c1b9e59e6b5ec8c9ad8ed5b2b5b33104586a7f6e890df0a266671d985d49c60`) and
`0001-bold-selected-run.png` (PNG SHA-256
`42e2541bf7f33e61e7183a2ee5a3ffd501dcb7b18245bbb1d7fe44dc9a48f7d8`, RGB8
`0bbd88cd78a8d95badcccbe93bd8d9401c88cad08732abf769e146fd551bc803`). Both
frames precede the Shift stroke; they show the context, not the guest's sampled
code or post-Shift weights. The journals and guest records are the routing and
mutation evidence. This fixed delay is the tested harness procedure, not a
universal timing requirement on TEdit or a guarantee for other device backends.

### Stock-handler witness generations

Both historical generations used the unmodified gesture-capable harness from
[`e3129fa`][stock-harness] (SHA-256
`6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a`), with the
same launcher SHA-256 and pinned Full artifacts above and below. The museum checkout
advanced externally from `d88a9dc` at initial inspection to `99fecf8` at both
final captures and `496777e` at the post-run check; the harness and launcher
bytes and Medley source revision did not change. Both runs report
`verified-launch-plan`, were isolated as above (read-only release, private writable
state, no external network), and targeted `Medley` `2097153` at `(0,0)`, 1222×822.
Tool versions are the same as the earlier witnesses above; the tool identities
and live Xvfb checks are in `run.json`. Both runs ended via host stop: wrapper
−15, Xvfb 0, no kill escalation, no surviving tracked process or private sysout,
`forced_stop=true`, `state_may_be_incomplete=true`, and unchanged base sysout.
Direct guest exit and guest persistence were not verified.

- **`EDITOR-L1-STOCK-SEDIT`:** `editor-t14z-final-sedit-1797140822` /
  `000001-933e7894c0f4`. After the balanced Exec loader form (intent 1), type
  `41`, press Control-C, collect completion and compiler-entry traces, capture
  the debugger, left-down/up at `(200,154)`, type `^`, press Return, then press
  Control-C again (intents 3–15, with linked outcomes). The compiler probe form
  was 3,045 bytes, SHA-256 `d5e93a483ac5e81ca029c2ebbefc5dd0fd6860776b53c183ce6f68a2542a1b69`;
  sorted-key JSON record SHA-256 `2e1a9d1b8e5d105176de19bf75c7ce7313f5a01e150020a5238bdb512cc3b7c3`;
  `actions.jsonl` SHA-256 `81e4806c4346de2adaea114b1c3faa19e7b7228694db1dee1e4d767f4cc632d6`;
  final `run.json` SHA-256 `4851808e7469f5ddc8690eb59a56ecc2f9f961cc3c25deb32499080770d2051f`.
- **`EDITOR-L1-STOCK-TEDIT`:** `editor-t14z-final-tedit-1797140822` /
  `000001-304dbe098750`. After the balanced loader (intent 1), type `A!?`, `~`,
  BackSpace, `Sparrow`; the guest selects the first three characters with
  `TEDIT.SETSEL` to isolate formatting from pointer selection. Plain, Shift,
  plain Button activations at `(230,772)` follow (intents 11–19; exactly one
  Shift stroke, intent 15, 0.2 seconds). Twice hold middle at `(890,336)`, move
  to `(940,211)` and release to choose root Put; first press Return on an empty
  field, then type `{UNIX}/state/museum-stock-rich.tedit` and press Control-X
  (intents 21–37). The probe opens a new stream on the file, then runs the four
  private native API Put calls described above without further XTEST input.
  Probe form: 5,743 bytes, SHA-256 `a49c2cb91ec1f189248c525f849d003f4a5e46b4f8ef9a23267ceab1b4d1889a`;
  sorted-key JSON record SHA-256 `8b082a23cbf8a4acadeea8fccf095a0f99ccd8785613577b7d0a0d6c8cd73a6b`;
  `actions.jsonl` SHA-256 `60ac99fed5bcfabdfb81c81caae0db865367cfdf71045ed8b1dca0f898cc4e67`;
  final `run.json` SHA-256 `be662703da98c69360dfe9f1874a071ec13f785f5dcfc70d6d59a3338e6f1d79`.

`museum-stock-rich.tedit` (1,222 bytes, SHA-256
`934fcc3d0c6e49e00bb8d4e840c594b182df0d8dbae1dd8c5ae373452413cfe8`) and
`museum-retry.tedit` (1,223 bytes, SHA-256
`06e2d160f305537b788de982aa7ba7e6f37a128a5bd28545a7c933c52159f5e3`) survived
host teardown, both with trailer `7aba`. Reproduction compares text and
character weights rather than assuming identical file bytes across runs.
The captures below are private orientation evidence, not the source of the
state/ordering claims. No raw frame, journal, Lisp result export or document
image is published in this specification.

| Private capture (1222×822) | SHA-256 (PNG / decoded RGB8) |
| --- | --- |
| `0001-compile-debugger.png` | `8b9c7d9f9f2569fa3a36b2b1e817d2192f1b77d4568d4689bae4b403f12dd7f5` / `ad4bf46a8c152508cffb9c58223dee23980c1d3b48dbe05b655009f3178794b0` |
| `0002-compile-attempt-1.png` | `34dacc3f85812386c2432ada49171341076e1e2cdc1f1ecb0dfd911340de054f` / `23bfa3b3efebf1dbb234e64c97278a359a8d3ef929526a76be018c83358e9a8b` |
| `0003-compile-attempt-2.png` | `3ad98f43ea5fcb4074b8205404a0d1c15b1ab7fa0227d8b5ede1cdbe65ffa4ff` / `82cb732de45e6bc7d851c40a58d8608782f4d4c8a328444011a85df7474678a5` |
| `0001-bold-selected-run.png` | `9a262e0e007fac1411680f437d285e8da450cd48593ea45e05f8a0d44af56c8e` / `4b42497c05775b39d1c2b9386ec4eec7448748eaf23a412aa1f8dfcd4fa43fdd` |
| `0002-native-put-prompt.png` | `27dc57cb7015567472c5707608127ae217fed7150e7fd6261bdbc1e493a5483c` / `36303c75097dc9558cde7560c2ec13c6dbdc12e8706c006ba91d38e419d3831a` |
| `0003-tedit-after-retry.png` | `71b4fccc9b558e26b150d232319a2fcec1bd027a835811016cf63c4f2d9c3f98` / `89ab83a63b52de74309c61b32db564693f43dcf94707c758ea327acfa5ddb875` |

## Artifact identities and primary sources

| Role | Portable identity (`ART`) |
| --- | --- |
| Linux x86-64 Full archive | `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz`, 183,306,570 bytes, SHA-256 `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| Boot image | `medley/loadups/full.sysout`, 11,510,272 bytes, SHA-256 `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| Emulator | `maiko/linux.x86_64/ldex`, 1,285,520 bytes, SHA-256 `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| Greet and declarations | `MEDLEYDIR-INIT.LCOM`, 2,489 bytes, SHA-256 `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034`; `SEDIT-DECLS.LCOM`, 30,062 bytes, SHA-256 `b2a45d9431c97e3665698712f692107c0370c41185a1803eda667958f7b61df7` |

- `SRC`: [SEdit loop][sb], [completion][sb-complete], [command specifications][sc], [window gestures][sw], [key acquisition][st], [TEdit command loop][tc], [readtable functions][tk], [binding lists][tk-map], [window operations][tw], [menus][tm], [Put][tf] and [Quit][t]. The [release inventory](release-inventory.md) separates shipped artifacts from source checkout.
- `MAN`: Historical TEdit User's Guide [Editing Text][manual-input] and [TEdit Menu][manual-menu] describe left/middle title-menu and right-extension conventions. They also name keyboard-era modifiers and menu/format behavior not sufficient to derive today's PC mappings. No paper was used to establish this release's editor bindings.
- Last verified: 2026-12-13 UTC.

[stock-harness]: https://github.com/htayj/lisp-machine-container-museum/blob/e3129fabc6495cbd1c9205125709778ef5dd68df/scripts/medley-computer-use.py
[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[sb]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-BASE#L751-L843
[sb-complete]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-BASE#L73-L122
[sc]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-COMMANDS#L79-L252
[sc-build]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-COMMANDS#L1413-L1463
[st]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-TERMINAL#L56-L58
[sw]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-WINDOW#L209-L320
[clipboard]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/CLIPBOARD#L44-L53
[wheel]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHEELSCROLL#L185-L238
[tc]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-COMMAND#L28-L121
[tk]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-FNKEYS#L90-L334
[tk-get]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-FNKEYS#L1396-L1421
[tk-buttons]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-FNKEYS#L1505-L1574
[tk-map]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-FNKEYS#L1830-L1991
[tw]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-WINDOW#L1252-L1761
[tw-prompt]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-WINDOW#L2132-L2195
[tty-prompt]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/TTYIN#L5633-L5688
[atbl-copy]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/ATBL#L996-L999
[tm]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-MENU#L134-L305
[tf]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-FILE#L413-L597
[t]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT#L2017-L2087
[manual-input]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/docs/03%20Editing%20Text.pdf
[manual-menu]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/docs/04%20Tedit%20Menu.pdf
