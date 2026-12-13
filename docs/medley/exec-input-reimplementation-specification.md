---
type: Reimplementation Specification
title: Medley startup XCL Exec input reimplementation specification
description: The startup Exec's guest keyboard selector, inherited terminal editor, and window gestures in one pinned full.sysout, with a read-only runtime oracle and explicit behavioral gaps.
tags: [medley, interlisp, xcl, exec, input, reimplementation]
timestamp: 2026-12-13T05:14:00Z
---

# Medley startup XCL Exec input reimplementation specification

## Status and reconstruction claim

The startup `Exec (XCL)` in Medley's Linux full release uses **TTYIN**, not an Exec-owned line-editor keymap. It does own a separate table of *typed command names*. A replacement can match the stock guest's keyboard transition data, terminal and XCL syntax classes, and both resident TTYIN character selectors without reproducing Lisp bytecode. The probe enumerates those domains, rather than assuming a key shown in a manual is wired to the same handler in the shipped image. It does **not** close all end-to-end gesture, handler-body, or context behavior.

### Profile and evidence

`FULL-XCL/guest-dispatch`: `medley-261130-635f9f8f_260319-9259716e`, x86-64 GNU/Linux, classic X11, private Xvfb, default greet file and fresh state, startup TTY-owning XCL Exec at an ordinary read prompt. `L1` is this guest selection and data contract; `L2` adds the witnessed outcomes in the tests below. Separate the stock configuration from user/site remaps, other Exec types, debugger, subordinate editor windows, non-display input, `TTYINEDIT` and prompt-for-word. None of these profiles promises API, source, binary, pixel, or timing compatibility. See [evaluation after the read boundary](xcl-evaluation-reimplementation-specification.md) for the separate event/result contract.

### Normative language

`MUST` denotes an observable requirement relative to the specified profile and level. Compatibility with dispatcher data does not imply compatibility with every dispatched operation. Evidence codes distinguish the following:

| Code | Class | Witness and limit |
| --- | --- | --- |
| `S-EXEC` | Readable source | Pinned [Exec setup][exec-window], [read path][exec-read], [read boundary and name lookup][exec-line], and [eval dispatch][exec-eval]. Not proof of the running body. |
| `S-TT` | Readable source | Pinned [TTYIN][tt] and [ATBL][atbl], including selector order, editable-buffer operations and syntax classes. |
| `S-IN` | Readable source | Pinned [LLKEY][llkey], [AINTERRUPT][irq], [PROC][proc], [WINDOW][win], [MENU][menu] and [MODERNIZE][modern]; Maiko [XKeymap.h][xkeymap], [initkbd.c][initkbd] and [xwinman.c][xevent]. Not a capture of the server's current keys. |
| `IMAGE` | Artifact | `full.sysout`, greet file and `ldex` hashes below; packaging alone documents neither active bindings nor behavior. |
| `R-MAP` | Runtime state + resident compiled code | Startup live metadata/rows; disassemblies of the installed compiled `DO.EDIT.COMMAND` and `TTYIN1`; replay of their character comparisons. Neither the guest probe nor replay executes the command bodies. |
| `R-UI` | Direct runtime observation | Named harness generation and action/capture sequence below. Identifies particular physical inputs and outcomes, not hidden call sites. |
| `MAN` | Manual | Historical [Interlisp-D Executive chapter][irm] and [DInfo Executive chapter][dinfo] in the pinned public tree. They explain the intended facility, not current X key assignment or startup profile. No paper is used as evidence of current dispatch. |

Use `R-MAP` for the resident inventory and `R-UI` for witnessed interactions; use the source rules for branch bodies where their behavior is not individually exercised. A source mapping from keysym to a possible key number does not override a conflicting host observation.

## Architecture, state model, and dispatch order

Maiko's classic X server connection receives X transitions; Medley's own Interlisp window system draws the desktop, routes pointer events, and manages a guest TTY process. `LLKEY` produces guest character codes or invokes an interrupt; `TTYIN` owns the buffer and cursor, editable/recalled lines, and temporary mouse/entry callbacks; the active XCL readtable owns reader syntax; the Exec owns event prompting and command/evaluation dispatch. `SETUP-EXEC-WINDOW` registers close/shrink behavior on an Interlisp window, and `EXEC-READ` uses `TTYDISPLAYSTREAM`/`TTYIN` rather than a CLIM port or application frame. No CLIM menu, presentation translator, or command table participates in these paths. (`S-EXEC`, `S-TT`, `S-IN`, `R-MAP`)

1. **Physical transition to guest character:** at X startup Maiko assigns keycodes with an ordered keysym scan. `LLKEY` maintains press/release and modifier/lock state, selects the normal/shift/alternate transition, and can retry a non-ASCII result through the command keyaction table before interpreting modifiers. Control uses source mask 159; Meta or Font tags eligible bytes with guest bit value 256. Byte values which already have bit 8 set are not automatically Meta: TTYIN tests the high byte for the Meta character set. Do not make the host Alt key or an X arrow keysym a universal authoritative binding. For the classic X assignment algorithm and an independently computed Xvfb map see [input and windows](input-and-windows.md#x-keyboard-to-guest-tty). (`S-IN`, `S-TT`: `TTBIN`, `METACHARP`; `R-MAP`)
2. **Interrupt before TTY input:** use the active guest keyaction and its interrupt list, not the Exec name table. When an interrupt matches, `LLKEY` posts it instead of appending the code to the TTY system buffer. Switching TTY process can swap keyaction/interrupt state and move pending typeahead to the old process's queue. No pointer-hover keyboard dispatch to another pane. (`S-IN`: `\DECODETRANSITION`, `TTY.PROCESS`; `R-MAP`)
3. **Editable input:** `EXEC-READ` first reuses an already-filled line if possible; when requesting more it calls TTYIN in `EVALQT FILLBUFFER NOPROMPT` mode. It prints another prompt as needed if TTYIN returns no input. Disabled/missing TTYIN or a non-display output uses `CL:READ` instead. TTYIN reads a key before waiting on a pointer when buffered keys are present; it checks configured prefix expansion, then the TTYIN read-macro alist, then the Meta selector, then prior terminal syntax and read syntax, and finally the plain selector. A consumed entry does not reach later layers; a returned character continues in the same buffer through those layers. (`S-EXEC`, `S-TT`: `TTYIN1`, `TTWAITFORINPUT`, `TTBIN`)
4. **Commit and cleanup:** submitting does not itself imply successful eval. TTYIN can insert a newline, retry after input abort, or return a filled buffer; XCL separates one list form from line/evalquote input (including whitespace-sensitive following list forms). While editing, TTYIN installs temporary button and entry handlers on the display window; on unwind it restores saved handlers, clears the window's TTYIN state, and retains the buffer state used for recall. Read failure, debugger entry, and the close-window path are distinct from a successful edit/submit. (`S-EXEC`, `S-TT`: `TTYIN.SETUP`, `TTYIN.CLEANUP`, `TTYIN.FINISH`)

### Failure and recovery

TTYIN distinguishes a consumed code (`NIL` from the edit command), a returned code to be processed normally, and a completed read. For example, an unrecognized edit key beeps and consumes input without inserting; a failed search also beeps but changes the remembered repeat operation. Input finish returning `ABORT` restarts the prompt; it does not pass that symbol to the evaluator. Error recovery can re-enter editing with `CTRLUFLG` set or delegate to the debugger; it is not a transactional rollback of the user's edits. On a path where a temporary window handler was installed via `TTYIN.SETUP`, the registered `TTYIN.CLEANUP` restores the saved hooks on reset/unwind. `S-TT` (`TTYIN1`, `TTYIN.SETUP`, `TTYIN.FINISH`, `SKIP/ZAP`) and `S-EXEC`; the fault/interrupt matrix is not yet a runtime test.

## Keyboard inventory and staged dispatch

### Resident data and selectors

The normative comparison for the **tested selection boundaries** is [the companion oracle](../../scripts/medley-bindings.py) locked to the canonical reference fingerprint. The raw table values not printed here must be regenerated from the named release; the script is not a checked-in dump of the entire guest table. It maps all 112 guest key numbers (paired press/release in current and command tables), all 65,536 logical codes in the primary terminal and XCL readtable tuple, all 256 possible edit bytes against the resident selector, and all 65,536 codes against the direct `TTYIN1` selector. The last one is *conditional on reaching that selector*: earlier primary-terminal or reader branches may shadow it. The dump also exposes configured interrupts, option flags, window callbacks, generic menu labels and the one live command-name table. A keyaction row is a transition descriptor, not four recorded XTEST events; a read syntax entry is a classification, not runtime evidence of the reader macro's complete grammar. (`R-MAP`)

`R-MAP` found edit mode enabled, `EDITPREFIXCHAR=NIL`, `TTYINREADMACROS=NIL`, no application-specific keyaction entries, completion and `?` activation enabled, matching-paren display enabled, and primary terminal input not forced to uppercase. No standalone prefix key is *configured* by `EDITPREFIXCHAR`; ordinary Escape code 27 is not a Meta prefix. Extension cases in `S-TT`: a configured prefix consumes one raw next key, maps a doubled prefix to edit-Escape, and tags the output; a `TTYINREADMACROS` entry precedes built-in editing and may consume an input, replace it, refresh or return a value, subject to its predicate and buffer state. These configurations require a new profile and fresh enumeration.

| Guest code before TTYIN | Interpreter in startup Exec |
| --- | --- |
| 2, 4, 5 | `BREAK`, `RESET`, `ERROR` interrupts qualified by the mouse condition, not unconditional application keys. |
| 7, 16, 20 | `HELP` (hard), `PRINTLEVEL`, and `CONTROL-T` interrupt. |
| 342, 374 | Host clipboard paste handler, registered above terminal editing; no actual clipboard transfer was probed. |
| 668, 669, 670, 671 | Hard wheel scroll, vertical first pair and horizontal second pair; `T` direction flag on 668 and 671. |
| All others | Not in the measured interrupt list; continue through the keyaction/TTY path if a character was produced. |

These are resident codes and handlers (`R-MAP`), not a claim that every one is reachable through the harness's X layout or executes identically under every pointer/focus condition.

### Plain selection, shadowing and fallthrough

At the primary terminal classification step, codes 1 and 8 delete a character, 17 deletes a line, 23 deletes a word and 18 retypes; for 18, another consecutive 18 means retype the entire buffer, otherwise re-dispatch the already-fetched next key. `ENDREAD?`/immediate-reader and right-delimiter paths precede the exact plain-character cases. Notably live XCL classifies `)` as right paren but `]` as `OTHER`; neither terminal EOL class nor “special in the editor” means a key is an XCL Lisp delimiter. (`R-MAP`, `S-TT`: `TTYIN1`, `GETSYNTAX`)

| Code(s) at plain selector | Required source behavior; see `R-MAP` for entry selection |
| --- | --- |
| 0 | Consume and ignore. |
| 27; 63 `?` | Completion attempt on Escape; beep on no match in the completion branch. `?` may show alternatives after Escape; ordinary `?` otherwise follows `TTYIN.SHOW.?ALTERNATIVES`' contextual insertion path. |
| 34 `"`, 42 `*`; 9 Tab; 32 Space | Insert then run tab/indent logic; Tab runs that logic or inserts a tab object; Space may auto-end the read or insert normally. |
| 13 CR | For non-edit CR first test for an eligible final `?`/`?=` when preceded by a boundary; if handled, resume editing. Otherwise apply read/buffer end rules and completion, then submit or create a newline. Do not treat every CR as submission, or require CR after every structurally terminating form. |
| 24 `C-X` | Balance/finish if the current read allows it, supplying closing delimiters when at the editable end; otherwise keep editing. |
| 22 `C-V` | In the stock read context fetch one more `TTBIN` char and insert its control form: `?` becomes Rubout, codes `>=64` are masked with 31, smaller codes are literal. This path consumes a target rather than running its edit selector; interrupt precedence still applies upstream. |
| 26 `C-Z`; 25 `C-Y` | For ordinary stock reading, add the control code. XCL declares a reader macro for 25 in first position. An *edit-translated* 25 instead attempts user Exec unless guest-user state rejects it. Non-stock repeat/text contexts take different paths. |
| 1, 8, 127; 17, 21; 23 | Fallback delete character, line or previous word respectively; earlier terminal matches can shadow these arms. |
| 516, 530 | Restore the previous input buffer via the default branch check against `TTYIN.RESTORE.BUF.CODES` (`Function,^D`/`Function,^R`). |
| All remaining codes | Add ordinary character above 32, literal character otherwise; reader syntax or earlier processing can prevent arrival. This is not a fallthrough to another window. |

`?=` in an eligible incomplete function form displays an arglist without submitting and restores the cursor; ordinary `?` plus CR on a qualifying function context takes the documentation path. This is not a global keyboard binding list. A separate `?` or `??` token dispatched as an Exec command is not the same operation as the TTYIN suffix. `R-UI` verifies one `?=` case and distinguishes three other paths: `? PP` reports a command description; `(list ?` then Return removes the suffix and leaves the form editable but emits a non-stream closing error on this fixture; Escape then `?` can display multiple completion choices for a seeded word prefix. The physical `Ctrl+G` tested separately opens a process chooser before the unsubmitted text gets another character. (`S-TT`: `DO?CMD`, `TTYIN.SHOW.?ALTERNATIVES`; `S-EXEC`, `R-MAP`)

### Edit selection and prefix tree

Here `M-` means guest Meta, not X `Alt_L`. For the first Meta code, strip the high byte. The edit dispatch calls its uppercase conversion; within the 256 tested bytes only ASCII lowercase changes. Continuations can carry non-Meta codes outside this byte domain. Given an ordinary edit command with no prefix, start at magnitude 1 and positive direction. Use the following exact grouping (`S-TT`: `DO.EDIT.COMMAND`, `EDITNUMBERP`; all byte choices verified by `R-MAP`):

| Leaf key(s) after edit normalization | Operation or next stage |
| --- | --- |
| CR | Empty: restore last buffer. Last line: return CR into the plain path with the edit-CR flag. Other line: move down. |
| Space, `>`; DEL, `C-A`, BS, `<` | Move right; move left. Negative exchanges direction. |
| `(`, `)` | Previous / next word; negative exchanges direction. |
| Tab, `C-L` | End / start of line (with count). |
| `{`, `}` | Start / end of entire buffer. |
| LF, `^` | Down / up; negative exchanges direction. Edit-LF at last line passes LF through only on an empty buffer, otherwise beeps. |
| `K`, `C-W`, `D` | Delete forward chars, backward words, forward words. |
| `B`, `S`, `Z` | Fetch **one** further character through `TTBIN` with Meta stripped; backward search, forward search, forward delete to it. Search ignores case, count selects occurrence; negative reverses direction. Any fetched character is a target, not another command. A miss beeps but still records the operation/target. |
| `A` | Repeat stored search/zap with the new count/sign; beep if none. No next character is read. |
| `L`, `U`, `C`, `G` | Lowercase, uppercase, capitalize, copy from previous line at the matching column. |
| `[`, `]` | Move to expression start/end. These are commands here even though plain brackets are not structural XCL delimiters. |
| `C-Q`, `C-U`; `C-Y` | Delete current line (1000: delete to buffer end); user Exec via returned code (1000 can push tail back). |
| `F` | Only with magnitude 1000: finish by returning context-dependent terminating character; otherwise beep. |
| `J`; `N`, `C-R`; `T` | Fill; refresh lines (1000: all); transpose adjacent characters. |
| `O`; `_`; `P` | Open line; add word to completion dictionary (count 0: remove); parse/prettyprint editable read buffer or redisplay in non-read context. |
| Digit; `-`; Escape | Prefix states, below. |
| Every other byte | Beep and consume; no self-insert. |

The exact continuation grammar is a loop, not a finite list of key sequences. (`S-TT`: `TTBIN`, `DO.EDIT.COMMAND`, `SKIP/ZAP`)

```text
edit(byte, magnitude = 1, negative = false)
  digit d  -> magnitude = d; numeric-scan
  '-'      -> magnitude = 0; negative = true; numeric-scan
  Escape   -> magnitude = 1000; negative = false; read one code with NOMETA then edit again
  B/S/Z    -> read one target; search-or-zap; stop (even on miss)
  other    -> table leaf or beep; stop
numeric-scan (read with NOMETA)
  digit d  -> magnitude = (old > 100 ? 1000 : 10*old + d); scan again
  other    -> if negative and magnitude == 0, set magnitude to 1;
              re-enter edit selector with this byte, count and sign
```

For the Escape branch only, if magnitude was already 1000 **and** the configured `EDITPREFIXCHAR` is Escape, return ordinary Escape instead; this exception is dormant in the measured startup configuration. Prefix continuation uses `TTBIN`, whose `NOMETA` option strips the Meta character set but not an unrelated character set, and whose configured-prefix handling precedes that stripping. Physical auto-repeat and timing are not implied by magnitude or by the remembered search operation. (`S-TT`)

### Typed Exec commands

The live table contains `.`, `?`, `??`, `CONN`, `DA`, `DIR`, `DO-EVENTS`, `FIX`, `FORGET`, `NAME`, `NDIR`, `PB`, `PL`, `PP`, `REDO`, `REMEMBER`, `RETRY`, `SHH`, `TIME`, `UNDO`, `USE`, `cd`, `cdm`, `fb`, `ls`, `man`, `pwd`, `see`, `see*`, `ty`, `type`. These are input-language names; there is no requirement that the physical keystrokes of a name be buffered as a keyboard prefix. Stock lookup takes the first matching name in the ordered command tables for applicable input; otherwise normal Exec evaluation or expression processing applies. `ADD-EXEC` can select other profiles and the Exec will accept a different ordered command-table list. Reader macros like `#` also have their own language grammar, not a TTYIN editor keyboard prefix. (`R-MAP`, `S-EXEC`: `FIND-EXEC-COMMAND`, `XCL:DEFCOMMAND`, `EVAL-INPUT`)

## Pointer, menus, and interaction contexts

The measured non-edit callback set was no custom `RIGHTBUTTONFN`/`DOWINDOWCOMFN`, modern window button handler, `GIVE.TTY.PROCESS` entry, and Exec-specific close/shrink callbacks. While TTYIN waits, a queued keyboard event wins; an unoccluded hit inside the active editable text band takes the text path, not the generic window menu. The text band requires a nonempty buffer; background, title bar, old output, and scroll area are not editable text. For another window the selected TTY/window handler determines entry; the TTYIN entry hook explicitly treats right-only as window command and otherwise gives the window the TTY. (`S-TT`: `TTWAITFORINPUT`, `TTYINENTRYFN`; `S-IN`; `R-MAP`) The tested old-output right click took the popup path even with active input. Lowercase `m` sent while the popup was held dismissed it and reached the still-editable string, not Move; this is one witnessed key, not a global keyboard menu policy. (`R-UI`)

| Context/gesture | Selection and required source effect |
| --- | --- |
| Editable band; red only, no selector modifier | Move caret by character position while tracking. |
| Editable band; yellow only, no selector modifier | Pick the closer word boundary (tie chooses start) while tracking. |
| Editable band; blue only, no selector modifier | Enter delete selection starting at current caret. Do not open a menu. |
| Editable band; any of Move, Copy, Shift, Ctrl | Select mode in priority order: Move; Copy; Shift+Ctrl (move); Shift (copy); Ctrl (delete). Red or yellow initiates/updates a selection (red-only or at line end: character; otherwise current word); blue-only extends, starting at caret if needed. Other chords do not add an independent unmodified command. Pointer/modifier changes may occur while tracking. |
| Release/end of selection | Copy supplies typeahead; move deletes then supplies typeahead unless overlapping the caret, when it just moves the caret to the end; delete saves deletion then removes selection. No selected range means no edit. |
| Same window outside band, blue only | Saved right callback or `DOWINDOWCOM`. With stock callbacks: inherited popup, including title bar. |
| Same window outside band, other buttons | Saved button callback when present. `MODERNWINDOW.BUTTONEVENTFN` can raise on plain left, prioritize corner reshape over title drag, otherwise fall through to the pre-modern callback. |
| Background | `DOBACKGROUNDCOM` is desktop routing rather than an Exec text operation. Its `EXEC` entry opens a new Exec; source subitems are Xerox Common Lisp, Common Lisp, Interlisp and nested Old-Interlisp. |

Source rule witnesses: [mouse region][mouse-wait], [tracking and commit][mouse-body], [modern window layer][modern], and [generic menu dispatch][window-menu]. All three unmodified host buttons were exercised on live text. The witnessed Shift+middle and Insert+middle copied the pointed word to the caret, and Ctrl+middle deleted a word. The source's Move mode, mixed-modifier precedence, and chained/cross-line selection cases are not thereby verified. The generic menu follows pointer position/held state, not a separate menu-accelerator key table in [the inspected popup loop][menu]. Generic window menu tree: Close, Snap, Paint, Clear, Bury, Redisplay, Hardcopy (default printer; subitems **To a file**, **To a printer**), Move, Shape, Shrink. Release outside the active menu can cancel. The visible root labels match the live item list, and crossing the Hardcopy row's right edge while held exposed its two named subitems. A quick move-and-release was not a reliable cancellation: one trial entered a conversion path and reported failure. In the successful trial, move outside while still held, allow the selection highlight to clear (verify by capture), then release. Do not select either Hardcopy leaf to test this routing. No CLIM presentation translator is involved. (`S-IN`, `R-MAP`, `R-UI`)

## Conformance tests and reproduction

| Test | Setup and action | Pass criterion and evidence |
| --- | --- | --- |
| `T-BINDINGS` | Fresh guest; run the probe in its startup XCL prompt. Compare a target's equivalent semantic inventory across every returned key row, code run and both selectors. | Same number of keys, gapless character domain, identical normalized fields and selector choices including unbound/ordinary branches; exact canonical JSON fingerprint for the reference oracle. Does not claim injection/behavior of every row. (`R-MAP`) |
| `T-NAV` | Type `"abcd` without closing quote, press Left twice, type `X`, Right twice, then type `"` and press Return. | Display/evaluate `"abXcd"`; distinguishes real caret movement from insertion or deletion. (`R-UI` `0005`) |
| `T-ALIAS` | Type `"ab`, press `Alt_L+less`, type `X` and close quote/Return. | This Xvfb path inserts `<`, yielding `"ab<X"`, not a left move. Do not equate this label with guest Meta. (`R-UI` `0003`) |
| `T-ARGHELP` | Type `(list ?=` then Return; type ` 42)` and submit. | Arglist displayed with buffer still editable (`0006`), then result `(42)` retained in the later transcript (`0007`); distinguishes contextual help from global help or consuming the form. (`R-UI`) |
| `T-LOGICAL` | In a fresh Exec, submit the three synthetic sequences below to the guest queue. | Produces `"abXcd"` (numeric count and Meta on the continuation), `"ab"` (unknown Meta `?` consumes instead of inserting), `"ab!XcXd"` (search target consumed and case ignored at first match). This tests downstream of Maiko/interrupt dispatch. (`R-UI`, generation `000006`) |
| `T-SEQUENCES` | Run the ordered `sequence-plan` cases in a fresh Exec. | Exact 11 guest result rows: negative and two-digit movement, edit-Escape as 1000, reverse search/forward zap/repeat, wide unknown edit continuation, two retype paths' final text, balance and multiline read. The twin retype row does not distinguish full redisplay from consuming both keys. (`R-UI`) |
| `T-MODIFIER` | Type `"ab`, send physical `Shift_L+Left`, type `c"` and Return. | `"ab4c"`, not movement or deletion. CTRL interrupt ordering is tested separately by `T-HELP`. (`R-UI`) |
| `T-HELP` | Run the command, function, interrupt and seeded completion exercises below. | Four distinguishable outcomes, including restoration of the same in-progress string after dismissing the process chooser; no document content assertion. (`R-UI`) |
| `T-TEXT-MOUSE` | Exercise the three button hits plus Shift/Ctrl/Insert as below. | Preview is non-destructive until blue release; caret insertion, word snapping, copy and delete leave different strings. (`R-UI`) |
| `T-POPUP` | Old-output right hold, type `m`, then inspect Hardcopy submenu and cancel as below. | First popup shown over old output; `m` reaches the string instead of moving the window. Nested labels appear and safe outside release leaves original display/no conversion diagnostic. (`R-UI`) |
| `T-TITLE` | Hold X button 3 at `(100,98)` while in startup Exec, then release at `(560,126)`, outside popup. | Inherited menu appears and dismisses with no window closed; distinguish right-click title from active-text blue select/delete. (`R-UI` `0004` held; `0005` same Exec after release) |

Reproduce with a **new**, otherwise untouched full-image session, with the system's required Xvfb/xdotool toolchain in `PATH`:

1. Run `scripts/medley-computer-use.py start SESSION`; read the generation and identities from its JSON. In that generation's private `guest/`, create `exec-bindings.lisp` with `python3 scripts/medley-bindings.py probe` (2,640 bytes, SHA-256 `668f3561952c3e59806b4fe824f1e1a32ad15e9dfd7099111cd48bf28aa3be56`). Do not overwrite files from another session.
2. Use harness `type` to send `(with-open-file (s "{UNIX}/state/exec-bindings.lisp") (eval (read s)))`, then harness `key SESSION Return`, exactly as recorded (intents 1 and 3). The harness focuses the selected host XID; no startup guest click was sent. The balanced wrapper can self-submit; the Return is part of this witness, not a requirement for every form. Early `LOAD` trials used the wrong file readtable and entered the debugger; explicit `READ` uses the active XCL reader. The probe reads tables/functions and writes one fresh file; running it at the prompt adds normal Exec history, but does not change guest bindings.
3. Wait for `:ORACLE-DONE`. Run `python3 scripts/medley-bindings.py check <generation-guest>/exec-bindings.out`; the default locks the canonical JSON to SHA-256 `d497af150cc395e1d4da885b7ad708f5e758c391e82c51b3fe6ee9e3ff2e4a3a`. `--structural-only` verifies envelope/domain and selector checks without pinning all payload values and does not establish the startup profile's binding values. Redirect the canonical JSON into the ignored generation. The raw export was 111,889 bytes, SHA-256 `4148d0b770ed60b6bb0fdfe1fedbf373bbdf632c0c4f75a42e08856d14bf6c6b`. Bytecode addresses are release-specific. Run `python3 -m unittest discover -s tests -p test_medley_bindings.py`; set `MEDLEY_EXEC_BINDINGS_EXPORT` to also validate the real local export.
4. Exercise the UI samples in order if comparing screenshots. Enter `(il:logout)` and use passive harness `wait SESSION` to observe natural exit; immediate `stop` can interrupt a healthy launcher. Use `stop` for cleanup on failure and record the difference. Check the final run record for base integrity and termination. Never reopen a saved private image as the starting state for a startup comparison.

For `T-LOGICAL`, use harness `type` once per line in a fresh guest. Only queue the synthetic local strings below; `EVERY` reports whether each short sequence was accepted. No mapped X alias or interrupt is exercised by queuing codes directly. The last code `13` submits the generated input, and the balanced Lisp wrapper itself was submitted by its closing parenthesis, without an extra X Return.

```lisp
(progn (every #'il::|\\PUTSYSBUF| '(34 97 98 99 100 306 316 88 318 318 34 13)))
(progn (every #'il::|\\PUTSYSBUF| '(34 97 319 98 34 13)))
(progn (every #'il::|\\PUTSYSBUF| '(34 97 98 88 99 88 100 379 339 120 33 381 34 13)))
```

### Follow-up exercises

**Sequence result oracle.** `python3 scripts/medley-bindings.py sequence-plan` emits an ordered JSON list. For each case, submit `queue` via harness `type`, wait for the synthetic evaluation/result prompt, then submit `record` via `type` before moving to the next case. Both balanced wrappers self-submit. The recorder writes the preceding synthetic evaluation's `CL:*` to a disposable `exec-sequences.out`; it does not trace the earlier queue call or individual display operations. Check the closed export with `python3 scripts/medley-bindings.py check-sequences <generation-guest>/exec-sequences.out`; `MEDLEY_EXEC_SEQUENCES_EXPORT` enables the real-export test. The exact source cap boundary is not implied by the successful two-digit or edit-Escape cases. A `C-R` immediately followed by `x` keeps `x`; doubled `C-R` leaves no added character, but the result alone does not prove full-buffer retype.

**Help and interrupt.** In order: type `? PP`, Return; type `(list ?`, Return; finish with ` 42)`; type `"a`, press `ctrl+g`, and capture the `Interrupt which process?` menu while the same input remains visible. Do not choose an interrupt target: hold/release X button 1 at `(300,175)` outside the menu. Type `b"` and Return; the result is `"ab"`, with no Control-G inserted. Then type `(progn (il::addspell 'zzaqalpha 0) (il::addspell 'zzaqbeta 0))`, type `(list 'zzaq`, press `Escape`, and type `?`. Observe the two synthetic completion choices; clear the line with `ctrl+q`. The command description, the function-help diagnostic and the `?=` arglist are not interchangeable. Do not reproduce the command help's wording or assume the dormant successful documentation path is broken in all profiles.

**Text-band pointer.** At a fresh 1222×822 X window, type `"012 aaa bbb ccc` without closing quote. Hold/release red (X1) at `(65,298)`, type `R`; then hold/release yellow (X2) at `(93,298)`, type `Y`. The buffer becomes `"012 Raaa Ybbb ccc` (no closing quote yet). At `(132,298)` hold blue (X3): selected text remains visible in reverse video. Release there: `bbb` plus the adjacent space and first `c` disappear, leaving `"012 Raaa Ycc`. `End` was dispatched after release, before that capture; it is not needed for the source's deletion path. In a fresh session type the same starting buffer, and send each `gesture SESSION 76 298 --button 2 --hold 0.25` with `--key Shift_L`, then `--key Control_L`, then `--key Insert`. After each release the buffer ends respectively in `cccaaa`, `cccaaa` with the original `aaa` removed, and `cccaaabbb`; this is selection and insertion/deletion in TTYIN, not a host clipboard test.

**Popup context and safe cancel.** Type `"abc`, hold button 3 at `(200,245)` on old output, type `m` while held, and capture before/after. The popup disappears, with `m` at the end of the still-open string; move outside to `(500,350)` while held and release there, then close the quote/Return to get `"abcm"`. At the title, hold button 3 at `(100,98)`, move while held to `(165,85)`, dwell, then `(175,85)` to enter the Hardcopy submenu. In this harness, movement used `mouse --phase down` again while button 3 remained held. Move to `(500,350)` while still held and dwell until neither leaf is highlighted; then release there. The post-release capture matches the pre-popup Exec pixels. A prior trial combined moving outside with immediate release and got a guest PDF conversion failure instead; do not use that action as a safe deterministic cancellation and do not print or export as a probe.

## Known unknowns and residual runtime obligations

- `TODO-RUNTIME-NUMERIC-EDGE`: In a synthetic multiline buffer, use edit-line delete to distinguish magnitude 1000 (delete tail) from 1001 (delete line), then append a digit to test saturation. Configured Escape-as-prefix (and triple Escape) is not a stock-profile action; it requires a separate disposable configuration and new oracle. `Scroll_Lock+2` and `Meta_L+2` are not established X aliases of the logical edit prefix.
- `TODO-RUNTIME-LAYER-TRACE`: Trace display redraw count/extent for doubled `C-R`, and force a terminal reader failure/abort then compare cursor, saved window hooks and buffer reuse across unwind. Sampled `Ctrl+G` proves one interrupt-versus-input distinction; X key repeat rate, drops and other interrupt qualifiers remain outside that witness. The TTYIN read-path tests do not establish the full reader grammar or the callable historical API.
- `TODO-RUNTIME-POINTER-EDGES`: In a disposable two-line buffer with distinct words, exercise Shift+Ctrl move on a guest-reachable chord, red/blue extension and overlapping destination, and corner/occluded bands against caret/text/redisplay traces. The single-key gesture tool cannot attest a Shift+Ctrl combination; an ignored guest transition or missing X mapping is not evidence that the TTYIN source branch is dead. Hardcopy command effects and other output services were not tested; only display, cancellation and the failed conversion diagnostic were observed.
- `TODO-RUNTIME-HELP-BACKEND`: `T-HELP` distinguishes all four tested entry scenarios but did not produce a successful documentation view for `LIST`. With a known locally installed topic, compare its documentation result to the captured failure and verify the resumed input. Chooser target selection and debugger consequences are outside the harmless dismissal test.

## Artifact identities and runtime provenance

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` | 183,306,570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `medley/loadups/full.sysout` | 11,510,272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `maiko/linux.x86_64/ldex` | 1,285,520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| `medley/greetfiles/MEDLEYDIR-INIT.LCOM` | 2,489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |

Observed 2026-12-13 UTC, session `exec-binding-oracle-t132`, generation `000004-23ac9d526b2d`, X window `2097153` `Medley`, `1222×822` at `(0,0)`, Xvfb root `1280×960×24`. Bubblewrap 0.12.0 isolated user, PID, IPC, network and hostname, bound release inputs read-only, and exposed only private guest state for writes. The X server required a cookie, no TCP and no MIT-SHM, with XTEST advertised. Linux x86-64 kernel 7.3.0, Python 3.14.8, Xvfb 21.1.24, xdotool 4.20260303.1, xdpyinfo 1.4.0, ImageMagick 7.1.2-35. Launcher SHA-256 `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`; generation start harness `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`; action sidecars record action/capture harness identities.

All captures are raw and ignored; no display pixels are published without a specific review of visible branding and screen content. The local capture order was fresh prompt, export, Alt/insertion, held right popup and outside release, arrow editing, `?=` help and completion, then the inconclusive numeric trial. Examples sufficient to recognize witness states:

| Capture | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | --- | --- |
| `0001-startup.png` | `dcd53043f7b1694f41f7e4d1c520eea7d266db0aaa7be6e851c949e9b4172aba` | `de4dcdbafec0da1ad8e8a022a2a6d3eb3c2370f477470a714335f36d20cddedd` |
| `0003-edit-submit.png` | `08f1a651f5a2645692a8086417b366fa360ebb65636f96793c8b12071fbf4cd2` | `7512f1e775827c667ba928e7d688be05bfed53a78283d4d0cdc7b29ea5d6707a` |
| `0004-menu.png` | `0cbc65d39b456348cc298b5b49ccd465254b683efe1df30d4d71a57d435cd486` | `a8bde0543934a768c0fd24c7d9b348957ca0097deb506dd937053a9c785494f4` |
| `0005-arrows.png` | `7f5ddcad6e9883576db3dda0d3cd7eb05cec8ba41b1b47fac847519be935e66d` | `4e3aedc78048f91e69f75dea26286eeab386d99407431f648167fb94bfbb1bb3` |
| `0006-arglist.png` | `cf25aece16d37394524d64ae1d9ac07999874d0d37ff9f0ee88738a41a3b9eb1` | `5fc3e39cb64dc220e7ef578c7b94ee622f148aa3cd6963e0ea12b4734e37c099` |
| `0007-numeric.png` | `923402dab132dcddb5d83379a06c465dfb5d17ade482c617f73228c47b0218b7` | `cd78b8bd447f75e7f007c3d4d3defac66a061fefebe780c587853a303898bc88` |

This generation ended after `(il:logout)` with natural launcher exit 0, Xvfb teardown exit 0, no escalation, `forced_stop=false` and `state_may_be_incomplete=false`. Direct guest status was not observed. The base hash did not change; private `lisp.virtualmem` is 11,776,512 bytes, SHA-256 `deb376edfbef9c5b53005994949f0dd099627c0d15deb4a27e8e49db4e17ece3`. An output file is not proof of guest-save or reopened persistence. Earlier setup generations used host termination after failed exploratory forms or natural exit; none is the `T-BINDINGS` witness. Raw captures, fixture dumps, logs and private sysouts stay ignored.

Repeat generation `000005-b374a312903a` returned byte-identical raw export and canonical fingerprint after completion. Its negative X alias probe typed `"abcd`, sent `Meta_L+2` then Left, typed `X`, sent Right twice, then closed quote and sent Return: visible `"abcdX2"` in `0001-metal-numeric.png` (PNG `093474d5894b75a47dcc884537676beb9b3bb8e75ad1e4ded61b70fd678fa156`, RGB8 `41266f5253e8f785d03de289e89056cc1edf9c89cbf793d34496309d0c16ece0`). Logical probe generation `000006-82dca10e0df1` used only the three `T-LOGICAL` `type` calls, then captured `0001-logical-prefix.png` (PNG `90ec177f136679ace6e724a9501b4ed21616a14452bf0da425d46f478bef1356`, RGB8 `2fa42e0e09f4cf2976da94cee58320e50cc961b0909c460dec160f1cdce10077`). Both used the same harness snapshot and X geometry; both exited naturally after `(il:logout)` with launcher and Xvfb status 0, no forced stop, no incomplete-state flag and unchanged base hash. Their private `lisp.virtualmem` respectively had 11,776,512 bytes, SHA-256 `2645cc484d5bd0b0f7cdff30339c19ec33aed79cb28a9bf18634e0e35709a159`, and 11,548,672 bytes, SHA-256 `872527191ff59283c3a8b269661ecfbcb0a4c74bb7202e8b1627bf2012a9dbe1`; no guest persistence verification was performed.

### Follow-up run identities

The fresh runs below used the same base/greet/VM artifacts and X window geometry. Each ended after `(il:logout)` and passive `wait`, with launcher and Xvfb exit 0, natural wrapper exit (no direct guest status), no escalation, `forced_stop=false`, `state_may_be_incomplete=false`, and unchanged base hash. Private output was not reopened or verified as persistence.

| Session | Generation | Start/action harness snapshots | Private `lisp.virtualmem` bytes / SHA-256 |
| --- | --- | --- | --- |
| `exec-close-keys-t132` | `000001-a7ba3b2c3263` | A / B | 11,549,696 / `73c58687082be6f7c377df1f607b1b790cd4cabd4f2f540290349a53aa855f3b` |
| `exec-close-mouse-t132` | `000001-798b2526125e` | A / A,B | 11,575,296 / `a496322b7df80254c25cfaed09bcb95561bd18f4510b7b35de86bb4a9839dbf1` |
| `exec-close-help-t132` | `000001-744209b8fd7a` | A / A,B | 11,579,904 / `a9d0c601a13ca8dafe7fa07a77c76182fa4f46f38a7ec6bc376de83168e44a85` |
| `exec-close-chords-t132` | `000001-7e5dd4acbfcb` | B / B | 11,575,296 / `45b13a64d38ce007d28350f25d9c83d0888c08e7add6cca19cdd05ef943833b1` |
| `exec-close-menu-t132` | `000001-0265890396cb` | C / C | 11,548,672 / `dd55a9ed491137c457e15d296c4d788e9934c417f58409a7b25a522822cf6701` |

Harness SHA-256 values: A `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`, B `98e925e2b11060686683a2f20b2f5d6894d75cfe282cf023f39b3dfd836629e1`, C `6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a`. A concurrent harness revision explains the mixed start/action identities; never replace the per-action or per-capture identity with the start-run hash. The chord run used B's successful ordered mouseup/keyup, not a claim about later signal cleanup. The 217-byte `exec-sequences.out` has SHA-256 `1f01017451111907c2fff8de39165196b1d71ee20ff650a61071a6683c048c0c`.

Local evidence captures (raw/ignored; captions identify private witnesses, no pixels published):

| Session suffix / capture / harness | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | --- | --- |
| `keys` / `0002-shift-left.png` / B | `2b83ffbe602b948aa93c15f9c3107c27ebd24eec6ab9f43befb7f418f99702be` | `853c560f8615c4c07089ec1aabe7572ed437d6971d46af18b0a60801ca3654bd` |
| `mouse` / `0002-red.png` / A | `53c24a7b61024a31897ae40706b325dec1a36345833513f34e9d8cc98031d610` | `caabcf7a66a95ae9db03ae383851f394206125f37be1d659922fce90b01793ef` |
| `mouse` / `0003-yellow.png` / A | `f174c13a3fb0f65a3553472111baca583197146573722e88d00c71c71c803015` | `d07610b828301317e7103e06c2a8df56d6abaf720f9acd1432e42ee1a2f6676f` |
| `mouse` / `0004-blue-held.png` / A | `3e593fede494bee6390360ab8f3adb5e91dc28c0e092209d8ce0ccbdea84b0b8` | `70d943aac25d1b2246509612a13c8750d0e09cd26b07cc0cdd12910fd783ee0e` |
| `mouse` / `0005-blue-release.png` / A | `4ad44480fed94a128c1fd11a4c0579e1110b04ae20528e8c02fbc4f6c6d06cb6` | `480e2484ea40c2b545a9705fcf968661920d56274372a6de538af77dd6a72359` |
| `chords` / `0001-shift-middle.png` / B | `b055a2aa51a747f04de85340756f7a336ab7f2b8dd5858ee952e6535343bb3e6` | `281feb139b4e85db8d0510140c1c74bfef7d742309b55250691aa1b0a690b990` |
| `chords` / `0002-ctrl-middle.png` / B | `0b75451a735c908f8270b07b9e34d44c75a5439715d3d92026bc1cbf412ca587` | `e1ca3f793833a599c48310587fa5190e33fb674222962a316ac105583cb28f3c` |
| `chords` / `0003-insert-middle.png` / B | `f427bc7c11be3441d27743429d438cdce87935313ddf8485bccb48b1635cc88d` | `6312b244d3840d649788c8ed8b2cf56a65a321c3092d1e590023bca547e1c666` |
| `chords` / `0005-old-output-key.png` (conversion failure visible) / B | `de280162814eb7c6fe874aaedcedd5087002e4d589b049cdef937706a3ad780f` | `67b6569df8b2450de5d9d99522ab0617af94e67c7c375bf181e503219f41ee8c` |
| `help` / `0001-command-help.png` / A | `c1a95f230f6354d6329e4609f870e0810fc43924ba063955cd33ad983083a90d` | `20fe6231a1ef6691c4e61a352e8d5e1f963079a270c6d91dc95cc66d2e639514` |
| `help` / `0002-function-help.png` / A | `05ed8edd0ed79a7e142186ea965973ee4399adb289d90c592026616b9e88b275` | `81eb14e27cce0985b7ddde98ba501cb3ded7e0a627bbe26784f26a2cfe2cec31` |
| `help` / `0003-global-help.png` / A | `198faa8243687f2fd402740b68bd80e1fbc317adf0212f0e75283ea5fdca4111` | `5ce69b67a1d626961676975292bd9a1a0e23e161d02f8294d987dc437e37d7a6` |
| `help` / `0004-interrupt-return.png` / A | `f2415220c9d2de8950e73ad3a3cd47614dabaf8f7a2100df550417e51a34865a` | `5b48a04842a351ef6f638119cd20da4eea1eeca0dd292d094c8cea11eff6e241` |
| `help` / `0005-completion.png` / B | `a160bf7c98e21d63b0534bebc4af16edad565f473d0fb936041fb1fe7a2149fb` | `bb2e7e19c54334ef2da60f6ac500068fb920aaa0db9d7aa1be6efe46e31d13a8` |
| `menu` / `0001-old-output-menu.png` / C | `9ebaff477516b9108a521b708d5bd9ae928ec0c5a5a08f2bbea68ce999478a65` | `c155efa022f1c2d399b05c8ade8bb7a267e045539f9cca68138b191c0722cd9a` |
| `menu` / `0002-key-while-held.png` / C | `21b6fcb858f7b1dc1d7d2be49d6b9be1f0900d6a7b62a5a9915f81130d0aa2e8` | `fa4b72a57b20ca3cb629da283cc2eee828200733c91acffe544680db0ecc875f` |
| `menu` / `0004-hardcopy.png` / C | `2fb0871b1eeb1f95b290e8c96b082834b5d207cfe3aba8ea7c23d46dc533714a` | `646531c75713a6f14b92bacdc352e9986e0942b64b6980814a9df2c23d3e2564` |
| `menu` / `0005-hardcopy-outside-held.png` / C | `45c86f9262afdb6c01f3d014b17dccbc226e9a15dbe56509c1dfa2c678e51be9` | `25eb378c974acfe2a8e6b879167c8c50fbe9aac0df474770cb53bf6f26646309` |
| `menu` / `0003-post-menu.png` and `0006-hardcopy-release.png` / C | `08a6a614480aa5dfd486d0957f20cac6132fdd1da8c599abc45ff8a58354bd96` | `8ee3fea4789db1ab0bee079e4dd8e4c42d51d580e49d84fa29474ce774e7f4a2` |

## Primary sources

- [Full Linux release][release]. Medley source pin `635f9f8fa16766529d24b1d09987369b2bdfcc57`; Maiko `9259716e9a797fefcdb59b6418b00f434c48dc40`.
- The historical [Executive chapter][irm] describes balanced input without Return, read-time editing, and numeric edit arguments. Treat its keyboard names as documentary evidence distinct from the modern runtime map. The similarly named [DInfo chapter][dinfo] describes an older editor/LISPX history path, not startup XCL. Last verified: 2026-12-13.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[exec-window]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L104-L135
[exec-read]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L610-L657
[exec-line]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L475-L552
[exec-eval]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L266-L320
[tt]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/TTYIN
[atbl]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/ATBL
[llkey]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LLKEY#L835-L975
[irq]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/AINTERRUPT#L434-L460
[proc]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PROC#L814-L884
[win]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW
[window-menu]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L688-L728
[menu]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/MENU
[modern]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/MODERNIZE#L219-L310
[mouse-wait]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/TTYIN#L3546-L3622
[mouse-body]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/TTYIN#L4885-L5078
[xkeymap]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/XKeymap.h
[initkbd]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/initkbd.c
[xevent]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xwinman.c
[irm]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/medley-irm/13-EXECUTIVE.TEDIT
[dinfo]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/dinfo/CHAPEXEC.TEDIT
