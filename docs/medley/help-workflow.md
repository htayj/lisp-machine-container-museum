---
type: Runtime Evidence
title: Looking up the Interlisp-D Reference Manual in Medley
description: Live HelpSys and DInfo lookup observations on the pinned full Medley release, compared with Xerox's 1986 Primer and pinned source.
tags: [medley, interlisp, documentation, helpsys, dinfo, tedit, runtime-evidence]
timestamp: 2026-12-13T04:51:00Z
---

# Looking up the Interlisp-D Reference Manual in Medley

On a fresh boot of the pinned Linux `x86_64` `full.sysout` release, Medley's
online manual tools—**HelpSys** (index lookup) and **DInfo** (topic-graph
navigation and read-only TEdit document viewing)—are already loaded and pointed
at the shipped *Interlisp-D Reference Manual* (IRM) files. Looking up a known
term searches the index, jumps to the topic node in the manual's navigation
graph, and scrolls the read-only TEdit pane straight to that entry rather than
merely to the top of its chapter.

Live probing also revealed two behaviors that are easy to misread from the
screen or from historical manuals alone:

1. **Direct lookup returns `NIL` even when it succeeds.** Calling
   `(il::irm.lookup "bitblt")` from `Exec (XCL)` opened the `IRM DInfo` window
   at the `BITBLT` entry and still printed `NIL`, because the function's
   top-level `PROG` falls through after displaying the match.
2. **A DInfo menu miss fails silently—and does not wedge the viewer.**
   Submitting a nonexistent term at DInfo's compact **Lookup** prompt left the
   previous entry visible with no error message in the captured prompt or text
   pane, yet immediately accepted a valid term on the next lookup. By contrast,
   clearing `IRM.HOST&DIR` in a controlled session made `HELPSYS` print an
   explicit warning to set that directory.

These observations apply to the shipped `full.sysout` and greet file
(`MEDLEYDIR-INIT.LCOM`) of the pinned release; they are not claims about
`lisp.sysout`, `apps.sysout`, every command route, or historical D-machine
releases. For the independent offline structural inspection of `IRM.HASHFILE`
and the shipped DInfo files, see
[Medley online help and the IRM DInfo index](online-help.md).

## Browse from the background menu

**Runtime observation (expanded workspace).** On an empty region of the guest
desktop, hold the right mouse button, move onto **DInfo**, and release; then
place the new window outline with the left button. DInfo opens at **IRM Top**
with a local topic graph on the left and a read-only TEdit text pane on the
right. The expanded control bar attached above the text pane offers **Node**,
**Top**, **Parent**, **Previous**, **Next**, **Display** (`Graph`, `Menu`,
`Text`, `History`), **Find!**, and **Lookup!**.

Clicking **Lookup!** with the left button, typing `bitblt`, and pressing Return
navigated to **Moving Bits Between Bitmaps With BITBLT** under **Graphics
Output Operations**. Both the graph highlight and the node label updated, and
the `BITBLT` function entry appeared near the top of the text pane—matching
§27.5, p. 27.14 of Xerox's printed [*Interlisp-D Reference Manual*, vol. III][irm3].

**Runtime observation (compact title menu).** When DInfo is opened directly
from Lisp via `IRM.LOOKUP`, it displays a compact text-only window titled
`IRM DInfo`. Holding the **middle** button on that title bar pops up DInfo's
seven-item navigation menu (**Top**, **Parent**, **Previous**, **Next**,
**Find**, **Lookup**, and **Expanded Menu**). Move onto **Lookup** while the
middle button remains held, then release to open the `Lookup:` prompt—in one
exploratory attempt, moving and releasing as a single harness action dismissed
the menu without invoking **Lookup**. Type a term at `Lookup:` and press
Return. The prompt and display run entirely inside the Medley guest, with no
external viewer or host desktop UI involved.

![IRM DInfo’s menu showing Lookup highlighted above Expanded Menu.](../assets/medley-screenshots/dinfo-lookup-menu.png)

*Runtime observation, pinned `full.sysout` (2026-12-13): DInfo’s title menu
highlights Lookup while the middle button is held. The crop ends strictly above
the document pane, excludes the manual body, and does not show a Lookup result.
Medley interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and
other historical contributors and respective rights holders; reproduced as
fair-use scholarly evidence under the
[capture-specific rights review](../screenshot-publication-rights-review.md#medley-dinfo-lookup-menu)
with full provenance in the
[curated Medley screenshot catalog](../assets/medley-screenshots/index.md#dinfo-lookup-menu).
No endorsement is implied, and the PNG is excluded from repository-wide
software and content licenses.*

## Compare a hit, a miss, and an unconfigured HelpSys

Two isolated `full.sysout` sessions tested default registration, direct Lisp
lookup, interactive menu misses and recovery, and an explicit unconfigured
control.

### Default configuration: hit, silent miss, and recovery (Session A)

In a fresh `Exec (XCL)` window, HelpSys and DInfo were already active without
any `LOAD` call or directory assignment:

- `(fboundp 'il::helpsys)` and `(fboundp 'il::dinfo)` both returned `T`.
- `il::irm.host&dir` was bound to the guest pseudohost directory
  `{MEDLEY}<docs>dinfo>`.
- **Direct exact miss:** `(il::irm.lookup "zzzmuseumzzznosuchtopiczzz")`
  returned `NIL` and opened no DInfo window.
- **Case-folded type selector trial:** `(il::irm.lookup "bitblt" (quote il::function))`
  also returned `NIL` and displayed nothing. That probe passed a Common Lisp
  uppercase-folded symbol rather than the mixed-case `Function` selector used
  in source; a reproducible direct hit needs no type filter.
- **Direct unfiltered hit:** `(il::irm.lookup "bitblt")` requested a window
  region. After placement, `IRM DInfo` opened with the `BITBLT` entry near the
  top of the pane—and the Exec still printed `NIL`, confirming that the Lisp
  return value does not distinguish a visible hit from a miss.
- **Compact-menu silent miss:** With `BITBLT` visible, opening **Lookup** from
  the middle-button title menu and submitting `zzzmuseumzzznosuchtopiczzz`
  echoed the string at `Lookup:` and left `BITBLT` unchanged on screen. No
  not-found message appeared in the captured prompt or document pane (screen
  capture does not establish whether any audible beep occurred).
- **Recovery on the next lookup:** Opening **Lookup** again pre-filled the
  prior miss string as its default. Typing `createw` replaced it, and pressing
  Return cleared the prompt and positioned the same pane at the `CREATEW`
  entry, whose name, argument order, and `[Function]` label match the printed
  IRM, vol. III, §28.4.2, p. 28.13. A failed lookup did not block subsequent
  navigation. This exercises **Lookup**, not the separate **Find** text search.

### Unconfigured-directory control (Session B)

In a separate scratch generation, clearing the manual directory tested the
entry-point guard directly:

1. Evaluating `(setq il::irm.host&dir nil)` and calling
   `(il::helpsys 'il::bitblt nil)` returned `NIL` and displayed a visible
   warning instructing the user to set `IRM.HOST&DIR`, without opening a
   document.
2. Restoring `(setq il::irm.host&dir 'il::|{MEDLEY}<docs>dinfo>|)` recovered
   the background-menu **DInfo** workflow described above (**IRM Top** →
   expanded **Lookup!** → `bitblt`).
3. Clicking **Top!**, refocusing `Exec (XCL)`, and repeating
   `(il::helpsys 'il::bitblt nil)` again jumped to the `BITBLT` node.

This is a controlled in-memory guard test, not a fresh installation procedure,
a missing-or-corrupt hashfile test, or a cold lookup with every internal cache
cleared.

## Manual and implementation comparison

Keeping primary manual guidance, pinned source, and live runtime behavior
separate clarifies both what matches Xerox's 1986 design and where the modern
release diverges:

- **Primary manual (November 1986 Primer).** Xerox's
  [*Interlisp-D: A Friendly Primer*][primer], ch. 15, pp. 15.1–15.3, describes
  loading `HELPSYS.DCOM` and `DINFO.DCOM`, pointing `IRM.HOST&DIR` at a single
  directory holding the manual and index files (`Chap*.IRM`), launching DInfo
  from the background menu, and distinguishing index **Lookup!** (navigates to
  another node) from **Find!** (searches within the current manual entry). The
  background-menu launch, expanded control bar, and **Lookup!** destination in
  the pinned release match that account. Instead of manually loaded `.DCOM`
  modules and `Chap*.IRM` files, however, the pinned `full.sysout` preloads
  HelpSys and DInfo, ships `IRM.HASHFILE`, `IRM.DINFOGRAPH`, and 33 `.TEDIT`
  files, and sets `IRM.HOST&DIR` at startup.
- **Source-vs-manual discrepancy on `Previous!`.** The Primer describes
  **Previous!** in terms of the previously visited node, whereas the pinned
  [navigation dispatcher (`DINFO.SPECIAL.UPDATE`)][previous] follows the
  current node's structural `PREVIOUSNODE` link, keeping **History** as a
  separate control. That difference is established by source inspection; the
  **Previous!** gesture was not exercised at runtime here.
- **Pinned Medley source explains every live observation.**
  - [`LOADUP-FULL`][loadup] includes both `HELPSYS` and `DINFO` when building
    `full.sysout`, and [`MEDLEYDIR`][medleydir] initializes `IRM.HOST&DIR` to
    `(MEDLEYDIR "docs/dinfo")` via `MEDLEY-INIT-VARS`.
  - [`HELPSYS`][helpsys] checks `(NOT IRM.HOST&DIR)` before dispatch and prints
    its unavailability notice if unset.
  - [`IRM.LOOKUP`][lookup] probes the expression hashfile first through
    [`\IRM.GET.REF`][getref] (which uppercases the keyword) and returns
    immediately on a miss without touching any window. On a hit it opens the
    graph window and displays the target node—but because the outer `PROG`
    falls off its body without returning the inner `LET*` expression's
    `(LIST REF)` value, the call evaluates to `NIL` even after displaying the
    entry.
  - [`IRM.DINFOGRAPH`][graph] registers `IRM.SMART.LOOKUP` as the graph's
    `LOOKUPFN`. [`DINFO.LOOKUP`][dinfo-lookup] saves the last prompt string in
    `LOOKUP.STRING` (explaining the pre-filled default after a miss) and calls
    `LOOKUPFN` without printing a generic not-found message of its own.
  - [`DINFO.UPDATE.TEXT.DISPLAY` and `DINFO.SHOWSEL`][display] open the node's
    TEdit text range read-only and normalize the caret to the entry.
- **UI substrate (native Medley/TEdit, not CLIM).** DInfo's title-bar dispatch
  via [`\TEDIT.BUTTONEVENTFN.INTITLE`][title], `WINDOWPROP`, native popup
  menus, and TEdit stream/window calls establish that HelpSys and DInfo run on
  Interlisp's native window and TEdit substrate—not CLIM.
  [Maiko's X11 frontend (`clipping_Xbitblt`)][maiko] copies the guest display
  bitmap to X11 and is not the HelpSys or DInfo implementation.

**Limits and open questions.** These live sessions do not extract, decode for
redistribution, or republish any manual text. The Primer's `?` + Return and
`HELP` gestures, the pinned source's generic `man` command, wildcard queries,
spelling correction, multi-reference choice menus, alternate DInfo graphs,
**Find!** text-search behavior, `lisp.sysout`/`apps.sysout` registration, and
historical D-machine releases remain untested here.

## Reproduce and identify the observations

Run [`scripts/medley-computer-use.py`](../../scripts/medley-computer-use.py)
in a fresh named session against the pinned `full.sysout`. Coordinates below
are relative to the selected `Medley` X11 client window, not a host desktop.
`mouse` without `--button` moves the pointer; hold a button with
`--button N --phase down`, move, pause roughly 350 ms between pointer
transitions, and release with `--button N --phase up`. Use `type` for complete
parenthesized XCL forms (which evaluate when the closing `)` arrives) and
`key Return` to submit DInfo's word prompt.

1. **Session A (`t134-irm-help`, generation `000001-ac3566b94184`).** Click
   `Exec (XCL)` at `(210,304)` and evaluate:

   ```lisp
   (list (fboundp 'il::helpsys) (fboundp 'il::dinfo) (boundp 'il::irm.host&dir) (and (boundp 'il::irm.host&dir) il::irm.host&dir))
   (il::irm.lookup "zzzmuseumzzznosuchtopiczzz")
   (il::irm.lookup "bitblt")
   ```

   Place the requested DInfo outline with left down/up at `(621,660)`. To open
   **Lookup** from the compact title menu, press and hold middle (`--button 2`)
   at `(690,269)`, move to `(737,249)`, and release middle there. Type
   `zzzmuseumzzznosuchtopiczzz` and send `Return`; repeat the middle-title
   menu gesture, type `createw`, and send `Return`. Refocus `Exec (XCL)` with
   left down/up at `(155,398)`. (The recorded `actions.jsonl` also contains the
   exploratory `(il::irm.lookup "bitblt" (quote il::function))` trial and other
   exploratory inputs that did not establish additional workflow prerequisites.)
2. **Session B (`t134-irm-control`, generation `000001-8e8bf443dbc5`).** Click
   `Exec (XCL)` with left down/up at `(210,304)` and evaluate:

   ```lisp
   (setq il::irm.host&dir nil)
   (il::helpsys 'il::bitblt nil)
   (setq il::irm.host&dir 'il::|{MEDLEY}<docs>dinfo>|)
   ```

   Hold right (`--button 3`) on empty desktop at `(750,270)`, move to
   `(796,133)`, release right, and place the DInfo outline with left down/up at
   `(621,660)`. Click **Lookup!** with left down/up at `(688,251)`, type
   `bitblt`, and send `Return`. Click **Top!** with left down/up at `(638,176)`,
   refocus `Exec (XCL)` at `(145,398)`, and evaluate
   `(il::helpsys 'il::bitblt nil)` again.
3. **Logout and teardown.** In each session, refocus `Exec (XCL)`, type
   `(IL:LOGOUT)`, run harness `stop`, and retain the generation's `run.json`.
   In both sessions the launcher exited naturally (`returncode=0`,
   `term_sent=false`, `forced_kill=false`) before harness teardown; the harness
   stopped Xvfb with `SIGTERM` (`returncode=0`, no forced kill) and recorded
   `termination_reason=launcher_exited`, `forced_stop=false`,
   `wrapper_kill_escalated=false`, and `state_may_be_incomplete=false`. The
   harness observed wrapper exit (`natural_wrapper_exit`), not direct guest
   exit status (`direct_status_observed=false`). A private `lisp.virtualmem`
   was present after each logout—`11,709,440` bytes, SHA-256
   `0b8387afcebfc3cf70110d8abc83a1046dc5bc0fdcd1e69f1f5d856710141022` in
   Session A, and `11,805,696` bytes, SHA-256
   `b1c364f6ade4b5c805280e1a0f90df3e7ef6826cf14c4fd3c5ddfef367f89116` in
   Session B—while the read-only base `full.sysout` matched its launch digest
   after both runs. Neither private image was reopened, so
   `guest_persistence_verified=false` and `guest_save_verified=null`.

### Environment, tool, and capture provenance

Both runs took place on **2026-12-13 UTC** against release profile
[`medley-261130-635f9f8f_260319-9259716e`][release] (Medley
`635f9f8fa16766529d24b1d09987369b2bdfcc57`, Maiko
`9259716e9a797fefcdb59b6418b00f434c48dc40`). Session A used an intermediate
schema-2 record omitting the top-level `sysout` field, so
`launch_plan.source_kind=full` and `launch_plan.source_sysout_sha256` joined
with `run.json` establish its cold-launched `full.sysout`; Session B recorded
schema-2 top-level `sysout=full` with `sysout_evidence=verified-launch-plan`.

Host environment: Linux `x86_64` kernel `7.3.0`, Python `3.14.8`, Xvfb
`21.1.24` (`1280×960×24`, MIT-SHM absent, XTEST advertised, no TCP listener,
unauthenticated connections without the session cookie rejected), Bubblewrap
`0.12.0` (separate user, mount, PID, IPC, network, and UTS/hostname namespaces;
read-only release and private writable guest state in the launch plan),
`xdotool` `4.20260303.1`, `xdpyinfo` `1.4.0`, and ImageMagick `7.1.2-35`. In
both sessions the selected X11 client window was `Medley`, XID `2097153`,
`1222×822` at `(0,0)` on screen `0`.

Because the harness script evolved during Session A, match individual actions
and captures to their recorded sidecar/action digests rather than assuming one
harness revision for the whole run:

- **Session A launch and early captures (`0002`, `0003`):**
  `f91aa4ab84a5357a51ca2bc2c2351298c373c0f52f00f853f8ae6431e696bb09`
- **Session A first rendered `BITBLT` capture (`0006`):**
  `480101f67aa9b77248f10eee61a4037116d575f8bd5d05ce629d2af99364fdb8`
- **Session A exploratory title-menu capture:**
  `b0c17edd2573978cc0fba4d12f7258cb5767017a7574ad0e8235929996013e3b`
- **Session A selected title-menu capture (`0012`) and subsequent compact miss
  and hit (`0014`, `0017`):**
  `768b387ad29540a74a4f1b9587611bd7e6b656fa70ba1109ad5aef16f2039258`
- **Session B launch and all captures (`0001`, `0004`, `0006`, `0007`):**
  `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`

| Shared artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| Full Linux `x86_64` release archive | 183,306,570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| Base `full.sysout` | 11,510,272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| Greet file `MEDLEYDIR-INIT.LCOM` | 2,489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |
| Maiko `ldex` | 1,285,520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| Container `run.py` | 13,832 | `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac` |

Selected unpublished raw `1222×822` captures retained locally under ignored
`build/medley-computer-use/` (pixel digests hash decoded RGB8 row-major bytes
without alpha; `A 0012-lookup-highlight` is the source frame for the curated
[`dinfo-lookup-menu.png`](../assets/medley-screenshots/index.md#dinfo-lookup-menu)
crop):

| Session / capture | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | --- | --- |
| A `0002-registration` | `df5e9bd6259903eedfc60dfe6cc2c93adc5c98f3f82b10be77bdfcc1c7ec76e0` | `eafd0817e95d27ef7c13b45b3eeeee343e5711ed28c8de1614bbe87d7ebf5b38` |
| A `0003-exact-miss` | `8afc9c98d66622316e7f68e0700c2a0221b0a40db16b704c97914ec6e1b7166c` | `0b53b3e1416316bbd294bcba494ff2bc36d0c63391b3362ff136ce4188b289d8` |
| A `0006-rendered-bitblt` | `dc35a83243b633de7777ffe1ba6f1a2e4067af3520c320d99600e100c9f8548a` | `8064b86c0519a7d9048f5fb5f82189bcd0053fed18033dc0d0a089164685d4a6` |
| A `0012-lookup-highlight` | `3c7c045642bced0edfab306d9978c0fad79bc3817727061a1dfa0d78c40b98aa` | `78f7f946bed0c18d91c3fce93442f15bb28b0e845f98cc707fed5b99620d006c` |
| A `0014-actual-lookup-miss` | `d45f06dd16f8df6a1ea03c0b9b707a99d6749d751eab82a46a38bddaba67d568` | `f9a863a21cb1b578ac738a0594aefbec8b71e1569248c3628f6d425e971bde3f` |
| A `0017-lookup-createw-result` | `b282df7dbb06349b4648428b68446b63e1f5c75c5b8e4e2e362a0131218fc4d4` | `81f572cf013e320103dae229c90b0ba9a6e5026f5dff5c948e9cda7d4bfd8646` |
| B `0001-no-directory` | `b13742e8d8979eda3523483f7d9b0bbb473906133140982e26536ba7478f2b14` | `e51d81de0ea23982f024f81dd28fea8c042d7ceb5a4b773f6f6ff8b672668122` |
| B `0004-background-dinfo` | `bdc7e267fbf619fb18728d7ba47be1c5dd50be057904b174b8561fd25a94f9ac` | `adbbe4927cc64c76a8bb51fa95ab678a447f86baf08a8347bb8699d63ac6864c` |
| B `0006-expanded-bitblt` | `139eeaa9408139c5d151b460414767bb5b1311ffb7b937587aadbf044b81788f` | `7bfb88f399715939b43d5b4d9ee78ea3ebd020cfdbd4d36cc42490d7081f5346` |
| B `0007-helpsys-restored` | `11d31ddbfd82f9106d23eff8a5f23195096e1c60d457f5cd5231aa9aa764a347` | `047ca8620b78ec21718f48c6b3d9ee7e851347452458604cb652da6a97df20bd` |

Last verified: 2026-12-13.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[primer]: https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/198510_Koto/3102300_Interlisp-D_A_Friendly_Primer_Nov86.pdf#page=84
[irm3]: https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/198510_Koto/3101274_Interlisp-D_Vol_3_Input_Output_Oct85.pdf#page=172
[loadup]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-FULL#L82-L94
[medleydir]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/MEDLEYDIR#L25-L46
[helpsys]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/HELPSYS#L95-L132
[lookup]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/HELPSYS#L134-L161
[getref]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/HELPSYS#L1555-L1611
[graph]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/dinfo/IRM.DINFOGRAPH#L10-L11
[previous]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/DINFO#L239-L253
[dinfo-lookup]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/DINFO#L405-L431
[display]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/DINFO#L1009-L1096
[title]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-WINDOW#L1716-L1746
[maiko]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xbbt.c#L29-L54
