---
type: Reimplementation Specification
title: Statice Browser 466 input and dispatch
description: Effective keyboard maps, menu and presentation routing, and live dispatch checks for Statice Browser on stock Open Genera 8.5.
tags: [genera, statice, dbfs, dynamic-windows, input]
timestamp: 2026-12-07T13:23:36-05:00
---

# Statice Browser 466 input and dispatch

The stock Open Genera 8.5 Browser with Statice Runtime 466.1 and Browser 466
has **four local keyboard accelerators, 58 inherited keyboard entries, six
top-level menu cells and 13 locally named commands**. Keyboard dispatch changes
with the active reader. Control-N selects a candidate from the Browser command
loop and moves the query cursor in standalone Accepting Values. The Browser
runs on Dynamic Windows and the Command Processor (CP), using a
`dw:define-program-framework` frame, presentation translators and a viewer
typeout window. This evidence identifies the UI substrate directly. CLIM has
no role in the inspected framework or input path.

## Reconstruction claim

This companion covers observable input compatibility for this release. **S**
means readable release source, **B** a compiled release or loaded table
inspection, and **R** an interaction in the stock VLM through the harness.
**Normative language.** MUST gives a pass condition for the named profile. Reserve binary and
pixel-level compatibility for separate evidence. The [Statice system specification](statice-persistent-object-system-reimplementation-specification.md)
covers database semantics. The [application dossier](../statice-persistent-object-and-database-environment.md#complete-browser-defined-command-surface)
has the complete local named command inventory.

## Profile and effective CP keyboard map

**B.** Walk the loaded table starting at `STATICE-BROWSER`. Its traversal is
preorder, left to right. The first key match wins, including an explicit
undefined entry if one is present. The selected profile has no explicit
undefined slots and no conflicting exact keyboard entries in this traversal.
There are no CP prefix closures at any of its 62 entries. The argument
accumulator, register reader and full-command reader still create multi-event
paths. Those paths have separate grammars.

| Table in lookup order | Keyboard entries | Other reachable surfaces |
| --- | ---: | --- |
| STATICE-BROWSER | 4 | 13 local command names, six top-level cells |
| HELP-PROGRAM | 0 | Command Help, Help, Show Documentation, Show Overview. Help cell at menu level `:help` for Left and Right |
| Colon Full Command | 3 | Full command reading and history |
| Standard arguments | 37 | Sign, digit, infinity and Control-U modes |
| Standard scrolling | 18 | Scroll Window, Save Scroll Position, Restore Scroll Position, Scroll Search |

| Exact local input | Selected operation and operand | Echo and state |
| --- | --- | --- |
| Help | DW Help | The Help key itself is echoed, with no extra command-name echo. Starts a typed Help-topic read. |
| Space | Remove Typeout Window | Removes the viewer overlay. The source suppresses the command-name echo. |
| Control-N | Next Candidate, integer | Echo command and operand. With no result set, leave candidates unchanged. Otherwise index becomes `min(index + n, length - 1)`. |
| Control-P | Previous Candidate, integer | Same echo policy. With no result set, leave candidates unchanged. Otherwise index becomes `max(index - n, 0)`. |

Only digit mode and Control-U mode supply the accumulated operand to the two
candidate accelerators. The other modes supply 1. A typed Next Candidate or
Previous Candidate takes its own integer operand, with default 1. Negative
counts expose the one-sided clamp. Moving backward using negative Next can
produce a lower-bound violation, and moving forward using negative Previous can
produce an upper-bound violation. The source sets the selection before it reads
the selected entity. A reconstruction MUST preserve this ordering and verify
the resulting condition and post-error state against a populated fixture.
Zero is an operand and still takes the selection/redisplay path with a current
result.

### Argument and continuation grammar

The argument leaves factor into 37 entries. For each of Control, Meta and
Control-Meta, accept Minus, each digit 0–9, and semantic Infinity (character
code 14). The remaining entry is Control-U. Plain Minus, digits and Infinity
are outside this family. The source initializes argument mode to none and
value to 1. Minus sets sign mode and value −1. Control-U sets Control-U mode
and multiplies the current value by four. Infinity sets infinity mode and
value to the sign of the current argument times 2^40. A digit entered from a
different mode starts a signed decimal value. Appending a digit uses the
current value's sign and magnitude. In particular, after a negative sign and
a first digit 0, the accumulated integer is zero and later decimal digits
use a positive sign.

```text
Browser command wait
├─ Argument character → update mode and value → wait for next accelerator
├─ Local leaf → Help | remove typeout | Next(n) | Previous(n)
├─ Colon or Meta-X → read full command → name → typed operands → submit
├─ Control-Meta-Y
│  ├─ numeric 0 → history menu → select/dismiss
│  └─ other count or no explicit count → initial yank → full command reader
├─ Standard Scrolling
│  ├─ movement → target viewport and direction below
│  ├─ Control-Meta-S → typed CHARACTER register → save captured viewport
│  ├─ Control-Meta-R → typed CHARACTER register → restore if same window
│  └─ Control-S / Super-S / Control-R / Super-R → displayed-string search reader
└─ Other input → top-level fallback, including ordinary command-name input
```

The typed register leaf is one branch for every accepted semantic character
value, keyed by `char-equal`. The character parser and its rejection/editing
paths govern the read. Saving captures the window and position before accepting
the register. Restoring an absent register or one for a different window raises
a command error. The search continuation uses the selected window's displayed
strings and starts from the visible range's start or end according to direction.
A target without the displayed-string protocol causes a beep. Scroll selection
uses the substrate's window resolution. Vertical candidate scrolling also
wakes the Browser, which invalidates and redisplays clipped candidate rows when
a candidate is current.

| Complete scrolling key family | Destination |
| --- | --- |
| Scroll | Vertical forward |
| Meta-Scroll, Back-Scroll | Vertical backward |
| Meta-Less-sign, Home | Vertical start |
| Meta-Greater-sign | Vertical end |
| Super-Scroll | Horizontal forward |
| Super-Meta-Scroll, Super-Back-Scroll | Horizontal backward |
| Control-Scroll | Typeout forward |
| Control-Meta-Scroll, Control-Back-Scroll | Typeout backward |
| Control-Meta-S, Control-Meta-R | Save and restore register |
| Control-S, Super-S | Search forward |
| Control-R, Super-R | Search backward |

Movement uses a screen for none or sign-only and lines or columns for finite
counts. Forward infinity uses the end action. Beginning, end, registers and
search disallow numeric arguments. Use the exact operand treatment in the
[Standard Scrolling companion](dynamic-windows-reimplementation-specification.md#accepting-values).
All names are Genera semantic characters. Host X keysyms, particularly Scroll,
End, Back-Scroll and Infinity, require independent mapping or logical event
injection.

The Browser sets `:unknown-accelerator-is-command t`. An ordinary unmatched
character seeds the command-name reader. Rubout, Meta-Rubout and Clear Input
have input-clearing paths. CP's fallback also has scrolling cases for certain
unresolved scroll or Control-V/Meta-V events. A typed incomplete or invalid
command remains subject to the CP reader's completion and correction rules.
A rejected name cannot invoke a tentative command. Consult the
[Input Editor base map](dynamic-windows-reimplementation-specification.md#input-editor-dispatch-and-complete-base-command-map)
for character editing, history, completion and the effective prefix leaves
after CP or a typed form enters the editor.

## Menus, presentations and modal readers

**S/B.** The six top-level cells are Open Database, Query, Begin Edits, End
Edits, Abort Edits and Help. All six have exact unmodified Left and Right
handlers. For standard cells the gesture enters the generic argument chooser,
so the two buttons may reach the same command through different argument
readers. Open Database advertises reading its argument on Left and an argument
menu on Right. Help directly returns DW Help for either button. An exact
Middle or modified gesture has no corresponding local cell handler. Shifted
or help gestures can still resolve through the Dynamic Windows presentation
context. The Help cell maps to the Browser Help topic. Other menu strings
map to per-command topics. If the named Help record is missing, Help can
return an unavailable-topic diagnostic. Merely loading a program does not
establish documentation availability.

| Presentation or target | Direct gesture or continuation | Result |
| --- | --- | --- |
| Candidate entity row | Left | Select Candidate with the pair of result set and entity. Determine the index within that specific set. |
| Result-set header in Current Candidates or result-set row in Queries | Left | Select Query and select index zero of that set. |
| Functional handle | Left | View Entity only when the active program is a Statice Browser. |
| Attribute name | Middle | Describe Attribute into viewer typeout. |
| Abbreviated set | Right, then choose Display More of the Set | Contextual action has no direct gesture. Re-present the displayed object with expansion formatting. |
| Pop-up image | Generic presentation action | Show Image opens a temporary window and reads one dismissal input. The action declaration leaves physical button resolution to DW. |
| Editable typed attribute value | Right, then Modify this structure slot, or the inherited DW Modify gesture | Apply the supplied value form. Read-only schema attributes omit that form. Writer can transact immediately or update the deferred edit queue. |
| Blank pane or unsupported raw gesture | Dynamic Windows fallback | Allow applicable generic window/presentation actions, otherwise dead input. No local candidate or attribute command follows merely from being in that pane. |

Use the companion [Dynamic Windows pointer dispatch](dynamic-windows-reimplementation-specification.md)
for exact modifier matching, nested presentation resolution, default command and
Operation-menu resolution, and the presentation-blip return. Enumerate three
buttons × 32 modifier states per visible target. Simultaneous button transitions
are encoded by the highest newly down button, and a double click is exposed
as Shift at this boundary. The local Left handlers do not imply Shift-Left.

Accepting Values is a distinct reader during Query criteria and conflict
resolution, and can also be chosen by the menu argument chooser. Its loaded
`ACCEPT-VALUES` table contributes 11 local entries. It inherits Standard
Scrolling then Standard Arguments, giving 66 keyboard entries and no CP prefix
closures. It has no Colon Full Command inheritance. The full
[Accepting Values direct, pointer and field-edit inventory](dynamic-windows-reimplementation-specification.md#accepting-values)
is normative for this context. In particular, Control-N/P move queries,
Control-F/B move choices, Space replaces or chooses, Control-E edits,
Control-D resets, Refresh redraws, Help reports the form bindings, End
validates/accepts and Abort unwinds. Exact Left and Right on Done and Abort
invoke the same respective leaf. While editing a field, the typed presentation
parser and Input Editor own keystrokes. Query criteria parse an operator, then
Space and a typed value except for Any. Completing a criterion adds another
unspecified row for that attribute. Clearing a populated criterion removes its
row. The blank row is a terminal affordance for more predicates, excluded from
the query. Conflict fields offer old, current and proposed values with duplicate
choices removed.

Query from the unopened Browser enters the entity-type argument read, whose
parser requires a schema. Open Database accepts a DBFS pathname, then clears
the prior Browser histories and selected state before locating the schema.
Aborting an argument read precedes that reset. Help's typed selector, command
parameters, criteria fields, and the image read are each separate dispatch
contexts. Browser idle accelerators must not run as local commands while
one of those readers consumes the input.

## DBFS Operations comparison

Stock Server 466.2 loads DBFS Utilities. The loaded `DBFS-OPERATIONS` map
has no local keyboard entries or CP prefix closures. It inherits Colon Full
Command, Standard Arguments and Standard Scrolling in that order. It owns
26 local names. The [19-cell maintenance inventory](../statice-persistent-object-and-database-environment.md#complete-top-menu-inventory)
matches the opened **Statice File System Operations** frame. All 19 loaded
menu entries specify exact Left and Right at `:top-level`. The seven
named commands outside that menu are Copy Statice Database, Delete File,
Expunge Directory, Rename File, Show Dbfs Meters, Show Directory and Show
File. Help here is a local DARC command. The loaded map has no inherited
HELP-PROGRAM row. The frame was opened with the original
`dw::find-program-window` using the DARC program symbol, then selected
with the window's `:select` message. The tested typed name
`Select Activity DBFS Operations` did not resolve in the stock image.

**R.** In the populated fixture, Left on Show All Statice File Systems
opened the namespace argument reader. Return accepted All and listed
STATICE-INPUT on DIS-LOCAL-HOST. Right on Complete Restore while that
reader owned input opened the generic Operation menu on the cell. At idle,
Left on the same Complete Restore cell opened an unsubmitted Accepting
Values form. It presented file system, volume set, sequence, device,
volume host, unit, and detailed progress. The observed defaults were
Cartridge-Tape, DIS-LOCAL-HOST, Cart and No for detailed progress. No
restore was run.

## Disposable storage and native failure on stock VLM

**B/S.** Server patch 466.1 selects Unix pathname input and checks the longest
matching export for free-space accounting on VLM. Patch 466.2 discovers exports
using mount protocol EXPORT, with TCP fallback on UDP timeout, then retains
exports that it can access. The unmodified disk channel accepts only a pathname
whose host passes `neti:ns-eq` against `HOST:`.

**R.** Embedded block storage and ordinary file access are separate on this
world. Attaching `HOST:/session/runtime/statice-probe.file` with minimum length
1,048,576 returned unit 0 and created precisely that many bytes in the
VLM-writable private runtime. Detaching returned true. The stock partition
creator failed during `:create-directory`. A separate bootstrap allocated
32,768-byte and 16,777,216-byte backing files, registered a local
`STATICE-INPUT` DBFS namespace object and called UFS initialization.
Initialization stopped at `:change-properties` on the directory file. Both
operations reported that the embedded file access path had no flavor for
machine type VLM. The failures occur before a usable DBFS can be demonstrated.

A hard link put the same 1,048,576-byte synthetic file in the private NFS
`/work` export. `PROBE-FILE` via `DIS-EMB-HOST:` succeeded and the host
comparison returned NIL. Attaching that pathname failed the host-pathname
type check. This control distinguishes a missing ordinary HOST access path
from failure to allocate a VLM disk channel. The private fixture subsequently
initialized UFS and DBFS and supported a synthetic bank round trip after an
exact-path metadata adapter ran and restored the original function.
[Reproduction and backing-file identities](statice-vlm-page-store.md)

## Live evidence and conformance tests

Reproduce with the [Genera computer-use harness](genera-computer-use-harness.md),
stock world, private application media, and a fresh session. Log in without
an init file, translate SYS to the read-only release tree, disable More, load
Statice-Runtime, Statice and Statice-Browser, then select activity Statice.
For the maintenance and storage controls load Statice-Server and its shipped
patches separately. Enumerate loaded tables read-only with
`cp::map-over-command-table-inheritance`, walking each local accelerator
vector from zero to its recorded length in steps of its modulus. Record each
character's code and modifier bits, handler, and recursively any child
reported by `cp::prefix-accelerator-p`. Read local command and menu records at
each step. This tests registered table shape independently of typing a key.

| Test | Discriminating outcome |
| --- | --- |
| Idle dispatch | Control-N echoed Next Candidate 1. Twice Control-U and Control-P echoed Previous Candidate 16. Control-Minus, Control-2 and Control-N echoed Next Candidate −2. Sign-only and Control-P echoed Previous Candidate 1. Control-0 and Control-N echoed Next Candidate 0. The candidate pages stayed empty. |
| Populated Open and Query | Typed Open Database with the fixture pathname, then Query ACCOUNT. Control-N underlined the first Any field. The inline End presentation accepted both Any fields and produced three candidates. Idle Control-N then selected Beta and showed balance 20. Left on the third candidate selected Gamma. Left on the query row selected its first candidate, Alpha. |
| Deferred edit commit | Typed Begin Edits, opened the balance operation menu with Right, chose Modify this structure slot, and entered 15 for Alpha. End Edits removed the editing label. A separate Listener transaction read bank total 65 after an initial 60. |
| Conflicting edit, Changed/Abort | The Browser queued Alpha at 17 from 15. A separate Listener transaction added 3, so committed total was 68. End Edits with Compare Attributes Changed and Difference Action Abort reported differences and removed the editing label. The viewer still showed 17 from the rejected draft. A new Listener transaction read 68. |
| Conflicting edit, Changed/Ignore | Starting at 18, the Browser proposed 21 while the separate Listener transaction committed 20. The independent total was 70 before End Edits and 71 after Changed/Ignore. The Browser cleared the edit mode. |
| Help ownership | Help opened topic input in the Browser typeout. Space while that read owned the input entered a character instead of dismissing the typeout. Opening Help on an existing menu cell must resolve the menu topic through the Help reader. |
| Exhaust effective CP entries | Compare all 62 normalized Browser entries, all 66 form entries and all 58 maintenance entries, including inherited order, menu levels, and absence of prefix closures. Then inject and trace each handler, including modifiers and unbound neighbors. Expand all semantic register characters and all argument transition classes, including mixed modes, signed zero, infinity and the disallowed-argument path. Distinguish an echoed command from its effect. |
| Reader shadowing | Replay Control-N, Space, Help, colon and invalid input in idle Browser, idle form, and a field edit. Assert selected command, operand, echo, cursor, and whether key or presentation data is consumed or resubmitted. Test invalid pathname and no-schema conditions before database mutation. |
| Pointer and menus | Exercise all button/modifier classes over each menu cell and each presentation type. Assert direct leaf versus contextual menu, real selected object, disabled/inapplicable gestures, and generic fallthrough. Include duplicate result-set headers and a handle outside the Browser. |
| Populated results and edits | With a disposable 466 database, use multiple queries and six distinct entities. Exercise zero, signed and repeated navigation at both bounds. Compare selected set, index, rendered entity and abort/error aftermath. Force a conflict with a second client and independently verify the durable values after Done and Abort. |
| Maintenance | Enumerate the live menu, then compare both buttons on all 19 cells, form Help and Abort, typed-command fallback, empty and populated directory presentations, and destructive commands only through the unsubmitted argument/confirmation reader. |

### Open questions

**TODO-RUNTIME.** Complete per-leaf event dispatch, generic modified-pointer
matrix, register and search continuations, and the remaining populated database oracles, including signed bound failures and multi-query selection.
The loaded tables close the declared CP maps. They do not substitute for the
gesture and state-dependent conformance tests.

The existing reviewed screenshot establishes the unopened frame's layout.
The [reviewed populated Browser crop](statice-persistent-object-system-reimplementation-specification.md#runtime-comparison) shows the selected account. Other captures of dispatch, prompts and failure states remain private. [Previously reviewed Browser screenshot and provenance](../assets/genera-screenshots/index.md#statice-browser-before-opening-a-database)

### Capture provenance

The source and map controls ran in `statice-input-stock-20261207` generation 1.
The populated Browser ran in `statice-input-populated-20261207` generation 1
after initializing its own private store. Captures target main X window
`Genera on DIS-LOCAL-HOST`, ID 4194310 for the populated dispatch, 1200 × 900.
The final column is the ordered XTEST intent/outcome log digest at capture.

| Witness | Capture | PNG SHA-256 | RGB pixel SHA-256 | Action log SHA-256 |
| --- | --- | --- | --- | --- |
| Stock idle | `0005-browser-idle.png` | c1e56208da363565d0a651ce9ea4a84384c7fb7205f95b4a1240c3d64ca04488 | 4f4e0cdf86edd5d2e3263fe1b424f807801f9a30ae57cc6c3106045f9e276346 | a9cfe7a047655f007c13ce565f2ec05556cca2d5ba2aa8329a1623e90692f383 |
| Repeated argument | `0007-previous-repeat.png` | ffd080be6ec38213dd527a89c0c85014e39f8acd320bab0863d6ff498d9a448e | e82b13f6164cc161036abca608e278d25158282fe2e3e24df4de569b9d552c53 | 4534cf0cb85c81dbbedb257b3d20fc04cf93475d4a07656bc1e48c469b9a5e65 |
| Conflicting edit, Changed/Abort | The Browser queued Alpha at 17 from 15. A separate Listener transaction added 3, so committed total was 68. End Edits with Compare Attributes Changed and Difference Action Abort reported differences and removed the editing label. The viewer still showed 17 from the rejected draft. A new Listener transaction read 68. |
| Conflicting edit, Changed/Ignore | Starting at 18, the Browser proposed 21 while the separate Listener transaction committed 20. The independent total was 70 before End Edits and 71 after Changed/Ignore. The Browser cleared the edit mode. |
| Help ownership | `0011-help-key.png` | c3fde70954f2881d3125f7f1892a13acab34afac5ea0af58fc37eb9919f64340 | 7afef8ba05e546b9cf0b9b7718d3768d2368111136b6fd1f29b72cb048d8f755 | e87d2558aa580b02690bfc935b9a978f81ef730c9d89b2b4182810435bff9bcd |
| Maintenance frame | `0038-maintenance-frame.png` | acfe846892c9dd2242804ded1211bee18a09a15d1b9b52e5aa6865f8549d3390 | 8715f3b9dd07f5931ed746ee184e1013873e4ac0871007107541c76311623a5e | 0778a5a251ba7575b5b7572bce9f05f2418a482d426fdd9763cb68bc7e142994 |
| Open Database | `0009-open-retry.png` | 65c938865f0fcb57b887b524f3b61bedc4afb54eb61eb272ae5f42a52e366fdf | 0f8c4507b58fe9617f962ed045c82152ccc0f4b06b6400ebb130fee5575e3fb5 | 088929dea26b028642671b6a783069cfa36333b37300cfaf8432c26acb249476 |
| Form Control-N | `0011-form-next.png` | 80e7602742d1720a4ff30880ca082e5f92dc492491bc2c7ea2adaab9297b7dad | 920ace34df5623a644ac2970f73d80bd5fd1931b2b596d1afc9c466eb9878ce5 | f8d9093937bbe6701ea54a83db29cfae55cf165d85d00c07b44cdad8e1aeb098 |
| Inline End | `0014-inline-end.png` | 22ba2a304055ca3f3de0789629f0bbe864e2008ac169ebb4a07022460580202f | d0f54b983154ab68a378219d56f7d91fc409a9bf34207c17a03fa63504bef356 | b6d2559cca6ec80eae00edbaeaf17d2bacf73fce382af463832e6af5c0d26d76 |
| Browser Control-N | `0015-cursor-move.png` | 2abfcf0755c723f7ae895e0131010d00ba7a9462b763279050411106f0a4aae6 | 7cb2739937f09c131670a3803174da086306edf60a39cfe65c688f90154816bb | b862287b0138f1488be6a635b2f0f7a21017dad24539e8420fee694abe377af1 |
| Queued change | `0023-queued-fifteen.png` | 80e18b922bde0445a547c73834a8ed3c19d9d048bceb9bdbb25b190ad30127c5 | 13578b52700d8fb17434893df3930fb56dbbb04800068fff0139a4ddbfb78c50 | 6bd943b211d842630a413fc1a24f10cb86a8bb70731ac966558b1a91cd5f4278 |
| Independent total | `0026-total-after-edit.png` | a8a79153897bed04170a0e9bae634f3c753c7d1439107ed021907f78e0864851 | af7bd1296a86f8062a62bc788e098d9f0de78e20f26782ca99945963138adf56 | 6364d76cace9cf67252c8d2d866fa23704850a021204d595b92cb56d81b25bce |
| Changed/Abort | `0033-abort-conflict.png` | 18e115b0a64e691383cad5535430ea22b01626007bda814562e9f2bde4415707 | e8caff5f681c2ab48f8282580e0cb1a0919c10cc1a002839060c2b15a3af6b72 | bdf61dda5a9310512a4d558a675b6a65143da7d0cd04e434eb7d95c0dd7ae609 |
| Separate read after Abort | `0034-abort-durable.png` | 9180dcd11f68118da327e59a453750fe8889a351803e288a554c2fa0a260e441 | ad655a9a413b968a7a8b6841e6275c6296579c8da2097b184d749b877cbb9b11 | 6065895e648c4b3abab021ad9974cd7bec3f08dd94a3b65dc6a174362fb5f8b1 |
| Changed/Ignore | `0037-ignore-conflict.png` | 89e7d7c7c717f076450cf2dd086d86ee90b7f0307de97a395d73b7b24f07e571 | 4532fcb31099a7144f1ae59fbab6f1ab8ab131e34088cd479115ededf777b26c | 2246530254dd975ea0289803bc4475bb0e0f36821f26818206242aa3be43ef87 |
| Separate read after Ignore | `0038-ignore-durable.png` | 2d3aa7bdafeae23a18e962858dad1665a11eb0bd98f70f2e6e43a07a09762206 | bb303612ffcca897b4f946e4c30f12fa783a28b898463ef138808b7f561fe1e3 | ba749257d04f7da735a18fef17a17ee8372f4dd73d2610b80529691c800f0a2e |
| Maintenance populated listing | `0043-maintenance-listed.png` | c669286297f07c89ee8722598828e8e9a0e3eb62162516de87baf0e8540ac162 | 905467b258037c54e639db3ea7b83495bf77b30fa2fcc4325942aae02cd0c4e6 | bfae0d4f6b8c74a3a28e69b6da27dc637c8b984704c978570c3b789c2ae36107 |
| Unsubmitted restore form | `0045-maintenance-restore-form-settled.png` | 44bdd50951053b038ba2539214125ed6e1d77cec1d0d536256141a7d4af47694 | fb75dcc7ca6a9fdcbd7bb98a5eb8c712a56a7b64ecd5be26d914bc0aad4c5581 | d467380ddb95fab9d2e4ff60d5e8f5d47283098bf537ccd1534e6ae759fda68c |

The keyboard and menu tables were read with the stock loaded software in
Listener probes. Local map record `statice-maps3.txt` SHA-256
`609273f8d9a82344b2d002caddf6a24909d034aa02245ae157d5803f6646b64b`.
The form and maintenance map record `statice-extra.txt` SHA-256
`c6e3fc009738d0029f764610566b55d017188cff4ea57147cf573961f2657b59`.
The [run profile and storage identities](statice-vlm-page-store.md#artifact-identities)
cover both sessions.

## Artifact and source witnesses

- Licensed `statice/development/browser.lisp.~41~`,
  SHA-256 `7fa700d6a1bbc212e7a7dd1dc2715c49482daca6d781fcf08475421f71fbbb7d`.
  The framework and menu definitions are at lines 90–199 and 395–479,
  criteria at 632–670, the conflict form at 872–904, and local navigation
  and presentation leaves at 995–1106. Loaded `browser.vbin.~4~` SHA-256
  `193f9bed45e9d6b82c7feea9c51080601b788ba739ad5ead3c71537599cdf1c6`.
- Licensed `cp/comtab.lisp.~103~` lines 212–230 covers inheritance.
  `cp/read-accelerated-command.lisp.~142~` lines 124–159 and 695–835 covers
  lookup, mode transitions and full-command reading. `cp/substrate-commands.lisp.~6~`
  covers viewport, register and search commands.
  `dynamic-windows/define-program-framework.lisp.~332~` lines 2133–2519
  covers menu registration and argument choice. `help-program.lisp.~4013~`
  lines 242–319 covers Help. `accept-values.lisp.~244~` defines the form reader.
- Licensed `storage/vlm-disk-utilities.lisp.~1~` SHA-256
  `8f4e7db892a7f5c796fb60559c8c3d6178fe61b6ed206da09afc898e9b30780b`
  covers host pathname checks and attachment. `statice/utilities/setup-statice.vbin.~5~`
  SHA-256 `97dee447e0f6e162ccc3f6fa3533a2bd8be4fb61f56bc28911abcb1c53e3f255`.
  `statice-server-466-1.lisp.~1~` and `statice-server-466-2.lisp.~1~`
  witness the shipped VLM setup path, while
  `embedding/macivory/file-system/emb-host.lisp.~15~` lines 143–169
  explains the observed metadata failure.
- Symbolics, [Statice User’s Guide, 2.0](https://www.chai.uni-hamburg.de/~moeller/symbolics-info/documentation/Statice.pdf)
  and [Statice 2.1 release notes](https://www.chai.uni-hamburg.de/~moeller/symbolics-info/documentation/Release-Notes-for-Statice-2.1.pdf).
  Treat these as versioned manual evidence for activity and workflow, with
  loaded tables and release-source checks for 466-specific dispatch.
