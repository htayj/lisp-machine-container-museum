---
type: Historical Article
title: Formatting, spelling, and text production utilities
description: A release-bounded guide to FORMAT, FQUERY, grinders, dribbling, spelling, Bolio, Sage, fonts, and editor-side text production on the MIT and Symbolics Lisp machines.
tags: [lisp-machine, mit-cadr, lm-3, genera, format, spelling, bolio, sage, fonts]
timestamp: 2026-12-06T15:59:38-05:00
---

# Formatting, spelling, and text production utilities

Text production on the Lisp Machine was a stack, not one program. At its lower
levels, `FORMAT` rendered values, `FQUERY` asked structured questions, the
grinder laid out Lisp forms, and dribbling captured a listener session. ZWEI
then supplied filling, comment formatting, font or character-style operations,
and spelling correction. At the document level, MIT material used Bolio source
and XGP or Press output, while Genera shipped Sage-backed screen and printer
formatting, a documentation database, and command tables for documentation,
fonts, and spelling.

That stack did not grow monotonically. The maintained LM-3 System 303 source
adds a general `FQUERY`, a local spelling checker, a wider grinder, and the
`FORMAT:OUTPUT` mini-language to the public System 46 baseline. Genera 8.5 has
a presentation-aware `FQUERY`, a much richer Zmacs speller, character styles,
and Sage, but drops some LM-3 `FQUERY` options and some of the maintained
grinder's special-form handlers. The old Bolio mode survives in Genera as a
recognizable compatibility mode even though its historical font-key setup is
commented out. A System 303-0 probe found the case-conversion and indentation handlers registered in the band, matching the maintained `FORMAT` source.

## Evidence boundary and meaning of “complete”

| System | Inspected release | What establishes behavior here |
| --- | --- | --- |
| MIT CADR | Public System 46 source at Git revision `8e978d7d1704096a63edd4386a3b8326a2e584af` | Source definitions and contemporary manual source. |
| LM-3 | Maintained System 303 source at Fossil check-in `4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91`, tag `system-303`; System 303-0 load band | Current files at that check-in, retained historical file versions, public manual source, an isolated formatter probe, and a [Zmacs spelling session](#system-303-spelling-runtime). |
| Symbolics Genera | Genera 8.5 purchased archive, `og2/sys.sct`, plus locally extracted Help and the stock `Genera-8-5.vlod` | Licensed source and Help establish the inventories. [Two stock Genera boots](#runtime-observations-in-stock-genera-85) establish the exercised formatting, spelling, and font-entry behavior. |

“Complete” below has an explicit grain. For `FORMAT`, it means the directives
registered by the selected core implementation file, plus named directives
registered in that same file. For `FQUERY`, it means all accepted keyword
options and the standard wrappers. For the grinder, it means public entry
points and the complete built-in special-layout registration table, not every
private layout function. For ZWEI and CP, it means every literal command
registration in the identified command tables and source files. Genera Sage
is extensible by book designs and loaded records, so the markup inventory is
the complete *basic palette exposed by the shipped Zmacs Help record*, not a
claim that no site or document can define another directive.

The System 303 `FORMAT` inventory distinguishes the current component file
from the loaded System 303-0 band wherever those two artifacts disagree.

The source, manual, extracted-Help, and runtime evidence classes remain
separate. In particular, a docstring can describe a directive whose handler is
not present in the selected source, and a source definition does not prove that
an optional system was loaded in a particular world.

## `FORMAT`: a language inside output

All three lines accept a destination and a control argument followed by data.
`NIL` as destination builds a string, `T` means the standard output stream, and
a stream receives output directly. System 46 and System 303 also accept a
string as destination and append into it. Their Zetalisp implementations accept
a string, symbol, or a list that intermixes literal strings with directive
forms; an undefined list directive is evaluated. Genera's `ZL:FORMAT` first
checks that its control argument is a string. Its inherited docstring still
says that lists work, but the actual entry point rejects them. That is a
source-visible documentation defect, not a compatibility feature.

The common parameter grammar is decimal integers, comma-separated omitted or
present parameters, `V` for a parameter taken from the next argument, `#` for
the number of remaining arguments, and a quoted character for a character
value. Colon and at-sign modify directive semantics. Genera additionally parses
a leading minus sign on numeric parameters.

### Core directive inventory

The following table groups the complete built-in registrations rather than
repeating matching end delimiters as separate features. “ZL” and “CL” in the
Genera row describe the same engine under its two syntax modes.

| Family | System 46 | LM-3 System 303 | Genera 8.5 |
| --- | --- | --- | --- |
| Object and character output | `~A`, `~S`, `~C`; `~Q` calls a function supplied as an argument | `~A`, `~S`, `~C`, obsolete-compatible `~Q`; named `LOZENGED-CHAR`, `LOZENGED-CHARACTER`, and `LOZENGED-STRING` | `~A`, `~S`, `~C`, `~W`, obsolete-compatible `~Q`, and a legacy lozenged-object control; `~W` uses the pretty printer and its flags alter pretty/level/length behavior |
| Integers and radix | `~D`, `~O`, and `~nR`; no built-in binary or hexadecimal directive | `~D`, `~O`, `~B`, `~X`, and `~nR` | `~D`, `~O`, `~B`, `~R`; `~X` is hexadecimal in CL mode but repeats spaces in ZL mode |
| Floating point | `~F`, `~E` | `~F`, `~E`, hybrid `~G`, and `~$` | `~F`, `~E`, `~$`; `~G` is general floating-point output in CL mode and an argument jump in ZL mode |
| English and Roman forms | `~R` selects cardinal, ordinal, new Roman, old Roman, or an explicit radix | Same | Same, plus the named grammatical helpers listed below |
| Layout and effectors | `~T`, `~%`, `~&`, `~X` for spaces, `~~`, `~\|`, and tilde-newline whitespace control | `~T`, `~%`, `~&`, `~~`, `~\|`, and tilde-newline; `~X` has become hexadecimal | `~T`, `~%`, `~&`, `~~`, `~\|`, tilde-newline, pretty-printer indentation `~I`, and pretty-printer newline `~_` |
| Argument movement and termination | `~*`, old absolute jump `~G`, and `~^` | `~*` including `~n@*` absolute movement, hybrid `~G`, and `~^` | `~*`, `~^`; ZL `~G` retains the old absolute jump |
| Plural and indirect operations | `~P` and `~Q`; no `~?` | `~P`, `~Q`, and indirect `~?` | `~P`, `~Q`, indirect `~?`, and ANSI-style `~/function/` |
| Compound controls | selection `~[...~]`, iteration `~{...~}`, justification `~<...~>`, and clause delimiter `~;` | The same, plus case conversion `~(...~)` and non-ASCII indentation delimiters in the current component and System 303-0 dispatch | The same, plus case conversion `~(...~)`, a non-ASCII indentation delimiter pair, a legacy upcase-one-object control, and character-style delimiters |

System 46's `~G` means “go to argument,” while `~X` means spaces. System 303
is transitional: `~X` is hexadecimal and `~@*` is the general absolute
movement operation, but `~G` still performs a jump when its first parameter is
an integer from zero through three; otherwise it performs general
floating-point formatting. Genera resolves the collision through the dynamic
syntax mode: its ZL branch keeps old `G`/`X`, while its CL branch gives them the
Common Lisp floating/hexadecimal meanings.

The System 303 `FORMAT` docstring describes case conversion and two non-ASCII indentation controls. The pinned current component installs all three handlers in lowercase `defprop` forms at lines 1331, 1400 and 1415. The retained `format.lisp.208` also contains the registrations. The runtime probe below found the three functions in the loaded dispatch and exercised all four case variants. The visible effect of the indentation delimiters remains untested. [Pinned current component](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=io%2Fformat.lisp)

### Named and extensible directives

System 46 already parses a long directive name delimited by backslashes, even
though its core file defines no named convenience family comparable to later
releases. System 303's core named directives are:

- `LOZENGED-CHAR` and `LOZENGED-CHARACTER`, which show a character in the
  Lisp-machine lozenge notation;
- `LOZENGED-STRING`;
- `TIME-INTERVAL`, `DATIME`, `TIME`, and `DATE`.

Genera exposes `DEFFORMAT` as a definition type and supports ANSI-style
`~/function/`. The core file also registers these English helpers:

- `HAS-HAVE`, `IS-ARE`, and `WAS-WERE`;
- `THIS-THESE`, `THAT-THOSE`, `IT-THEM`, `IT-THEY`, and `ITS-THEIR`;
- `PLURALIZE`, `A-OR-AN`, and `QUOTED-STRING`.

Its character-style region uses source control characters corresponding to a
Control-P opener and Control-Q closer. A parameter can be `I`, `B`, `P`, or
`R` for italic, bold, bold-italic, or roman; it can instead be a face symbol or
a full character-style value. The colon modifier also binds line height. This
is rendering metadata carried by “fat” characters and output streams, not a
vector-font facility.

Because `DEFFORMAT` and property registration are extension mechanisms, an
application can add directives after the core loads. For example, the LM-3
Zmail tree registers an `ARROW` directive. The table above deliberately means
“complete core language,” not “every directive any loadable application could
have installed into a running world.”

### `FORMAT:OUTPUT` in maintained LM-3

System 303 also contains a small output-composition language in
`io1/output.lisp`, documented alongside `FORMAT`. Its complete public surface
in the selected source/manual pair is:

| Operation | Role |
| --- | --- |
| `FORMAT:OUTPUT` | Establish an output stream and interpret a sequence of literal strings and output forms. |
| `FORMAT:OUTFMT` | Use the already established output context. |
| `FORMAT:ONUM` | Print an integer with radix, minimum-width, padding, sign, comma, and tab-period controls. |
| `FORMAT:OFLOAT` | Print a float with digit count, exponential choice, width, and padding controls. |
| `FORMAT:OSTRING` | Print a string with width, padding, tab period, and right-justification. |
| `FORMAT:OPRINT` | The object-printing counterpart to `OSTRING`. |
| `FORMAT:OCHAR` | Print a character with style, top-character explanation, width, and padding controls. |
| `FORMAT:TAB` | Advance to a column, optionally breaking the line, in character or other requested units. |
| `FORMAT:PAD` | Run a body, collect its pieces, and pad the combined result to a requested field. |
| `FORMAT:PLURAL` | Choose a supplied singular or plural string from a number. |
| `FORMAT:BREAKLINE` | Collect output and conditionally break before emitting it. |
| `FORMAT:PRINT-LIST` | Lay out list elements without allowing a separator to lap over a line boundary. |

`FORMAT-MACRO` is a compile-time optimizer for literal controls. When it cannot
safely expand a control, it falls back to a normal `FORMAT` call; it is not a
second formatting language.

## `FQUERY`: structured questions

No definition of `FQUERY` occurs in the selected System 46 source. That release
does have two narrower interfaces:

- `Y-OR-N-P` reads one character. `Y`, `y`, `T`, `t`, or Space means yes;
  `N`, `n`, or Rubout means no. Invalid input repeats the message and asks for
  Y or N.
- `YES-OR-NO-P` reads a line, removes surrounding spaces, tabs, periods, and
  double quotes, ignores case, and accepts only `YES` or `NO`.

Both functions contain a temporary compatibility branch that recognizes an
older message/stream argument order. This implementation detail is easy to
miss when reading only later manuals.

### System 303 option inventory

The complete accepted keyword surface of the maintained `FQUERY` is:

| Option | Effect |
| --- | --- |
| `:MAKE-COMPLETE` | Ask a capable stream to complete the interaction after a choice. |
| `:TYPE` | Select `:TYI`, `:READLINE`, or `:MINI-BUFFER-OR-READLINE`. |
| `:CHOICES` | Supply `:ANY` or choice entries that map input items to a return value and optional echo text. |
| `:STREAM` | Select a stream; a non-stream symbol or list expression is evaluated. The default is query I/O. |
| `:BEEP`, `:CLEAR-INPUT`, `:FRESH-LINE` | Control setup and retry presentation. |
| `:CONDITION` | Signal a condition before asking and accept a handler-provided new value. |
| `:LIST-CHOICES` | Print the choices after the prompt. |
| `:HELP-FUNCTION` | Handle Help with the stream, choices, and selected type implementation. |
| `:DEFAULT-VALUE` | Value returned by a timeout/default event. |
| `:TIMEOUT` | Timeout interval in sixtieths of a second, gated by `*ALLOW-FQUERY-TIMEOUTS*`. |

`:SELECT` is accepted but explicitly marked no longer used.
`:SIGNAL-CONDITION` is accepted by the decoder but has no independent effect in
the selected source. The public `query.text` manual describes the older core
options and omits `:DEFAULT-VALUE`, `:TIMEOUT`, and the timeout wrappers; those
features are established by source, not by that manual page.

Standard one-character choices add Hand-Up as yes and Hand-Down as no, alongside
`Y`/`T`/Space and `N`/Rubout. The wrappers are `Y-OR-N-P`, `YES-OR-NO-P`,
`Y-OR-N-P-WITH-TIMEOUT`, and `YES-OR-NO-P-WITH-TIMEOUT`.

### Genera option inventory

Genera's complete keyword surface is:

| Option | Effect |
| --- | --- |
| `:MAKE-COMPLETE`, `:CHOICES`, `:BEEP`, `:CLEAR-INPUT`, `:FRESH-LINE`, `:LIST-CHOICES`, `:HELP-FUNCTION`, `:STREAM` | The corresponding core interaction controls. |
| `:TYPE` | `:TYI` or `:READLINE`; the LM-3 minibuffer-or-readline value is absent. |
| `:SELECT` | Select or notify the relevant query window and restore the previous selection afterward. |
| `:NO-INPUT-SAVE` | Keep a response out of input history. |
| `:STATUS` | Permit a status result from character input. |
| `:SIGNAL-CONDITION` | Signal `FQUERY` and accept a handler-provided choice. |

Genera removes the maintained LM-3 timeout and default-value options. It adds
Dynamic Windows integration: choices have a presentation type, can be clicked,
and readline choices use completion suggestions. A stream can redirect the
interaction through its `:FQUERY-STREAM` operation. The one-character defaults
retain `Y`/`T`/Space and `N`/Rubout but not LM-3's hand gestures.
`YES-OR-NO-P` requests line input with `:NO-INPUT-SAVE T`.

This is a clear case where “later” does not mean “strict superset.” Genera's
interface is richer on a presentation-aware display but lacks the timeout API
present in the maintained LM-3 line.

## The Lisp grinder

The grinder is a layout engine for Lisp objects and definitions. It first tries
compact output, measures whether a form fits, and falls back through normal,
miser, or vertical layouts. It recognizes selected operators so, for example,
a `DEFUN`, `COND`, `LET`, or `DO` is laid out structurally instead of as an
undifferentiated list.

The public entry points across the inspected files are `GRIND-TOP-LEVEL`,
`GRINDEF`, and `GRIND-1`. `GRINDEF` prints one or more named definitions; in
System 46, invoking it without names repeats the previous request. System 303
and Genera define it as a macro and avoid allowing a malformed previous list to
poison later calls. ZWEI exposes `Grind Definition` and `Grind Expression` as
named commands; the latter evaluates a minibuffer form and inserts its ground
result, so it is not safe on untrusted input.

### Complete special-layout registrations

| Release | Forms with built-in grinder handlers |
| --- | --- |
| System 46 | `QUOTE`; `DEFUN`, `MACRO`, `DEFMACRO`, `DEFMETHOD`; `LAMBDA`; `PROG`; `DO`, `DO-NAMED`; `COND`; `SETQ`; `AND`, `OR`; `LET`; `TRACE`; lambda composition; backquote constructors `XR-BQ-CONS`, `XR-BQ-LIST`, `XR-BQ-LIST*`, `XR-BQ-APPEND`, and `XR-BQ-NCONC`, plus the four internal comma forms. |
| LM-3 System 303 | All applicable System 46 forms, plus `DEFSELECT`, `FUNCTION`, `DEFSUBST`, `NAMED-LAMBDA`, `SUBST`, `NAMED-SUBST`, `CLI:SUBST`, `PROG*`, `PROGV`, `PROGW`, `DO*`, `DO*-NAMED`, `PSETQ`, `LET*`, `COMPILER-LET`, and `XR-BQ-VECTOR`. |
| Genera 8.5 | `QUOTE`; `DEFUN`, `MACRO`, `DEFMACRO`, `DEFMETHOD`; `LAMBDA`, `NAMED-LAMBDA`; `PROG`, `PROG*`; `DO`, `DO*`, `DO-NAMED`, `DO*-NAMED`; `COND`; `SETQ`, `PSETQ`; `AND`, `OR`; `LET`, `LET*`, `COMPILER-LET`; `TRACE`; the System 46 backquote and comma families. |

System 303's `GRIND-TOP-LEVEL` adds a selectable layout function and initial
indentation to the older optional argument list. It can inspect encapsulations,
renamings, interpreted definitions, `DEFSELECT`, and arrays. The selected source
also disables its custom array-contents branch after recording an infinite-loop
problem, and states that the old grinder does not understand `*PRINT-CIRCLE*`.
Genera supports compiled and interpreted functions, flavor methods, macro or
special-form expanders, and encapsulation, but its literal registration table
is narrower than maintained LM-3's: the `DEFSELECT`, `FUNCTION`, `DEFSUBST`,
substitution, `PROGV`, and `PROGW` special layouts are absent.

ZWEI's `Format Code` command is related but hazardous to comments: it reads the
form after point, grinds it back into the buffer, and deletes comments. The
operation is undoable. Its old Control-Meta-G binding is commented out in all
three inspected command tables, leaving it as a named command.

## Dribbling a listener session

Dribbling duplicates terminal interaction to a file or editor buffer while a
nested Lisp listener runs. It is closer to a transcript facility than to a VM
snapshot: it records stream traffic and input-editor text, not process memory,
window state, or machine state.

| Release | Public controls and capture boundary |
| --- | --- |
| System 46 | `DRIBBLE-START filename &optional editor-p` enters a nested listener; `DRIBBLE-END` closes it. Standard input and output are wrapped. Output is duplicated, and accepted rubout-handler input is copied after editing. |
| LM-3 System 303 | `DRIBBLE pathname-or-NIL` starts or stops; `DRIBBLE-START` wraps standard input/output; `DRIBBLE-ALL` wraps terminal I/O so queries and break loops are also included; `DRIBBLE-END` exits. Stream safety checks, forced output, and a returned truename are added. |
| Genera 8.5 | `INSIDE-DRIBBLE?`, `DRIBBLE-START pathname &optional editor-p concatenate-p debugger-p`, and `DRIBBLE-END`. The Common Lisp `DRIBBLE` wrapper starts when given a pathname and ends when passed none. |

Genera refuses nested recording, defaults the pathname to text, and labels its
nested loop “Dribbling Lisp Listener.” It binds standard input, standard output,
error output, query I/O, and trace output to the transcript stream, and can also
include debugger I/O. Its stream understands input-editor replacement and
presentation output. `concatenate-p` is passed to the editor-buffer stream; the
ordinary file branch uses the file-opening behavior shown in source, so this
page does not generalize that flag into an undocumented file-append promise.

Genera has no literal `DRIBBLE-ALL` counterpart in the selected source. Its
default start operation instead captures more named streams directly than the
older `DRIBBLE-START` did.

## Spelling correction

### System 46: no shipped spell subsystem in the selected tree

An exact source search found no spelling or Ispell subsystem in the selected
System 46 tree. This is a bounded negative result: it says the public snapshot
does not contain the later facility, not that no MIT Lisp Machine site ever ran
a spelling program.

### Maintained LM-3: local Ispell behind two ZWEI commands

System 303 loads `NEW-ISPELL` as the ZWEI interface and defines the optional
`ISPELL` system as the local checker in `spell-check.lisp`. The active command
surface is small:

| Command | Binding | Behavior |
| --- | --- | --- |
| `Correct Word Spelling` | Meta-$ | Check the word immediately around point; automatically replace when there is exactly one near match. |
| `Correct Spelling` | Meta-X only in the selected command table | Check the active region, or the whole buffer when there is no mark. |

If the checker is absent, the source attempts to offer to load the optional
system, defaulting to yes. The timeout argument is 7,200 sixtieths of a
second, or two minutes. The local checker seeks a root in
a hash-table dictionary after single wrong-letter, extra-letter,
missing-letter, and adjacent-transposition permutations, returning at most ten
variants. Dictionary flags are `V`, `N`, `X`, `H`, `Y`, `G`, `J`, `D`, `T`,
`R`, `Z`, `S`, `P`, and `M`; they enable families such as adjectival,
nominal, ordinal, adverbial, participial, past-tense, comparative,
superlative, plural, possessive, and related endings.

The chooser displays at most nine numbered entries, `R` for a typed
replacement, and Space to accept the questioned word. A digit equal to the
count left the choices open in the one-, two-, and nine-candidate trials.
At ten candidates, the tested digit keys and `R` caused a numeric type trap.
Space still accepted the word at ten.

The older `ispell.lisp` remains in the tree and talks to a Chaosnet `ISPELL`
server. It is historical/dormant relative to `NEW-ISPELL` plus the current
system declaration. A comment in `spell-check.lisp` still advertises a second
Meta-Roman-1 route for region or buffer checking, but the selected command table
binds only Meta-$; `Correct Spelling` remains a named command. This is another
manual/comment-to-current-table disagreement.

The source-advertised programming interface is `SPELL-WORD`, `SPELL-CHECK`,
`WORD-OK-P`, and `WORD-IN-DICTIONARY-P`, with `ZWEI:SPELL-WORD` linked to the
local implementation.

#### System 303 spelling runtime

The distribution band reached `ZWEI::COM-CORRECT-WORD-SPELLING` from
Meta-$ in Zmacs Lisp mode. In the CADR Xvfb harness, System E
(host `F1` then `e`) selected the scratch editor and host
`Alt+Shift+4` invoked the spelling command. The Listener read that chord as
decimal 4,194,340, with character code 36 (`$`) and modifier bits 2
(Meta). Looking up the observed character in `ZWEI::*STANDARD-COMTAB*`
returned `ZWEI::COM-CORRECT-WORD-SPELLING`. The cold band already had
the editor command, but the listener reported `ZWEI:SPELL-WORD` unbound.
The command trapped on the undefined `ZWEI::Y-OR-N-P-WITH-TIMEOUT`.
Answering `Y` to the debugger's offer to use
`FORMAT::Y-OR-N-P-WITH-TIMEOUT` reached the editor's load question,
which displayed a two-minute default of yes.

Accepting that question first reached the local FILE login, then failed
because the band's `SYS:` still pointed at `AMS-BRIDGE-1`. After returning
to the Listener and loading the site's supplied `usite/sys.translations`
from `LOCAL-BRIDGE` with raw lowercase pathname components, a repeat of
the same Zmacs command and debugger recovery read `SYS:SYS;SYSDCL LISP`
over the local bridge. The ordinary load then failed because the private
source tree lacked `SYS:ZWEI;SPELL-CHECK QFASL`. The native Listener
command `(make-system :ispell :compile :noconfirm)` then compiled and loaded
the checker. The probe answered `N` to the default dictionary initialization
so it could install only synthetic roots. All correction attempts after setup
used the regular editor commands and the compiled checker.

##### Fixture and observed transitions

The input `roots.text` was a 110-byte ASCII file with one uppercase root
per LF-terminated line and no flags. In order it contained `AZXQ`,
`AZVQ`, `BZVQ`, the nine letters A through I followed by `JXN`, and the
ten letters A through J followed by `VXP`. Its SHA-256 was
`ea567f890e1b58c3b1a587aa210edd4886ee49b6a5d1547d3f57bf6de8bf645a`.
The file lived in the private FILE root. The Listener installed it using the
checker’s own text loader and dictionary builder.

```lisp
(when (spell::make-word-list
        (fs:make-pathname :host "LOCAL-BRIDGE"
                          :raw-directory (list "spellfixture")
                          :raw-name "roots" :raw-type "text"))
  (spell::make-dictionary)
  (spell::add-dictionary))
```

The Listener reported 22 loaded roots. A separate call to
`ZWEI:SPELL-WORD` for each lowercase query yielded the lists below, in
returned order. Each editor trial started by clearing the scratch buffer
with Control-X H and Control-W, then typing the query without a trailing
Return. Meta-$ checked the word at point. For the singleton scan, Control-X H
marked the buffer and Meta-X `Correct Spelling` followed by Return invoked the
scan. None of the buffer edits were saved.

| Query | Returned candidates, in order | Editor inputs and observed result |
| --- | --- | --- |
| `qzxq` | `azxq` | Meta-$ replaced the word immediately. In a fresh marked-region trial, Meta-X `Correct Spelling` offered `0 azxq`. `1` left the chooser open and `0` replaced the word. |
| `qzvq` | `bzvq`, `azvq` | Meta-$ showed entries 0 and 1 in that order. `2` left the chooser open and `1` replaced the word with `azvq`. |
| `qjxn` | `ijxn`, `hjxn`, `gjxn`, `fjxn`, `ejxn`, `djxn`, `cjxn`, `bjxn`, `ajxn` | Meta-$ showed entries 0 through 8. `9` left the chooser open and `8` replaced the word with `ajxn`. |
| `qvxp` | `jvxp`, `ivxp`, `hvxp`, `gvxp`, `fvxp`, `evxp`, `dvxp`, `cvxp`, `bvxp`, `avxp` | Meta-$ showed entries 0 through 8, ending at `bvxp`. `9` trapped in `<=` in `ZWEI::SELECT-WORD`. In separate repeats, `0` and lowercase `r` trapped at the same comparison. Space closed the chooser and left `qvxp` unchanged. |

At ten, the debugger showed `NIL` where the comparison expected a
number. The Listener separately returned a character for
`(digit-char 9. 10.)` and `NIL` for `(digit-char 10. 10.)`.
Between those error trials, debugger Super-B returned to the editor command
loop before Meta-$ reopened the chooser. The source explains both boundary
effects. The first comparison admits the digit equal to counts 1 through 9,
but the caller checks the index strictly and repeats the lookup. At ten the
upper bound is `NIL`, so reaching that comparison traps before `R` can start
replacement. Space falls below the lower bound and reaches accept.
[Character conversion](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys2/character.lisp)
· [Chooser and caller](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=zwei/new-ispell.lisp)

##### Spelling session provenance

The [CADR Xvfb harness](mit-cadr/cadr-computer-use-harness.md) cold-booted
`formatting-spell-20261206`, generation 1, on 2026-12-06. The distribution
disk was the 269,562,880-byte `disk-sys-303-0.img`, with System 303.0,
ZWEI 129.0 and microcode 323. Base and private start SHA-256 were both
`4e2ddb91e0f71b70fcc80aff1a8484594251f4765d7f94a5b429b64cca136a00`.
The local source archives had no Fossil checkout databases, so both
public-at-start and private-at-copy revision fields report null.
The archive pins, private machine-file hashes, and Nix tool versions match
the [D23 public-archive identity table](compiled-objects-qfasl-relocation-and-unfasl.md#a-complete-ship-inspection-through-the-local-file-bridge).
The private source tree hashes were equal at copy and start.

| Tree | SHA-256 |
| --- | --- |
| System | `d4be27063996748b155ed64c55317fe252db96c3f153de0f9f4fcdda36827ac7` |
| Site | `748caf4149849687e01860aab3e27f5ec15e3259b22595b3c6cb1c03a26a6b4b` |
| Chaos | `d596d67fe8ba1fcb9b6473e2a07dedd9be40730a52cf342dab4d6d976665e13a` |

The locally compiled `spell-check.qfasl` was 31,192 bytes, SHA-256
`7fb4961f64252e77ea5a98531edc7b1c479cf4d696aa882d012761e4f4874a6f`.
Emulator start and execution SHA-256 both equaled
`c1fbc3d7fe0122a9cd76988897f01703030354701db67be360aebd23ad9b946f`.
The execution hash comes from `run.json`. The harness SHA-256 was
`3b11f7a13557a3a95a9da4e566a47b3dc05647d202ac63f11f7a640c1b75e5cd`,
and the host manifest SHA-256 was
`3adae999bbe420182f22adc2499fcc82449a46eaf580a362de9c0e718fa6b37d`.

The private chronological `actions.log` SHA-256 was
`5bbec635c61d0e77ea4a204e640aae2ae8754b3a709d40b99067fed4994298a7`.
The final `run.json` SHA-256 was
`7126231f412d9d006219918609d17c0f22ee54d62ba0d58ce535ccefcf740e67`.
The harness recorded `stopped`, both process exit statuses 0,
`forced_stop=false`, `state_may_be_incomplete=false`, and an unchanged
public base disk. The private disk ended at
`bb16e46ad81decfe1efe691d36b6aa4ce3fd4ffb82474365de3520989d397cb5`.

The following 768 × 963 runtime captures show the boot-path failures and
recovery, chooser states, replacements, and Listener probes. Their raw
frames remain private pending capture-specific publication review.

| Capture | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | --- |
| `0005-normal-offer.png` | `46451505552337e8d1aa8424c5d9475a5c86d94998cc60393a9e8c74f8721458` | `a788225ebd5ef18c4bb67e7ed84d1cf43316bb92a0bfc57cbacf53bd8222cb12` |
| `0006-recovered-offer.png` | `73ebab320a41a43c1cbcf8c76c377cbccb028742ba80153eab3cb85295806a5e` | `0e32bad4ca1ab6a786aff9a1cb4aaa723ebab61e584987df6c294bcbe1ad2757` |
| `0010-after-wait.png` | `572bf511497c6ede68cc08b0a6c20ff7be66393c9027576ecaf4257d80bd6fa4` | `10829fd7c8bf3155104b3c6341a6cf2ec153cbd06db02a3382d223e9d2e5833a` |
| `0019-remapped-progress.png` | `77cd9427be163708e116c8b41961a2b9548adf284664537a50f88fd58b319930` | `60919947ea148d4b210f3b70f4857137754ccbaa6d42c46781449fc5625b07a6` |
| `0023-compile-state.png` | `58827751c978168100c20ff52f006dd9eb4117ee6a53a4bae858c6f7bc22feee` | `b211d6b9731c1d26be21d8fab91e16ecfc1190b8bdafbf1ea3c1b7a20039d874` |
| `0026-dictionary.png` | `7d88023e0655e2d5da9223f0a006c9833062f8d62c579aa553d5b3404a509965` | `ba7840d90c027fcdee7a066c4fd48be12f75f50ca175898cb2597b09ec310df8` |
| `0029-one-direct.png` | `2b0b1a7ec6d6cc219bf7e2e62d7b3322d34f00010c0eb905435a3f19ff882f65` | `877bbfaef06b743781f12b66729d38c4965d8f227530a204e0358cda79e59bb5` |
| `0031-one-boundary.png` | `17c14543b37fe43b1859f2cca1f9eb1200498e9b5511fbae5ca1c6f2dfe5e57f` | `626a1cc2a0b43d7e05eb697516f2b3206d93051e7fef65a71c80f27cfb429631` |
| `0032-one-scan-result.png` | `4be202fe931f03bc9a95e04b072358fd8b83a3aa17b3f7bae0ec2b5fb236352b` | `00a740b6a44eb8d34cc5ef5677373d0cdf204f5addd73a85d1eaa74a11f87685` |
| `0034-two-boundary.png` | `cdab7acf43c873694b1d05011ad70ab216fd980a47db28389360d10b4a878f73` | `dd6a25da4d6f5df3b8d4c00e0196e1ca6201bb6926a8e5993d6b9edaec6bf4b1` |
| `0035-two-result.png` | `01333e9ab5af8b34ddb49b419130143b414849cf279ebfbed40de4bc814e3e8f` | `cf22901eafa5b1a6c6d4219fb36981a94ae8d896d93d86c4c5c08dc493172da9` |
| `0037-nine-boundary.png` | `52d28aeab96e6269363bd3a2293b7c9f40df8e49c6143e81c59b972169ac3953` | `1b1b8bc23593ca2b00e97992421b822fb1c56b53361e16e4519f8fe1cc82acd8` |
| `0038-nine-result.png` | `d82fd86f0e9201587ed5de5456210c71911a21508c629f8b650026314e90f5bc` | `11969ae130aa09e79a8bee4cd8fcb488a174603ed20e1ed9d8001afb6c058318` |
| `0039-ten-menu.png` | `5ec9862756865332978290ec09226f29d5efae4311315689d3c2f5d477659e85` | `efe11091aac427534637aca37c291a3615e7fc908c4a3819891f1a42821c59f1` |
| `0040-ten-boundary.png` | `5185123c1d55f1db9d5b7e1e8063e0f09b2820680bffd083a1c3a4263f5055c4` | `52c94b27d33f01a84dc4c1b57459800081fedc27d0a9424a0906ef8b0890d955` |
| `0041-ten-zero.png` | `82995edc8d76d21d8c0119054317448c36c9b56ac2516ae62dcac75dbe629368` | `8900d9e9efeb18e95b22b173701a173843ec0bfa761710adc4e4abac05843496` |
| `0042-ten-replace.png` | `e8253f9caae3158066e19c71520927b4044c8e9db4badae28c426c7009897e24` | `962e5cba94280addd25c7cace746bed964277c126ba964effffdd320d5f0cdc5` |
| `0043-ten-space.png` | `e3de9065ad3bf3594d375633f605128e1a0400ee23d0e24363db40bac83f6a51` | `870846a327d7f7a2b2867c188d1cfa6affe81c75cdd5d0e28b0ae11fc2569127` |
| `0044-binding-confirmed.png` | `79132a42778a4313b1747403618a6b4fbfb8cac5b6b468410c142127664daa6b` | `d7920066f718273181730f23726e9608b884a802f8609aa0c7ba84604d0afa34` |

### Genera: full Zmacs dictionary workflow

Genera registers exactly fifteen literal commands in the standard ZWEI command
table; only `Spell This Word` has a default key:

| Command | Binding or scope |
| --- | --- |
| `Spell This Word` | Meta-$; check the current word, or the region when one is active. |
| `Spell Word` | Prompt for a word without editing buffer text. |
| `Spell Region` | Check the active region; when none exists, check the current paragraph. |
| `Spell Buffer` | Check the whole buffer. |
| `Spell File` | Scan wildcard-selected files and put distinct unknown words in a chosen buffer. |
| `Tags Spell` | Scan buffers reached through the current tag table and collect unknown words. |
| `Read Spell Dictionary` | Load a character or binary dictionary; a numeric argument keeps it off the correction menu. |
| `Show Spell Dictionaries` | Show loaded dictionaries, word counts, menu membership, and modification state. |
| `Show Contents of Spell Dictionary` | Display sorted words, or write them to a file with a numeric argument. |
| `Kill Spell Dictionary` | Remove a dictionary from the live list without deleting its file. |
| `Save Spell Dictionary` | Save a selected modified dictionary. |
| `Save All Spell Dictionaries` | Save all modified dictionaries. |
| `Compile Spell Dictionary` | Convert a character dictionary into the faster binary dictionary representation. |
| `Add Word to Spell Dictionary` | Add a prompted word to a selected loaded dictionary. |
| `Delete Word from Spell Dictionary` | Delete a prompted word from a selected loaded dictionary. |

The separate CP `Spelling` table has one literal command, `Create Spell
Dictionary From Namespace`. It scans user login and personal names in a chosen
namespace, extracts alphabetic runs longer than one character, adds possessive
forms, and writes the chosen dictionary pathname.

The Zmacs scanner treats letters and apostrophes as word characters and ignores
one-character words. `Spell This Word` has explicit cases for point within, at
the beginning of, at the end of, or in whitespace after a word. Paired single
quotes receive special handling so TeX-like quoting does not become part of the
spelling candidate. Suggested replacements preserve the original broad case
kind and character style; an explicitly typed uppercase letter is respected.

The correction menu's complete semantic controls are:

- `Prompt` or Control-P: type an arbitrary replacement;
- `Accept`: accept the word for the rest of the command when a temporary
  dictionary exists. Otherwise accept only the current occurrence;
- `Accept once` when displayed, or Control-O: permit only the present occurrence;
- Control-A: choose the context-appropriate accept behavior;
- one item per writable menu dictionary: accept and add the word there;
- one item per suggested spelling: replace the word;
- Abort: cancel.

The source explicitly says keyboard selection for suggestion words and
dictionary names was not implemented; only the individually installed keys
above are keyboard-sensitive. That limit is not obvious from the manual's
menu-oriented explanation.

The standard basic dictionary is `SYS: DATA; BASIC.DICT.NEWEST`. Site options
can add dictionaries, and a personal `SPELL.DICT` in the home directory is
tried in binary and then text form. Dictionaries load lazily on first spell
operation, with a prompt when expected files are unavailable. Logout policy is
`:YES`, `:NO`, or `:ASK` for saving modified dictionaries.

#### Released dictionary representation

The binary `DICT` reader and writer in `io1/spell-core.lisp.~4015~` operate on
16-bit elements. In the shipped Unix file, each element is little-endian.
The format starts with a count of used 32-bit packed words, low half first,
followed by that many packed words. A 16-bit spelling length introduces
each table. Its header has three 32-bit fields in hash modulus, allocated
slots, and live entries order. The header is followed by one 32-bit
offset per slot, measured in packed words from the start of the word pool.
A zero spelling length ends the file. There is no preceding magic or version
field in this representation.

The low five bits of a packed word hold its first character, followed by
successive five-bit groups for up to six characters. A–Z map to 1–26,
irrespective of case, and apostrophe maps to 27. The table length determines
how many packed words to compare. Lookup XORs the packed words, takes the
remainder modulo the table's modulus, then checks up to 20 consecutive slots.
Offset `-1` ends an unsuccessful probe. Offset `-2` is a deleted entry that
lookup skips while continuing the probe. The character-file reader instead
scans runs of letters and apostrophes and ignores single-character runs.
The dictionary loader dispatches on the stream's character/binary mode.

The shipped `basic.dict.~6~` matched this layout. Its leading count is
73,258 packed words. It has 20 populated length tables spanning 2 through
28 characters, with 40,843 live offsets in total. The zero terminator
starts at byte 831,308, exactly two bytes before EOF. The file contains
both empty and deleted slots. Inspection used little-endian reads and
offset/count checks without decoding or exporting the word list. The stock
guest also wrote and reopened the two-entry synthetic dictionary below.
[Core source and artifact identities](#licensed-genera-files) · [Stock runtime](#synthetic-spelling-popup)

## Bolio and the MIT document pipeline

Bolio is present in the public evidence principally as a document source
language and a ZWEI editing mode. The System 46 manual title says the manual was
produced by the Bolio text justifier and printed on the MIT AI Laboratory XGP.
The source tree contains `.bolio` documents and generated `.xgp` artifacts, but
the inspected snapshot does not contain the Bolio formatter itself. An init
form refers to an external `(DSK BOLIO)` include/FASL. Maintained System 303
likewise contains Bolio manual sources and a `manual.lisp` driver that includes
external Bolio macros; the formatter engine is not in the inspected checkout.

The System 46 and System 303 Bolio-mode command surface is:

| Control | Effect |
| --- | --- |
| Tab | Move to the next tab stop. |
| Control-Meta-0 through Control-Meta-9 | Insert Control-F followed by that font digit. |
| Control-Meta-: or Control-Meta-* | Insert Control-F `*`, ending the font change. |
| Control-Meta-Space | Expand a word abbreviation without inserting a delimiter. |
| `ZNIL` word abbreviation | Expand to `nil` bracketed by font 3 and the font-end marker. |
| `ZT` word abbreviation | Expand to `t` bracketed the same way. |

The mode is based on Text mode, treats underscore and apostrophe as word
characters, uses `.c ` for comments at column zero, and turns on Word Abbrev
mode. System 303 additionally puts apostrophe into the paragraph-delimiter
list.

Genera still recognizes `.def` lines for Bolio sections and defines Bolio mode
as a Text-mode-derived major mode. However, its old key-table and abbreviation
setup is inside a block comment. The live mode forms retain comment and
paragraph settings, but source does not establish the historical font shortcuts
as active in Genera 8.5. This is compatibility residue, not evidence that
Genera's Sage formatter used Bolio font controls.

At the output end, System 46 has Press and XGP code for printer transport,
font selection, page/entity construction, bitmaps, lines, file printing, and
spooling. System 303 adds the generic `HARDCOPY-FILE`, `HARDCOPY-STREAM`,
`HARDCOPY-BIT-ARRAY`, and `HARDCOPY-STATUS` layer over printer-specific methods,
while retaining Press/XGP conversion and spooling. Those components prove that
the Lisp Machine could emit and transport hardcopy; they do not fill the missing
Bolio-engine gap.

## Genera Sage and document formatting

Genera's screen/printer formatter consumes embedded at-sign instructions. The
Zmacs commands wrap plain text or Scribe-style source in `@begin(text)` and
`@end(text)` and pass the resulting stream to Sage. Short environments use a
paired delimiter after a directive, while long environments use
`@begin(name)` and `@end(name)`. Commands, unlike environments, do not acquire a
long form merely by using `begin`/`end`.

### Command Processor tables

The literal `Document Formatting` table contains four commands:

| Command | Arguments and behavior |
| --- | --- |
| `Format File` | One or more pathnames, including wildcards; destination defaults to screen and can be a compatible printer; `Page Headings` defaults true. Each input is treated as a Text environment. |
| `Set Sage Variable` | Sage variable and string value. |
| `Clear Sage Variable` | Sage variable whose static value is removed. |
| `List Sage Variables` | Display the current static variable/value table. |

The literal `Documentation` table contains six commands:

| Command | Arguments and behavior |
| --- | --- |
| `Show Documentation` | Record group and destination, defaulting to screen. It looks up and displays or prints installed documentation. |
| `Show Table of Contents` | Record group; optional cross-references, associated sources, and depth. Cross-references and sources default false but are mentioned as true when explicitly requested. |
| `Register Book` | Record group plus mnemonic, design type, highest structural level, Symbolics-copyright flag, MIT-copyright flag, document number (default `999999`), release version, author group, and trademarks. Boilerplate, marketing, design, printer, and confidentiality arguments appear only as commented-out source and are not active controls. |
| `Format Topic` | Record group and destination; expand and format the selected installed Sage record. |
| `Run Documentation Example` | Compile and/or evaluate the Lisp forms embedded in an active documentation example. This is executable content and must not be invoked on untrusted records. |
| `Edit Documentation Example` | Copy the example's source text into a Lisp-mode Zmacs buffer named `Documentation Examples`. |

Dynamic Windows translators connect record groups and record-group names to
`Show Documentation`, callable names and activities to Describe-style
documentation gestures, and function-bearing records to Edit Definition.
Active examples have run and edit translators. These are semantic object
controls, not merely underlined text regions.

### Zmacs formatting and documentation commands

The Sage UI installs these named Zmacs controls:

| Command | Binding or arguments |
| --- | --- |
| `Format Region` | Meta-X; screen by default, numeric argument asks for a device, zero suppresses page headings. |
| `Format Buffer` | Meta-X; same destination and heading rules. |
| `Format File` | Meta-X; same destination and heading rules. |
| `Show Documentation` | Meta-Shift-D. |
| `Show Documentation Function` | Meta-Shift-A. |
| `Show Documentation Variable` | Meta-Shift-V. |
| `Show Documentation Flavor` | Meta-Shift-F. |
| `Show Table of Contents` | Meta-X. |
| `What Document` | Meta-X. |
| `Document List Callers` | Meta-X. |
| `Show Candidates` | Meta-X; supports heuristic, exact, initial-substring, or substring matching and any-order or adjacent multiword matching. |

Source reveals an important restriction omitted from the basic command
summaries in Help: `Format Region` and `Format Buffer` refuse a Sage-mode
buffer, and `Format File` refuses a Sage-record file. They are for plain text
or Scribe-command input. The error path directs a writer to Writer Tools parsing
and `Show Documentation` instead. Thus “Sage-backed formatter” does not mean
that these three convenience commands are the renderer for already parsed Sage
record source.

### Basic Sage markup inventory

The shipped Zmacs Help record calls the following its basic formatting palette.
The classification shown here follows that record.

- Environments: `+`, `-`, `B`, `Bar`, `BI`, `Box`, `C`, `Center`,
  `Checklist`, `Commentary`, `Description`, `Display`, `Enumerate`, `Equation`,
  `Example`, `F`, `Figure`, `FileExample`, `Float`, `FlushLeft`, `FlushRight`,
  `Format`, `FullPageFigure`, `FullPageTable`, `G`, `Group`, `Heading`, `I`,
  `InputExample`, `Itemize`, `K`, `Level`, `LS`, `M`, `MajorHeading`,
  `Multiple`, `OutputExample`, `P`, `Presentation`, `ProgramExample`,
  `Quotation`, `R`, `S`, `SimpleTable`, `SubHeading`, `SubSubHeading`, `T`,
  `Table`, `Text`, `Transparent`, `U`, `UN`, `UX`, `Verbatim`, `Verse`, and
  `W`.
- Commands and markup: `BlankPage`, `BlankSpace`, `Caption`, `Cite`,
  `CiteMark`, `Foot`, `Hinge`, `Index`, `IndexPrimary`, `IndexSecondary`,
  `Label`, `Message`, `Modify`, `NewPage`, `Note`, `PageFooting`,
  `PageHeading`, `PageRef`, `Ref`, `Set`, `SimpleTableSpecs`, `String`,
  `Style`, `SubSection`, `SubSubSection`, `TabClear`, `TabDivide`, `Tabs`,
  `TabSet`, `TabStops`, `Tab-To-Tab-Stop`, `Tag`, `TitleRef`, `Unnumbered`,
  `Use`, and `Value`.
- No-argument punctuation commands: `@#` reserves an em-sized blank; `@*`
  forces a line; `@.` emits a period followed by one significant space; `@=`
  starts centered tab text; `@>` starts right-flush tab text; `@\` advances to
  a tab stop or ends centered/right-flush text; `@^` sets a tab at the current
  position; `@@` emits a literal at-sign; and `@~` discards following source
  whitespace.

The same Help record explicitly labels these names as present in code but not
documented there: `ActiveExample`, `Bibliography`, `Block`, `BlockLabel`,
`CB`, `Case`, `Chapter`, `Define`, `Device`, `Disable`, `EquateFontFamily`,
`Flg`, `HDX`, `Include`, `IndexEntry`, `IndFinalPage`, `Itag`, `L`,
`LayeredErrorEnv`, `Lisp`, `MajorPart`, `Make`, `MargLabel`, `NewColumn`,
`Noop`, `Page`, `Parm`, `ParmQuote`, `Part`, `Picture`, `Place`,
`PlainHeadings`, `PlainHeadingNow`, `PlusStandardBoxMargins`, `TextForm`, and
`UnindentParagraph`. `Box`, `Caption`, and `Message` appear in both the basic
listing and that “not documented” preface, an internal inconsistency preserved
here rather than silently deduplicated into a stronger claim.

The names establish a shipped parser vocabulary, not the complete semantics of
each book design. A book registration can select a design, and a loaded design
can change how a structural name renders.

## Fonts, character styles, and editor text controls

The Genera CP `Fonts` table has exactly two literal source registrations:

| Command | Behavior |
| --- | --- |
| `Edit Font` | Accept an optional font name and enter the Font Editor. An unknown name prompts before creating a font. Font-name presentations have an Edit Definition translator. |
| `Show Font` | Accept a font name and display every character. Font-name presentations have a Select translator. |

Zmacs also registers `List Fonts`, `Display Font`, and the alias `Show Font`.
`List Fonts` normally lists loaded fonts; a numeric argument also searches font
files available from the file computer. `Display Font`/`Show Font` prompts for
a font and produces a specimen.

These commands operate on Genera's bitmap-font and character-style machinery.
The inspected Font Editor reads and writes BFD, binary Lisp font definitions,
and other registered font-file types. This does not establish a vector-font
renderer; the separate font-recovery article should be used for the recovered
font formats and specimens.

The Zmacs character-style command surface relevant to text production is:

| Command | Binding | Effect |
| --- | --- | --- |
| `Change Style Char` | Control-J | Change one or a numeric count of following characters. |
| `Change Style Word` | Meta-J | Change one or a numeric count of words. |
| `Change Style Region` | Control-X Control-J | Replace the region's style; a numeric argument merges the chosen style against existing components. |
| `Change One Style Region` | Meta-X | Replace only characters having one selected source style. |
| `Change Typein Style` | Control-Meta-J | Set the style for newly inserted text. |
| `Set Default Character Style` | Meta-X | Set a fully specified buffer default and optionally update the file attribute list. |
| `Show Character` | Control-Shift-J | Describe the character at point, including its font/style. |
| `Show Character Styles` | Meta-X | List styles in the region or buffer, resolved fonts, canned samples, and samples from the buffer; displayed objects are presentations. |
| `Find Character in Style` | Meta-X | Search forward for the next character having a selected style. |

The default Quick style dispatch is `B` bold, `I` italic, `P` bold-italic, `N`
normal/null face, `S` smaller, and `L` larger. Meta plus a dispatch character
redefines it; Escape asks for a full style once; Space or Return uses the
default; End selects the null style; Help describes the dispatch table; Abort,
Rubout, or Control-G cancels. The alternative prompt-for-name mode reads a full
family/face/size style. This complete interaction is clearer in source than in
the manual's shorter six-command overview.

### Filling, comments, and legacy text-justifier controls

The text-production subset of the standard ZWEI table is:

| Command | System 46 / System 303 | Genera 8.5 |
| --- | --- | --- |
| `Set Fill Column` | Control-X F | Same; a numeric value below 200 means characters and 200 or more means pixels, otherwise use point's current horizontal position. |
| `Set Fill Prefix` | Control-X . | Same; text from line start to point becomes the per-buffer prefix. |
| `Fill Paragraph` | Meta-Q | Same; a positive numeric argument adjusts instead of simply filling. |
| `Fill Region` | Meta-G | Same; a positive numeric argument adjusts. |
| `Fill Differently` | Absent | Meta-Shift-Q; repeat an adjacent fill/adjust with a changing fill column, one character wider per repetition unless a numeric increment is supplied. |
| `Fill Long Comment` | Named; Meta-Q in Lisp mode | Same; comment must begin at line start. |
| `Fill Long Comment Differently` | Absent | Meta-Shift-Q in Lisp mode. |
| `Grind Definition`, `Grind S-Expression`/`Grind Expression` | Named commands | Named `Grind Definition` and `Grind Expression`. |
| `Format Code` | Named; old Control-Meta-G binding commented out | Same. |

All three source lines also retain PDP-10 text-justifier compatibility commands:
Meta-# and Control-X # insert or move Control-F font markers around a word or
region, and Meta-_ / Control-X _ do the analogous underline markers. Their own
documentation says they work only for the PDP-10 text justifier R. They should
not be mistaken for native character-style formatting merely because they are
still in the Genera command table.

For the general editor architecture and complete release-bounded keymaps, see
[From EINE to ZWEI and Zmacs](lisp-machine-text-editors.md).

## Findings that the manuals alone do not establish

- System 46's core has no `FQUERY` or spell subsystem, only narrower yes/no
  functions.
- System 46's old `FORMAT` names conflict with later Common Lisp meanings:
  `~G` jumps and `~X` spaces.
- Both selected System 303 source revisions register case and indentation controls. The loaded band confirms the three dispatch targets and four case-conversion results.
- System 303 adds `FQUERY` timeout/default features omitted from its public
  query manual, while Genera later removes them.
- Maintained LM-3's active spelling path is local, despite a historical
  Chaosnet-Ispell implementation and a stale second-keybinding comment in the
  same tree.
- Genera's correction menu has no keyboard selection for suggestions or
  dictionaries, even though its four fixed keyboard actions work.
- Genera's convenience `Format Region`, `Format Buffer`, and `Format File`
  commands explicitly reject parsed Sage buffers/files and direct users toward
  Writer Tools and installed-record display.
- The Genera Bolio mode retains section recognition but comments out the old
  CADR font keys and word abbreviations.
- Genera's literal grinder handler table is narrower than the maintained LM-3
  table; later release numbering is not a proof of a strict feature superset.
- Legacy Control-F font and underline commands survive beside native character
  styles, but their source still limits them to a PDP-10 text-justifier syntax.

## Runtime observation: System 303-0 `FORMAT`

The fresh `format-probe-20260718t0800` generation-1 session cold-booted the
System 303-0 load band. The three date/time answers were `n`, `n`, and `n`,
declining the displayed default and then declining to specify another time.
Lisp Listener 1 entered package `USER` with the standard traditional-syntax
readtable.

The first inert listener form queried the live properties that `FORMAT` uses
to dispatch the opening parenthesis, Control-Y, and Control-X directive
characters. The control characters were constructed by numeric code rather
than injected literally:

```lisp
(list (get (intern "(" "FORMAT")
           (intern "FORMAT-CTL-MULTI-ARG" "FORMAT"))
      (get (intern (string (int-char 25.)) "FORMAT")
           (intern "FORMAT-CTL-MULTI-ARG" "FORMAT"))
      (get (intern (string (int-char 24.)) "FORMAT")
           (intern "FORMAT-CTL-NO-ARG" "FORMAT")))
```

The live result was:

```lisp
(FORMAT::FORMAT-CTL-START-CASE-CONVERT
 FORMAT::FORMAT-CTL-START-INDENT-CONVERT
 FORMAT::FORMAT-CTL-END-INDENT-CONVERT)
```

The second form exercised only string-producing case conversion:

```lisp
(list (format nil "~(Foo BAR~)")
      (format nil "~@(foo BAR~)")
      (format nil "~:(foo BAR~)")
      (format nil "~:@(foo BAR~)"))
```

It returned `("foo bar" "Foo bar" "Foo Bar" "FOO BAR")`. This confirms,
respectively, lowercase, capitalize-first-word, capitalize-every-word, and
uppercase behavior. Both `format.lisp` and `format.lisp.208` register the handlers named by the loaded band.
The probe confirms that both indentation delimiter functions are installed;
it does not yet confirm their visible multiline cursor-column effect.

### Raw captures and screenshot disposition

Two 768 by 963 raw framebuffer captures retain the listener evidence under the
ignored session tree. They are not published in `docs/assets/`: the exact
results above carry the evidence, and a screenshot of the same listener text
would add no distinct interface, layout, or interaction claim proportionate to
publication. Other utilities on this page do have visible states, but they are
separate optional or licensed subsystems and are not inferred from this probe.

| Raw state | Timestamp (EDT) | PNG SHA-256 | Pixel SHA-256 | Sidecar SHA-256 |
| --- | --- | --- | --- | --- |
| live dispatch-property result | 2026-07-18 08:10:15 | `5bc300dc9b393d2cec0f77509cba4d9cc812bfeb04e910e43c71d8dae4c077ca` | `d6503e1bc21207a6c10d1982bbdf3f7b1d950d351ef5230cb70ed38ecf6865ce` | `d66eb966863109010c42edffbca33010ad2ea43e648d9f080f1e97ca810ee4b8` |
| four case-conversion results | 2026-07-18 08:10:59 | `2c4420e6aaada70f6aa8e030cfb0e00d13f2b91529aa488925c01cf97b95774b` | `1711c591bae5660165e76a6c8db1a6f3f230e707ad8fae667db76f4494ea762e` | `fbd5f00be4741348bfb7b473036cb9e78aa6bd9cdd2d55517fbef524a889b42e` |

The exact ordered guest input was `n` Return at each of the three date/time
questions, the dispatch-property form and Return, then the case-conversion form
and Return. Screenshots were captured after each form. The CADR harness does
not yet have the Genera harness's linked action ledger, so this article records
the ordered sequence explicitly.

### Portable run provenance

The run used display `:91`, XID 2097202, title `LOCAL-CADR [running]`, and a
768 by 963 framebuffer from 2026-07-18 08:08:12 through 08:11:20 EDT. The base
and fresh private disk began with SHA-256
`bb16e46ad81decfe1efe691d36b6aa4ce3fd4ffb82474365de3520989d397cb5`.
The harness recorded the base as unchanged, and direct hashes of the private
disk both after the listener forms and after shutdown still matched that value.
The final `run.json` is 6,901 bytes with SHA-256
`22bad007c33b4a88f8af9250ff14f93a5e782f17b167b3b1a84342fabcb4df41`.

Public revisions at session start were `l`
`d1250f90044f09b6c92014a9aef65f9574e1bcbf8a7163004e53cc6dbed0f2d6`,
`system`
`4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91`,
`usim`
`330d8248ec2e12af071e287920e681600f75df9ffd854aada5f8a64c9adad64d`,
`usite`
`8f717978b458b40adf1e238aaf177f5bc54ef46881268e03b787ba57b0d30a0e`,
and `chaos`
`db2953fde68d726a605d1d1699bab6c926ef252bd4991f692bae6ee5a634764e`.
The private `system`, `usite`, and `chaos` copies were made at those same
revisions at 08:08:09 EDT and remained unchanged since copy. Their tree hashes
were, respectively,
`21f5215de973aa6ccbddb817f2d64edd95ee1014c3028a9b0711ea7c741b807e`,
`adbb720339db225e6635977a869cf3f3d50b507e614b37a976f4a6548d212a81`,
and
`34ab197641aae909e9a224edc307020fddec263e732207a74573d51dac0daa87`.

`usim_sha256_at_start` and the separately recorded
`usim_sha256_at_exec` both equal
`707a77d23e28ea1c45ae0eb0145dc181fa7ba649b9defc30044d4f847ac2c5be`.
The private machine-artifact hashes were `promh.mcr`
`2c667f99f014a7130a55b255d31df02588d9396beace78abfe9325269e4ff3e6`,
`promh.sym`
`e9e3dd6a541511dd9541ae96b99dae19cb185d8b79fa09959f21fa52224f233d`,
and `ucadr.sym`
`9071decf16fa8f11d7970c4662db0d6e95600fe43ec86ac41c77b37dbd7caa2a`.
The screenshot sidecars do not contain the execution-time `usim` hash; that
evidence is joined here from `run.json`.

Toolchain provenance used Guix commit
`230aa373f315f247852ee07dff34146e9b480aec`, manifest SHA-256
`3adae999bbe420182f22adc2499fcc82449a46eaf580a362de9c0e718fa6b37d`,
and Python 3.11.14. Shutdown was clean: `usim` and Xvfb both exited zero,
`forced_stop` is false, `state_may_be_incomplete` is false, and no session
process remained.

## Runtime observations in stock Genera 8.5

The stock world displayed a formatted Zmacs region, opened the spelling
popup and replaced a marked word on a pointer click, and reached the Lisp
Listener's `Show Font` argument reader. The formatting probe used a
disposable Text-mode buffer and the plain-text case from conformance test P1.
The selected line was `The museum records ink @@ noon.@*A second line records paper.`,
between the unselected lines `Outside before.` and `Outside after.` The
default-device `Format Region` output showed a single at-sign after `ink`
and placed `A second line records paper.` on a new line. Both outside lines
were absent from the output. Dismissing the output returned to the editor
with the source line and both outside lines still visible.

The tested editor command arrived through the stock Zmacs extended-command
reader. The Xvfb host Meta chords tried during setup did not reach that
reader. From the Lisp Listener, the probe queued the Genera Meta-X character
with `(send zwei::*zmacs-main-frame* :force-kbd-input (code-char 88 2))`,
then returned to Zmacs and typed the command name. The capture establishes
Zmacs's receipt and handling of the guest character. Physical Meta-key
translation, numeric device selection, heading suppression, and Sage-mode
rejection remain separate tests.

The first boot exercised the default spelling command without a file service
and recorded no correction result. On a second stock boot, the existing private
application-media fixture supplied the shipped `BASIC.DICT` through its
read-only release export. From the Listener, the probe read that file explicitly
with `zwei::read-spell-dictionary` and the menu-membership argument `nil`.
The call returned `T`. In Zmacs, the probe queued Meta-$ through the same
editor input path using `(code-char 36 2)`. With point at the end of
`speling`, the editor marked the word and reported it as unknown and possibly
misspelled. Control-O returned to editing with `speling` unchanged and the
mark cleared. The default placement and diagnostic `:mouse` and `:right`
placements yielded no visible popup in the captured client. The X window tree
at the last placement showed no separate popup client. The keyboard outcome
establishes the accept-once interaction for that invocation. The probe
issued no dictionary save or dictionary-add action. A third stock boot
made the popup visible with a controlled dictionary and `Spell Buffer`.

In the Dynamic Lisp Listener, typing `Show Font` followed by a space reached
the CP prompt `(font name)`. The second boot repeated this and entered
`CPTFONT` in the argument field, then cleared the pending command before
submission. This verifies entry through the Listener command table. Font
resolution, rendering, and the Zmacs alias remain source evidence. Neither
probe produced a glyph sheet.

### Synthetic spelling popup

In a fresh stock boot, the Listener logged in as the synthetic
`LISP-MACHINE` user on `DIS-EMB-HOST` without a user init file.
`SPELL:MAKE-EMPTY-DICTIONARY` created a dictionary for
`DIS-EMB-HOST:/work/zspell.dict`. The probe inserted `ZET` and `ZELD`
with `SPELL:ENCODE-STRING` and `SPELL:ADD-WORD`, wrote it with
`SPELL::WRITE-BINARY-DICTIONARY`, and reopened it with
`ZWEI::READ-SPELL-DICTIONARY` using default menu membership. The
guest returned `T` on reload. The synthetic file was the sole loaded
dictionary. The Listener's `ZWEI::GET-ALL-CORRECTIONS` returned
`("Zet" "Zeld")` for `"Zelt"`.

In a disposable Fundamental-mode buffer containing only `Zelt`, the probe
queued guest Meta-X via the editor frame and entered `Spell Buffer`.
The word was underlined while the popup appeared in the lower right of
the editor pane. Its title was `Spelling: Zelt`. The rows read, from top
to bottom, `Prompt`, `Accept once`, `Accept`, `ZSPELL`, `Zet`, and
`Zeld`. The source associates the separate `Accept once` and `Accept`
rows with the scan's temporary dictionary. `ZSPELL` identifies the loaded
file-backed dictionary. A left click at client-relative (715, 762) chose
the second suggestion, `Zeld`. The popup closed, Zmacs displayed
`Correcting "Zelt" to "Zeld".`, and the buffer showed `Zeld` with its
initial uppercase letter and no region underline.

The follow-up scan used one line, `Zelt Zelt Zelt`. When the word was
underlined but the popup was out of view, moving the pointer to
(715, 714) exposed the chooser in the captured client. Clicking
`Accept once` on the first occurrence opened the chooser again with the
second occurrence underlined. Clicking `Accept` there finished the scan
without prompting on the third occurrence or changing the text. A new
`Spell Buffer` invocation prompted on the first occurrence again.

### Stock Genera run provenance

Session `text-utilities-stock-20261206` used the exclusive harness VLM slot
for three fresh generations on 2026-12-06. Generation 1 ran 19:59:04–20:03:03 UTC
without a file service. Generation 2 ran 20:03:16–20:05:46 UTC with the
existing read-only release export and an empty writable NFSv2 work export
in the private network. Generation 3 reused the prepared private media peer
and wrote only the synthetic dictionary to its work export. All three used
Bubblewrap user, mount, network, PID, IPC and hostname isolation with no default
or external route. None configured
a site. Xvfb was 1440 × 1100 × 24 with MIT-SHM disabled and verified absent.
The main client was `Genera on DIS-LOCAL-HOST`, XID 4194310, at (72, 55),
1200 × 900. Both exact X relay substitutions completed and the validated
RFC 868 responder exited zero in each generation. Generation 3 used the same
artifact and Guix identities below. It ran the existing harness from the
prepared private Guix environment because the host's default PATH lacked Guix.

Generation 1 selected Zmacs, tried host modifier chords in scratch buffers,
entered the CP font command and aborted, then queued guest Meta-X to enter
Text Mode. It entered the three fixture lines, moved point to the middle
line, marked its start with Control-Space and moved to its end. Queuing
guest Meta-X again opened the command reader for `Format Region`. Space
dismissed the display. A separate spelling scratch buffer contained `teh`.
Generation 2 logged in without an init file, read the existing dictionary from
the private release export, then tried `teh` and `speling` with guest Meta-$.
Control-O dismissed the `speling` interaction. The probe then repeated it
with the two diagnostic placements, returned to the Listener, and cleared
the unsubmitted font command. The generation action ledgers retain the exact
order, setup attempts, and linked XTEST outcomes.

| Shared artifact | SHA-256 |
| --- | --- |
| Purchased `opengenera2.tar.bz2`, 206,213,430 bytes | `89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e` |
| `Genera-8-5.vlod`, 54,804,480 bytes, base and private at start and stop | `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` |
| VLM at execution | `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7` |
| Debugger | `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| X compatibility preload | `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1` |
| `ifconfig` preload | `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7` |
| VLM configuration | `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086` |
| RFC 868 responder | `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb` |
| Python harness at execution | `bd6540604ef65d745c229ac6dbee36a336316c1f9a76dc42f96c99774a75e21c` |
| Guix manifest | `3adae999bbe420182f22adc2499fcc82449a46eaf580a362de9c0e718fa6b37d` |
| Generation 2 dictionary `data/basic.dict.~6~`, 831,310 bytes | `fe05593806585365f8e8a7fff46fb216ac935747d3f602b8718286ea43a33fdf` |
| Generation 3 synthetic `zspell.dict`, 2,610 bytes | `43fdf51e4065628b571307e70fedcc106b98c8bb2d739df9219ba99cc72162a5` |

Guix channel `230aa373f315f247852ee07dff34146e9b480aec` supplied Python
3.11.14, Xorg server 21.1.21, and Bubblewrap 0.11.0.

| Evidence | Generation 1 SHA-256 | Generation 2 SHA-256 |
| --- | --- | --- |
| Final generation record | `2228ca872b63c5d63f8ca92c8ca06a0179b7d87e4fb6853e13ba6e937fccaa89` | `436c71ff7344fc59bfb27d752b81fc0c51bd68da522731f81916f160e3470f63` |
| Ordered actions, respectively 63 and 34 intent/outcome pairs | `07a679645bee6dcd5e34c9c360984e0325cb4e3199ad3960e206365141221608` | `63e80b144dfacccb1acc9153846f6a211bb4d18b78ca8ff1b8250ed3a0e8293e` |
| Validated RFC 868 evidence | `8d11ddec9fca86751f4768a3e2b0342c7b795c533a8bea40055db92231364a13` | `a63b7a18ea1b844b46e474b0444b1c5ea176ae377d0c62da7ff5acc62cb729a5` |

Both stops observed the shutdown prompt, sent `yes`, recorded acceptance,
and saw cleanup begin. The confirmed stall required bounded forced
termination both times. Each ended `forced-stopped`, with launcher status
137, Xvfb exit 0, and `state_may_be_incomplete` true. The launcher,
supervisor, VLM, and Xvfb were down at the final check and the exclusive slot
was available. Base and private world hashes were unchanged. The harness
invoked no Save World and created no host process checkpoint. Guest save and
checkpoint status are unknown.
[Genera computer-use harness](genera/genera-computer-use-harness.md)

The raw PNGs and sidecars remain private with the session. Publication review
is pending.

| Generation and capture label | PNG SHA-256 | Decoded pixel SHA-256 |
| --- | --- | --- |
| 1, `0012-cp-show-font` | `3f94729be6681e56f203179bdc72dca385f98e38127f041ccc4858f5d7ebf0c5` | `39dd2ef23c5da90de82f8d18207f4fe576fa989ead20c249d1065ad0fa1a95f1` |
| 1, `0017-plain-region` | `d5e0c93cb5fb6cbf40f6b0f7c837700da5e2c2e7c82d734efbae12a7748be92e` | `4975659ffffe3f61072be361ac8572f82b9a746fa77414ee12aee89c4314b807` |
| 1, `0018-plain-format` | `18d64529f7d048d4dbbbcf3b237a9dab51f1fb3c6b671ee1b5441bf25e1016b4` | `de33db80e9a556963a5e2c42fa2c571f1aa194b114ee8bc54bfd2340539803b0` |
| 1, `0019-unchanged-source` | `e0ae549917ef355646f2d02c1460485c137c4c22dbe089e35e1b5c939177b6ae` | `dbd95e069bd2ae5be0155852b12905382164c9819e618ca04382950c71e9fbf0` |
| 2, `0026-basic-dictionary` | `186314dfa86a21b53784321cc5b7f90791122b1c63aa67a872a1a6619007b7b9` | `9d0b0c4ada08225c748217cda02ed8ad455f677cd4d0c4c9b6ecacdf6c1cb143` |
| 2, `0028-spelling-speling` | `a80cf1997d655bc9589d1c931db8decf133133c22549e66272e1507ed231a20f` | `507f84e1246378b1fabcc8392ce897ee2c98f6f16fc562e2f4fb326fa5a475a7` |
| 2, `0030-spelling-accept-once` | `8e15d463853c1e2eec8434293b41da8ac67b4a709407d15ddb2a08dd9b6f0bc8` | `a8b695accdecca0658ec914ec96af1b0323f00aff2c04943828832b834ac1d8a` |
| 2, `0031-spelling-at-mouse` | `2492119a510310780da823f832d051f398f47207d9e47b1ed046a558627e1466` | `f9e6e028912d5a60a64e4e98108dfa6df9a2dc9e71955fe28df367a3294d663b` |
| 2, `0033-spelling-right` | `7eae78f4a3bad1509834953aad8b0caf4d700a87830eb525106ac84fa3f06d60` | `9ebf975e736270abcadfd950b5a03a43735aa37c8cd211d47a1033f4ab4b651f` |
| 2, `0034-font-name-unsubmitted` | `4d39235d92dc0fd1a12713575e4ff785eee08fb38c7451f635ab5004b8dc0d36` | `5292c140fb3e358f5a6fad3d1bf4f1ce31c75f2e271555038b71951d79d13d27` |

**TODO: screenshot pending rights review.** This probe keeps all formatting,
spelling, and font-prompt captures private. Publication would require a
capture-specific review of the licensed interface and incidental Listener
content. The generation 3 popup and substitution captures also remain private
pending image-specific review.

#### Generation 3 spelling evidence

The harness reached `running` at 20:54:09 UTC and recorded final stop at
20:58:42 UTC. The private NFSv2 peer exposed the read-only release and the
writable `/work` export on the sandbox network. The generated dictionary
contains two packed words and two tables, one each for lengths 3 and 4.
Both tables have modulus 301, 321 slots and one live entry. The probe used
a single title-cased unknown word for pointer replacement, then three
occurrences for the accept-scope checks. The repeat scans used left clicks
at (715, 698) for `Accept once` and (715, 714) for `Accept`. Control-A
dismissed the final scan. The complete action ledger also retains the
intervening minibuffer recovery attempts.

| Generation 3 record | SHA-256 |
| --- | --- |
| Final run record `generation-0003.json` | `9d7cce56ded19b24f6418d4e1823efd4c9adf0e52e78c9da2dcd3de6159e37eb` |
| Ordered action ledger, 67 linked intent/outcome pairs | `bc696b4aa8068ccb3ac06869d4450b42666ef380367a687cc64878ef5f73d35b` |
| Validated RFC 868 evidence | `3b0c848bacc33d6679cdd5ddb6d39bdf3959fd93579ea83ac42faa1adf1fa905` |
| Successful responder completion | `b238f8a7892d3401a0fdfa264759c80c5ab11f932924c2b08532d18bd896d52e` |

The VLM prompted on termination. The harness sent `yes`, observed
confirmation accepted and cleanup begin, and forced termination after the
confirmed stall. The final flags were `forced_stop: true`,
`state_may_be_incomplete: true`, and `orderly_vlm_host_shutdown: false`.
The launcher returned 137 and Xvfb returned 0. The launcher, supervisor,
VLM and Xvfb were all down. Base and private world hashes were unchanged.
The harness invoked no Save World and made no host process checkpoint.
Guest save and checkpoint status are unknown.

The raw 1200 × 900 captures are from the main client above. `0038` shows
the marked word and actual chooser, and `0040` shows the result after
selecting `Zeld`. `0054` through `0057` show the repeat-scan transitions.
The action record count includes intents and their linked outcomes.

| Capture label | Action records | PNG SHA-256 | Decoded pixel SHA-256 |
| --- | ---: | --- | --- |
| `0037-spell-dictionary-loaded` | 16 | `a61db537d747154d27a3ef2a4bf6276ae306bbe787523d622bdb329d0065c4bc` | `f6d651d1f55a32a8469bfead9e0fe2ec0bbcca6b5d008d8f4c08e49f614aa6dd` |
| `0038-spell-popup-attempt` | 32 | `19758a470d5ee3183e5ce90ed209fa8591436d27445bacff5a9828cf8dbf9b40` | `baff7224c1e61b85b7fe51072f929184e44ca6389b4e1c26f3d9af086f76efb8` |
| `0040-spell-popup-replaced` | 36 | `e475565c03227d7888cb1fce64a3281c77c5d9fff1a3d045a4dd29d78e2748a3` | `e9eb66c3294bd1b584929bf4de64ca5568cc1d0b1b3e05ed14dfdedea82861f3` |
| `0054-spell-rescan-positioned` | 114 | `9306415b10008f04c5abc6df156e3e24bd333581c6bd5d063c32166b20076908` | `cf6962c9e301dd88e6710388282759f462c4184359d84699bbd6991b29e7fc92` |
| `0055-spell-rescan-second` | 116 | `15bdb6881ee4ee91b8296d777f6ebff5d2d47ff5970a602bc0fd9487b68680b1` | `24f3b1970a2c9ecc3e46b694022bb74f8763cb46d1c01b4f4d3c9ddff53dde70` |
| `0056-spell-rescan-complete` | 118 | `e838b4991b4189aac4944aa8ea890309ed7468c3dda4ac91814a22f431aeae99` | `7ba6005d36af6f15d261217e51b4411766f362369ecdfe0cbd56ca56b159f993` |
| `0057-spell-rescan-reset` | 132 | `1d0b17ce5f318b814aa3d1afd9bef6e3250b775de9217e16a4f7c8e5fa46190b` | `fd09c9130e94958e539565f6540853215eee6c4210bac46f2d9d3b3c136c845e` |

### Remaining runtime work

- **TODO:** test Genera `Format Region` with explicit zero, a device choice,
  and a Sage-mode buffer. The default screen path on plain text is verified above.
- **TODO:** exercise the System 303 indentation region against a synthetic
  multiline string on a cursor-position-aware stream.

Any selected image requires its own review under
[Publishing runtime screenshots for museum documentation](screenshot-publication-rights-review.md),
portable harness provenance, and a substantive evidentiary use. Raw captures
must remain in the ignored session trees. A font specimen or extracted glyph
sheet is not a runtime screenshot and remains governed by the separate font
recovery/redistribution rules.

## Local artifact provenance

The following identities permit the static audit to be reproduced without
publishing licensed contents or machine-specific absolute paths.

### Public System 46 files

All paths are relative to the pinned `mit-cadr-system-software` source tree.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `src/lmio/format.144` | 43,806 | `ec91ee2e6a6e376c77f58fd86642ade27f0859b5bfea31909f68c705be295308` |
| `src/lmio/grind.107` | 27,336 | `e96b0d546836f37ea1851645bab0e74a7d78863f208b432ecea455373ee92b5b` |
| `src/lmio/dribbl.23` | 2,350 | `cfd3acca272bfc70374891cb910b63d3a9627ae36633075e336381c032226726` |
| `src/lispm/lfl.192` | 15,463 | `b2da667d3bf2bd211717accfc984fbdf01309912155815d0bc32e3ca05901759` |
| `src/lispm/qmisc.281` | 62,028 | `ed80c13e4d51f5d9b3132a8f193673f081f25d310835087c40cc8c9b08d063ad` |
| `src/nzwei/comb.45` | 34,845 | `a15f167153804be85a521f91cd5ef021b76c5007a87f2f0950cf9c1b1cbb1cda` |
| `src/nzwei/come.58` | 23,081 | `0c204b6ada9a061b5baa0c649c40a8cc3361eb9cf441de5df4b1544361adefd7` |
| `src/nzwei/modes.49` | 43,268 | `0ffe92950723424a86b4c95c2da8e8187c5f8be11031df3321e278e6cb715965` |
| `src/nzwei/comtab.115` | 42,847 | `a40bcc9389cad426faf50ee7aaa507e40c569c90226ba5f53115b53f5f316834` |
| `src/lmio1/press.46` | 33,389 | `60ede993769d42ac56289ccac835da01a7d5587b7ad601414ab32aae6825c8a8` |
| `src/lmio1/xgp.21` | 7,943 | `c7e9eb812be4c7363c622628c27bd3b927629607e922327073a51d36c6209dfc` |
| `src/lmman/fd_str.65` | 43,141 | `1915e27130fca4931accd4b9948116cb39aa71fe5eb970461a83f97a6f5a519b` |
| `src/lmman/title.20` | 2,569 | `3e1a76100f15c9cf4101276105bfae4655bf5bef495adfd6277ce9ad7c553dbb` |

### Public maintained LM-3 files

All paths are relative to the `sys` Fossil checkout at the pinned System 303
check-in.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `io/format.lisp` | 70,507 | `7225d3fe5bf532c663b7c5237e1c84ae8341dd55b813ee1cd34cce55ff3cefda` |
| `io/format.lisp.208` | 75,716 | `61e169a01940af66c9b34cd91d2273ffb62ccba42662c95f2aa4558ccad2a429` |
| `io/format-macro.lisp` | 20,325 | `f4aa43e26bf57f40523c6dd21d3a9da455f6c77ce07315853d7897b82a89da61` |
| `io1/output.lisp` | 22,859 | `2df06e999ab790a1725b99e3e06234f0212e9b120d3416cbe4a7a6645bc6c60c` |
| `io1/fquery.lisp` | 15,618 | `3e4a519f9a0f44f87db2c6e594cb21a9bca5cde983df21fbdf9e6237fffdcf23` |
| `io/grind.lisp` | 40,910 | `669d18daca11b37209358813e8c054aaba64bb856e3a5f0c041388b9330febde` |
| `io/dribbl.lisp` | 5,930 | `2e71745cc350b9d94613338e4239f8fb77a321d74df5b59b467b79cf31ec07f9` |
| `io1/hardcopy.lisp` | 8,040 | `e3e38c09e024cb958c00c6f2432f3a8b22389bb0838dc50862d662d267e3a5e9` |
| `io1/press.lisp` | 61,017 | `8259b3782dca69d27ce505921d34a01db126f15d8e3c4d62aa56888681e85341` |
| `io1/xgp.lisp` | 8,473 | `ae3e385e1a6209e33ac6046e60548b03c23fbc10560f97a6389067ed45b3cab8` |
| `sys/sysdcl.lisp` | 25,396 | `2999f1824666171d729dae611a09204ac0bd42373f30d7d22c733f904c27a6dd` |
| `zwei/new-ispell.lisp` | 7,436 | `a1e627cec864c48123f09f0534bcd9c341ca8ec1dc7ae9498b6a0d3d4fb62d47` |
| `zwei/spell-check.lisp` | 50,002 | `883b600c569234915558113c01c1df8cb1ef8884cc83b52547e80a876238d3a6` |
| `zwei/ispell.lisp` | 17,218 | `a271f2f18478c31a0e079ae19a1d12eebbe803da5531ec762de3b0067d2033f3` |
| `zwei/comtab.lisp` | 64,703 | `5e54ab5e70fd7e2e6086fb16d8a83efe27d65173abeaa78e0825804b3866e600` |
| `zwei/comb.lisp` | 43,168 | `0d7978fc5a44ad95dda7c58cd91448386d331d3c5d8845a16a367f571427f671` |
| `zwei/come.lisp` | 23,399 | `702f0e53f1306f9781d355250d63e682eda69717f4baf773561e3982de8fb978` |
| `zwei/modes.lisp` | 68,224 | `732303cda32a8c931ae4f112b7f54d3803a49e2c8206f90e39759235bcad975a` |
| `man/fd-fio.text` | 47,789 | `419d720843f0e344040e37385afa0c1bc3fb6cd757edf4067d82cdaa2265959a` |
| `man/query.text` | 10,075 | `3f818b5a518d21537be97bc535c3a748739905f9e1ba5b5cd49693a540252c1c` |
| `man/title.text` | 2,995 | `93c61053fac233c8dccd84852cfd656109dd8f9dc84a4f755b413b2bb5780495` |
| `man/manual.lisp` | 9,623 | `69c38fe9d5448544314a672c2a275a54bb1b8590da7be98f35a2899921ce96ec` |

### Licensed Genera files

These are archive-relative logical paths under the purchased `og2/sys.sct`.
They are local evidence only.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `io/format.lisp.~369~` | 91,024 | `ae5135cf2be3af4741093ea7f8e885259927d9aaa32555c7fa292553eb112249` |
| `io1/fquery.lisp.~104~` | 13,320 | `022823ae8dddbf64c598ab59bde00945c9b5e621191617b1374a84f020730e0f` |
| `io/grind.lisp.~158~` | 35,324 | `e25374d9a1d50644181923ff92e02616f4e539568792a979d0d217d894cd0ae9` |
| `io/dribbl.lisp.~54~` | 11,068 | `282184f8e3a9b2215b8315e821e2d3f650b897720734b19f80f67041b400d22b` |
| `clcp/more-functions.lisp.~152~` | 26,717 | `cb2b5b6a30d61ec8e72b3275449e94ffb4b2cea3d7bd2c8ff06d12e01f8057fb` |
| `clcp/ansi-syntax.lisp.~54~` | 44,999 | `bd9e38fa9d2009834c42b666fc06d27a0c8c54a511113fca9f7f6fe99a123a8a` |
| `io1/spell-core.lisp.~4015~` | 30,538 | `6355a2235a3a9e73e78812858805b856662db144884d18b10f4e008c1f9344da` |
| `io1/spell-interface.lisp.~4040~` | 55,647 | `4a07c1387c2ef0629b151b0a6c61fdbc297db6ffa20164fceeeec99ab83e2771` |
| `nsage/commands.lisp.~75~` | 49,298 | `83910bba318a23c2e532c4e4b6d5ff1749b8d89239f40b7de975fb7c08bfdabe` |
| `nsage/sage-ui.lisp.~287~` | 24,922 | `af2f4a124bdfdaa14625c8758829cbe7edf516ba65030d61b5197ea64247773a` |
| `io1/bfd-misc.lisp.~1521~` | 31,955 | `51f7abfb588509ad0395481791c9809f8e8c94f84e9b86c1cd8041fbdedb7feb` |
| `bitmap-editor/font-editor.lisp.~124~` | 33,589 | `ebe1564d4523c899eeb6229f085e0945c07f30a0010230e8c82914204864a8a6` |
| `zwei/comb.lisp.~190~` | 59,703 | `3fae5ef6b7bde72add9ed791ef71d17afd02f7f5c377296e7626b227c108e5f0` |
| `zwei/come.lisp.~208~` | 31,996 | `6318de252c34c77ee3a14ef6b59e0bf399095970a62106de5d63a47c63635597` |
| `zwei/comtab.lisp.~589~` | 100,220 | `5101f5a25a7222d6d0f8f48401522fa418576eb27d145f659513eb80660ca2b1` |
| `zwei/text-modes.lisp.~27~` | 12,414 | `34c9bdec02ab8e8c7229c4303c48b59e28df8369f09253333b1eb6e4b0919020` |
| `zwei/style.lisp.~123~` | 49,844 | `14425902c9cc283588127f811dbcb87004197d40e34a0e19e9fe91fd17f592ca` |
| `zwei/attributes.lisp.~15~` | 47,274 | `7b4cf251d52cfd7761c0db51d239bfb1b6a8dcc0c1ea93f653cce401eccbf5a5` |

The ignored Help catalog contains 801 decoded files and 17,266 records, with
18,931,775 embedded byte-array bytes. Its catalog is 577,696 bytes,
SHA-256 `a089d1e64e65e06471ef5bb90533164242267c9f8eb1067062a41796998c1aed`.
The 9,817,347-byte inert Lisp-source Help inventory has SHA-256
`8e59a784b805808e86b84be58fea8622f64fb3e79d7d0603ef64ce0ed1365190`.
Relevant decoded outputs were `zmacs2.txt` (39,036 bytes,
`b291133739281560c54cae6d9bfffd04b1c4532445dd8668c72fa5b14fab0990`),
`zmacs21.txt` (19,746 bytes,
`fbc439b0095d14e2c813a1689586599c599a963c1d02aa106cc88935baa3817d`),
and `zmacs22.txt` (28,223 bytes,
`2bbeef2534bf596e20beea8aab6088a81122f517d37fcf9ca9a0eb9b1413ce6f`).
All remain under ignored `build/help/genera/` and are not linked as publishable
licensed documentation.

## Sources

- MIT CADR System 46, [FORMAT source](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio/format.144),
  [grinder source](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio/grind.107),
  [dribble source](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio/dribbl.23), and
  [Bolio-mode source](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/nzwei/modes.49),
  revision `8e978d7`; verified 2026-07-18.
- MIT CADR System 46, [manual title and production note](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmman/title.20),
  [formatted-I/O manual source](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmman/fd_str.65),
  [single-character query source](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm/lfl.192), and
  [line query source](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm/qmisc.281),
  verified 2026-07-18.
- MIT CADR System 46, ZWEI [filling and grinder commands](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/nzwei/comb.45),
  [text-justifier compatibility controls](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/nzwei/come.58), and
  [standard command table](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/nzwei/comtab.115),
  verified 2026-07-18.
- LM-3 System 303, [current FORMAT component](https://tumbleweed.nu/r/lm-3/file/l/sys/io/format.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  [retained FORMAT revision 208](https://tumbleweed.nu/r/lm-3/file/l/sys/io/format.lisp.208?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  [FQUERY](https://tumbleweed.nu/r/lm-3/file/l/sys/io1/fquery.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  [grinder](https://tumbleweed.nu/r/lm-3/file/l/sys/io/grind.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  [dribble](https://tumbleweed.nu/r/lm-3/file/l/sys/io/dribbl.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91), and
  [local spelling checker](https://tumbleweed.nu/r/lm-3/file/l/sys/zwei/spell-check.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  check-in `4df393c`; verified 2026-07-18.
- LM-3 System 303, [`FORMAT:OUTPUT`](https://tumbleweed.nu/r/lm-3/file/l/sys/io1/output.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  [`FORMAT-MACRO`](https://tumbleweed.nu/r/lm-3/file/l/sys/io/format-macro.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  [ZWEI Ispell interface](https://tumbleweed.nu/r/lm-3/file/l/sys/zwei/new-ispell.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91), and
  [system declaration](https://tumbleweed.nu/r/lm-3/file/l/sys/sys/sysdcl.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  check-in `4df393c`; verified 2026-07-18.
- LM-3 System 303, [formatted I/O manual source](https://tumbleweed.nu/r/lm-3/file/l/sys/man/fd-fio.text?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91)
  and [query manual source](https://tumbleweed.nu/r/lm-3/file/l/sys/man/query.text?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  verified 2026-07-18.
- Symbolics, [Symbolics Common Lisp: Programming Constructs](https://bitsavers.org/pdf/symbolics/software/genera_8/Symbolics_Common_Lisp_Programming_Constructs.pdf),
  especially the formatted-output chapter; verified 2026-07-18.
- Symbolics, [Editing and Mail](https://bitsavers.org/pdf/symbolics/software/genera_8/Editing_and_Mail.pdf),
  especially the formatting, character-style, and spelling chapters; verified
  2026-07-18.
- Symbolics, [Program Development Utilities](https://bitsavers.org/pdf/symbolics/software/genera_8/Program_Development_Utilities.pdf),
  especially the advice and definition-display material; verified 2026-07-18.
- Symbolics, [Genera User's Guide](https://bitsavers.org/pdf/symbolics/software/genera_8/Genera_User_s_Guide.pdf),
  especially the Document Examiner overview; verified 2026-07-18.
