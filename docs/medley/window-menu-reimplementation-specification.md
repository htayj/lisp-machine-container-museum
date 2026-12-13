---
type: Reimplementation Specification
title: Medley native window menu dispatch reimplementation specification
description: Ordered menu paths and gesture routing for the pinned Medley full image and three native application fixtures.
tags: [medley, interlisp, window-system, menus, reimplementation]
timestamp: 2026-12-13T05:55:00Z
---

# Medley native window menu dispatch reimplementation specification

## Status and reconstruction claim

**Right is not a universal “context menu” binding.** In the packaged Medley full
image, background right presents desktop commands, and ordinary window right
presents commands targeting a window. The FileBrowser table and editable Grapher
can take right before that default; Inspector uses middle for its own menu and
inherits right for the window itself. The same window-command menu can also have
different targets for different items on the same attached pane.

Target: Linux x86-64 release [`medley-261130-635f9f8f_260319-9259716e`][release],
packaged `full.sysout`, default greet file, fresh login directory, Maiko's classic
X11 backend with the harness `X` keyboard. One finite profile, **Full-menu**, covers
native popup and attached-menu dispatch for the default background, standalone
`CREATEW`, idle default FileBrowser with two plain files, ordinary ALIST Inspector
with two one-element list values, and editable Grapher with no client left, middle,
or copy callback. **MUST** statements apply to these contexts at the specified
interaction boundaries. This does not claim compatibility for every GUI or application command, alternate
image/backend, physical keyboard, pixel placement, API signature, Lisp representation,
compiled body, or binary interface. A dispatch
leaf is identified even if its subsequent command body is outside the profile.

## Normative language and evidence ledger

`MUST` and `MUST NOT` denote requirements at the specified compatibility level.
Unexercised source paths are explicitly separate from live conformance.

| Code | Evidence | Scope and limit |
| --- | --- | --- |
| `S-W` | Pinned [window dispatcher][window], [attachments][attached], [menu tracker][menu], and [Maiko X input][maiko] | Source-visible routing, state and cleanup; not proof every compiled branch ran |
| `S-A` | Pinned [FileBrowser][fb], [TableBrowser][tb], [Inspector][ins], and [Grapher][graph] | Default handler bodies and app-specific calls; see the section-specific spans below |
| `A` | Release archive, shipped `full.sysout`, `ldex`, greet file, and `full.dribble` | Artifact identities and build-log evidence, not exact source-to-image correspondence |
| `R` | [Live probe](../../scripts/medley-window-menus.py) on isolated Xvfb; ordered actions and guest table/return trace | Actual objects, selected branches, and selected outcomes in this fixture; not exhaustive gesture injection |
| `R-SUP` | Separate modifier, secondary-menu and synthetic error runs of the same probe | Held XTEST modifiers; physical input reaches real dispatch, but callbacks or `MENU` return are deliberately stubbed where noted |
| `R-LIVE` | `--supplement live`: device modifier samples, stock Orientation and Sort, and tracked popup error/reset and attachment tests | Delegates to resident `MENU` and the selected command bodies; uses disposable callback faults and attachment commands, not destructive tests |
| `D` | [Input and windows](input-and-windows.md), [browsing and inspection](browsing-and-inspection.md) | Independent hands-on checks, manual links and documented release differences; not a substitute for `R` |
| `M` | [Interlisp-D Reference Manual, User Input/Output Packages][irm], [FileBrowser][fb-man], [Grapher][graph-man] library manuals | Historical public behavior, not the current compiled inventory |

### Compatibility levels

**L0 (menu model):** reproduce the finite ordered trees, trigger contexts,
shadowing, action descriptors, action targets and nesting. `R` exhaustively reads
*item descriptors* on the selected menu records, not every possible input event.
**L1 (observed behavior):** in addition, reproduce the discriminating held-button,
release/cancel and persistent-panel traces below. Source-derived unexercised
branches are requirements for the source model, not certified live behavior.
For the tested release prefer `R` when it differs from `M` or a source initializer:
for example, the FileBrowser initial table alone misses **Thin** and the background
base entries alone do not reproduce the loaded menu order.

## Architecture, state and precedence

Classic Maiko translates X buttons 1/2/3 to guest Left/Middle/Right. Lisp hit-tests
window regions and owns the menus; these are neither X popup widgets nor CLIM
frames, command tables or presentation translators (`S-W`, `S-A`). X harness
coordinates are top-down in the selected X window; Lisp applies live display and
window-relative transforms and clips client regions separately from title/border.
Do not use the witness coordinates as generic menu hit boxes.

A routing state consists of the previous window/button sample, current pointer hit
(including no window), current guest button bitset and modifier state, candidate
window's button/copy/entry hooks and associated TTY process, and its central/attached
window relationships. A menu owns a *sequence* of item identities. Each item has a
label, optional action, optional delayed hover detail, and optional ordered submenu
with an opening policy. Labels may repeat in one tree; path and owning menu, not
text equality, identify a choice. Guest menus also retain image/grid and placement
state. `WindowMenu` and `BackgroundMenu` reuse a typed menu already in their caches;
a changed registration list is not necessarily a new effective menu until the cache
is invalidated. Do not flatten a column layout, submenu, or pane attachment into a
single string-keyed dispatch map (`S-W` `WINDOW`:540–769, `MENU`:64–150,407–644,
748–785,1184–1199,1223–1340).

Apply these gates in order (`S-W` `WINDOW`:535–684,688–769,1405–1408):

1. Perform window-boundary/scroll checks before ordinary button routing. Crossing
   with the same button state held must not act like initiating another press at
   the destination. Cursor-entry/exit hooks and release at a new hit window can
   suppress delivery of the transition to the newly entered window.
2. Right-*only* with no window right-hook enters `DOWINDOWCOM` before the ordinary
   TTY-entry/button-hook logic. Exception: in the background, a down Copy key with
   a callable `BACKGROUNDCOPYRIGHTBUTTONEVENTFN` takes that path instead. `.COPYKEYDOWNP.`
   is Lisp Left Shift, Right Shift or Copy; it is not Ctrl.
3. Otherwise, on a changed button state in a window, an associated process not
   owning the TTY may take the entry hook first for a press, except when Copy is
   down. If that gate does not fire, use a present copy hook while Copy is down,
   else the right-hook for right-*only*, else the ordinary button hook. The special
   right-only path in step 2 outranks this copy hook. Do not map all multi-button
   states to right-only. The default handler catches ordinary callback errors at
   the protected invocation boundary and resamples after a handled operation.
4. In the background, ordinary/copy transition callbacks are separately optional;
   both were NIL in `R`. `R-LIVE` distinguished held X `Insert` (guest `COPY`)
   from both X Shift keys before the Copy-background route. Middle alone did not
   post a native desktop menu. An empty
   space is not a window with an empty title. `DOWINDOWCOM` with a window checks
   its `DOWINDOWCOMFN`; otherwise it checks the caret, raises the window, reads the
   shared popup, evaluates a returned list or applies a returned atom to the
   window. No choice is not an action. `DOBACKGROUNDCOM` evaluates the returned form
   under an error trap, with no window target.
5. `DOATTACHEDWINDOWCOM` exposes the same `WindowMenu` but chooses the central
   window **after** reading the result. `PASSTOMAINCOMS = T` passes all commands;
   a list passes matching commands after synonym lookup (e.g. interactive Close
   maps to `CLOSEW` in source); otherwise use the attachment. `R-LIVE` matches a
   synthetic canonical name and rejects the raw alias as a list member. Set the dynamic
   `WINDOW` target before evaluating a form. Propagated close runs attachment
   cleanup, not session exit (`ATTACHEDWINDOW`:239–285,2026–2033).

## Popup lifecycle, failure and recovery

1. `MENU` builds or reuses the menu image for the current screen, positions/clamps
   it, opens it temporarily, and delegates to `MENU.HANDLER`. A pressed pointer
   tracks highlighted items. A process-menu invocation can start before any
   press, hold a boxed candidate instead, and wait for a user press (`S-W`
   `MENU`:96–147,407–635,1110–1170).
2. A normal submenu arrow denotes a separate route: while on that item's row,
   move out through its right edge. A `POPUP` submenu marker can instead open on
   highlighting the parent. Do not make the presence of children suppress the
   parent's independent action. A leftward escape from a nested call can resume
   the previous menu. Parent/child positions can overlap near a screen edge;
   the selection contract is not a statement of exact clamp pixels (`S-W`
   `MENU`:465–519,1223–1263,1304–1342).
3. Release commits the current valid item and button. Moving away, waiting for
   the new hit sample, then releasing outside cancels the held-button popup in
   `R`. Sending movement and release in one host call can commit the previous
   sampled item (an exploratory attempt did so). Some process menus remain active
   for another press after an outside release rather than returning immediately;
   the Sort witness includes a separate outside click. Cleanup reverses selection
   highlights and closes temporary images before the outer popup dispatches.
   A nested call returns an item/button pair to its parent; the outer dispatch
   invokes `WHENSELECTEDFN` or the default decoder. Dummy items are skipped. A
   callback error after commit is not specified to roll back its side effects
   (`S-W` `MENU`:96–147,357–405,485–644; `R`). A normal `CL:ERROR` raised by a
   held callback can leave the temporary image open while the debugger is active;
   aborting that debugger tears down the image. Direct `ERROR!` and `RESET` in
   the held callback also unwind before selection in the tested fixture. The
   previously open window is closed and the menu's image slot is still non-NIL
   in these cases (`R-LIVE`); this is not a general rule about every reset class.
4. Hover/help is item-local: the delay and `WHENHELDFN` control prompt text; the
   held/unheld path resets when the choice changes or leaves. `PPROMPT3` uses the
   item's third element for the desktop and generic window menus; ordinary menus
   supply their own held hook or default. It is not a keyboard command tree or a
   Help accelerator. Exact dwell and prompt text are not conformance targets
   (`S-W` `WINDOW`:1032–1042, `MENU`:344–355,542–562,1345–1408,1634).

## Input and menu inventories

See [input and windows](input-and-windows.md#x-keyboard-to-guest-tty) for the
separate Maiko-to-TTY route and the [startup Exec input specification](exec-input-reimplementation-specification.md)
when `Exec (XCL)` retains that TTY. That specification does not establish which
TTYIN mode an app-opened prompt will acquire. The four witnessed window fixtures had `PROCESS = NIL`
and no independent app keyboard dispatcher in the selected window handlers. In
these surfaces there are **no application-owned direct keys, key prefixes, repeat
counts, numeric arguments, keyboard menu accelerators, or CLIM presentation
bindings** in the inspected routes. Typing with the pointer over them does not by
itself create a new keyboard owner; the TTY owner and its bindings remain separate.
Prompts opened by commands can acquire the TTY and use a line reader, Lisp reader,
or editor; those are distinct input contexts, not permanent menu accelerators.
Outside the enumerated pointer/modifier cases there is no extra menu command;
fall through to the substrate hooks above, not to a guessed command from the label.
No exhaustive keyboard injection or prompt-editor inventory is claimed (`S-W`,
`S-A`, `R`, `D`).

### Background and generic window

Notation: ordered siblings appear in listing order, indentation means an arrow
submenu, and arrows point to operation IDs or meaningful semantic operands. Those
IDs are not public API signatures. Selecting the parent's label does not enter the
submenu. `R` traced the normal background and generic row trees. The four Copy
background descriptors were generated from the live backing list. `R-SUP`
intercepted the route; `R-LIVE` ran the real popup tracker and canceled without
executing its entries.

```text
Right-only on background
  DInfo => DINFO.SELECT.GRAPH
  FileBrowser => FILEBROWSER
  Chat => SPAWN.CHAT
    No Login => SPAWN.CHAT(NONE)
  PS Orientation => separate orientation menu, then assign preference
    Ask => preference ASK
    Landscape => preference T
    Portrait => preference NIL
  Idle => IDLE
    Show Profile => display idle options
    Set Timeout => prompt for TIMEOUT
      Never => TIMEOUT 0
    Choose Display => set DISPLAYFN
    Forget => display FORGET
      Do => set FORGET T
      Don't => set FORGET NIL
    Allowed Logins => display ALLOWED.LOGINS
      Unlocked => set UNLOCKED
      Locked => set (T)
      Any Login => set (*)
      Group => set ADD
        Include Previous User => set T
        Add Member => set ADD
        Remove Member => set REMOVE
    Authenticate => display AUTHENTICATE
      Do => set T
      Unix => set UNIX
      NS => set NS
      GV => set GV
      Don't => set NIL
  SaveVM => SAVEVM
  Snap => SNAPW (no window argument)
  Hardcopy => capture selected region for default printer
    To a file => capture region, ask image file
    To a printer => capture region, ask printer
  EXEC => ADD-EXEC with TTY, default profile
    Xerox Common Lisp => profile XCL, own TTY
    Common Lisp => profile LISP, own TTY
    Interlisp => profile INTERLISP, own TTY
      Old-Interlisp => profile OLD-INTERLISP-T, EVALQT, own TTY
  PSW => PROCESS.STATUS.WINDOW
  TEdit => TEDIT

Copy-key + right-only on background (live route and cancel)
  SNAP => BITMAPOBJ.SNAPW()
  Snap 50% => BITMAPOBJ.SNAPW(0.5)
  Snap 50% & Save => BITMAPOBJ.SNAPW(0.5, T)
  Insert saved => COPYINSERT(*INSERT-BITMAP*)

Right-only on ordinary window (also when invoked by a fallback)
  Close => INTERACTIVE.CLOSEW
  Snap => SNAPW
  Paint => PAINTW
  Clear => CLEARW
  Bury => BURYW
  Redisplay => REDISPLAYW
  Hardcopy => send window to default printer
    To a file => convert window to image file
    To a printer => send window to chosen printer
  Move => MOVEW
  Shape => SHAPEW
  Shrink => SHRINKW
```

The generic fixture's left/middle ordinary transition hook is `TOTOPW`, not a menu.
Copy modifier alone is not a popup binding. For command selection versus the command's
next stage, `D` independently observed background **PSW** opening a placement
outline before any status window was placed. The separate **Default Orientation**
chooser has no nested leaves: Ask returns `ASK`, Landscape returns `T`, and
Portrait returns `NIL` (resident record). Select the **PS Orientation** parent,
not its arrow, to enter this chooser. In `R-LIVE`, choosing Landscape set
`POSTSCRIPT.PREFER.LANDSCAPE` to `T`; dismissing the chooser by an outside left
click then set it to `NIL`. Dismissal was not a no-op: the calling command assigns
`MENU`'s NIL result. The test does not select Portrait or print anything.
The source initializer contains base registrations and extension points; treat the realized live menu,
not source definition order across files, as the selected release order (`R`, `D`,
`S-W` `WINDOW`:3955–4001, [`IDLER`:738–803][idler], [`POSTSCRIPTSTREAM`:3992–4002][ps]).

### FileBrowser: table, attached command panel, generated Sort

Right inside the table goes to `TB.BUTTONEVENTFN`, not the title menu. Left replaces,
middle adds, right extends/contracts an existing range; Ctrl+left/middle removes,
and Ctrl+right may extend to deleted-but-selectable rows. Substrate Copy instead
selects `TB.COPYBUTTONEVENTFN`, which tracks an eligible name until Copy release.
Selection requires a ready browser and lock; an interior drag has provisional
highlighting, commits on release inside, and restores provisional display on exit.
Right outside the client area of the table falls back to the generic menu. The
other title is on an *attached window* and reaches the same generic menu by a
different route. `R` read `PASSTOMAINCOMS` on four attachments: one `T` and the
others lists including `CLOSEW`, `MOVEW`, `SHAPEW`, `SHRINKW`, `BURYW`, and
`HARDCOPYIMAGEW` (one list also has `REDISPLAYW`). (`S-A` `TABLEBROWSER`:258–311;
`FILEBROWSER`:531–659, `R`.)

The default persistent **FB Commands** strip owns the following tree. The trace
exercised left on Sort, not every button on every item. Source passes the actual
selector button to the item's handler; do not replace it with a synthetic left
button or pass a submenu's parent action in place of the leaf. The attached strip
has `MENUBUTTONFN` for the ordinary transition hook but no right-only override, so
right on it takes window commands, not the FileBrowser strip's ordinary path.

```text
Delete => FB.DELETECOMMAND
  Delete Selected Files => FB.DELETECOMMAND
  Delete Old Versions => FB.DELVERCOMMAND
Undelete => FB.UNDELETECOMMAND
  Undelete ALL Files => FB.UNDELETEALLCOMMAND
Copy => FB.COPYCOMMAND
  Copy using TEXT FileType => FB.COPYTEXTCOMMAND
  Copy using BINARY FileType => FB.COPYBINARYCOMMAND
Rename => FB.RENAMECOMMAND
Hardcopy => FB.HARDCOPYCOMMAND
  To a file => FB.HARDCOPYCOMMAND(FILE)
  To a printer => FB.HARDCOPYCOMMAND(PRINTER)
See => FB.EDITCOMMAND(READONLY)
Browse => FB.BROWSECOMMAND
Edit => FB.EDITCOMMAND
  TEdit => FB.EDITCOMMAND(TEDIT)
  Lisp Edit => FB.EDITCOMMAND(LISP)
Load => FB.LOADCOMMAND
  IL:LOAD => FB.LOADCOMMAND
  CL:LOAD => FB.LOADCOMMAND(CL:LOAD)
  Load PROP => FB.LOADCOMMAND(PROP)
  Load SYSLOAD => FB.LOADCOMMAND(SYSLOAD)
  LOADFROM => FB.LOADCOMMAND(LOADFROM)
  LOADCOMP => FB.LOADCOMMAND(LOADCOMP)
Compile => FB.COMPILECOMMAND
  TCOMPL => FB.COMPILECOMMAND(TCOMPL)
  BCOMPL => FB.COMPILECOMMAND(BCOMPL)
  COMPILE-FILE => FB.COMPILECOMMAND(CL:COMPILE-FILE)
Expunge => FB.EXPUNGECOMMAND
Recompute => FB.UPDATECOMMAND
  Same Pattern => FB.UPDATECOMMAND
  New Pattern => FB.NEWPATTERNCOMMAND
  New Info => FB.NEWINFOCOMMAND
  Set Depth => FB.DEPTHCOMMAND
  Shape to Fit => FB.SHAPECOMMAND
  Fix directory dates => FB.FIX-DIRECTORY-DATES
Sort => FB.SORTCOMMAND, then a separate attribute popup for this completed listing:
  Name => NAME
    Decreasing version => NAME
    Increasing version => (NAME T)
  SIZE => SIZE
    Decreasing => SIZE
    Increasing => (SIZE T)
  CREATIONDATE => CREATIONDATE
    Newer first => CREATIONDATE
    Older first => (CREATIONDATE T)
  AUTHOR => AUTHOR
Thin => FB.THINCOMMAND
```

Selecting a strip item forks a command process, locates the main browser and the
parent item (for busy shading), obtains the browser lock and invokes the selected
leaf with the browser, button, item, menu and optional extra argument. Failure to
acquire the busy state follows the flashing branch. Cleanup removes transient
busy/Abort UI; the source-only `--Abort--` menu is conditional and kills the
recorded running update once if not already aborting. Do not infer transaction
rollback from removing Abort. No destructive action was run. A separate dossier
observed **Same Pattern** behavior via the **Recompute** parent and the pinned
image's `See` font-family failure; these are distinct from command enumeration.
Sort depends on current columns; an early exploratory read before population had
only Name, not a conflicting fixed schema. `R-LIVE` chose the Name submenu's
**Increasing version** leaf (the delegated selector returned `(NAME T)`) and
then **SIZE**. With one small and one larger private file, SIZE put `beta.txt`
first where `alpha.txt` had been first. This proves real reorder by the SIZE
command, not visual similarity of menu leaves. The Name run had no duplicate
versions and does not prove version tie order (`S-A` `FILEBROWSER`:302–400,
609–625,932–1048,2880–3009; `R`; `R-LIVE`; `D`).

### Inspector: ALIST with list-valued cells

Left tracks and highlights a key or value item. Middle in the interior commands the
**current selection**, not the cell under the middle press. With no selection it
posts a diagnostic and waits for release, without a popup (`R`). See the
[reviewed Inspector capture](browsing-and-inspection.md#inspector-property-menu-routing)
for a selected-property popup. The property
callback gets property/datum/window; the value callback gets value/property/
datum/window. Middle on title/border uses the title callback or its default. Right
inherits the generic window menu. Copy takes the copy hook in the ordinary route
but not ahead of the right-only window-command shortcut (`S-A` `INSPECT`:494–611,
718–835,1383–1442,1484–1514; `R`).

```text
Middle on title/border
  ReFetch => REFETCH
  IT←datum => SETIT (datum)
  IT←selection => SETITTOSEL (selected item)
  Add tag => ADDTAG (then Tag> line input)
Middle in client with selected property
  Set => SET (then Eval> expression, can mutate object)
  Inspect => INSPECT(property)
Middle in client with selected (11) list value
  DisplayEdit => DEDITE
  TtyEdit => STANDARDEDITE
  Inspect => INSPECT/TOP/LEVEL/LIST
  As a record => INSPECT/AS/RECORD (then record-type chooser)
```

The title labels are rendered from `IT_datum`, `IT_selection` and `"Add  tag"`.
The selected value `(11)` is itself **not** an ALIST: this popup does not contain
**As an ALIST**, unlike the first format chooser for the whole synthetic datum in
`D`. Source adds an ALIST option, else PLIST option, and possibly a typed-record
option depending on the object. `R-SUP` called the actual constructor with a fresh
ALIST and a fresh PLIST, intercepting the constructed menu before drawing. The
same four choices shown for `(11)` were followed by **As an ALIST** →
`INSPECT/ALIST` and **As a PLIST** → `INSPECT/PLIST`, respectively. Other value types can skip menus entirely, e.g.
a small integer displays a diagnostic and NIL cannot be inspected. With no
current item, **IT←selection** warns rather than replacing `IT`. `D` established
actual selected-value transfer and Add tag; the `R` run canceled the menus and did
not evaluate a Set expression. There is no claim of undo (`S-A`, `D`).

### Grapher: editable Lisp window, no client callbacks

Ordinary left/middle with no selected client callback does not post the edit menu.
A right-only press inside the client area routes to `GRAPHEDITEVENTFN`; outside the
client area (including title) the handler falls back to the generic window menu.
Inside, Ctrl+right selects `TRACKNODE` instead of showing the edit popup, below the
substrate's Copy priority. Copy dispatches `GRAPHERCOPYBUTTONEVENTFN` (no client copy
callback in the fixture). Arming a command such as **Border** is a different state:
the modal picker can use any Lisp mouse button inside the client area and returns
the node on release. The command can abort on no selection. `D` exercised left to
choose `ROOT`; it did not test every modal button. No callback-based variants or
embedded image objects are part of this profile (`S-A` `GRAPHER`:961–1004,1041–1081,
1576–1600,1854–1886,3093–3120; `R`; `D`).

```text
Right-only, inside editable graph, unmodified
  Move Node => MOVENODE
    Move Single Node => MOVENODE
    Move Node and Subtree => EDITMOVESUBTREE(graph window)
    Move Region => EDITMOVEREGION(graph window)
  Add Node => ADDNODE
  Delete Node => DELETENODE
  Add Link => ADDLINK
  Delete Link => DELETELINK
  Change label => CHANGELABEL
  label smaller => SMALLER
  label larger => LARGER
  <-> Directed => DIRECTED
  <-> Sides => SIDES
  <-> Border => BORDER
  <-> Shade => SHADE
  STOP => STOP (close graph)
```

The standard menu path returns a symbolic operation to the graph handler; the two
multi-node move leaves are forms evaluated by the menu under the dynamic graph
window binding. **STOP** closes the graph view, not the image or session. The
curated [Grapher example in the dossier](browsing-and-inspection.md#grapher-make-one-node-stand-out)
shows the post-Border result; the new probe observes the menu and target split,
not a second proof of graph mutation.

## Modifier routing and synthetic error witnesses

`R-SUP` uses one complete X gesture per chord: down modifier, down button, hold
0.25 s, up button, up modifier. No modifier is intentionally left down between
calls. The harness's release outcome is necessary evidence of host dispatch;
the guest trace below distinguishes the cases. `MENU` logs the reached object
and returns NIL without drawing it, and the graph's Track/Copy hooks log rather
than editing or copying. Accordingly these counts are **routing witnesses**, not
stock modal action, repeated-callback, graph movement or clipboard guarantees.
The table row selector ran unmodified against the two private unmarked files.

| Input and context | Observed discriminator |
| --- | --- |
| Right on background, then Shift+right | Normal background on the first press, Copy background on the second. |
| Shift+left on standalone window with probe-owned Copy hook | Copy callback logged left-down bit 4 and release bit 0. |
| Shift+right on same window, still without `RIGHTBUTTONFN` | Press took `WindowMenu`, not the Copy hook. The quickly returning stub let the subsequent no-button transition reach the Copy hook; do not require that extra callback after a stock modal popup. |
| Right in Grapher body, then Ctrl+right in body, then Ctrl+right on title | Edit menu, `TRACKNODE`, generic menu respectively. The title/client gate wins over Ctrl. |
| Shift+right in Grapher with `RIGHTBUTTONFN` installed | Copy callback, not edit menu; it observed bit 2 down and bit 0 up with the stub. |
| FileBrowser left then Ctrl+left on first row; repeat with Ctrl+middle | Selection count 1→0 in each run of the pair. |
| FileBrowser left on first row then Ctrl+right on second | Count 1→2. Deleted row inclusion is still source-only. |

Three synthetic cases further distinguish dispatch from command outcomes:

- Direct `DOSELECTEDITEM` with a dummy item returned NIL without reaching the
  callback. A normal item reached the same callback with `LEFT` and returned
  the probe's marker.
- The standalone window's temporary ordinary button callback logged a mutation
  then performed `ERROR!` (a nonlocal unwind). The following press reached the
  replacement handler and the earlier mark survived. This tests ordinary
  protected dispatch only, not whether `CL:ERROR` enters a debugger or whether an
  arbitrary error in the higher-priority `DOWINDOWCOM` branch is swallowed.
- For a new scratch attachment, direct `DOATTACHEDWINDOWCOM` received the same
  harmless list-valued menu return under two different `PASSTOMAINCOMS` settings.
  The command saw the central window with `T`, the child with NIL. The test
  exercises actual evaluation and dynamic `WINDOW` binding, not physical target
  selection or every synonym. These hooks and guest definitions are private.

## Live modifier, secondary-menu and fault witnesses

`R-LIVE` uses XTEST with the pinned X keyboard map. The probe samples instantaneous
`KEYDOWNP` values inside the guest, in order `COPY`, `LSHIFT`, `RSHIFT`. The
standalone window's probe-owned Copy callback and the real Copy-background menu
entry both saw the following states; the latter ran the stock tracker and was
canceled. No bitmap or clipboard command ran.

| Held X key | Guest Copy, Left Shift, Right Shift | Result on left press in scratch window / right press on background |
| --- | --- | --- |
| `Shift_R` | NIL, T, T | Copy hook / Copy menu |
| `Shift_L` | NIL, T, NIL | Copy hook / Copy menu |
| `Insert` | T, NIL, NIL | Copy hook / Copy menu |
| None (subsequent background right) | NIL, NIL, NIL | Ordinary background menu |

Do not model right Shift as setting only the observed `RSHIFT` predicate in
this profile. The `Insert` result is independently distinguished from the Shift
paths, not inferred from a menu caption. The pinned X key map associates `Insert`
with guest code 89; these tests do not cover arbitrary host keys or keymaps
([Maiko X key map][xkeymap], `R-SUP`, `R-LIVE`).

For the fault fixture, a physical left press in a private window opens a real
popup. The fixture arms only one callback execution per trial so a restarted
mouse process cannot repeat the injected fault on the same still-held press.
The held callback logs that the menu is open before dispatching the chosen fault:

- Ordinary `CL:ERROR` produces a visible `SIMPLE-ERROR` debugger while the popup
  is still visible. Focus the debugger and submit `^` followed by Return. Then
  the guest reports unwind rather than normal return, and the previously recorded
  temporary image is closed.
- `IL:ERROR!` and direct `IL:RESET` each unwind the active popup before any leaf
  dispatch. Both close the previously recorded image. The menu image slot is
  non-NIL after all three faults. This is distinct from the source's conditional
  cache-clearing branch for `RESETSTATE` `RESET`/`HARDRESET`
  ([`MENU`:1170–1180][menu-reset], [`PROC`:1014–1055][proc-reset]).
- The pre-fault trace persists; none of the three reaches post-call code in the
  synthetic caller. A subsequent press chooses the harmless leaf, closes the
  popup, and returns normally. This checks renewed routing, not a general
  guarantee of atomic rollback or a debugger restart contract.
- In a separate scratch attachment, physical right opens a one-item replacement
  `WindowMenu` via resident `DOATTACHEDWINDOWCOM`. Selecting that same harmless
  alias targets the central window when `PASSTOMAINCOMS` lists the canonical
  command, and the child when it lists only the raw alias. Neither selection
  closes or prints anything.

## Conformance tests and oracle limits

| Test | Discriminates | Required result |
| --- | --- | --- |
| `T-INVENTORY` | Source list substitution, action/label error, reordered or missing nested leaf, wrong runtime context | Verify both pinned witness digests, including phase, ordered trees, attached and window properties, routed popup results, and command/selection rows. Offline tests reject malformed hierarchy and shape-consistent omission/action substitution. |
| `T-TARGETS` | Right always means desktop menu or app menu | Middle on background does not open a popup. Right on background, right on plain title, middle on Inspector title, then right on Inspector title are distinct observations. Grapher inside vs title shows different records. FileBrowser counter/title and panel-title routes present generic menu. |
| `T-CURRENT` | Inspector middle uses pointer cell, or FileBrowser treats right in interior as system menu | Middle on an unselected Inspector shows a diagnostic; left select a key, middle in blank client area opens property menu; repeat with a value opens list chooser. Left-select first file, right on second extends to two selected files. |
| `T-NESTED` | Persistent click immediately invokes a sort, or arrow is merely decoration | Left **Sort** reaches `FB.SORTCOMMAND`; popup includes four attributes; move right from Name while down enters the two version-order leaves. Cancel, with nil returns from the nested and parent calls; no sort leaf dispatched. |
| `T-ABORT` | Selecting by hover alone, or release outside still runs old candidate | Hold each sampled popup, move out separately, wait, release; all 12 popup results are NIL. The persistent Sort selection is an intentional dispatch and is recorded separately. |
| `T-MODIFIER` | Copy conflated with Shift; Copy always wins or never wins over right; Ctrl interpreted like ordinary right | Match the distinct guest flags and real background cancel for `Insert`, both Shift keys, and the unmodified control in `R-LIVE`, plus the Grapher/FileBrowser discriminator in `supplement-chords`. |
| `T-SECONDARY` | Parent treated as arrow-only, cancel preserves preference, or generated Sort never commits | Select the real Orientation chooser and dismiss a second invocation, observing `T` then `NIL`. Select Name → Increasing version and then SIZE; verify selected operands and first file `alpha.txt`, `alpha.txt`, `beta.txt`. Constructed ALIST and PLIST descriptors remain separate `R-SUP` evidence. |
| `T-ERROR` | Ordinary errors automatically close a tracked popup, unwind selects a leaf, or reset leaves the old window open | Observe the open popup with debugger and abort by `^` + Return; direct `ERROR!` and direct guest `RESET` also unwind. In all three verify that pre-fault markers survive, the recorded image is closed, post-call code is skipped, and later selection works. |
| `T-CALLBACK` | Dummy item dispatches, or attached commands always act on their own window | The synthetic supplement returns NIL without the dummy callback. `R-LIVE` confirms physical selection matches canonical target central then raw-symbol miss child. |

## Known unknowns and runtime obligations

The original modifier, secondary-chooser and active-popup fault obligations
have bounded `R-LIVE` witnesses. The following wider claims remain reserved:

- `TODO-RUNTIME-CHORD-MATRIX`: simultaneous buttons, multiple modifiers,
  cursor-boundary/scroll cases, and Ctrl+right across a marked-but-not-expunged
  row. Use routed callbacks and selection flags, not just pixels. The pinned
  harness's bounded `gesture` accepts one key plus one button only.
- `TODO-RUNTIME-OTHER-PROMPTS`: exercise other FileBrowser columns, version
  ties, busy Abort, Inspector record-type selection, Grapher edit modes and their
  prompt-owned keyboards, including cancel and negative cases. The ordered
  descriptor census is not a complete application GUI or a census of later
  modal commands.
- `TODO-RUNTIME-INTERRUPT-RESET`: distinguish the physical reset interrupt from
  direct `IL:RESET` in a held popup, including the source's cache-invalidation
  state and physical press/release retention. Exploratory `Ctrl+D` runs did not
  discriminate this: the pinned harness `key` uses `xdotool --clearmodifiers`,
  which can temporarily release and restore mouse buttons. Direct guest
  `RESET` in `T-ERROR` avoids that input confound. Global grabs, debugger resume
  paths and arbitrary faults in higher-priority `DOWINDOWCOM` are not certified.
  Do not run SaveVM, printer, destructive file commands, Chat or login/idle
  administration to test routing.

## Preserved-system comparison and provenance

Run `python3 scripts/medley-window-menus.py --session UNIQUE` with the private
[Medley harness](runtime.md) dependencies in `PATH`. The driver creates the fixture
in that generation's private guest directory; it does not use an existing desktop.
The form enters through `Exec (XCL)`, creates the four windows in fixed regions,
projects live `WINDOWPROP` and `MENU` records, and installs temporary `MENU` and
`DOSELECTEDITEM` wrappers in the disposable image. `MENU` calls the original and
snapshots returned menu metadata; `DOSELECTEDITEM` logs before delegating (a log is
not a proof of the action's outcome). The projection refuses non-NIL custom
submenu callbacks and drops explanatory prose and executable lambda bodies. It
never evaluates enumerated output. Hooks are restored before the final dump; on
failure the host still stops the generation. The gesture order and relative
coordinates are in `run_gestures`. They are for the disposable fixture only; drift
in focus, geometry or sampling can land on a different item. The digest checks the
trace after the gestures, not as a guard before individual dispatches. The final
two popup rows are
**inner then outer** because the trace is recorded on return. Use
`--verify-tsv FILE --phase before` or `--verify-tsv FILE --phase after` for offline
replay, and `python3 -m unittest discover -s tests -p test_medley_window_menus.py`
for parser/gate checks without release media. Add `--supplement chords` (requires
harness `gesture`) or `--supplement base` (secondary constructor and synthetic
error/target cases only) to run the separate witnesses. Those produce
`museum-window-menu-supplement.tsv`; replay it with `--phase supplement-chords`
or `--phase supplement-base` respectively. Add `--supplement live` for
`R-LIVE`, or `--verify-tsv FILE --phase live` to verify its private ordered TSV.
With the same harness prerequisites, `MEDLEY_WINDOW_MENUS_LIVE=1` enables the
fresh-generation test in `test_medley_window_menus.py`.

| Identity | Bytes | SHA-256 |
| --- | ---: | --- |
| release `.tgz` | 183306570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `full.sysout` | 11510272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `ldex` | 1285520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| `MEDLEYDIR-INIT.LCOM` | 2489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |
| `alpha.txt`, `ALPHA` + LF | 6 | `1921b918b15842c7fdb115078e610263fac85f159c1d8e0ecec3d89a0faa4005` |
| `beta.txt`, `BETA` + LF | 5 | `a0d89cbe67e84a23d7de399463e2e9a6fb702a6c8acaab0dcdf36b32c2656d82` |

Final run `t13y-menus-g`, generation `000001-4778c94572f4`, 2026-12-13
05:00:47.621–05:01:12.313 UTC. Probe form SHA-256
`4732ce1191ad23da9dffdc53bac2eada0f975312db61df112066bacdfff69725`;
`actions.jsonl` SHA-256
`dfe9013c79fc76f6643a65bbfbaa9ae1ecaf76e62f3e788c00e3aac33e6cc09f`.
All 54 action intents had a `dispatched` outcome. Intent 1 loads the probe; 3–17
witness the background and plain window, 19–53 Inspector, 55–65 Grapher, 67–85
FileBrowser title/panel and row selection, 87–101 Sort and nested Name cancellation,
and 103–107 refocus Exec and restore hooks before the final dump. There were
42 before and 268 after item rows (including repeated records) and 12 completed
popup invocations. Before TSV SHA-256
`1ba0464187662d75225781faeffb120b91f9331bc58897c85041bbca1ce3b207`;
after `342f54a73fb61e1bd82cc58ecf967181ac57b8c023d3fd573b021827c7cfed61`.
The draft run `t13y-menus-e` independently gave the same two table hashes. Hashes
cover the ordered, text-normalized TSV representation, including action identifiers
and child paths, not pixels or action implementations.

`run.json`, actions and capture sidecars join the tool identities, input intents
and outcomes, capture hashes and shutdown. Linux x86-64 kernel 7.3.0, Python 3.14.8,
Xvfb 21.1.24 (`1280×960×24`), Bubblewrap 0.12.0, xdotool 4.20260303.1, xdpyinfo
1.4.0, ImageMagick 7.1.2-35. Launch harness SHA-256
`2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`.
Bubblewrap isolated mount, user, PID, network, IPC and hostname state, with
read-only release and private writable `/state`; XTEST advertised, MIT-SHM absent,
TCP not requested and connections without the cookie rejected. Target `Medley`,
X ID `2097153`, screen 0, `(0,0)`, `1222×822`. Stop: wrapper `SIGTERM` (`-15`),
Xvfb `0`, no escalation or separate Maiko exit status, no private sysout and
unchanged base hash, `forced_stop=true`, `state_may_be_incomplete=true`. It was not
an orderly guest exit or a save.

**Screenshot TODO:** all 18 captures and sidecars from this run are local and not
approved for publication; a separate image-specific review and narrow crop are
required before publishing. Representative local witnesses (all `1222×822`, pixel
hashes are row-major RGB8) are indexed here without linking the ignored payloads:

| Capture | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | --- |
| `0002-background.png` | `792d8a6b8711e78dcaa79f31ea64664ea28d578b5c2c934c227dfd2f8454e66e` | `3868e2b635eb570cf43d3786acfa035beafebac3f3b533669128a832da9ddf57` |
| `0007-inspector-property.png` | `a451bfc8e7bf40116ebb685420fe40d651414e9ef436a690506bb7c00b414507` | `f9b74bb9f712020904c638795cdbc8b62f0eb455c2cf3e82aad2e54eb1ecfdbe` |
| `0011-graph-edit.png` | `bb053be25a6ca061d10acaa063dd43473d24ab706fb6b8499cbe780b20d8931d` | `e04a6c393edba1169e2b8d6b66eacbc0e0f9f5fda9fcf8be964a309f1aa7c4d9` |
| `0018-files-sort-name-submenu.png` | `ddad4c291aa1a8c3b93b9a6150d106e12ce476006456096fb3d54ac1729de648` | `d9877bb86f502584b9dae3c78fcbd9107620521062bc6381276bf922d51610bb` |

### Supplemental generations

The supplementary runs used the same pinned release, base and greet artifacts,
X window identity/geometry and isolated Xvfb policies as above, but harness
SHA-256 `6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a`.
Their extra guest form SHA-256 was
`a1542a12566b1e13633b8a01a7b697cadc9996170f95208b018a9642904178b0`;
the baseline seed form and before-state digest were unchanged. Each produced 13
item descriptors. No system menu action or graph edit/copy was selected in these
interception runs. Both stopped by wrapper `SIGTERM` (`-15`), Xvfb `0`, no escalation,
no live processes, no private sysout, unchanged base hash, `forced_stop=true`,
`state_may_be_incomplete=true`. No separate Maiko status or orderly guest exit.

| Session and generation (UTC) | Scope and actions | TSV SHA-256 | `actions.jsonl` SHA-256 |
| --- | --- | --- | --- |
| `t13y-supp-c` / `000001-9d167a83bfe7`, 05:12:59.635–05:13:27.216 | 49 dispatched intents. 1/3 seeds, 5–17 recovery, 19–37 background/window/graph including six modifier strokes, 39–91 row changes with modifier strokes at 49/67/85, 93–97 refocus, attachment-target check and restore. | `e36014afe003e5af2e510ea05112b41435edde5844f4976e113dedeec0968e23` | `45c0174b223ae61ed47dcd9467298b7b3548727082cb57cd361d824b99bf88ea` |
| `t13y-supp-d` / `000001-a410e3a01c50`, 05:13:46.286–05:13:55.525 | 12 dispatched intents: 1/3 seeds, 5–17 recovery, 19–23 refocus, target check and restore; no modifier strokes. | `a2cbe49f09bef990cdac440cc788505642b7645d5498c86fe02fd3c30b07029f` | `49fec5d0558018a2446ce568ecd227e4b46c00bf59e08a5fe0eca3b908859236` |

The unreviewed final `0001-supplement-complete.png` frames record the recovered
synthetic workspace, not the intercepted menus. For `t13y-supp-c` the PNG/pixel
SHA-256 values are `7e85021f08865c91828be43e000215804b2172d5695f8754b3a8daa91f0dc5a7`
and `622b55bb4f4c47cac62dcd9ea6637e47742aa08bfda61b28e02ff81f68cea121`;
for `t13y-supp-d`, `735566c7d305dc3d46a8ab07e28ee9dc17b727e9d26bd4e7f47a9b878172d507`
and `c1d3f3592c0f5e0aba9ea1a472ba48f1fe2ea8c8e36127968b7745684c78404a`.
Raw frames remain local under the screenshot TODO above.

### Live command and fault generation

`R-LIVE`: `t150-menu-live-j`, generation `000001-bce920f311af`, created
2026-12-13 05:53:43.290 UTC, stopped 05:54:38.116 UTC. Same release, source
revisions, toolchain, isolated launch and target `Medley` (`2097153`, screen 0,
`1222×822` at `(0,0)`) as the supplemental generations. No harness or release
revision change: harness last modifying commit
`e3129fabc6495cbd1c9205125709778ef5dd68df`, launch/input/capture harness SHA-256
`6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a`.
The live guest form SHA-256 is
`160f081c633bdaefed81655b535aa837a65613115b1ba82ce82e4a2676c51f97`; the baseline
form, before-state digest, and `alpha.txt` are unchanged. For a discriminating
Size sort, `beta.txt` is `BETA` + LF repeated 600 times (3,000 bytes, SHA-256
`8eea557b971241456ddac6bf2d1f6e45b8bdcd8fe73381e3b5b20fc0b8a702da`). The probe
checks the resident item form and callback before delegating permitted selections;
other actions are not needed to exercise the tracker.

The 64 ordered trace rows and three orientation descriptors are in the normalized
TSV with SHA-256 `05ae16461aa71032ff55aee8650b964fdbaac3ea0988ebeb2a87d4fead3e25aa`.
All 87 input intents had linked `dispatched` outcomes. `actions.jsonl` SHA-256:
`7fc648cdb2a33808e385795c335b69d219a0102082c35cd20c08404e376f3a84`.

| Intent sequences | Scope |
| --- | --- |
| 1–3 | Seed and arm live witness; record initial Sort order |
| 5–15 | `Shift_R`, `Shift_L`, `Insert` each with left in scratch window then right on desktop with drag-out |
| 17–51 | Unmodified right, select Orientation parent then Landscape, read `T`; clear cached parent placement, repeat and dismiss chooser, read `NIL` |
| 53–85 | Sort → Name → Increasing version, then reopen Sort and pick SIZE; read first row after each selection |
| 87–129 | `CL:ERROR`, debugger `^` + Return, `ERROR!`, then direct guest `RESET` in active popup |
| 131–165 | Successful recovery selection, then same synthetic alias against two attached-command lists |
| 167–173 | Restore hooks, write trace, and issue `(IL:LOGOUT)` |

The launcher exited `0` (`launcher_exited`), Xvfb exited `0` during harness teardown,
with no live processes, no escalation, `forced_stop=false`, and
`state_may_be_incomplete=false`. No distinct Maiko exit code was captured. The
base `full.sysout` stayed byte-identical. Logout left a private `lisp.virtualmem`
(11,701,760 bytes, SHA-256
`72ccfb7fcd2056f93ca94fdda6bc26c112f0d9b67fe8fc2543fe563bddde7439`);
no resume or semantic save verification was done (`guest_save_verified=null`).

**Screenshot TODO:** all 12 live frames and their sidecars stay local; no new frame
passes publication review in this specification. The sidecars index the full
input prefixes. Selected local witness identifiers below establish visible states,
not hidden window identity or condition routing on their own. All are `1222×822`;
pixel hashes are row-major RGB8.

| Capture | Last input intent | PNG SHA-256 | Pixel SHA-256 |
| --- | ---: | --- | --- |
| `0001-orientation-open.png` | 21 | `df0d12bc7024847f0875c2c7d43a122b2ac3851c21ba497b1e4493ec4e9a44b5` | `300dedbf48a93376bd3288480e580998eb29dda5ebfe761118422b9287c8ca79` |
| `0002-orientation-cancelled.png` | 45 | `39b994ad3cd503885176913d1ebbdb6dac9d656092020181e60093ab506a1898` | `bce675d6df20b8f0823ea887710b6b24c3bc518eef28fd3b2fff97e650d2d084` |
| `0003-sort-version-leaves.png` | 59 | `3fdcc52e66c5323983f0347afbf479ab4bd72cb6fdd9c4a8bf3677c33a2466d7` | `f9db95e69db0ff71f38822aaaa45e1398d0eadbf8d25327893ae45cc56a123b0` |
| `0005-menu-error-debugger.png` | 97 | `33bdac029e3e07fb7434ce3f78d7a2f51e1fff37225dc8d5b04b4e1b7b2ca336` | `1a2dc8092ca5eecd22932554730299992016c295addd2b81e65a269ef2d8f48e` |
| `0006-menu-error-after.png` | 105 | `54a410c91c3bbba659800df6209eab6a7bd49717f13defbdc99e58aaa51068ec` | `f378fbb6c9626a275c568eef06552f76ac5afb63f42beed6e7c98d29e29decf2` |
| `0010-menu-reset-after.png` | 129 | `236a5bb50edf166b42ad6212ff91cb297dc4c34f84652d04c2edb60e1763923b` | `1eecc07eab02ac80525e0dffe432542d5cca96ae04000c66ca726d707f49abd6` |

## Primary sources

Last verified: 2026-12-13 UTC. Readable Medley pin:
`635f9f8fa16766529d24b1d09987369b2bdfcc57`; Maiko pin:
`9259716e9a797fefcdb59b6418b00f434c48dc40`. The source files and historical manuals
are linked below; the [application dossier](browsing-and-inspection.md) distinguishes
their signatures and historical claims from those of the shipped image.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[window]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L535-L769
[menu]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/MENU
[attached]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/ATTACHEDWINDOW#L239-L285
[maiko]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xwinman.c#L194-L235
[xkeymap]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/XKeymap.h#L155-L195
[menu-reset]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/MENU#L1170-L1180
[proc-reset]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PROC#L1014-L1055
[idler]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/IDLER#L738-L803
[ps]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/POSTSCRIPTSTREAM#L3992-L4002
[fb]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER
[tb]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/TABLEBROWSER#L258-L311
[ins]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/INSPECT
[graph]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/GRAPHER
[irm]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/medley-irm/25-USERIO-PACKAGES.TEDIT
[fb-man]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER.TEDIT
[graph-man]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/GRAPHER.TEDIT
