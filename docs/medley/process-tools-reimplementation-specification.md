---
type: Reimplementation Specification
title: Medley Process Status Window and Who-Line reimplementation specification
description: Release-bounded lifecycle, input dispatch and safe conformance oracles for the native Process Status Window and Who-Line in pinned Medley full.sysout.
tags: [medley, interlisp, process-status, who-line, input, reimplementation]
timestamp: 2026-12-13T08:10:51Z
---

# Medley Process Status Window and Who-Line reimplementation specification

## Status and reconstruction claim

Recreate two different views of guest Lisp state: **PSW** is an ordered snapshot of
process names with an independent row selection, a command grid, and a disposable
stack pane; **Who-Line** is a periodically refreshed, clickable view of guest context.
The profile is **PT-FULL**: cold Linux x86-64 `full.sysout`, `MEDLEYDIR-INIT.LCOM`,
[release `medley-261130-635f9f8f_260319-9259716e`][release], stock configuration, classic
X11 Maiko `9259716e`, private 1200×800 guest viewport (1222×822 selected X client).
This contract does not cover historical releases, other sysouts, customized entries,
scheduler internals, SPY, BREAKDOWN, drop-in API/binary compatibility, or pixel/timing
identity. Administrator leaves are inventoried but not executed in the oracle.

## Compatibility profile and levels

| Level | Contract |
| --- | --- |
| PT0 | Recreate the stock data model, ordered rows/fields, dispatch tree and invalidation/repaint boundaries. Historical source semantics identify unexecuted leaves; do not certify those leaves as runtime-equivalent. |
| PT1 | PT0 plus the safely exercised behavior: PSW placement/selection/WHO?/BT, independent Close, both process-list invalidations, and Who-Line readtable preview/cancel/Close/reinstall, Ctrl Add/Remove previews and cancellation, and a visible clock update without input. |

## Normative language and evidence ledger

`MUST` specifies effects within the named profile and level, not prescribed code.
`S-P` is pinned [`PROC`][psw]; `S-W` is pinned [Who-Line][who-install]; `S-I` is the
[inherited native input/menu contract](window-menu-reimplementation-specification.md#architecture-state-and-precedence).
`A` is the pinned shipped artifact and runtime inventory read without evaluating
callbacks from records. `R` is the isolated PSW and readtable test; `R0` is the earlier
[PSW/Who-Line witness](system-observation.md#ui-substrate-runtime-provenance-and-limits).
`R-WHO` is the separate isolated stock modifier-preview and clock test, using only
public pointer interactions and final Exec logout.
`M` is [*Interactive Programming Tools*][manual], §6.1.6, and the [Who-Line manual][who-manual];
manuals explain supported operation, not actual dispatch in the pinned image.
`TODO-RUNTIME` names excluded confirmation, not a claim that a path fails.

| Surface | Strongest evidence and boundary |
| --- | --- |
| Native UI and effective stock menu/field order | `S-P`, `S-W`, `S-I`, `A`: menus and descriptors match inspected boot records; records do not prove their compiled bodies. |
| PSW lifetime and stale refresh; independent inspection | `S-P`, `R`, `R0`; manual «refresh» does not require retaining the old window object. Rebuild on changed ordered names is source-visible. |
| Who-Line update, field hit rules, optional fields and modifying choices | `S-W`, `A`, `M`; `R`/`R0` cover stock readtable preview/cancel and display lifetime. `R-WHO` shows Ctrl routing to both chooser previews, their visible labels/order, and cancellation without a setting choice. Optional fields and modifying choices remain source-only. |
| Who-Line clock and timing; process administration and custom callbacks | `R-WHO` shows a displayed minute change with no input; `S-W` explains periodic update and time caching. Exact timing, administration and custom callbacks have no live confirmation. |

## Data model, ownership, and lifecycle

### PSW

`S-P` [construction][psw], [dispatch][psw-dispatch] and [invalidation][psw-refresh]:

- The process subsystem owns the ordered registry and TTY owner. PSW owns a singleton
  parent with two attached **menus** (not OS windows), a saved ordered list of process
  names, a selected name and one optional native backtrace window. Screen selection
  and TTY ownership are separate. Process actions resolve the selected name again
  when dispatched; they do not keep a stale pointer to a registry object.
- From the Background Menu, `PSW` requests a placement region. A programmatic position
  bypasses placement; `WHERE=T` reuses the previous lower-left when an old window
  exists and moves the bottom down if a taller replacement exceeds screen height.
  Build dimensions from both menus, centering the process menu above a four-pixel gap
  and the command grid. Close an existing PSW before installing the new process-menu
  global. Only a surviving selected name is shaded after reconstruction. Closing the
  current parent clears its window and process-menu references, not the selection
  name or the cached command menu. `R` exercises placement and refresh; no cell-pixel
  or arbitrary placement conformance is claimed.
- When an eligible active PSW goes stale, save the ordinary button callback once,
  set the refresh callback, and invert the light-gray shade once. Repeated invalidation
  while this callback is installed does not repeatedly invert. The next routed
  ordinary button action compares saved names against current names in order. If a
  name differs, replace the parent at its prior position and **do not replay** that
  activation against the new menu. Otherwise undo shading, restore the old callback,
  and invoke it for this activation. The source walks the two lists in parallel;
  do not substitute unordered name-set equality or assert a separately checked
  length mismatch. `R` exercises one leading insertion and removal, not every
  registry order or unchanged-but-invalidated case.
- A successful BT-family command creates or reuses an attached pane. Its default
  extent is 320 guest pixels high and parent-width, at the top if the parent has
  insufficient room below, otherwise below. Output resets before tracing; display
  scrolling is disabled, and a pane-local Close must not close the parent. Move,
  Shrink and Bury are delegated to the parent. The trace uses the chosen process
  frame (`PROCFX`); the active-process marker instead uses the callback frame name.
  Release a temporary stack pointer after a normal trace. Exact failure unwinding
  of the trace printer and viewport overflow are not runtime-characterized.

### Who-Line

`S-W` [installation][who-install], [periodic update][who-update] and [monitor macros][who-lock]:

- One native window holds ordered entry records: name, value form, measured name
  start/value start/value end, previous rendered value snapshot, callback, reset
  form and inversion state. Its default is untitled, white, top-center, border 2,
  bold Helvetica 8 names and Gacha 8 values. Field widths reserve a configured
  character budget in widths of `A` in the value font plus separator space; visible
  value length, clickable extent and window ownership are distinct. The stock
  descriptor order is `Pkg`, `Rdtbl`, `Tty`, `Dir`, `VMem`, `Time`.
- Install allocates a window/monitor only if the existing reference is not a window.
  Under its monitor, mark invalid, open/reconfigure, lay out descriptors, mark valid,
  and redisplay. This is not atomic with respect to a configuration error; no
  rollback to the old descriptor set is promised. Ordinary Close makes the view not
  open, distinct from deleting its descriptors or stopping guest processes. Reinstall
  reopens/reconfigures it using configured entries; `R` records open and valid as
  distinct predicates, not successful VM save or restoration.
- Full redisplay clears every entry's inversion flag before force-updating values.
  Forced update evaluates each eligible entry's reset form, calculates its value and
  paints a clipped value cell. Periodic update (configured 100 ms, stored in ticks)
  skips idling and does not wait for another monitor holder; only an open valid view
  gets painted. Already-owned monitor and newly acquired monitor are distinguished
  on release. Skip inverted entries during a refresh. Compare against a copied
  previous value, so destructive reuse of a returned buffer does not hide a value
  change. Reset the update timer after the periodic attempt; this is not a hard
  refresh deadline. Time is independently cached until the next minute; VMem is
  guest page utilization with a consistency mark, never host RSS. In `R-WHO`,
  an open stock bar displayed `08:05` and then `08:06` with no guest input in
  either capture's journal prefix. That is a display observation, not a
  measurement of the timer tick, repaint latency, or monitor contention.
- Default values derive from the current TTY process and guest state, not pointer
  focus. Package uses nickname or name with a colon; readtable has a name or
  `Unknown`; Tty is the process name; Dir caches/displays its guest connection and
  updates the list of known directories. The installed update code may evaluate
  entry/reset forms; a reconstruction that accepts arbitrary custom descriptors
  cannot assume they are side-effect-free. This profile covers stock descriptors.

## Complete input and gesture binding trees for the declared surfaces

These are application-owned roots plus their inherited routes. The
[Medley native window menu dispatch specification](window-menu-reimplementation-specification.md)
is normative for generic Background/Window/Icon menus, clipping, popup tracking,
abort and inherited Help. Neither of the two applications installs a keyboard
command map, numeric argument, keyboard accelerator, key-prefix tree, presentation
translator or application Help program in these stock paths (`S-P`, `S-W`);
unmatched keystrokes remain with the TTY/underlying reader subject to inherited
menu abort handling. Buttons are guest left/middle/right, not host window-manager
bindings. No distinct repeated command is generated by simply holding: native
tracking dispatches one selected leaf per qualifying button cycle. Safe tests cover
listed left-button cases; untested modifier combinations are source-derived.

### PSW: state and command grid

- Empty desktop Right hold → Background → `PSW` → placement outline → Left commit;
  cancel and other leaves are inherited. An unmodified Right-only gesture on PSW
  or backtrace reaches native Window commands; the attachment forwards Move, Shrink
  and Bury to its parent and handles Close locally. Native right-only dispatch occurs
  before ordinary process/menu routing (`S-I`, [window dispatch][window]).
- The ordinary attached-menu gesture on a process row shades/selects that name only;
  inside the command grid it dispatches the chosen operation with button information.
  Left is witnessed; no separate application-owned Middle action. Non-row interior
  does not select a row. A stale view shadows the **ordinary** button path with
  refresh first; it is not a new owner for generic right-only Window commands.
- The grid has three columns and four rows. The native `ITEMS` record is visual
  row-major (left-to-right within a row, then top-to-bottom); the table below uses
  explicit `(column,row)` coordinates to group command families. If process scheduling is off every button
  command prints a diagnostic. `WHO?` then has priority even without a selection;
  all others require a selected name. No selection is a no-op; an unresolved name
  diagnoses failure without acting on another process.

| Grid position (column,row) | Leaf | Exact source route after applicable guards (`S-P`) |
| --- | --- | --- |
| 1,1 | `BT` | Backtrace detail bits `0`; safe observed stock command. |
| 1,2 | `BTV` | Backtrace detail `1`. |
| 1,3 | `BTV*` | Backtrace detail `7`. |
| 1,4 | `BTV!` | Backtrace detail `39`; may expose arguments and must not be used on real data in this oracle. |
| 2,1 | `WHO?` | Shade/select the current TTY owner's name, never assign the TTY. No owner diagnoses failure; no selected process needed. |
| 2,2 | `KBD←` (`KBD_` record) | Assign TTY to resolved process. |
| 2,3 | `INFO` | No hook → diagnostic. Non-lambda list hook → evaluate in target; otherwise apply hook in target with process and initiating button. Not a guaranteed read-only operation. |
| 2,4 | `BREAK` | Enter process break handling. |
| 3,1 | `KILL` | System process or `EXEC` → confirm with Left or abort; other processes skip confirmation. Delete, wait boundedly for deleted flag, then rebuild and abort old handler continuation if invalidation was installed. |
| 3,2 | `RESTART` | Delegate to `RESTART.PROCESS`. |
| 3,3 | `WAKE` | `WakeUp Value` → cancel does not wake; `NIL` label passes NIL (distinct return token); `T` passes T; `Other` → native `PROCESS.READ` prompt, pass first element of nonempty list or abort. |
| 3,4 | `SUSPEND` | Suspend resolved process except the dispatching process itself. |

### Who-Line: field paths, modifiers, and fallthrough

`S-W` [dispatch][who-select], `S-I` [window dispatch][window]: right-only with no custom
right override is native Window dispatch; Close is safe and inherited. On an ordinary
button callback, first raise, sample current key/mouse state under the monitor, then
choose the `Edit` or `Ctrl` branch **before** field hit-testing. Otherwise track while
a button is held: test pointer within window and field interval (inclusive from name
start through value end), with a non-nil callback. Invert only the current qualifying
field; reverse that when tracking changes. Exiting the window clears the candidate;
release unhighlights, then invokes the last qualifying callback and evaluates its
reset form on normal return (even if the chooser was canceled). A gap or a field
without callback invokes nothing. Shift is sampled by certain callbacks, not a
second bar-wide command. Inherited Copy/window-entry precedence remains in the native
router. No extra per-field button binding is installed. `R-WHO` distinguishes
ordinary Left on `Rdtbl` (readtable preview on release) from host `Control_L`
held through Left down and dragging (entry chooser route at the same origin).
Releasing on the first or second parent row opens its own second-stage menu;
click outside that menu to dismiss without choosing an entry. An unmodified
held drag from the same origin to the first row's coordinates leaves no chooser
visible. These results are for the pinned X map; `Edit`, alternate host modifiers,
and multi-button combinations are not asserted by the live oracle.

| Field or prefix | Stock nested leaves and completion (`S-W`) |
| --- | --- |
| `Pkg` | `Select package`: existing main packages from INTERLISP, XCL-USER, USER in that order; then other packages sorted by preferred nickname/name; then existing system packages in this order: `LISP`, `XEROX-COMMON-LISP`, `D-ASSEM`, `FASL`, `KEYWORD`, `CASH-FILE`, `SEDIT`, `SYSTEM`, `COMPILER`, `HASH-FILE`, `CONDITIONS`, `DEBUGGER`, `LOOP` ([source][who-package]). A package choice sets the TTY process package; Shift at choice instead inserts canonical package name and colon. Cancel leaves package unchanged. |
| `Rdtbl` | `Select readtable`: registry entries sorted alphabetically. Stock leaves `INTERLISP`, `LISP`, `OLD-INTERLISP-FILE`, `OLD-INTERLISP-T`, `ORIG`, `TtyinText`, `XCL`. Valid selected readtable changes that of the current TTY process; cancel changes nothing. `A`, `R`. |
| `Tty` | `Give TTY to process`: live registry by alphabetically sorted process name; leaves assign TTY to selected process, cancel preserves ownership. |
| `Dir` | Prune invalid known directories. Shift at callback entry → `Type in directory name:` known-directory leaves copy-insert only. Otherwise `Connect to:` → known directory directly or `* Other *` → native prompt initialized to current connected directory → accepted name delegates to guest connection operation. No choice means no connection change (registry pruning is separate). |
| `VMem` | `Save VMem?` → `Yes` invokes `SAVEVM`; `No`/cancel do not. |
| `Time` | Shift at callback entry inserts cached time. Otherwise `Set time?` → `Yes` delegates to `SETTIME`; `No`/cancel do not. Network/time paths unexercised. |
| `Edit` or `Ctrl` + ordinary pointer | `Change WHO-LINE entries` → `Add item` → chooser of registry entries absent from active list, in registry order, prepending an accepted entry; `Remove item` → chooser of active entries in order, removing selected entry. Both reinstall only after a non-nil selection, and an empty second-stage list does not open that chooser. Labels are descriptions, falling back to `Entry named:` plus name. Right-only native routing still takes priority. |

`S-W` exact stock registry order (field name): `User`, `on`, `Pkg`, `Rdtbl`, `Tty`,
`Dir`, `VMem`, `Syms`, `Time`, empty-name activity indicator, `Profile`, `State`.
The chooser `Entry to add to WHO-LINE` offers, in order: `Name of the currently logged in user`,
`Name of the currently running machine`, `Percentage of symbol space currently in use`,
`Indication of machine activity`, `The read/write profile of the current TTY process`,
`Running state of the current TTY process`. The chooser `Entry to remove from WHO-LINE`
offers `Package of the current TTY process`, `Readtable of the current TTY process`,
`The current TTY process`, `The currently connected directory`, `Percentage of VMem currently in use`,
and `Time of day`, in that order on stock boot. Optional `on`, `Syms`, activity and `State`
are display-only. Optional `User` → `Change user?` → `Yes` calls `LOGIN`, `No`/cancel
do not. Optional `Profile` → `Select profile` with current XCL profile names sorted;
selecting one restores that profile in the TTY process; cancel is a no-op. Other
nested input belongs to the native loader/prompt/login/connection routines, not
Who-Line. Generic popup item help and recovery are inherited; this document does
not extend any prompt into a new application key tree. [Registry][who-registry], [modifiers][who-select], [TTY and directory][who-tty-dir],
[VMem and time][who-vmem-time], [optional User][who-user] and [optional Profile][who-profile].

## Failure, abort, and recovery

`S-P`, `S-W`, `S-I`: canceling placement or a native popup does not invoke an
application selection. A PSW registry miss or missing INFO hook is a diagnostic,
not a fallback to the last traced process. Canceling a Who-Line chooser keeps
its selected setting; a normal callback return can still reset a cache, and
opening Dir can prune the directory history even if dismissed. Do not treat
callback errors as transactions: native protected dispatch can return to the
mouse loop after partial callback effects; Who-Line's reset form follows the
callback and is not an unwind guarantee. No post-error mutation or retry is
inferred from successful dismissal. Use the same generation's input outcomes
and final run state to distinguish guest abort from host dispatch failure.

## Conformance tests

[`tests/test_medley_process_tools.py`](../../tests/test_medley_process_tools.py)
provides `PT-SNAPSHOT` offline (reject malformed/incomplete/duplicate probe rows)
and `PT-SAFE`, a private opt-in compare run. It reads native ordered menu/field,
handler and registry records rather than executing their arbitrary callback bodies.
The bounded oracle distinguishes complete stock enumeration from executing every
leaf: it **MUST NOT** send administrative or setting-changing choices. Use only
synthetic, non-system fixtures. In particular, a disposable helper exits voluntarily
through a private file marker, never via Kill, Suspend, Wake, Restart, Break or
TTY reassignment. `dump` refocuses Exec, so post-dump TTY values do not by themselves
prove there was never a transient owner change; the no-assignment rule is separately
established by `S-P` and the selected-row result by `R`.

| Probe | Required result or open obligation |
| --- | --- |
| `PT-GRID` | Exact twelve command symbols and native row-major ordering. Crop preflight rejects shifted/replaced grid before safe clicks. Select BACKGROUND, then WHO? changes PSW selection to EXEC; BT attaches a titled pane; Close pane leaves parent and Close parent removes PSW. |
| `PT-DYNAMIC` | Standalone synthetic process insertion marks PSW stale without changing its saved rows; safe interior click rebuilds with new first row and keeps surviving selection. Let synthetic process return normally, then click to rebuild without its row. |
| `PT-WHO` | Match six stock field handlers, full stock descriptor registry, seven sorted readtable leaves and XCL current value. Open the preview with a known readtable cell, assert chooser crop, dismiss outside, check original cell and same table/TTY by readback. Close and reinstall restore the view and descriptor order. |
| `PT-WHO-PREVIEW` | [`test_medley_wholine.py`](../../tests/test_medley_wholine.py): ordinary drag out of `Rdtbl` leaves no chooser. Ctrl+Left at the same origin reaches each second-stage chooser in turn; compare the title and all six ordered labels using a guarded crop. Outside cancellation restores the original visible context without a choice. A subsequent plain Left opens the ordinary readtable chooser, not the modifier menu; cancel it too. First-stage labels are source-backed, not captured during the held stroke. |
| `PT-WHO-CLOCK` | On a fresh stock bar, two screenshots with empty input journal prefixes show a change in the time digits and matching context crops. Do not operate `Time` or introduce synthetic clock changes. The test's bounded wait is a sampling limit, not a product deadline. |

## Known unknowns and nonclaims

| Obligation | Discriminating observation still needed |
| --- | --- |
| `TODO-RUNTIME-PSW` | No same-list refresh callback replay, zero-TTY/scheduler-off case, detailed trace rendering or generic window error exits claimed. A separate all-synthetic non-system fixture could compare BT family outputs and make an intentionally harmless INFO hook return a fixture marker; system-process administration remains out of test. |
| `TODO-RUNTIME-WHO` (remaining) | `R-WHO` closes stock Ctrl Add/Remove preview, visible child labels, outside cancellation and passive clock change. Optional display-only hit behavior requires a separately authorized fixture with the optional fields already visible: click each body and check no chooser, against a neighboring clickable field. `Edit` mapping, other host keys/chords, exact lock/refresh timing, and all setting-changing, save/time/login choices remain untested or outside this safe oracle. |

## Preserved-system comparison and artifact identities

From repository root, stage the already verified release and prerequisites described
in the [harness guide](runtime.md). `doctor` checks the pin and tooling offline. Use
an unused session name, and leave archived raw capture payloads local:

```sh
python3 scripts/medley-computer-use.py doctor
RUN_MEDLEY_PROCESS_TOOLS=1 MEDLEY_PROCESS_TOOLS_SESSION=proc-tools-recheck \
  python3 -m unittest discover -v -s tests -p 'test_medley_process_tools.py'
```

The oracle uses selected-window coordinates, not host input. It opens PSW with
Right from `(750,270)` via `(798,250)`, commits placement at `(700,350)`, clicks
BACKGROUND `(808,282)`, WHO? `(805,299)`, and BT `(739,300)`. It closes the attached
pane from `(762,358)` through `(796,234)`, refreshes at `(710,244)` and closes the
parent from there through `(746,243)`. For Who-Line, it previews at `(399,8)`,
dismisses at `(610,195)`, and closes from `(940,14)` via `(974,12)` before reinstalling
in Exec. The order is deliberate; do not use these coordinates against another profile
or an unverified layout. Host `stop` is fallback cleanup, not a save. Normal runs
end with guest `(IL:LOGOUT)` and passive `wait`, not a host checkpoint.

**Run `R`:** `proc-tools-t157-d` / `000001-6049b18769e8`, 2026-12-13 UTC, schema 2
`verified-launch-plan`, 99 input intents and 99 linked dispatched results (only guest
readback/captures establish acceptance). `actions.jsonl` SHA-256
`52a2bf5ca4e0693683555c171cd49433f8efaa6c940f8be735a79cdeacb07463`; final `run.json`
`70c38e3517889a464ea9e831503578784385ecb785390f95583bef29bca3aa31`. This witness
predates the extra crop guards, which were separately calibrated against `R0` and
checked against the corresponding stored `R` frame bytes before the guards were
added. The output state tables are local synthetic/readback metadata, not a dump of
privately owned process values. No new image is published; the earlier reviewed
[PSW frame](system-observation.md#psw-inspect-the-keyboard-owner-and-its-stack) stays
in its approved article. New raw Who-Line and stale/refresh frames are unpublished
pending capture-specific [rights review](../screenshot-publication-rights-review.md).

| Local frame | Input log through sequence | PNG SHA-256 | Pixel SHA-256 (RGB8) |
| --- | ---: | --- | --- |
| `0003-psw-bt` | 70 | `1e1f4646e0d4fa665d035378c6d84be16ea9a7da5b85a972767497a997a6520e` | `574cfc81653ee7796f42d920e97de99efda90a9575911fe39166cfb56b7962c5` |
| `0004-psw-stale` | 94 | `02ec7932ee31d9559555377ee1ac54d2fff5db05201f717e998c714472a1f0f3` | `12e4f372f8b71b22774bbc72aa02539e9fefce0d7d97dc1c4fa6a808a0ac2e08` |
| `0005-psw-refresh` | 116 | `57644b0070606680bc795949331f73d7dc20623e555d83d4c004b9688c875d01` | `00e4b87502dcdaf44a3ec521dafbec3a38399c7d9bc564b3af69f93d735b5724` |
| `0007-who-readtable-preview` | 158 | `5a99f7f49fae32c3071b4c26840e3534867f9b145fb2321c178ec923b956ab65` | `47d2f9a689dd47460ffdc582636020e1a17abb0adf7286f8cbd0dbd258f28238` |
| `0009-who-restored` | 188 | `14420263db99b8e6c6ea780c5a060ef92b15b9c265dc05492566c56e3eccb4ae` | `ad35ac4fbae718844fca39a7b8d496200c7f3143fdc244b06ab22ee0bb16c6f9` |

Same-release archive, Maiko, greet, and Who-Line module checksums are in the
[artifact table for `R0`](system-observation.md#ui-substrate-runtime-provenance-and-limits).
For `R`, the 11,510,272-byte base `full.sysout` was unchanged before/after
(`895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b`). The host
was Linux `7.3.0` x86-64, Python `3.14.8`, Xvfb `21.1.24`, Bubblewrap `0.12.0`,
xdotool `4.20260303.1`, xdpyinfo `1.4.0`, ImageMagick `7.1.2-35`; exact executable
hashes are in the identified local `run.json`. Harness SHA-256
`6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a`; `run.py`
`7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`.
Xvfb was private `1280x960x24`, no TCP requested, rejected cookie-less access, had
XTEST and no MIT-SHM. Selected `Medley` XID `2097153` was at `(0,0)`, screen 0,
1222×822. Pre-exec plan recorded separate user, mount, PID, IPC, network and UTS
namespaces, read-only release and generation-private `/state`; not a kernel trace.

`R` ended with `launcher_exited`, wrapper and Xvfb statuses `0/0`, no escalation,
`forced_stop=false`, `state_may_be_incomplete=false`, and no direct guest exit status.
A private 11,570,176-byte `lisp.virtualmem` appeared (`c6474e9f7ffd596f8cb1e0170cd788dddb417b0cd69afbe633addeb743b2533f`);
not resumed (`guest_save_verified=null`, `guest_persistence_verified=false`). Capture
sidecars record input prefixes and hashes, not final process status; join the same
generation's final `run.json`.

**Independent rerun of the final oracle:** `proc-tools-qa-68b07f789f5d` /
`000001-4c12850cad09`, 2026-12-13 UTC, same verified launch and harness digest.
Both tests passed (48.135 s), including the fixed command-grid and chooser crop
checks. The `0009-who-readtable-preview.png` witness through sequence 158 has PNG
SHA-256 `50c88ab68a5a9dedc3ec3d65292e176b9c2b0bd0a927a38f13ff329081a025d4` and
RGB8 SHA-256 `9d9a9cb68caa136836a5fbe8c9d7a580b6a7fa5bcf05b807291a2f15fd4c551b`.
`actions.jsonl` SHA-256 `bc08d107f7b12ca68129fd577cb57c069b94a06bdd2db98bb8d4d34773b4660d`;
final `run.json` SHA-256 `8ba8fcb6cc61d80bef490193f2dbbbe997ce80e6550f3333d815191fcb65e284`.
Wrapper/Xvfb statuses were `0/0` after guest logout, forced stop and incomplete-state
flags were false, and the base digest matched. Private `lisp.virtualmem` was present
(11,570,176 bytes, `642130472a1ea49d6c1eae9e02a8f9e1fa69e82077949fe7043b303deb0e1a2e`)
and not independently verified or resumed. The rerun did not execute additional
command leaves.

### Who-Line modifier preview and idle clock (`R-WHO`)

```sh
RUN_MEDLEY_WHOLINE=1 python3 -m unittest discover -v -s tests -p test_medley_wholine.py
```

On a separate fresh `full.sysout`, sample the status bar before any input.
For the positive menu paths hold `Control_L` + Left at `(399,8)` for 0.6 s;
move to `(430,21)` for `Add item` or `(430,34)` for `Remove item` and release
Left, then release Control 0.25 s later. Both operations only open choosers;
**never select a second-stage entry**. On each preview the narrow crop contains
its title and all six expected labels in order. Press and release Left outside
at `(610,195)`, then check the chooser area and package/readtable/TTY/directory
pixels against boot. This is visible equivalence, not readback of hidden state.
The same drag without Control left no chooser, and a subsequent unmodified Left
click at `(399,8)` opened `Select readtable`. Cancel that chooser at `(610,195)`.
One precursor stroke left no visible chooser despite both releases dispatching.
The test allows up to four strokes per route **only** after the chooser area and
stock context match the preflight; a changed context or an unexpected popup
fails without further guest input. This is a harness guard, not a repeat binding
or a guarantee that the guest samples every held movement before release.
No administrative or setting-changing leaf was selected. Inspection of
[`WHO-LINE.TEDIT`][who-manual] independently describes the Edit/Ctrl-to-enter route;
it does not prove host keys or popup timing. See [source][who-select] and the
[native menu tracker][who-menu-tracker] for placement and release mechanics.

Session `bind-who-ac7a21b8ed63`, generation `000001-1b86fa6381d2`,
2026-12-13 `08:05:41.910Z`–`08:06:25.215Z`; the initial positive replay passed
1/1 in 43.579 s, before adding the guarded retry described above.
The schema-2 `verified-launch-plan` recorded the same release, base, Maiko and greet
artifacts as above, the same private Xvfb policy and window geometry,
and `medley-computer-use.py` SHA-256
`b9b04201c9119221b3dba050ac6e46c6277423ba9fa356fd1ca08bd4ed9bf273`.
The same tool versions were used except ImageMagick `7.1.2-34`; precise digests
and Bubblewrap arguments are in the named generation's record. `actions.jsonl`
SHA-256 `1de9db3659d6f06da7d3559fa05cbb4326fa13ca7f4f2366aeadc5d98ff734e1`:
16 intents and 16 dispatched outcomes, including verified Left and Control
release dispatch. Final `run.json` SHA-256
`ba215be947648548f24b98368dfe4c510ba189f9f161c80843149e7b701eb426`:
`launcher_exited` after `IL:LOGOUT`, wrapper/Xvfb `0/0`, no direct guest exit
status (`direct_status_observed=false`), `forced_stop=false`,
`state_may_be_incomplete=false`, unchanged `full.sysout`. Private output
`lisp.virtualmem` (11,560,960 B,
`152d8bfd4563a7626788f93391fea7df9ef481bf1c7faf5e82e7ed727fe01f48`) was not
resumed or verified as a guest save (`guest_save_verified=null`,
`guest_persistence_verified=false`).

The idle samples bracket the change between `08:06:05.950Z` (display still
`08:05`) and `08:06:11.578Z` (display `08:06`); nothing was dispatched before
those samples. The values are sample times, not exact repaint times. Raw
`1222×822` capture files and sidecars remain local, unpublished.
**Screenshot TODO:** complete a capture-specific crop and [rights review](../screenshot-publication-rights-review.md)
before publishing any chooser or clock frame. Compare RGB8 pixels without alpha;
final disposition comes from the joined run record.

| Local frame | Input log through sequence | PNG SHA-256 | Pixel SHA-256 (RGB8) |
| --- | ---: | --- | --- |
| `0005-idle-clock-04` | 0 | `60c55a5a15f92acdde932afcd965c93dc44c670cbcfd8cc3e8bdfca3ec0a49ae` | `08fb0011dd010b2415d6ea6a362d0f0069b7bb3866023052d6b3f120f9f6fafd` |
| `0006-idle-clock-05` | 0 | `d68ebd4346abe9eb72f9c4619c5d02ef9894bb9a7a6ee33931a3ccbde8e91d9f` | `7e8c14a15f862e2728c3adfba028ce74edbe80061a844973465a4d45044aa955` |
| `0008-add-preview` | 8 | `027bace7db2b1b68bd000c2d0dfd86a808b35cc192f37cad7ee85567e24614de` | `e6e0960dbeb047de515c39c6249125e66c02a3705f12d19dbaa2c4107dfd8a46` |
| `0010-remove-preview` | 14 | `492fcbe2402896b3a9af7968dba3010d8aa51a0cd7c6aff261521a14dab0716e` | `48deee11254b6479b395b27dec30b9f30e7f0693834ad8962323487e48cf6576` |
| `0009-add-cancelled`, `0011-remove-cancelled`, and `0013-readtable-cancelled` | 12, 18, 26 | `d68ebd4346abe9eb72f9c4619c5d02ef9894bb9a7a6ee33931a3ccbde8e91d9f` | `7e8c14a15f862e2728c3adfba028ce74edbe80061a844973465a4d45044aa955` |

**Final oracle reruns:** `bind-who-fce9c6794d5f` / `000001-ae691aaec696`
(44.890 s) and `bind-who-da9cbfc6a8a0` / `000001-e0d10d53a48f` (44.296 s)
both passed 1/1 on 2026-12-13 UTC at `test_medley_wholine.py` SHA-256
`13f648fde5e921e0880a4703090f7c00775692fdc453f585b9fdaff7c819c68b`, without
needing a retry. Each logged 16 intents and 16 dispatched outcomes and exited
naturally `0/0` (`direct_status_observed=false`, forced-stop and
incomplete-state flags false, base digest unchanged). Their `actions.jsonl`
SHA-256 digests are `8854bd5b1e9dbfd775bdc19f618aa1f6b308ac6051599404abbc488d2b1c89d1`
and `786d45b89b83924609e3c0bd86691db47325b76b1de7c70a97e43ebc0c6e6cfa`;
final `run.json` digests are `6d438b5c3890d48f1b49f650fac525cfa383a598037965b6f3ba44d7b31d7d8b`
and `d0e2e30573ace5f0576fc6fb522d3efc4f65c5f4584e01cc571b36b4cbed80ff`; unresumed
private `lisp.virtualmem` outputs (11,561,984 B each; `guest_save_verified=null`,
`guest_persistence_verified=false`) are
`642cb5163cc6767808d86b065966d079f86a696b259a67b9784d575f6b40ee81` and
`fe69b77d6e6eea9f9462144243e7014433d99ba4bc5dac239925eb0a04b43ea8`.
In both runs the full `1222×822` captures `0005-add-preview-1` (PNG
`3d6542c0c111f285d72784424050a56b93ad025159da5e9099062e39c17d8a64`, RGB8
`0502bcc6036b2b2ebc4ea643b9363177028d6f6e5c45f904be65bf77232e2d90`) and
`0007-remove-preview-1` (PNG
`00a2c564f8f973f1b16b81a3a6771e59d10f8883b10ec8a998f84b1bf95a67e2`, RGB8
`f32468e2d8155f231219385ce79cf2e9f47d61fa74511c3d9934d9dbb594753f`) matched
identically; these are archived captures, not general full-screen match
requirements. **Screenshot TODO:** all `R-WHO` raw frames remain local and
unpublished pending a separate capture-specific rights and minimum-crop review.

## Sources

Last verified 2026-12-13 UTC. The contemporary manual surfaces are [PSW][manual]
and [Who-Line][who-manual]. The readable implementation is separate from each
loaded module and movie/PNG witness. PSW and Who-Line use native Interlisp
`CREATEW`, `ADDMENU`, `WINDOWPROP`, `ATTACHWINDOW` and repaint, with no CLIM frame,
port, presentation or CLIM command table on these paths. Maiko renders a single
X11 client bitmap. See [Medley UI substrate](history-and-architecture.md#the-clim-boundary).

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[manual]: https://interlisp.org/documentation/2021-interlisp-book-3.pdf
[who-manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE.TEDIT
[psw]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PROC#L3092-L3171
[psw-dispatch]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PROC#L3172-L3290
[psw-refresh]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PROC#L3291-L3335
[window]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L580-L644
[who-install]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE#L226-L430
[who-package]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE#L649-L811
[who-registry]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE#L1497-L1534
[who-select]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE#L1697-L1816
[who-menu-tracker]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/MENU#L407-L465
[who-update]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE#L1546-L1695
[who-lock]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE#L1852-L1913
[who-tty-dir]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE#L821-L957
[who-vmem-time]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE#L970-L1189
[who-user]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE#L536-L584
[who-profile]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE#L1327-L1376
