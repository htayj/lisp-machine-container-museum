---
type: Artifact Analysis
title: What Medley's lisp, full, and apps images can do at boot
description: Source and runtime evidence distinguishing symbol exports, resident code, desktop activation, and exercised application capabilities across lisp.sysout, full.sysout, and apps.sysout in one Linux Medley release.
tags: [medley, sysout, notecards, rooms, clos, preservation]
timestamp: 2026-12-13T05:52:00Z
---

# What Medley's lisp, full, and apps images can do at boot

In the pinned Linux x86-64 Medley release, **choose `full.sysout` for TEdit, FileBrowser, Grapher, HelpSys, and the Bitmap Editor, and choose `apps.sysout` for CLOS, the CLOS Browser, Rooms, or NoteCards.** `apps.sysout` boots with CLOS and `CLOS-browser` already usable, whereas clicking the separate **Activate Features** buttons for **Rooms** and **NoteCards** wires up desktop integration (menus, workspace backdrop, control icon, and NoteFile browser) even though their core functions are already resident in memory.

Two negative runtime checks show why symbol tables alone cannot establish application readiness:

- **Exported does not mean defined:** `lisp.sysout` exports `IL:TEDIT` without a function binding.
- **Function-bound does not mean runnable:** `lisp.sysout` binds `IL:EDITBM` and prompts to place a Bitmap Editor window, yet drops into the debugger on undefined `IL:MODERNWINDOW`—a helper supplied by `MODERNIZE` in `full.sysout`.

These findings apply strictly to fresh cold boots of [Medley release `medley-261130-635f9f8f_260319-9259716e`][release] (Medley `635f9f8f`, Maiko `9259716e`) in the museum's [private Xvfb harness](runtime.md). They do not generalize to resumed user images, manually loaded libraries, or historical Xerox Interlisp-D and Medley releases. This page is a profile-availability and application smoke-test study, not a reimplementation specification or an exhaustive input-binding inventory. For neighboring workflows on `full.sysout`, see [Medley software](software.md), [editor workflows](editor-workflows.md), [browsing and inspection](browsing-and-inspection.md), and [DInfo help workflow](help-workflow.md).

## Read the profile before reading the desktop

The preserved release archive ships a single tree of Lisp and Maiko files, from which the launcher selects one saved virtual-memory image (*sysout*). A file's presence on disk in that archive does not make its definitions resident in a given image, and loading definitions into an image does not automatically activate their desktop controls.

**Source and build staging.** Each packaged sysout layers on the previous one:

- [`LOADUP-LISP`][lisp-load] builds `lisp.sysout` with the base Lisp executive, compiler/debugger infrastructure, native Interlisp desktop, editor infrastructure, and **SEdit**.
- [`LOADUP-FULL`][full-load] builds `full.sysout` atop `lisp.sysout`, adding **TEdit**, **FileBrowser**, **Grapher**, **HelpSys**, and **`MODERNIZE`**, among other modules.
- [`LOADUP-APPS`][apps-load] builds `apps.sysout` atop `full.sysout`, loading **Rooms** and **NoteCards**, calling `CLOS::LOAD-CLOS`, and removing load-time NoteCards and legacy `BrowseClass` menu entries so startup configuration can govern them cleanly.
- [`APPS-INIT`][greet] supplies the startup-facing integration for `apps.sysout`. Consistent with [runtime evidence](runtime.md), the harness pairs `lisp` and `full` with `MEDLEYDIR-INIT.LCOM`, and pairs `apps` with `APPS-INIT.LCOM` (which invokes ordinary `MEDLEYDIR-INIT` startup alongside its right-side **Documentation** and **Activate Features** panels).

**Runtime symbol probe before optional desktop activation.** In each fresh profile, an `Exec (XCL)` probe ran `FIND-PACKAGE`, then `FIND-SYMBOL` in that package, then `FBOUNDP` on any returned symbol—without interning missing names. In the table below, *external* means exported from the named package, *internal* means present but unexported, *fbound* includes macro definitions, and *not found* means the exact symbol was absent from that package at boot (not that the release cannot load the library later).

| Witness | `lisp.sysout` | `full.sysout` | `apps.sysout` |
| --- | --- | --- | --- |
| `SEDIT:SEDIT` | External, fbound | External, fbound | External, fbound |
| `IL:EDITBM` | External, fbound; placement fails at undefined `IL:MODERNWINDOW` | External, fbound; 8×8 editor opens and accepts a cell edit | External, fbound; bitmap editing not repeated |
| `IL:TEDIT` | External, not fbound | External, fbound; opened synthetic document | External, fbound; exercised via NoteCards Text card |
| `IL:FILEBROWSER` | Not found | External, fbound | External, fbound |
| `CL:DEFCLASS`, `CL:MAKE-INSTANCE` | Neither name found in `CL` | Neither name found in `CL` | Both external, fbound, and exercised |
| `CLOS::LOAD-CLOS` | No `CLOS` package | No `CLOS` package | Internal, fbound |
| `CLOS-BROWSER:BROWSE-CLASS` | No `CLOS-BROWSER` package | No `CLOS-BROWSER` package | External, fbound; displayed synthetic class |
| `ROOMS:RESET` | No `ROOMS` package | No `ROOMS` package | External, fbound; activation creates live workspace controls |
| `IL:\|NC.BringUpNoteCardsIcon\|`, `IL:\|Apps.InitNotecards\|` | Neither name found in `IL` | Neither name found in `IL` | Both external, fbound before activation |

**Runtime contrast on `EDITBM` and `TEDIT`.** Evaluating `(il:editbm (il:bitmapcreate 8 8))` in `Exec (XCL)` prompted for window placement in both `lisp` and `full`. Placing the window in `lisp` drew an empty shell and entered the debugger reporting undefined `IL:MODERNWINDOW`; placing it in `full` opened an 8×8 pixel grid where a left press/release at `(725,302)` visibly toggled a cell. That divergence aligns directly with `LOADUP-FULL` adding `MODERNIZE` and its [window helper definition][modernize]. In the same `full` session, `(il:tedit (il:teditstring "Museum synthetic text"))` opened a TEdit window displaying `Museum synthetic text`, whereas passing the bare string `"Museum synthetic text"` directly to `IL:TEDIT` instead attempted to open a file by that name. See [Medley software](software.md) for the broader release catalog and [editor workflows](editor-workflows.md) for live SEdit commits and native TEdit `Put`/`Get` persistence.

## CLOS: available at boot

**Runtime observation.** On a fresh `apps.sysout` boot—before clicking either **Activate Features** button—evaluating these two forms in `Exec (XCL)` returned `MUSEUM-SAMPLE` and then `"synthetic"`:

```lisp
(defclass museum-sample () ((label :initarg :label :reader museum-label)))
(museum-label (make-instance 'museum-sample :label "synthetic"))
```

Holding the right mouse button on empty desktop already showed `CLOS Browse Class` in the Background Menu, while neither `Rooms` nor `NoteCards` appeared in that menu yet. In a separate `apps.sysout` workflow run (`med-apps-workflows`), evaluating `(defclass museum-sample () ())` followed by `(clos-browser:browse-class 'museum-sample)` (entered as `(clos-browser:browse-class (quote museum-sample))`) prompted for placement; a left press/release at `(736,246)` placed a `CLOS-browser` window displaying the single `MUSEUM-SAMPLE` node. That verifies the direct Lisp call rather than the background-menu entry or its package submenu; absence of Rooms or NoteCards activation at capture time is established by the ordered session input record rather than by the cropped pixels alone.

![CLOS-browser window containing one MUSEUM-SAMPLE node.](../assets/medley-screenshots/clos-browser-synthetic-class.png)

*Runtime observation, pinned `apps.sysout` (2026-12-13): the `CLOS-browser` shows the synthetic `MUSEUM-SAMPLE` class before Rooms or NoteCards activation. Interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and respective rights holders; reproduced for scholarship under U.S. fair use with no endorsement implied and excluded from repository-wide licenses ([capture provenance](../assets/medley-screenshots/index.md#clos-browser-synthetic-class); [rights review](../screenshot-publication-rights-review.md#medley-clos-browser-synthetic-class)).*

**Source and UI substrate.** `Apps.ActivateCLOS` in [`APPS-INIT`][greet] installs the `CLOS Browse Class` command in the background menu and invalidates the cached menu; it does not load CLOS itself (which `LOADUP-APPS` already loaded via `CLOS::LOAD-CLOS`). [`NEW-CLOS-BROWSER`][clos-browser] builds class nodes and delegates graph display to `WEB:BROWSE`. The graphical browser runs on Medley's native graph and window layer—**not CLIM**—and the CLOS object system and the class-browser UI are separate layers.

## Rooms: from loaded code to a live workspace

**Runtime observation.** Before activation on `apps.sysout`, `ROOMS:RESET` was bound in memory, but the right-button Background Menu did not yet list `Rooms`. In `med-apps-workflows`, a left press/release on `ROOMS` under **ACTIVATE FEATURES** at `(1120,640)` removed that activation button, printed an availability message in the Prompt Window, and replaced the bare stipple with an `Original` workspace backdrop. The separate `ROOMS` button under **DOCUMENTATION** stayed in place.

Next, evaluating three forms in `Exec (XCL)`—`(setq museum-original rooms:*current-room*)`, `(setq museum-room (rooms:make-room "Museum Test"))`, and `(rooms:go-to-room museum-room)`—created and entered a synthetic room. Its backdrop read `Museum Test`; the Prompt Window stayed visible, while the original `Exec (XCL)` and `CLOS-browser` windows disappeared from the new workspace.

To return via the interactive menu in `med-apps-workflows`, holding the right button at `(720,320)` opened the Background Menu and moving horizontally across the `Rooms` row opened the Rooms submenu with `Make Door` highlighted (`0008-rooms-choices.png`). The harness then jumped directly to `(906,226)` in a single `mouseup` without first dwelling on `Go to Room` while right-held; Medley opened `Select Room`, choosing `Original` opened `Select Button Type`, selecting `Door` and placing the door at `(750,438)` installed an `Original` door, and left-clicking that door restored the `Original` backdrop along with the earlier Exec and `CLOS-browser` windows. That earlier jump-on-release trace witnesses door installation, door-click workspace switching, and per-room window visibility inside Medley's single X11 screen—it does **not** establish `Go to Room` behavior, because its `Select Room` and `Select Button Type` prompts matched the highlighted `Make Door` leaf rather than `Go to Room`.

A dedicated follow-up discriminator (`med-rooms-t14n` / `000001-63275582f56a`, with an automated test also reproducing and reading back room state; see [Medley `apps.sysout` desktop activation and input dispatch](apps-desktop-reimplementation-specification.md#rooms)) separated the two Rooms menu paths cleanly:

- **Direct `Go to Room` switch:** Holding right at `(720,320)`, moving through the `Rooms` chevron, **explicitly dwelling on `Go to Room` (`(906,226)`) while right-held**, and releasing at that same position opened the chooser titled **`Go to room`**. Selecting `Original` switched directly back to `Original` and restored `Exec (XCL)` immediately, with no button-type prompt.
- **Explicit `Make Door` path:** Dwelling while right-held on **`Make Door`** (`(906,408)`) and releasing at that same position opened **`Select Room`** → choosing `Original` opened **`Select Button Type`** → selecting `Door` and placing it at `(750,438)` installed the door → clicking the installed door (`(790,398)`) switched back to `Original`. Reopening the cascade can anchor on its prior selection, so submenu coordinates can shift between invocations.

![Rooms submenu, from Go to Room to Make Door, with Make Door highlighted.](../assets/medley-screenshots/rooms-operations-menu.png)

*Runtime observation, pinned `apps.sysout` (2026-12-13): the Rooms submenu highlights `Make Door` inside the synthetic workspace; the crop shows menu state only, not a newly installed door or later return. Interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and respective rights holders; reproduced for scholarship under U.S. fair use with no endorsement implied and excluded from repository-wide licenses ([capture provenance](../assets/medley-screenshots/index.md#rooms-operations-menu); [rights review](../screenshot-publication-rights-review.md#medley-rooms-operations-menu)).*

**Source, manual, and UI substrate.** [`ROOMS-CORE`][rooms-core] represents each room by name, window placements, inclusions, background, and TTY process; transitions run in a Lisp process that hides and repositions native Interlisp windows and selects the receiving TTY process. `ROOMS:RESET` seeds `Pockets` and `Original`, and [`ROOMS-INTERACTIVE`][rooms-ui] wraps the `Go to Room` submenu action with `WITH-BUTTON` (switching directly unless the Copy gesture is sampled; see [the `apps.sysout` desktop specification](apps-desktop-reimplementation-specification.md#rooms) for the source-derived menu and button contract). Rooms uses native Interlisp windows and menus—**not CLIM**. The historical [*Rooms Technical Description*][rooms-manual] documents Xerox's original design, not guaranteed behavior of this Linux release; suite persistence and arbitrary multi-window layouts remain untested.

## NoteCards: activation does not create a note

**Safety of the witness.** Before activating NoteCards, create an **empty** `notefiles` directory inside the active harness generation's private `guest` directory (mapped to `/state/notefiles` inside Bubblewrap). When neither `NOTEFILESDIR` nor `MEDLEY_USERDIR` is set, that path is `APPS-INIT`'s `LOGINDIR` fallback; without an existing directory, `Apps.InitNotecards` can copy release example notefiles on first activation. This witness neither opened nor copied shipped NoteCards examples.

**Runtime observation.** A deliberate left press/release on `NOTECARDS` under **ACTIVATE FEATURES** at `(1122,589)` raised the NoteCards control icon and an empty NC FileBrowser scoped to the private `notefiles` directory, leaving the separate **DOCUMENTATION** `NOTECARDS` button untouched. Holding the left button on the icon's `NoteFile` section at `(675,66)` opened `NoteFile Ops`. Selecting the main `Create` item and typing `{DSK}<state>notefiles>museum.notefile` followed by `Return` created a synthetic NoteFile; clicking `(783,240)` placed its `museum;1` control menu. Importantly, this main `Create` item creates a **closed** NoteFile—its greyed-out card commands reflect closed-file state rather than a broken card editor. (Source also defines a `Create and Open` submenu item, not exercised here.)

Using `Exec (XCL)` to isolate open and card operations:

1. Passing the filename string directly to `(il:|NC.MakeNoteCard| 'il:|Text| "{DSK}<state>notefiles>museum.notefile" "Museum card")` returned `ARG NOT NoteFile`, confirming that card creation requires an open NoteFile object.
2. Evaluating `(setq nf (il:|NC.OpenNoteFile| "{DSK}<state>notefiles>museum.notefile"))` returned a NoteFile object and enabled the card commands.
3. Evaluating `(setq mc (il:|NC.MakeNoteCard| 'il:|Text| nf "Museum card"))` prompted for window placement; a left press/release at `(720,487)` opened a `Text` card titled `* Museum card` under the synthetic NoteFile context band, and typing `Synthetic card body.` inserted the text into the card body.
4. After capturing the edited card, `(il:|NC.CheckpointNoteFile| nf)` returned the NoteFile object and `(il:|NC.CloseNoteFile| nf nil t)` closed the file. On the host side of the generation's private state directory, the resulting synthetic NoteFile measured **41,631 bytes** (SHA-256 `82e3c060f428d57137490770576cd858ad616b0e9da0b6a264733e375b05b971`).

![Text card with synthetic museum NoteFile context, title Museum card, and the text Synthetic card body.](../assets/medley-screenshots/notecards-synthetic-card.png)

*Runtime observation, pinned `apps.sysout` (2026-12-13): a synthetic Text card shows its scratch NoteFile context, `* Museum card` title, and researcher-entered body. The `*` state precedes separate checkpoint testing; this still is not proof of save or subsequent reopening. Interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and respective rights holders; reproduced for scholarship under U.S. fair use with no endorsement implied and excluded from repository-wide licenses ([capture provenance](../assets/medley-screenshots/index.md#notecards-synthetic-card); [rights review](../screenshot-publication-rights-review.md#medley-notecards-synthetic-card)).*

**Observed boundaries (and separate Browser-card reopen status).** This single-session witness proves NoteCards activation, scratch NoteFile creation and opening, visible `Text`-card editing, and a checkpointed on-disk NoteFile within one process. It does **not** by itself prove fresh-process NoteFile reopening or card redisplay after restart, and it does not test note links, FileBoxes, other card types, or compatibility with shipped example files. A separate two-process `apps.sysout` follow-up ([Reopening a saved Medley NoteFile in a fresh process](notecards-reopen.md)) subsequently reopened a byte-identical copy of a synthetic NoteFile read-only in a fresh process, recovered its edited `Text` card body, and separately redisplayed a saved one-node `Browser` card. A further three-process `apps.sysout` follow-up ([Linked NoteCards and writable cold reopen](notecards-linked.md)) extended that check to a synthetic `FileBox`, labeled links (`FiledCard` and `MuseumLink`), a three-to-four-node `Browser`, writable cold reopen with a `Text` edit and `Browser` recompute, and read-only third-process verification with unchanged NoteFile bytes. Neither follow-up reproduced the upstream 2021 NoteCards README warning in its tested cases, but neither establishes when or whether that historical issue was fixed, and menu-only Browser setup, sub-FileBoxes, duplicate or cyclic filing, cross-file or parallel links, crash/torn-checkpoint recovery, and historical or shipped example NoteFiles remain untested (see also [Medley software](software.md#notecards-separate-source-bundled-code-separate-activation)).

**Source, artifact, and UI substrate.** `IL:SYSOUTCOMMITS` in `apps.sysout` printed Medley `635f9f8` and NoteCards `3596e76`. Four release files—[`NCINTERFACE`][nc-ui], [`NCDATABASE`][nc-db], [`NCCARDS`][nc-cards], and [`NCTEXTCARD`][nc-text]—matched the inspected NoteCards repository checkout at `3596e769bc9f8682f865d2bdec99fbd1cb5438b3` byte for byte (`cmp`). `APPS-INIT` configures NoteCards system directories so card types can load lazily. NoteCards constructs its control icons and menus with native Interlisp window properties and menus, and opens `Text` cards in TEdit—**not** a CLIM editor or presentation. The historical [*NoteCards 2.0 User's Guide*][nc-manual] documents Xerox's original interface and does not by itself prove behavior in this Linux build.

## Reproducing the observations

Before launching sessions, verify local host prerequisites and pinned artifact checksums offline with `python3 scripts/medley-computer-use.py doctor` (see [runtime evidence](runtime.md#target-profile-and-prerequisites)). Use a distinct session name for each profile and boot fresh with `python3 scripts/medley-computer-use.py start SESSION --sysout lisp` (or `--sysout full` / `--sysout apps`; `full` is the default, and the `med-apps-full` run below used the equivalent default on an earlier intermediate schema-2 harness). Take a `screenshot` to confirm the `Exec (XCL)` prompt before typing.

In `Exec (XCL)`, send each balanced Lisp form as its own `type` action; the closing `)` submitted these forms without a separate `Return`. After clicking inside `Exec (XCL)`, the exact availability probe run across all three profiles was:

```lisp
(defun ap (p n) (multiple-value-bind (s a) (if (find-package p) (find-symbol n p) (values nil :no-package)) (format t "~&~a ~a ~s ~s~%" p n a (and s (not (null (fboundp s)))))))
(progn (dolist (n (quote ("TEDIT" "FILEBROWSER" "EDITBM"))) (ap "IL" n)) (ap "SEDIT" "SEDIT") (ap "CL" "DEFCLASS") (ap "CL" "MAKE-INSTANCE"))
(progn (ap "CLOS" "LOAD-CLOS") (ap "CLOS-BROWSER" "BROWSE-CLASS") (ap "ROOMS" "RESET") (ap "IL" "NC.BringUpNoteCardsIcon") (ap "IL" "Apps.InitNotecards"))
```

**Harness input notes.** Mouse coordinates above are relative to the selected `Medley` X11 window for this exact `1222×822` layout, not universal UI bindings. Whenever an instantaneous harness `click` did not register in Medley, the working sequence was `mouse … --phase down`, a brief pause, and `mouse … --phase up` (an initial quick click on `NOTECARDS` did nothing before the deliberate hold). For cascading hold-to-open menus, moving horizontally past the submenu chevron opened the child menu; dwell on the target submenu item while the button remains held before releasing at the same position (jumping to a new coordinate in the `mouseup` call alone can dispatch the previously highlighted item, as occurred in `med-apps-workflows`). Do not conflate an XTEST `"dispatched"` outcome with guest-level acceptance. To end a run cleanly from inside Lisp, send `(IL:LOGOUT)` in a focused Exec and wait passively with `python3 scripts/medley-computer-use.py wait SESSION --timeout 15`; use `stop SESSION` only when requesting host-side termination (which is never a Lisp logout or save).

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` | 183,306,570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `lisp.sysout` | 9,193,472 | `280a4a3bde7c146f392f0726c940747711f4b8aae81816262d9a89604a060f90` |
| `full.sysout` | 11,510,272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `apps.sysout` | 13,567,488 | `ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7` |
| `MEDLEYDIR-INIT.LCOM` | 2,489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |
| `APPS-INIT.LCOM` | 10,240 | `4fc7d5834b2e9c19923e6bba038ba7442c4f0e7caf330bfe10b9c15dca0f6933` |
| Maiko `ldex` (revision `9259716e9a797fefcdb59b6418b00f434c48dc40`) | 1,285,520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |

**Runtime and schema provenance.** All four sessions ran on Linux x86-64 (kernel `7.3.0`) inside private Xvfb `1280×960×24` displays (`XTEST` advertised, `MIT-SHM` absent, no TCP listener requested, unauthenticated connections without the session cookie rejected). Captures targeted the single top-level `Medley` X11 window (ID `2097153`, screen 0, origin `(0,0)`, `1222×822`; pixel hashes cover decoded row-major RGB8 bytes without alpha), which renders Maiko's [emulated guest screen][maiko-x] rather than separate host windows. Bubblewrap `0.12.0` pre-exec launch plans configured separate user, mount, PID, IPC, network, and UTS namespaces with a read-only release tree and X11 socket and a writable generation-local `/state` directory (launch-plan provenance, not a separate kernel trace). Host toolchain: Python `3.14.8`, Xvfb `21.1.24`, Bubblewrap `0.12.0`, `xdotool` `4.20260303.1`, `xdpyinfo` `1.4.0`, ImageMagick `7.1.2-35`; per-command harness digests changed while sessions were open, so launch, input, and capture script hashes remain distinct fields in the local JSON records. Under the [profile-provenance normalization rules](runtime.md#profile-provenance-and-legacy-record-interpretation), `med-apps-workflows` recorded `sysout="apps"` with `sysout_evidence="verified-launch-plan"`, whereas the three earlier intermediate schema-2 runs (`med-apps-lisp`, `med-apps-full`, `med-apps-apps`) predate top-level `sysout_evidence` and normalize read-only to `legacy-launch-plan` from `launch_plan.source_kind` (`lisp`, `full`, `apps`).

| Session / generation | Profile & witness | Final cleanup & `lisp.virtualmem` |
| --- | --- | --- |
| `med-apps-lisp` / `000001-5aa6dd65429f` | `lisp` (`legacy-launch-plan`); symbol lookups and failing `EDITBM` (`IL:MODERNWINDOW`) | Guest `(IL:LOGOUT)`; outer launcher/Xvfb `0/0`, `forced_stop=false`, `state_may_be_incomplete=false`; private `lisp.virtualmem` 9,271,296 bytes (`d9796c4552ae5f56bce54f7b6afb757d363f8f8fe9ecf6711592628828cd18d9`) |
| `med-apps-full` / `000001-42d3f4276950` | `full` (`legacy-launch-plan`); symbol lookups, `TEDITSTRING`, and `EDITBM` cell edit | Guest `(IL:LOGOUT)`; outer launcher/Xvfb `0/0`, `forced_stop=false`, `state_may_be_incomplete=false`; private `lisp.virtualmem` 11,590,656 bytes (`37db06fddfe504fad7edf7e410243ad3d0ad105123295306f78dd839a2706c29`) |
| `med-apps-apps` / `000001-0274f51aa87a` | `apps` (`legacy-launch-plan`); symbol lookups, CLOS instance, synthetic NoteCards file, `Text` card edit, and NoteFile checkpoint/close | Host `stop` after NoteFile checkpoint and close; outer launcher/Xvfb `-15/0`, `forced_stop=true`, `wrapper_kill_escalated=false`, `state_may_be_incomplete=true`; no private `lisp.virtualmem` |
| `med-apps-workflows` / `000001-0f2ba6f57630` | `apps` (`verified-launch-plan`); `CLOS-browser` and Rooms switch/Door return | Guest `(IL:LOGOUT)`; outer launcher/Xvfb `0/0`, `forced_stop=false`, `state_may_be_incomplete=false`; private `lisp.virtualmem` 13,885,952 bytes (`e72343b7291f37c3d625d007a7faa047f26e9a03f4465d96e73d6f55658c64cc`) |

No tracked process remained live after any run, and all three read-only base sysouts retained their launch SHA-256 digests afterward. Consistent with [runtime evidence](runtime.md#host-stop-versus-guest-logout-and-saving), the outer Bubblewrap exit status is not a direct observation of Maiko's child exit status (`guest_exit.direct_status_observed=false`), and none of the three private `lisp.virtualmem` outputs was rebooted or semantically verified (`guest_save_verified=null`, `guest_persistence_verified=false`). In `med-apps-apps`, typing a logout form after closing the NoteFile did not exit because the Exec was no longer visible or the TTY owner, so passive wait timed out before host `stop`. A checkpointed NoteFile is not a saved sysout. Full capture hashes and clean `(il:logout)` provenance for the follow-up Rooms discriminator (`med-rooms-t14n` / `000001-63275582f56a`) are recorded in [Medley `apps.sysout` desktop activation and input dispatch](apps-desktop-reimplementation-specification.md#preserved-system-comparison-and-provenance).

**Selected raw capture identities.** Raw `1222×822` captures remain in the ignored local session tree and are not public links. See the [curated Medley screenshot catalog](../assets/medley-screenshots/index.md) and the [central rights review](../screenshot-publication-rights-review.md) for the three reviewed native-scale crops (`clos-browser-synthetic-class.png`, `rooms-operations-menu.png`, and `notecards-synthetic-card.png`), their four-factor fair-use basis, attribution, no-endorsement notice, and repository license exclusion. Unshown desktop captures and the paired Bitmap Editor frames remain local and have not been reviewed for publication.

| Session suffix / capture | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | --- |
| `lisp` / `0005-bitmap-placed` | `86f1b750f4d509b009050e4804f0cb379798adc1a9a6467e48113f070fa78d67` | `064e1923e49151bf5306617f3bc8bd73aa6ffe49df1e8cc06ac0ce3c1efc395f` |
| `full` / `0012-full-bitmap-edit` | `647aea145aaa2a160bdad2546cf5b74963257e9c81d49941128b1287ccaa282c` | `0cb65af50790e2ebf9dc903a087ac9026b17904bd19aa80dce6db273020f67b5` |
| `apps` / `0005-background-before` | `11f2fbff63097d0d7a2bcb14afbeea5b3161d031c95a6c46b7b2d9d35bff51b9` | `0b0fe574d3772649ab2a5bcd1fd35e72ebae48ee818c03d4d1fe3f6b876a0a95` |
| `apps` / `0008-note-activation-result` | `448bc0963646ad1ed001054dc45726434468c48b362fdd79c55d1b9054248ab8` | `27b6f7be36ed42fe60f43fb1156728854b9ff66ec8480725388e5cdc55f403e7` |
| `apps` / `0022-synthetic-card-text` | `5286680acea8b48ce0cab7285ba7eda34b5ef474b4032978cdfe9f762376d9a7` | `0e857043fc2f488a4bb2910af98a5e61833dbcb9551a13f9c08fbb9ceffa6577` |
| `workflows` / `0003-browser-placed` | `e3b750bbd3d216e7fe076bdfe7b44ddcf002afac47a0b943c75fbae2501d41c3` | `f5f73fc72170f9e42d8955b9c046f38ec935caacbddd2a4b6fc80e6e421fce0b` |
| `workflows` / `0008-rooms-choices` | `344672e61c5e7d209945dd015117e31f50f053c649dfdb6e4743a9207793a278` | `cdd178e7ff9385d01d64a72f472ee89fabcda643141e5a3c4159c7a820c01519` |
| `workflows` / `0012-door-installed` | `2b5550182e92e0dd4dea9f503fc04aeb58c6519447856887a6d79017d1ee4d4b` | `685dea49351c1853283e73e2b98917c791b69d2b555b56921313bc1ee13c455b` |
| `workflows` / `0013-original-restored` | `83b9e7771c2e120cd1912293246994d4583dd589763842e5727096fd38789373` | `721f284e6ff689b9dd704187b43757ed464ae36f78c932f6750fdbc46c9098ba` |

Last verified: 2026-12-13 (UTC).

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[lisp-load]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-LISP#L99-L116
[full-load]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-FULL#L80-L91
[apps-load]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-APPS
[greet]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/greetfiles/APPS-INIT
[modernize]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/MODERNIZE
[clos-browser]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/clos/NEW-CLOS-BROWSER
[rooms-core]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/rooms/ROOMS-CORE
[rooms-ui]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/rooms/ROOMS-INTERACTIVE
[rooms-manual]: https://interlisp.org/documentation/ROOMSTECHDESC.pdf
[nc-manual]: https://interlisp.org/documentation/Notecards-User-Guide-v2.0.pdf
[nc-ui]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCINTERFACE
[nc-db]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCDATABASE
[nc-cards]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCCARDS
[nc-text]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCTEXTCARD
[maiko-x]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xlspwin.c#L114-L183
