---
type: Architecture Note
title: Medley input, window dispatch, and menu selection
description: Traces X11 input through Maiko and the Interlisp window system, with released-image observations of the background menu and SEdit.
tags: [medley, input, window-systems]
timestamp: 2026-12-13T04:35:00Z
---

# Medley input, window dispatch, and menu selection

Medley draws its entire desktop inside a single Linux X11 window. How does a keystroke find the right Lisp prompt, and how can pressing the right mouse button on the background, right on SEdit's title bar, and middle on that same title bar open three completely different menus inside the **same** host window?

**Maiko does not translate X11 key presses into text characters or route mouse clicks to individual editors.** On the classic `ldex` desktop, Maiko records low-level, Xerox-style hardware device state and hands it to the Lisp image. Medley itself decodes everything from there:

- **Keyboard input** goes to whichever Lisp process currently owns the **guest TTY** (the active keyboard consumer inside Medley—not automatically whichever window the pointer hovers over).
- **Pointer input** is routed inside Lisp by walking Medley's stack of guest windows and checking the Lisp properties attached to the window under the cursor.

## Profile and evidence

This page is a subsystem dossier, not a compatibility specification or a complete application binding inventory. It covers the classic X11 backend in Maiko [`9259716e9a797fefcdb59b6418b00f434c48dc40`][maiko] paired with Medley [`635f9f8fa16766529d24b1d09987369b2bdfcc57`][medley] and the packaged `full.sysout` from [release `medley-261130-635f9f8f_260319-9259716e`][release]. The observed guest booted with the packaged `MEDLEYDIR-INIT.LCOM` and a fresh login directory. Although the package displays a build date of December 2, 2026, the release tag and the two repository pins—not that date string—identify the selected release.

This dossier does not cover the SDL event path, the optional native multiwindow path, alternative Sun keyboard profiles, or the historic physical mouse protocol. Throughout, **source** behavior, **computed** mappings from a live X keymap, and **witnessed** runtime behavior in the released image are labeled separately.

**UI substrate:** Medley uses Interlisp's own `WINDOW`/`SCREEN` layer, display streams, `MENU` and `FREEMENU`, and Medley processes. SEdit registers `IL:WINDOWPROP` callbacks and calls Interlisp's type-ahead stream and menu APIs directly; on the inspected paths there is no CLIM application frame, presentation translator, or CLIM command table. The single host X window holds a rendered guest desktop rather than separate host windows for guest menus or panes.

## X keyboard to guest TTY

*Why doesn't X11 simply deliver characters to Medley, and why can host modifier or function keys behave differently from their keycap labels?* Because a keystroke passes through three distinct translations—first mapping host keys to virtual Xerox key numbers at startup, then queuing raw up/down bit states, and finally decoding those bits inside Lisp:

1. **Map keys once at startup (X11 keysyms to guest key numbers).** With `LDEKBDTYPE=X`, [`initkbd.c`][initkbd] builds `SUNLispKeyMap` from `XDisplayKeycodes` and `XGetKeyboardMapping`. An X *keycode* identifies a physical key, while an X *keysym* names its logical symbol (such as `Return` or `Meta_L`). Using the ordered triples `(reusable, guest key number, X keysym)` in [`XKeymap.h`][xkeymap], Maiko scans all columns of the server mapping for the first *unassigned X keycode* bearing each symbol. It skips a non-reusable guest key number if already taken; once an entry succeeds, it skips immediately consecutive alternatives for that keysym, though a later nonadjacent group can try again. The resulting table is indexed by X keycode minus seven. This is not an `XLookupString` text-input path, and the classic event loop does not rebuild the map on `MappingNotify`, so a later XKB remap will not create fresh bindings.
2. **Queue hardware-style state, not characters (X events to the event ring).** [`xwinman.c`][xwinman] receives `KeyPress` and `KeyRelease` events on `DisplayWindow`, looks up the physical keycode, and calls `kb_trans` with down or up. [`keyevent.c`][keyevent] writes active-low bits (hardware-style register bits where `0` means pressed) into keyboard registers or utility input. [`DoRing`][doring] writes a snapshot of six keyboard words and the real utility word—never a keycode, Unicode string, or pointer coordinate—into a ring buffer that advances with wraparound (leaving a new snapshot unrecorded if the ring is full). The host increments the keyboard event counter so the emulator's [interrupt path][xc] can enter `\DOBUFFEREDTRANSITIONS`. Note that the C layer also carries exceptional emergency chord paths outside the application mapping below.
3. **Decode transitions in Lisp (event ring to `\SYSBUF`).** [`LLKEY`][llkey] compares the packed words against `\LASTKEYSTATE`, calls `\DOTRANSITIONS`/`\DECODETRANSITION`, updates modifier state, and consults the active `KEYACTION` table. A fresh table starts from `\ORIGKEYACTIONS`, adds machine exceptions and optional application entries, and—because the generic X backend reports the Sun-3 device configuration—takes the `\MAIKOKEYACTIONS` branch (with the applicable Caps Lock action). Which `KEYACTION` table is active can change when guest TTY ownership moves between processes (see [`PROC`][proc]). Shift or lock picks the transition column according to flags, Control masks the resulting character code, and Meta/Font can mark it. When modifier interpretation meets a non-ASCII mapping, the decoder can check `\COMMANDKEYACTION` for the original mapping. Finally, it either records a configured interrupt or writes the character code into `\SYSBUF` for the process that currently owns the guest TTY. Hovering the pointer over another window does not by itself transfer keyboard input to it.

### Concrete X map for the witness

The X keycodes below were **computed** from an `XGetKeyboardMapping` query on generation `000002-b14038f5de35` and the pinned `XKeymap.h`. The final column lists the corresponding **source** action before per-process handling—not a runtime assertion that every key was pressed. Omitted mappings can be generated with the helper command below. Notation like `Function,^D` is Medley's encoding for a single character code, not a sequence of two key presses.

| X keycode and matched symbol | Guest number | Nominal guest action or distinction |
| --- | ---: | --- |
| 38 `A` | 21 | `a` / `A`; with guest CTRL, `^A` |
| 36 `Return` | 44 | `CR` |
| 22 `BackSpace` | 15 | `BS` / Shift `^W` |
| 119 `Delete` | 13 | `RUBOUT` / Shift `^U`; not the `DEL` key action |
| 37 `Control_L`; 105 `Control_R` | 36; 47 | Guest CTRL on the left; `Function,^R` on the right (unshifted) |
| 50 `Shift_L`; 62 `Shift_R` | 41; 60 | Separate per-side guest Shift state |
| 205 `Meta_L`; 78 `Scroll_Lock` | 31; 14 | Both update guest Meta state in this source profile |
| 64 `Alt_L`; 108 `Alt_R` | 86; 93 | `Alt_L` did not win guest number 31; `Alt_R` selects the Expand key (`Function,^T` unshifted), not guest CTRL |
| 107 `Print`; 146 `Help` | 92; 97 | `Function,^A`; `Function,A`, respectively, unshifted. Different source actions despite both being plausible Help keys |
| 111 `Up`; 113 `Left`; 114 `Right`; 116 `Down` | 82; 84; 87; 69 | Share guest keypad identities; source actions are `Meta,^`, `Meta,<`, `Meta,>`, `Meta,^J` unshifted and `8`, `4`, `6`, `2` shifted |
| 112 `Prior`; 117 `Next`; 197 `F19` | 63; 91; 90 | `Function,^D`, `Function,Bs`, `Function,^C` unshifted. The `F19` match wins guest 90 before `End` can claim it |
| 67 `F1` (no triple selected) | — | No mapped guest key in the computed table; this does **not** establish the released binary's behavior when that X keycode is delivered |

To inspect the mapping on another X server without sending input, run the checked-in [input inspection helper](../../scripts/inspect-medley-input.py) against the pinned Maiko C header. While the private X server is running, pass its `XAUTHORITY` and `--display` (or export the matching environment variables):

```sh
python3 scripts/inspect-medley-input.py "$MAIKO_SRC/inc/XKeymap.h" > xkeymap.json
```

Pass `--lib-x11` if `libX11` cannot be discovered automatically. The helper models startup assignment for modern X11 with `XK_Scroll_Lock`; `null` means unassigned by that algorithm, not a verified runtime no-op. For this witness, `XKeymap.h` had SHA-256 `8edf8e2e6fa3e1c34c1ff64216dc6c66a4582bbafc7fa29c2340cdf0a3fcb636` and the generation's full JSON replay had SHA-256 `40f4da31bd009a784a5854c433fbefef677399447673b858071aff42402492ff`. Do not treat these X keycodes as universal bindings: a different `Meta_L`, `Alt_L`, or function-key row changes which physical keys win.

## X pointer to guest window and menu

*How does a mouse click travel from X11 pixels to the right Lisp window or popup menu—and why do coordinates and button timing behave differently from ordinary desktop apps?*

**From X11 pointer events to Lisp coordinates (Source).** In [`process_Xevents`][xwinman], pointer motion on `DisplayWindow` copies the X window-local top-down pixel position plus `Visible.x/y`, minus the cursor hotspot, into the emulator's mouse/cursor words. A button event changes utility bits and snapshots state—it does **not** copy the button event's own `x/y` into the ring. X buttons 1, 2, and 3 map to guest left, middle, and right (traditionally named *red*, *yellow*, and *blue* in Interlisp). On this X backend, buttons 4–7 feed keyset bits rather than a universal guest scroll-wheel gesture, and the outer Maiko scroll bar's event cases are separate from guest window scroll bars.

Inside Lisp, [`LLKEY`][llkey]'s `GETMOUSESTATE` samples the cursor, inverts the saved active-low button bits into logical pressed bits, and updates `LASTSCREEN` and `LASTKEYBOARD`. `\XMOUSECOORD` restores the hotspot, `\YMOUSECOORD` flips the vertical axis around `\CURSORDESTHEIGHT - 1` (from top-down X11 coordinates to bottom-up Interlisp coordinates), and the `LASTMOUSEX/Y` functions further transform coordinates into a supplied display stream. That leaves **four distinct coordinate frames**: harness top-level X window coordinates, raw display-child coordinates, guest screen coordinates, and guest local window coordinates. Because button events do not carry coordinates into the ring, automated or scripted input should move the pointer *before* changing button state and allow dispatch time rather than assuming an atomic `(x, y, button)` event.

**Window hit-testing and button dispatch (Source).** [`WINDOW.MOUSE.HANDLER`][window-handler] samples pointer state in interruptible guest execution (see [`PROC`][proc]). `WHICHW` walks the screen's window chain from top to bottom and accepts the first region containing the point. The handler tracks the prior window, position, and buttons; it can hand off to a guest scroll handler before normal crossing, run cursor exit/entry hooks, preserve the old logical window while moving with an unchanged held button, and suppress an up transition when crossing into another window. Button transitions follow three main branches:

- **Right button alone:** Takes the window-command path unless the target window installs a `RIGHTBUTTONFN` (or, on the background, a Copy-key hook overrides it). `DOWINDOWCOM` calls a per-window `DOWINDOWCOMFN` if present; otherwise it raises the window and opens the standard window menu. When no window lies under the cursor, `DOBACKGROUNDCOM` opens `BackgroundMenuCommands`.
- **Entering or clicking inside a window:** Pressing a button inside a window whose process does not own the guest TTY can invoke `WINDOWENTRYFN` and consume that transition before the ordinary button handler runs. Otherwise, a button change checks the Copy handler when applicable, then the right-only override, and then `BUTTONEVENTFN` for other button states. If no matching handler is installed, Medley updates pointer tracking without invoking an application command.
- **Background menu vs. generic window menu:** `BackgroundMenuCommands` is extensible—core [`WINDOW`][window-defaults] contributes SaveVM, Snap, and Hardcopy; [`PROC`][psw] contributes `PSW`; [`CMLEXEC`][exec-menu] contributes `EXEC` and profile subitems; and application modules can add or remove entries. By contrast, the generic *window* menu offers Close, Snap, Paint, Clear, Bury, Redisplay, Hardcopy, Move, Shape, and Shrink in both the pinned source and the witnessed SEdit title-bar menu.

**Popup menu selection (Source).** For a classic popup [`MENU`][menu], the caller computes and positions the menu image and opens a guest window. `MENU.HANDLER` tracks pointer movement across the menu display stream's grid, highlights valid entries, runs held/unheld hooks, and traverses nested subitems; moving off the grid can cancel instead of selecting. A normal synchronous popup removes its image before invoking `DOSELECTEDITEM`; default handling returns the selected value so the caller can evaluate it (`DOBACKGROUNDCOM`) or apply a function to its window (`DOWINDOWCOM`). The release-control path waits on a menu process, while permanent attached menus use `MENUBUTTONFN` or application callbacks. A visible menu is not necessarily a keyboard accelerator table: the generic popup loop tracks buttons and coordinates, whereas SEdit's command menu below displays descriptions of separate application key bindings.

## SEdit: which layer owns a binding?

*Inside SEdit, how can two buttons on the very same title bar belong to two different layers of the system?*

**Pointer ownership (Source).** [`SEDIT-WINDOW`][sedit-window] installs one callback for `WINDOWENTRYFN`, `BUTTONEVENTFN`, and `RIGHTBUTTONFN`, splitting responsibility by button and region:

- **Middle button (or guest CTRL + left) on the title bar:** Opens SEdit's own Help / Commands menu when process and lock conditions permit.
- **Right button on the title bar:** Explicitly hands control back to `DOWINDOWCOM`, opening the generic Interlisp window menu (`Close`, `Snap`, `Move`, and so on).
- **Right button in the editing body:** Stays inside SEdit to track an extended selection instead.
- **Clicking an inactive SEdit window:** May only raise the edit window and give it the guest TTY; application selection need not happen on that first click.
- **Copy-key selection:** Handled specially by SEdit, including copying the edited name from the title bar.

All of this is guest Lisp dispatch built on `WINDOWPROP`, not host X11 focus or pointer grabs on a separate SEdit X window.

**Keyboard ownership (Source).** [`SEDIT-BASE`][sedit-loop] and [`SEDIT-TERMINAL`][sedit-terminal] separate low-level character delivery from editor command dispatch. During setup, SEdit copies the active `KEYACTION` table and clears the `DEL` interrupt in its own copy. `GETKEY` reads process type-ahead or waits for the guest TTY and reads `\SYSBUF`. External actions can enqueue command lists, while typed characters match exact codes first and then terminal-table syntax. An escaped character goes to the ordinary handler; an unmatched character or a command returning `NIL` also falls through to ordinary editor insertion/structure handling—not delivery to another X or guest window. [`SEDIT-COMMANDS`][sedit-commands] builds the Help menu from entries in `COMMAND-TABLE-SPEC` that carry Help text, so it omits some syntax entries and does not list every hardware alias. In the table below, `M-` means **guest** Meta, not necessarily the host key labeled Alt.

| SEdit context | Examples from the source command table |
| --- | --- |
| Structural syntax and editing | Readtable/terminal syntax for parens, brackets, token/string delimiters and escape; direct `;`, `.`, `#`, quote, backquote, comma, and `@`; guest `DEL` deletes selection, `BS` or `C-A` backs up, and `C-W` deletes a word |
| Completion | `M-A` Abort; `C-X` Done; `C-M-X` Done & Close; `C-C` Done & Compile; `C-M-C` Done, Compile, & Close. Some have syntax aliases, e.g. `(DONE)` or `(EXIT)`, not additional X keysyms |
| Undo and search | `M-U` or `Function,^D` Undo; `M-R` or `Function,Bs` Redo; `M-F` or `Function,^C` Find; `C-M-F` Reverse Find; `M-S` or `Function,#` Substitute; `C-M-S` Remove; `M-N` or `Function,^R` Find Gap |
| Navigation and tools | `M-H` or `Function,^A` Arglist; `Esc`, `M-X`, or `Function,^T` Expand; `M-E` Eval; `M-I` Inspect; `M-M` Attach Menu; `M-Space` / `M-CR` scroll to selection; these last two are not shown in the Help menu |

Combining the computed X map with SEdit's source table shows why keycap labels mislead: on the witnessed server, `Print` (guest key 92) is predicted to reach SEdit Arglist, whereas `Help` (guest key 97) does not produce that code. Neither establishes a global Help action; the witnessed way to discover SEdit commands was holding the middle button on SEdit's title bar. This dossier does not verify either physical Help candidate, auto-repeat timing, numeric arguments, full syntax/escape and selection submodes, dynamic remappings, all chords, or unassigned X dispatch, nor does it establish a universal prefix tree from comma notation in keyaction strings. Any full application compatibility claim would require live capture of effective runtime tables and exhaustive context/sequence probes.

## Runtime observations and reproduction

Two successful generations exercised these paths through [the Medley harness](runtime.md) under session `med-input-t12d` on Linux x86-64. Both targeted the host window `Medley` (XID `2097153`, screen 0 at `(0,0)`, capture `1222×822`, launcher geometry `1200x800`) inside a private `1280x960x24` Xvfb server where XTEST was advertised, MIT-SHM was absent, TCP listening was disabled, and a no-cookie control connection failed. Maiko ran inside Bubblewrap's private user, PID, IPC, network, and UTS namespaces with a read-only packaged release and a writable private guest directory.

All coordinates below are relative to the selected **host** window; capture a fresh screenshot before reusing them on a differently sized or arranged desktop. Shorthand `down`/`up` corresponds to `mouse SESSION X Y --button N --phase down|up`, and `move` corresponds to `mouse SESSION X Y`. These captures and actions are runtime observations, not a compiled-image disassembly.

1. **Background menu and window placement (generation `000002-b14038f5de35`).** Starting from the fresh desktop, holding right down at `(750,270)` on the background opened the popup (`0002-background-held`) listing DInfo, FileBrowser, Chat, PS Orientation, Idle, SaveVM, Snap, Hardcopy, EXEC, PSW, and TEdit. Moving to `(788,250)` on `PSW` and releasing right produced a placement outline (`0003-psw-selected`). A single `--button 1` click at `(700,350)` moved the outline without committing placement in this run; a subsequent explicit left down/up at `(700,350)` separated by approximately 350 ms placed the visible Process Status Window (`0006-psw-confirmed`). This separates choosing a menu item from completing the placement interaction the chosen command requests: use explicit hold/release and inspect the screen at each step (the missed click alone cannot establish why a guest sample missed it). Subsequent typed `defun` input went to the XCL Exec. An `ed` attempt with an inadequate interactive region entered a debugger, so the SEdit probe moved to a fixed region in a fresh generation.
2. **SEdit Help menu vs. inherited window menu (generation `000003-853ab5078ea7`).** At the fresh XCL prompt, typing the form below evaluated it on the final parenthesis without an explicit Return, opening the expression window and transferring the guest TTY to SEdit (`0001-sedit-direct`). Holding middle down on the title bar at `(880,408)` opened SEdit's `Commands` menu with shortcut labels (`0002-sedit-help`); moving to `(850,450)` and releasing outside dismissed it. Holding right down at the **exact same title position** `(880,408)` opened the inherited generic window menu (`Close`, `Snap`, …; `0003-sedit-inherited`); moving to `(680,590)` and releasing outside dismissed it. Sending `key ctrl+x` left the window visible—consistent with source for Done, though identical visible pixels do not independently prove completion—and a second Help popup with a suspected Abort selection had no distinguishing visible effect. Finally, holding right down at `(880,408)`, moving to `(909,284)` on `Close`, and releasing closed the editor (`0006-sedit-close-menu`), verifying inherited pointer dispatch and menu selection independently of `C-X`.

```lisp
(sedit:sedit '(+ 2 3)
  (list :name 'input-witness :region (il:createregion 700 220 420 200)))
```

### Artifact and capture identity

- `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz`: 183,306,570 bytes, SHA-256 `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`.
- Packaged `full.sysout`: 11,510,272 bytes, SHA-256 `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b`. Packaged `ldex`: 1,285,520 bytes, SHA-256 `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc`.
- Host tools: X.Org Xvfb 21.1.24, libX11 1.8.14, xdotool 4.20260303.1, ImageMagick 7.1.2-35, Bubblewrap 0.12.0, Python 3.14.8. At start, the harness and launcher SHA-256 were `738affc4d240ef4017f4de5ba528dfb00822e16096912b59d0fffce2d05f0904` / `fd404c7e9f6ddf12c1ab02ceb6429f0f73af782520e0e9d1f9b1430c27f28754` for generation 2 and `21bfc6ce418a0e91e31a4ebc3dacc81653252cbb7d7e22e815438b3369ee612f` / `00f6ae23df9baabd99ccd54b79fde64dfe4281181eae497779e17d5b1edd4878` for generation 3. Generation 2 predates the harness's launcher-preflight sidecar field; generation 3 records the plan and shared-library identities. An earlier launch failed at X display connection before input and is not evidence of guest behavior.
- Termination is joined from each generation's final run record: generation 2 ended by host-forced termination, not guest logout. The supervisor recorded sending `SIGTERM` to the launcher (return `-15`) without escalating to `SIGKILL`; that does not identify the signal delivered to Maiko or prove any guest cleanup. In generation 3, a left press/release in the Exec followed by typing `(il:logout)` produced launcher exit 0 without a host signal and left a private `lisp.virtualmem` (11,591,680 bytes, SHA-256 `785cdedf80d5c94218be0e6eba2e0463917f1ab49aea4b80053c64a4e3fc4ae9`); `stop` then reaped Xvfb. Both Xvfb processes ended with return 0 and no `SIGKILL` escalation.

| Generation and local capture label | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | --- |
| 2 `0002-background-held` | `4150c0c3eb99d6ac686b68c54bfdbf987e4f3aecbb570d38507b3d03ac997b4a` | `3507d14f392547ae996f8b9644829d76b1d99c97e409d8754df6e09318886b10` |
| 2 `0003-psw-selected` | `4311982cb360ab999e5bf0ab327f811ba3b1a91891fd2e6a797b0484c6f6f89d` | `cf888ffda77f04153b68c7aa6aeed05fb82990e2fa770acd3070966fa5cf8926` |
| 2 `0006-psw-confirmed` | `162345a2b41d63c719236acb29fd60f8f07ce7b67f43224288ef80724b3bd34e` | `cc47fdfbe09708636bdd75f29997b79b0b822633a7b986d3175e781938c8651e` |
| 3 `0001-sedit-direct` | `4954fa334ce8afc2537931ffcbd276c05640d842c109993f6031f486539ec9e1` | `5cc233ecc00762960ccd46d59cb31087b040d49408edd8193f3e32ba6afe3e3e` |
| 3 `0002-sedit-help` | `03898badff7c369211b2829f63045b9a8776134f5ef92109def559571c4689e7` | `cd0ee826df6310c281e83204220d44cdcf284a6e8dc73408daecc7dd6cdf32f9` |
| 3 `0003-sedit-inherited` | `75bad44190ab317d93809950dfe70fa38391dc489780af82d72aa73fe73ab572` | `a144b19a15df1e407024a5003d79e6bcf084eeaf8128e2b202d6ce8e515a6ccb` |
| 3 `0006-sedit-close-menu` | `0ce28a4eaecd73d100c10cfc65b0debd221bb2894e7c450e0af347b04f732817` | `8287560fdbb9647641c5e54aedb6db9169325250ed141785ea5d9a956072f681` |

The shipped [Medley source license][medley-license] and [Maiko source license][maiko-license] are source evidence, not a blanket clearance of all display contents. Raw images show packaged branding as well as command menus and remain in ignored session storage with their sidecars. No pixels or extracted assets are published here. Any selected image requires a separate image- and use-specific [rights review](../screenshot-publication-rights-review.md).

[medley]: https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57
[maiko]: https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40
[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[initkbd]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/initkbd.c#L308-L502
[xkeymap]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/inc/XKeymap.h#L62-L255
[xwinman]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xwinman.c#L181-L258
[keyevent]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/keyevent.c#L278-L301
[doring]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xlspwin.c#L367-L423
[xc]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xc.c#L1225-L1249
[llkey]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LLKEY
[proc]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PROC
[window-handler]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L510-L750
[window-defaults]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L3955-L3998
[psw]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/PROC#L3092-L3164
[exec-menu]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L1326-L1335
[menu]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/MENU
[sedit-window]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-WINDOW#L140-L320
[sedit-loop]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-BASE#L749-L935
[sedit-terminal]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-TERMINAL#L55-L61
[sedit-commands]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-COMMANDS
[medley-license]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/LICENSE
[maiko-license]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/LICENSE
