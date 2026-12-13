---
type: Reimplementation Specification
title: Medley SEdit and TEdit input reimplementation specification
description: Native scratch-editor dispatch, live character-binding inventories, and the remaining gesture and transaction oracles for the pinned Medley release.
tags: [medley, sedit, tedit, input, reimplementation]
timestamp: 2026-12-13T04:49:33Z
---

# Medley SEdit and TEdit input reimplementation specification

## Status and reconstruction claim

**SEdit and TEdit do not share a command table.** The pristine Full startup image's native SEdit has a hash keyed by guest character codes and Lisp symbols; the native TEdit scratch document dispatches guest character codes through its text stream's readtable. The compatibility boundary is their **startup scratch editor lookup maps**, with a live enumeration of all 65,536 guest character codes in each context. This specification describes source-derived routing, gestures, and commit boundaries, with selected visible transitions exercised. It does not close every command body, physical keyboard mapping, prompt, expanded menu, pointer chord, or cross-editor transfer. In particular, the exact lookup inventory is **not** proof that every leaf can be reached on a PC keyboard or that it executes as current source suggests.

## Profiles, normative language and evidence

| Profile / grain | Target | Required scope |
| --- | --- | --- |
| `M26-Full/Scratch/L0` lookup | [Release `medley-261130-635f9f8f_260319-9259716e`][release], packaged Linux x86-64 Maiko `ldex`, `full.sysout` with packaged greet, fresh login directory, `LDEKBDTYPE=X` | Exact enumerated rows and default routes below. SEdit expression starts in the XCL read/print profile; TEdit starts with the ordinary writable blank stream and its default table. |
| `M26-Full/Scratch/L1` dispatch behavior | Same | Preserve L0, source-derived transition rules and the explicitly observed paths. The named closure probes limit behavioral claims. |

`SRC` is Medley revision `635f9f8fa16766529d24b1d09987369b2bdfcc57` and Maiko revision `9259716e9a797fefcdb59b6418b00f434c48dc40`; it does not prove installed behavior. `ART` identifies files by bytes/hash, not code provenance. `LIVE` reads tables from running scratch editor objects; it proves lookup, not method bodies. `RUN` is an observed Xvfb input/action/result. `MAN` is historical manual corroboration, not a release oracle. `TODO-RUNTIME` is an unclosed claim. `MUST` denotes a requirement of the declared reproduction scope; lookup conflicts prioritize `LIVE` for the selected image, and source-only behavior stays so labeled. No historical source-level, file-format, timing, or pixel compatibility is promised.

## Architecture and interaction state

`SRC`: [Maiko/Medley input and windows](input-and-windows.md) supplies the X11-to-guest route: startup X keysym assignment, modifier/down state, active guest keyboard actions, interrupt interception, then guest character input to the current TTY owner. Keep guest TTY ownership separate from hover, the Maiko X window's focus, and editor window exposure. Use guest decimal charcodes in the maps below; `Control` can collapse case, but Meta retains distinguishable upper/lower codes where the keys actually produce them. Host `Alt_L` is not a portable spelling of guest Meta. In the captured Xvfb mapping, `Scroll_Lock+m` produced the observable SEdit attachment; do not generalize this across hosts.

`SRC`: These are **native Interlisp-D** window applications: SEdit installs window/process/scroll callbacks and uses native `MENU` and `FREEMENU` ([SEDIT-WINDOW][sw], [SEDIT-COMMANDS][sc]); TEdit has native pane-window callbacks, a display/text stream, native menus, and in-stream menu fields ([TEDIT-WINDOW][tw], [TEDIT-MENU][tm]). Neither observed editor path uses a CLIM application frame, port, presentation translator, or CLIM command table. “Pane,” “menu,” and an embedded object's callback do not establish CLIM use. The native window manager, guest TTY, scrollbars, and prompt input subsystem remain separate owners.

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

`SRC` ([TEDIT-COMMAND][tc], [readtable lookup][tk-get], [binding installation and enumeration][tk]): `LOOPFN`, when present, runs via an error guard before the type-in batch. A stream's optional `CHARFN` receives each input; `NIL` suppresses it, `T` preserves the original, and any other non-NIL result substitutes a code. Read the stream **command readtable**, not a global action list or its word-break table. Invoke a function entry only when the code has the `FN` syntax and its macro function is non-NIL. A form entry evaluates under the current stream, text object, and charcode; a callable receives stream, object, and selection. The wrapper returns handled after evaluation even when the command itself returns NIL, unlike SEdit's fallback. No active leaf means pass the code to TEdit insertion, which still checks selection, read-only/protection, paragraph characters and history. It is not permission to insert every code or send it to the XCL Exec. An app can install/remove bindings and replace readtables, customize character filtering, or embed a text stream in a control surface. The profile does not claim compatibility for arbitrary user replacements.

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

`SRC`: The expanded menu supports Quit, Page Layout, Char Looks, Para Looks, Select All, Get/Put/Include plus their filename fields, Unformatted, Find/Substitute plus pattern and selection fields, Confirm and Use New Looks toggles, and Hardcopy controls. Root selection and subitems are real menu routes, not a keyboard prefix. Buttons expose action commands (with an action's key label if available), not proof of a separate keyboard accelerator. The top-level menu callback honors pane-specific replacement and refuses while the document is occupied, even if its diagnostic can overwrite the prompt display; it catches errors. In a `TEDIT.GETINPUT` prompt, a separate `TTYINPROMPTFORWORD` process owns input, the body is temporarily `COPYONLY` and `READONLY QUIET` with no caret, and the default delimiter list is `EOL`, `LF`, Tab, Escape and `^X` unless supplied by the caller. A delimiter's result is not a body binding. The complete effective trees for expanded menu fields, character/paragraph/page formatting, search/replace confirmation and embedded objects are **not** established: see `TODO-RUNTIME-MENU` and `TODO-RUNTIME-PROMPT`. TEdit `Meta,d/D` enters manpage lookup, not the generic Help interrupt; the editor disarms selected interrupts while editing and rearms on exit.

## Failure, abort and commit semantics

The [editor workflow dossier](editor-workflows.md) exercises the positive paths independently: `Ctrl+X` installs a changed live function without a source-file write, and a titled TEdit **Put** followed by **Get** in a new window preserves the test document. Those observations do not establish the aborted/failed paths below.

- **SEdit (`SRC`, [completion][sb-complete]):** Close the open lexical node before asking for Abort confirmation. A non-confirmation returns without draining undo or invoking completion, but the lexical close may already have published a change to the editing model. A confirmed Abort undoes accumulated changes before calling completion. Other completion modes capture the changed marker and clear local history/dirty bookkeeping **before** invoking the completion hook with the current root and change marker. Compilation is attempted afterward if requested; compilation failure stops the close/shrink/Done tail, not a transactional rollback of a completed hook. Done leaves the window open and gives up the TTY; close/abort disintegrate the context and end its process; shrink ends the process after shrinking. Binding names do not guarantee a filesystem save. Editing an expression, installing a live function, and writing a source file are distinct boundaries.
- **TEdit ordinary typing and Quit (`SRC`, [TEDIT][t]):** A text change and an updated dirty flag do not write a file. Quit checks the active-operation gate and quit hooks; an explicit `DON'T` veto leaves editing active. Dirty non-menu text requires left confirmation or dispatch returns `DON'T`. A successful finish sets the finished flag; do not equate it to a save. Source also has a `Quit!` path that clears dirty before finish, but it is not a leaf on the startup title popup. Right/frame-close and explicit Quit must not bypass the guard merely because the pane is no longer selected.
- **TEdit Put (`SRC`, [TEDIT-FILE][tf]):** Read-only, a before-save callback veto, an unconfirmed empty save, and no valid output filename can abort before opening a named output. The ordinary Put path marks the operation active, opens a new output with the selected format, writes text and optionally format data, closes/handles the stream and its backing state, then calls finished forms and `PUTFN` After. On a reset the wrapper has cleanup for output it opened; this is not a general atomic rename or rollback guarantee, particularly with caller-supplied streams or hooks. Plain-Text explicitly discards format data in the output. Default/formatted requests are still subject to stream type and format/caller options. A failing After callback can be later than a write. The exact post-error dirty/backing-stream behavior at each failure point remains an oracle obligation.

## Conformance tests and unknowns

| ID | Setup and action | Distinguishing condition |
| --- | --- | --- |
| `EDITOR-L0-LIVE` | Use the tracked oracle on the precise Full release; open both scratch editors, enumerate the SEdit environment and XCL syntax fallback and every TEdit readtable code. | Require SEdit 84 numeric + 28 symbolic hash entries and 26 additional numeric syntax mappings, and TEdit 106 raw leaves with 106 named code entries. Compare canonical digest of every row, not counts alone. No command executes during enumeration. |
| `EDITOR-L1-FOCUS` | In the two scratch windows, target the TEdit body with left down/up, type `alpha`, press BackSpace; focus SEdit, use middle title click and then guest Meta-m. | TEdit shows `alph` and the dirty indicator. SEdit popup and attached menu are separate UI contexts; initial focus capture can take a click without selection. |
| `TODO-RUNTIME-DISPATCH` | Instrument disposable per-editor command hooks; inject all table codes and escaped variants in each lexical state, including a command returning NIL and modifier press/release/hold. | Distinguish SEdit direct > syntax > default with one-char escape and TEdit function-NIL from absence; log actual loop leaf and resulting selection/document. Independently cover guest interrupts and which X11 gestures reach each logical code. |
| `TODO-RUNTIME-MENU` | Traverse all pointer and menu children, attached fields, Buttons and formatting panes, including split, select-only/read-only and embedded-object lanes. | Record native menu/control descriptor and active pane/process; compare actions, no-ops, modifiers, Help exposure, and extension precedence. No claim of complete menu or gesture conformance until this passes. |
| `TODO-RUNTIME-PROMPT` | For SEdit find/substitute/package/base and TEdit filename/search prompts, send Tab, Escape, Return, Control-X, invalid values and mouse exits. | Enumerate each local delimiter, subordinate context's own editing bindings, cancel/accept/confirm results, and which process recovers TTY. |
| `TODO-RUNTIME-COMMIT` | Isolated function/stream fixtures with log-only hooks: SEdit decline/confirm Abort and failed compile after completion, TEdit dirty Quit rejection then Put using private filenames, veto and fail writes at both sides of write boundary. | Trace hook order, root/history, active/dirtiness flags, and backing file bytes; no change in base sysout and no inference of durable state from window closure. |

### Preserved-system comparison and provenance

From the repository root, with the tools listed in [runtime setup](runtime.md) on `PATH`, run:

```sh
python3 scripts/medley-editor-bindings.py med-editor-binding-witness
MEDLEY_EDITOR_BINDINGS_LIVE=1 python3 -m unittest discover -s tests -p test_medley_editor_bindings.py
```

The [oracle](../../scripts/medley-editor-bindings.py) uses only `medley-computer-use.py` for keyboard and capture. It writes a single, independently authored Lisp form to the session's guest directory. At the fresh XCL prompt it types `(with-open-file (s "{UNIX}/state/museum-editor-bindings.lisp") (eval (read s)))`, then Return. The form loads only the packaged `SEDIT-DECLS.LCOM` (record access metadata and shared declarations, not replacement editor commands); opens the scratch expression `(museum-scratch "text" (17 23))` and a writable blank TEdit; reads the actual environment and stream tables; outputs guest rows. The event loop itself is not instrumented. Native `LOAD` on earlier drafts produced an EOF/STOP loader break **after** the export; the single-form read avoids that and independently reproduced the same digest. The [test](../../tests/test_medley_editor_bindings.py) rejects duplicate/out-of-range rows, shadowed syntax in the effective table, missing completion markers, and counts inconsistent with the guest. Only comparing the canonical digest to the pinned witness detects a missing row with otherwise valid metadata or an altered handler at unchanged counts. To inspect an existing local TSV without starting a guest, run `python3 scripts/medley-editor-bindings.py --dump TSV`; this emits counts and both raw and canonical digests. The test does not inject input to every leaf or compare the effect of executing it.

`LIVE`/`RUN` final enumeration: session `med-editor-bindings-t13f-single`, generation `000001-9ac6517959ef`, X window `Medley` (`2097153`, at `(0,0)`, 1222×822). Probe form: 2,667 bytes, SHA-256 `ca3d5f32b7185b7e9c1802b533bb52b8d2e8b1154154a02769b9a27964a84936`; raw TSV: 16,930 bytes, SHA-256 `ff4ed01b25d66e5be3bd02a23ea0e209b611891bbac8c67d47930f61bbfc4c72`; sorted-body UTF-8 TSV digest `f40a1293adcc61a031effaa1d00915f4e1aa1e524a8f3470cfd04a77cabd69a4`. `0001-startup-scratch-contexts.png`, 1222×822, PNG SHA-256 `2511bf2476c7835c0d301c873e682b0bbcbef006ea7b25baa5605853d1b81946`, RGB8 pixel SHA-256 `9185ffaacbe90a3942afe0398e0aad7b324a4fd1deb1bf1305665a36d65f3716`. The screenshot only shows the window context; the table export supplies lookup evidence.

`RUN` gesture trial `med-editor-gestures-t13f-final`, generation `000001-e30a36c8e023`, same window geometry: the 2,729-byte native LOAD variant (SHA-256 `c6700481a27c0b9b3c9e858633bf18f42b45d856405efb5b1666b6addb33bfeb`) left an unrelated Exec break after the scratch editors were initialized. The gesture outcomes below are limited to these active editor panes. Coordinates are the harness's X-view pixels. After opening the two editors: left down/up at `(608,465)`, type `alpha`, BackSpace; middle down `(800,445)` for TEdit title menu, release outside at `(1120,460)`; middle down/up `(800,128)` to acquire SEdit focus, middle down again to show Commands; release outside at `(1110,360)`, then `Scroll_Lock+m` to attach the menu. No save/compile commands were selected.

| Capture | Observed result | SHA-256 (PNG / decoded RGB8) |
| --- | --- | --- |
| `0002-tedit-backspace.png` | `alph` and dirty title marker | `1a18e52b22b65b7a683432d622bd925fa1389f018bccfb47e37f7b2f43f544cb` / `bf61b325ba95c9a4d8ef2b4256a8e69ce7ab78765b0365a33c993a30891b3219` |
| `0003-tedit-menu.png` | Native title menu | `7370ce6d715cdf46ab00ceb9e4a03d844a2afca9926a538dee59a0dd613bde6e` / `7347b47f3ae32da07be68829b4f646b90140095df06d699a76ae0a9e2755bd3b` |
| `0004-sedit-help.png` | Commands popup | `56bdf940e3504e0b691fecb9ec0e5004d6ac31d8a90f7646a8415c69c51dca17` / `9e91aedb917513daa86a48cc82765942aec723d61e6ac665d67e3b087e436a22` |
| `0005-sedit-attach.png` | Persistent SEdit Command Menu with fields above editor | `e0b16cd37d289650fa5afbc956ad0981b5f3069bd77868d281b0ac158c6d3a55` / `fdbfefe249977bdc23b9a68afd68ef787475e444c69955d5c5e622f0d3826e45` |

Both generations used a cookie-authenticated, private Xvfb (`1280×960×24`, no TCP or MIT-SHM, XTEST enabled) in the [Medley harness](runtime.md), with Maiko under Bubblewrap (read-only release and writable private state, no external network). Tools: Xvfb 21.1.24, Bubblewrap 0.12.0, Python 3.14.8, xdotool 4.20260303.1, xdpyinfo 1.4.0 and ImageMagick 7.1.2-35. Harness SHA-256 `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`, launcher `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`. Both used harness stop: wrapper `SIGTERM`/−15, Xvfb exit 0, no kill escalation, `forced_stop=true`, `state_may_be_incomplete=true`; no direct guest exit or save verified, private sysout absent, original `full.sysout` unchanged. Captures and raw TSV remain ignored and are not published; menu frames include unrelated debugger/session state and have not been selected or reviewed for publication.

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
[tk-map]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-FNKEYS#L1830-L1991
[tw]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-WINDOW#L1252-L1761
[tm]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-MENU#L134-L305
[tf]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-FILE#L413-L597
[t]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT#L2017-L2087
[manual-input]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/docs/03%20Editing%20Text.pdf
[manual-menu]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/docs/04%20Tedit%20Menu.pdf
