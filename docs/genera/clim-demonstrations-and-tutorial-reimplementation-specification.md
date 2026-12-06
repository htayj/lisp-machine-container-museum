---
type: Reimplementation Specification
title: CLIM demonstrations and tutorial reimplementation specification
description: A behavioral contract for the optional Genera CLIM Demo 72 frames, separately loaded test suite, and release-2 tutorial stages, including dispatch, frame state, file effects, and runtime comparisons.
tags: [genera, clim, demonstrations, tutorial, reimplementation, specification]
timestamp: 2026-12-06T11:07:57-05:00
---

# CLIM demonstrations and tutorial reimplementation specification

## Reconstruction claim

A reconstruction of D59 must let a user choose a registered demonstration, operate its frame through the appropriate CLIM command and presentation contexts, and distinguish the successive tutorial implementations even when their boards look identical. On the preserved Open Genera CLIM increment, selecting tile 14 in the fifth tutorial moved **two** tiles. In the first tutorial the user can move only one adjacent tile per command. These are different contracts for the same puzzle.

The compatibility target is the application-level state, command routing, persistence and redisplay behavior specified here and in the incorporated inventories. Reserve drop-in Lisp source compatibility, VBin or world ABI compatibility, exact pixels, random sequences, timing and cross-port equivalence. MIT System 46, LM-3 System 303, Dynamic Windows HACKS, and the production Genera editors have separate application histories.

## Release profiles and evidence

| Profile | Identity and load boundary | What can be compared |
| --- | --- | --- |
| Base | Stock Genera 8.5 world, 54,804,480 bytes, SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` | Base-world Listener found no registered CLIM system, package or feature. This is a prerequisite observation. |
| Demo 72 | CLIM 72 native Genera port in `inc-clim-from-Genera-8-5.vlod`, 30,720,000 bytes, SHA-256 `1aa7f16c3a3573b8dc4c49b16cf70e99f8884740dcc63def1b7d74175fc9f829`, parent Base. Load CLIM-Demo from private application media. | Sixteen demo entries and one conditional test launcher. Initial CLIM residency alone leaves Demo unloaded. |
| Tutorial | Same increment. Release-2 tutorial system definition revision 4, with the Compile-Tutorial feature. Five numbered puzzle files, two LSQ files and Tic-Tac-Toe. | Select a puzzle stage or one LSQ source stage explicitly. The observed tutorial boots used private, individually compiled binaries. |
| Test suite | Same port, separate `test/test-suite.lisp.~121~` or shipped `test-suite.vbin.~6~` | Source-defined Genera command and benchmark surface. Loading Demo registers its launcher independently of this body. |
| Color CLIM | `inc-color-clim-from-Genera-8-5.vlod`, 30,105,600 bytes, SHA-256 `c3c1f6a697be88f6c754957de3fcb6eebc915a1447befa692d4aae0baec016c4`, over the Color increment | Independently verified CLIM presence. The Color CLIM media-backed editor surveys concern other applications. All D59 runtime observations below use the CLIM increment. |

**Normative language.** MUST marks a required behavior in the named profile. Source requirements describe what the reconstruction implements even when a runtime oracle remains open. A runtime match requires the stated observable result. A proposed test is a procedure, not a report of execution.

| Evidence | Scope and reproducible witness |
| --- | --- |
| Source | Licensed `sys.sct/clim/rel-2/` Demo, Tutorial and Test trees. The dossier's per-file byte counts, SHA-256 values and revisions identify the normative source inventory. Particularly discriminating definitions include Demo `start-demo`, `com-load-data`, `drop-a-marble`, Tutorial `which-way-to-move` and Test `define-test`. [Source manifests](../clim-demonstrations-and-tutorial.md#artifact-identities) |
| Compiled | Twenty shipped Demo VBin modules total 617,368 bytes. The separate Test VBin is 269,118 bytes, SHA-256 `902d99205d76dca16d2110a2fbab83c9f378b05e1939a1a178781487aea49ba7`. The inspected Tutorial directory contains sources only. A module's presence establishes distribution. [Compiled census](../clim-demonstrations-and-tutorial.md#demo-source-manifest) |
| Runtime | Base session `d28-d29-ui-clim-20260718` g3 and private-media session `roadmap-clim-apps` g1–4 and g8 distinguish absence, loaded code, launched frames and exercised commands. Session `d59-tutorial-four-20261206` adds independent cold boots of puzzle stages 1–4. The Xvfb records identify input history, isolation and artifact chain. [Base probe](../clim-demonstrations-and-tutorial.md#runtime-record-and-screenshot-decision) · [Increment and media configuration](application-enablement-roadmap.md) |
| Host execution of source | SBCL 2.6.8 executed the numerical definitions from each licensed LSQ revision separately. A synthetic frame also exercised the original fit method with controlled menu returns. The [fit results](#least-squares-coefficients-and-failure-state) cover arithmetic and slot mutation. |
| Guest execution of compiled tutorials | The [native arithmetic probe](#native-genera-least-squares-results) establishes finite and degenerate kernel results for both stages. Frame dispatch and redisplay after fitting remain open. |
| Manual | Symbolics Release 2.0, “Using the CLIM Demos” and the puzzle, least-squares and Tic-Tac-Toe tutorials establish the intended progression and interactions. Source controls Genera feature conditionals and side effects. No independent contemporary paper is used as a behavioral oracle. [CLIM Release 2.0 manual](https://bitsavers.org/pdf/symbolics/software/genera_8/Common_Lisp_Interface_Manager__CLIM__Release_2.0.pdf) |

## Frame architecture and launch lifecycle

D59 uses CLIM application frames, frame managers, typed presentations, translators and CLIM command tables. Genera supplies its native port, Activity integration, Lisp runtime and filesystem. A frame owns its panes and local state. Some objects have a longer lifetime, including the chooser registry, starter caches and Address Book list.

1. Load CLIM before the optional system. Demo loads its package and driver before the application registrations. Register a display name and starter under case-insensitive name uniqueness. Test Suite enters this registry even if its function is absent.
2. Enter the chooser with a port and optional frame manager. Resolve the manager and graft, create a temporary standard frame, copy and sort the display names with case-sensitive string ordering, and append Exit. The menu is constructed from this list. Registration is an extension point. Names added after this snapshot need a new chooser invocation to appear.
3. Look up the selection case-insensitively. An absent starter returns to selection. A registered function object runs without arguments, a symbol starter receives the selected frame manager. The Exit leaf leaves the loop. Unwind destroys the chooser frame, including on nonlocal exit. The Test Suite starter delegates only when its named function is bound.
4. A cached starter such as `do-puzzle` associates the frame with the manager. Reuse the existing entry on ordinary launch, allocate and replace on force, and enter the top level. A cached frame can still reinitialize state. Demo Puzzle resets its board before every top-level run. A direct `make-application-frame` and `run-frame-top-level` trial bypasses chooser lookup and starter caching.
5. On the media-backed g1 run, `Demonstrate CLIM` trapped while positioning a sheet with NIL coordinates. Direct `do-puzzle` then opened the board. Keep the source chooser contract, the observed positioning failure, and the successful alternate entry as separately testable outcomes. [Chooser source and launch evidence](../clim-demonstrations-and-tutorial.md#puzzle)

## Input bindings and context dispatch

Incorporate the following two **normative inventories**. The first supplies the per-frame menu paths, argument types, gadget choices and ranges, direct keys, pointer translators, conditional commands and stage-specific overrides. It includes every named Genera test and benchmark leaf. The second supplies accepted-text editing, command entry, completion, numeric arguments, Help, and dialog termination. In both, use the Genera profile. The clarifications below govern the source-level distinctions. [D59 per-frame inventory, Address Book through CLIM Tests](../clim-demonstrations-and-tutorial.md#address-book) · [Default Genera CLIM interaction inventory](../clim-2-on-genera.md#complete-default-genera-interaction-inventory)

| Dispatch root or stage | Required leaves and routing |
| --- | --- |
| Host activity selector | Select → Circle enters the separately loaded Tests frame. The Listener declares Select → Lambda and Browser declares Select → Beta. The [Unix source-byte and character-table comparison](../clim-demonstrations-and-tutorial.md#browser) identifies their key names. Effective assignments and collisions require a loaded-world dump. |
| Chooser → registered display name | Each of the 17 names in the [chooser inventory](../clim-demonstrations-and-tutorial.md#loading-and-the-chooser) invokes its starter as above. Exit is the eighteenth leaf. Within a child, use that child's table and active panes. |
| Direct command keystrokes | CAD: lowercase c Create, l Clear, r Refresh, s Setup, x Exit. Ico: t Throw, c Catch, q Quit. Graphics Editor: Meta-x Quit, Control-d Delete, Meta-r Redisplay, Meta-l Change Layout. Listener: Control-Meta-l Clear Output History. These spellings identify declarations. Shift/case folding is a port comparison obligation. |
| CAD Create / Connect / Move / Show | Create → component menu (And, Or, Logic One, Logic Zero) → blank position. Connect → Select output → Select input. Move → Select component → drag → release. Show → Describe output. A menu label and a typed command name are distinct properties. |
| Browser node | Select expands. Describe hides inferiors, or deletes a leaf with superiors when its tester applies. Delete → ellipsis → Select restores. Shift-Left roots at the node. Control-Meta-Left selects slots on class nodes and exports on package nodes. Control-Meta-Middle selects methods on class nodes. Show Node Superiors requires the context menu. Snapshot selection and subnode deletion have their own presentation types. |
| Other typed presentation contexts | Apply the dossier rows by object, requested argument and frame. Examples include Edit on a flight route taking the higher-priority Plan Flight path, Select on a Listener output expression supplying a value, Super-Middle constructing a description of the presentation record, and Plot Select-drag supplying a rectangle only when a graph region is requested. |
| Puzzle or timed wait | Demo Puzzle reads a command using keystrokes with Abort and End passed as abort characters. If the reader returns a character the frame exits. Tutorial boards use the stage bindings below. In Graphics Demos a character ends the active wait and a non-character gesture exits the frame. |
| Test Suite → submenu → test or benchmark | Exact named leaves and the three benchmark management commands are incorporated from the [active tests](../clim-demonstrations-and-tutorial.md#all-active-genera-test-commands) and [benchmark inventory](../clim-demonstrations-and-tutorial.md#all-benchmark-controls-and-names). Tests → Menus and Dialogs → simple-menu then offers Whistle, Pat head → with right hand / with left hand, Rub Tummy → clockwise / counter-clockwise, Walk, Chew Gum. Graphical-menu selects blockhead, bubblehead or pinhead. Compass selects a cardinal direction. In drag-and-drop-tests the source and destination are indices 0–2 and supply a string in the current accept loop. |
| Input editor, dialogs and Help | In accepted text, apply the inherited inventory, including Control/Meta/Super/Hyper plus digits or minus for numeric arguments. No application-owned numeric prefix or general application repeat table was identified. A held key generates successive inputs subject to current focus. Help, Control-? and Right expose possibilities in the appropriate input context. Right on a presentation exposes applicable translators. End exits an accepting-values dialog outside field editing. |
| Fallback | Outside the typed/pane/tester context a translator supplies no application command. Resume CLIM lookup in the current context. Unbound printable input in a text field goes through its reader. The custom Demo Puzzle and Graphics wait routes above are exceptions. Record any port beep, focus transfer or pending argument on a failed lookup separately. |

Select is ordinarily left, Describe middle and Delete Shift-Middle on this port. The inventory uses the semantic Edit gesture when its physical binding is unresolved. A menu hierarchy is a staged pointer path. The inspected application command declarations introduce no keyboard prefix map of their own. Typed multiword command names use the CLIM command parser. Exhaustive runtime dispatch verification remains open.

## Puzzle state model and tutorial stages

Index the board by (row, column) from zero at the upper left. Initial row-major values are 1 through 15 followed by 0. Every successful move preserves exactly one copy of each value. For a selected numbered cell aligned with the gap, walk from the gap to that cell, copying the next tile into the empty position, then write zero at the selected position. This order preserves the intervening run. A diagonal selection has no legal path.

| Profile | Input, mutation and redraw |
| --- | --- |
| Tutorial 1 | Down moves the tile above the gap into it, Up moves the tile below, Left moves the tile to its right, Right moves the tile to its left. At the edge the command does nothing. Only those four command-menu leaves are defined. |
| Tutorial 2 | Select a piece carrying row × 4 + column. Decode it into two command arguments, move the complete aligned run, then use ordinary post-command display. An unaligned piece can dispatch a no-op. Reset restores the initial board. Exit leaves the frame. |
| Tutorial 3 | Same dispatch and results. Suppress ordinary display after every command. Erase and replace affected cell records explicitly. Reset clears the pane and rebuilds the record set. |
| Tutorial 4 | Same command surface. Keep a stable position identifier for updating-output and a cell value for cache comparison. Reconcile changed cells through CLIM. |
| Tutorial 5 | Apply the movement-path predicate before offering the translator. An unaligned tile is insensitive. Move, Reset and Exit retain stage-four semantics. An accepted move still rechecks the path. |
| Demo 72 | Select only aligned numbered cells. The same run shift applies. Scramble randomly orders the fifteen tiles, swaps the first two if parity needs repair, then places the gap last. Test solvability and permutation membership. No distribution or seeded order is specified. Exit is available through the menu and character reader. |

### Comparing the first four tutorial stages on the CLIM increment

Session `d59-tutorial-four-20261206` used the CLIM 72 increment and private
application media. For each stage, load just its `puzzle-N.vbin` from the
workspace into a cold guest, then run `CLIM:RUN-FRAME-TOP-LEVEL` on a fresh
`CLIM-USER::FIFTEEN-PUZZLE-N` frame at (150,100), width 320 and height 240.
The binaries came from the earlier `roadmap-clim-apps` tutorial build. This
procedure avoids loading one stage’s presentation definitions over another’s.

![Stage one’s Down, Up, Left and Right controls beneath a board with the gap immediately before tile 15](../assets/genera-screenshots/clim-tutorial-stage-one-controls.png)

*Runtime observation, stage 1.* A left click on **Right** at (407,327) moved
tile 15 one column to the right. A click on **Left** at (336,327) restored the
solved board. The crop shows the Right result. The action log already includes
the Left click at capture 0003, while the pixels still show the preceding move.
Capture 0004 shows its reversal. The harness stopped with the frame selected.
The four stage-one buttons provide no application Exit command.

In stages 2, 3 and 4, clicking tile 14 moved both 14 and 15 one column to
the right. Clicking tile 1, diagonal to the new gap, outlined the tile and
left the board unchanged. Reset restored the initial bottom row. Exit returned
`NIL` at the Listener in all three stages. The stage-2 Reset result comes
from a second fresh frame in the same boot. In that attempt and in stages 3
and 4 the harness moved the pointer onto each target before clicking.

| Stage and generation | Left-button targets in main-window coordinates | Raw capture numbers in observed order |
| --- | --- | --- |
| 1, g1 | Right (407,327), Left (336,327) | 0001 initial, 0003 rightward move, 0004 restored |
| 2, g2 | Tile 14 (218,197), tile 1 (185,131), Reset (255,109), Exit (373,109) | 0005 initial, 0006 slide, 0007 diagonal, 0009 return. Second frame 0010 slide, 0011 reset, 0012 return. |
| 3, g4 | Tile 14 (216,220), tile 1 (185,131), Reset (255,109), Exit (373,109) | 0013 initial, 0014 slide, 0015 diagonal, 0016 reset, 0017 return |
| 4, g5 | Same as stage 3 | 0018 initial, 0019 slide, 0020 diagonal, 0021 reset, 0022 return |

The visual tests establish where tiles ended up. A trace inside CLIM would
still be needed to distinguish an unchanged board after command execution
from one after input rejection, and to compare the ordinary redisplay, manual
record replacement and keyed update paths.

**Capture provenance.** Each private 1200 × 900 PNG has a same-stem JSON
sidecar with its pixel digest, capture time and action-log prefix. The main
window was `Genera on DIS-LOCAL-HOST`, XID 4194310 at (72,55). The private
VLM used the harness Bubblewrap filesystem, process and network isolation with
its NFSv2 media peer and no external route. Guix was pinned at
`230aa373f315f247852ee07dff34146e9b480aec` with Python 3.11.14. Generation
records retain the base and private VLOD chain, VLM, debugger, configuration,
both preloads, responder and tool hashes. Stage 3 was retried after a launcher
interruption in g3, whose record lacks a final shutdown observation.

| Stage | Loaded VBin SHA-256 | Move capture PNG SHA-256 | Decoded pixel SHA-256 |
| --- | --- | --- | --- |
| 1 | `236b6b37d46a65f0c8405eebf93b8f9ccf0c56b7991f0f2c71dc4951f99a393a` | `6070b71db3021af95bef12afa36d9718eeb7ebe4c4c0dd087e1636506e13db35` | `918848f280a9af1fab449cabc9f03548281201569af43f934b8189abf979195d` |
| 2 | `f9e43f45a80b7642829a0f4ad9b143ec6654dcbc42172b3beeb4171671a591c8` | `f5208a8a431308c7b7e78c1a8d02b1b95ac999698e0dad73b12d03b7cbcee058` | `7b97758cfb06f9c4890828934df2ebd7655cb07106169217f2cc72bffeec1a7b` |
| 3 | `8965937c41aad7dc1c6ab88117ed66660e3523721739414f8094f8bf4971c000` | `1738c3086ef38dd62e5ea5f5b3cf4aede389bcfdd1595dfb25a8496a4d978458` | `96cb3b22f41ad6e85b5814d36a70230e1e70a30ad818ae410c125b1770fa8b59` |
| 4 | `491f37e3cea47abbc49c08ad259dcef2d3cf4b07bca920a17d1f993feee553a3` | `b5baf14dcd5e507b7c9aed3d4f0cb2f36f031f0ce4255e1adc9ecb50885b700b` | `61b1fc6fc9325ce638af65856a22bec8c7151f539524745fb072a12d16365814` |

The four completed runs observed the shutdown prompt, sent confirmation and
observed cleanup progress. In g1 and g2 the 12-second stop deadline triggered
the supervisor fallback before acceptance was recorded. Both had
`forced_stop=true`, `vlm_forced_stop=false` and
`forced_after_confirmed_shutdown_stall=false`. In g4 and g5 the 45-second
deadline allowed the harness to record accepted confirmation, a cleanup stall
and forced VLM termination. All four recorded `orderly_vlm_host_shutdown=false`
and unchanged private world bytes. In-guest Save World and checkpoint status
remain unknown.

| Generation | Final action count and SHA-256 | Generation record SHA-256 |
| --- | --- | --- |
| g1 | 12 · `b1059cf1bbe2a84355ed364b45583d6abc906197a203d5c84d91a8a34cc258d6` | `5b568e730809d9c91d988f79dc0342f287ad44d8e28166526420687c99ecec9c` |
| g2 | 30 · `ed37907071d8d5986990738efd54eac248a113013877aa089c4ae61c9cf03458` | `7baf57fcd86065d335a13cb001a4dc1ee924f0df10696e641a67590caa8444da` |
| g4 | 24 · `0954b1d9bbf58b07c0ca47c551272939fe8084dcc86a6496282649832dfe44c4` | `8f9f12c59a0307dcfb156fda7318acff9936cfc136d0ce450df4ea7bd6cd9c8b` |
| g5 | 24 · `4f44659928af29659834bb696c2deb459233ac70eaba1c76052241d5e47cfc8f` | `49b85b42a74cc836678924a62511f47b7bd4ff0757281c4b32e04fe72309b201` |

### Tutorial stage five

![Tutorial Puzzle 5 after selecting tile 14, with the gap between 13 and 14](../assets/genera-screenshots/clim-tutorial-puzzle-move.png)

*Runtime observation.* In `roadmap-clim-apps` g2, after building the five stages and opening stage five at 320 × 240, clicking tile 14 changed the last row from `13 14 15 _` to `13 _ 14 15`. Exit returned NIL. The endpoint discriminates a run shift from an adjacent-only implementation. Sensitivity over a diagonal tile still requires a pointer probe. [Stage-five launch and ordered results](../clim-demonstrations-and-tutorial.md#fifteen-puzzle-5) · [Capture, crop and hashes](../assets/genera-screenshots/index.md#clim-tutorial-puzzle-move)

## Thinkadot transition model

Number the diverters left to right in rows of three, two and three. Initialize all eight to left. The three top nodes accept Select. For a drop, clear both exits, start at the selected node, choose its successor using the **old** direction, flip the visited direction and repeat until reaching an exit. Mark only that exit. Reset-Left and Reset-Right set all eight directions and clear both exits. Nodes 2, 4, 5 and 7 have the opposite display color phase to their neighbors. One dot shade alone cannot identify a direction across the whole board.

| Node | On left | On right |
| --- | --- | --- |
| 1 | 6 | 4 |
| 2 | 4 | 5 |
| 3 | 5 | 8 |
| 4 | 6 | 7 |
| 5 | 7 | 8 |
| 6 | Left exit | Left exit |
| 7 | Left exit | Right exit |
| 8 | Right exit | Right exit |

![Thinkadot frame with the left chute outlined and the left exit marked](../assets/genera-screenshots/clim-demo-thinkadot.png)

*Runtime observation.* The g8 left-chute interaction ended with the left exit marked. This tests the visible endpoint of a drop. The successor table and flip order come from `initialize-thinkadot` and `drop-a-marble` in source revision 38. [Ordered inputs and crop identities](../assets/genera-screenshots/index.md#thinkadot)

## Remaining demonstration contracts

Each row specifies a state transition or distinguishing fixture in addition to the normative per-frame inventory. Use synthetic objects when comparing application effects.

| Frame | Source-defined behavior and comparison fixture |
| --- | --- |
| Address Book | Each frame has a current object. The address list is shared. New accepts three strings, inserts by case-insensitive name uniqueness, then sorts by the last space-delimited name component. Renaming sorts again without enforcing new-entry uniqueness. Deleting through the presentation removes the object from the shared list. Menu Delete on a selected object also clears that frame's current slot. A second frame can retain its reference. There is no save operation. |
| Bitmap Editor | Start with an 8 × 8 index array, two palette entries and ten-pixel cells. Select advances the cell cyclically in the palette independently of the radio choice. Resizing preserves the overlapping rectangle, fills added cells with index zero, and lays out the new preview. Add Color uses the chooser result. Edit Color and Delete Color are stubs. |
| Browser | Preserve root selection, family/subtype, depth 1–10, duplicates setting and volatile snapshots. Show Graph builds from roots, Decache clears roots/nodes/display, Snapshot saves graph configuration, Recover restores it. Compare a two-node class graph before and after hiding a child, ellipsizing and restoring it. Hardcopy is separate from snapshot storage. |
| CAD Demo | Components and pins participate in the retained drawing. Create commits only after type and position selection. Connect erases the endpoint components, updates connectivity then redraws them. Move suppresses wire drawing during tracking and commits the offset-adjusted position on release. Refresh rebuilds from retained objects, Clear empties object list and pane. Use an acyclic circuit for equation comparison. |
| Color Chooser | Both drag and commit of an RGB slider recompute IHS and swatch. Reverse the conversion on IHS input. RGB, hue and saturation range from 0 to 1, intensity from 0 to √3. Use a mutable color on a dynamic palette and repaint on the alternative path. Exit returns the current RGB color to its caller. |
| Activity Demo | The activity starts an Initial frame. New proposes Untitled-1 on its first use, opens a 300 × 250 peer with the supplied name, then advances the shared counter. Select Frame selects an existing activity frame. Select on a number adds an integer from −10 through 9 and presents the sum. Test with a deterministic random source or compare bounds. |
| Flight Planner | Filter built-in navigation entries to latitude 41–44 and longitude 70–74. Zoom scales about the center by 1.5. Route entry consumes a start and waypoints until NIL. Plan Flight formats an in-memory log and analysis using the chosen aircraft, route and wind (zero by default). Compare two synthetic positions. The aircraft edit path retains the prior hourly cost. The dossier supplies domain fields and limits. |
| Graphics Demos | Menu choices run separate drawing routines in the demonstration pane. Test Spin against Big Spin with the same shape: the latter adds scaling. Maze displays generation and then a solution after its wait. Test wait interruption independently of animation speed. |
| Graphics Editor | A blank select-drag creates the active oval or rectangle. A stationary click deselects. Consecutive boxes acquire connecting arrows. Moving/resizing updates the drawing, deleting a box removes incident arrows. Options affect the selected object. A horizontal/vertical layout toggle must preserve the scene. The preserved launch signaled a background error. |
| Ico | At most one worker is started by Throw or repaint when the frame has none. Catch requests halt, waits for acknowledgment, destroys the process and clears the reference. Disable also invokes Catch. Quit catches, removes and clears each allocated layered color set, then exits. Distinguish worker cleanup on Catch from palette cleanup on Quit. |
| Lisp Listener | Command-or-form dispatch accepts a form or a colon-prefixed command. Present multiple return values separately, maintain Lisp value/form history, and support nested restart selection. Copy File and Hardcopy File report requests only. Show File reads, Copy Output History writes. Distinguish a reusable presented value from the printed characters. |
| Peek | Initial refresh interval is one second. Faster halves it, Slower doubles it, Pause toggles automatic update, Redisplay requests one display. Verify timing logic with a controlled clock. Genera GC output reports unknown statistics. Selecting Show OS Processes adds no OS rows on this port. Use a synthetic process presentation for dispatch comparisons. |
| Plotting Demo | One array holds X and series values. Graph mode exposes four range controls, bar mode the two Y controls and pie none. Add Row duplicates the last row and X value. Add Column duplicates the last series and label. Random Update changes non-X entries ten times with redisplay. Typed-only commands remain reachable with no menu item. See file ordering below. |
| Custom Output Records | Each example plots 1,000 generated points and appends a result. The first uses ordinary records, the second a custom record per point, the third a custom aggregate and binary-search-assisted sensitivity. Under fixed input compare selected points in all three. Clear removes accumulated examples. Elapsed-time reporting does not impose a speed ratio. |

The generation-eight checks reached [Address Book selection](../clim-demonstrations-and-tutorial.md#address-book-on-open-genera-85), [CAD Setup](../clim-demonstrations-and-tutorial.md#clim-cad-demo-on-open-genera-85), [the CLIM Listener's multiple values and empty-input diagnostic](../clim-demonstrations-and-tutorial.md#clim-lisp-listener-on-open-genera-85) and [the initial Plotting Demo](../clim-demonstrations-and-tutorial.md#clim-plot-demo-on-open-genera-85). Address Book's detail pane was blank in that trial. The g1 [Demo Puzzle move](../clim-demonstrations-and-tutorial.md#puzzle) was a single-tile move in the Demo frame.

## Tutorial numerics, game and test workbench

**Least squares.** Select LSQ stage one or two on a clean boot. Start with empty points and axes from 0 to 1. Convert a blank-plot Select through the inverse transform before inserting a real point. A fit chooses linear, quadratic or cubic and needs at least two, three or four real points respectively. Fit by least squares using the chosen independent variable and the applicable polynomial basis. The implementation solves its normal equations by Cholesky factorization. Insufficient data give a notification and clear the current curve. Adding or deleting a real point invalidates the fit. Both stages' visible-range check uses X where the Y-limits comparison would normally use Y. Record that source predicate independently of numerical fitting.

Stage one uses an Edit gesture and a Set Axis Ranges dialog. Stage two has editable table rows including placeholders, primary/secondary sorting with a remaining tie key, selectable fit direction, and two rectangle zoom operations enabled only in graph layout. A placeholder enters the real dataset once both coordinates are numeric. Drawing/table layout changes preserve data. In the private g3 and g4 runs three clicks created three points in each profile. Stage one displayed Set Axis Ranges and stage two displayed zoom and Options. Neither run selected a fit. [LSQ loading, input coordinates and captures](../clim-demonstrations-and-tutorial.md#lsq)

**Tic-Tac-Toe.** Maintain nine board cells, active/stopped state, user side, and terminal status. Stopped Select cycles empty → X → O → empty. Starting from a terminal board clears it. For other edited boards O moves if X outnumbers O, otherwise X moves. During play accept a user move only in an empty cell, then evaluate terminal status and make a program response when due. A terminal user move or the reply to a user move restores the stopped bindings. There is a distinct opening edge case. Starting play first enables playing-state commands and can immediately make a program move. The start routine does not recheck for a terminal result after that move. Compare the resulting diagnosis and enabled commands independently. For the program, prefer immediate win, block, fork, then fork defense, center, then the first available corner. Preserve the source's random choice among accumulated candidates where used. An edited position can exhaust the fallback candidates. Its resulting condition remains unverified.

**Test Suite.** Register the six visual test groups (27 graphics, 6 redisplay, 5 output recording, 16 formatted output, 4 presentations and 11 menus/dialogs). Add a Benchmarks group and Exit. On selecting a test, replace the caption, clear the display pane, and run the named body against that pane. A test that accepts input can remain in its own loop. A presented form in command context can be selected for evaluation. Use a harmless literal in that fixture. The separate Benchmarks group has 39 individual leaves plus three management commands. Individual invocation requests ordinary timing. Batch invocation calls the benchmark functions in registration order in careful mode, gathering name/time pairs. With a destination, write descriptive comment lines followed by the printed list. Generate Report consumes labeled inputs and formats a comparison. Numerical timings depend on the environment.

### Least-squares coefficients and failure state

Both LSQ stages store coefficients in **descending powers**, with the constant
last. The mapper supplies the dependent coordinate first. It visits every real
point when building the normal equations and again when computing the displayed
“Correlation”. Axis limits govern drawing. A real point outside those limits
still contributes to the fit. Stage two keeps its incomplete table rows in a
separate list.

For the supplied polynomial bases, which all include a constant, the displayed
statistic is the sum of squared fitted deviations from the observed mean divided
by the sum of squared observed deviations from that mean. A descending line
can therefore report +1. The code computes the ratio from accumulated sums
without clamping it to 1. Constant dependent coordinates give a zero denominator
even when the coefficient solve has succeeded.

**Host execution, 2026-12-06.** In a fresh SBCL 2.6.8 process for each stage,
read the four numerical definitions from `solve-lower-tri` through
`general-linear-regression`, removing the embedded editor style escapes.
Supply the points in the listed order and a 25-element coefficient vector with
a fill pointer, as allocated by the frame. Both source revisions gave the
following results. The numbers shown are rounded except for the explicitly
reported single-float overshoot. [Source identities](../clim-demonstrations-and-tutorial.md#artifact-identities)

| Fit and input points (X, Y) | Coefficients | Reported correlation |
| --- | --- | --- |
| Linear, (0,1), (1,3), (2,5) | 2, 1 | ≈ 1 |
| Linear, (0,5), (1,3), (2,1) | −2, 5 | ≈ 1 |
| Linear, (0,1), (1,2), (2,2) | 1/2, 7/6 | ≈ 0.75 |
| Same three points, X as a function of Y | 3/2, −3/2 | ≈ 0.75 |
| Quadratic, (−1,6), (0,3), (1,4), (2,9) | 2, −1, 3 | 1.0000007 |
| Cubic, (−2,−17), (−1,0), (0,3), (1,4), (2,15) | 2, −1, 0, 3 | ≈ 1 |

**Command ordering and failures.** A second host probe retained the original
curve classes, registrations, fit methods and printers. A synthetic frame
provided the six slots read by the fit command. A stand-in chooser returned a
selected object or NIL, and a notification hook recorded calls. On a fresh load
stage one passes Linear, Quadratic, Cubic to the chooser. Stage two passes
Cubic, Quadratic, Linear. Both stages increment the data tick before asking.
The selected curve is installed before either the count check or arithmetic.

| Action after a successful linear fit | State in both source stages on SBCL |
| --- | --- |
| Chooser returns NIL | Current curve becomes NIL. The coefficient vector and correlation retain their values. No notification. |
| Choose Cubic for three real points | The count check issues one notification and clears the curve. The previous numbers remain. |
| Fit Linear to (0,3), (1,3), (2,3) | The reused vector holds (0,3) when the correlation division signals a floating-point invalid operation. Linear remains selected and the correlation slot still holds its previous value. Calling the numerical routine with correlation disabled returns just that vector after one traversal. |
| Fit Linear to (0,1), (0,2), (0,3) | Point count passes. The first Cholesky pivot is zero. The host signals a floating-point invalid operation before the correlation traversal. The reused vector still contains the accumulated right-hand side (0,6). Linear remains selected and the old correlation survives. |

### Native Genera least-squares results

Both compiled tutorial stages returned the following values on independent cold boots of the Genera 8.5 CLIM increment. The call was to `LSQ-DEMO::GENERAL-LINEAR-REGRESSION` with a 25-element fill-pointer vector and correlation enabled. The mapper visited the listed (X,Y) pairs in order and called the consumer with Y followed by X. The linear basis was identity, unity. The quadratic basis was square, identity, unity. Coefficients appear in descending powers as printed by the guest.

| Input (X,Y) | Guest coefficients | Guest correlation |
| --- | --- | --- |
| (0,1), (1,3), (2,5) | 1.9999995, 1.0000006 | 0.9999995 |
| (0,5), (1,3), (2,1) | −1.9999994, 4.9999995 | 0.9999995 |
| (−1,6), (0,3), (1,4), (2,9), quadratic | 2.000001, −1.000001, 2.9999993 | 1.0000007 |
| (0,1), (1,1), (2,1) | −5.3312014e−8, 1.0000001 | NaN |
| (0,1), (0,2), (0,3) | NaN, NaN | NaN |

In the stock floating-point environment of this increment the two degenerate calls returned normally. The guest printed each NaN as `#<-NAN 20000000>`. Repeated X reached a different observable outcome on the host probe above. Preserve the Genera result when testing native numerical compatibility. Compare finite coefficients within 0.00001 and check each NaN separately. For an interactive Fit Curve test, record chooser order, current curve, data tick, coefficient vector and fill pointer, and correlation before and after selection. Capture the displayed equation for a finite fit and any condition, restart or redisplay when the arithmetic returns NaN.

Session `stock-bin-byte-20261206` used a fresh CLIM increment (30,720,000 bytes, base and private SHA-256 `1aa7f16c3a3573b8dc4c49b16cf70e99f8884740dcc63def1b7d74175fc9f829`) on the stock parent. Log in on the private media peer without an init file, disable More processing, load only the selected `least-squares-N.vbin`, invoke the fixtures and reopen the result file in the Listener. Generation 3 loaded stage one (40,860 bytes, SHA-256 `b4050a8f29e0745a208dcbffadd0c9075456891ee8364515f13de3c1115bdf36`). Generation 4 loaded stage two (50,616 bytes, SHA-256 `5775e73ad62a6f1ace0f1c7a23cc553fa0476fecceddb10b2ff9c5330bdab5fc`). Each wrote the same 241-byte text file, SHA-256 `f17001c73a52439734e5c8f4b349b73e1a6a52cf6bd69b1889d3fade0018ca7e`. The session records preserve the ordered inputs, Listener output captures, toolchain, sandbox and shutdown status. [Runtime provenance](../compiled-objects-qfasl-relocation-and-unfasl.md#runtime-provenance-for-the-serializer-and-tutorial-arithmetic) · [Tutorial source identities](../clim-demonstrations-and-tutorial.md#artifact-identities)

## Failure, abort and recovery

| Operation | Boundary, partial effects and restart |
| --- | --- |
| Plot file selection and overwrite | Cancel selection or decline replacement before opening the output stream. On acceptance, supersede the destination, use standard Lisp I/O syntax and write X labels, Y labels and the array in that order, each followed by a newline. An interrupted write can leave a partial file. |
| Plot load | Missing pathname yields an error notification and early return. On an existing file, read and assign the three objects sequentially. With only one well-formed object followed by EOF, the X labels have already changed when the second read fails. No transactional rollback or shape validation is specified. Test using disposable printed lists and a small numeric array. |
| Tutorial compilation | Successive puzzle modules can prompt for redefinition of PUZZLE-PIECE. In the recorded sequence, proceeding allowed stage five to run. Loading LSQ stage two over one stopped on an incompatible DELETE-DATA-POINT generic signature. Use separate cold boots for the two successful stage comparisons. |
| Selection and cancellation | A disabled translator cannot commit an application mutation. For dialogs, distinguish editor abort from frame exit. Test the shared CLIM abort path and the app's first mutation separately. Preserve any earlier committed changes in compound operations such as file loads. Modal abort during a drag or submenu is an open per-frame oracle. |
| Exit and host shutdown | Child Exit, chooser unwind, and VLM shutdown have separate outcomes. In the cited successful g2 and g8 frame runs the VLM accepted shutdown confirmation, reached cleanup and required a forced stop after a stall. Private-world SHA-256 at stop matched start. Save World and guest checkpoint status remain unknown. |

## Screenshots used in this specification

Three native-scale crops from the CLIM-increment Xvfb harness support the comparisons in this article. Each has a four-factor assessment for this scholarly use. Genera, CLIM and the depicted software belong to their respective rights holders. No endorsement is implied. The PNGs are excluded from the repository's software and content licenses.

| Asset | Purpose and nature | Amount and market effect | Record |
| --- | --- | --- | --- |
| Tutorial Puzzle 1 | Compares the four direction controls with later stages’ tile selection. | One 320 × 240 frame records the adjacent move. The controls and their position relative to the board make the routing visible. | [Image provenance](../assets/genera-screenshots/index.md#clim-tutorial-stage-one-direction-controls) · [Use review](../screenshot-publication-rights-review.md#clim-tutorial-stage-one-direction-controls) |
| Tutorial Puzzle 5 | Tests the position of the gap after one specified input. The functional numbered board and controls identify the compiled tutorial stage in context. | One 324 × 244 frame crop, g2 `0024-step`. This result cannot deliver the tutorial, its source or an interactive puzzle. | [Image provenance](../assets/genera-screenshots/index.md#clim-tutorial-puzzle-move) · [Original review](../screenshot-publication-rights-review.md#newly-enabled-applications) |
| Thinkadot | Tests the exit marker and visible diverter state against the transition contract. The functional toy diagram carries the evidence. | One 740 × 550 frame crop, g8 `0049-exercise-thinkadot`. It omits the rest of the desktop and supplies neither the simulation nor a substitute for the software or manual. | [Image provenance](../assets/genera-screenshots/index.md#thinkadot) · [Original review](../screenshot-publication-rights-review.md#additional-genera-applications) |

The linked catalog entries and session records retain the ordered actions, window geometry, raw and crop pixels and hashes, X/security and private network setup, debugger, VLM, preloads, time responder, configuration and shutdown evidence. The private media profile exposes its scoped NFS service within the isolated network. The source trees, binaries, tutorial text and raw session captures stay local.

## Conformance tests and open runtime oracles

Record release and world hash, loaded system/stage, frame and pane, logical inputs, command identity and arguments, observable before/after model and output, and any condition. Compare a fresh frame before testing reuse. Match board values and command effects independently of host font metrics. Existing observations above are the runtime baselines. The following tests also cover source requirements whose runs remain outstanding.

| Test | Fixture and action | Pass condition or discriminating result |
| --- | --- | --- |
| Load and registration | Query stock and increment, then load Demo. Compare the sorted registry and try Test Suite before and after loading the separate body. Invoke direct Puzzle twice on one manager and once with force. | Seventeen registered names plus Exit. Absent test body returns without a frame. Loaded body can be dispatched. Ordinary Puzzle invocation reuses identity and resets the board. Force replaces the cache entry. Record the chooser positioning trap separately. |
| Tutorial moves | Start each puzzle solved. In stage one choose Right then Left. In stages 2–5 select 14, then a tile diagonal to the new gap, then Reset. | Stage one moves 15 and reverses. All later stages reach bottom row 13, gap, 14, 15. Stages 2–4 accept the diagonal dispatch without mutation. Stage five rejects its translator. Compare ordinary refresh, per-cell record replacement and keyed updating with an output-record trace. |
| Demo scramble | Sample repeated scrambles and launch once more through the cached starter. | Each board contains exactly 0–15. Gap is last and inversion count of numbered tiles is even on scramble. Relaunch restores solved order. |
| Thinkadot | Reset-Left, drop through 1 twice, then Reset-Right and drop through 3. Exhaustively compare each of the three inputs for every reachable eight-bit state from the resets. | First drop flips 1 and 6, left exit. Second visits 1, 4, 6, marking left again. Right reset followed by 3 visits 3 and 8, marking right. For every case compare all eight bits and both exit flags to the successor table. |
| Shared versus local | Create two Address Book frames, add a synthetic name twice with case variations, select the entry in both, delete it using the presentation, then try menu Delete. | One shared addition, both names panes reflect deletion on redisplay. Record the surviving current-slot references separately from list membership. Menu Delete clears the invoking frame's current slot. |
| Plot exchange | Save a known rectangular numeric array with labels, decline overwrite on a second save, then load a file containing only replacement X labels. | First file reads as exactly the original three objects. Decline preserves its bytes. Truncated input signals on the second read after replacing X labels. |
| LSQ profiles | Boot each separately. Enter points on y = 2x + 1 with axes set to include them. Fit a line, then add a point. Try cubic with three real points. In stage two also add and complete a placeholder and switch layouts. | Fitted coefficients approach intercept 1 and slope 2 within chosen numeric tolerance. Point addition invalidates the curve. Insufficient data clears it. Stage-two placeholder contributes only after numeric completion. Log condition or difference at any failing step. |
| Game and workbench | On a synthetic stopped game edit an immediate winning opportunity, choose the appropriate program side and start play. Separately run string-accept, select a benign presented form, and enumerate Test and Benchmarks tables. | The opening program move takes its immediate win. Check the recorded diagnosis and the still-enabled playing-state command after that opening. Repeat with a win on a reply and check that the reply restores stopped bindings. Workbench string fixture yields integer 123 and pair 123,456. Menus contain 69 active tests and 39 individual benchmarks plus three benchmark management commands. Preserve the four Allegro-only omissions in the dossier. |
| TODO-RUNTIME-BINDINGS | On a clean loaded profile enumerate all frame tables including inherited items, symbolic and function menu items, enabled flags, translator source/destination types, testers, priority, documentation and gestures. Traverse each submenu and every following accept or dialog in every pane, stage, layout and game mode. Compare with both named inventories and the overrides here. | For each reachable leaf inject its full path and compare the chosen command, arguments, number of executions and resulting state. Exercise all port modifier combinations, repeats, numeric arguments, Help, cancellation, case aliases and an unbound neighbor per branch. Compare context-menu contents over hit, blank, disabled and overlapping presentations. Use inert effect recorders for process, print and file operations. Record discrepancies and outstanding activity-selector/Edit mappings before claiming effective binding equivalence. |

## Known unknowns and remaining closure probes

TODO-RUNTIME-FRAMES covers Bitmap Editor cell cycling after changing the palette radio, Browser class/package graphs and snapshots, Color Chooser drag versus commit, Activity Demo peer selection, Flight Planner map/log and cost editing, Graphics Demos wait interruption, Graphics Editor's background launch condition, Ico halt and palette release, Peek refresh/options, and Custom Output Records hit selection. Each has source and a comparison fixture above. No verified D59 frame capture is available here for those states. For Address Book capture an actual field edit, for CAD select an output and inspect its expression, for Listener enter a synthetic nested restart, and for Plot compare bar/pie and save/load. Thinkadot has one observed endpoint, with exhaustive transitions still pending.

TODO-RUNTIME-TUTORIAL still covers command-dispatch and output-record traces for the first four puzzle stages, legal versus diagonal hover in stage 5, LSQ frame state and equation redisplay after finite and degenerate fits, point filtering and tabular edits in each applicable layout, Tic-Tac-Toe edited starts, and the separately loaded test workbench. Runtime Help, error restarts, redraw order on abnormal exits, and precise timing remain open. These obligations apply to the named December increment and loaded modules. The earlier negative base-world result has no bearing on their attainability there.
