---
type: Reimplementation Specification
title: Medley apps.sysout desktop activation and input dispatch
description: Release-bounded activation, native input routing, and scratch Rooms and NoteCards conformance oracles for the pinned Linux apps.sysout.
tags: [medley, rooms, notecards, input, reimplementation]
timestamp: 2026-12-13T08:11:00Z
---

# Medley apps.sysout desktop activation and input dispatch

## Status and reconstruction claim

**Feature activation installs desktop controls around already-resident applications.** In the stock `apps.sysout`, Rooms' **Go to Room** command switches rooms; **Make Door** selects a destination and installs a separate window that switches rooms when used. The NoteCards **Create** menu command creates a *closed* NoteFile; the **NC FileBrowser** can select and open that file. A **Text** card subsequently goes through TEdit, while a **Browser** card goes through NoteCards' Graph card and Grapher. The latter is neither the NC FileBrowser nor a separate file format.

The compatibility boundary is the pinned desktop's activation, the enumerated installed menu surfaces, and the witnessed scratch interactions. This does not claim complete keyboard/pointer coverage or compatibility for historical releases, formats, source clients, or untested dynamic application contexts.

## Compatibility profile and levels

This specification targets the cold, unconfigured Linux x86-64 [Medley release `medley-261130-635f9f8f_260319-9259716e`][release], `apps.sysout` with packaged `APPS-INIT.LCOM` and Maiko `ldex`, `LDEKBDTYPE=X`, private login directory, no user init or startup feature switches. Conformance level **A0** is the documented activation state, ordered menu/gesture routing and installable descriptors for this bounded desktop. **A1** adds the exercised local scratch operations: direct Rooms switching and door placement/use, NoteFile create/open, and Text/one-root Browser create, display and cold reopen. A1 also includes the instrumented scratch discriminators below, one three-room door route with independent window placements, one cold read-only nested FileBox route with saved Browser redisplay, and the native NC FileBrowser read-only Open and New Info/Sort paths described below. It does not claim that all reachable handlers, dynamic leaves, faults or chords were replayed. Other releases, whole-application coverage, historical API or binary equivalence, on-disk encoding, general suite/graph persistence, exact pixels, and timing are outside the target.

## Normative language and evidence ledger

**MUST** specifies a requirement of the declared scope. `S` is readable code at Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57`, Maiko `9259716e9a797fefcdb59b6418b00f434c48dc40`, or NoteCards `3596e769bc9f8682f865d2bdec99fbd1cb5438b3` as linked; `A` is an artifact identity, not a source-to-bytecode proof; `L` is live enumerated guest data, not executed actions; `R` is a harness input/result observation; `M` is historical manual corroboration; `O` is an open oracle. For a disputed shipped gesture use the witnessed `R` path; do not upgrade `S` to a general runtime claim. Where this document gives data shapes it describes semantic state, not a host representation requirement.

| Surface | Source and artifact evidence | Running artifact | Historical corroboration |
| --- | --- | --- | --- |
| Greeting | [`LOADUP-APPS`][load], [`Apps.DoInit`, `Apps.CreateButtons`][greet]; packaged greet and base image (`A`) | [Cold profile availability](application-profiles.md), local button/menu dump (`L`) and XTEST (`R`) | None required |
| Rooms | [`ROOMS-CORE`][core], [`ROOMS-INTERACTIVE`][rooms], [`ROOMS-BUTTONS`][buttons], [`ROOMS-D`][rooms-d], [`ROOMS-SUITES`][suites] | Original/Pockets transition, distinct menu paths, named Back Door retargeting and independent placements (`R`); installed descriptors (`L`) | [*Rooms Technical Description*][rooms-manual]; [*ROOMS, Medley Release*][rooms-guide], pp. 4-1–4-3, 5-4 |
| NoteFile and FileBrowser | [`NCINTERFACE`][nc], [`NCDATABASE`][db], [`FILEBROWSER`][fb], [`TABLEBROWSER`][tb] | Create, closed controls, writable and read-only FileBrowser Open, protected controls, TOC placement and recomputed Sort menu (`R`); installed and generated menu probes (`L`) | [*NoteCards User's Guide 2.0*][nc-manual], NoteFiles and Appendix A |
| Text, FileBox and Browser | [`NCCARDS`][cards], [`NCTYPESMECH`][types], [`NCTEXTCARD`][text], [`NCBROWSERCARD`][browser], [`NCGRAPHCARD`][graph], [`NCFILEBOXCARD`][filebox], [`NCLINKS`][links], [`NCPROGINT`][ncprog] | Body insertion, Browser module loading and one root (`R`); title menus (`L`); [one-root reopen](notecards-reopen.md) and [cold three-hop filing traversal](notecards-linked.md#nested-filing-and-read-only-pointer-traversal) (`R/L`) | [*NoteCards User's Guide 2.0*][nc-manual], pp. 37, 92–93, 112 |

The UI runs in Medley's **native Interlisp-D window system**, inside Maiko's [emulated screen][x]. Rooms repositions its own window placements; NoteCards registers native window and menu callbacks; the two card types use native TEdit and Grapher. None uses a CLIM application frame, port, or presentation translator. A NoteCards image-object callback is not a CLIM presentation.

## Desktop architecture and state model

| Owner | State that must remain distinct (`S`; sampled in `L`) |
| --- | --- |
| Startup | Resident definitions, one activation flag per app, separately tagged feature/documentation button windows |
| Native window layer | Ordered menu descriptor lists, cached menu objects, button event/copy/right override properties, hit regions, TTY owner |
| Rooms | Name registry, current room, monitor, previous named room, per-room geometry/occlusion and TTY placements; the same guest window can have multiple placements |
| NoteCards | Session icon and pattern browsers, per-file menu/window identity, noticed filename registry, opened NoteFile and access, typed CardObject and substance/locks, optional active editor window and dirty parts |

One state does not imply another. In particular, reopening the NoteCards icon is not NoteCards initialization, and activation is not NoteFile creation.

## Activation and ownership

`S` [greet][greet], `L/R` profile study and test.

1. During the greeting, load the ordinary init, lay out the standard windows, load HelpSys, and install the CLOS Background Menu row. `CLOS Browse Class` already works on fresh startup; its direct action browses a class and its `all in a package` child selects a package, gets its classes, then browses them. CLOS method dispatch and browser internals are outside A0/A1. Optional `RUN_NOTECARDS=true` then `RUN_ROOMS=true` invoke their respective activators without intermediate button regeneration. This environment branch is source-only (`O`); the target launch omits the variables.
2. Create feature buttons before documentation buttons. In top-to-bottom feature order install **NOTECARDS** → `Apps.InitNotecards`, **ROOMS** → `Apps.ActivateRooms`. **Documentation** has **PRIMER**, **DOCS**, **MANUAL**, **NOTECARDS**, **ROOMS**, each invokes `Apps.ShowDoc` on its own URL rather than enabling anything. Do not test these links by opening a host browser. The greeting disables NoteCards' source hash file access, sets up NoteCards directories (search release location and parent candidates), and installs an around-exit hook for reestablishing directory setup. Failure to locate the NoteCards root warns and returns `NIL`; it does not retroactively undo the preceding greeting operations.
3. Button wrappers recognize `LASTMOUSESTATE (ONLY LEFT)` and then call the ordinary [`EXECUTE-BUTTON`][greet-buttons]; explicit `RIGHTBUTTONFN=NILL` suppresses the normal right window menu on the buttons and headings. `EXECUTE-BUTTON` requires a valid non-executing button, marks/shades it executing, and waits for up inside the rectangle; a sampled exit cancels that button. Only then permit further button events and evaluate the stored action list. Reset restores its running/shade state on exit. No app-owned keyboard shortcuts, prefix leaves, numeric arguments, key repeat actions, or mnemonic accelerators are installed by these wrappers. The heading is a label, not a feature action. Unobserved combinations remain source-derived.
4. After a successful activator sets its flag, rebuild only the feature strip: close both old headings and delete tagged feature windows, then compact the *remaining* buttons in their original order. If both flags are true, remove the strip including its headings. The same-named documentation buttons are separate windows and remain. On the stock harness layout, after NoteCards activation **ROOMS moves up to the former NOTECARDS slot**. Rebuilding is ordered mutation, not a transaction.
5. Rooms checks for the `Rooms` menu entry and calls `ROOMS:RESET` only if missing. It then prepends the user suites directory candidate, sets the flag, prints availability, and refreshes unless suppressed. Do not use that flag alone as a reset/reentrancy guard. NoteCards activation does not early-return based on its flag: it resolves optional seed source (`NOTEFILESSRC`, then `NC_INSTALLDIR/notefiles`, then first existing release candidate), and destination (`NOTEFILESDIR`, then `MEDLEY_USERDIR/notefiles`, then `LOGINDIR` fallback). Copy example files only if destination directory is absent and source directory exists. In the oracle precreate an empty `notefiles` to skip this branch. Bring up or reposition/flash the existing icon beside the Prompt Window, request an NC FileBrowser for destination `*.notefile`, append Background Menu `NoteCards` if absent and invalidate that cache, then set the flag and refresh. The Background Menu action invokes *only* `NC.BringUpNoteCardsIcon`. Errors or nonlocal exits can occur after copying or creating windows but before flags or buttons change; the source adds no encompassing rollback. No claim about which individual errors continue versus escape lower-level routines. In the Rooms-first witness, the second activation removed the feature strip without replacing its five documentation button windows, and the background rows were Rooms then NoteCards. Repeating both activators reused the current room and NoteCards icon but grew the icon's FileBrowser registry from one window to two (`R/L`); do not treat the active flag, the same icon, or the no-duplicate background row as evidence that the browser request is idempotent. Separately, intercepting only the six release-root NoteCards file lookups forced the native directory setup helper to return `NIL`. This was a simulated unavailable-root call in an already-activated session, not an altered release, a cold startup failure, or an environment switch replay.

## Complete input and gesture binding trees for the declared surfaces

**How to read this inventory.** An arrow below lists a child branch in order; a row with children also has its own primary action unless marked a separator. Dynamic menus are generators, not universal constant lists. The [native window/menu specification](window-menu-reimplementation-specification.md#input-and-menu-inventories) is normative for inherited menu selection (hold/track, child entry, help while tracking, cancel/outside, no-action spacer), title/body/window dispatch and the underlying FileBrowser and Grapher controls, subject to the overrides below. Its own startup inventory uses `full.sysout`; it is not substituted wholesale for the apps snapshot. [Exec input](exec-input-reimplementation-specification.md) defines inherited console/TTY routing and [editor input](editor-input-reimplementation-specification.md) defines scratch TEdit lookup; use the app Text readtable check below, not just the fact that the packages were loaded. Prompt keys belong to the actual prompt stream and readtable; a key not claimed by the foreground app follows its named substrate, not an invented Rooms or NoteCards shortcut. Neither Rooms nor the NoteCards integration tables below install a separate application-wide character prefix or numeric repeat dispatcher (`S`, selected installer and window definitions); held mouse state is a gesture, not key repeat.

### Rooms menu, window overrides, and button gestures

`S` [Rooms interactive][rooms] and [suites][suites], `L` tree snapshot after reset. After activate, Rooms installs/replaces its background, generic **Move**, and generic **Close** descriptors; it applies the latter two to both ordinary and icon window lists. Change by label equality (preserve an existing row's position, append if missing), then set each cached menu to `NIL`. NoteCards and Rooms append to the existing list, so relative ordering depends on activation order, not alphabetic sort. Resolve generic right-click command overrides before applying these generic menu adaptations (e.g. Browser body has its own right handler).

```text
Background right hold
  Rooms [primary: Overview]
    Go to Room → room picker (existing or <new room>), normally switch
    Make Room → name prompt, make but do not implicitly switch
    Edit Room → room picker → edit
      Edit This Room → edit current room
      Edit Placements → room picker → placement editor
      Exclude Room → source room → included-room picker
        From This Room → included-room picker on current room
      Include Room → receiving room → room to include
        In This Room → include in current room
    Delete Room → eligible rooms not in a suite → confirmation
    [blank spacer]
    Retrieve Windows → show windows not accounted for by a room
    Suites [primary: opens a separate menu with the same choices]
      Save Suite → save
        Update Suite → update its DEFSUITE form
      Restore Suite → restore
      Show Suite → list rooms
      Augment Suite → add a room
      Delete Suite → delete suite (optionally rooms)
        Delete Room From Suite → remove a room
    Make Door → room picker → button type → placement
      Make Back Door → install back door
Ordinary/icon window right hold (if generic menu reaches these rows)
  Move [primary: MOVEW]
    Move to another room → room picker → move placement
      Move to pockets → move to Pockets
    Copy to another room → room picker → copy placement
      Copy to this room → copy into current room
    Where is? → report the source room of the placement
  Close → contextual placement close
```

`S` [Rooms buttons][buttons], [Rooms device layer][rooms-d]. Guest modifier columns refer to guest down state, not X keysyms. For a door's native button handler, the plain left path raises and tracks a pressed button; release while in its region runs its action, leaving that region cancels that candidate (the handler can track another button while still held). Delayed help displays the button's help string, and deselection is unwind-protected. On **middle**, check in this order: protected → request tracking; Edit (Ctrl without Shift/Meta) → edit; Copy (physical guest Copy, or Shift without Ctrl/Meta) → copy selected button; Move (guest Move, or Ctrl+Shift without Meta) → move window; Delete (guest Delete, or Ctrl+Meta without Shift) → Rooms close or ordinary close fallback; Help (guest Help or DBK-Help) → print help; otherwise request tracking. The left, protected-middle and otherwise-unmodified middle calls pass arguments in the opposite order to the tracking helper's formal parameters in readable source. Its loop can recover by resampling the window and button property while left or middle remains down. In the ordinary scratch door (`R/L`), held plain middle and held plain left each ran its action on release. Holding `Shift_L` across left made the live Rooms Copy predicate true without changing the action. The three sampled `(middle, copy, edit)` tuples were `(true, false, false)`, `(false, false, false)`, and `(false, true, false)` respectively. This is not a mapping of the guest's physical Xerox Copy key or a test of the middle Copy branch. Window-level right input remains inherited where not replaced.

`WITH-BUTTON` choices sample Copy at dispatch: absent Copy, evaluate the action; with Copy, request a default-type button for the action (not immediate invocation). The readable Copy branch passes three arguments to a helper with two parameters; reliable button installation on this branch is not established. `Go to Room` has this wrapper twice: first around the picker invocation in the background tree, then around the action for its chosen name. Programmatic `GO-TO-ROOM` has neither interactive wrapper. Interactive named switching also samples Move then Copy to select baggage from the departing room after it updates placements. Holding such a gesture can capture further windows while modifiers stay down; Move deletes their source placement, Copy copies it, with deduplication by window. No runtime claim for these branches (`O-ROOM-CHORDS`).

### NoteCards session icon and per-NoteFile control

`S` [NCINTERFACE][nc], `L` registry, open/closed menus, `R` primary Create. The default new-style masked session icon has three hit regions **Card**, **NoteFile**, **Other**. On a down event reaching its `BUTTONEVENTFN`, raise, permit nested button events, test each strip's local hit region, shade it, and show its cached popup or generate it from the current family item variable and cache it. Redisplay after popup return. Up by itself or a miss of all three strips does not run a family action. No per-strip modifier or key test appears in the handler; defer right/copy visibility to native window dispatch, do not equate "a down event reaching the callback" with every host chord.

```text
Card Ops
  Close → Close NoteCards, Close Structure
  Delete → Delete NoteCards, DeleteStructure
  Copy → Copy Cards, Copy Structure
  Move → Move Cards, Move Structure
NoteFile Ops
  Open (read/write) → Open Read/Write, Open Read-only
  Compact (to new file) → Compact To New File, Compact In Place
  Inspect&Repair → From Links, From Contents
  Copy
  Rename
  Delete
  Create (closed) → Create without Open, Create and Open
  [separator]
  Checkpoint → Checkpoint Notefile, Checkpoint All
  Close → Close Notefile, Close w/o confirm, Close All, Close All w/o confirm
  Abort → Abort Notefile, Abort All
  [separator]
  NC FileBrowser → pattern picker
Other Ops
  Edit Parameters
  NF Indicators On → Indicators On, Indicators Off
  TEdit Killer On → TEdit Killer On, TEdit Killer Off, New Process Limit, New Wait Time
  Load Patches
```

`S/L`: preserve the shipped `NoteFile Ops → Inspect&Repair → From Links` descriptor, which passes `NC.DoNoteFileOp` as the operation token rather than the main row's `Inspect&Repair NoteFile` token. This does not establish an executed repair or equivalence. The NoteFile picker uses the noticed-filename registry (not the FileBrowser's selected rows), operation-specific eligibility/grey state, and possibly an **Other NoteFile** filename prompt. A cancel/empty selection does not open a filename. Do not erase this distinction by routing every Open through the file list. Action body compatibility for compaction, repair, close-all/abort-all, destructive commands and patch loading is out of scope.

The separate *per-NoteFile* control owns the file association and two hit regions; it is not the session's NoteFile strip. Down raises the control. A closed file rejects either item with a message; an operation in progress can reject the request before dispatch. In the open idle read-only case, **New Cards** reports refusal on down without waiting for a release inside the item. This is an input-result requirement, not a pixel-shading requirement. In the writable state, left down/up inside **New Cards** makes the default type; a non-left down reaching that branch asks for type. Left down/up inside **Special Cards** edits the TOC, propagating the file's read-only flag; other accepted button input picks a top-level card. Both left paths wait for release and recheck containment. Outside those two regions on events reaching the handler, middle opens the per-file utility list; otherwise choose the cached opened/closed operation menu, unless `BusyOperation` blocks it. The status menu order and static children are `Open → Read/Write, Read-only; Checkpoint; Close → Close Notefile, Close w/o confirm; Abort; Compact → To New File, In Place; Inspect&Repair → From Links, From Contents; Copy; Rename; Delete`. The raw descriptor list has `NIL` action cells: the builders filter rows by eligibility (**open:** Checkpoint, Close, Abort including their applicable children; **closed:** the remaining operations) and the selection callback dispatches for the current file. Do not confuse this filtering with shading the `New Cards`/`Special Cards` hit regions. The fixture utility popup contained `Full File Name`, `File Capacity`, and the one appended `Scratch utility` entry installed through the per-file property (`R/L`). The noticed-file popup contained two name-valued descriptors with distinct capitalization of the same synthetic file, followed by `-- Other NoteFile --`; this proves that the presented registry can retain both variants, not that there were two files or that both rows were enabled. In the fresh synthetic fixture, the native title-left popup used `Open → Open Read/Write, Open Read-only; Compact → Compact To New File, Compact In Place; Inspect&Repair → From Links, From Contents; Copy; Rename; Delete` when closed, and `Checkpoint; Close → Close Notefile, Close w/o confirm; Abort` when open (`R/L`). Middle on **New Cards** yielded `Text, FileBox, Sketch, Graph, [separator], Browser, Search, LinkIndex, Document`; middle on **Special Cards** yielded `Table of Contents, Orphans, To Be Filed`. Cancel outside the generated popup leaves the fixture open with five standard cards. Left release outside **New Cards** independently leaves the same count. These lists are fixture-dependent, not global defaults for other installed types or files.

### NC FileBrowser: same substrate, different installed command menu

`S` [NCINTERFACE][nc] `NC.FileBrowserMenu`, `NC.FlashFileBrowserWin`, `NC.FileBrowserOpen`, and [FILEBROWSER][fb]/[TABLEBROWSER][tb]; `L/R` attached `FB Commands` and selected-file opening. Supplied pattern/region from activation bypasses the picker. Otherwise build a menu from remembered and built-in patterns plus `--- New Pattern ---`; cancellation means no creation. Match an existing browser by pattern; if iconified and open, expand, then if open flash and reuse. Closed browser is not revived by this path. New local browser shows size, write date and author and is recorded in the session icon's `FileBrowserWins`. The table itself uses `TB.BUTTONEVENTFN` for ordinary/right and `TB.COPYBUTTONEVENTFN` for copy. The attached command panel uses `MENUBUTTONFN` and `FB.MENU.WHENSELECTEDFN`, not a NoteCards session-icon dispatcher. The empty table remains a live, operable browser.

```text
FB Commands (NC pattern)
  Open → Open Read/Write, Read-only Open
  Checkpoint
  Close
  Abort
  Compact → Compact To New File, Compact In Place
  Inspect&Repair → From Links, From Contents
  Copy
  Rename
  Delete → Delete Selected Files, Delete Old Versions
  Undelete → Undelete ALL Files
  Recompute → Same Pattern, New Pattern, New Info
  Sort → generated Name (Decreasing version, Increasing version),
         Size (Decreasing, Increasing), Written (Newer first, Older first), Author
  Expunge
  Browse
  Thin
```

The live pattern/column order above is not a hard-coded global Sort sequence. **New Info** opens attached **Info Options**; it changes pending choices, not the current Sort tree. **Recompute** applies those choices to the displayed table and invalidates the cached Sort menu. The next Sort projects `Name` followed by displayed attributes in their display order; size attributes have `Decreasing`/`Increasing` children and date attributes have `Newer first`/`Older first`, with the alternate (increasing/older-first) action carrying the second `T` argument (`S`: [`FB.NEWINFOCOMMAND`][fb-newinfo], [`FB.UPDATEBROWSERITEMS`][fb-update], [`FB.GET.SORT.MENU`][fb-sort]). In the native pane (`R/L`), adding Created and removing Author left the cached menu and exact tree unchanged until Recompute; the regenerated menu replaced Author with Creation Date before Written Date and exposed both date-direction children. The test cancelled the Sort popup; ordering of file rows after selecting a child is not tested. Recompute updates the listing, not the NoteFile object; creating a file via the icon does not refresh an already-open browser. The main **Open** and its writable child invoke `NC.FileBrowserOpen`; the read-only child uses `INPUT`. Iterate the current `FB.SELECTEDFILES` in its returned order. Canonicalize each filename (uppercase atom), supply the browser's prompt only if the object is not already known, and pass the current TOC-open policy. No selected rows means no file opens; the witness displayed `No files are selected`. For Close/Checkpoint/Abort handlers, look up a NoteFile per selected row and report a missing open object; do not do the operation against an arbitrary pathname. Operations are per-file effects, not one atomic transaction across rows. Source-only remote browser creation is excluded.

**Native cold read-only Open (`R/L`).** In the [read-only submenu oracle](../../tests/test_medley_cards_menu.py), the author used Exec to create and close a synthetic NoteFile. Only that finished file was copied into a separate, fresh reader. Source routes are [`NC.FileBrowserOpen`][nc-fb-open] and [`NC.NoteFileIconButtonEventFn`][nc-file-input]. Select its single row, hold on **Open**, enter the child cascade, settle on **Read-only Open** and release there. The control requests placement and displays `RO:`; the ordinary TOC placement follows. Guest state confirms the NoteFile and TOC editor are read-only. Left down on **New Cards** shows the refusal and does not add a card or open another editor; middle on **Special Cards** offers `Table of Contents`, `Orphans`, `To Be Filed`. Settling on **Orphans** and releasing opens its placement; after placement and explicit **Revert** in the native `Card has been edited` menu, the new window is associated with the actual Orphans card and both NoteCards and TEdit report it read-only. The TOC and card count remain unchanged. After the author closed the file, the reader workflow left both the closed original and the private copy byte-identical to the copied bytes, and the reader acquired no additional NoteFile version. This outcome does not establish why the Orphans dialog appears or what the alternative **Save Changes** branch would do.

### Text and Browser card dispatch

`S` [cards][cards], [text][text], [browser][browser], [graph][graph]; installed title menus and properties (`L`), Text insertion and Browser one-node display (`R`). Text uses `\TEDIT.BUTTONEVENTFN` for ordinary/right events and TEdit's entry callback. It delegates its body/readtable/caret and text selection to native TEdit; an embedded NoteCards link image can install its own handler and is outside the scratch-body case. Title-left uses the NoteCards menu; middle sets the active `TEDIT.MENU` to its title-middle descriptor and calls the TEdit menu function under a protected card operation. Browser installs a body/title route around Grapher's handler and a distinct `NC.BrowserRightButtonFn`; right inside the clipping region requests Graph Edit, outside delegates to native window commands. Browser's Graph node callbacks dispatch link-image-object operations for eligible left/middle events, suppressing that path if guest left/right Shift, Ctrl, Copy, Delete or Move is down. Copy dispatch in both card windows is wrapped by `NC.CopyButtonEventFn`. Outside the clipping region, wait for up, another window, or entry to the body; insert a card image object when the gesture ends outside and the active TTY window is selecting cards. In its body branch, set `ShiftSelectingCards` on the TTY window, invoke the prior copy handler unless it is the wrapper itself (then use the regular button handler if present), and clear that selection flag on normal return. An outside release without an active card selection is not an unconditional card insertion. Chord reachability and image-object context precedence beyond the stated callback predicates remain open. No Browser-specific character prefix tree is installed by these window constructors.

```text
Text/Browser title left, ordered common slots:
  Edit Property List
  Show Links
  Show Info → Indicate NoteFile
  Designate FileBoxes → Unfile from FileBoxes
  Assign Title
  Title/FileBoxes (assign title, then add parents)
  [Text] Insert Link → Insert Link, Insert Links, Add Global Link, Add Global Links
  [Browser instead] Add Global Link → Add Global Link, Add Global Links
  Close and Save → Close and Save, Close w/o Saving, Save w/o Closing, Delete Card
Text title middle:
  Put → Put Formatted Document, Plain-Text
  Get → Get Formatted Document, Unformatted Get
  Include
  Find
  Substitute
  Buttons
  Split Window
  Unsplit Window
  Quit [NC.QuitCard, not generic TEdit quit]
  Expanded Menu → Expanded Menu, Character Looks, Paragraph Formatting, Page Layout
  [separator]
  Restart Editor [NC.ResetTEdit]
Browser title middle:
  Recompute Browser
  Relayout Graph
  Reconnect Nodes
  Unconnect Nodes
  Expand Browser Node
  Graph Edit Menu
  Change Browser Specs
  Change Browser Roots
  Browser Overview Win
  Change Overview Specs
```

`R/L`: Right in the writable one-root Browser body requests **Editor Menu**, with the following projected tree when no fixed menu is attached. Right on its title in the separate Rooms-active control run instead requested the native window menu, including Rooms' Move cascade. The probes cancel both popups; they do not run graph mutation commands. In Text, real keyboard input inserted `Desktop probe text.`. After applying the native TEdit read-only transition, another body click and a single character produced exactly one native read-only notice on that same text object without altering the exact stream contents (`R/L`, [TEdit prompt path][tedit-window]). This does not establish read-only NoteFile operation semantics or a transition back to writable Text.

```text
Editor Menu
  Create Card
  Insert Card
  Delete Card
  [separator]
  Create Link → Create Local Link, Create Global Link
  Delete Link
  [separator]
  Move Node → Move Single Node, Move Node & SubTree, Move Region
  Remove Node
  Connect Nodes
  Disconnect Nodes
  [separator]
  Add Label
  Change Label
  Smaller Label
  Larger Label
  Toggle Shade
  [separator]
  FIX MENU
```

`S`: Browser's Graph Edit menus are generated by `NC.SetUpGraphEditMenus` and selected by graph-window property/attached-menu state and card read-only state; read-only can remove a fixed controls pane and clear the right hook. This document specifies the route to those menus, not a complete contract for embedded node/link editing, Graph Edit's fixed menu, the Browser links legend/overview, Text's expanded formatting palettes, or link-image context menus. Those contexts are explicitly not in A0/A1, not "unbound." Resulting Help text can come from item help or the inherited editor Help, not an app-specific universal Help key.

## Lifecycle, ordering, and failure

### Rooms

`S` [core][core], [rooms][rooms]. A room relates a name, background, ordered window *placements*, included room names, and saved TTY process. Placement refers to a window and its display state; an included placement is not a clone of that window. RESET clears room registry/current state, makes **Pockets** with Prompt Window, then **Original**, creates its Rooms monitor, enters Original to capture/place currently visible windows, installs its around-exit hook and evaluates reset forms (menu insertion among them), then checks lost windows. This is definition-specific initialization; do not reset rooms every time the menu opens. The inclusion walker starts with the room itself, then visits named includes breadth-first left-to-right without revisiting identities, then implicitly visits Pockets if not visited; it stops on a non-list inclusions value. Name lookup and direct vs inherited placement lookup are distinct.

On plain **Go to Room**, show current registered room choices sorted by name (`STRING-LESSP` on displayed name) and optional `<new room>` last (new name prompt ends on CR; empty cancels, duplicate notifies). Select a target name, then perform its named action, not a door wizard. Missing/stale names notify and do not enter another room. **Make Door** uses its own picker (`Select Room`), then `Select Button Type`, then box placement. Type choices are sampled from the live type registry, sorted by name: Ark, Door, Porthole, Round-Ark, Shadowed, Stretchy-Ark, Stretchy-Round-Ark, Transparent. Cancel before selecting a room/type prevents installation, but a `<new room>` already created remains a prior side effect. A fixed door names its destination (lookup at click time); a Back Door is inverted, and its text and action read the previous-named-room slot. On named-to-different-named entry, the back-door entry hook replaces that slot with the room being left, before the current-room assignment. The next redraw materializes the new door label. Thus a Back Door used to visit an earlier room can make that room's Back Door point forward again: no walkable history stack is maintained by the witnessed named-room route. Installation does not enter the destination. Same-room refresh and unnamed-room behavior are not part of this runtime witness.

A request type-checks its room and creates a **Go To Room** process so the mouse handler can relinquish TTY. The interactive named wrapper updates placements before spawning and sets `NO-UPDATE`; the ordinary programmatic request leaves that update to the worker unless explicitly suppressed. In the process obtain the Rooms monitor, or report busy. Under its successful path, set wait cursor/hide caret, call outgoing global and included-room hooks, update the outgoing placements unless suppressed, save outgoing TTY ownership, hide windows, paint target backdrop and call entry hooks. The protected cleanup of the paint-and-hooks block sets the current room even if that block exits abnormally; then, on normal continuation, place target windows bottom-first and baggage afterward. For repeated windows the inclusion walk's first placement wins; skip a window if neither it nor its icon is open. Restore the receiving room's TTY process if valid, else the mouse process; outer cleanup restores the caret. Placement and painting are **not transactional** with the current-room variable, and an outgoing hook failure earlier need not reach that assignment. Restore cursor/caret and release monitor through cleanup; no rollback of prior hook effects or hidden windows is implied. Preserve existing window identity on switching. Close adaptation can close an attached local window without involving its main when its pass-to-main policy does not include close; otherwise the room placement context may ask whether to remove every placement or just this one. The latter hides rather than destroys and can expose an inherited placement. Close confirmation, lost-window handling and suite persistence are not A1 oracles.

**Instrumented switch order (`R/L`).** Holding the actual Rooms monitor in the Exec while requesting a switch in the normal spawned worker did not change rooms or call the witness hooks. In subsequent controlled calls to the same worker body, an outgoing-hook nonlocal exit left Original current and the sentinel visible; an incoming-hook nonlocal exit left the target current but the sentinel hidden. The incoming hook still saw Original current, the sentinel already hidden, and its outgoing placement now captured. A no-update return preserved that placement and restored the same sentinel window and original TTY process. Recovery used the same monitor, not another Rooms reset. The witness aborts from synthetic hooks; it does not generalize to arbitrary debugger activity, different scheduling, or concurrent release of multiple requests.

**Different chooser, different command (`R`).** Holding right at `(720,320)` on the scratch room background, moving horizontally through the Rooms chevron, then settling *while held* on **Go to Room** before same-position release produced a `Go to room` chooser. Selecting Original restored the Exec immediately. A later explicit **Make Door** produced `Select Room`, then `Select Button Type`, then the door placement; clicking the installed door restored the same Original Exec. Reopening the cascade can anchor on its last selection, so the same physical coordinates are not stable across invocations. The earlier [profile study's ordered capture](application-profiles.md#rooms-from-loaded-code-to-a-live-workspace) shows **Make Door** highlighted immediately before a move-and-release; its following `Select Room` and button type are consistent with dispatching that leaf. Its release position alone does not establish that Go to Room was accepted. The separate highlighted-and-settled observations resolve the compatibility branch without assuming exact XTEST timing.

**Named doors and independent placements (`S/R/L`).** Copying a placement MUST retain the native window identity while giving the destination a separate placement record. After a move, update the departing placement's stored region and restore the receiving placement's saved region. Absence from the destination's effective placement list hides the window in this fixture; absence is not a close. In [the private three-room oracle](../../tests/test_medley_rooms_routes.py), an Exec fixture used the native door constructors, copied a shared sentinel from Original into Amber with `INTERACTIVE-COPY-PLACEMENT`, and set up one local sentinel per room plus a common Exec. The six switches after setup were actual left-button input through native callbacks: Original → Amber → Blue → Amber → Blue → Amber → Original. Between the first two switches, the fixture moved the shared window programmatically in Amber; it did not simulate a window drag. Amber's same Back Door changed from `Original` to `Blue` and returned to Blue on the next click. Amber's different, fixed `Original` door returned home. Blue never had the shared window. Amber restored `(635 265 130 60)` on repeat visits; Original restored `(625 135 130 60)` (guest left, bottom, width, height). Per-checkpoint guest evidence checked on-screen membership, the same window objects in placements, the live region and materialized labels. See the [Rooms workflow evidence and reviewed label excerpts](rooms-workflow.md#what-the-guest-demonstrated); pixels alone do not show placement identity, and menu-driven Back Door installation was not exercised.

### NoteFile, creation, edit/reopen, and failure

`S` [NCINTERFACE][nc], [NCDATABASE][db], [NCCARDS][cards], [NCTYPESMECH][types]. The NoteFile owns storage/open/access state and its card registry. A control window may persist in closed state; a displayed card window is not itself the NoteFile. Main Create requests database creation *without* leaving it open, initial checkpoint, then a closed-file control; `Create and Open` chooses a different branch. The observed primary shorthand included filename prompt, initial checkpoint activity, placement, and greyed controls. Clicking FileBrowser Open on the selected row produced writable controls and a separate Table of Contents placement prompt. No examples or preexisting user notes are needed. An interrupted placement is not proof of rollback (the completed file write may precede it).

`NC.MakeNoteCard` needs an open NoteFile object, not a filename. A filename string produced `ARG NOT NoteFile` in the [profile study](application-profiles.md#notecards-activation-does-not-create-a-note); read-only refuses new cards. Select supplied or requested type, acquire/activate card, set new status and type, call the type's `MakeFn`. Caught make failure or `NIL` return marks the allocated card deleted and deactivates it (not a guarantee of no transient object or display effects). On success, normalize a missing title (string supplied, printable atom/number, or `Untitled`), and if the result is a window install quit-first, card association and copy hook. Then set title dirty, reassert most-derived type after nested dispatch, set links/property/substance dirty flags and optionally attach the NoteFile indicator. The result may be a window or a type-specific non-window result; do not use `NoDisplay` as a claim that all types have one return representation.

`NC.EditNoteCard` attempts edit permissions under a protected operation, returns through the card-busy handler if refused, and otherwise fetches substance from active state or loads it first, then invokes type `EditFn` inside a caught call. Only a window-valued result gets the quit-first hook, missing card association, copy hook and optional NoteFile band. After a successful result remove bad-link references recorded during editor work, clear that list, and apply requested read-only editor mode. If the edit callback fails or returns no window, release write permissions for `SUBSTANCE`, `TOLINKS`, `GLOBALTOLINKS`, `PROPLIST` and do not return a window. This explicit release follows the caught `EditFn` failure; do not assume it handles arbitrary errors before that call or in later callbacks. No whole-operation rollback across editing and database effects is established. In a disposable local Text subtype (`R/L`), a synthetic `ERROR!` in Make returned `NIL` and left the failed object deleted and inactive. After a successful second Make, checkpoint and quit, the failing Edit obtained permissions in `SUBSTANCE`, `TOLINKS`, `GLOBALTOLINKS`, `PROPLIST` order, entered the callback on the saved object, and called the original release callback for those same parts in the same order. Edit returned `NIL` with card status `ACTIVE` but no window. A second Edit then returned a window associated with that same card. This is a caught local callback fault after permission acquisition, not a guarantee for arbitrary errors or failures in a remote device.

Type resolution supports inherited fields and lazy loading; a Browser stub must not be mistaken for a missing/unsupported type simply because `NCBROWSERCARD` is not loaded at start. **Text** installs TEdit stream/editor operations and text-specific menus. **Browser** loads its Browser and Graph modules on demand, inherits Graph semantics, and installs Browser-specific `MakeFn`/`EditFn` and substance I/O. A programmatic one-root Browser uses a root *card object*, depth `1`, and default link/layout options. On reopen, Browser restores serialized Browser-specific metadata and graph substance, rebuilds browser associations and link metadata, and calls the Graph editor before adding Browser-specific window controls. `NC.CheckpointNoteFile` normally attempts save of dirty open cards then device checkpoint; separate close finalizes that session's file, not a sysout save. The [fresh-process reopen witness](notecards-reopen.md) shows read-only exact-text recovery (including a surprising `Card has been edited` prompt resolved with **Revert**) and then one-root Browser redisplay with no recompute and no reader file changes. It does not erase the older documented failure or predict compatibility outside this case. The one-root result is not the upper bound on witnessed graph size: the nested fixture below preserved one six-node graph and the [separate linked study](notecards-linked.md) witnessed writable reopen with recomputation. Alternate graph formats, general topology, writable nested reopen and malformed or torn checkpoint handling remain open.

### FileBox links and cold read-only traversal

`S`: FileBox uses the native TEdit Text-card substrate plus FileBox-specific controls ([`NCFILEBOXCARD`][filebox]). A filing relation is a directed link from a FileBox to its child. The filing helper chooses `SubBox` for a FileBox child and `FiledCard` otherwise after its cycle check ([`NCLINKS`][links]); immediate parent and child queries filter for those two labels ([`NCPROGINT`][ncprog]). A different outgoing link can be followed by a Browser whose filter includes it without becoming a filing child. On a native inline icon exposed in a FileBox, left input first passes through the TEdit focus and image-object dispatch. When dispatched to the link, select the supported destination-type override if supplied; the default `NC.TraverseLink` validates the destination and passes its NoteFile's current read-only status when opening the destination editor. This is one body-left route, not an inventory of all image-object bindings.

`R/L`: The [two-boot nested oracle](../../tests/test_medley_notecards_nested.py) created Root, Middle and Inner FileBoxes, filed a Text leaf, typed its body, and constructed a Browser via the ordinary Exec before checkpoint and close. It copied only the finished synthetic NoteFile into a fresh session, opened the file read-only via a guest operation (not via the submenu), and opened the saved Browser with no Recompute. The saved graph had six nodes and five edges, including the non-filing `MuseumLink` from Leaf to Related. With the stock saved-position preference enabled, the probe opened only Root, then used a blank-area focus click followed by a left click on the actual link icon for each hop: Root → Middle (`SubBox`) → Inner (`SubBox`) → Leaf (`FiledCard`). Each hop MUST expose exactly the expected additional editor in this fixture, with matching card identity and both the NoteCards and TEdit read-only predicates true. The unclicked Direct and Related editors stayed closed. The final probe confirmed the immediate relations, the four reconstructed filing icon objects, exact Leaf body, and unchanged author/reader NoteFile bytes.

Do not present the read-only dirty-card dialog as a write: the reader showed `Card has been edited` with `Save Changes` and `Revert` even though it had made no reader edits. For this fixture an outside click dismissed it and a second click focused Exec; the executed dialog branch was not instrumented. The resulting editors were read-only and the NoteFile bytes did not change. `O-FILEBOX-BINDINGS` covers the menu-created filing workflow, modifier/image-object precedence, inverse and non-filing traversal, and mutation/prompt branches; do not infer these from the three hops or from marker position.

## Conformance tests and known unknowns

Use [the opt-in release oracle](../../tests/test_medley_apps_desktop.py) with `RUN_MEDLEY_APPS_DESKTOP=1 python3 -m unittest discover -s tests -p test_medley_apps_desktop.py`. It launches through the [private harness](runtime.md), verifies base/greet identities, and precreates generation-local empty `notefiles`. It reads menu records without evaluating their descriptors, and exercises selected gestures against native workflows on synthetic data. The popup observer temporarily delegates from the guest `MENU` entry to the original implementation, retaining menu records for projection after cancellation. Menu paths are ordered positional tuples, including parents with both primary and child actions. Compare the complete *projected* trees for hashed registries and panes; a change to an included action label, route, or child position must not pass. The added utility and noticed-name cases instead assert ordered labels and, for the two filename variants, the quoted names. Opaque function objects are not verified bodies. Use [the editor lookup suite](editor-input-reimplementation-specification.md#tedit-dispatch-and-lookup-inventory) for scratch TEdit baseline evidence. The apps probe compared all 65,536 materialized Text-card charcode lookups to the same image's `TEDIT.READTABLE`; it reported zero deltas. This tests default inheritance, not a comparison of every `apps.sysout` function to the different image's `full.sysout` functions or a replay against the live text stream. Do not substitute visual case labels or arbitrary key samples for lookup equality. Goal for the remaining dynamic input scope is recursive traversal and inert replay of effective handlers in an isolated clone, then safe live controls for disputed routes.

| Case | Expected discriminator | Evidence / outstanding obligation |
| --- | --- | --- |
| `ACT-1` | Cold CLOS, NoteCards-first compaction, Rooms-first completion, repeated activations and failed directory lookup | `L/R`: flags, projected menus, documentation identity, room and icon identity, registry growth, simulated setup miss. `O-ACT-ENV`: boot each `RUN_*` combination only if a separately approved harness profile can supply the startup variables; compare flags, feature windows and ordered menu rows. |
| `ROOM-1` | Plain Go to Room switches immediately; Make Door only installs; release outside does not switch; click switches. Busy monitoring, exit vs. entry fault and clean retry differ. | `R/L`: screenshots, exact departure trace, and in-guest monitor, hook, placement and TTY checks. Fault hooks execute beneath the native worker body from Exec, not a live mouse worker. |
| `ROOM-2` | Ordinary held middle, left and Shift+left reach the callback and each run the scratch action | `R/L` exact predicate and action traces. `O-ROOM-CHORDS`: test protected middle, modifier priorities, Help, Copy-wrapper arity, same-room refresh, unnamed-room Back Door behavior, and menu-driven Back Door creation/cancellation. The bounded harness does not supply multi-key mouse chords. |
| `ROOM-3` | A Back Door points to the last named room rather than traversing a history stack; a shared window restores its per-room region and does not appear in Blue | `R/L`: [Rooms route oracle](../../tests/test_medley_rooms_routes.py), six actual pointer-routed switches. Neither general inclusion precedence nor menu-driven copy/drag is tested. |
| `NC-1` | Main Create leaves a closed file/control; Recompute, select then Open yields one opened NoteFile and the TOC placement path; no selection opens nothing | `L/R`; `NC-2` projects native status, type, special-card, pattern, noticed-name and extended utility menus and compares state after release outside and cancellation. `NC-3` below exercises the former `O-NC-DYNAMIC-RO` discriminator. |
| `NC-3` | FileBrowser's native read-only submenu opens a protected NoteFile; New Cards refuses while middle Special Cards opens protected Orphans; changing pending columns does not rebuild Sort until Recompute | `R/L`: [native menu oracle](../../tests/test_medley_cards_menu.py), exact native Sort tree and action tokens, replaced cache, unchanged card count and byte-identical NoteFile. `O-NC-RO-RESIDUAL`: exercise other read-only entry points, left Special Cards and all special children, writable→read-only reopening and rejection/failure variants; select Sort direction on distinct rows and compare resulting row order if extending the target. |
| `CARD-1` | Native Text editing, read-only character rejection, and Browser graph routing | `L/R`: exact initial and protected Text contents, distinct title descriptors, the complete projected body-right **Editor Menu**, and native title-right fallback. `O-CARD-POINTER`: replay title selections, modifier/embedded-link precedence, fixed Graph Edit, and formatter/overview submodes only if expanding the declared profile. |
| `CARD-2` | A fresh process opens a copied checkpointed NoteFile, reads exact Text and displays Browser root with no recompute | `R` [reopen procedure](notecards-reopen.md). |
| `CARD-3` | Local Make fault deletes/deactivates; Edit fault retains card but no editor, calls four release hooks in order, and allows same-card retry | `R/L`: synthetic Text subtype with instrumented permission functions calling through to the original local device. Faults outside the callback, dirty/saving rollback, and other devices are outside this witness. |
| `CARD-4` | Cold native filing traversal opens exactly the three intended child editors in order and protects each; persisted Browser graph reopens without recompute | `R/L`: [nested oracle](../../tests/test_medley_notecards_nested.py). `O-FILEBOX-BINDINGS`: exercise native `Put Cards Here` selection, inverse, non-filing and cross-file link routing, and left/middle/right with modifier and TEdit focus controls; capture modal branch and object identity on abort. |

The `O-*` entries above are named `TODO-RUNTIME` obligations. The inventory is exact only for the stated projection, not a completed effective binding inventory for every reachable interaction. The open families above block a whole-app compatibility claim. Neither the tree nor a successful screenshot proves handler call order or state integrity after a fault. Keep scratch NoteFiles, generated probe files, raw captures and guest state local and ignored. The [reviewed profile illustrations](application-profiles.md) and [Rooms label strips in the workflow](rooms-workflow.md#what-the-guest-demonstrated) remain separately credited and limited to what they depict. **Screenshot TODO:** The nested FileBox editor/Browser frames are local only; a minimum crop and a placement-specific rights review are still needed before publication. The native read-only menu and its refusal/Orphans/Sort frames likewise remain local pending a minimum-crop and use-specific review.

## Preserved-system comparison and provenance

`A`: `apps.sysout` 13,567,488 bytes, SHA-256 `ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7`; `APPS-INIT.LCOM` 10,240 bytes, SHA-256 `4fc7d5834b2e9c19923e6bba038ba7442c4f0e7caf330bfe10b9c15dca0f6933`; `ldex` 1,285,520 bytes, SHA-256 `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc`. See [full artifact identities](application-profiles.md#reproducing-the-observations) and [Browser file matches](notecards-reopen.md#why-reopening-a-browser-card-is-a-separate-check). A local `cmp` also matched packaged readable `APPS-INIT` and paired readable/`.LCOM` files for `NCTYPESMECH`, `NCTEXTCARD`, `NCBROWSERCARD` and `NCGRAPHCARD` to their pinned source checkouts. Packaged `NCGRAPHCARD.LCOM` SHA-256 is `96ed0ed9af318a03495d6eccfb70f0ef2d6fc8eaed3cd8cc97e251244e63ca67`; FileBrowser and Rooms source descriptions do not assert recompiled-byte equivalence. Runtime evidence selected the `Medley` host window, ID `2097153`, origin `(0,0)`, 1222×822. Linux 7.3.0; Python 3.14.8, Xvfb 21.1.24 (`1280×960×24`, XTEST, no MIT-SHM, no TCP listener requested, cookie-less connection rejected), Bubblewrap 0.12.0, xdotool 4.20260303.1, xdpyinfo 1.4.0, ImageMagick 7.1.2-35. Launch plan has isolated user/mount/network/PID/IPC/UTS namespaces, read-only release and X socket, exact runtime helpers, and writable generation-private `/state`. Match ordered input intent/outcome and final shutdown via sidecar and `run.json`; XTEST dispatch is not acceptance in Lisp. No private saved image was rebooted.

`R` manual Rooms discriminator: `med-rooms-t14n` / `000001-63275582f56a`, verified profile, guest `(il:logout)` then wait, launcher/Xvfb `0/0`, `forced_stop=false`, `state_may_be_incomplete=false`; Maiko child exit status not directly observed. Connect captures to actions using the guest test procedure or the sequence in sidecars. For the initial Background Menu cascades this run used right-down at `(720,320)`, then `(849,312)` and `(865,312)` while held, settled at `(906,226)` before release, then selected `(944,193)`. The successful Make Door branch later settled at `(906,408)` before release, chose `(944,375)` then `(1007,162)`, placed at `(750,438)` and used the door at `(790,398)`. One intervening attempt again selected Go to Room because the submenu anchor had moved; that attempt is not a Door witness.

| Local capture | Last action sequence | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | ---: | --- | --- |
| `0004-goto-choice` | 22 | `6223fc736e1ff4c0697fb13f2da738853a0828dbe766c2e26a4f24a5e81ea76b` | `7922118327663ccee2f7b6d5da3c79dae5491a048e3d49eef257d35b3000fde2` |
| `0005-goto-result` | 26 | `5ee538169dfe9c5ae68d1ae5b015248338a3a9ca093a960cca34aaa7f69eaa61` | `676b70aec7bbb56a213ade36f0a321f59c34ad72520b740fa3e440fe65d2f44c` |
| `0010-make-door-choice` | 66 | `4295cf7915bcc93fd7d517b394b1e381d5ae841a2ce9bb2e38e913e407bfda11` | `4e0a933d8afdafe56dad92259b45b4a836183335cd6b59216ce4e6ce104f960b` |
| `0011-make-door-types` | 70 | `ec2277df077b8f4636685f7d981a074ade5f25606fddb8a6ae48ff75de9842f8` | `7eec96907615510b68a755cfc0385ca8dbf9858ca93d7b69d8b056e19064e485` |
| `0013-door-return` | 82 | `3a2d2ac26ccfa740ff5d4934e10928066feaf988bf0190acdf77f155f1f0cecf` | `b190805c5fc6e46710f78c109c8f3a1b2a1b5bea4b67f077b3112f10b5c0acce` |

`R/L` automated sessions: `med-desktop-test-t14n-d` / `000001-1a8b2478925f` (NoteCards) and `med-desktop-test-t14n-d-rooms` / `000001-364128416b39` (Rooms) both used verdict `verified-launch-plan`, logged guest logout with passive wait, launcher/Xvfb `0/0`, no kill escalation, `forced_stop=false`, `state_may_be_incomplete=false`, outer status only. Harness at launch, input and capture was `6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a`; the manual Rooms run used the same harness hash. All three verified base sysout unchanged. The two automated runs produced un-rebooted `lisp.virtualmem` files of 14,212,096 bytes (`334f910ef98c752204d33631d06aa94dd4939c1afa2b1d4b0571ef9d614d59bf`) and 13,907,968 bytes (`7f15d09db32411f0857312a41c6307c7baa82e95f117b17cca523c3b1bfb9e03`), respectively; guest persistence of those images was not verified. The separate closed synthetic `desktop.notefile` in the NoteCards run was 43,421 bytes (`5e6a1b99b52481c4152989f768f755926f3e5b7801949eb6c39d3100c0bd61f1`). Its gesture order is in the test, including the primary Create at `(730,104)`, filename and Return, control placement `(783,240)`, Recompute `(540,675)`, file row `(78,581)`, Open `(548,545)`, then separate TOC placement. The test's hashed projection checks every ordered row in the selected groups, including both parents and children; it omits Help text and uses markers for opaque objects, lambda bodies and depth-limited arguments. The recorded probe SHA-256 was `6ff0aed4883fd2d412413492c7cbfed60825f04323ef57fde8da1aefe3800c56`; the current oracle no longer emits a synthetic false `:OPEN` bit for the closed filename-only query (outside the hashed projection). Use the capture for its visibly disabled state.

| NoteCards witness | Last action sequence | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | ---: | --- | --- |
| `0003-notefile-ops` | 20 | `d7f2affe9c3e8f25e40bf253b18fff170e89d35b57a4d1fc0f8bf09a549d9c24` | `602cb7b465010478878ea9c395bcd13b580bf0c229fbfe7312f034c728db40aa` |
| `0004-notefile-closed` | 30 | `cdde8da86fda321d5ac36c325372d3c0bc720e764d5cace6ea8579ed1f098d58` | `3a07c1b4b1cb53705f63d8a6c36796648741a3da432f474ad9af2b6d7e450e93` |
| `0005-notefile-toc-placement` | 48 | `ad8c8479cd7e0d0adfd2016e2dfd39cdf17291676e01eea9b7e00f4198126b01` | `b00fbd1b44d980d4f831bf957ed115879c9b16172f1b90e906eb5fc11b230fd0` |
| `0006-card-dispatch` | 76 | `f44fc8f680ef53c4b1db7c55264ec8650c4714d3c7a3e4af76e5e9fe5695b94e` | `8a1746e742a3ce174eb2f47c48ce73c58bad7cd170d42b5b607d3af45015af79` |

The preliminary `med-desktop-t14n` / `000001-828138e8089b` was host-stopped (`-15/0`, forced, state potentially incomplete, no VM output). Its earlier walkthrough additionally captured an empty selection message after clicking Open without a selected row (`0010-browser-open`, sequence 32, PNG `0193109f5bb49311f6c515cba70cb176d40a0901a33d923f6d70b8f301b2ba2b`, pixels `2045e4d3bc294ecd19ad4bd5b887f2d335abfab6e36ab97c0c139b024c619950`). A separate mixed-activation attempt after creating and closing the scratch NoteFile (`med-desktop-test-t14n-c` / `000001-0455cf3235ad`) visibly showed both activation buttons gone and an Original room, but the prior Exec could not be reached in that sequence; do not infer its TTY state or promise a logout through it. That attempt ended in host stop; the reproducible tests deliberately isolate the two workflows in separate cold boots.

### Later scratch discriminators

All sessions below used `verified-launch-plan`, the same release identities, unchanged base sysout, and harness SHA-256 `6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a` at launch, dispatch and capture. The museum checkout advanced from `d88a9dc61bca` to `a5e9fa5cc5f1` during testing; the harness bytes and Medley/NoteCards source pins did not change. The selected window remained `1222×822`. None of these captures is published. See the test for the reproduction inputs and exact projected rows, and match retained action numbers to `actions.jsonl` and the ordered trace in the corresponding generation.

| Session / generation | Evidence and termination |
| --- | --- |
| `med-apps-t152-g-rooms` / `000001-3ac0d2b475fe` | Door-release and worker-fault ordering, both activations, simulated directory miss and repeated activation. `mad-room-order.tsv` SHA-256 `3868dc2a01eacc4ad4932e6b10eb8a391d18596555ab9f3bfcad11ed2c783ae7`; `mad-repeat.tsv` SHA-256 `125abbb973641f0266dcad946032860e11eecfde98e0758a5c86217f3d2d5c53`. Guest logout, launcher/Xvfb `0/0`, not forced, state not flagged incomplete. |
| `med-apps-t152-fast` / `000001-ac36f6579f61` | Rooms scratch gesture control (left, then Shift+left after middle); Browser title-right fallback. `mad-shift-left.tsv` SHA-256 `c571ae11426943615ddec4dd698ea8966586cbb83d2c38249ebafd1ab319e1c1`. Guest logout, launcher/Xvfb `0/0`, not forced, state not flagged incomplete. |
| `med-apps-t152-i` / `000001-48d08fb1e21d` | Open/closed controls, outside release, type, special-card, pattern, filename and extended utility popups. The utility oracle initially omitted `File Capacity`; the observed list is normative for this fixture. Host stop `-15/0`, forced, state potentially incomplete. |
| `med-apps-t152-e` / `000001-602ec21ed4d9` | Browser body-right and exact read-only Text observation. `mad-text-read-only.tsv` SHA-256 `5d0eb7aa5ef9ec38b0a73f42275a1ba9dcd584822563a7bf549ba179c38b04dc`. Host stop `-15/0` on the later write-again assertion, which is not a conformance requirement; forced, state potentially incomplete. |
| `med-apps-desktop-qa-5f749c967baf-fault` / `000001-cd82bdc43f4b` | Scratch callback fault and retry. `mad-card-faults.tsv` SHA-256 `d87e5f58306d8961e58c1b725c58ce00f6d77e85970e944842498f4cae927c8c`. Guest logout, launcher/Xvfb `0/0`, not forced, state not flagged incomplete. |
| `med-apps-desktop-qa-5f749c967baf-rooms` / `000001-731bd879edde` | Serial QA reproduced the room-order, activation-repeat and Shift+left traces byte-for-byte. Guest logout, launcher/Xvfb `0/0`, not forced, state not flagged incomplete. |
| `med-apps-desktop-qa-5f749c967baf` / `000001-3f2a87630067` | Full desktop test run (three passed) at test SHA-256 `9e1c923088df544722e72cca9a9b41f1124dfc8d46c4c6c280e347b1ed865051`. Native popups and exact Text read-only rejection passed; `mad-text-read-only.tsv` SHA-256 `d3c33e273f4901ed335205293dce6159ef895739a6cfd522315569914c599e3f`. Guest logout, launcher/Xvfb `0/0`, not forced, state not flagged incomplete. |
| `med-apps-desktop-qa-279e45abeca4` / `000001-b3da98c616cd` | Independent stock-only rerun passed at the same test SHA-256 and reproduced the read-only TSV byte-for-byte. Guest logout, launcher/Xvfb `0/0`, not forced, state not flagged incomplete. |

Selected local-only captures (PNG and row-major RGB8 pixel hashes):

| Session suffix / capture | Last action | PNG SHA-256 | RGB8 SHA-256 |
| --- | ---: | --- | --- |
| `g-rooms` / `0008-door-cancelled` | 66 | `f29e9134bc868b6395c754135311b29dbbbe7faa83bd3f6b0a59127b4b1aacf0` | `669314f7e715c5e26493203758792a457d7b56d6d5b44c6740b521b87f68bf23` |
| `g-rooms` / `0010-room-order-retry` | 80 | `52fd4531cd4e609cbe8a4bf2b08d0721b35a4d461581333a1086dafae0457227` | `ce161b47d484adb110f2f0c164297c0f954e14b51f25179046eb58ced89d4d39` |
| `g-rooms` / `0011-both-activated` | 86 | `cc291b9e5395ce1e40f2a494f98634098c96024b97d5806a04116b232db7f97d` | `e869901ad213bc95ed41818b9c1e2c2e0237386aa8506cddc9e11541d6ea4502` |
| `fast` / `0002-browser-title-right` | 72 | `1187d72b87f8cf5e73f56962833d3b61dcf278477a0cbfef5fae977068752b44` | `eb600d29724bceb696af018fb4782a21f183efe1541742d4ab6812260ed0c424` |
| `i` / `0007-card-type-picker` | 102 | `c06b572538abb8998f63160096f648a4cda9f43011472366c23bee09169b5129` | `7334ff6d300fa7af3b357aa133f4c861a798d8216a5369f6d78d8f2c1e51af72` |
| `i` / `0012-notefile-utilities` | 200 | `9bb495ad82862a2c62ab1e0f1da5bafd03d5af8536afeff1ca260eedcd870150` | `fbfe24275ae84c0242bcda0f553b26d320d31b403deca7a8b8efa139905afbb0` |
| `e` / `0012-browser-body-right` | 198 | `ea51a54fb2694453a42f36861326622d7f4550640077429559c0aa3b0a97f33f` | `154a7f03503e68c20ed2a4b229a407e69047026edb88ceeba71b7323efc00d69` |
| Serial QA stock / `0016-text-read-only` | 284 | `ce7c9c28cd76b3e9e8f5b5feba2fb60c39ff395710326ad33dd2f68172b0808c` | `937ce0515541bc8dc7a0b79f7438ddb75cd3bcd7801e194ee9629e1cbe69e9b3` |
| Stock-only repeat / `0016-text-read-only` | 284 | `119ec7034883302a29245c84abf5bc4844999ee5ef340a45dc22164866738ca1` | `5ba1d8d78be6a0e3ba39268914bc3abfc3fbcc8988b605fa63a5170b1c7dbdc2` |

### Three-room and nested filing comparison

`R/L` [Rooms](rooms-workflow.md#what-the-guest-demonstrated): primary `deep-rooms-c93a98065c2a` / `000001-562ba019b310`, repeat `deep-rooms-c69ba00a73ec` / `000001-c248f97a9264`; all eight phase TSVs matched across runs. Primary `drr-amber-back-from-blue.tsv` SHA-256 `72592988fb803496d1c8af2d0b4ea04959775198ab8c240eec8088d69f72056a`. [Nested FileBox](notecards-linked.md#nested-traversal-provenance-test_medley_notecards_nestedpy): author `deep-cards-14fe21d36647-author` / `000001-90b02ccd3f03`, reader `deep-cards-f778cc8974e5-reader` / `000001-038f93b2dbd7`; synthetic `nested.notefile` 57,689 bytes, SHA-256 `f9b23de71e37500ed3ba123f79e86400db398444ac119f5570665a2e97005c8e` before and after the reader, with no checkpoint in the reader. Both studies used harness SHA-256 `b9b04201c9119221b3dba050ac6e46c6277423ba9fa356fd1ca08bd4ed9bf273`, `verified-launch-plan`, unchanged base `apps.sysout`, guest logout and wrapper/Xvfb `0/0` without incomplete flags. No direct Maiko exit status or sysout resume was measured. The linked articles give ordered input, phase captures and hash identities.

### Native read-only Open and Sort comparison

`R/L`: `RUN_MEDLEY_CARDS_MENU=1 python3 -m unittest discover -s tests -p test_medley_cards_menu.py` runs one opt-in test under the same pinned profile and harness. Test SHA-256 `199e92ed08c1490b6a60602b2ef4868eb51de2ca9aad12ca509da92b2c5136b2`; primary author `bind-cards-2b27391a7a49-author` / `000001-bad1db1ca9ae`, reader `bind-cards-b1059db103cd-reader` / `000001-fe2cfbef9847`. After both clean `IL:LOGOUT` exits, launcher/Xvfb `0/0`, `forced_stop=false`, `state_may_be_incomplete=false`, unchanged base image; direct Maiko exit status not observed. The copied synthetic `scratch.notefile` (38,013 bytes, SHA-256 `053a0c29d515ba58bf907630bdd724efc57d355736500608efeec31107600415`) and reader directory contents were identical afterward. Local reader traces `cm-opened.txt` and `cm-refused.txt` were identical (`1f212c3ae2d0305d6c2776e1b655659a4d676a5d1b9b6d0a0dabdffda2c8f408`); `cm-orphans.txt` added the expected editor (`989aee01250646aa5244cb146e70cd5a6d940219c19efd898fb7cd2dfeb1c269`); `cm-sort-after.txt` `4e01f8c76814b7e1a29bced3f1a8aab917a72091611bc3942e011fdbed8b66cd`. Reader input log records 65 intents and 65 linked outcomes, including Open leaf settle/release at intent 21/23, New Cards down/up 43/45, Orphans settle/release 55/57, Revert 63/65, New Info leaf settle/release 93/95, Recompute 111/113, and subsequent Sort 115/117. The observed native UI projection was checked separately from XTEST dispatch.

Primary author `run.json` SHA-256 `558dc3f67d16d752852b53ff3766a2fd5a495807be0a0f674d5a6e1fc2d5c70b`, `actions.jsonl` `36b72812c08b475e5ae41f752b41cf77514202f52f199b443c6b288634d314bf`; reader `run.json` `bd8a93067dedb7eff57632b279ce7edf73b923c91e8cbcdf23a9ea62eb92a852`, `actions.jsonl` `3490f16badbf87732de5937af0d06c374006a5dab6980650178e8afeea432b43`. Final private `lisp.virtualmem` was present for both, 13,916,160 bytes (`cb30f8e250a879c5ac329dd7e5b0e78b4c8c7f2b273beb8aae93fd349e155023`) and 13,992,448 bytes (`77eaddfd92c9af242cbd1008fd5b35b68f39286888716b1e7a9db691b914c0bb`), respectively. Neither image was resumed; harness `guest_save_verified=null`, `guest_persistence_verified=false` concern the private sysout, not the separately checked NoteFile.

| Local reader capture (1222×822) | Last action | PNG SHA-256 | RGB8 SHA-256 |
| --- | ---: | --- | --- |
| `0001-read-only-leaf` | 22 | `315229baf4910dc51cf63da8d6d1307a0e49f38802b678e2108e47f0793180e9` | `452d195f50ff8e750c4896a61de83b6fbecd5414809bb613a2caa7401f92a482` |
| `0005-new-cards-refused` | 44 | `a45d750619b9fac039438632faef336ced5868f1a23bf8c1cfd28d469524a184` | `1f7edbc7acf06913f487695f97256a27c855c0b5ffe1d68a588754b693f3492c` |
| `0006-special-orphans-selected` | 56 | `376565140994278cbbfda8208690cc159b8372c54b4be8768209df0694a11c30` | `8149c0480c3469b952a5e609523ce6360adeb56c8f6c4d45f8e8203dfb5fb4b4` |
| `0008-sort-before` | 76 | `365f38ab04230272adc9c3d606a405372ea63c1659ea0e3c30dcc441b2a8e5df` | `cecbe436cd223240651116f1704bfea43be1e5ac8710d4345c435291106223dd` |
| `0011-sort-after` | 118 | `b220b1c1941ae6459c23db72276ebeb4d2620b17f3820ee003722c6135a77692` | `64c410cfd296498142ece0f8a32f66e6e05dd4fe0fac2311685855868082eb68` |

## Primary sources

Last verified: 2026-12-13 (UTC).

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[load]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-APPS
[greet]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/greetfiles/APPS-INIT
[greet-buttons]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/BUTTONS
[core]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/rooms/ROOMS-CORE
[rooms]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/rooms/ROOMS-INTERACTIVE
[buttons]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/rooms/ROOMS-BUTTONS
[rooms-d]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/rooms/ROOMS-D
[suites]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/rooms/ROOMS-SUITES
[rooms-manual]: https://interlisp.org/documentation/ROOMSTECHDESC.pdf
[rooms-guide]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/rooms/rooms-manual.pdf
[nc-manual]: https://interlisp.org/documentation/Notecards-User-Guide-v2.0.pdf
[nc]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCINTERFACE
[nc-fb-open]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCINTERFACE#L1438
[nc-file-input]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCINTERFACE#L1312
[db]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCDATABASE
[cards]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCCARDS
[filebox]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCFILEBOXCARD
[links]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCLINKS
[ncprog]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCPROGINT
[types]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCTYPESMECH
[text]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCTEXTCARD
[tedit-window]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-WINDOW
[browser]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCBROWSERCARD
[graph]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCGRAPHCARD
[fb]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER
[fb-update]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L2085-L2145
[fb-sort]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L2987-L3022
[fb-newinfo]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L3077-L3120
[tb]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/TABLEBROWSER
[x]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xlspwin.c#L114-L183
