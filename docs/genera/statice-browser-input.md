---
type: Reimplementation Specification
title: Statice Browser 466 input and dispatch
description: Effective keyboard maps, menu and presentation routing, and live dispatch checks for Statice Browser on stock Open Genera 8.5.
tags: [genera, statice, dbfs, dynamic-windows, input]
timestamp: 2026-12-07T14:02:13-05:00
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
counts expose the one-sided clamp. Negative Next can produce a negative index. Negative Previous can advance
past the result vector's logical length, which is its fill pointer. The viewer
uses `AREF`, so an index beyond the fill pointer can still address an allocated
slot. An index outside the allocated dimension violates the array bound. The
source stores the selection before the viewer reads the entity. A reconstruction
MUST preserve this ordering. Separate populated probes are needed for a negative
index, a slot beyond the fill pointer but within the allocation, and an index
outside the allocation.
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

**B/S.** Stock Server 466.2 loads DBFS Utilities. The loaded `DBFS-OPERATIONS`
map has no local keyboard entries or CP prefix closures. It inherits Colon Full
Command, Standard Arguments and Standard Scrolling in that order (58 inherited
keyboard entries total). It owns 26 local command names. The
[19-cell maintenance inventory](../statice-persistent-object-and-database-environment.md#complete-top-menu-inventory)
matches the opened **Statice File System Operations** frame. All 19 loaded menu
entries specify exact Left and Right at `:top-level`. The seven named commands
outside that menu are Copy Statice Database, Delete File, Expunge Directory,
Rename File, Show Dbfs Meters, Show Directory and Show File.

**Reader, dispatch mode and unbound input (S/B).** In the framework source,
`dw:define-program-1` defaults `:kbd-accelerator-p` to `nil` when constructing
the program command table (`dynamic-windows/define-program-framework.lisp.~332~`
lines 313–340), and `dw:read-program-command` (lines 730–865) checks
`cp::command-table-kbd-accelerator-p` unless `:dispatch-mode` forces
`:accelerated-command` or `:accelerated-form`. In
`file/darc/maintenance.vbin.~3~`, `KBD-ACCELERATOR-P` (`0x1526`) takes the
`NIL` fasl-table slot (`0x3f`, the same slot used by `MAKE-HASH-TABLE`
`:ignore-gc` and `:locking` at `0x1176` and `0x1188`, whereas `T` first appears
at `0x0c06`). The same VBIN defines `DBFS-MAINTENANCE-TOP-LEVEL`
(`0x1334–0x13a6`, `0x15ed`), calling `dw:default-command-top-level` with
`:prompt "SFS Operations Command: "` and `:dispatch-mode cp:*dispatch-mode*`
(default `:command-preferred` in `cp/defs.lisp.~5~` line 57). Under that
default, `dw:read-program-command` takes the non-accelerator branch (lines
816–865) and invokes `cp:read-command-or-form` (`cp/command-processor.lisp.~318~`
lines 2380–2416), not `cp:read-accelerated-command`. Ordinary typing at
`SFS Operations Command:` therefore enters the Dynamic Windows Input Editor for
command names (with completion) or Lisp forms, and unknown or incomplete names
follow the command-or-form parser rather than `cp:read-accelerated-command`'s
`:unknown-accelerator-is-command` policy (which itself defaults to `nil` at
`cp/read-accelerated-command.lisp.~142~` line 438). The 58 inherited CP
keyboard entries are active against `DBFS-OPERATIONS` only when a caller
invokes `cp:read-accelerated-command` directly or switches `cp:*dispatch-mode*`
to `:accelerated-command` or `:accelerated-form`.

**Help boundary (S/B).** `DBFS-OPERATIONS` has no inherited `HELP-PROGRAM` row
(`maintenance.vbin.~3~` `0x14d5–0x1524`, confirmed by `statice-extra.txt`) and
supplies no `:help` framework option, so `dw:default-command-top-level`
(`define-program-framework.lisp.~332~` lines 1120, 1138–1148) installs no
`:top-level-help` handler. `Help` is a local `DARC::COM-HELP` command
(`file/darc/commands.vbin.~3~` `0x0ebf–0x1393`) bound to the `:top-level` Help
menu cell (`Left` and `Right`), printing brief guidance about using the top
menu and clicking displayed files or directories. Because `DBFS-OPERATIONS`
defines no `Help` keyboard accelerator, pressing the physical `Help` key at
`SFS Operations Command:` does not run `DARC::COM-HELP` or `dw:com-help`; under
the default `cp:read-command-or-form` reader it invokes `accept`'s command-name
subhelp (`maybe-show-command-name-subhelp`, `cp/command-processor.lisp.~318~`
line 2413) and Input Editor help, and under accelerated mode it falls through
to `cp:read-accelerated-command`'s built-in help.

**Lower-pane presentation translators (S/B).** `maintenance.vbin.~3~` defines
the lower `LISTENER` pane as `DYNAMIC-WINDOW-PANE-WITH-TYPEOUT` (`0x0c7c`).
Both `dw:default-command-top-level` (`define-program-framework.lisp.~332~`
lines 1161–1168) and `cp:read-command-or-form` (`cp/command-processor.lisp.~318~`
lines 2410–2416) establish a `DBFS-OPERATIONS` command input context on
`*query-io*`. Printable-symbol inspection across `file/darc/*.vbin` finds
`DEFINE-PRESENTATION-TYPE` in `fuzzy-backup.vbin` and `volume-librarian.vbin`
and no `DEFINE-PRESENTATION-TRANSLATOR` or `DEFINE-PRESENTATION-ACTION` names.
Absence of an ASCII definer name in a compiled VBIN does not by itself prove
the absence of every runtime translator (macros, companion modules or runtime
registrations can still install translators). More directly, Dynamic Windows
activates global `define-presentation-to-command-translator` definitions
whenever their target command belongs to `DBFS-OPERATIONS`:

- `com-show-directory` (`cp/file-commands.lisp.~167~` lines 989–994) on
  `fs:directory-pathname`, guarded by `:pathname-as-directory`, which
  `dbfs-pathname` implements (`statice/file/dbfs-pathnames.lisp.~30~` line 303);
- `si:com-delete-file` (`dynamic-windows/basic-handlers.lisp.~30~` lines
  439–443) on `fs:pathname` with `:gesture nil` (contextual Operations menu,
  no sequential-access guard, so applicable to `dbfs-pathname`);
- `si:com-show-file` (`dynamic-windows/basic-handlers.lisp.~30~` lines 400–410)
  on `fs:pathname`, guarded by `fs:pathname-sequentially-accessible-p`, which
  `dbfs-pathname` rejects by returning `nil`
  (`statice/file/dbfs-pathnames.lisp.~30~` line 120) while remaining applicable
  to ordinary sequential pathnames; and
- generic DW translators and actions on `t` and `no-type`
  (`dynamic-windows/basic-handlers.lisp.~30~`), including the Operation,
  System, Window operation, Marking and yanking, and Presentation debugging
  menus, Select window, and input-editor selection/yank translators.

**Selective entry findings (S/B/R).** `maintenance.vbin.~3~` (`0x1540`) encodes
`:select-key` with character code `0x0a` (`#o12`, `"Delta"` / `#\Delta` in
`sys2/character-sets.lisp.~66~` line 257; calibrated against
`bitmap-editor.vbin.~3~` `#\}`, `font-editor.vbin.~3~` `#\{`,
`stipple-editor.vbin.~3~` `#\|`, and `concordia/activity.vbin.~2~` `#\W`), not
ASCII `#\D` (`0x44`, Document Examiner's `:select-key` in
`nsage/ddex/examiner.lisp.~81~`). That accounts for `Select Shift-D` opening
Document Examiner on the XL1200 ([XL1200 Operations controls](statice-xl1200-transaction-probes.md#complete-backup-compare-and-restore-on-synthetic-tape)).
Because `dw:define-program-1` (`define-program-framework.lisp.~332~` lines
330–334) registers the activity under `:pretty-name`
(`"Statice File System Operations"` in `maintenance.vbin.~3~`, `0x08dd`/`0x131a`),
the tested typed name `Select Activity DBFS Operations` did not resolve in the
stock 8.5 image (`statice-input-stock-20261207` action 126). Opening the frame
instead succeeded via `dw::find-program-window` on `darc::dbfs-operations`
followed by `:select` (action 130, and `statice-input-populated-20261207`
action 150). Direct live checks of `Select #\Delta` and
`Select Activity Statice File System Operations` remain unexercised.

**R.** Two private Open Genera 8.5 sessions confirm the runtime split between
the frame's default command-or-form reader and controlled CP accelerator
probing. In `statice-input-populated-20261207` (actions 150–170, captures
`0039`–`0045`), Left on Show All Statice File Systems opened the namespace
argument reader (`(namespace to search [default All])`). Right on Complete
Restore while that argument reader owned input (`0041-maintenance-unsubmitted.png`)
did not invoke the menu cell's command handler; inherited DW fallback opened
`Operation on Complete Restore:` offering Marking and yanking menu,
Presentation debugging menu, System menu, and Window operation menu. After
dismissing the menu, Return accepted All, listed `STATICE-INPUT` on
`DIS-LOCAL-HOST` (`0043-maintenance-listed.png`), and returned to
`SFS Operations Command:`. At idle, Left on Complete Restore opened an
unsubmitted Accepting Values form ([reviewed Complete Restore form crop](statice-persistent-object-system-reimplementation-specification.md#complete-restore-on-the-maintenance-frame))
presenting file system, volume set, sequence, device, volume host, unit, and
detailed progress, with observed defaults Cartridge-Tape, DIS-LOCAL-HOST, Cart,
and No. No restore was run.

In `statice-input-conformance-20261207` generation 3 (private captures
`0026-operations-idle.png` through `0031-operations-darc-help.png`), XTEST
inputs against the live `SFS Operations Command:` prompt directly verified the
default `cp:read-command-or-form` reader and Help split:

- bare physical `Help` (`0027-operations-help-key.png`) expanded generic CP
  command-or-form help (stating that a command or form is expected, listing the
  30 effective command names across `DBFS-OPERATIONS` and `Standard scrolling`,
  and showing Input Editor / modifier-Help guidance) rather than `DARC::COM-HELP`;
- plain `q` (`0028-operations-printable-q.png`) echoed as editable input at the
  prompt, and `Return` (`0029-operations-invalid-q.png`) rejected `q` as neither
  a command name nor a symbol with a value while offering `Rubout` correction;
- after Clear Input, Middle on the `Help` menu cell at client `(997, 77)`
  (`0030-operations-middle-help.png`) left the command prompt active with no
  command invoked; and
- Left on that same `Help` cell (`0031-operations-darc-help.png`) echoed `Help`,
  printed `DARC::COM-HELP`'s DBFS Operations-specific usage guidance, and showed
  `Mouse-L, -R: Help.` in the pointer documentation line.

Keep these live frame observations distinct from controlled CP reader probes
that call `cp:read-accelerated-command` directly against the `DBFS-OPERATIONS`
command table with explicit options: that harness separately verified all 58
inherited `DBFS-OPERATIONS` keyboard slots (as part of the 186-slot,
1,296-modifier, and 2,688-menu-lookup guest dispatch check) and resolved typed
`Help` via `:`, `Meta-X`, and `Control-Meta-Y` to `DARC::COM-HELP`, which
exercises the registered command table under accelerated mode rather than the
frame's default command-or-form loop. Physical dispatch of Select Delta and entering the full pretty name remain separate runtime tests.

### Loaded maintenance presentation handlers

**R85.** Generation 8 of `statice-input-conformance-20261207` enumerated the loaded Dynamic Windows handler candidates for four displayed presentation types under a `CP:COMMAND` context with the actual DBFS Operations command table. The lookup returned 41 pairs for `FS:DBFS-PATHNAME`, 42 for `FS:DIRECTORY-PATHNAME`, 41 for `PATHNAME`, and 33 for `(NETI:NAMESPACE-OBJECT :FILE-SYSTEM)`. Each pair names a handler and its declared gesture. There were no duplicate pairs within any type. All four had the following 33 pairs in common.

| Declared gesture | Common candidate names |
| --- | --- |
| `:SELECT` | `DW::EXACT-IDENTITY`, `DW::EXPRESSION-IDENTITY`, `IDENTITY` |
| `:DESCRIBE` | `DBG:SHOW-FUNCTION-ARGUMENTS` |
| `:MENU` | `DW::MENU` |
| `:SELECT-AND-ACTIVATE` | `DW::SELECT-EXPRESSION-AND-ACTIVATE`, `DW::SELECT-AND-ACTIVATE` |
| `:EDIT-FUNCTION` | `SI:EDIT-DEFINITION` |
| `:DISASSEMBLE` | `DBG:SHOW-COMPILED-CODE` |
| `:MODIFY` | `REPLACE` |
| `:SELECT-OBJECT` | `DW::SELECT-OBJECT` |
| `NIL` | `SI:SHOW-DEFINITION-DOCUMENTATION`, `FLAVOR::SHOW-FLAVOR-COMPONENTS-OF-FUNCTION-SPEC`, `FLAVOR::SHOW-FLAVOR-DEPENDENTS-OF-FUNCTION-SPEC`, `FLAVOR::SHOW-FLAVOR-OPERATIONS-OF-FUNCTION-SPEC`, `FLAVOR::SHOW-FLAVOR-INSTANCE-VARIABLES-OF-FUNCTION-SPEC`, `FLAVOR::SHOW-FLAVOR-METHODS-OF-FUNCTION-SPEC`, `FLAVOR::SHOW-FLAVOR-INITIALIZATIONS-OF-FUNCTION-SPEC`, `FLAVOR::SHOW-GENERIC-FUNCTION-OF-FUNCTION-SPEC-1`, `SAGE::COM-SHOW-DOCUMENTATION-FOR-FUNCTION`, `FLAVOR::SHOW-FLAVOR-COMPONENTS-OF-INSTANCE`, `FLAVOR::SHOW-FLAVOR-DEPENDENTS-OF-INSTANCE`, `FLAVOR::SHOW-FLAVOR-OPERATIONS-OF-INSTANCE`, `FLAVOR::SHOW-FLAVOR-INSTANCE-VARIABLES-OF-INSTANCE`, `FLAVOR::SHOW-FLAVOR-METHODS-OF-INSTANCE`, `FLAVOR::SHOW-FLAVOR-INITIALIZATIONS-OF-INSTANCE`, `DW::EDIT-PRESENTATION-HANDLER`, `DW::INVOKE-PRESENTATION-INSPECTOR` |
| `:SYSTEM-MENU` | `DW::SYSTEM-MENU` |
| `:WINDOW-OPERATION-MENU` | `DW::WINDOW-OPERATION-MENU` |
| `:PRESENTATION-DEBUGGING-MENU` | `DW::PRESENTATION-DEBUGGING-MENU` |
| `:REPRINT-DIFFERENTLY` | `DW::REPRESENT-DIFFERENTLY` |
| `:EDIT-VIEWSPECS` | `DW::EDIT-VIEWSPECS` |

The three pathname types also had eight candidates: `SI:COM-LOAD-BINARY-FILE` and `SI:COM-SHOW-FILE` for Select, `SI:COM-EDIT-FILE` for Edit Function, and `HCI::COM-HARDCOPY-FILE`, `SI:COM-SHOW-DIFFERENCES`, `SI:COM-UNDELETE-FILE`, `SI:COM-DELETE-FILE` and `SI:COM-LOAD-FILE` with NIL gestures. Only the directory presentation added `SI:COM-SHOW-DIRECTORY` for Select. A NIL gesture can contribute a contextual menu item. Object testers, the command context and the presentation under the pointer still govern delivery. Exercising those predicates on each displayed live object remains a separate test. For example, Show File appears in the DBFS pathname candidate list, but its sequential-access tester rejects a DBFS pathname. Invoking every registered candidate on every object would give a different interface.

**Reproduction.** Load the [census helper](../../scripts/statice-maintenance-census.lisp) into a disposable Listener after loading Server and DBFS Utilities. Call `CL-USER::MUSEUM-MAINTENANCE-CENSUS` with a fresh writable pathname. It records start/end markers and walks every bucket returned by `DW::PRESENTATION-CONTEXT-MOUSE-HANDLERS-SEARCH` for each displayed type. It preserves each returned bucket’s member order. The four typed sections of `maintenance-handlers.txt` totaled 8,198 bytes, SHA-256 `55ddbbcb880495d8a3fea2438816d8454dfdc66ce00c440f488e7f64bb29758d`. Private frame `0037-maintenance-census` at 18:59:17Z on 2026-12-07 had PNG/RGB hashes `b1a303fbf8957d7474d99df3277bebd8931005f6625e052c7dccd61dfe3b6430` and `2bc28b27ee53a799020dd67fe2766e224bde041b17ed4a9dba3783b9eea1f9d3`. The 16 action records had hash `f0f74710f6fbb72196e9b7e26a49ae04a24b74d14f73c32868b77a3bfec2ca03`. The supervisor observed the shutdown prompt, sent yes, saw acceptance and cleanup, then forced the VLM after a confirmed stall. The orderly flag was false and the private VLOD digest was unchanged.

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

### Guest dispatch conformance

**R, semantic injection.** In `statice-input-conformance-20261207`
generation 3, the original CP reader consumed character objects queued with
`:force-kbd-input` on a disposable Genera Listener. The three supplied tables
were the loaded Browser idle, Accepting Values, and DBFS Operations tables.
The form probe installed an integer query on a real Accepting Values stream
to give Space, Control-E and Control-D a highlighted query. The receipt
identified that exact query in the returned edit command and recorded the
edit-old and reset flags. A probe reads each selected command and operands
without executing the command body. This preserves the separation between
dispatch conformance and actual application state changes.

| Guest check | Verified coverage |
| --- | --- |
| Effective CP dispatch | All 62 Browser, 66 form and 58 maintenance entries, including six full-command cases. Colon and Meta-X read Help in the two tables that inherit them. Control-Meta-Y submitted the prefilled history text. Browser returned DW Help and maintenance returned DARC Help. No CP prefix closures appeared. |
| Modifier lookup | All 16 keyboard modifier values for every mapped key code in each table, 1,296 lookups in total. The exact registered entries resolved and the other combinations missed. |
| Numeric arguments | All 37 initial numeric leaves in each table and 36 mixed-mode sequences per table. The checked transitions include negative signs, digit continuation after signed zero, compound Control-U, positive and negative infinity, and infinity after zero. The Scroll leaf returned the expected mode and operand. A count before Meta-Greater-sign entered the disallowed-argument path. |
| Register continuation | The real Save Scroll Position and Restore Scroll Position commands accepted all 95 printable ASCII characters on the Listener viewport. Each trial started with an empty private register table. All 15 modifier combinations on A timed out while the save reader waited, without creating a register. The timeout establishes a wait in the Listener input path. The released CHARACTER parser accepts a direct character or one carried by an activation or blip-character wrapper. |
| CP fallthrough | Unbound plain Q and Super-N missed lookup in all three tables. With CP's unknown-reader option explicitly enabled, Q was returned to a probe reader as the seed. Rubout and Clear Input bypassed the seed reader. Control-V entered the CP scroll fallback and the following explicit Scroll returned normally. These are controlled reader settings. Each application's physical fallback is a separate observation. |
| Pointer menu selection | The loaded DW menu cache resolved 2,688 button/modifier queries over 28 menu targets, including Browser Help at its two distinct menu levels and the two form exit targets. Each target matched plain Left and Right only. This tests menu handler selection before argument collection, generic presentation fallback and screen hit testing. |

The tracked [guest driver](../../scripts/verify-statice-input.lisp) records a
tokened begin and end marker, queued input, CP reads, loaded lookup results,
numeric transitions, and returned operands. Stage it through the private
`/work` export after loading the shipped systems and invoke
`CL-USER::VERIFY-STATICE-INPUT` from a disposable Listener with a fresh output
pathname, matching token, and suite `:maps`, `:dispatch`, or `:registers`. A fresh
checkout can produce its own baseline in a separate `:maps` invocation.

```lisp
(load "DIS-EMB-HOST:/work/verify-statice-input.lisp")
(cl-user::verify-statice-input "DIS-EMB-HOST:/work/maps.txt" "maps" :maps)
(cl-user::verify-statice-input "DIS-EMB-HOST:/work/dispatch.txt" "dispatch" :dispatch)
(cl-user::verify-statice-input "DIS-EMB-HOST:/work/registers.txt" "registers" :registers)
```

From the host, with `$work` pointing to that session's private export:

```sh
agent-job -- scripts/verify-statice-input.py \
  --baseline-receipt "$work/maps.txt" maps \
  --receipt "$work/dispatch.txt" dispatch \
  --receipt "$work/registers.txt" registers
```

The [host verifier](../../scripts/verify-statice-input.py) also accepts the two
retained inventories with `--retained-maps statice-maps3.txt statice-extra.txt`.
Both routes compare loaded map order and exact bindings and check the returned
command and operands. The map baseline is a separate inspection of the same
selected release. The retained comparison additionally detects drift from the
earlier generation.

The dispatch receipt `dispatch-g.txt` is 472,075 bytes with SHA-256
`b32ab46480e9fd58056a36c22e994c6ae57084b250fdec95041251fbfcc980e8`.
The private `0023-dispatch-g.png` frame is the Listener at the end of this
run. Its XTEST action log records bootstrapping and submission of the
driver call. The queued guest events appear in the receipt. The map baseline
`maps-g.txt` is 349,522 bytes with SHA-256
`f88dfda5b83b49903ebd7e6f1578c58b94b5ff4f6b0013e35403a77348fff96b`.
The register receipt `registers-g.txt` is 4,504 bytes with SHA-256
`af91b5c2c2f94ceef434bd15839d1aea8b2921d08aad968f728ba8b9e504ba72`.

### Open questions

**TODO-RUNTIME.** Replay the remaining presentation edges in real Browser
windows. Exercise a functional handle inside and outside the Browser,
duplicate result-set headers, the abbreviated-set expansion and pop-up image
dismissal, edited versus read-only attribute values, and exact versus generic
fallback on modified gestures. The retained populated run exercises a candidate
row, a query row, the right-click path for an editable number, and the inline
End presentation. The maintenance captures exercise the context change between
an idle command cell and that cell during the namespace argument read.
Also exercise search text and abort, the Control-Meta-Y zero-count history
menu, criteria field editing, and populated candidate indices on both sides of
the logical and allocated bounds.

The reviewed unopened-frame capture establishes the menu and pane layout.
The reviewed populated crop shows the selected account. The [Operations form excerpt](statice-persistent-object-system-reimplementation-specification.md#complete-restore-on-the-maintenance-frame) records the restore reader. The dispatch, prompt,
and failure captures below are private session evidence. [Unopened Browser
capture and provenance](../assets/genera-screenshots/index.md#statice-browser-before-opening-a-database)
[Populated Browser crop](statice-persistent-object-system-reimplementation-specification.md#runtime-comparison)

### Capture provenance

The conformance generation used stock `Genera-8-5.vlod` at 54,804,480
bytes. The base and private images had SHA-256
`a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672`
at start. Generation 3 records no private world hash change. The job exited
137 and harness fallback recorded `forced_stop` and
`state_may_be_incomplete` as true. The completed guest receipts and XTEST
captures precede that termination. The run used the private Bubblewrap
filesystem, user, process and network namespaces, a local NFSv2 media peer,
and Xvfb 21.1.21 with MIT-SHM disabled. Guix was on
`230aa373f315f247852ee07dff34146e9b480aec` with Python 3.11.14 and
xdotool 3.20211022.1. The main X client was window 4194310,
`Genera on DIS-LOCAL-HOST`, at 1200 × 900.

| Generation 3 execution input | SHA-256 |
| --- | --- |
| Debugger | `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| VLM | `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7` |
| X compatibility preload | `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1` |
| Private-network compatibility preload | `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7` |
| RFC 868 responder | `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb` |
| Configuration | `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086` |
| Guest probe | `adae96896a634d00c61b6421db8d915b1b1a29745a155f8628bad75883ec170c` |

| Generation 3 witness | Capture | PNG SHA-256 | RGB pixel SHA-256 | Action log SHA-256 |
| --- | --- | --- | --- | --- |
| CP Listener receipt | `0023-dispatch-g.png` | 29ebeed158f9eac2b0e628bbe9ab9d9c385a5b70aae71d30f1bc2f5f36caa46b | 2c47d539aabefb662c22864275fd0ef94063401efc6a3edac0a1de28a93314cc | 11919619eb452526f9d365ef251ff6828505c8d9a4a7e31e3ead01534373b536 |
| Register receipt finished | `0025-registers-g-finished.png` | 543b9d83e3382b38105a4dc1a73c8ecc77bc39ede503a7a394fc057258384de9 | 3899b8f69f2fd32f5039731fe45eac2dbd2c43b68ebb791e5d9539dedc188d92 | 398663429a0690e3fbf52e95d61939023ada3473262009eca28e257238189d7f |
| Operations bare Help | `0027-operations-help-key.png` | a01e8284bacff0a93a8a7d5d83e0dba5f0406a8c0b20116b683edae14e1c020c | 303711ea3fb69cb1c4e0871b662d2227987faf581792b3a3539c3d8927af73e3 | e41d8116b858e218244656aef9c0a37a3816faf0a768e68670ca056445bb5551 |
| Operations printable Q | `0028-operations-printable-q.png` | 152d1a229e9fa66e0ac153d12e74d71488ee4b90836597a8e543390c682f5d66 | a00ee1fa196ec4b21a02d1740e2c6b9015736071e01ce2e40014dc4ab2b4298a | dcef63122fbb0cbb65c5f7830b49dc7334d318999ce1d90de31d9fafe82dce5b |
| Operations rejected Q | `0029-operations-invalid-q.png` | a3945bef2d17f6c2b3db3931c6b427d779f687077ef1735154bf12a294e0f545 | 2f569aa0e5f28cff5c46998fc4308d7503e0b4a0e4505dc9b7ce2061377f67a5 | 4d97f1ca0af501034a1b260a5d14eb6aaede46d33f7a9144ad8763f0f5553407 |
| Operations Middle over Help | `0030-operations-middle-help.png` | bd3f64986c6198b579f833775017dc0db1fed0df2187d831b0bdd081d1e56ae2 | 656a345b4777adf7a16931557e4899b56fe182c0eb9760fe4fecc866d1a0aca3 | 3ba3dbef5486ae50abc7b0c1205cb35494706ab333f9362fb5b1ce4173bc66b0 |
| Operations Left over Help | `0031-operations-darc-help.png` | 151db26bac9ee649056d5e57ddd43a65e329963e0561bf04d6c98c46c7172fa4 | 6bb261c550bb30542dda6a99763f38b73ab098f76064f906a2d16341035a20f4 | 07444a5bd55676566f5ad03b03a66e525b4fedd797772085437187966fd8dbeb |

The source and map controls ran in `statice-input-stock-20261207` generation 1.
The populated Browser ran in `statice-input-populated-20261207` generation 1
after initializing its own private store. Captures target main X window
`Genera on DIS-LOCAL-HOST`, ID 4194310 for the populated dispatch, 1200 × 900.
The final column is the ordered XTEST intent/outcome log digest at capture.

| Witness | Capture | PNG SHA-256 | RGB pixel SHA-256 | Action log SHA-256 |
| --- | --- | --- | --- | --- |
| Stock idle | `0005-browser-idle.png` | c1e56208da363565d0a651ce9ea4a84384c7fb7205f95b4a1240c3d64ca04488 | 4f4e0cdf86edd5d2e3263fe1b424f807801f9a30ae57cc6c3106045f9e276346 | a9cfe7a047655f007c13ce565f2ec05556cca2d5ba2aa8329a1623e90692f383 |
| Repeated argument | `0007-previous-repeat.png` | ffd080be6ec38213dd527a89c0c85014e39f8acd320bab0863d6ff498d9a448e | e82b13f6164cc161036abca608e278d25158282fe2e3e24df4de569b9d552c53 | 4534cf0cb85c81dbbedb257b3d20fc04cf93475d4a07656bc1e48c469b9a5e65 |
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
  `cp/read-accelerated-command.lisp.~142~` lines 124–159 and 695–832 covers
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
