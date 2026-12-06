---
type: Artifact Analysis
title: DOCTOR, the ELIZA-style conversational program on MIT CADR and LM-3
description: Study of the CADR DOCTOR engine and DOCSCR rule base across System 46, the System 99 FILE partition, and maintained LM-3 System 303.
tags: [mit-cadr, lm-3, doctor, eliza, conversational-program, rule-system, hacks]
timestamp: 2026-12-06T15:56:19-05:00
---

# DOCTOR, the ELIZA-style conversational program on MIT CADR and LM-3

`DOCTOR` is a small ELIZA-style conversational demonstration, not a diagnostic
expert system and not medical software. It turns an input line into symbols,
selects keyword-associated decomposition rules, and rotates through scripted
reassemblies that often reflect the user's words back as questions. `DOCTOR` is
the engine; `DOCSCR` is executable Lisp that installs its vocabulary and rules
on symbol property lists. Treating `DOCSCR` as a separate application would
therefore split one program across its code and knowledge payload.

The inspected Genera catalog has no exact counterpart. This page documents the
public MIT CADR and maintained LM-3 line only; it does not infer that similarly
named Symbolics diagnostic or support facilities are descendants of this
program.

The script contains profanity, sexual references, and dated language about
mental health and sexuality. Those are historical properties of the rule set,
not medically valid classifications. This article inventories their mechanics
without reproducing the response corpus.

## Evidence boundary

The System 99 FILE partition preserves a `DOCTOR LISP 10` engine compiled
under System 99.0 and a `DOCSCR LISP 6` rule script compiled under System 98.60.
Both sources accompany their compiled files. The compiled engine reads via
`READLINE` and calls `QUIT` in `ANALYZE`, placing it between the private
keyboard reader of System 46 and the revised exit branch of maintained System
303.

- Joseph Weizenbaum's 1966 ELIZA paper establishes the earlier engine/script
  architecture and the historical DOCTOR script context. It does not specify
  this Lisp Machine implementation.
- The public System 46 snapshot contains `LMDOC; DOCTOR 5`, inventoried as 14
  February 1977. It preserves an older engine but not the corresponding rule
  script in this snapshot.
- The Unlambda System 99 FILE partition is a distributed filesystem copy. It
  contains the historical engine and script source and QFASL pairs, plus a
  separate text copy of the older engine.
- The LM-3 System 303 Fossil tree is a maintained restoration branch. Its
  `system-303` check-in preserves a later engine and `DOCSCR` together; the
  restoration check-in date is not the historical creation date of the code.

The exact artifacts inspected were:

| Layer | File and role | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| System 46 Git snapshot | `src/lmdoc/doctor.5`, older engine and private line reader | 7,088 | `538799a09abeaecf9b84e093017ec23b492a8aa5ff2da0652d493098450e6d72` |
| LM-3 historical copy | `doc/doctor.text.5`, repaired text copy of the older engine | 7,088 | `2a6691de2b640cdb8823de5b662d4cbb7959982ab7540c9c14f7615ff2f4a7f9` |
| LM-3 System 303 | `demo/doctor.lisp.14`, maintained engine | 6,525 | `8690bcba90b721f49b20295eeae94b5018e7d1b53c616a4c3b96037156cf15fa` |
| LM-3 System 303 | `demo/docscr.lisp.6`, rule script | 18,705 | `1d899b060ebe0111f7f799b47c7952982b83c3e87eb97a9daef2477eb08bb7d2` |
| LM-3 System 303 | `sys/sysdcl.lisp.200`, `HACKS` system definition | 25,396 | `2999f1824666171d729dae611a09204ac0bd42373f30d7d22c733f904c27a6dd` |
| LM-3 restoration record | `patch/cwarns-hacks.lisp.1`, saved compiler warnings | 4,617 | `c8382d3f48f8f8af31de31665a345816957d33f1fd51857683869b6169b0fde7` |

The System 46 repository is pinned at Git commit
`8e978d7d1704096a63edd4386a3b8326a2e584af`. The LM-3 source is pinned at
Fossil check-in
`4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91`,
tagged `system-303`.

The two 7,088-byte historical files differ at four byte positions near the
final reminder to load the script. The LM-3 copy reads `you expect`. The
normalized System 99 DOC entry matches that repaired text byte for byte.

A bounded search of the System 46 manual tree and the LM-3 documentation tree
found no dedicated DOCTOR user manual. `doctor.text.5` is Lisp source despite
its location and extension, not an operator guide. The controls and detailed
behavior below consequently come from code and the runtime probe, while the
Weizenbaum paper supplies historical context only.

## System 99 sources and compiled counterparts

The read-only directory walk verified the active entries through their parent
links, file headers, record maps and page markers. Sizes are logical payload
sizes after removing filesystem page framing and allocation padding. Slots
and header records are decimal. Hashes in the last column cover the raw
payload before any character conversion. [Unlambda disk notes](https://www.unlambda.com/download/cadr/disks/README) · [FILE partition archive](https://www.unlambda.com/download/cadr/disks/FILE.sys99.tar.gz)

| Entry | Slot / header record | Logical size | Raw SHA-256 |
| --- | --- | --- | --- |
| `>DEMO>doctor.lisp.1` | 26 / 718 | 6,417 × 8 bits | `626d8da6c1b011e619f12dec011c633d6d2c3985ea83aa094bfa314cce361af8` |
| `>DEMO>doctor.qfasl.1` | 27 / 720 | 6,560 × 16 bits (13,120 bytes) | `32e65a722ad47c7c1cd17f4e2ab3c5a1989da94d2cf17681169fa8d3d8d96118` |
| `>DEMO>docscr.lisp.1` | 24 / 702 | 18,705 × 8 bits | `e60647412b79c262f080b31eaf2400d194f81e49452372574dae04b05c5aaf61` |
| `>DEMO>docscr.qfasl.1` | 25 / 707 | 20,990 × 16 bits (41,980 bytes) | `e0531be92a12c569aa704782692b9bc2bf1fce26599280456a995fd1fe33123e` |
| `>DOC>doctor.text.1` | 64 / 6196 | 7,088 × 8 bits | `70132413570989e78699534219d5e0e94e9af381a69ede3465b430ff6c2dc21a` |

Normalizing Lisp Machine newline, tab and page characters gives three exact
matches in the pinned LM-3 tree. The DEMO engine matches
`demo/doctor.lisp.10` (normalized SHA-256
`b92591808c47dc58b7f534b84c84377bb72b91c35801781acfd3268fbc3a3a6b`).
The DEMO script matches `demo/docscr.lisp.6`. The DOC article matches
`doc/doctor.text.5`. The DOC entry is the earlier Lisp engine with its private
reader and a reminder to load `DLW; SCRIPT >`. The reminder does not identify
the exact script it used. The partition's `>SYS>sysdcl.lisp.1` lines 330–340
declare `HACKS` and list DOCTOR immediately before DOCSCR in MAIN. [Preserved .10 engine](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=demo/doctor.lisp.10) · [Preserved DOC article](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=doc/doctor.text.5)

### What the compiled files establish

The LMFS generation `.1` is the copy's directory version. In both compiled
files the embedded `QFASL-SOURCE-FILE-UNIQUE-ID` records a source pathname on
host `OZ`, directory components `L` and `DEMO`. The engine names device
`OZ` and source `DOCTOR LISP 10`. The script names device `PS` and source
`DOCSCR LISP 6`. Both specify package HACKS and base 8. The compile headers
record System 99.0 on Lisp Machine Twenty-five at 1984-09-07 21:27:24 UTC for
DOCTOR and System 98.60 on Lisp Machine One at 1984-06-06 11:10:46 UTC for
DOCSCR. These are embedded compile records. The LMFS directory dates and 2006
archive timestamp describe the preserved copy independently. [Compiler metadata writer](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys/qcfile.lisp)

- **DOCTOR.** The stream contains 20 frames and 20 function-cell stores. The
  store at halfword 1985 (zero-based) installs the frame beginning at 1738
  under `ANALYZE`. In that frame, instruction `001021` (octal) is
  `CALL0` through boxed slot 17 (decimal), a function-cell reference to
  `QUIT`. The `READIN` frame at 498 likewise contains `CALL0` to
  `READLINE` (`141017` through slot 15), as well as references to
  `STRING-UPCASE`, `STRING-APPEND` and `EXPLODEC`. These instructions
  corroborate the identified source revision at the disputed call sites.
  [Frame loader](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys/qfasl.lisp) · [Instruction decoder](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys2/disass.lisp)
- **DOCSCR.** The stream contains no compiled frames. Its 186 `EVAL1`
  groups encode one pathname constructor and 185 `DEFPROP` forms. Resolving
  table references as inert values and comparing ordered, case-folded form
  structures gives equality for all 185 declarations, including the
  priority and `ZAP` rules for `10-4` and the scripted Lisp response.

This establishes a source/compiled pairing on the partition and common
script declarations across the historical and maintained sources. The
inspection did not run either historical file or reproduce either compiler
build. How a System 99 guest resolves `QUIT` remains open.

### Two compiled Lambda engines return from ANALYZE on ZAP

Two later distribution binaries preserve the alternate branch observed in the source-loaded System 303 engine. The Bitsavers Lambda system tape and Release 5 prototype options tape carry the same 5,274-byte HACKS binary. Its compile record identifies System 125.1, July 9, 1988 UTC, and `L;DEMO;DOCTOR.LISP.13`. Bogodyne System 500.0 Release 1 carries a 5,322-byte Lambda-format version-2 binary naming `RELEASE-1;DEMO;DOCTOR.LISP.14`, compiled on August 13, 2020 UTC. The two .14 generations on separate distributions have different histories. Compared with the maintained LM-3 .14 source, the Bogodyne copy changes header material and quotes the three final readtable syntax keywords. Both carry the same return-from-ANALYZE expression. [Bitsavers Lambda tape](https://bitsavers.trailing-edge.com/bits/LMI/lambda/02_system.tap) · [Release 5 prototype](https://s3.us-east-2.amazonaws.com/ds.storage.0000/Lambda-Release5.tar.gz) · [Bogodyne release and terms](https://www.bogodyne.com/download/download-zetalisp/)

| Compiled observation | System 125.1 | System 500.0 |
| --- | ---: | ---: |
| DOCTOR QFASL SHA-256 | `e74e46ec909ce84d8d56e906fd9553a3e351b6a493d507f2164daf7be13da3e6` | `b37945288de4181e9770c807a7fb3bc38e825daf4fc02d288369540dc6a417b8` |
| READIN frame start / function-cell store, decimal halfword offsets | 551 / 688 | 575 / 712 |
| ANALYZE frame start / function-cell store | 1777 / 2007 | 1801 / 2031 |

An inert traversal reached end-of-file on both streams and resolved 20 function-cell stores in each. All 22 READIN instruction halfwords match across releases. Instruction `141017` octal calls READLINE through boxed slot 15 decimal. All 100 ANALYZE instruction halfwords also match. At offsets 25–27 within its instruction stream, `072016` compares against boxed slot 14 (ZAP), `034001` branches past the next instruction on NIL, and `102401` moves constant-page entry 1 (T) to the return destination. Neither ANALYZE frame links to QUIT. The earlier System 99 binary has a different branch and remains the witness for the historical QUIT call.

For reproduction, read LMFL DOCTOR records through the declared length in **16-bit units**. Inspect the following payload as little-endian halfwords. For the System 500 stream, process the leading VERSION-INFO section and its end marker with a separate reference table. Start the file-property section with a fresh table. Retain EVAL1 inputs as data and follow the function-cell stores. Use the corresponding release’s QFASL, DISASS and cold QDEFS sources to decode the instructions and the constants page. These are serialized-code observations. Executing either Lambda binary on a particular host still needs a matching loader and runtime. [System-tape extraction and identities](site-data-login-and-site-editor.md#entry-points-and-visible-frame)

## Lineage

Weizenbaum described ELIZA as a language-analysis framework whose behavior was
largely determined by a replaceable script. The best-known script adopted a
Rogerian conversational pose and was called DOCTOR. The CADR program preserves
that division unusually plainly: `doctor.lisp` implements matching and
reassembly, while `docscr.lisp` consists almost entirely of declarations that
populate the engine's properties.

The maintained source headers identify the immediate inputs more narrowly:

- the engine came from a Multics pathname ending in
  `doctor::doctor.lisp`;
- the script came from a Multics pathname ending in
  `doctor::doctor.script`;
- comments credit `DLW` with removing obarray/readtable machinery, improving
  input, and later removing script readtable hacks;
- the source path contains the initials `bsg`, and the script comment calls
  some removed code “BSG hacks.”

Contemporary mail identifies `DLW` as Daniel L. Weinreb and `BSG` as Bernard S. Greenberg. The headers credit Weinreb with the named edits and associate Greenberg with the Multics input. The identity of the first porter remains open. [Weinreb message](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/nzwei/bugs.bugs#L1-L5) · [Greenberg message](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=doc/bug.lispm10&ln=1360-1364)

The script header dates its readtable cleanup to 18
December 1980; that internal historical note must likewise be distinguished
from the later Fossil restoration check-in date.

The System 46 artifact uses older storage, character, readtable, and evaluator
idioms. The LM-3 tree preserves revisions `.9` through `.14`. The `.10`
engine already declares constants for break characters in the System 99
partition. Subsequent revisions replace the `QUIT` call, modernize readtable
and package handling, and add and remove a temporary debug print. These
changes preserve the basic matching algorithm and alter some edge behavior.

## Program boundary and entry

The System 303 system declaration places both files in package `HACKS`, under
the logical pathname default `SYS:DEMO;`. Its `MAIN` module loads `DOCTOR`
before `DOCSCR`. This order matters: the engine can be defined without a useful
script, but the script is just property installation and does not provide a
second top level.

Once the `HACKS` system or the two files are loaded, the callable entry is:

```lisp
(HACKS:DOCTOR)
```

There is no `DEFDEMO` registration for DOCTOR in the pinned tree, no Dynamic
Windows or CLIM frame, no System Menu entry, no Select key, no command table, and no
mouse command. It runs synchronously in the invoking stream, normally a
[Lisp Listener](lisp-listener.md), prints the one-time prompt `Tell me about
your problem.`, and then repeatedly reads and answers lines.

This absence of a window wrapper is a user-interface fact, not evidence that
the program is incomplete. It is one of the callable programs collected by the
large `HACKS` system rather than one of its registered visual demonstrations.

## How the engine works

The maintained execution path can be summarized as:

```text
input line
  -> uppercase, split, intern, and translate words
  -> build a keyword stack from PRIORITY properties
  -> try keyword RULES and decomposition patterns
  -> rotate to a reassembly or redirect to another rule set
  -> substitute captured spans, print, and optionally remember
  -> alternate stored memory with a generic fallback when no keyword wins
```

### Reading, translation, and keyword selection

`READIN` obtains one string from standard `READLINE`, converts it to uppercase,
and explodes it into characters. Space, tab, newline, and a small punctuation
set delimit words. Each word is interned in the `HACKS` package. A
`TRANSLATION` property can replace it in the sentence, principally to reverse
first- and second-person forms or normalize variants.

Keyword selection is property-driven. A word with a `PRIORITY` property is
added to `KEYSTACK`. A newly encountered keyword moves to the front only when
its priority exceeds the current first entry; otherwise it is appended. The
result always exposes the highest priority seen so far, but the remaining
entries retain encounter effects rather than becoming a fully sorted list.
When one keyword cannot produce a response, `NEWKEY` discards it and tries the
next.

The script's file mode is base 8. An undotted priority such as `62` is
therefore octal, while a trailing dot makes values such as `48.` decimal. The
case-folded static audit found priorities from decimal 0 through 55. Profanity
rules occupy the maximum class; computer vocabulary is decimal 50; the added
chicken, Multics, and Lisp families are decimal 48. These priorities are
dispatch precedence, not confidence scores or medical weights.

### Decomposition and capture

Each rule set contains ordered decomposition/reassembly groups. `TEST` matches
one decomposition against the translated sentence and stores each matched
piece in the global `SPARGS` array. Its source dimension is octal `20`, or 16
elements in decimal:

| Pattern element | Meaning in the engine |
| --- | --- |
| atom | match exactly one equal symbol |
| list with a non-`NIL` first element | match one symbol from the alternatives in that list |
| `(NIL property)` | match one symbol carrying that property, such as `BELIEF` or `FAMILY` |
| positive number | capture exactly that many input symbols |
| zero | capture a variable-length span, stopping where the following pattern can match |

Reassembly is also list based. A numeric element refers to the corresponding
capture slot and splices that word sequence into the response. A response can
therefore appear to understand a phrase while doing only symbolic matching and
substitution. The matcher starts at slot 1, leaving slot 0 unused, so the
allocation permits at most 15 captured elements before an array-bound failure.
The largest decomposition in the inspected script has eight elements. The
engine itself has no explicit bounds check for a replacement script with too
many elements.

### Response rotation, redirects, and memory

The response selector is deterministic. `ADVANCE` destructively rotates the
chosen reassembly list, so repeated matches cycle through its alternatives; no
random-number function appears in either file. Rule state therefore survives
between input lines and, because it is stored on package symbols, between
separate calls to `DOCTOR` in the same world.

An atomic response can redirect to another named rule set. `NEWKEY` tries the
next keyword. A `PRE` form reconstructs an intermediate sentence and sends it
to another rule set. An `EVAL` form prints an optional reassembly and evaluates
trusted Lisp embedded in the script.

`MEMR` properties provide a second state mechanism. After an ordinary answer,
`MEMORY` may construct a response from the current sentence and append it to a
special fallback rule. A flip-flop alternates this remembered material with
the generic last-resort responses. This is delayed template reuse, not a
semantic patient model: there is no database of diagnoses, truth maintenance,
probability, or inference over clinical facts.

## What `DOCSCR` represents

`DOCSCR` is not serialized data, a database image, or a compiled snapshot. It
is an executable Lisp source file containing 185 top-level `DEFPROP` forms
plus one comment form. Loading it mutates properties of interned `HACKS`
symbols.

An inert, non-evaluating parse of the exact 18,705-byte file produced this
inventory. The parser honored parentheses, semicolon comments, slash-escaped
characters, and the file's case-folded symbol semantics before classifying the
four arguments of each `DEFPROP` form.

| Property | Definitions | Role |
| --- | ---: | --- |
| `PRIORITY` | 71 | keyword precedence; 70 case-folded names because `Multics` and `multics` occur separately in the text |
| `RULES` | 73 | 42 full rule sets and 31 one-symbol rule values; 30 are written as redirects and one is the `ZAP` sentinel; there are 72 case-folded target names |
| `TRANSLATION` | 23 | person reversal, contractions, plurals, and synonym normalization |
| `BELIEF` | 5 | semantic class on `feel`, `think`, `believe`, `wish`, and `bet` |
| `FAMILY` | 10 | semantic class on family terms and normalized variants |
| `MEMR` | 3 | delayed-memory rules attached to `MY`, `PROBLEM`, and `PROBLEMS` |

The 42 full rule sets contain 93 decomposition patterns and 313 response
alternatives. Their patterns use 147 variable-length zero captures and six
exact-one captures; the three memory patterns add five and one respectively.
The memory rules have 11 response alternatives. Source-level control responses
are also countable: 25 `NEWKEY` redirects, 14 `HOW` redirects, six `PRE`
forms, one `EVAL` form, and smaller redirect families for `DREAM`, `YOU`,
`DIT`, `XXYYZZ`, `WHAT`, `WAS`, and `COMPUTER`. The matcher invokes
`BELIEF` twice and `FAMILY` once.

These are declaration-corpus counts, not a claim that every declaration
survives as a distinct live property. A later `DEFPROP` for the same symbol and
property replaces the earlier value; the case-folding question around the two
Multics spellings is the material example in this file.

The subject matter spans apologies, recollection, dreams, uncertainty,
machines, family, self-description, comparisons, causation, quantifiers, and
several joke or site-specific additions. A vocabulary list should not be read
as an ontology. Most symbols merely lead to hand-written conversational
templates, and many aliases share the same list.

## Complete user-visible controls

DOCTOR defines no application keymap. Its complete application-owned control
surface consists of its Lisp entry point, ordinary submitted lines, and one
script token. Everything else is inherited from the invoking stream or the
global window system.

| Input or action | Scope | Effect and evidence |
| --- | --- | --- |
| evaluate `(HACKS:DOCTOR)` | DOCTOR | enter the read/analyze/answer loop after engine and script are loaded |
| type ordinary text | DOCTOR | tokenize and analyze the submitted line; printable characters have no immediate command meaning |
| `Return` | inherited `READLINE` | submit the current line through the standard Listener input editor |
| submit an empty line | DOCTOR | ignore it and read another line |
| enter the token `10-4` | `DOCSCR` | select the special `ZAP` rule if it wins dispatch. The System 99 engine calls `QUIT`. The source-loaded System 303 engine was observed to emit no answer and continue reading. |
| submit a line translating to `YOU WANT ... LISP` | `DOCSCR` | select the script's sole `EVAL` response, print its fixed text, and evaluate the stored `(BREAK DOCTOR)` form. System 303-0 signals a free-variable condition while evaluating the argument |
| `Abort` or `Control-Z` | global Listener/window system | abort the running computation back toward the Listener command level; not a DOCTOR binding |
| `Break` | global Listener/window system | enter a Lisp break loop; additionally, the script's special Lisp response deliberately calls `BREAK` |
| `Help`, `System`, `Terminal`, and right-click System Menu | global input/window system | retain their ordinary meanings; DOCTOR installs no help page, prefix, menu item, or mouse gesture |

While the maintained program waits in `READLINE`, the complete System 303
rubout-handler bindings remain available: numeric arguments; character, word,
line, and Lisp-form movement; mark and region operations; deletion,
transposition, quoting, redisplay, input and kill histories, completion, and
context help. They are enumerated, including every key, in the
[Lisp Listener's input-editor tables](lisp-listener.md#buffered-listener-input-editor).
Duplicating those bindings as “Doctor commands” would give the wrong ownership
and imply an application keymap that does not exist.

### Historical private line reader

The 1977 `doctor.5` engine predates that maintained interface and defines a
private array-backed line reader around `KBD-TYI`. Its numeric dispatch is
exhaustive in the file:

| Source character code | Implemented effect |
| --- | --- |
| `202` | print `QUIT`, clear the accumulated line, and continue reading |
| `203` | enter a `BREAK` labelled `CALL`, then clear the line |
| `207` | remove the previous character and erase its displayed cell; do nothing at the start of the line |
| `215` | print a newline and return the accumulated line |
| any other code at least `200` | ignore it |
| a lower code | echo it and append it to the line |

The System 46 old-keyboard table maps raw positions 21, 20, 46 and 62 (octal) to Clear, Call, Rubout and Return respectively. Each yields the same code in the ordinary, Shift and Top columns. Doctor dispatches on the translated character. The keyboard supervisor can intercept Call before delivery, so the table alone cannot establish that pressing Call reaches Doctor in a given session. [Keyboard translation](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio/kbd.123#L287-L349) · [Interrupt check](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio/kbd.123#L206-L235) · [Character chart](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmdoc/char.18#L42-L55) The
System 99 engine already delegates to standard `READLINE`, as does maintained
`.14`.

### System 99 stream and tokenizer

The System 99 reader in `>IO>qio.lisp.1` lines 905–928 and 970–1011 accepts
Newline or End as the delimiter, excludes it from the returned string, and
uses input editing when the stream supplies a rubout handler. With Doctor's
no-argument call, EOF before any text is an error and EOF after some text
returns the partial line. Clear, Call, Rubout, modifiers and other editing
gestures therefore depend on the invoking stream and keyboard supervisor.
The `.10` engine defines no direct keyboard dispatch. Its `READIN` consumes
the primary string, folds it with `STRING-UPCASE`, and appends its own
newline before word parsing. The System 46 engine instead folds ASCII
lowercase through character properties after its private reader returns.

Both examples here are source-derived. When a keyword is present and
punctuation immediately follows a word, System 46 returns with the sentence
still in reverse accumulation order. When punctuation follows a space, that
reader has no pending word and skips its punctuation check. The System 99 and
303 engines check punctuation after every word-break attempt, including one
that returns no word. Once a keyword has been seen, they consume the suffix
without interning it and reverse the selected sentence normally. With
`COMPUTER ARCHIVE,` the earlier engine leaves ARCHIVE before COMPUTER in the
sentence passed to analysis. With `COMPUTER ARCHIVE , TAIL`, it also reads
TAIL, whereas the later engines keep only the first clause. These comparisons
assume COMPUTER has a priority and the example words have no translations.
Exact System 99 key delivery and display effects have no runtime capture from
this inert inspection.

## Workflows and observable behavior

### Starting and conversing

1. Load the `HACKS` system, or load `DOCTOR` followed by `DOCSCR` into package
   `HACKS`.
2. Evaluate `(HACKS:DOCTOR)` in a Listener or another interactive stream.
3. After the initial prompt, type a line and press `Return`.
4. Continue entering lines. The prompt is not repeated; responses are separated
   by blank lines.
5. Use the enclosing Listener's abort facility to leave reliably.

No file is opened by the conversation engine, and no graphical asset or font
is loaded. Loading the source itself may require the site's configured file
host, as the runtime probe demonstrated.

### Why repeated answers change

Matching the same rule advances its shared reassembly cursor. Some accepted
inputs also append a reconstructed phrase to the memory fallback. When comparing
runs, record whether the operator entered Doctor again, reloaded the script,
or reloaded both files. Each operation leaves different starting state for
the next turn. [System 303-0 comparison](#re-entry-script-reload-and-engine-reload)

### Script development

The script is intentionally replaceable in the ELIZA tradition, but there is
no in-program rule editor. A Lisp developer edits or evaluates `DEFPROP` forms,
then exercises the engine again. Reloading declarations overwrites named
properties but does not generally undo unrelated symbols or state left by a
different script. A preservation test should use a disposable world or record
the pre-load property state.

## Security, persistence, and side effects

This program predates modern isolation expectations.

- Every input word is interned in package `HACKS`. Arbitrarily varied input can
  grow the package and world even when no response remembers the text.
- Loading `DOCSCR` installs properties on many symbols. Response rotation then
  mutates those rule lists, and the memory path appends reconstructed material
  to a global fallback list.
- The one `EVAL` response is trusted script code. In the inspected script it
  prints a fixed phrase and evaluates `(BREAK DOCTOR)`; it does not evaluate the
  user's line as Lisp. A modified script can execute arbitrary Lisp with the
  process's authority.
- The engine supplies no privacy, authentication, medical safeguards, or data
  classification. The surrounding Listener may retain submitted input in its
  history, and a later world save could persist interned symbols and mutated
  rule state.
- The engine itself performs no network access and writes no files. Its normal
  `SYS:` source-loading path can nevertheless involve a network file host.

No raster font, vector font, icon, picture, sound, or other standalone asset is
embedded in either source file. The only visible output is text rendered by the
invoking stream's existing fonts.

## Source-visible discrepancies and defects

Several details would be missed by reading only a general ELIZA description:

1. **The `ZAP` branch changed.** `DOCSCR` maps `10-4` to `ZAP`. Both the 1977
   source and the paired System 99 engine call `QUIT` when dispatch reaches
   `ZAP`. The guest effect of the call remains unverified. In revision `.11`, that call was
   replaced by `(RETURN-FROM ANALYZE T)`. The outer `DOCTOR` loop immediately
   reads another line. The live `.14` probe confirmed the static prediction:
   `10-4` produced no answer and did not return the original Listener to Lisp
   evaluation. Two following Lisp-looking lines were echoed but not evaluated;
   a second Listener was required for the next test.
2. **The saved warning is stale for `.14`.** `cwarns-hacks.lisp.1` records
   obsolete `EXPLODEC` and `MAKNAM` calls and undefined `HACKS::QUIT` in
   `ANALYZE`. Its pathname selects the newest Lisp source with `>` and
   records no exact source version. The first two calls persist in `.14`.
   The `QUIT` call agrees with the older `.10` source and is present in its
   System 99.0 QFASL. Revision `.11` removes it. The warning record cannot
   identify the compile that emitted the diagnostic. [Saved warning](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=patch/cwarns-hacks.lisp&ln=62-76) · [Revision .11](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=demo/doctor.lisp.11)
3. **A debug print briefly escaped.** Revision `.12` wrapped the exploded input
   list in `PRINT`, which would expose tokenizer state on every line. Revision
   `.13` removes it; `.14` retains the quiet path.
4. **The loaded Multics alias points to itself.** Both spellings name the same
   symbol and its final rule list contains that symbol alone. Dispatch through
   the resulting property remains untested. The guest inspection follows below.
5. **The source says input improvement was unfinished.** The maintained header
   labels its `READIN` improvement “in progress,” consistent with the retained
   obsolete character-to-symbol pipeline and the unrestricted interning side
   effect.

These findings attach to the pinned files. They do not establish what a
different historical load band, package case mode, or locally patched script
did.

## Runtime probes: System 303-0

### Normal `SYS:` path remains unavailable

The [CADR Xvfb computer-use harness](cadr-computer-use-harness.md) was used on
18 July 2026. The aim was first to test residency, then load only the public
files through the world's normal logical path. No file service or network route
was added to make the test succeed.

| Item | Recorded value |
| --- | --- |
| Session | `doctor-d56-20260718`, generation 1; 2026-07-18 12:10:46–12:17:08 EDT; boot ID `3ee4cfb0-9636-4c5c-8661-a1b04ab7aa07` |
| Load band | `System 303-0`; runtime banner `Experimental System 303.0`, ZWEI 129.0, microcode 323 |
| Disk | base and private-start SHA-256 `bb16e46ad81decfe1efe691d36b6aa4ce3fd4ffb82474365de3520989d397cb5`; base SHA matched after stop and was unchanged |
| Public revisions | L `d1250f90044f09b6c92014a9aef65f9574e1bcbf8a7163004e53cc6dbed0f2d6`; System `4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91`; usim `330d8248ec2e12af071e287920e681600f75df9ffd854aada5f8a64c9adad64d`; usite `8f717978b458b40adf1e238aaf177f5bc54ef46881268e03b787ba57b0d30a0e`; Chaos `db2953fde68d726a605d1d1699bab6c926ef252bd4991f692bae6ee5a634764e` |
| Private source copy | copied at 12:10:43 EDT at the same System, usite, and Chaos revisions |
| Private tree hashes | System `21f5215de973aa6ccbddb817f2d64edd95ee1014c3028a9b0711ea7c741b807e`; usite `adbb720339db225e6635977a869cf3f3d50b507e614b37a976f4a6548d212a81`; Chaos `34ab197641aae909e9a224edc307020fddec263e732207a74573d51dac0daa87`; all matched copy/start state and all changed-since-copy flags were false |
| Emulator | `usim_sha256_at_start` and `usim_sha256_at_exec` both `707a77d23e28ea1c45ae0eb0145dc181fa7ba649b9defc30044d4f847ac2c5be` |
| Machine artifacts | `promh.mcr` `2c667f99f014a7130a55b255d31df02588d9396beace78abfe9325269e4ff3e6`; `promh.sym` `e9e3dd6a541511dd9541ae96b99dae19cb185d8b79fa09959f21fa52224f233d`; `ucadr.sym` `9071decf16fa8f11d7970c4662db0d6e95600fe43ec86ac41c77b37dbd7caa2a` |
| Toolchain | manifest SHA-256 `3adae999bbe420182f22adc2499fcc82449a46eaf580a362de9c0e718fa6b37d`; Guix channel `230aa373f315f247852ee07dff34146e9b480aec`; Python 3.11.14, Xorg 21.1.21, ImageMagick 6.9.13-5, xdotool 3.20211022.1 |
| Selected window | `LOCAL-CADR [running]`, XID 2097202, x=0, y=0, 768 by 963 pixels |
| Ignored run record | `run.json` SHA-256 `c584b2d4a774910d4305b10e849e972225917fc674147a281f9fb5a9a368e67d` |
| Final state | `forced_stop: false`; `state_may_be_incomplete: false`; usim and Xvfb exit status 0 |

Boot input was `7/18/26`, `N`, `7/18/2026`, `N`, and a second `N` required by
the displayed time question. The relevant ordered input was then:

```lisp
(fboundp 'hacks:doctor)
(load "SYS:DEMO;DOCTOR")
```

The first form returned `NIL`: DOCTOR was not resident in this base world. The
load request displayed a login prompt whose host default was `ED-FILE`, then
entered `CHAOS:CONNECT`; the attempted connection named `AMS-BRIDGE-1`, which
the error reported as not responding. Sending `Control-Z` returned to top level
in Lisp Listener 1. This establishes the runtime/load-band boundary and the
normal `SYS:` dependency; it does not exercise the conversation engine.

The screenshot sidecars carry the start-time emulator hash. The separately
recorded execution-time hash above is joined from `run.json`; it is not
silently attributed to those sidecars.

The ignored raw session retains three relevant 768 by 963 captures:

| Local capture | Observation | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | --- | --- |
| `0006-doctor-residency.png` | `FBOUNDP` result `NIL` | `13e475d16e7105d9570ab0ee27ce4373b2e9f1a3cff268ede42868154c8bc87b` | `7587aeb684814edd48a132ce8cfe82ad1b809140baa62577669f6342a6306b2e` |
| `0007-doctor-code-loaded.png` | misleading legacy label; the image actually shows the `ED-FILE` login prompt and `Chaos Connect: 0%` | `132256d18f142158851538234ec75ebca6696d5061aa0f72e1289151c08f1e09` | `7f262cc08bce0def0f3e280ac1eac1c338434584a0d68e4f2849907d2198a13d` |
| `0008-after-abort.png` | connection error, dynamic choices, and return to Listener after `Control-Z` | `1fda4fd7133aaea3be67e31cbfb9f4ac5e71c8c122aaf6b5b58712b6ccb8c675` | `cc9896c4306e323325e12329bf771e851cce1f73a4200e1d177f44322473bfb4` |

These images remain under the ignored session tree. They do not show DOCTOR,
so publishing them beside this application dossier would add screen content
without proving the program's visible behavior.

### Successful raw FILE-bridge conversation

A second fresh session used the harness's isolated `LOCAL-BRIDGE` FILE service.
The bridge exposed the same pinned public System tree under `tree`; raw lowercase
pathname components avoided Lisp Machine pathname canonicalization:

```lisp
(load (fs:make-pathname
        :host "LOCAL-BRIDGE"
        :raw-directory '("tree" "demo")
        :raw-name "doctor"
        :raw-type "lisp"))

(load (fs:make-pathname
        :host "LOCAL-BRIDGE"
        :raw-directory '("tree" "demo")
        :raw-name "docscr"
        :raw-type "lisp"))
```

Both files reported loading into package `HACKS`. Calling `(HACKS:DOCTOR)` in
the original Listener printed the source-defined opening prompt. After clearing
only the old Listener display, the controlled exchange was:

| Researcher input | Observed response |
| --- | --- |
| `I FEEL WORRIED ABOUT PRESERVING COMPUTERS` | `WHAT DO YOU THINK MACHINES HAVE TO DO WITH YOUR PROBLEM` |
| `YOU MAKE ME THINK ABOUT HISTORY` | `OH, I MAKE YOU THINK ABOUT HISTORY` |
| `I REMEMBER EARLY COMPUTERS` | `DON'T YOU THINK COMPUTERS CAN HELP PEOPLE` |

This verifies line submission, keyword selection, pronoun/reflection rewriting,
and scripted reassembly in the maintained runtime. It does not prove every rule,
response rotation, memory fallback, or the scripted Lisp break. Submitting
`10-4` next produced a blank response and left DOCTOR reading in Listener 1.
The apparent lack of a prompt was not a return to Lisp: subsequent forms were
echoed without results, while a newly created Listener evaluated normally.

![DOCTOR responding to three synthetic preservation-history statements](../assets/mit-cadr-screenshots/doctor-conversation.png)

The published image is the exact 768-by-963 framebuffer from the clean
conversation state. It contains public CADR runtime output and researcher-written
input, not a source listing, manual page, licensed Genera material, or private
conversation. Its publication is covered by the
[capture-specific rights review](../screenshot-publication-rights-review.md).

| Item | Recorded value |
| --- | --- |
| Session | `hacks-doctor-d56-d57-20260718`, generation 1; 2026-07-18 12:41:02–12:55:01 EDT |
| Guest and window | Experimental System 303.0; load band `System 303-0`; microcode 323; `LOCAL-CADR [running]`, XID 2097202, 768 by 963 at `(0,0)` |
| Disk | public base and private-start SHA-256 `bb16e46ad81decfe1efe691d36b6aa4ce3fd4ffb82474365de3520989d397cb5`; public base unchanged at stop |
| Source and emulator | System check-in `4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91`; private System tree SHA-256 `21f5215de973aa6ccbddb817f2d64edd95ee1014c3028a9b0711ea7c741b807e`; emulator revision `330d8248ec2e12af071e287920e681600f75df9ffd854aada5f8a64c9adad64d`; start and execution SHA-256 `707a77d23e28ea1c45ae0eb0145dc181fa7ba649b9defc30044d4f847ac2c5be` |
| Curated exact capture | `doctor-conversation.png`, copied without transformation from raw `0015-doctor-clean-conversation.png`; 1,891 bytes; PNG SHA-256 `8b98e85838d96c5b86ff1e51d8174c963c9c81f8ea41e53161390e6856609e8e`; decoded-pixel SHA-256 `cfc6572b2e0472bc784ff35a1b6ca8defa912ed78b9a2968af886db693e84391` |
| Raw sidecar | `0015-doctor-clean-conversation.json`, 4,432 bytes; SHA-256 `8dfd8d378be7f128b826fc896d48985d0307bb5897ff60ca981ec14cfe950cde` |
| Run record | 6,940 bytes; SHA-256 `89cd8f2726471f0bde8efe411c1a142b97f96418e07f3594367d8f406e9b10a6` |
| Shutdown | Clean: `forced_stop=false`, `state_may_be_incomplete=false`, usim and Xvfb exit status 0, public base disk unchanged |

The same session loaded public `HAKDEF` and `QIX` for the separate
[HACKS suite probe](cadr-hacks-display-sound-and-novelty-suite.md#runtime-verification).
All raw captures and the private load-band copy remain under the ignored build
tree.

### The Lisp response, memory and abort on System 303-0

On System 303-0 the scripted Lisp response reaches the debugger before it enters the intended break loop. In a source-loaded Listener, `I WANT TO USE LISP` selected the rule and printed its reply. Evaluation of the bare argument `DOCTOR` then signaled that it was a free variable with no special declaration. Two trials reached the condition. Control-Z at the debugger returned to Lisp Listener 1, where `(+ 17 25)` returned 42. In the same conversation `10-4` had produced silence and accepted the next line.

![Doctor's Lisp reply followed by the free-variable condition](../assets/mit-cadr-screenshots/doctor-lisp-condition.png)

Runtime observation. The two adjacent lines locate the failure between the script's output and entry to BREAK. The [capture record](../assets/mit-cadr-screenshots/index.md#doctor-lisp-response-condition) identifies the private session and selected rectangle.

A read-only query compared the two spellings of Multics, read the loaded RULES property and compared its first element with the symbol. The guest returned `(T (HACKS::MULTICS) T)`. After reloading the engine and then the script, the input `MY ARCHIVE` elicited a response referring to the archive. The first of three identical `QUARTZ` inputs recalled it. The next two inputs advanced through different fallback responses. Control-Abort (host Control+Page Up on this SDL backend) exited the dialogue. The Listener then returned `(0 42)` for the flip-flop value and the arithmetic control.

Session `history-doctor`, generation 1, used the [raw FILE bridge, pinned archives, machine files and toolchain](../compiled-objects-qfasl-relocation-and-unfasl.md#a-complete-ship-inspection-through-the-local-file-bridge). The base and initial private disk both hashed to `4e2ddb91e0f71b70fcc80aff1a8484594251f4765d7f94a5b429b64cca136a00`. The start and execution hashes for usim were both `c1fbc3d7fe0122a9cd76988897f01703030354701db67be360aebd23ad9b946f`. The revision fields for the archive copies were null. Both processes exited zero, both forced-stop and potentially-incomplete flags were false, and the base remained unchanged. Final generation record SHA-256 `28a7da75038488fe11e2b3b5d57ccf159316469abb01290c3c0675fbf5e2213e`. A private six-frame sequence covers entry, conversation, the condition and the return to the Listener (GIF SHA-256 `957033b33a832255198f7672c63991468ccd8dcc82f95b5f4bb97b9bb35c6196`).

| Private checkpoint | PNG SHA-256 | RGB SHA-256 |
| --- | --- | --- |
| `0033-action-115` | `aa0e08a26afcbc5236d071235c2900d215b6d0dada28dae6d76b6d076075277e` | `d99a01058750d49d0c1950969130b85413a4c86e93b69bcc082b5f9d95773237` |
| `0035-action-117` | `454e3f2bb054185f554846a89e0f6e617e0858d0902fd870ee6415a46e18d2c8` | `5e30f1390b4a21ea97a230790e46e7978efa717dfebb7a3fe734bff7ec16ae6c` |
| `0036-action-130` | `597273b2adfde858dbf902a8fec140924b92ac868c874414a035b8d0ed0d8e83` | `eb8afba8cd8478abd28f91d6838c912fb8f6e3bf3aa2f7101736725fb9b760eb` |
| `0043-action-137` | `37578fefc9d48b067a46e6db715ab4b281e09e99e23718530c6fd582783fa83d` | `96046cbc9525a8d205b6e22ac0f7bcc62eadf70ba2417f2ec43f9087767dca10` |
| `0044-action-138` | `72997f558f605aaf947ebf1ec9b9f37c78f24df1821325f3ed13247927cd2d56` | `15a41f9f813cb87d942d09f911f6f1f56fa55d357997d54f4a6d878286551870` |
| `0045-action-139` | `d7447a1e1a35d5c8d84ce0f081103a4dcc2a61c86cc910e8918e3023cd518eff` | `597679ce7ed8fda8b9136e50a99745845c4289f989dcbaa1c8f38802f3a307c5` |

### Re-entry, script reload, and engine reload

In Experimental System 303.0, re-entering Doctor preserved the response
cursors, pending memory reply and flip-flop. Reloading only `DOCSCR` reset
the two tested script cursors and kept the engine's pending memory reply
and flip-flop. Reloading `DOCTOR` followed by `DOCSCR` gave the tested rules
and fallbacks fresh state.

Each branch began by loading the pinned engine and script through
`LOCAL-BRIDGE` in the same private Lisp Listener. Entering `(HACKS:DOCTOR)`
and submitting `MY ARCHIVE` printed `YOUR ARCHIVE`. Control-Abort (host
Control+Page Up) returned to the Listener. At that point, the first ordinary
`MY` response and the first `MY` memory response had been selected, the
latter was pending in `NONE`'s `MEM` fallback, and `FLIPFLOP` was 2.
The `LASTRESORT` cursor had yet to advance.

| Between the seed and the next turn | Ordinary and memory `MY` cursors | Engine memory and flip-flop before `QUARTZ` | Reply to `QUARTZ` | Reply to the next `MY ARCHIVE` |
| --- | --- | --- | --- | --- |
| Enter and abort at the greeting | Both still at alternative 1 | First archive reply pending, flip-flop 2 | `EARLIER YOU SAID YOUR ARCHIVE` | `WHY DO YOU SAY YOUR ARCHIVE` |
| Reload `DOCSCR` | Both unadvanced in replacement rule lists | Same archive reply pending, flip-flop 2 | `EARLIER YOU SAID YOUR ARCHIVE` | `YOUR ARCHIVE` |
| Reload `DOCTOR`, then `DOCSCR` | Both unadvanced in replacement rule lists | No pending reply, flip-flop 0 | `I AM NOT SURE I UNDERSTAND YOU FULLY` | `YOUR ARCHIVE` |

For each row, re-enter and submit `QUARTZ`, abort for the state query,
then re-enter and submit `MY ARCHIVE` again. In the first two rows, the
`QUARTZ` turn set the flip-flop to 0 and advanced `MEM` to the remembered
reply. The reply stayed at the head of its cursor after printing, with no
further response queued. The `LASTRESORT` cursor stayed unadvanced.
In the third row, `QUARTZ` set the flip-flop to 2 and advanced
`LASTRESORT` to its first alternative. `MEM` stayed unadvanced.
Listener queries compared the `MY` RULES and MEMR objects and the anonymous
`MEM` and `LASTRESORT` symbols by `EQ`. All four survived greeting-only
re-entry, the two fallback symbols survived script-only reload, and all
four changed after the combined reload. The query measured the mutable
second element of each rule group and kept the seed's identities in a probe
variable.

The isolated Xvfb session was `doctor-reentry-confirm-20261206`, generation
1, on 6 December 2026. The load band was System 303-0 with
microcode 323. The public base and private start disks shared SHA-256
`4e2ddb91e0f71b70fcc80aff1a8484594251f4765d7f94a5b429b64cca136a00`.
The two `usim` hashes at start and execution were
`c1fbc3d7fe0122a9cd76988897f01703030354701db67be360aebd23ad9b946f`.
The archive inputs had null public-at-start and private-copy-time Fossil
revision fields. The pinned archive identities, matching private source
hashes, machine-file hashes and Nix toolchain are recorded in the
[shared native setup](../compiled-objects-qfasl-relocation-and-unfasl.md#a-complete-ship-inspection-through-the-local-file-bridge).
Both processes exited with status 0, the public base checksum held, and
`forced_stop` and `state_may_be_incomplete` were false. The final
`run.json` SHA-256 is `3c851f1820a2a701dafd8b10741795153fc01e18a36454ed21499bc2a5b6b3e9`.

The three-way session stopped after the combined-reload `QUARTZ` readback and
the next greeting. A separate cold boot, `doctor-engine-reload-check-20261206`
generation 1, repeated that branch through the final `MY ARCHIVE`.
The final readback showed both `MY` cursors at alternative 1, a newly queued
archive reply and flip-flop 0. It used the same disk, sources, executable and
toolchain identities and stopped cleanly with the base unchanged. Its final
`run.json` SHA-256 is `3e8f42682d0212705defd612ae3c1305382289b766b955332eab1f7d516bee5b`.

Both ignored sessions contain ordered XTEST input and outcomes in
`actions.log`, the readback helper `state.lisp`, and raw screenshots and
sidecars. The action-log SHA-256 values are
`fe837b56ce4cb3516c6b75b2eea9b0c4e90fea069fa3950f65de2f2e63e77049`
for the three-way session and
`820a0900cbcf095e42402ccee75887619550afd8b607bbdee261741269e160e3`
for the combined-reload repeat.
The checkpoints below show replies and post-turn Listener state in the
768 × 963 `LOCAL-CADR [running]` window. The last checkpoint is from
the separate cold boot. Each sidecar records the start-time `usim` hash.
The corresponding final run record supplies the execution-time value.
The captures remain private under the session tree. The reviewed
conversation image above covers the visible interaction, and the new
evidence is the comparison of state readbacks.

| Private checkpoint | PNG SHA-256 | RGB SHA-256 |
| --- | --- | --- |
| `0022-verified-reentry-post-quartz-state` | `3ac3b523b98a621b28ca1defc41e9dd4ae4a23371f36d0b25951671118121c53` | `2f8e6bde1d26dedd30dee499c157241935338d648a763eca7e53a932f6421297` |
| `0039-verified-script-only-post-quartz-state` | `908c9042badbe122aa07a4cb7923cf6c0e331e902036a538a997b3d43cd9533f` | `4b011c6631826f4b6e433fc06683251e1ef8ddcf173ba827c01286d8264dd5a4` |
| `0057-verified-engine-and-script-post-quartz-state` | `79a3976a637c91830438a01547925c0e88cbf2ca0c74151f85e397940989ab42` | `01d364c2756832dfaa23f9333f71a4dfa652a44859e32016080f8785718ba726` |
| `0024-verified-engine-and-script-final` | `6b3de7d4f1085a540c32dc1b034e7cc2015bbe89b9cc4dcf3b3c92d8d7df3c9d` | `8fc25e8b5e243fe6ed00877c65b57b7557b8b11125d3eeea1e5bf670edbc6cd4` |

## Open questions

- Who performed the original Multics-to-Lisp-Machine port?
- Where is the exact `DLW; SCRIPT >` generation for the 1977 engine? The
  System 99 DOC copy retains the reminder, and the verified version-6 pairing
  belongs to the later DEMO engine.
- Under which interrupt settings does the old keyboard deliver Call to the private reader?
- What does the System 99 guest do when the historical QFASL calls `QUIT`, and
  which keyboard and editor bindings are effective while its `READLINE` waits?

## Reproducibility and sources

The read-only System 99 input was `FILE.sys99` (134,217,728 bytes,
SHA-256 `867caaa1abc8cc84c40b956cd471380eae4eb218b3ac461349bf18867935064d`),
the sole member of `FILE.sys99.tar.gz` (20,590,672 bytes, SHA-256
`656ec29ebdd5de6de86472a03a1f32a70956a819eb2640261b113573b714cd1d`).
Use the validated local `sys99-audit/read.py` directory reader (SHA-256
`895f2699698663c4eba914a4bd7d63accdbfa9642275b8ee1d2192060e6c30ec`).
With its helper definitions, read the root record from disk offset 44 and use
`entries` and `descend` through DEMO and DOC. Truncate each reassembled
payload to the entry length times its bit width, rounded up to bytes.
For text comparison map hex `8D 89 8C` to LF, HT and FF respectively.
The companion stream source `>IO>qio.lisp.1` is 58,634 raw bytes
(SHA-256 `55dc4c9cdfb03a772694327ffa93bd0007a2362117e4645c406b85a9c7db0711`).

For these two QFASLs, every stored 16-bit unit has a zero high byte. Take
each low byte, map `8A` to hex `0D` and `8D` to hex `0A`, then strip
the high bit from the remaining bytes. Group the resulting seven-bit values
in fives and place them at bit positions 29, 22, 15, 8 and 1 of a 36-bit
word. The low four bits are zero in every word. Take bits 35–20 and 19–4
as two little-endian 16-bit QFASL units. This reconstruction yields the
common QFASL magic and passes the repository's inert inventory under both
opcode tables. The shared opcode subset gives no independent release
attribution. DOCTOR reaches EOF after 2,624 units with no padding
(decoded SHA-256 `33d4ea1ab3c4cb617171dde97214c1ac3695ead68cbc2501bb93863321d836d6`).
DOCSCR reaches EOF after 8,395 units with one zero unit of padding
(decoded SHA-256 `20d3be98a1b13739738bbc97adc14844d04309a2304f6a067f4c4d079cb112a1`).
For metadata and frame references, resolve `INDEX` against the serialized
table starting at octal `40`, keep `EVAL1` inputs as data, and follow the
function-cell stores to their frames. [QFASL inspection and limits](../compiled-objects-qfasl-relocation-and-unfasl.md#inspecting-a-compiled-file-before-loading-it)

The artifact sizes and hashes above can be reproduced with `wc -c` and
`sha256sum`. The structural inventory was made without loading `DOCSCR`: tokenize
the exact file while honoring semicolon comments and slash escapes, parse only
balanced lists, select four-element forms headed by `DEFPROP`, case-fold symbol
tokens, and classify the fourth element. Pattern and response totals then walk
only full `RULES` and `MEMR` property values; one-symbol `RULES` values are
aliases. This method deliberately performs no `EVAL`, interning, or property
mutation.

- Joseph Weizenbaum,
  [“ELIZA—A Computer Program For the Study of Natural Language Communication Between Man and Machine”](https://doi.org/10.1145/365153.365168),
  *Communications of the ACM* 9(1), 1966, pp. 36–45.
- Public System 46 snapshot,
  [`LMDOC; DOCTOR 5`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmdoc/doctor.5)
  and its
  [media-inventory record](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/moon/wall.3#L240),
  Git commit `8e978d7d1704096a63edd4386a3b8326a2e584af`.
- LM-3 System 303,
  [`DEMO; DOCTOR LISP 14`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=demo/doctor.lisp),
  [`DEMO; DOCSCR LISP 6`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=demo/docscr.lisp),
  and the
  [`HACKS` system declaration](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys/sysdcl.lisp),
  Fossil check-in
  `4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91`.
- LM-3 restoration
  [`HACKS` compiler-warning record](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=patch/cwarns-hacks.lisp),
  used only as evidence about the saved build and its stale warning.

Original runtime audit verified 2026-07-18. System 99 media and public source
comparison verified 2026-12-06.
