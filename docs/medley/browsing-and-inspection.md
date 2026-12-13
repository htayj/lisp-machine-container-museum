---
type: Application Dossier
title: Browsing files, inspecting Lisp objects, and editing graphs in Medley
description: Three reproducible Medley workbench stops using a disposable directory, a live association list, and an editable graph.
tags: [medley, filebrowser, inspector, grapher, preservation]
timestamp: 2026-12-13T05:14:00Z
---

# Browsing files, inspecting Lisp objects, and editing graphs in Medley

**FileBrowser lists files, Inspector opens live Lisp objects, and Grapher displays and edits nodes and links.** All three use Interlisp's native window, mouse, and menu machinery, so they feel like one workbench. In practice, their commands do different jobs—and none of them is a live definition **commit** or a document **save**.

- **Opening or refreshing another view:** FileBrowser's **Recompute** re-enumerates a private directory into its table. Inspector's **Add tag** labels a window without changing the inspected list. Grapher's **Border** draws a box around one node inside a graph view. Closing any of these windows closes only that view—never Medley, and never a save or logout.
- **Moving a live value into the Exec:** Inspector's **IT←selection** passes the selected Lisp object itself into `IL::IT`, not copied screen text. Calling `(identity il::it)` in `Exec (XCL)` receives that live value directly.
- **Commit vs. save (separate workflows):** Installing a changed Lisp definition into memory (SEdit `Done`) and writing a `.tedit` file to disk (TEdit `Put` and `Get`) are documented in [editor workflows](editor-workflows.md).

The same pinned-release run also turned up a clear limitation: FileBrowser's **See** reported an illegal font family on a synthetic plain-text file instead of opening a viewer. A dedicated follow-up ([Why Medley FileBrowser See fails on plain text](filebrowser-see.md)) isolated that error to TEdit's PDF font-component lookup against omitted PostScript metrics and verified a session-local display-only `IL::TEDIT-SEE` workaround—without fixing the **See** menu item itself or testing whether restoring those metrics alone resolves it.

| Tool | What it views | Command target | Witnessed action | Practical effect | Close behavior |
| --- | --- | --- | --- | --- | --- |
| **FileBrowser** | Snapshot of a directory pattern | Marked file row or whole listing | **Recompute** (after adding `gamma.txt`) | Refreshes the view from disk; not a live watcher | Right-hold title → **Close** closes only the browser |
| **Inspector** | Live Lisp object (`As an ALIST`) | Selected property or value cell | **IT←selection** and **Add tag** | Moves `(11)` into `IL::IT` for `Exec`; prefixes window title with `Museum:` | Right-hold title → **Close** closes only the inspector |
| **Grapher** | Editable node-and-link tree | Node picked in a modal edit step | Interior right-hold → **Border** on `ROOT` | Draws a rectangle around `ROOT` inside the graph view | Interior right-hold → **STOP** closes only the graph |

**Profile and harness notes.** These exercises target [Medley `medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e), Linux x86-64, packaged `full.sysout`, Maiko `9259716e9a797fefcdb59b6418b00f434c48dc40`. Run them through the repository's [private Xvfb harness](runtime.md), not the host desktop. Start a fresh session for each stop, wait for the **Exec (XCL)** prompt, and click it before typing a Lisp form. Forms are written on one line for the harness `type` command. Each form evaluated when its closing parenthesis arrived; **Add tag** needed a separate `Return`. For popup menus, hold the named mouse button down, move to the label, and release that button. In the harness, use separate `mouse --phase down` and `--phase up` calls with a short pause if a click does not register. In these witnesses, initial instantaneous clicks did not complete FileBrowser row selection or Inspector format selection even though XTEST reported dispatch.

## FileBrowser: make a directory listing current

**Guided stop (refresh a view).** After `start`, create a `browser-demo` directory *inside this session generation's private `guest` directory*. Inside the sandbox, that path is `/state/browser-demo`. Do not point FileBrowser at a host home directory or any real collection. Populate it with only these ASCII fixtures (`\n` denotes LF):

| File | Exact bytes as text | SHA-256 |
| --- | --- | --- |
| `alpha.txt` | `ALPHA: one\n` | `5fd709f93105e95ee2dca244f0eb3f09dc454567264ffb1ee0ef4dfa09866180` |
| `beta.txt` | `BETA: two\nextra line\n` | `c30b869c8730552c6750071408a47fc310a252910918c362de6a2c68027d704e` |
| `gamma.txt` (add after opening) | `GAMMA: three\n` | `8c8866ca41632e6cb6f66495cf54314e08c2789faeba67d07333695115a6bcbc` |

```lisp
(il:filebrowser "{DSK}/state/browser-demo/*" nil (list 440 220 600 370))
```

1. **Inspect the initial snapshot.** The window listed `alpha.txt;1` and `beta.txt;1`, one page each, under **Name**, **Pages**, **Created**, and **Author**. The counter read `Total: 2 / 2 pages`, `Deleted: 0 / 0 pages`. The title normalized the typed pattern to `{DSK}<state>browser-demo>*.*;*`; the host files themselves carry no version suffix. See [host files](host-files-reimplementation-specification.md) for the difference between a DSK pathname and a host directory entry.
2. **Select a row and inspect Sort.** Left-click `beta.txt;1` (`475,326` in the witness). A small triangle appeared next to the name. **Sort** opened a second popup on release offering **Name**, **SIZE**, **CREATIONDATE**, and **AUTHOR** for the displayed columns; click outside to dismiss it without changing the listing.
3. **Add a file and refresh with Recompute.** Add `gamma.txt` to the private directory on disk. Select the main **Recompute** item on the left side of its row (`989,418`, away from its submenu arrow). The table added `gamma.txt;1` and updated the tally to `Total: 3 / 3 pages`. **Recompute** re-enumerates the same pattern on demand; FileBrowser is not a live file watcher. No delete, expunge, load, compile, or hardcopy command was run here.

   ![FileBrowser listing alpha.txt;1, beta.txt;1, and gamma.txt;1 alongside its FB Commands strip](../assets/medley-screenshots/filebrowser-recomputed.png)

   *Runtime observation, pinned `full.sysout` (2026-12-13): **Recompute** enumerated three synthetic files (`gamma.txt;1` added) and updated the counter to `Total: 3 / 3 pages`. This does not show file deletion or claim that every **Recompute** choice was exercised. Interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and historical contributors; no affiliation or endorsement is implied, and this PNG is excluded from repository-wide software and content licenses. See [capture provenance](../assets/medley-screenshots/index.md#filebrowser-recomputed) and the [image-specific fair-use review](../screenshot-publication-rights-review.md#medley-filebrowser-recomputed-listing).*

4. **Close the browser view.** Hold right on the browser title, move to **Close**, and release. The attached prompt, table, counter, and command strip closed together. This closed only FileBrowser, not Medley.

**Manual and implementation.** Xerox's [*Lisp Library Modules*, Medley Release 1.0, “FileBrowser”](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER.TEDIT) (“Selecting Files” and “Recompute”) documents manual enumeration and left-to-replace, middle-to-add, right-to-extend selection. In the pinned source, the [FileBrowser constructor](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L480-L659) creates native `CREATEW` windows, attaches a `MENUWINDOW`, and delegates row display, hit testing, and selection to [TableBrowser](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/TABLEBROWSER#L258-L311). TableBrowser also accepts Ctrl+left and Ctrl+middle for removal, plus Ctrl+right for range extension that can include deleted rows; right in the row area behaves differently from right on the title bar. Those extra row paths were read in source, not all exercised live. The menu's `WHENSELECTEDFN` [forks a named command process](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L932-L1031) with a browser lock and an error-reporting path. Command-level state controls the Abort affordance. Deletion marks and expunging are separate operations; closing or recomputing with deletion marks can prompt about expunging, unlike this zero-mark exercise.

**Menu and the See limitation.** The [base menu](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L302-L400) lists Delete, Undelete, Copy, Rename, Hardcopy, See, Browse, Edit, Load, Compile, Expunge, Recompute, and Sort. The [THINFILES extension](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/THINFILES#L151-L158), loaded during full build according to the shipped `full.dribble`, adds the visible **Thin** item. Historically, the manual describes **See** as opening a separate viewer with controls to page and step through a selection. In the pinned command table, **See** instead calls `FB.EDITCOMMAND` with `READONLY`; [its implementation](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L1656-L1716) takes the text-editor branch when `OPENTEXTSTREAM` is defined and keeps a separate fast-view fallback. With `beta.txt;1` visibly selected, a held left click on **See** (`994,340`) produced `Failed because Illegal font family` and a `DEFAULTFONT` diagnostic in FileBrowser's prompt. That initial run established a command failure in this image and setup, not its root cause or a general claim that read-only viewing is broken. A subsequent isolation study ([Why Medley FileBrowser See fails on plain text](filebrowser-see.md)) traced that error to `TEDIT-SEE` requesting a `PDF` component via `TEDIT.FONTDEVICES` (`(DISPLAY PDF)`) when the packaged release omits `fonts/medleypostscriptfonts/`, and verified a scoped display-only `IL::TEDIT-SEE` workaround in `Exec (XCL)` without altering the **See** menu item or testing metrics restoration. This stop therefore uses **Recompute**, not **See**, as its working witness.

## Inspector: return a live selection to the Exec

**Guided stop (move a value into the Exec, then tag the view).** An association list is a list of entries whose first elements act as keys. Pass Inspector a freshly allocated list so the exercise touches no global program data:

```lisp
(il:inspect (list (list :alpha 11) (list :beta 22)) nil (il:createw (il:createregion 510 290 340 220) "Synthetic list"))
```

1. **Choose how to view the list.** Because `ASTYPE` is `nil`, Inspector opened a format popup offering **DisplayEdit**, **TtyEdit**, **Inspect**, **As a record**, and **As an ALIST**. Pick **As an ALIST** (`248,296` in the witness; popup anchor depends on the pointer). The title switched to an object rendering and the rows showed `:ALPHA (11)` and `:BETA (22)`. If `Exec` overlaps the inspector, left-click the inspector title to raise it.
2. **Move the selected value into `Exec`.** Left-click the first **value** `(11)` at `573,314`—not the key `:ALPHA`. The value inverted to mark the selection. Hold middle on the title (`670,296`) to see **ReFetch**, **IT←datum**, **IT←selection**, and **Add tag**. Choose **IT←selection**. Click `Exec` to focus it and type `(identity il::it)`. It printed `(11)`, a one-element list. That passed the live Lisp object into `IL::IT`, not copied screen text.
3. **Tag the view without mutating the object.** Hold middle on the title again, choose **Add tag**, type `Museum` at `Tag>`, and press `Return`. The title gained the prefix `Museum:`, and both rows stayed visible. Hold right on the title and release over **Close** to close only the inspector.

![Inspector window titled Museum above :ALPHA and :BETA rows with (11) highlighted](../assets/medley-screenshots/inspector-tagged-value.png)

*Runtime observation, pinned `full.sysout` (2026-12-13): Inspector tagged the synthetic list `Museum` while `(11)` remained highlighted. This still does not by itself establish `IL::IT` transfer or behavior on other inspected types. Interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and historical contributors; no affiliation or endorsement is implied, and this PNG is excluded from repository-wide software and content licenses. See [capture provenance](../assets/medley-screenshots/index.md#inspector-tagged-value) and the [image-specific fair-use review](../screenshot-publication-rights-review.md#medley-inspector-tagged-value).*

**Manual and implementation.** The [*Interlisp-D Reference Manual*, “User Input/Output Packages,” “Inspector”](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/medley-irm/25-USERIO-PACKAGES.TEDIT) documents the left-select/middle-command split, `IT`, type-specific display and edit functions, and the warning that Inspector offers no undo. The manual shows a three-argument `INSPECT`; [pinned `INSPECT`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/INSPECT#L1106-L1183) adds `TAG`, and [the current title handler](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/INSPECT#L555-L611) adds the interactive `Tag>` line reader. [`INSPECT/ALIST`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/INSPECT#L1417-L1442) treats each entry's `CAR` as key and its `CDR` as value, which explains why the displayed value is `(11)` rather than `11`. The [native item handler](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/INSPECT#L718-L828) hit-tests property and value rectangles, tracks the selection until release, and sends middle clicks inside the body to the selected item's command function; middle on the border or title runs the title menu instead. Property and value commands receive different arguments. The default property menu includes **Set**, whose `Eval>` prompt reads and evaluates a Lisp form before replacing a slot; **Set** was not used here. Selecting a cell and adding a title tag are not evidence that object mutation or undo works.

## Grapher: make one node stand out

**Guided stop (edit a graph view).** Build a small tree and open an editable graph window. `LAYOUTSEXPR` uses each list's first element as a label and the remaining elements as children; an atom becomes a leaf. The final `t` enables editing, while the two `nil` arguments leave ordinary left and middle node callbacks unset:

```lisp
(il:showgraph (il:layoutsexpr '(root (left leaf) right)) (il:createw (il:createregion 575 300 350 220) "Synthetic tree") nil nil t t)
```

1. **Check the rendered tree.** **Synthetic tree** connected `ROOT` to `RIGHT` above and `LEFT` below, with `LEFT` connected to `LEAF`. The vertical sibling order differed from the input list order. This verifies the tree's connectivity, not a general layout-order contract.
2. **Apply Border to one node.** Hold right inside the white graph interior (for example, `680,360`), move to **Border** (shown with a toggle marker), and release. The prompt window asked for a node. Hold and release left on `ROOT` (`597,315`). A small rectangle framed `ROOT`; the other labels and links stayed unchanged. Picking a node for an armed **Border** operation is a modal selection, not an ordinary viewer click.

   ![Synthetic tree with boxed ROOT linked to RIGHT and LEFT, and LEAF linked below LEFT](../assets/medley-screenshots/grapher-boxed-root.png)

   *Runtime observation, pinned `full.sysout` (2026-12-13): Grapher displays the synthetic four-node tree after **Border** framed `ROOT`. No underlying Lisp object mutation is inferred from this still. Interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and historical contributors; no affiliation or endorsement is implied, and this PNG is excluded from repository-wide software and content licenses. See [capture provenance](../assets/medley-screenshots/index.md#grapher-boxed-root) and the [image-specific fair-use review](../screenshot-publication-rights-review.md#medley-grapher-boxed-root).*

3. **Close the graph with STOP.** Hold right inside the graph again, pick **STOP**, and release. The graph window closed, leaving `Exec` open. Because the popup position moved between calls, follow the label instead of a fixed screen coordinate.

**Manual and implementation.** The [*Lisp Library Modules*, Medley Release 1.15, “Grapher”](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/GRAPHER.TEDIT) documents client-supplied left and middle node callbacks and right-button editing; its `SHOWGRAPH` signature ends at `COPYBUTTONEVENTFN`. [Pinned `SHOWGRAPH`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/GRAPHER#L1854-L1886) adds `CENTERFLG` and attaches `GRAPH`, repaint, scroll, copy, and button properties to an Interlisp window. The [right-button edit handler](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/GRAPHER#L1041-L1081) passes clicks outside the interior to `DOWINDOWCOM`; inside, Ctrl+right runs `TRACKNODE` instead of opening the menu, and `STOP` closes the graph. [Ordinary left/middle selection](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/GRAPHER#L961-L1004) requires a matching callback, whereas [the modal reader used by Border](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/GRAPHER#L1576-L1600) accepts any of the three mouse buttons inside the interior and returns the node on release (only left was exercised here). The [visible edit menu](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/GRAPHER#L3093-L3120) also offers Move Node (single node, subtree, and region variants), node and link insertion and deletion, Change label, label size, Directed, Sides, and Shade. None of those other edits is needed for this stop. Selecting **Directed** in the first graph gave no clear visual change on this tree; the **Border** box is the witness, not a claim about directed edges.

## Dispatch and keyboard scope

All three tools sit on [Interlisp `WINDOW` mouse dispatch](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L540-L716), [native `MENU` windows](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/MENU#L205-L255), and the per-window properties linked above. [Maiko's X input path](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xwinman.c#L194-L235) turns X buttons 1, 2, and 3 into emulated Left, Middle, and Right state; menus and hit tests run inside Lisp, not as X widgets. None of these three is a CLIM application or uses CLIM presentation or command tables. FileBrowser also layers on TableBrowser and can call TEdit. Grapher can also embed a graph as a native image object, which is separate from the graph window exercised here.

No application-specific keyboard command table was found in the inspected window handlers. The only exercised keyboard paths were typing **Lisp forms into Exec** and typing a line at Inspector's **Add tag** prompt; neither is a global accelerator. Source code also includes prompt-owned text entry for a new FileBrowser pattern, Inspector's **Set**, and Grapher labels. Grapher's Ctrl+right and FileBrowser's Ctrl+mouse selection are pointer modifiers, not key prefixes. Contextual menu descriptions live in the source menu definitions. Modifier combinations, inherited TTY and desktop keys, Help exposure, unbound keys, destructive commands, and every submenu leaf were not exhaustively tested. This page is an evidence dossier, not an effective binding specification.

## Runtime provenance

Last verified: 2026-12-13 UTC. All three independent schema-2 generations booted from the same `full.sysout` release inputs below. The packaged `full.dribble` attributes FileBrowser, TableBrowser, THINFILES, and Grapher to the full loadup; it is a build transcript, not a runtime call trace. The `.LCOM` hashes below identify compiled files in the archive and do not prove separate post-boot loading. The live runs called functions already present in `full.sysout`.

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` | 183306570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `full.sysout` | 11510272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| Maiko `ldex` | 1285520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| `MEDLEYDIR-INIT.LCOM` | 2489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |
| `FILEBROWSER.LCOM` | 87217 | `318f3a431ba621499bf14015a55dd36f0a43198314a18818acdad3a2309a3414` |
| `TABLEBROWSER.LCOM` | 27913 | `c825f261630c9fdcf1f259a77d6800d0ce83da388c83a861007323afd9db0690` |
| `INSPECT.LCOM` | 53698 | `5cd9f0eaacf907ef25261edf1197371888e56ae92367d5e6de77e86fa4f3e87c` |
| `GRAPHER.LCOM` | 64990 | `55d707e56a63b3b215660f14128c9c458c602d81567e18394589610596159f37` |
| `THINFILES.LCOM` | 3230 | `d663ca3dcc173795377532d8a19bf13b632bb93a38693f241e47a3d1477ae6f4` |
| `full.dribble` | 8299 | `bc6d602eb730a0ede66c202e6b211c9af4306c11233f9b35ff661a34f14faea4` |

Host environment: Linux x86-64 kernel 7.3.0, Python 3.14.8, Xvfb 21.1.24 (`1280×960×24`), Bubblewrap 0.12.0, xdotool 4.20260303.1, xdpyinfo 1.4.0, ImageMagick 7.1.2-35. Exact executable identities and launcher library digests live in `run.json`. XTEST was advertised, MIT-SHM was absent, TCP listening was not requested, and cookie-free connections were rejected. Bubblewrap planned private user, mount, PID, IPC, network, and hostname namespaces with a read-only release and a writable private `/state`. All three runs targeted `Medley` X window ID `2097153`, `(0,0)` on screen 0, `1222 × 822`; captures hash both the PNG and row-major RGB8 pixels. Per-action and per-capture digests distinguish three in-flight harness revisions (`f91aa4ab84a5357a51ca2bc2c2351298c373c0f52f00f853f8ae6431e696bb09`, `480101f67aa9b77248f10eee61a4037116d575f8bd5d05ce629d2af99364fdb8`, `768b387ad29540a74a4f1b9587611bd7e6b656fa70ba1109ad5aef16f2039258`). Read each sidecar or intent for its own revision rather than assuming the launch hash matches the capture hash.

| Session and generation | Ordered input, intent sequence numbers | End UTC and close witness |
| --- | --- | --- |
| `t13b-files` / `000001-900ba0e9fb3d` | 1/3 focus/type; 5/7 initial fast row/See attempts; 9/11 held row and 13/15 held See; 17/19 Sort; 21/23/25 dismiss; host adds `gamma.txt` to the fixture; 27/29 Recompute; 31/33/35 right title → Close. | `04:42:06.129`, `0012-closed.png` |
| `t13b-inspect` / `000001-cd3a84e424fb` | 1/3 focus/type; 5 fast menu click then 7/9 held As an ALIST; 11/13 raise; 15/17/19 middle title → ReFetch; 21/23 select value; 25/27/29 middle title → IT←selection; 31/33 focus Exec, 35 read `IT`; 37/39/41 middle title → Add tag, 43 text, 45 Return; 47/49/51 right title → Close. | `04:42:15.241`, `0016-closed.png` |
| `t13b-graph` / `000001-e5f88e331c80` | 1/3 focus/type; 5/7/9 Directed attempt; 11/13/15 STOP; 17/19 reopen same form; 21/23/25 Border, 27/29 left on ROOT; 31/33/35 STOP. | `04:42:29.749`, `0012-closed.png` |

After each window closed, `stop` ended the session: outer wrapper `SIGTERM` (`-15`), Xvfb `0`, no `SIGKILL` escalation, no direct Maiko exit status observed, no live recorded processes, no private sysout, `forced_stop=true`, and `state_may_be_incomplete=true`. Base `full.sysout` kept its launch SHA-256 across all three post-run records. Closing an application window is neither a guest logout nor a save. Joined `run.json`, `actions.jsonl`, and capture sidecars record coordinates, timestamps, and dispatch results; host fixture creation occurs outside `actions.jsonl`.

**Published crops and unpublished raw witnesses.** Three narrow reviewed crops from these runs (`filebrowser-recomputed.png` from `0010-recomputed.png`, `inspector-tagged-value.png` from `0014-tagged.png`, and `grapher-boxed-root.png` from `0010-bordered.png`) are published above. All ten uncropped `1222×822` raw witnesses below—and all remaining states such as `0006-see.png`, `0008-sort-choices.png`, `0007-title-menu.png`, `0011-it-result.png`, and `0003-edit-menu.png`—intentionally remain local and unpublished unless separately reviewed and cropped (omitting the unrelated desktop logo and startup text) later.

| Witness PNG | Bytes | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | ---: | --- | --- |
| Files `0002-browser.png` | 7848 | `d59cdc33bcbf49806595aea5e7bc81e322518b2925167e4adf191ba7e5f26dcf` | `28f137257ae23ebb7360146c0ea81bea17b63e5498697414de92173b6af7ae2f` |
| Files `0006-see.png` | 7909 | `85c4cd9d77808722102925138f30ff3132169cbb9f31d01b17bb12a0e4858aa6` | `97c224345ad83cf631ce169ebb0fbb0a9c3f32c3195c32303f99deabd4c160f7` |
| Files `0008-sort-choices.png` | 7664 | `5a194ed69747f82e93e7909ed5b7de8eb662e31e747b8a8fe0667ebda0744b67` | `7cca3d1f27647bb267e75921c84a71b409907b2f5a5e0836f83a5a7cf2396363` |
| Files `0010-recomputed.png` | 7925 | `048baeae5a235c3102ada57d37942588e274a7d0e4cbf1f457c07b4d3cda096e` | `7960792d23aa8b4f3945bc3ed960990cbdd4b9857a96443ea41fc2a8de009dbc` |
| Inspector `0007-title-menu.png` | 6380 | `34f2c3e8e7d238c87e12f86e389727536a8c6c1ffcaea6ed05204af77533100a` | `ecde9aabd759f76a89241c7f8636f478e32be6f9550328296802d31ca61af460` |
| Inspector `0011-it-result.png` | 6202 | `5eb0289e171cf450418f0eda10958dca448bb6352c8379131224a98190e28a50` | `c38aa7abf94dcb5ab7723b33daf1ee129c85afcba0071cbe7005009ad463f89a` |
| Inspector `0014-tagged.png` | 6346 | `04e4ff89556a34bc50b295f7cdf345f0c9828e15e49bbc56ff05c0e7a975c8fd` | `15dca950346b4a8d68cef4e47c1db49ff6e7cdbb66fdadf1a6e7db305c7efec2` |
| Grapher `0002-tree.png` | 6191 | `997207c3570439cffacde7c9bb5b63b4f827dcb6ced1afefd4fe7aa4708f3d84` | `a43d9a4ce5b21c5fdc4416118c3c682b76c3fb226fe4d3bb81f80f405f0a2f26` |
| Grapher `0003-edit-menu.png` | 7124 | `5717307167a5162bed1f474980d4dfa331f4fcfa69f7fab042808218c9759a39` | `5de25c00232fac7709a14bf33644145b7ee6cd3841400858674d5418601e6a30` |
| Grapher `0010-bordered.png` | 6424 | `693d3373cc8b901a5a1191f0de7e1ca0814f2ba678f83dc139461bc98370d99e` | `6fc9fa16f4ce4e5c26fc2a9c45e3cde6e3852dfe98801f9bd3040b5121f4abcc` |
