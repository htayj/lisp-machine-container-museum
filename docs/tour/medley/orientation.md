---
type: Guided Tour
title: Finding your way around Medley Interlisp
description: Beginner orientation to the Medley desktop on Maiko, mouse menus, guest TTY ownership, X11 key mapping, Exec (XCL), editors, lifelines, and saving vs. stopping.
tags: [medley, interlisp, maiko, tour, manual, navigation, menus, exec]
timestamp: 2026-12-13T00:22:00-05:00
---

# Finding your way around Medley Interlisp

The quickest way to settle into Medley is to stop expecting your Linux window manager to run the show. Unlike CADR's near-full-screen TV windows or Genera's activities and Command Processor, Medley draws an entire Xerox-style overlapping bitmap desktop inside **one** Linux X11 window titled **Medley**. Every window, popup menu, editor, and Lisp prompt lives inside one running memory image (a *sysout*) executed by the **Maiko** bytecode virtual machine.

This orientation targets one pinned profile: the Linux x86-64 release [`medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e) ([Medley `635f9f8f`](https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57), [Maiko `9259716e`](https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40) classic X11 `ldex`), cold-booted from the default `full.sysout` with `MEDLEYDIR-INIT.LCOM` inside the museum's rootless Bubblewrap sandbox. Do not assume that keys or window rules from the [CADR](../mit-cadr/orientation.md) or [Genera](../genera/orientation.md) tours apply here, and do not assume that every feature in this maintained release matches period Xerox Koto, Lyric, or Medley 2.0 software. Throughout this page, **witnessed** runtime observations are separated from **pinned source**, **build-transcript**, **manual**, and **open** details.

## Read the desktop when `full.sysout` boots

**Witnessed runtime state:** When a fresh `full.sysout` finishes booting in the museum's default `1200 × 800` drawing area (`1222 × 822` outer X window in [runtime evidence](../../medley/runtime.md)), four things appear inside the single host window:

- a stippled gray desktop background—this is Medley's own root surface, not your Linux desktop;
- a **PromptWindow** for system notices and prompts;
- a Medley logo panel;
- an open **Exec (XCL)** window showing package `XCL-USER`, readtable `XCL`, startup messages identifying `MEDLEYDIR-INIT.LCOM` and `BACKGROUND-YIELD.LCOM`, and a numbered prompt (the witness sessions started at `2>`).

**Wait for the prompt before typing.** Seeing the host `Medley` window appear only means Maiko opened its X11 window; Lisp initialization finishes once the numbered Exec prompt is visible.

**UI substrate (sourced):** Medley builds its entire desktop on Interlisp-D's native `WINDOW`/`SCREEN` layer, display streams, `MENU` and `FREEMENU`, and per-window properties (`IL:WINDOWPROP`) in [`sources/WINDOW`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW). It is **not** CLIM and **not** Symbolics Dynamic Windows ([architecture and CLIM boundary](../../medley/history-and-architecture.md#the-clim-boundary)).

Two desktop details vary by sysout and are easy to mistake if you only read screenshots or manuals:

- `WHO-LINE` is loaded during the `full.sysout` build (`full.dribble`); although [`LOADUP-FULL`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-FULL#L88-L92) closes `*WHO-LINE*` before saving the image, [`lispusers/WHO-LINE`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/WHO-LINE#L1848) registers `(INSTALL-WHO-LINE-OPTIONS)` on `AFTERSYSOUTFORMS`, so a default `full.sysout` boot displays a six-field top status strip (`Pkg`, `Rdtbl`, `Tty`, `Dir`, `VMem`, `Time`) automatically. Clicking `Rdtbl XCL` to preview and cancel `Select readtable`, closing the strip via border Right → `Close`, and restoring it with `(il::install-who-line-options)` are runtime-witnessed ([system observation](../../medley/system-observation.md#who-line-preview-a-live-setting-without-mutating-it)); avoid clicking `VMem` casually (its source callback can initiate a guest save), and modifier menus or mutating clicks remain open.
- Booting with `--sysout apps` loads [`APPS-INIT`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/greetfiles/APPS-INIT#L123-L230), which activates `CLOS Browse Class` at startup and places **ACTIVATE FEATURES** (`NOTECARDS`, `ROOMS`) and **DOCUMENTATION** buttons on the right margin ([application profiles](../../medley/application-profiles.md)). Both `lisp.sysout` and `apps.sysout` have separate boot witnesses in [application profiles](../../medley/application-profiles.md#read-the-profile-before-reading-the-desktop).

## Three mouse buttons—and why where you press matters

Interlisp-D uses three mouse buttons, traditionally called **Left** (*red*), **Middle** (*yellow*), and **Right** (*blue*), mapped from X11 buttons 1, 2, and 3 ([input and windows](../../medley/input-and-windows.md#x-pointer-to-guest-window-and-menu)).

Classic Medley menus are **press-and-hold popups**: hold the mouse button down to open the menu, slide to an item while holding, and release to invoke it. **To cancel without doing anything, slide the pointer off the menu grid before releasing** (witnessed on SEdit's menus in [input and windows](../../medley/input-and-windows.md#runtime-observations-and-reproduction)).

Because Medley dispatches pointer events by walking its own stack of Lisp windows (`WHICHW` and `WINDOW.MOUSE.HANDLER` in [`sources/WINDOW`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L510-L750); bounded `Full-menu` dispatch specified in [window menu specification](../../medley/window-menu-reimplementation-specification.md)), the **same button** does completely different things depending on what sits under the cursor:

| Gesture and location | What opens | Evidence status |
| --- | --- | --- |
| **Right-hold** on the gray desktop background | **Background menu** (`BackgroundMenuCommands`): witnessed listing `DInfo`, `FileBrowser`, `Chat`, `PS Orientation`, `Idle`, `SaveVM`, `Snap`, `Hardcopy`, `EXEC`, `PSW`, and `TEdit` | Witnessed on `full.sysout` (`med-input-t12d`) and traced to pinned sources |
| **Right-hold** on a window's title bar (or ordinary window body) | **Generic Window menu** (`WindowMenuCommands`): `Close`, `Snap`, `Paint`, `Clear`, `Bury`, `Redisplay`, `Hardcopy`, `Move`, `Shape`, `Shrink` | Sourced in [`sources/WINDOW`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L3958-L3980); witnessed on SEdit's title bar |
| **Middle-hold** on an application's title bar | **Application command menu** when the program installs one—for example SEdit's `Commands` menu, TEdit's `Put`/`Get`/`Quit` menu, or Inspector's `ReFetch`/`IT←selection`/`Add tag` menu | Witnessed on SEdit (`med-input-t12d`), TEdit ([editor workflows](../../medley/editor-workflows.md)), and Inspector ([browsing and inspection](../../medley/browsing-and-inspection.md)) |
| **Left-click** inside an inactive window | Directs keyboard ownership (**guest TTY**) to that window's process | Witnessed for `Exec (XCL)`; moving the pointer over Exec without clicking leaves TTY on TEdit ([editor workflows](../../medley/editor-workflows.md)) |

### Placing a new window

Several Medley tools do not pick a fixed spot on screen when you start them interactively. Instead, they show a placement outline or wait for a corner sweep:

- **Fixed-size placement (witnessed for `PSW`):** Choosing `PSW` from the background menu produced a ghost outline that followed the pointer until a left press-and-release committed its position (`med-input-t12d`).
- **Sweeping a region (witnessed for `SEdit`):** Launching `SEdit` without a region waited for the user to press the left button at one corner, drag to the opposite corner, and release (`med-editors-probe` in [software guide](../../medley/software.md#editor-launch-probes)).

If you drive Medley through scripted XTEST input, move the pointer *before* changing button state and hold presses briefly: Maiko's button transitions do not carry cursor coordinates into its event ring, so instantaneous synthetic clicks can miss a guest sample ([input and windows](../../medley/input-and-windows.md#x-pointer-to-guest-window-and-menu)).

## Keyboard ownership and why keycaps can mislead

**Hovering does not move keyboard focus.** Inside Medley, keystrokes go into `\SYSBUF` for whichever Lisp process currently owns the **guest TTY** ([`sources/PROC`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PROC), [`sources/LLKEY`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LLKEY)). Left-click inside **Exec (XCL)** before typing if another tool—such as TEdit or SEdit—has taken the TTY.

**Host keys are mapped once at startup, not via ordinary X text lookup (sourced + computed).** Under classic X11 (`LDEKBDTYPE=X`), Maiko's [`initkbd.c`](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/initkbd.c#L308-L502) scans your X server's keymap once against [`inc/XKeymap.h`](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/XKeymap.h#L62-L255) to assign physical X keycodes to Xerox virtual key numbers, then sends active-low up/down bit snapshots to Lisp. Four surprises follow from that design (computed from the museum's Xvfb server in [input and windows](../../medley/input-and-windows.md#concrete-x-map-for-the-witness)):

- **Guest `Meta` is not automatically Linux `Alt_L`.** On the museum's Xvfb server, `Meta_L` and `Scroll_Lock` mapped to guest Meta, `Alt_L` did *not* win the Meta slot, and `Alt_R` mapped to `Expand` (`Function,^T`).
- **Left and right Control differ.** `Control_L` mapped to guest `CTRL`, whereas `Control_R` mapped to `Function,^R`.
- **`BackSpace` and `Delete` are distinct.** `BackSpace` mapped to guest `BS` (Shift `^W`), while `Delete` mapped to `RUBOUT` (Shift `^U`).
- **Function and Help keys depend on the live X server.** On the witnessed Xvfb map, `Print` and `Help` produced different `Function` codes, and `F1` had no matched entry.

Do not memorize host keycaps across machines. Run [`scripts/inspect-medley-input.py`](../../../scripts/inspect-medley-input.py) against your running X server to compute which physical keys claim which guest numbers before relying on Meta or Function shortcuts.

## Talk to Exec (XCL)—and understand Interlisp vs. Common Lisp

Medley runs **two Lisp dialects inside the same memory image**: classic **Interlisp** (package `INTERLISP`, nickname `IL`) and **Xerox Common Lisp** (`XCL` / `COMMON-LISP`). Switching executives changes the package, readtable, and prompt rules for that window; it does not boot a second virtual machine ([history and architecture](../../medley/history-and-architecture.md#2-languages-and-interactive-executives)).

### Try your first expressions (witnessed)

1. Left-click inside **Exec (XCL)** near the numbered prompt (`2>`).
2. Type a complete parenthesized Common Lisp form such as `(+ 19 23)` or `(defun museum-label (name) (list 'exhibit name))`. **Do not press `Return`:** in `Exec (XCL)`, typing the final `)` of a complete parenthesized list submits the form immediately (witnessed in [runtime evidence](../../medley/runtime.md#run-1-boot-xcl-arithmetic-and-guest-logout-medley-logout) and traced to [`sources/CMLEXEC`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L474-L490)). Do not generalize that rule to bare atoms or non-XCL Exec types without testing them.
3. Reuse the returned Lisp object directly with `*` (primary result), `**`, `***`, or `/` (list of all returned values). Input forms shift through `-`, `+`, `++`, and `+++`; failed evaluations record the attempted form in `+` without overwriting `*` or `/`, and `(values)` returns zero values without printing a result ([XCL evaluation specification](../../medley/xcl-evaluation-reimplementation-specification.md)).
4. **Use the `IL:` prefix for Interlisp functions** while in `Exec (XCL)`—for example `(IL:LOGOUT)` or `(IL:TEDIT ...)` (both runtime-witnessed).

![Medley Exec (XCL) transcript showing prompts 2 through 5: defining museum-label, calling (museum-label 'medley) to produce (EXHIBIT MEDLEY), and evaluating (second *) to print MEDLEY.](../../assets/medley-screenshots/exec-label.png)

*Runtime observation, 2026-12-13 UTC: native-scale 325 × 98 excerpt from **Exec (XCL)** in pinned `full.sysout` demonstrating immediate list-form submission and live object reuse through `*`. Credit Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and respective rights holders. Published as [fair-use evidence](../../screenshot-publication-rights-review.md#medley-exec-define-call-and-reuse-a-value) ([tour companion reuse](../../screenshot-publication-rights-review.md#medley-guided-tour-and-atlas-reuse-of-earlier-excerpts)), without vendor endorsement and excluded from repository-wide licenses. See the [capture record](../../assets/medley-screenshots/index.md#exec-label).*

### Exec commands and other Exec profiles (sourced; selected commands witnessed)

Alongside ordinary Lisp forms, [`sources/CMLEXEC`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L1384-L1711) defines top-level executive commands including `?` (command help), `??` (show history events), `REDO`, `UNDO`, `FIX`, `USE`, `DIR`, `CONN`, `DA`, `PL`, and `PP`. The `? .` help lookup and `. ` MasterScope dot commands were witnessed in [program analysis](../../medley/program-analysis.md); other Exec commands (`REDO`, `UNDO`, `FIX`, `USE`, `DIR`) and switching between the background menu's `EXEC` profiles ([`sources/CMLEXEC`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L1329-L1338): **Xerox Common Lisp** `"XCL"`, **Common Lisp** `"LISP"`, and **Interlisp** `"INTERLISP"`, with **Old-Interlisp** `"OLD-INTERLISP-T"` / `EVALQT` nested as a subitem under **Interlisp**, plus `IL:INTERLISPMODE` in [`MEDLEYDIR-INIT`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/greetfiles/MEDLEYDIR-INIT#L82-L94)) remain unexercised at runtime. Watch out for a classic false friend: **`CLISP`** ([`docs/medley-irm/20-CLISP.TEDIT`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/medley-irm/20-CLISP.TEDIT)) is Interlisp's historical conversational/iterative syntax, *not* Common Lisp.

## Two editors: live code vs. formatted documents

In CADR and Genera, Zmacs edits both Lisp code and prose inside one buffer-and-mode editor. Medley splits those jobs across two completely separate programs ([software guide](../../medley/software.md#sedit-and-tedit-edit-different-things), [editor workflows](../../medley/editor-workflows.md)):

- **SEdit** (loaded in `lisp.sysout`, `full.sysout`, and `apps.sysout`) is a graphical **structure editor** for live Lisp definitions and expressions in memory. Safe witnessed workflow from `Exec (XCL)`: define a disposable function, open it with `(progn (il:editmode 'il:display) (il:editf <name>))` and sweep a rectangle (or call `(sedit:sedit ...)` with a fixed region). Middle-hold SEdit's title bar for SEdit's own `Commands` menu; right-hold the same title bar for the generic Window menu (`Close`, `Move`, `Shape`, etc.). Pressing `Ctrl+X` (`Done`) installs the edited definition directly into the running image, clears the leading `*` dirty marker, leaves SEdit open, and returns the TTY to `Exec`—with no source file required ([editor workflows](../../medley/editor-workflows.md#sedit-change-the-live-function-and-complete-the-edit)).
- **TEdit** (loaded in `full.sysout` and `apps.sysout`) is a **formatted document editor** for text streams and `.TEDIT` files. Safe witnessed workflow from `Exec (XCL)`: `(il:tedit nil (il:createw (il:createregion 580 120 520 350) "Scratch"))`—pass `NIL` rather than a string so TEdit opens a scratch buffer instead of treating your string as a filename. Typing inserts text and adds a leading `*` to the title bar. Middle-hold TEdit's title bar to open TEdit's command menu (`Put` writes a native `.tedit` document, `Quit` closes—confirming with `LEFT` if unsaved—and inside a second already-opened empty scratch TEdit window, `Get` loads a saved document into that stream); right-hold the title bar for the generic Window menu ([editor workflows](../../medley/editor-workflows.md#tedit-put-a-native-document-and-get-it-into-a-new-editor)).

## Core browsing tools: FileBrowser, Inspector, and Grapher

Three preloaded `full.sysout` workbench tools illustrate Medley's pointer-and-menu grammar across files, live Lisp data, and structured diagrams ([browsing and inspection](../../medley/browsing-and-inspection.md)):

- **FileBrowser** lists a directory pattern such as `(il:filebrowser "{DSK}/state/browser-demo/*" nil (list 440 220 600 370))` with an attached command strip. Listings are **manually refreshed** with **Recompute** rather than live-watched; **See** fails on plain text with `Illegal font family` (`DEFAULTFONT`) because `IL::TEDIT-SEE` requests a `PDF` font component whose PostScript metrics directory (`fonts/medleypostscriptfonts/`) is omitted from the release archive, though a scoped `LET` binding `IL::TEDIT.FONTDEVICES` to `(IL::DISPLAY)` opens a read-only `IL::TEDIT-SEE` view without repairing FileBrowser's button ([FileBrowser See analysis](../../medley/filebrowser-see.md)).
- **Inspector** opens any live Lisp object, such as `(il:inspect (list (list :alpha 11) (list :beta 22)) nil (il:createw ...))`, lets you pick a viewer (for example **As an ALIST**), left-click a field, and use Middle-title **IT←selection** to transfer that live Lisp object back into `IL::IT` for use in `Exec`—or **Add tag** to label the window without mutating the object.
- **Grapher** displays and edits node-and-link diagrams such as `(il:showgraph (il:layoutsexpr '(root (left leaf) right)) (il:createw ...) nil nil t t)`. Inside an editable graph body, Right-hold opens Grapher's own edit menu (**Border**, **Move Node**, **STOP**, and related commands) rather than the generic Window menu.

## Lifelines: help, breaking out, and watching processes

Keep the boundary between **witnessed** and **source-only** recovery tools clear when you explore:

- **Dismiss a menu without acting (witnessed):** Move off the popup menu grid before releasing the mouse button (`med-input-t12d`).
- **Close or move a stuck window (witnessed for `Close`):** Right-hold the window's title bar and select `Close`, `Bury`, `Move`, `Shape`, or `Shrink` (`sources/WINDOW`).
- **See SEdit commands (witnessed):** Middle-hold SEdit's title bar. Source ([`sources/SEDIT-COMMANDS`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-COMMANDS)) lists `C-X` (Done), `C-M-X` (Done & Close), `M-A` (Abort), `M-U` (Undo), `M-H` (Arglist), and `Esc`/`M-X` (Expand), where `M-` is *guest* Meta.
- **Consult the online manual (`DInfo` / `HelpSys`) (runtime-witnessed):** On a fresh `full.sysout` boot, both `IL:HELPSYS` and `IL:DINFO` are already bound and `IL:IRM.HOST&DIR` points to `{MEDLEY}<docs>dinfo>`. Right-hold the background and choose **DInfo**, then click to place the outline: it opens at **IRM Top** with a local graph pane, text pane, and expanded controls (`Node`, `Top`, `Parent`, `Previous`, `Next`, `Display`, `Find!`, `Lookup!`). Click **Lookup!**, type a term such as `bitblt`, and press `Return` to jump directly to the entry; in the compact view opened by `(il::irm.lookup "bitblt")`, Middle-hold the `IRM DInfo` title bar to reach **Lookup** or **Expanded Menu**. Watch for two real quirks witnessed in [help workflow](../../medley/help-workflow.md): `(il::irm.lookup "bitblt")` displays the entry while returning `NIL` in Exec, and a missing term in `Lookup:` leaves the previous entry on screen without an error message. (The generic `man` command in [`lispusers/HELPSYS`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/HELPSYS#L97-L99) remains source-backed and untested.)
- **Watch processes (`PSW`) (safe read-only inspection witnessed on `full.sysout`):** Choose `PSW` from the background menu and click to place the Process Status Window. In [system observation](../../medley/system-observation.md#psw-inspect-the-keyboard-owner-and-its-stack), `WHO?` shaded the keyboard owner (`EXEC`) without moving TTY, `BT` opened an attached `Process backtrace` pane, and Right-title `Close` dismissed the attached pane while leaving PSW intact before closing PSW. Avoid `KILL`, `BREAK`, `RESTART`, `WAKE`, `SUSPEND`, or `KBD←` on system processes; `BTV`/`BTV*`/`BTV!`, `INFO`, and stale-window refresh remain open (panel layout sourced in [`sources/PROC`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PROC#L3095-L3110)).
- **Debugger, breakpoints, trace, step, and advice (runtime-witnessed on `full.sysout`; interrupt keys sourced):** On a breakpoint installed with `(xcl:break-function '<fn>)`, Medley opens a **BREAKPOINT** window with an automatic backtrace pane beside it—Middle-hold its title bar and choose **OK** to continue, type `RETURN <expr>` + Return to supply a substitute value, or type `^` + Return to abort the call; remove with `(xcl:unbreak-function '<fn>)`. Use `(trace <fn>)`/`(untrace <fn>)` to log calls in `*Trace-Output*`, `(step <form>)` for single-key stepping (`Space`, `n`, `f` without Return), and `(xcl:advise-function ...)`/`(xcl:unadvise-function ...)` for before/around/after wrappers ([debugging and tracing](../../medley/debugging-and-tracing.md)). (Do not type unqualified `CL:BREAK` expecting Interlisp's `(IL:BREAK fn)` wrapper.) Separately, [`sources/AINTERRUPT`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/AINTERRUPT#L23-L29) binds guest `Ctrl-B` (`BREAK`), `Ctrl-D` (`RESET`), `Ctrl-E` (`ERROR`), `Ctrl-G` (`HELP`), `Ctrl-P` (`PRINTLEVEL`), and `Ctrl-T` (`CONTROL-T`), and Maiko's [`DoRing`](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xlspwin.c#L373-L386) defines C-level emergency chords (`Ctrl-Shift-NEXT` and `Ctrl-Shift-DEL`/`Ctrl-Shift-ESC` for the host `URaid` VM debugger); those interrupt and VM chords remain source-backed and unexercised here.

## Files, sysouts, saving, and safe boundaries

### `{DSK}` vs. `{UNIX}` files

Inside the museum's Bubblewrap sandbox, `/opt/medley-release` is read-only and `/state` is the single writable guest directory (`HOME`/`LOGINDIR`). Medley exposes host POSIX directories through two distinct file devices ([host-files specification](../../medley/host-files-reimplementation-specification.md)):

- **`{DSK}`** uses Interlisp version numbers (`;1`, `;2`), mapping numbered versions onto POSIX `.~n~` hard links when new versions are written.
- **`{UNIX}`** treats `;` as ordinary filename text and performs no version numbering.

### Saving cleanly vs. stopping from the host

**Do not confuse a host stop with a Lisp save.** They are completely different actions (witnessed in [runtime evidence](../../medley/runtime.md#host-stop-versus-guest-logout-and-saving)):

- **Save and exit cleanly:** Evaluate `(IL:LOGOUT)` in `Exec (XCL)`. Medley writes your live virtual memory to `/state/lisp.virtualmem` and exits cleanly (launcher status `0`). Resume that saved image later with `python3 containers/medley/desktop.py --state-dir <dir> --resume` (resumed value evaluation verified in [`containers/medley/README.md`](../../../containers/medley/README.md#verification-and-experimental-evidence)).
- **Stop without saving:** Closing the outer `Xephyr` window, pressing `Ctrl+C`, or running `scripts/medley-computer-use.py stop <session>` terminates the Bubblewrap launcher from the host (`SIGTERM`), writes no `lisp.virtualmem`, and discards unsaved Lisp memory.
- **In-session `SaveVM`:** The background menu's `SaveVM` item calls `(IL:SAVEVM)` ([`sources/WINDOW`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L3983-L3984)) to update virtual memory without exiting; it has not yet been separately runtime-probed by the museum.
- **Save definitions as source files (File Package):** To save individual Lisp definitions outside a virtual-memory snapshot, register them with `IL:ADDTOFILE`, write a symbolic source file with `(il:makefile 'il::<root>)` (quoted root symbol, not a pathname string), and reload into a fresh `full.sysout` with `IL:LOAD` ([File Package workflow](../../medley/file-package.md)).

### Sandbox and network boundaries

The museum launcher isolates Medley in private user, mount, PID, IPC, network (`--unshare-net`), and UTS namespaces ([launcher guide](../../../containers/medley/README.md#container-isolation)). Seeing **Chat**, **Hardcopy → To a printer**, or **Lafite** in a menu or on disk does **not** mean a remote host, mail server, or printer is reachable. External links in `APPS-INIT`'s documentation buttons (`ShellBrowse`) likewise assume host browser/network integration outside the sandbox.

## Where to go next

- [A first session in Medley Interlisp](guided-session.md) — linear hands-on Medley working session across the Exec, editors, workbench tools, and safe logout/resume.
- [Medley Interlisp application atlas](applications.md) — finite map of every application, diagnostic tool, and infrastructure layer, separating required, loaded, activated, and invoked status.
- [Committing a Lisp definition and reopening a TEdit document](../../medley/editor-workflows.md) — live runtime witnesses of SEdit `Done` and TEdit `Put`/`Quit`/`Get`.
- [Browsing files, inspecting Lisp objects, and editing graphs](../../medley/browsing-and-inspection.md) — live runtime witnesses of FileBrowser, Inspector, and Grapher.
- [Why Medley FileBrowser See fails on plain text](../../medley/filebrowser-see.md) — root cause of the `DEFAULTFONT` / missing PostScript font-metrics error and scoped `IL::TEDIT-SEE` read-only workaround.
- [MasterScope program analysis in Medley](../../medley/program-analysis.md) — live `. ANALYZE` / `. WHO CALLS` / `. EDIT` witnesses and SEdit vs. DEdit boundary.
- [Saving Lisp definitions with Medley's File Package](../../medley/file-package.md) — two-process `ADDTOFILE`, `WHEREIS`, `MAKEFILE`, and `IL:LOAD` round trip on `full.sysout`.
- [Observing processes and performance in Medley](../../medley/system-observation.md) — live `PSW`, Who-Line, `SPY` sampling, and the `BREAKDOWN` `BREAK0` incompatibility on `full.sysout`.
- [Debugging, tracing, stepping, and advising in Medley](../../medley/debugging-and-tracing.md) — live breakpoint, backtrace, `TRACE`, `STEP`, and `ADVISE` witnesses.
- [Optional Medley software: Sketch, Lafite, and LOOPS](../../medley/optional-software.md) — live activation checks for bundled Sketch and Lafite plus the external LOOPS class browser.
- [What Medley's lisp, full, and apps images can do at boot](../../medley/application-profiles.md) — runtime boot comparison across all three sysouts, plus live CLOS, Rooms, NoteCards, and Bitmap Editor probes.
- [Reopening a saved Medley NoteFile in a fresh process](../../medley/notecards-reopen.md) — two-process `apps.sysout` read-only reopen of a Text card and one-node Browser card.
- [Looking up the Interlisp-D Reference Manual](../../medley/help-workflow.md) — live runtime witnesses of DInfo, `IRM.LOOKUP`, and `HELPSYS` configuration guards.
- [Historical Interlisp-D and maintained Medley VM profiles](../../medley/historical-release-profiles.md) — dated profile deltas separating Koto, Lyric, Medley 1.x–2.0, D-machines, and Maiko `RELEASE=351`.
- [Comparing Lisp workstations: Medley, CADR/LM-3, and Genera](../../medley/comparing-lisp-workstations.md) — architectural comparison across window substrates, selectors, REPLs, editors, images, and host files.
- [Software in the pinned Medley release](../../medley/software.md) — `lisp`/`full`/`apps` staging, NoteCards, LOOPS, and LFG boundaries.
- [Medley startup XCL Exec input specification](../../medley/exec-input-reimplementation-specification.md) — partial startup Exec/TTYIN character-selector and interrupt lookup contract (not full command-body or alternate-mode closure).
- [Medley SEdit and TEdit input specification](../../medley/editor-input-reimplementation-specification.md) — partial startup scratch-editor 65,536-code lookup contract for SEdit and TEdit (not full command-body or chord closure).
- [Medley native window menu dispatch specification](../../medley/window-menu-reimplementation-specification.md) — partial `Full-menu` dispatch and lifecycle contract for background, `CREATEW`, idle FileBrowser, ALIST Inspector, and editable Grapher (not NoteCards/Rooms or command-body closure).
- [Medley input, window dispatch, and menu selection](../../medley/input-and-windows.md) — X11 key mapping, coordinate frames, and menu dispatch.
- [Booting and probing Medley in private Xvfb](../../medley/runtime.md) — harness commands, logout vs. host-stop witness runs, and provenance.
- [Medley coverage and evidence register](../../medley/coverage.md) — full list of verified evidence and open runtime obligations.

Last verified: 2026-12-13.
