---
type: Runtime Evidence
title: Committing a Lisp definition and reopening a TEdit document in Medley
description: Release-bounded Xvfb observations that distinguish live definition installation in SEdit from saving and retrieving a native TEdit document.
tags: [medley, interlisp, sedit, tedit, runtime-evidence]
timestamp: 2026-12-13T05:55:00Z
---

# Committing a Lisp definition and reopening a TEdit document in Medley

In Medley, saving work does not mean one thing. **SEdit's Done command (`Ctrl+X`) commits an edited Lisp definition into the running image**: the same call returned `50` before editing and `123` afterward, with no file written. **TEdit's Put command saves a document file to disk**: after quitting the first editor, opening a second empty window, and running **Get**, both scratch lines returned from that file.

That split is part of a four-way practical boundary across the Medley workbench:

| Practical action | Witnessed tool and gesture | What actually changes | What it does **not** do |
| --- | --- | --- | --- |
| **Commit to the live image** | SEdit `Done` (`Ctrl+X`) | Installs the edited function in memory, drops `*`, and returns the guest TTY to `Exec` | Does not save a source file, compile, or reload a sysout |
| **Save a document file** | TEdit title middle-hold → `Put` | Writes a native `.tedit` file to the guest filesystem and clears `*` | Does not export plain text or checkpoint guest memory |
| **Open another view** | Fresh `(il:tedit nil ...)` after `Quit` (or keeping SEdit open after `Done`) | Creates an independent blank editor process, or leaves an editor window open beside `Exec` | Does not redisplay a closed buffer or move state between file and image automatically |
| **Move a value into the Exec** | Inspector `IT←selection` (in [browsing and inspection](browsing-and-inspection.md#inspector-return-a-live-selection-to-the-exec)) | Binds a live Lisp object to `IL::IT` for `Exec (XCL)` | Neither commits a definition nor writes a document file |

See also the earlier [editor launch observations](software.md#editor-launch-probes) and [input and window dispatch](input-and-windows.md).

These notes record workflow observations on the museum's pinned Linux x86-64 `full.sysout`. They are not an exhaustive input inventory or a compatibility specification. All coordinates below are relative to the observed `Medley` X window. Left, middle, and right map to X buttons 1, 2, and 3; the [pinned Maiko X event handler][maiko-x11] turns their press and release events into guest mouse state. Bracketed numbers are input-intent sequence numbers. Their even-numbered outcome entries record XTEST delivery, not acceptance by the guest.

## SEdit: change the live function and complete the edit

This exercise tests a live **commit**. Start in a fresh `Exec (XCL)`. Move the pointer to `(268,300)` [1], then type these three forms one at a time [3, 5, 7]. Each form evaluated when its closing parenthesis arrived, with no `Return`. Before SEdit opened, the second form printed `50`.

```lisp
(defun museum-edit-witness (x) (+ x 42))
(museum-edit-witness 8)
(progn (il:editmode 'il:display) (il:editf museum-edit-witness))
```

1. **Sweep out the editor window.** SEdit asked for a window region. Position the pointer near `(620,250)` [9], hold left down there [11], move to `(1110,550)` [13], and release left [15]. That sweep opened `SEdit MUSEUM-EDIT-WITNESS Package: XCL-USER` showing `(+ X 42)` and moved the guest TTY to SEdit.
   - *Harness timing note:* Start positioning used `--button 1 --phase up` with no prior press, followed by a pause of about 0.6 seconds. Moving to the end while left stayed held used `--button 2 --phase up` with no middle press, followed by about 0.4 seconds before releasing left. A preliminary run combined rapid motion with button transitions and hit a region-too-small error. Do not treat immediate down/up commands as an equivalent sweep.
2. **Edit the structure in place.** Press and release middle at `(648,295)` [17, 19], right at the first digit of `42`. Type `73` [21]. That gesture **inserted a separate operand before `42`** rather than replacing the number. The body became `(+ X 73 42)` and the title gained a leading `*`.
3. **Commit with Done (`Ctrl+X`).** Press `Ctrl+X` [23]. The prompt window printed `New FUNCTIONS definition for MUSEUM-EDIT-WITNESS.` SEdit stayed open, dropped the leading `*`, and returned the guest TTY to `Exec`. Type `(museum-edit-witness 8)` again [25]. It returned `123` with no second `DEFUN`, no explicit evaluation of the form, and no file load.

![Exec transcript showing museum-edit-witness called with 8, returning 50 before the SEdit edit and 123 afterward](../assets/medley-screenshots/sedit-edit-evaluation.png)

*Runtime observation, pinned `full.sysout` (2026-12-13): Exec transcript from the SEdit commit probe. Calling `(museum-edit-witness 8)` returned `50` before the edit and `123` afterward; this still does not show the SEdit window, clicks, or commit gesture. Interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and historical contributors; no affiliation or endorsement is implied, and this PNG is excluded from repository-wide software and content licenses. See [capture provenance](../assets/medley-screenshots/index.md#sedit-edit-evaluation) and the [image-specific fair-use review](../screenshot-publication-rights-review.md#medley-sedit-live-edit-evaluation).*

**Observed limits of this baseline run.** This run proves the live definition changed after **Done** (`Ctrl+X`). It does not establish what a concurrent call would see before **Done**, and no source-file save, compilation, or sysout reload ran in `med-sedit-live-t131`.

### Follow-up: `Done & Compile` retry and dirty `Abort`

Separate stock-handler witnesses in the [SEdit and TEdit input specification](editor-input-reimplementation-specification.md#failure-abort-and-commit-semantics) (`EDITOR-L1-STOCK-SEDIT`, `EDITOR-L1-ABORT`) contrast `Ctrl+X` (`Done`) above with compilation recovery and cancellation:

- **`Done & Compile` (`Ctrl+C`) commits before compiling:** When editing an interpreted scratch function (changing its value at `8` from `25` to `66`), `Ctrl+C` installs the live `66` definition and clears dirty/undo state *before* invoking the compiler hook. In the controlled failure witness, feeding a malformed scratch lambda list `(17)` into the first compiler attempt entered the guest debugger; typing `^` + `Return` aborted the **debugger break, not the installed live definition**, leaving SEdit open with the guest TTY and the uncompiled function still returning `66`. Pressing **`Ctrl+C` a second time** compiled the real edited body cleanly, returned the guest TTY, and left the callable returning `66` while satisfying `COMPILED-FUNCTION-P`—still without writing a source file.
- **Dirty `Abort` (`Meta-a`) confirms before undoing:** Invoking `Abort` on an uncommitted edit closes the open lexical node before prompting `MOUSECONFIRM`. Releasing **Right** declines (`NIL`), keeping the dirty expression and undo history intact with no completion callback; releasing **Left** confirms, undoing accumulated edits, running `:ABORT` completion with the restored expression, and closing SEdit.

The [SEdit and TEdit input specification](editor-input-reimplementation-specification.md#preserved-system-comparison-and-provenance) describes the exhaustive 65,536-code enumeration and inert replay, documenting procedures, session provenance, and digests, while full exports and raw outputs stay local in ignored session trees rather than being duplicated here; `Done & Compile & Close` and File Package source saving ([File Package workflow](file-package.md)) remain outside these SEdit witnesses.

**Primary documentation and source.** The historical [*Medley Lisp Release Notes*, appendix B][sedit-manual] (§§16.1.2–16.1.3, 16.1.9) distinguishes character and structure carets and notes that completion can leave the editor open. In the pinned source:

- [`EDITF`][editf-src] resolves the definition to edit.
- [`GET-WINDOW-REGION`][sedit-region] can prompt with `GETREGION` when no window region is supplied.
- [`COMMAND-TABLE-SPEC`][sedit-done] maps `C-X` to Done (`:DONE`, without compile).
- [`SEDITE`][sedit-wait] builds the completion callback and can wait for its event.
- [`COMPLETION`][sedit-install] installs changed definitions or records changes by definition type.

For this Common Lisp definition, the running guest reported `FUNCTIONS`. Do not substitute the source's `IL:FNS` branch as an explanation of that exact message. SEdit registers [native Interlisp window callbacks][sedit-window] for input and repaint; the inspected path does not use CLIM.

## TEdit: Put a native document and Get it into a new editor

This exercise tests a file **save** and reopening it in **another view**. Start in a separate fresh session. Move to `(268,300)` [1] and type this form into `Exec (XCL)` [3]. Passing `NIL` starts with no file, and `CREATEW` gives a predictable scratch window without a manual region prompt. The closing parenthesis submitted the form, and the status line changed to `Tty TEdit`.

```lisp
(il:tedit nil (il:createw (il:createregion 580 120 520 350) "Museum TEdit"))
```

1. **Write scratch lines and check right-button scope.** Type `Sparrow trail: text written in TEdit.` [5], press `Return` [7], then type `Second line: reopen witness 73.` [9]. Both lines appeared and the title gained a leading `*`. A preliminary right press in the body at `(890,416)` [11–13] opened no menu. A right press on the title at `(890,336)` [15] opened the generic window menu; releasing outside at `(885,395)` [17] dismissed it.
2. **Save with Put.** Hold middle on the title at `(890,336)` [19]. Move to the root `Put` item at `(940,211)` [21] and release middle [23]. At `Put to:`, type `{UNIX}<state>museum-tedit-witness.tedit` and press `Return` [25, 27]. The prompt reported `Put to {UNIX}<state>museum-tedit-witness.tedit...done`. The title became `Tedit {UNIX}<state>museum-tedit-witness.tedit` with no `*`. This chose root `Put`, not the `Plain-Text` submenu item.

   ![TEdit title bar and two short synthetic text lines beneath the Put done status message](../assets/medley-screenshots/tedit-put-completed.png)

   *Runtime observation, pinned `full.sysout` (2026-12-13): TEdit reports `Put ...done`, clears the dirty `*` marker, and retains the two synthetic text lines. Reopening via `Get` is separately observed and not shown here. Interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and historical contributors; no affiliation or endorsement is implied, and this PNG is excluded from repository-wide software and content licenses. See [capture provenance](../assets/medley-screenshots/index.md#tedit-put-completed) and the [image-specific fair-use review](../screenshot-publication-rights-review.md#medley-tedit-put-completion).*

3. **Quit and open a fresh blank view.** Repeat the middle-title hold and release on `Quit` at `(938,317)` [29, 31, 33]. The original window closed immediately. Move to `(268,327)` [35] and run the same `IL:TEDIT` call with `"Museum Reopen"` as the title [37]. The new process opened an empty document—not the original window redisplayed.
4. **Reload with Get.** Hold middle at `(890,336)` [39], move to root `Get` at `(938,225)` [41], and release [43]. At `GET from:`, type the same guest pathname and press `Return` [45, 47]. Both lines returned inside the new editor with the file-qualified title, no dirty `*`, and `TEdit#2` as the TTY owner.
   - *Harness timing note:* Each held-menu gesture moved the pointer with `--button 3 --phase up` (no right press) before releasing button 2 on the target item, with an intermediate pause of about 0.25–0.3 seconds.

**Host artifact, separate from the display.** The launcher bound this generation's private `guest` directory at sandbox `/state`. The guest pathname wrote host leaf `guest/museum-tedit-witness.tedit`: **1,246 bytes**, SHA-256 `13a78a0ec6e30d88cb8110bc16174567fba1565c4f1bb68c2e8cd189a7e8312e`, unchanged after shutdown. Reading the host bytes showed the first line at offset 0, an LF, and the second line at offset 38, followed by non-text bytes. The final 16-bit big-endian word was `0x7aba`, matching the [current writer's `31415 + VERSION` trailer][tedit-trailer] for version 3. The readable prefix does not make this file a plain-text export. This baseline run witnesses native serialization and reopening of unstyled scratch text within one guest boot; it does not test rich formatting, other encodings, or a cold-start reopen.

### Follow-up: rich formatting, prompt controls, and early vs. late `Put` failures

Compared with the happy-path plain-text save in `med-tedit-t131`, separate stock-handler runs in the [SEdit and TEdit input specification](editor-input-reimplementation-specification.md#failure-abort-and-commit-semantics) (`EDITOR-L1-STOCK-TEDIT`, `EDITOR-L1-PROMPT`) establish four practical TEdit rules:

- **Mixed character weights survive root `Put`:** Selecting characters 1–3 of `Sparrow` programmatically via `TEDIT.SETSEL` (isolating formatting from pointer selection) and clicking **`Bold`** in TEdit's `Buttons` window flips only those three characters between `MEDIUM` and `BOLD` (Shift-Left restores all seven to `MEDIUM`, plain Left restores the mixed run). Root **`Put`** preserves those exact per-character weights when read back through a separate text stream in the same guest boot—not just the `0x7aba` trailer. Unlike typed body input (where `CHARFN` filters/substitutes codes *before* command lookup), `Buttons` invokes TEdit's command dispatcher directly ([installed menu descriptors](editor-input-reimplementation-specification.md#installed-menu-descriptors)).
- **Prompt ownership, cancel, and `Ctrl+X` acceptance:** While `Put to:` is open, a separate `TTYINPROMPTFORWORD` process owns the guest TTY and marks the document body `COPYONLY`/`READONLY QUIET`. On the unbacked scratch document's root `Put` prompt, pressing **`Return` on an empty field** cancels `Put` without writing a file, changing the dirty bit, or running `After` hooks; reopening the prompt, typing a private pathname, and pressing **`Ctrl+X` accepts** it immediately (in contrast to `Ctrl+X` inside the TEdit body, which is abbreviation `EXPAND`). Under startup `TTYIN.USE.EXACT.CHARS=NIL`, `Tab` and `Escape` stay in the prompt buffer as literal codes until `Return` ([prompt process rules](editor-input-reimplementation-specification.md#prompt-input-belongs-to-a-separate-process)).
- **Dirty `Quit` guard:** Under the native finish guard, **Right refuses** (`DON'T`), keeping the window open, dirty, and owning TTY; **Left closes** the window without performing a `Put` (the retained stream still reports dirty).
- **Early vs. late `Put` failures (direct stock `TEDIT.PUT` calls) do not behave like transactional rollback:** On the now-backed stream, calling stock `TEDIT.PUT` directly with named private destinations separates two failure regimes:
  - An early **Before-hook `DON'T` veto** or an **obstructed output path** (using a regular scratch file as the parent directory—note a merely missing directory can be created by the guest device) stops before `After`, leaving the dirty text and previous backing intact.
  - A **late `After`-hook error** fires *after* `TEDIT.PUT` has already updated the document's backing filename and cleared the dirty flag (while `Put` is still marked active). Afterward, the late target file was absent from the final private directory after host stop (consistent with native reset cleanup, without sampling the instant of deletion), yet the document remained **clean, inactive, and still pointing at that late filename**—not rolled back to dirty or to its prior backing. Issuing a fresh direct `TEDIT.PUT` to a new private destination succeeds cleanly.

See the [SEdit and TEdit input specification](editor-input-reimplementation-specification.md#stock-handler-witness-generations) for the conformance summary, session provenance, and result digests (raw exports and captures stay local); cold-start reopening across boots, mid-serialization write failures, replacing an existing file, and caller-supplied streams remain open.

**Primary documentation and source.** The [Lyric-release *User's Guide to TEdit*, chapter 4][tedit-manual] covers the title-bar popup, Put/Get prompts, formatted vs. unformatted files, and dirty Quit confirmation. In the pinned source:

- [`TEDIT-WINDOW` title dispatch][tedit-title] sends right clicks to generic window commands, while ordinary left/middle clicks can invoke TEdit's title menu (Shift/COPY-left takes its own path).
- [The popup implementation][tedit-menu] runs ordinary Put and Get on a document stream separately from the Expanded Menu and routes explicit plain-text choices down their own branch.
- [`TEDIT.PUT`][tedit-put] picks text or binary stream output and calls the serializer.
- [`TEDIT.GET`][tedit-get] distinguishes formatted from unformatted input.
- [`TEDIT-WINDOW`][tedit-window] attaches state and callbacks to native Interlisp panes and windows, not CLIM application frames.
- The direct call with `NIL` enters through [`TEDIT`][tedit-entry].

## Capture and shutdown provenance

All primary runs used [the Medley computer-use harness](../../scripts/medley-computer-use.py) on 2026-12-13 UTC against [Medley `635f9f8f` / Maiko `9259716e`][release].

| Shared input | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` | 183306570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `full.sysout` (read-only, before and after) | 11510272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| Maiko `ldex` | 1285520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| `MEDLEYDIR-INIT.LCOM` | 2489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |

The run records show a Bubblewrap 0.12.0 plan with user, mount, PID, IPC, network, and UTS isolation, a read-only release, and a writable private state directory. These probes did not independently trace namespace calls. Host environment: Linux x86-64 kernel 7.3.0; Python 3.14.8; Xvfb 21.1.24 (`1280×960×24`, no advertised MIT-SHM, XTEST advertised, no TCP listener requested, cookie-free connection rejected); xdotool 4.20260303.1; xdpyinfo 1.4.0; ImageMagick 7.1.2-35. Both runs targeted `Medley` X window ID `2097153` at `(0,0)`, `1222×822`. Launch-time harness SHA-256 was `480101f67aa9b77248f10eee61a4037116d575f8bd5d05ce629d2af99364fdb8`; launcher SHA-256 was `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`. Per-command harness digests and tool/library checksums remain in the session JSON records.

- **SEdit run:** session `med-sedit-live-t131`, generation `000001-c565e9349fd5`. Typing `(IL:LOGOUT)` in `Exec` [27] ended the run at `2026-12-13T04:43:06.572Z`. Private `lisp.virtualmem`: 11,575,296 bytes, SHA-256 `cbfa47a9bd398190b313776ef20f9d1566bd77e28a328faabe1256b4b56d5b03`. Final `run.json` SHA-256 `49f7b05e0a0925fb6e56a639997c3826e760d87e3ff65a95a2c369c963d1d9d9`; `actions.jsonl` SHA-256 `01959ddc5e937080a13474261f57e82f3057ecb99be14e1dc3b0587ba77dccb1`.
- **TEdit run (including TTY focus and dirty Quit):** session `med-tedit-t131`, generation `000001-ec902f438697`. After **Get**, moving the pointer over `Exec` without clicking [49] did **not** transfer the guest TTY. Typing `(IL:LOGOUT)` [51] inserted text into TEdit instead of logging out. Middle-title `Quit` [53, 55, 57] then prompted `Not saved yet; LEFT to Quit anyway.` Left-down/up at `(930,408)` [59, 61] discarded that unsaved edit and closed TEdit. Typing `(IL:LOGOUT)` into the restored `Exec` [63] ended the run at `2026-12-13T04:43:31.145Z`. Private `lisp.virtualmem`: 11,629,568 bytes, SHA-256 `cb423c6b14357457dd9565a62ba1a684d2b96ac530fb8088ba58e18d9fd214bb`. Final `run.json` SHA-256 `50e6ebfd635136e82e1386daa285f307cf18debe599e15ebc69a0f20fb6826da`; `actions.jsonl` SHA-256 `f0fcf458f4bd8b4875adb5eb46716c28dd1aba59880957feace869d58581f5b6`.
- **Shutdown flags and preliminary run:** Both primary runs recorded `launcher_exited`, natural wrapper return `0`, Xvfb return `0` after `SIGTERM` in teardown, no remaining tracked processes, `forced_stop=false`, `state_may_be_incomplete=false`, and no wrapper kill escalation. The harness did not directly observe guest exit status, and neither private sysout was resumed. The TEdit file evidence is separate from those shutdown sysouts. The earlier failed SEdit sweep was a separate run, `med-editors-t131` generation `000001-1d4f751b94f5`, stopped by the harness (`forced_stop=true`, `state_may_be_incomplete=true`, no private sysout).

Raw `1222×822` captures remain local and unpublished. Only the two narrow reviewed crops embedded above (`sedit-edit-evaluation.png` from SEdit `0005-sedit-after.png`, and `tedit-put-completed.png` from TEdit `0007-tedit-saved.png`) are published. These hashes tie each reviewed crop back to its full frame and run record, without implying review or permission for the uncropped screens.

| Session | Capture | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | --- | --- | --- |
| SEdit | `0001-sedit-before.png` | `9d4496ff875ebba71e56468e4325918f9ea2e6e3c1df0be751e132995bd8f34e` | `22c6fe9e1352eab17dff13903e43fd94dc455dcc262ca3a73958b3b8dba17aae` |
| SEdit | `0003-sedit-edited.png` | `64469bc3216e5e2e51cbeeea9094a6972fa205020be3abc5c321e7c362c4b236` | `0b52c6bba16df366766b73cde6c4286cfae8c30d97ab1c1db83d1151196ea97a` |
| SEdit | `0005-sedit-after.png` | `e5fafa174e36d68681e9c4217cbf352fa6001de8463d82c0574968de66181f75` | `99e5c411ff48028acc7fe23019995d41654e974160b60a124320bc8d8a4a1422` |
| TEdit | `0005-tedit-command-menu.png` | `46c9ed668efad3a4f782e55f05197e92a4b8888bb282d0d0c4f2ee90b78ac048` | `0a79845b31e0265b9746fe9a72c789704f38529556c19548968e03f882af4464` |
| TEdit | `0007-tedit-saved.png` | `ac13a47cd5d98c1d3008ccb6356406fb7b1b367322c8fdff92df37ef47138f4e` | `bcdf6d71feae2914b7ae2cc1b827438d0dec062dfc5e365389f3c2735ef90d92` |
| TEdit | `0009-tedit-empty-again.png` | `fd591f0afbd76f78a6b57c2ffa0518262af1cb93b2106752a0a52fd87fb6ef1c` | `708b21ac4185e396c2cd2123e0c8fc824f353384d5572cde88e1be3a8e17c28a` |
| TEdit | `0011-tedit-reopened.png` | `568be4bdb259f4576ecb15320be291146c7f5bd1d3690235656811d9199ac902` | `9ea3e122452b04ea3ed5048cc3e912423596117f4a63ef25d4a4ae58709a2592` |

**Capture schema limitation.** The working checkout's harness changed mid-run and briefly rejected captures on the running schema-2 records (missing `sysout_evidence`). All marked steps still sent inputs through the harness. Captures SEdit `0003`–`0005` and TEdit `0007`–`0011` ran through the unmodified earlier script (`f91aa4ab84a5357a51ca2bc2c2351298c373c0f52f00f853f8ae6431e696bb09`) pointed at the original state tree. The compatibility-fixed harness (`768b387ad29540a74a4f1b9587611bd7e6b656fa70ba1109ad5aef16f2039258`) took SEdit `0006` and TEdit `0012`; those PNGs matched SEdit `0005` and TEdit `0011` byte-for-byte. The current status command classifies these runs' sysout selection evidence as `legacy-launch-plan`.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[maiko-x11]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xwinman.c#L192-L231
[sedit-manual]: https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/198809_Medley_1.0/400006_Lisp_Release_Notes_Medley_Release_1.0_Sep88.pdf
[editf-src]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/EDITINTERFACE#L346-L364
[sedit-region]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-TOPLEVEL#L122-L137
[sedit-done]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-COMMANDS#L117-L135
[sedit-wait]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-TOPLEVEL#L390-L440
[sedit-install]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-TOPLEVEL#L478-L487
[sedit-window]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-WINDOW#L140-L320
[tedit-manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/docs/04%20Tedit%20Menu.pdf
[tedit-entry]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT#L197-L255
[tedit-title]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-WINDOW#L1716-L1747
[tedit-window]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-WINDOW#L743-L774
[tedit-menu]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-MENU#L138-L295
[tedit-put]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-FILE#L413-L548
[tedit-get]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-FILE#L129-L238
[tedit-trailer]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-FILE#L2047-L2066
