---
type: Preservation Note
title: Software in the pinned Medley release
description: What boots with each Medley sysout, what requires activation or a separate load, and which historical packages are outside the release.
tags: [medley, interlisp, software, sedit, tedit, notecards, loops]
timestamp: 2026-12-12T23:35:00-05:00
---

# Software in the pinned Medley release

When you download the "full" Linux Medley release, does one image boot with every historical Xerox application ready to use? **No—the archive ships three layered `sysout` memory images, and "present in the release" does not mean "preloaded" or "already active."** SEdit enters at `lisp.sysout`, TEdit at `full.sysout`, and NoteCards at `apps.sysout`—and even there, having NoteCards code in memory is separate from activating its interface. Meanwhile, LOOPS lives in a separate repository checkout, and the historical Grammar Writer's Workbench for Lexical Functional Grammar (LFG) is neither bundled nor cleared for redistribution.

## Profile and evidence

This page examines [`medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e), specifically `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` (183,306,570 bytes, SHA-256 `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`). Under `medley/loadups/`, the archive provides three sysouts alongside their `*.dribble` build transcripts. Those transcripts are contemporary evidence of what the image builder loaded, not recordings of interactive use. The pinned [loadup scripts](https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57/scripts/loadups) and [launcher](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/medley#L573-L586) distinguish the three image choices; see the [release inventory](release-inventory.md) for the full artifact tree.

Keep four kinds of evidence distinct when reading this catalog: a file's presence in the archive, a module's appearance in an image build transcript, startup initialization, and a verified interactive test.

| Layer or stage | What it adds | Build and source evidence |
| --- | --- | --- |
| **`lisp.sysout`** | Base Lisp image: executive, compiler and debugger infrastructure, native desktop, and **SEdit** (window, command, and toplevel modules) | [`LOADUP-LISP`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-LISP#L95-L137), `lisp.dribble` |
| **`full.sysout`** | Builds on `lisp.sysout`; adds **TEdit**, **FileBrowser** (file management), **Grapher** (graph drawing), **MasterScope** (Lisp program analysis and cross-reference), and **HelpSys** | [`LOADUP-FULL`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-FULL#L82-L94), `full.dribble` |
| **`apps.sysout`** | Builds on `full.sysout`; adds **Rooms** (workspace manager), **NoteCards**, **CLOS**, and the `BUTTONS` library | [`LOADUP-APPS`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-APPS#L30-L79), `apps.dribble` |
| **Loadable library files** | Files present on disk but not named preloads in the three build transcripts—for example **DEdit**, **Lafite** mail, and **Sketch** | [`DEDIT`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/DEDIT), [`lafite/LAFITE`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/lafite/LAFITE), [`LOAD-SKETCH`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/LOAD-SKETCH) |

Two important boundaries follow from that staging:

- None of FileBrowser, Grapher, or MasterScope is another name for the Lisp executive; each is a separate tool built atop the environment.
- Loading code into `apps.sysout` does not automatically activate every user interface. [`APPS-INIT`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/greetfiles/APPS-INIT#L184-L216) separately activates features, configures NoteCards directories, and creates activation buttons when appropriate, so Rooms or NoteCards features need not be active merely because their functions sit in memory. Similarly, shipping `LAFITE` or `LOAD-SKETCH` files does not demonstrate a configured mail service or a working modern workflow.

## SEdit and TEdit edit different things

*Why does Medley have two separate editors instead of one general-purpose text editor?* Because in Interlisp, live Lisp code and formatted documents are treated as fundamentally different objects—not two modes of the same buffer.

- **SEdit edits live Lisp objects and definitions.** It is a graphical *structure editor* that operates on Lisp expressions in memory rather than plain-text source files. The native editor interface's `EDITF` resolves a function definition, and SEdit's toplevel installs `SEDIT` as the display editor. [`EDITINTERFACE`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/EDITINTERFACE#L346-L364), [`SEDIT-TOPLEVEL`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-TOPLEVEL#L54-L105), and [`SEDIT-EXPORTS`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-EXPORTS#L64-L77) separate the generic edit dispatcher from SEdit's direct API, and the historic manual chapter is [“Structure Editor”](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/medley-irm/16-SEDIT.TEDIT). `SEDIT-WINDOW` registers its own input and repaint functions using native Interlisp window properties—not a CLIM frame.
- **TEdit edits text with document formatting.** The [*Interactive Programming Tools* manual](https://interlisp.org/documentation/2021-interlisp-book-3.pdf) (§§1.2–1.3) documents its invocation alongside its text, selection, and piece objects. The pinned [`TEDIT` entry point](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT#L197-L255) accepts a text or stream plus optional window, selection, and properties, delegating the text-stream work; its [window module](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-WINDOW#L424-L509) connects that document-facing state to native windows and their properties.

Neither editor is a display mode of the other, and neither depends on CLIM on the inspected paths. See [the CLIM boundary](history-and-architecture.md#the-clim-boundary).

### Editor launch probes

To verify both editors in action without conflating source reading with runtime behavior, the museum ran two isolated probes on `full.sysout`:

1. **Opening a live function in SEdit (`full.sysout`).** In `Exec (XCL)`, type `(defun museum-editor-probe (x) (+ x 42))`, press Return, then type `(progn (il:editmode 'il:display) (il:editf museum-editor-probe))` and press Return. Because no window region was supplied or available for reuse, SEdit waited for the user to sweep out a rectangle on the desktop—matching the fallback in [`GET-WINDOW-REGION`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-TOPLEVEL#L122-L137). In the recorded input trace, an initial left-button down at `(560,219)` and up at `(1050,465)` did not open the editor; moving to `(620,250)`, holding left down, moving to `(1110,550)`, and releasing opened `SEdit MUSEUM-EDITOR-PROBE Package: XCL-USER` displaying the function definition. These are X11 window-relative coordinates for this capture, not a prescribed editor size. No function edit or commit was tested.

   ![SEdit title identifies the function and its package above a two-line Lisp definition](../assets/medley-screenshots/sedit-definition.png)

   *Runtime observation, `full.sysout`, SEdit: the displayed object is the museum's disposable Lisp function; no edit or commit is shown.*

2. **Opening a scratch document in TEdit (separate `full.sysout` session).** In `Exec (XCL)`, type `(il:tedit nil (il:createw (il:createregion 580 120 520 350) "Museum TEdit"))`. Passing `NIL` for the text avoids accidentally treating a string argument as a filename, a boundary explicitly called out in the pinned `TEDIT` source. The closing parenthesis submitted the form without Return, the executive printed a TEdit process handle, and the status line switched to `Tty TEdit`. Typing `Museum text probe` without a pointer click inserted the text and prefixed the window title with `*`. No save, reopen, or rich-text interaction was tested.

   ![TEdit title has a leading asterisk above the inserted words Museum text probe](../assets/medley-screenshots/tedit-scratch-text.png)

   *Runtime observation, `full.sysout`, TEdit: the scratch document contains the museum's typed text; no save is shown.*

The unscaled details above show only what the comparison needs. Interface attribution: Xerox, Venue, and Medley Interlisp contributors as applicable; no affiliation or endorsement is implied. The [asset records](../assets/medley-screenshots/index.md#editor-details) give crop provenance and license exclusions, and the [image-specific review](../screenshot-publication-rights-review.md#medley-sedit-definition-and-tedit-scratch-text) documents the limited fair-use basis.

**Probe environment and provenance:** Both runs used a dedicated Xvfb display (`1280×960×24`, MIT-SHM not advertised, XTEST available) and captured the `Medley` window (`1222×822`). Launcher preflight recorded a Bubblewrap 0.12.0 launch plan with user, mount, PID, IPC, network, and UTS isolation, a read-only release, and a writable private state directory; these editor probes did not separately trace namespace operations. Both sessions ended by forced host stop rather than guest logout: the harness sent SIGTERM to the launcher (return `-15`) and Xvfb (return `0`) with no wrapper SIGKILL escalation, the guest's own terminating signal is not known, `state_may_be_incomplete` was true, and no private sysout was produced.

- Shared inputs: read-only base `full.sysout` (11,510,272 bytes, SHA-256 `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b`); Maiko `ldex` (1,285,520 bytes, SHA-256 `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc`); launcher SHA-256 `00f6ae23df9baabd99ccd54b79fde64dfe4281181eae497779e17d5b1edd4878`.
- SEdit probe: session `med-editors-probe`, generation `000001-711e5b87ebcc`, capture `0005-sedit-sweep.png`; PNG SHA-256 `e91fb212c7e298ddd50db65cd033042a4a2c61a5ab44914a6bcb31a82d1ec9ce`, RGB8 pixel SHA-256 `da5a2780acf0e5e00ab6e289752b031f7f256c933146885ece12f5020bb514c0`; launch-time harness SHA-256 `3ee991de308b6e64e4b95f7a1265358ca0c379a8a5149a70547a05d3aedda48e`.
- TEdit probe: session `med-editors-tedit`, generation `000001-97d8a4e36fff`, capture `0002-tedit-inserted.png`; PNG SHA-256 `658fc71336021e7015c2a664b317cda44b4a9c06ef22e2050a81b807fadc544a`, RGB8 pixel SHA-256 `3ecd5c9acaab991d3bc322b074c32c86b4d07d62b196cf262d7de27ec356d01b`; launch-time harness SHA-256 `21bfc6ce418a0e91e31a4ebc3dacc81653252cbb7d7e22e815438b3369ee612f`.

## NoteCards: separate source, bundled code, separate activation

*What is NoteCards, and is it ready to use inside `apps.sysout`?*

Historically, NoteCards was Xerox's hypertext and idea-structuring environment: users organized material into typed cards connected by labeled links, grouped cards in FileBoxes, and viewed network structure through Browser cards. Those are historical design claims from Halasz, Moran, and Trigg's [*NoteCards in a Nutshell*](https://doi.org/10.1145/30851.30859) (1987) and the [NoteCards 2.0 user guide](https://interlisp.org/documentation/Notecards-User-Guide-v2.0.pdf), not a report of opening or editing a shipped notefile in this release.

**Where the bundled code comes from:** The release workflow [checks out NoteCards from its own repository](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/.github/workflows/buildLoadup.yml#L204-L214). `apps.dribble` records `NOTECARDS 3596e76`, and the bundled `notecards/` tree compared byte-for-byte equal under `diff -qr -x .git` to the [independent NoteCards commit `3596e769bc9f8682f865d2bdec99fbd1cb5438b3`](https://github.com/Interlisp/notecards/tree/3596e769bc9f8682f865d2bdec99fbd1cb5438b3). Keep three boundaries clear:

- This commit is not the Medley repository's source revision, nor is it an assertion that the bundled restoration matches an untouched Xerox NoteCards 2.0 release.
- The pinned [upstream README](https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/README.md) identifies a variant received from Arun Welch in May 2021 and mentions a Browser-card reopening problem observed in its **2021** test (which may or may not apply to the current kit).
- Inclusion in the release archive is not by itself a separate redistribution license for this subtree or its examples.

**How activation and UI work:** During loadup, the build loads [`NOTECARDS`](https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NOTECARDS) and removes its original desktop menu entry. Separately, [`Apps.InitNotecards`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/greetfiles/APPS-INIT#L38-L94) sets up the activation path, brings up the control icon, and reinstalls a menu entry when needed; its examples-copy path should only be exercised inside a disposable session. At the UI layer, [`NCINTERFACE`](https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCINTERFACE) builds the icon and window menus, [`NCTEXTCARD`](https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCTEXTCARD) invokes TEdit when opening text-card windows, and [`NCBROWSERCARD`](https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCBROWSERCARD) relies on native window properties and Grapher redisplay. These are direct dependencies on the Interlisp desktop and editor—not CLIM presentations or frames.

**Runtime TODO:** activate NoteCards in `apps.sysout`, then independently test a scratch note and a saved Browser-card reopen. No such operation is asserted here.

## LOOPS and the Grammar Writer's Workbench are outside the profile

Two famous Xerox Interlisp systems sit outside this pinned release for different reasons:

- **LOOPS (separate repository, not bundled):** LOOPS is Xerox's historical multiparadigm programming system, combining a class/message system with access-oriented behavior. It was not part of the inspected archive and lives in the [separate `Interlisp/loops` checkout at `8508dd0`](https://github.com/Interlisp/loops/tree/8508dd0d9af4b237c4f18c05d6655fefc621dfa3). Its [`LOADLOOPS`](https://github.com/Interlisp/loops/blob/8508dd0d9af4b237c4f18c05d6655fefc621dfa3/system/LOADLOOPS) is an add-on loader rather than a command supplied by CLOS, and its class browser in [`LOOPSBROWSE`](https://github.com/Interlisp/loops/blob/8508dd0d9af4b237c4f18c05d6655fefc621dfa3/system/LOOPSBROWSE) uses the native Interlisp window and menu machinery. The [upstream README](https://github.com/Interlisp/loops/blob/8508dd0d9af4b237c4f18c05d6655fefc621dfa3/README.md) distinguishes loading compiled files from attempting a source-first load, notes executive and package caveats, and flags unresolved work on Truckin', a separate demonstration. **Runtime TODO:** test the documented compiled loader and class browser in a separate session. No working load, browser or Truckin' run is claimed here.
- **Grammar Writer's Workbench for Lexical Functional Grammar (LFG) (historical, license-restricted):** This was a separate linguistic application, not a Medley built-in. The [archived PARC product page](https://web.archive.org/web/20020402103822id_/http://www.parc.xerox.com:80/istl/groups/nltt/medley/) and [museum artifact record](../lisp-machine-preservation-web.md) identify the surviving historic `lfg.sysout`. PARC's [separate archived license](https://web.archive.org/web/20170706013703id_/ftp://ftp.parc.xerox.com/pub/lfg/license.txt) governs its object code and documentation, places conditions on use and copying, and restricts redistribution and reverse engineering. The modern release does not include it; this museum profile does not package, launch, or reverse engineer it, and makes no claim about its effective UI or parser behavior.

Last verified: 2026-12-12.
