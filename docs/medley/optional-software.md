---
type: Application Dossier
title: Optional Medley software — Sketch, Lafite, and LOOPS
description: Bounded activation checks for the bundled Sketch and Lafite libraries and the externally distributed LOOPS class browser on the pinned Medley full image.
tags: [medley, sketch, lafite, loops, interlisp]
timestamp: 2026-12-13T06:11:00Z
---

# Optional Medley software: Sketch, Lafite, and LOOPS

**Sketch can draw without its historical floppy loader; Lafite can open its front panel and empty local folder without a mail handler; LOOPS can browse classes, but only after you supply the external add-on.** Each result comes from a fresh `full.sysout` boot of the [pinned Linux x86-64 X11 release][release] inside the museum’s [private Xvfb harness](runtime.md). These are bounded activation checks for the [Medley coverage plan](coverage.md), not complete input-binding inventories or full compatibility specifications. Other sysouts and historical releases were not run for this dossier.

Across all three applications, keeping three states separate matters: **present on disk**, **loaded and registered in the desktop menu**, and **activated in a live tool window**. Sketch and Lafite ship in the release archive, yet neither is preloaded in `full.sysout`, and loading their compiled files only registers menu entries without opening an editor or mail panel. LOOPS sits outside the release archive altogether and must be copied into the session from its separate repository before anything can be loaded or registered.

## Shared session setup

Start each check from a clean boot with `python3 scripts/medley-computer-use.py start SESSION --sysout full`. Wait for **Exec (XCL)** to appear, point at it, and enter each Lisp form individually with the harness’s `type` command; the closing parenthesis submitted these forms without a separate Return.

Two native Medley behaviors govern the probes below:

- **Page holds during loading.** When **Exec (XCL)** turns solid black with inverted video while files load, output has paused at a page boundary rather than failing. Pressing Space inside that Exec advances the page and restores the white prompt; the [period Interlisp-D manual][pagehold] (§28.4.11) describes this inversion.
- **Right-button desktop menus.** Hold the right mouse button on unoccupied desktop background, move onto an item or submenu while still holding, and release on the target entry. Under the harness, split the gesture into separate `mouse --phase down` and `--phase up` calls and leave time for the guest to repaint between moves. In the recorded traces, pointer moves performed while another button was held issued button 2 up without a preceding middle-button press.

## Sketch

**Source and manual.** Sketch is an element-based drawing editor. Chapter 2 of the primary [Sketch guide][sketch-guide] covers launching from the native desktop menu and sweeping a rectangle with the left button to size a blank viewer; [chapter 3 (“Box”)][sketch-box] distinguishes a geometric box from a Text Box. On the Xerox 1186, loading Sketch could span multiple floppies, as noted in the [Medley 1.0 release notes][release-notes] (pp. 6-12–6-13). The shipped [historical `LOAD-SKETCH` file][floppy] matches that era: it is a disk-swap helper that loads older unhyphenated component names, prompts for a second floppy, and waits for the main binary to appear. We inspected `LOAD-SKETCH` in source and did not run it.

In the pinned Medley tree, [`SKETCH`][sketch-code] integrates with TEdit, registers the desktop and FileBrowser entry points, and loads `SKETCH-OPS`, `SKETCH-ELEMENTS`, `SKETCH-EDIT`, `SKETCH-OBJ`, and `SKETCH-BMELT`. In turn, [`SKETCH-OPS`][sketch-ops] loads `MATMULT` and [`SKETCH-BMELT`][sketch-bitmap] loads `SCALEBITMAP`. Sketch runs directly on Interlisp’s native display and menu machinery—not CLIM: its viewer is built with `CREATEW` and a `WINDOWPROP` button handler, while its command palette uses `MENUWINDOW` and `ATTACHWINDOW`. Integrating with TEdit does not make the Sketch viewer a TEdit window. The pinned source header is dated 2026-02-19; its `SKETCH.VERSION = 3` constant is an internal sketch-compatibility check rather than a product release number.

**Runtime.** On a fresh `full.sysout` boot, `INFILEP` found the bundled binary on disk, but `FBOUNDP` for `IL:SKETCH` returned `NIL`. Loading it directly in **Exec (XCL)** bypassed the old floppy helper:

```lisp
(il:load "{MEDLEY}/library/sketch/SKETCH.LCOM")
```

Loading registered **Sketch** in the desktop background menu without opening a viewer. After clearing page holds with Space, holding the right button on empty desktop and releasing directly on the **Sketch** parent row (not inside its submenu) armed viewer creation. Left-dragging from `(610,260)` to `(1080,645)` opened **Viewer onto a sketch** with its narrow command palette attached along the right edge. Left-clicking the plain rectangle glyph directly below **Text Box** at `(1115,347)` and dragging diagonally across the canvas from `(710,390)` to `(930,515)` left a plain outlined rectangle on release. All coordinates are relative to the recorded X11 window rather than menu or window defaults. Saving, exporting, undo, and embedding a sketch in TEdit were not tested.

![Viewer onto a sketch displaying a single plain outlined rectangle beside its attached right-hand command palette.](../assets/medley-screenshots/sketch-palette-rectangle.png)

*Runtime observation, pinned `full.sysout` (2026-12-13 UTC): the Sketch viewer displays a scratch rectangle beside its attached command palette. The still records the resulting object, not the drag gesture or an export. Medley interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and respective rights holders. Reproduced for scholarship under U.S. fair use per the [capture-specific rights review](../screenshot-publication-rights-review.md#medley-sketch-palette-and-rectangle); see [screenshot provenance and credit](../assets/medley-screenshots/index.md#sketch-palette-rectangle). No affiliation or endorsement is implied, and this PNG is excluded from repository-wide software and content licenses.*

## Lafite

**Source and manual.** The period [*User’s Guide to Lafite*][lafite-manual] (chs. 1–3) describes a display-based mail-folder reader and TEdit-backed composer whose Xerox Network Systems (NS) mail transport lives in separate service software. Whereas the manual describes Lafite Find and Mail Scavenger as optional separate loads, the maintained [`LAFITE`][lafite-code] loads both automatically alongside its browse, command, folder, send, mail, sort, and TEdit-adapter modules, declaring `TEDIT` and `ATTACHEDWINDOW` dependencies. Its global initialization registers **Mail** in the desktop menu as a separate step from turning the Lafite interface on.

At the UI layer, Lafite uses native Interlisp windows, menus, and TEdit rather than CLIM: its command window relies on `MENUWINDOW` and `WINDOWPROP`, while [`LAFITE-BROWSE`][lafite-browse] and [`LAFITE-TEDIT`][lafite-tedit] build on native windows and TEdit facilities. The pinned core source header is dated 2024-02-26; during the run, Medley loaded a newer TEdit adapter compiled 2026-06-19. Separate [NS][lafite-ns] (`LAFITE-NSMAIL`) and [Unix-mail][lafite-unix] (`LAFITE-UNIXMAIL`) handler files ship in the release but were not loaded in this check.

**Runtime.** On a fresh `full.sysout` boot, `INFILEP` found `LAFITE.LCOM` on disk while `FBOUNDP` for `IL::LAFITE` returned `NIL`. In **Exec (XCL)**:

```lisp
(il:load "{MEDLEY}/library/lafite/LAFITE.LCOM")
```

Loading installed **Mail** in the background menu without starting the mail interface. After clearing page holds, holding the right button on empty desktop, moving through **Mail** into its submenu, and releasing on **Turn Lafite on** activated the client. (**Send Mail** and **Set Lafite Mode** also appeared in that submenu and were not selected.) The resulting **Lafite** front panel displayed **No Mail Handler Loaded** above **Lafite** and the control row **Browse**, **Send Mail**, and **Quit**. A companion window titled **Browsing Active on {DSK}&lt;state&gt;** opened automatically and reported **Folder is empty.**

No local message fixture, account, credentials, recipient, or mail-service configuration was supplied, and no Get Mail, Send Mail, login, or host mail integration was attempted. The transport state observed here is specifically an **absent mail handler**, not a failed login or an unreachable server: [`LAFITE-MAIL`][lafite-status] distinguishes that message from both a known-mode-but-unselected state and mailbox or server conditions.

![Lafite front panel displaying No Mail Handler Loaded above the Lafite title bar and the Browse, Send Mail, and Quit buttons.](../assets/medley-screenshots/lafite-no-mail-handler.png)

*Runtime observation, pinned `full.sysout` (2026-12-13 UTC): the Lafite front panel reports “No Mail Handler Loaded” above `Browse`, `Send Mail`, and `Quit`. The crop verifies the displayed transport status only—not Browse, Send Mail, or mail delivery. Medley interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and respective rights holders. Reproduced for scholarship under U.S. fair use per the [capture-specific rights review](../screenshot-publication-rights-review.md#medley-lafite-unconfigured-mail-handler); see [screenshot provenance and credit](../assets/medley-screenshots/index.md#lafite-no-mail-handler). No affiliation or endorsement is implied, and this PNG is excluded from repository-wide software and content licenses.*

### Why shipped communications support differs from activation

Read-only inspection of the pinned source separates four states across Medley's communications areas ([M24 Chat and terminal clients](software-areas-and-applications.md#m24-chat-and-terminal-clients) and [M25 Lafite](software-areas-and-applications.md#m25-lafite)): **shipped module on disk**, **loaded code**, **visible UI**, and **usable transport or service**. Neither area was given a local mail fixture, host shell environment, or network peer in the museum's isolated runs, and this section records source boundaries only—not operational network or service configuration.

- **Lafite (`M25`): UI/folder load vs. separate mail handlers.** Core [`LAFITE`'s file-load list][lafite-load] loads UI, folder, browse, send, and message modules rather than mail transports. That is why activating Lafite in `full.sysout` displays **No Mail Handler Loaded** ([`LAFITE-MAIL`][lafite-status])—a missing-handler state distinct from **Mode Not Set**, mailbox contents, authentication failure, or an unreachable host—and why the empty local `{DSK}<state>` folder does not imply that any remote mailbox was polled. Separate transport modules do ship in `library/lafite/`: [`LAFITE-NSMAIL`][lafite-ns] and [`LAFITE-NEWNSMAIL`][lafite-newns] for Xerox NS mail, and [`LAFITE-UNIXMAIL`][lafite-unix-decl], which declares historical Unix-side process or TCP sending alongside mailer or local-spool receiving. Unix mail support therefore involves distinct local-spool, external-helper, and network dependencies rather than a single remote-server path; none of those handlers was loaded, configured, or tested here.
- **Chat and terminal clients (`M24`): menu registration vs. two offline boundaries.** Unlike Lafite, [`LOADUP-FULL`][loadup-full-chat] directly loads `CHAT`, `TEDIT-CHAT`, `UNIXCOMM`, and `UNIXCHAT` (with `full.dribble` also logging `DMCHAT` and `CHATTERMINAL`), and [`CHAT`][chat-menu] registers **Chat** in the native background menu (`WINDOWPROP`/`MENU` in [`CHAT` window hooks][chat-hooks], not CLIM) independently of any peer. That background-menu entry in [input and windows](input-and-windows.md#runtime-observations-and-reproduction) is the museum's only `M24` runtime witness; neither a Chat terminal window nor any error dialog was opened. In pinned source, two distinct boundaries separate registration from use: [`UNIXCHAT`][unixchat] registers `SHELL` as a **local** Maiko shell stream over `UNIXCOMM` (unavailable inside the private Bubblewrap sandbox because no ordinary host shell utilities are mounted, not because of network isolation), while remote handlers ship separately on disk—[`NSCHAT`][nschat] for Xerox NS/Courier services and historically named [`UNIXTELNET`][unixtelnet], whose pinned Maiko path wraps a shell-backed SSH client rather than a demonstrated native Telnet path. Shipping those files on disk does not establish runtime registration, connected terminal UI, or present-day service compatibility.

## LOOPS

**External dependency, source, and manual.** LOOPS is Xerox’s separate object- and access-oriented programming system—neither the release’s CLOS nor CommonLoops. The pinned Medley archive [does not bundle LOOPS](release-inventory.md#application-help-and-font-waypoints), and in a fresh `full.sysout` boot `IL::LOADLOOPS` is not bound as a function. The external checkout tested here is public [`Interlisp/loops` at `8508dd0d9af4b237c4f18c05d6655fefc621dfa3`][loops-repo] (2024-07-15), a community restoration checkout rather than commercial Xerox LOOPS 2.0 media.

In that checkout, [`LOADLOOPS`][loops-loader] sets `LoopsVersion` to `Lyric/Medley`, loads `GRAPHER` from the Medley LispUsers directories, reads the compiled `LOOPSFILES` core list by default, and conditionally loads `MEDLEY-PATCH.DFASL` when running under Medley. Section 10.1 of the checkout’s [Medley LOOPS Reference Manual][loops-manual] describes several browsers built on Grapher. In code, [`LOOPSUSERINTERFACE`][loops-menu] registers `BackgroundMenuCommands` and dispatches methods on the icon, while [`LOOPSBROWSE`][loops-browser] drives Grapher nodes, `WINDOWPROP`, and menus attached to native windows. This is LOOPS over Interlisp’s native window and menu substrate, not a CLIM browser.

**Runtime.** Copy only the pinned checkout’s tracked `system/` directory into `loops/system/` inside the disposable session’s writable guest filesystem (`/state`). The witness populated that directory with `git archive` from the pinned commit rather than bind-mounting the checkout or altering the packaged release. In **Exec (XCL)**:

```lisp
(il:cndir "{DSK}/state/loops/system/")
(il:filesload loadloops)
(il::loadloops)
```

`FILESLOAD` selected `LOADLOOPS.DFASL`, and core loading ran through `MEDLEY-PATCH.DFASL` before returning `NIL` to the prompt. Because `NIL` alone does not confirm a working load, the positive indicators were the newly registered **Loops Icon** background-menu entry and an active **Browse Class** window. Two small differences from the [upstream README][loops-readme] stood out: the README refers to the menu item as **Loops Logo** and discusses switching executives, whereas this witness remained in **Exec (XCL)** throughout installation and observed **Loops Icon**, matching the source. The README also notes caveats around source-first loading and Truckin’; neither path was attempted here.

![Loops Icon background-menu row above DInfo beside its submenu with Browse Class highlighted above Browse File.](../assets/medley-screenshots/loops-icon-browse-class.png)

*Runtime observation, pinned `full.sysout` with external LOOPS `8508dd0d` (2026-12-13 UTC): the registered background-menu row says **Loops Icon** (above `DInfo`), not the README’s **Loops Logo**, and cascades to **Browse Class** (above `Browse File`). This menu excerpt does not show command execution or the class graph. LOOPS credited to Venue & Xerox Corporation, Interlisp LOOPS restoration contributors, and respective rights holders; Medley interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and respective rights holders. Reproduced for scholarship under U.S. fair use per the [capture-specific rights review](../screenshot-publication-rights-review.md#medley-external-loops-icon-menu); see [capture provenance](../assets/medley-screenshots/index.md#loops-icon-browse-class). No affiliation or endorsement is implied, and this PNG is excluded from repository-wide software and content licenses.*

To open the browser, hold the right button on empty desktop, move into the **Loops Icon** submenu, and release on **Browse Class** before drifting farther right into that row’s own submenu. When the black Prompt Window asks for the root object, type `Object` and press Return without clicking back into Exec. Wait for the graph preview, move the pointer to where its **lower-left corner** should sit, and click the left button. Placing the preview at `(270,755)` fit the **Class browser** on screen and linked `Object` to descendants including `Class`, `Method`, `ActiveValue`, and `Window`; an earlier placement at `(615,325)` clipped both the upper and right extents. During a repeat attempt, a missed menu selection sent `Object` straight into Exec, which evaluated it as an unbound variable—so verify that the root prompt is waiting before typing. Browse File, class mutation, and alternate browsers were not tested.

Only the narrow **Loops Icon** / **Browse Class** menu junction above (`loops-icon-browse-class.png`, cropped from `0013-lower-menu.png`) is reviewed for publication; the full Class browser graph capture (`0015-graph-positioned.png`) remains held locally pending a separate review of its broader crop extent and external LOOPS display content.

## Run evidence

All three sessions ran on release `medley-261130-635f9f8f_260319-9259716e`: Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57` and Maiko [`9259716e9a797fefcdb59b6418b00f434c48dc40`][maiko]. The verified Linux x86-64 release archive is 183,306,570 bytes, SHA-256 `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`. The harness verified its launch plan and mounted the release read-only inside Bubblewrap, exposing only the private guest `/state` directory as writable and sharing neither the host desktop nor an external network namespace. Across all three probes, the shared inputs were:

- `full.sysout` (11,510,272 bytes, unchanged after every run): SHA-256 `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b`
- Maiko `ldex`: SHA-256 `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc`
- `MEDLEYDIR-INIT.LCOM`: SHA-256 `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034`

| Probe | Compiled input identity | Session / generation; terminal capture |
| --- | --- | --- |
| Sketch | `SKETCH.LCOM`, 163,633 bytes, SHA-256 `22e654c1cc521ec2b267e6761c62666783b6913834ac536e9695065b8a5d3bf8`; identical to pinned checkout | `opt-t13r-sketch` / `000001-7b990923d34e`; `0010-drawn.png` ([hashes and ordered trace](../assets/medley-screenshots/index.md#sketch-palette-rectangle)) |
| Lafite | `LAFITE.LCOM`, 47,571 bytes, SHA-256 `92c62307f68deb625fb7eb9e3b2168ea2d0aabb7fd131caf39abb6658f50bf53`; identical to pinned checkout | `opt-t13r-lafite` / `000001-762853193ad4`; `0008-turn-on.png` ([hashes and ordered trace](../assets/medley-screenshots/index.md#lafite-no-mail-handler)) |
| LOOPS | `LOADLOOPS.DFASL`, 11,554 bytes, SHA-256 `ab8626d8a8634a72db5d268dd523fc604c5fb99d2609a0ef89518199ce948a12`; the sorted `sha256sum system/*` manifest for all 46 copied files hashes to `fd49d8f9fd21d7fa31f7f041021da9106c4e7faa96b18cdf62260a465ffce8f6` (`LC_ALL=C`) | `opt-t13r-loops` / `000001-c06dc34ac6b3`; `0015-graph-positioned.png`, 1222 × 822, PNG SHA-256 `1a45dbb0ff18a684f7fed7ded6866c00390920418a85619ebb6a8afa4d07ade4`, RGB8 SHA-256 `c8db6fa06248c7a0ec456be8f957162e8ec268a6416f0ec849f7a8a03fae6a41` (published menu crop from earlier state `0013-lower-menu.png` in [screenshot provenance](../assets/medley-screenshots/index.md#loops-icon-browse-class)) |

The LOOPS capture began at `04:54:22 UTC` on `2026-12-13` from X window `2097153`, titled `Medley`, geometry 1222 × 822 at `(0,0)`. Its action sidecar records successful dispatch through intent/outcome `75/76`: initial Exec targeting and precheck (`1–4`); directory change, loader, activation, and Space inputs (`5–16`); first menu, `Object`, and placement (`17–36`); failed repeat (`37–56`); successful new menu (`57–66`), `Object` and Return (`67–70`), and final placement (`71–76`). The harness SHA-256 was `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`. Input and capture tools (Nix package versions): `xdotool` 4.20260303.1, `xdpyinfo` 1.4.0, and ImageMagick 7.1.2-35. Xvfb, Bubblewrap, launcher, tool, and library hashes are retained in each local generation’s run and capture records.

All three sessions ended through the harness’s host stop: `SIGTERM` (`-15`) to the launcher wrapper with no kill escalation, Xvfb exit `0`, no observed direct guest-exit status, `forced_stop=true`, and `state_may_be_incomplete=true`. No private `lisp.virtualmem` file was created, and no guest save or persistence was verified. Raw captures and session state remain local. **Last verified: 2026-12-13 UTC.**

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[maiko]: https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40
[pagehold]: https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/198510_Koto/3101274_Interlisp-D_Vol_3_Input_Output_Oct85.pdf
[release-notes]: https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/198809_Medley_1.0/400006_Lisp_Release_Notes_Medley_Release_1.0_Sep88.pdf
[sketch-guide]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/sketch/docs/02%20Getting%20Started.pdf
[sketch-box]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/sketch/docs/03%20Sketch%20Command%20Menu.pdf
[floppy]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/LOAD-SKETCH#L14-L37
[sketch-code]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/sketch/SKETCH
[sketch-ops]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/sketch/SKETCH-OPS#L1934
[sketch-bitmap]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/sketch/SKETCH-BMELT#L746
[lafite-manual]: https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/lafite/docs/users-guide
[lafite-code]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/lafite/LAFITE
[lafite-browse]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/lafite/LAFITE-BROWSE
[lafite-tedit]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/lafite/LAFITE-TEDIT
[lafite-status]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/lafite/LAFITE-MAIL#L732-L744
[lafite-load]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/lafite/LAFITE#L849-L857
[lafite-ns]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/lafite/LAFITE-NSMAIL
[lafite-newns]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/lafite/LAFITE-NEWNSMAIL#L805-L815
[lafite-unix]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/lafite/LAFITE-UNIXMAIL
[lafite-unix-decl]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/lafite/LAFITE-UNIXMAIL#L23-L29
[loadup-full-chat]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-FULL#L84-L88
[chat-menu]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/CHAT#L765-L809
[chat-hooks]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/CHAT#L623-L632
[unixchat]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/UNIXCHAT#L64-L96
[nschat]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/NSCHAT#L338-L381
[unixtelnet]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/UNIXTELNET#L27-L52
[loops-repo]: https://github.com/Interlisp/loops/tree/8508dd0d9af4b237c4f18c05d6655fefc621dfa3
[loops-loader]: https://github.com/Interlisp/loops/blob/8508dd0d9af4b237c4f18c05d6655fefc621dfa3/system/LOADLOOPS
[loops-manual]: https://github.com/Interlisp/loops/blob/8508dd0d9af4b237c4f18c05d6655fefc621dfa3/doc/refman/10A-BROWSER.TEDIT
[loops-menu]: https://github.com/Interlisp/loops/blob/8508dd0d9af4b237c4f18c05d6655fefc621dfa3/system/LOOPSUSERINTERFACE#L18-L54
[loops-browser]: https://github.com/Interlisp/loops/blob/8508dd0d9af4b237c4f18c05d6655fefc621dfa3/system/LOOPSBROWSE
[loops-readme]: https://github.com/Interlisp/loops/blob/8508dd0d9af4b237c4f18c05d6655fefc621dfa3/README.md
