---
type: Reimplementation Specification
title: Medley HelpSys and DInfo reimplementation specification
description: Release-bounded contract for native Medley manual lookup, Exec help routing, DInfo navigation and text search, and the separate Apps documentation strip.
tags: [medley, interlisp, documentation, helpsys, dinfo, specification]
timestamp: 2026-12-13T08:08:00Z
---

# Medley HelpSys and DInfo reimplementation specification

## Status and reconstruction claim

HelpSys resolves an index term to a document location; DInfo renders and navigates the
manual; **Find!** instead searches the text range already displayed. The `man` Exec
command is a dispatcher, not another name for DInfo's **Lookup!**. The Apps desktop
**MANUAL** button is a fourth path: it requests an external PDF, not the native viewer.

This specification does not claim all effective X11 chords or stock command bodies,
full Exec/TEdit/Grapher behavior, source-level package/API parity, hashfile/TEdit
binary compatibility, exact pixels, or external documentation service behavior.

## Compatibility profiles and conformance levels

The target is [the pinned Linux x86-64 release][release] on classic X11 `ldex`
(`RELEASE=351`, `LDEKBDTYPE=X`) after normal cold greet, with the packaged IRM and
startup `Exec (XCL)`. `Help-Full` uses `full.sysout` + `MEDLEYDIR-INIT.LCOM`;
`Help-Apps` uses `apps.sysout` + `APPS-INIT.LCOM`. Select the profile explicitly.
`H0` specifies the semantic model and application-owned descriptor tree below;
`H1` adds only the live fixtures in the conformance table. Historical Xerox releases,
`lisp.sysout`, alternate graphs and alternate Exec/VM backends are not merged into
these profiles.

## Evidence ledger and normative language

MUST denotes a requirement for the indicated level. Source-derived requirements
for an unexecuted branch do not promote it to H1. Prefer runtime for the exercised
artifact path when it disagrees with source or a manual; retain both witnesses.

| Code | Witness | Boundary |
| --- | --- | --- |
| `S-H` | Pinned [HELPSYS entry/dispatch][hs], [native graph/ref handoff][refs], [cross-reference targets][cref], [index/ref/cache implementation][index-src], [external handlers][external] | Readable definitions, not independently decoded LCOM bodies. |
| `S-D` | Pinned [graph/setup/navigation][nav], [compact menu and prompts][compact], [expanded controls][controls], [children/history/graph][panes], [TEdit integration][text] | Native Interlisp-D `WINDOWPROP`, native menus/FreeMenu, Grapher, TEdit; no CLIM dependency in these paths. |
| `S-I` | [Exec command registration and help][exec], [documentation key search][exec-doc], [TTYIN contextual help][ttyhelp] and [word prompt][word], [TEdit title routing][title] and [search][search], [FreeMenu event loop][free] | Inherited routing, not new DInfo keystrokes. |
| `S-A` | [Full loadup][full-load], [Apps loadup][apps-load], [Apps greet][apps-greet], [documentation strip][strip], [external button bridge][showdoc] | Build/greet paths; separate from runtime availability. |
| `A` | Shipped sysouts, `.LCOM` files, [`IRM.DINFOGRAPH`][graph-data], `IRM.HASHFILE`, TEdit documents | [Offline artifact study](online-help.md) establishes file/format metadata, not program semantics. |
| `R0` | [Earlier full.sysout dossier](help-workflow.md) | Cold registration, unconfigured guard, exact hit/miss, compact miss/recovery, expanded Lookup. |
| `R1` | [This live release oracle](../../tests/test_medley_help_dispatch.py) | Guest snapshots and bounded semantic outputs. External branches of `man` are replaced with recording returns; no network/browser execution. |
| `R2` | [Synthetic DInfo Find! oracle](../../tests/test_medley_help_find.py), Help-Full only | Expanded native control, selection and caret from TEdit accessors, and independent matcher-span controls on the same node. No HelpSys lookup, alternate backend, or external service. |
| `M` | Xerox's [1986 Friendly Primer, ch. 15][primer] | Historical setup and UI intent, not current preload or exhaustive keys. No paper is used to establish an input rule. |

## Architecture, ownership and state

```text
Exec command or contextual help -----> HelpSys ----> reference index
Apps Documentation button -----> external browser bridge (separate)
                                             |
Background DInfo / DInfo Lookup! ----> native DInfo graph + view
                                        |    |    |    |
                                     TEdit graph child history
                                          (Grapher) menus menu
```

`S-H/S-D/A`: The manual is three separately addressable resources: an expression
hashfile of keyword → ordered references, a graph with a designated top and node
records, and formatted TEdit files. A reference carries `TYPE`, `ITEM`, primary flag,
node ID and optional character position. A node carries ID, label, file, range,
parent, children, next/previous links and user data. The graph owns prompt defaults
(`FIND.STRING` and `LOOKUP.STRING`, independently), current node, window references,
history, graph-layout cache, and display modes. A node ID is not a menu label or a
TEdit offset. The range supplied from `FROMBYTE`/`TOBYTE` to `OPENTEXTSTREAM` is not
the displayed `CH#` selection coordinate; the reader's exact endpoint conventions
are outside H0.

`S-H/S-A/R0/R1`: Both cold profiles MUST have a usable IRM host/directory
`{MEDLEY}<docs>dinfo>`, the `man` command, the DInfo registry entry, and the background
DInfo leaf after greet. In Full the loadup includes HELPSYS/DINFO; in Apps the loadup
extends Full and the separate greet visibly loads `HELPSYS.LCOM`. Availability after
greet is not proof of which definitions were resident before greet. `HELPSYS`
depends on DInfo/HASH; DInfo depends on TEdit/Grapher. None is a separate host viewer.

`S-D`: Graph reader fills saved top, text props, lookup/menu callbacks, extra controls,
nodes and user data, and derives fallback host/device/directory from the actual graph
file. Graph writer serializes those graph fields, not viewer history and UI state.
Graph registry and callbacks (`LOOKUPFN`, `MENUFN`, `FREEMENUITEMS`) are extension
points; the shipped IRM has `IRM.SMART.LOOKUP`, no `MENUFN`, no extra controls.

## Input and gesture binding trees

The following is the application-owned mapping for the shipped IRM graph; native
window-system, Exec and TEdit inheritance is explicit. Labels are display labels
unless the prefix is a typed command. There is no HelpSys/DInfo global raw-key
binding, numeric-argument grammar, key-sequence prefix, or mnemonic Accelerator
registered by these two modules (`S-H/S-D`). The surrounding system can have all of
those; do not consume its inputs in a DInfo dispatcher. Pointer nodes below model
button press/track/release, not shortcuts triggered on raw down.

```text
Startup Exec (XCL), input submitted through the ordinary Exec reader
  man -> exactly one ENTRY -> GENERIC.MAN.LOOKUP(ENTRY)
    string -> smart IRM, CLHS, repository, docs
    non-string non-symbol -> printable text (remove outer list delimiters), redispatch
    identical XCL external/inherited symbol -> exact-only CLHS, eligible IL-name IRM
    other literal symbol -> smart IRM, repository, docs (no CLHS)
  ? -> list input/commands; ? NAME -> describe NAME (or no documentation), not man
    ? man -> symbol MAN; ? "man" -> string man (command documentation key)
  … function form … ? Return -> TTYIN contextual function-help route, not ? man
  … function form … ?= Return -> TTYIN arglist route, not IRM documentation
  completion ? / Escape -> TTYIN completion/reader behavior where applicable
Desktop background, held Right -> DInfo
  zero registered graphs -> notice
  one (stock IRM) -> select directly; first use places window with native region tool
  more than one -> Select Graph -> one leaf per registration, or cancel
DInfo text window title input (compact and expanded, stock graph)
  Right -> native Window menu (not DInfo)
  Shift-or-COPY + Left -> TEdit title drag/copy takes precedence over DInfo menu
  otherwise Left or Middle -> DInfo title menu
    Top -> graph top
    Parent -> current node's parent
    Previous -> current node's PREVIOUSNODE link
    Next -> current node's NEXTNODE link
    Find -> Find prompt, even with a prior search
    Lookup -> Lookup prompt, even with prior query (callback uses Left semantics)
    Expanded Menu -> add/reopen FreeMenu and refresh current node
    outside release -> cancel
DInfo expanded FreeMenu, settle on item and release
  Node: + current label -> display only
  Top! / Parent! / Previous! / Next! -> same four structural leaves + target labels
  Display: -> display only
    Graph -> toggle graph pane
    Menu -> toggle child-list pane
    Text -> toggle text display
    History -> toggle history pane
  Find! -> decoded buttons contain Middle and cached search non-NIL ? repeat : prompt
  Lookup! -> decoded buttons contain Middle and cached lookup non-NIL ? repeat : prompt
  held valid item -> native MESSAGE hint (does not itself select)
  release outside / no actionable item -> no DInfo leaf
  Right on no item -> native window menu
Child-list pane -> native menu selection, child record leaf (no command submenu)
History pane -> native menu selection, replay node ID + saved selection leaf
Grapher pane -> native left or middle graph-node selection -> same DInfo visit
TEdit body -> native read-only selection/copy/scroll/edit-dispatch rules
  IRM cross-reference object that receives button event
    poll while Left or Middle held and cursor inside; test final cursor only
    ends inside -> enqueue exact IRM lookup with item/type; outside -> no lookup
    hold inside -> transient lookup hint (callback does not inspect BUTTON argument)
Apps desktop Documentation strip (Help-Apps only)
  only Left -> PRIMER / DOCS / MANUAL / NOTECARDS / ROOMS
    -> respectively Primer site / Medley orientation / IRM PDF / NoteCards guide / Rooms PDF
  Right -> suppressed window menu; Middle alone or multiple buttons -> no action
```

`S-I/S-D`: FreeMenu forwards decoded button state; navigation and toggles do not
interpret modifiers as search parameters. Right over a valid item can reach the item
handler; only membership of `MIDDLE` changes the two search leaves. Holding displays
a hint after the substrate delay, then ordinary release dispatch applies. A title
popup is not itself a request to repeat the last query. The native TEdit title routing
checks right first, then the drag/copy branch, then Left or Middle. Contextual Help
and repeat for inherited text commands are not automatically inherited by DInfo's
FreeMenu buttons. Startup XCL prompt input is described separately in
[Exec input](exec-input-reimplementation-specification.md); the scratch TEdit
[editor input contract](editor-input-reimplementation-specification.md) does not
prove that all its paths are enabled in this read-only viewer.

`S-H/S-D/S-I`: With no modifiers supplied by the DInfo layer, both word prompts
request native TTY input, present their own last query default, and hand text to the
handler on submission. DInfo passes EOL/ESC/LF to `TTYINPROMPTFORWORD`; that wrapper
may choose TTYIN's ordinary single-line editing rather than honor those bytes
literally (depends on `TTYIN.USE.EXACT.CHARS`). Return is the verified submit key;
Escape is **not** specified as unconditionally cancel. Do not add app-owned action
keys in prompt text, repeat counts, or a global binding to **Find!**. Native fallthrough,
placement cancel, complete physical modifier/chord replay and read-only TEdit override
closure remain obligations, not evidence that a key beeps or is ignored.

## Lifecycle, operation ordering and failures

### Launch, reuse and view updates

1. `S-H/S-D`: first successful direct/manual reference requests a region and sets
   up the compact viewer; background graph selection supplies the expanded flag when
   constructing a missing viewer and runs `DINFO` with FreeMenu enabled. Reuse
   graph/window when present; do not allocate one viewer per reference. `DINFO`
   selects explicit window, explicit region, graph window, or a new window in that
   order, opens it, reads graph if needed, acquires the per-graph monitor, attaches
   controls as requested, and optionally postpones the initial node update.
2. `S-D`: choose explicit node, current node, or top. `OPENW` and graph backpointer
   precede identity-membership validation in the ordered node list. Reject an outside
   node with an error. Nonblocking acquisition failure flashes and reports busy;
   it is not a rollback of any earlier window exposure. In compact mode set the
   current node and update text only. In expanded mode update control labels first,
   set current node, update enabled Graph, Menu, Text in order, and update History.
   The final prompt clear follows the protected update, including compact and busy
   paths that return normally. `DINFO.UPDATE` specifies unwind release; do not
   extrapolate this to every outer menu handler's lock release behavior.
3. `S-D`: resolve text path with node fields before graph defaults. Open a read-only
   TEdit subrange; reuse an open input stream when `(file, from, to)` matches cached
   text as intended by the source. Distinguish Text off (blank), no file for node
   (message), and file named but not found (diagnostic). Do not require atomic rollback
   if killing/reopening text fails after a node change. A reference selection pair
   sets a zero-length position; the alternate direct string selection path finds and
   selects the term; default resets to start. Normalization scrolls to the caret.
4. `S-D`: graph display projects parent, siblings and children; maintain current-node
   highlight, reusing the layout when cached graph location matches and no force is
   requested. Child menu reverses the stored child enumeration and becomes scrollable
   above the default 10 rows. History is separate from `Previous`, newest first, caps
   at default 20, suppresses an immediately identical entry and carries node ID plus
   selection. Compact navigation does not update that history through `DINFO.UPDATE`.
5. `S-D/S-H`: close/shrink closes the graph pane; expand may reopen it if enabled.
   Closing the FreeMenu clears its slot, detaches auxiliary menus and closes the graph.
   `IRM.RESET` clears graph, closes/clears index, and clears keyword cache. A before-exit
   hook closes an opened index. Do not infer persistent viewer state from guest logout.

### Exact lookup, smart lookup and contextual help

`S-H/R0`: Exact lookup probes the IRM index **before** constructing/exposing a viewer.
Normalize the keyword to an uppercase atom. A miss returns `NIL` and does not touch
an existing view. With a type, prefer the first primary reference of that exact symbol
identity, otherwise offer the matching subset. Untyped single reference is direct;
multiple references use ordered choices with primary marking and can be cancelled.
A mixed-case Interlisp `Function` selector is not the XCL uppercase `FUNCTION` symbol.
On a hit, set up or reuse the graph/view and open its window, then try the graph
monitor. After acquiring it, redirect prompt output and resolve the reference's node
in the graph. An invalid node ID displays no reference but may already have created
or exposed the viewer; unlike an index miss it does not avoid opening the window. The outer `PROG` returns `NIL` even after successful display; `NIL` is
not evidence of failure. The reference record comment describes unspecified character
position as a name search, but the display call passes a pair and the list-selection
branch uses its position; do not promise a name-search fallback without a fixture.

`S-H`: Smart lookup bypasses the direct type filter, detects unescaped `*` (literal
escape `%*`), and uses keyword/spelling state rather than treating wildcards as TEdit
patterns. With cached keywords it may offer spelling correction; otherwise normal
lookup. Where nonempty wildcard matches exist, term choice can lead to a second
reference-choice menu; either may be cancelled before rendering. There is a source
caveat: `\IRM.WILD.REF` passes only the pattern to `\IRM.WILDCARD`, although the
latter iterates its second argument, and this route does not populate it from
`\IRM.GET.KEYWORDS`. Nonempty candidate generation for a stock wildcard query is
unverified; do not silently add cache loading or a candidate list. The index is opened
read-only via explicit filename override or directory default and cached; the keyword
loader separately reads the reserved lowercase key. Switching `IRM.HOST&DIR` alone
is not a specified invalidation of an existing cached handle.

`S-H/S-D/R0`: Lookup uses its own remembered string and updates it before invoking
`LOOKUPFN` with graph context; absent callback has a diagnostic. A miss leaves the
prior view and may leave only the prompt echo; it MUST NOT emit Find's not-found
message. `HELPSYS` independently guards unset `IRM.HOST&DIR` before routing; `ARGS`
returns no arglist, `FromDEdit` exact-lookups the supplied atom or head of a list, and
ordinary contextual function help routes definitions through generic lookup, macro
and CLISP operator categories through their IRM paths, unknowns to a beep. `? NAME`
runs Exec's description search, not the command's body. In these XCL profiles the
bare `? man` folds to `MAN` and reports no documentation; `? "man"` uses the
registered lowercase string key and displays the command description. By contrast `?` in a developing call on Return runs
`XHELPSYS`; `?=` is an arglist path and can continue editing. `S-I` checks suffix
at a token boundary on non-edit CR and requires a parseable function context. Generic
`man` MUST retain its own dispatch: string branches append results, not short-circuit
on local hits; a symbol selects its branch by identity in XCL, not spelling alone.
For an XCL symbol, the optional IRM step checks for a same-named IL symbol;
that check does not mean the two symbols are identical. The source keeps CLHS
(case-normalized match phases), repository document windows (`WHEREIS`, then
local text candidates) and library docs (`ShellOpen`) as separate backends.
Do not conflate their effects or presume any outbound request succeeds. Live
stubs are a safety fixture, not a release option or claim of outbound behavior.

### Find inside the current text

`S-D/S-I`: Acquire the graph monitor nonblockingly; on failure flash/report busy.
Use cached pattern on Middle if available, otherwise prompt. Persist returned pattern,
then, if non-NIL, search the **current** TEdit stream forwards with wildcard mode on.
The default start is the current insertion point, the default end is the stream text
length, and `AGAIN` is not supplied. No index lookup, graph transition, or automatic
wrap. On success print success feedback, install a right-point selection at the hit
using the **raw submitted pattern character count** (not the parsed pattern count
or the returned match span), show selection and normalize caret. For a nonempty
stream and valid hit start `p`, `DCH = min(pattern length, text length - p + 1)`
and the insertion point is `p + DCH`; `p` is one-based. `S-D/S-I` passes the raw
length to TEdit, whose [selection setter][find-selection] clips it to the actual
text limit. `R2` demonstrates shorter, longer, and clipped highlighting. In these
ASCII cases, literal matching is case-sensitive, apostrophe quotes the following
`*`, and leading/trailing `*` do not extend the match span but do count toward
selection length ([matcher][find-matcher], [parser][find-parser]). Do not apply
HelpSys smart lookup's `%*` escape to this TEdit route.

On failure print not-found feedback and set the caret to the beginning of the
current stream. This differs from Lookup's silent miss and from TEdit's separate
Find Again key action. Middle repeat starts from the current insertion point, not
from the end of the reported match. After a miss, the next repeat starts over;
the invocation that misses does not itself wrap (`R1/R2`). `M` describes the search
domain, not the selection arithmetic.

## Module boundaries and conformance tests

| Module | Status | Reserved closure |
| --- | --- | --- |
| HELPSYS + HASH + IRM index | H0 semantics, H1 bounded native lookup | External CLHS/repository/docs bodies; full hash format and malformed payloads; API signatures, error/restart identity. |
| DINFO + graph and TEdit documents | H0 state and descriptors, H1 bounded viewer | Other graph callbacks, Koto converter/write format, fault and interleaving behavior. |
| Exec / TTYIN / FreeMenu / Grapher / TEdit | Infrastructure, named Help routes only | Full editor, keyboard and native window/menu implementations. |
| Full/Apps loadups and greets | Cold post-greet fixture, source boot explanation | Before-greet split, alternate env, external launcher/browser execution. |

| ID | Profiles | Setup and discriminating outcome |
| --- | --- | --- |
| `COLD` | Full, Apps | Pin sysout/greet; sample fbound flags, directory, IRM registry, unique DInfo and actual `man` descriptor before installing guards. |
| `MAN` | Full, Apps | Real Exec `man "bitblt"`, native IRM handler + three offline recording handlers. Distinguishes all-source string dispatch from first-hit short circuit and command help; verify compact viewer at node `27-5`, `CH#=165`, zero-length selection, and `NIL` Exec return. An absent Interlisp symbol leaves the existing viewer unchanged and reaches repo/docs stubs, not CLHS. |
| `TREE` | Full, Apps | Enumerate materialized compact and expanded controls, compare ordered labels and selected handlers, then exercise compact → expanded through held-title selection. |
| `FIND` | Full, Apps | Actual expanded **Find!** hit, middle repeat, miss and recovery; compare node ID, stored pattern and TEdit selection plus local screenshots rather than relying on visual selection alone. |
| `FIND-WILDCARD` | Full (`R2`) | Open a data-only DInfo graph with a private ASCII node. Replay the expanded **Find!** control, checking `(CH#, DCH, insertion point)` at every step; compare matcher start and width with selection width, and verify literal case, quoted star, edge stars, clipping, miss and following repeat. |
| `LOOKUP` | Full (`R0`), Full/Apps (`R1`) | A bad query preserves prior document; next known lookup recovers, and Find and Lookup maintain independent defaults. |
| `HELP` | Full, Apps | Compare bare `? man` and string-key `? "man"`; verify the case-sensitive doc key, no backend calls and no IRM state change. Screenshots distinguish these from a successful `man` display. Contextual function help and arglist/reader behavior are separate and do not prove historical `HELP` device behavior. |
| `BINDINGS-REPLAY` | both, open | Enumerate every effective pane/context tree and safely drive every path, modifier and unbound class. Descriptors + selected runtime gestures do not prove effective-body parity. |

## Runtime observations and preserved-system comparison procedure

### Observed transition trace (`R1`, same outcomes in both profiles)

| Step | Input and result |
| --- | --- |
| Cold | `HELPSYS`, `XHELPSYS`, `DINFO` present; `{MEDLEY}<docs>dinfo>`, one registered IRM graph, one background DInfo leaf, `man` descriptor with one `ENTRY` argument in `:EVAL` mode. |
| Help-only | Submit `? man` and `? "man"`; the former has no description on this case-folding reader, the latter shows the command description. Neither opens a viewer nor calls a recording backend. |
| `man` hit | Submit `man "bitblt"`; place outline at `(621,660)` with Left. Compact DInfo displays node `27-5`, caret `165`, length `0`. Exec returns `NIL` with three recording backends, called CLHS → repository → docs after the IRM path. |
| Expand | On title `(690,269)`, hold Middle, move to `(737,261)` and release on **Expanded Menu**. Ordered descriptors are seven compact rows and 17 expanded entries including display-only labels. |
| Find hit / repeat | Left `(639,250)`, enter `BITBLT`, Return: selection `44/6`. Middle at the same control: no new word prompt, selection `53/6`. Node remains `27-5`. |
| Find miss / recovery | Left **Find!**, enter `zzzmuseumzzznosuchtopiczzz`, Return: visible not-found feedback, caret `1/0`. Left **Find!**, enter `BITBLT`, Return: selection back to `44/6`. |
| Lookup miss / recovery | Left `(689,250)`, enter the same absent string, Return: previous node and `44/6` selection stay; Lookup default changes; no Find-style diagnostic. Left **Lookup!**, enter `createw`, Return: node `28-4-2`, caret `28/0`; Find default still `BITBLT`. |
| `man` symbol miss | Submit `man il::zzzmuseumzzznosuchtopiczzz`; state remains at `28-4-2`, recording calls are repository → docs with a symbol argument, no CLHS call. |

All prompt submissions above use Return. The coordinates are relative to the
harness-selected X11 client. Between input steps the regression reads guest state and writes metadata,
refocusing Exec at `(210,304)` for Full and `(325,420)` for Apps. The
selection values are `(CH#, length)` from the TEdit selection, not decoded from
pixels and not file positions. The expanded control snapshot does not imply the
same coordinates after a window move, resize, or a different graph.

Use the [offline private harness](runtime.md) and
[opt-in regression](../../tests/test_medley_help_dispatch.py):

```sh
RUN_MEDLEY_HELP_DISPATCH=1 python3 -m unittest discover -s tests -p test_medley_help_dispatch.py -v
```

Use the pinned release, tools on `PATH`, unique named fresh generations, and no
resume. The test's native guest probe only writes synthetic metadata to `/state`;
external dispatch replacements are installed before invoking `man`. Retain run
identity, ordered actions, guest probes, screenshots and final stop status locally.
Request `(il:logout)`, passively wait for the wrapper, then stop the harness. An
unchanged base sysout is required; do not infer guest persistence from logout.

### Synthetic wildcard Find! trace (`R2`, Help-Full only)

The regression loads one data-only DInfo graph with one read-only text node:
`a__b / ab / A__B / a*b / ab` (27 ASCII characters, no trailing newline). It opens
expanded directly and samples only the application's TEdit selection and insertion
point. No stock IRM index, command help, or lookup backend is invoked. The matcher
pairs below are observed via separate `TEDIT.FIND` controls with explicit start
positions **after** the UI trace, so those calls cannot influence the replay.

| Expanded Find! input in order | Search start | Matcher `(start, width)` | Installed `(CH#, DCH, point)` |
| --- | ---: | --- | --- |
| Left, `a*b`, Return | 1 | `(1, 4)` | `(1, 3, 4)` |
| Middle repeat | 4 | `(8, 2)` | `(8, 3, 11)` |
| Middle repeat; skips uppercase `A__B` | 11 | `(20, 3)` | `(20, 3, 23)` |
| Middle repeat; match ends at EOF | 23 | `(26, 2)` | `(26, 2, 28)` |
| Middle repeat; no wrap | 28 | `NIL` | `(1, 0, 1)` |
| Middle repeat after reset | 1 | `(1, 4)` | `(1, 3, 4)` |
| Left, `A*B`, Return | 4 | `(13, 4)` | `(13, 3, 16)` |
| Left, `a'*b`, Return | 16 | `(20, 3)`; also `(20, 3)` with explicit start `1` | `(20, 4, 24)` |
| Left, `zz-nohit`, Return | 24 | — (UI miss control) | `(1, 0, 1)` |
| Left, `*a*b*`, Return | 1 | `(1, 4)` | `(1, 5, 6)` |

```sh
MEDLEY_HELP_FIND_LIVE=1 python3 -m unittest discover -s tests -p test_medley_help_find.py -v
```

The accepted run, `bind-help-t16s-regression-b` / `000001-ef4193c1acdf`
(2026-12-13 UTC), used the pinned Full plan (`verified-launch-plan`), harness
SHA-256 `b9b04201c9119221b3dba050ac6e46c6277423ba9fa356fd1ca08bd4ed9bf273`
(newer than `R1`'s `6cd73ad9...` below), launcher `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`,
test `test_medley_help_find.py` SHA-256
`0c94c7ab66581564f39c3b157cd7efd735d4241b21ba251e647d34af21a5cea6`, and a private
1222×822 `Medley` window. Expanded **Find!** was at `(639,245)`; measurement
input returned to `(210,305)` without clicking the text. The node's SHA-256 is
`79fd1dd04b2b0b517f038efa631096f5b0c7ba104478789e919cfe2e75117e28` (unchanged);
the matcher transcript's SHA-256 is
`5f1de9c0b96a791d81dc2109724887a7923650c88b330707db6e5266f6c57109`.
Guest `(il:logout)` ended with a natural wrapper exit (`wrapper/Xvfb` codes
`0/0`, direct Maiko exit status not observed), unchanged base sysout, and
no forced stop, kill escalation, or incomplete-state flag. Private
`lisp.virtualmem` (`11,623,936` bytes, SHA-256
`1245568afa5f92e2f434d1e3fffe29284034a61dce5d29ad00767314b1af4cff`) was neither
resumed nor verified as a guest save (`guest_save_verified=null`,
`guest_persistence_verified=false`). The schema-2 `run.json` SHA-256 is
`129b24d180f229be948387ef35b2a03270e307861cc4ae77d914f894b3cd261c`;
`actions.jsonl` (136 records) is
`531619e8fe45f5234a80d7c2636cf882389af1ff975bef6940c335bff9b4bcf9`.
The local EOF frame `0004-eof.png` (1222×822, through action sequence 50) has
PNG SHA-256 `ca2117196f888e0e66e1673356e14791a71721d5fae68edb27136c8c30cdcf6b`
and row-major RGB8 pixel SHA-256
`07ab9175bc4ba17bf8e862def2c63f02bc5ab86502d1083be244dd1609922899`.
The frame sidecar joins to `run.json` for termination.

**Screenshot TODO:** the synthetic-node frames are captured but held locally;
no image-specific rights review or native-scale crop has been made for this trace.
In particular, the reviewed compact [Lookup crop](help-workflow.md#browse-from-the-background-menu)
referenced below is not evidence of the long, short, or clipped selections in
this expanded viewer.

## Known unknowns and closure probes

| Obligation | Discriminating setup/action |
| --- | --- |
| `TODO-RUNTIME-HELP-BACKEND` | At startup type `(il::bitblt ?` Return with non-IRM routes suppressed, then resume unfinished input with harmless valid arguments; compare a real view, a diagnostic-only path and retained reader text. Separately examine physical Help mapping vs. `?` command. |
| `TODO-RUNTIME-PROMPT` | Run Return, Escape, Ctrl+X, empty/default, interruption and outside click at both word prompts with cold flag and exact-character override; compare returned word, prompt focus, lock release, and next request. |
| `TODO-RUNTIME-BINDINGS` | Exhaustively enumerate native inheritance overlays for the read-only body/title and each menu/pane (including scrollbars, detached panes and object events), then replay safe leaf/blank/stale selections, modifier and chord variants, Help exposure, cancel and repeat. Compare dynamic child/history lists to stored graph/node selections. |
| `TODO-RUNTIME-REFERENCE` | Disposable graph/index with typed duplicate refs, missing title position, stale cache, unescaped and escaped stars and ambiguous spelling; compare exact branch, both chooser stages, cancellation, no-view case and recovery. |
| `TODO-RUNTIME-FIND-RANGES` | Extend the `R2` synthetic fixture to a byte-delimited subrange of a multi-node TEdit document and check for cross-boundary matches. Separately exercise `#`, all-star and trailing-apostrophe patterns, non-ASCII text and the Apps path. `R2` covers EOF, not a node boundary inside a larger physical text file; IRM wildcard lookup remains the separate reference obligation above. |
| `TODO-RUNTIME-FAILURE` | With disposable graph/views, test competing monitor acquisition, missing text, errors during stream replacement, toggles under failure, and close/reopen; distinguish retained partial state from cleanup or rollback. |
| `TODO-RUNTIME-EXTERNAL` | Do not invoke real host/browser/network here. Use inert synthetic backends/hooks for return aggregation, errors and Apps button URL dispatch; separately authorize any external service investigation. |

## Artifact identities and sources

The [release inventory](release-inventory.md) and [online-help metadata](online-help.md)
identify the pinned archive, Maiko and IRM files without redistributing them. The live
oracles use the public source commit `635f9f8fa16766529d24b1d09987369b2bdfcc57`, guest
Maiko commit `9259716e9a797fefcdb59b6418b00f434c48dc40`, and these verified boot inputs:

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| `full.sysout` | 11,510,272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `MEDLEYDIR-INIT.LCOM` | 2,489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |
| `apps.sysout` | 13,567,488 | `ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7` |
| `APPS-INIT.LCOM` | 10,240 | `4fc7d5834b2e9c19923e6bba038ba7442c4f0e7caf330bfe10b9c15dca0f6933` |
| `ldex` | 1,285,520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| Shipped `HELPSYS.LCOM` | 62,282 | `e7cfdfd983f386bebecc71fef0b9a156946f642c6beb7fdd08e8cb00af883b68` |
| Shipped `DINFO.LCOM` | 29,876 | `e03a921076f4ad4ecacceb71eb3c0dd972cf681b4b9e64e6bd17c1bf8229661b` |

### Joined runtime provenance (`R1`, 2026-12-13 UTC)

Linux x86-64 kernel `7.3.0`; Python `3.14.8`, Xvfb `21.1.24`, Bubblewrap
`0.12.0`, xdotool `4.20260303.1`, xdpyinfo `1.4.0`, ImageMagick `7.1.2-35`.
The guest used isolated user, mount, PID, IPC, network and UTS namespaces, with
read-only release media and a private writable `/state`. Xvfb ran `1280×960×24`,
with no TCP listener, MIT-SHM absent, XTEST present, and unauthenticated clients
rejected. Selected client `Medley`, XID `2097153`, `1222×822` at `(0,0)`, screen 0.
Both schema-2 records verified the launch plan. The unmodified harness last changed
at repository commit `e3129fabc6495cbd1c9205125709778ef5dd68df`:
SHA-256 `6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a`
matched all launch, action-intent and capture records; no harness revision change.
Launcher `run.py` SHA-256
`7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`;
`fetch.py` SHA-256 `2ec9f5237d5dea21891c48e1f51ee8e5c1f7d53615457791f7ae2b268d385358`.

| Profile | Session / generation | Ordered `actions.jsonl` SHA-256 (148 records each) | Private `lisp.virtualmem` bytes / SHA-256 |
| --- | --- | --- | --- |
| Full | `med-help-full-3458c009f98f` / `000001-22fa7f0bea38` | `d2c516fd4e7974869768870164b7fa4ebbf0e229bafff2c113980898299a685e` | 11,774,976 / `1e3f521117ec0c2d12cdf7fa5bae567d33b1f27ae34c54accdc24630a679afae` |
| Apps | `med-help-apps-9cedc81d4f95` / `000001-1105768c2db9` | `9d35818fdf35e52ac1a5627cf6777199469040f1085466dd75e91442c2c9190d` | 14,034,944 / `93441ef56627dc9894c4c66d0be0043930167d670c8305df4ba55be025f747e2` |

Join each capture to its generation's final `run.json`. After `(il:logout)`, both
launcher wrappers exited naturally with return code 0 (`launcher_exited`, no
launcher signal); Xvfb exited 0 on harness teardown via TERM. In both, `forced_stop`,
`state_may_be_incomplete` and `wrapper_kill_escalated` were false, and the base
sysout matched its launch digest. Direct Maiko exit status was not observed.
Private sysouts were neither resumed nor verified persistent (`guest_save_verified`
null). No stop result is inferred from a capture.

Selected local captures below are `1222×822`; the pixel hash is decoded RGB8
row-major, no alpha. Full actions, output probes, and intermediate captures stay local.

| Profile / capture | PNG SHA-256 | RGB8 SHA-256 |
| --- | --- | --- |
| Full `0002-help-string` | `a7981a55cfc7b175d9019c59549580b5074d41a33113677916a9a4794e52186c` | `dac086435dbda1b89bbc05e712bcd487182e9d6fb9b27f8ccd7dfccf7a61c93f` |
| Full `0003-man-irm` | `b68542429c594ee8f484c62db39cb8162cea639f78fdba91bfe76e9f7c48553e` | `a396a431ee4b6fa888704605dc096184f1b4c915fe8d381bb342e922388163f2` |
| Full `0004-compact-tree` | `88351328c4be035504c3a8b48d16df882aff13848db1e8c1beab9c3fcf5ca7f2` | `5d4f33275a22ab38c720765f4a0dabd73401027a55ee314637cd3d1371a8eeca` |
| Full `0006-find-hit` | `8becde67e1a5d8bfa8739e30903ed6d75551bfe4f2db19d0aefe8ae91434c1fb` | `4eff0e85e413226ce25ec599eb6e11aa7e01ce1f5e3bcaf7234956c982c93293` |
| Full `0008-find-miss` | `08f1e19f1e228404754a222582ab908e0d5b4790160f48a6722a7922d91c62b6` | `f189140647e623b2d3bce681d6c57e3efe0042f18a09189cce349c5cda4ba9bf` |
| Full `0010-lookup-miss` | `f971017ab3bf4edde3d7ea8e535fb713b3ef1ca9ee8437f67de5ad0d0500a022` | `4b7badb96148da2e79199d7c182222c4f67e8f61589f9af69951826d02938ef3` |
| Apps `0002-help-string` | `39924a76e128800925eff4f8a02cb445dbf949a3c65fdcad3fec43cbc8bc7fd5` | `50867074c3ba8dadf71b9c6ae3fb60b5f9822b2c8e2c9bad86a99429cef05493` |
| Apps `0003-man-irm` | `ef803f8809cdcb663e72ddb02ac238abee95f5c497c6b7f388a732ff4eb3e56e` | `cf95010259dc771c22ddeb73c2a6d62a42584d838017285ecf113bbf7e5a95c0` |
| Apps `0004-compact-tree` | `fe8532770ec856f306ecee6d5e114f30e1eb95b31ede1157d4af3c0796952322` | `f69df6d9797460eef0ac06e50b3dac76a037bf55f338b19cdbbc7615c7f9aa64` |
| Apps `0006-find-hit` | `5cf0cb64a731be916ee9b06e9bdcf034a1b23cbfa0989c56e6521ea2d54ce2db` | `665c79f3a33ca35353d08686f6b90b0a7fb6d4cb1faa82299b9723874b6fa71d` |
| Apps `0008-find-miss` | `14e1aa36a7bba394e7845fb5c797172d52775d1862144dc1553df46b4f61f7b0` | `ba629edf915bb6e9cfd0eb55e63f464f4449f9ed4c548c394eb4f8e9427a6ff8` |
| Apps `0010-lookup-miss` | `dab464381057e230fffe4310abcd65b47937c99324b5d1ee18cec171b3cc8990` | `5a2a7d924c4574d5b131332504ae76ecdab297e726fff703dbf823de75fe0e21` |

Screenshot TODO: captures for these probes are local because they include readable
IRM prose and have not had individual rights review. The already reviewed compact
[Lookup crop](help-workflow.md#browse-from-the-background-menu) is evidence of the
menu, not of **Find!** or `man` results. See the [rights policy](../screenshot-publication-rights-review.md).
No raw screenshots, source bodies, extracted manual text, or runtime artifacts are
published by this specification.

Last verified: 2026-12-13.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[hs]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/HELPSYS#L97-L228
[refs]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/HELPSYS#L1369-L1427
[cref]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/HELPSYS#L1495-L1546
[index-src]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/HELPSYS#L1553-L1720
[external]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/HELPSYS#L212-L366
[nav]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/DINFO#L156-L316
[compact]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/DINFO#L317-L430
[controls]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/DINFO#L469-L715
[panes]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/DINFO#L717-L1004
[text]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/DINFO#L1004-L1115
[exec]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L1345-L1417
[exec-doc]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L429-L450
[ttyhelp]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/TTYIN#L4217-L4316
[word]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/TTYIN#L5631-L5687
[title]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-WINDOW#L1716-L1746
[search]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-FIND#L377-L426
[find-matcher]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-FIND#L461-L552
[find-parser]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-FIND#L640-L685
[find-selection]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-SELECTION#L2512-L2537
[free]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FREEMENU#L2163-L2276
[full-load]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-FULL#L82-L94
[apps-load]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-APPS#L22-L84
[apps-greet]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/greetfiles/APPS-INIT#L117-L218
[strip]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/greetfiles/APPS-INIT#L220-L339
[showdoc]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/greetfiles/APPS-INIT#L399-L401
[graph-data]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/dinfo/IRM.DINFOGRAPH#L6-L15
[primer]: https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/198510_Koto/3102300_Interlisp-D_A_Friendly_Primer_Nov86.pdf#page=84
