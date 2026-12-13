# Curated Medley runtime screenshots

This catalog records 30 active reviewed, native-scale Medley runtime visuals (28 stills
and 2 teaching animations) plus 1 retained superseded historical still
(`grapher-boxed-root.png`, 31 cataloged files total) published in the museum: an Exec
transcript for
[A first session in Medley Interlisp](../../tour/medley/guided-session.md) and
[Finding your way around Medley Interlisp](../../tour/medley/orientation.md), two editor
details for the [pinned-release editor comparison](../../medley/software.md#editor-launch-probes)
and [application atlas](../../tour/medley/applications.md), two staged action-boundary
teaching animations (the background-menu gesture for the guided tour and atlas, and the
Grapher `Border` modal edit for
[Stop 7 of the guided session](../../tour/medley/guided-session.md#7-draw-and-box-a-node-in-grapher)),
nineteen active `full.sysout` workflow, follow-up, and deep-dossier stills (plus the
retained superseded Grapher boxed-root still) for
[editor workflows](../../medley/editor-workflows.md),
[browsing and inspection](../../medley/browsing-and-inspection.md),
[EDITBM bitmap editing](../../medley/bitmap-editor.md),
[FileBrowser See](../../medley/filebrowser-see.md),
[File Package](../../medley/file-package.md),
[system observation](../../medley/system-observation.md),
[DInfo online help](../../medley/help-workflow.md),
[program analysis](../../medley/program-analysis.md),
[optional software](../../medley/optional-software.md), and
[debugging and tracing](../../medley/debugging-and-tracing.md), and six `apps.sysout`
stills for [Medley application profiles](../../medley/application-profiles.md),
[Rooms multi-room routes](../../medley/rooms-workflow.md), and
[NoteFile cold reopen](../../medley/notecards-reopen.md).

| Curated asset | Size | Embedded in | What it establishes |
| --- | --- | --- | --- |
| [`exec-label.png`](exec-label.png) | 325 × 98 | [Guided session](../../tour/medley/guided-session.md), [Orientation](../../tour/medley/orientation.md) | Prompts `2>`–`5>` in `Exec (XCL)` defining `museum-label`, calling it, and extracting `MEDLEY` via `(second *)` |
| [`sedit-definition.png`](sedit-definition.png) | 337 × 55 | [Software guide](../../medley/software.md#editor-launch-probes), [Application atlas](../../tour/medley/applications.md) | SEdit window title (`Package: XCL-USER`) and two rendered lines of the synthetic Lisp definition |
| [`tedit-scratch-text.png`](tedit-scratch-text.png) | 154 × 40 | [Software guide](../../medley/software.md#editor-launch-probes), [Application atlas](../../tour/medley/applications.md) | TEdit modified-document title (`* Museum TEdit`) above one line of synthetic typed text |
| [`background-menu-gesture.gif`](background-menu-gesture.gif) | 113 × 160 (5 frames, 3.15 s loop) | [Guided session](../../tour/medley/guided-session.md), [Application atlas](../../tour/medley/applications.md) | Right-button hold on empty desktop opening the 11-item background menu, highlighting `EXEC` while held, clearing outside the menu, and dismissing on release |
| [`sedit-edit-evaluation.png`](sedit-edit-evaluation.png) | 405 × 123 | [Editor workflows](../../medley/editor-workflows.md#sedit-change-the-live-function-and-complete-the-edit) (linked from [Guided session](../../tour/medley/guided-session.md)) | `Exec (XCL)` prompts `2>`–`6>` showing `(museum-edit-witness 8)` returning `50` before the SEdit edit and `123` afterward |
| [`tedit-put-completed.png`](tedit-put-completed.png) | 400 × 67 | [Editor workflows](../../medley/editor-workflows.md#tedit-put-a-native-document-and-get-it-into-a-new-editor) (linked from [Guided session](../../tour/medley/guided-session.md)) | TEdit status `Put to {UNIX}<state>museum-tedit-witness.tedit...done`, updated title bar, and two synthetic lines |
| [`filebrowser-recomputed.png`](filebrowser-recomputed.png) | 602 × 244 | [Browsing and inspection](../../medley/browsing-and-inspection.md#filebrowser-make-a-directory-listing-current) (linked from [Guided session](../../tour/medley/guided-session.md)) | FileBrowser after `Recompute` listing `alpha.txt;1`, `beta.txt;1`, and `gamma.txt;1` (`Total: 3 / 3 pages`) beside `FB Commands` |
| [`inspector-tagged-value.png`](inspector-tagged-value.png) | 206 × 53 | [Browsing and inspection](../../medley/browsing-and-inspection.md#inspector-return-a-live-selection-to-the-exec) (linked from [Guided session](../../tour/medley/guided-session.md)) | Inspector title `Museum: ((ALPHA 11) (BETA 22))` over `:ALPHA` and `:BETA` rows with `(11)` highlighted |
| [`grapher-boxed-root.png`](grapher-boxed-root.png) | 182 × 54 | Superseded for active embedding (retained historically; formerly in [Browsing and inspection](../../medley/browsing-and-inspection.md#grapher-make-one-node-stand-out); see [`grapher-border-action-boundaries.gif`](#grapher-border-action-boundaries)) | Historical final-frame crop showing `ROOT` boxed after `Border` (matches top 54 px of the Stop 7 clip's final frame) |
| [`dinfo-lookup-menu.png`](dinfo-lookup-menu.png) | 168 × 99 | [DInfo help workflow](../../medley/help-workflow.md#browse-from-the-background-menu) | Held `IRM DInfo` title menu highlighting `Lookup` above `Expanded Menu`, with zero manual body retained |
| [`clos-browser-synthetic-class.png`](clos-browser-synthetic-class.png) | 125 × 40 | [Application profiles](../../medley/application-profiles.md#clos-available-at-boot) | `CLOS-browser` in `apps.sysout` displaying the single synthetic class node `MUSEUM-SAMPLE` |
| [`rooms-operations-menu.png`](rooms-operations-menu.png) | 121 × 106 | [Application profiles](../../medley/application-profiles.md#rooms-from-loaded-code-to-a-live-workspace) | Rooms submenu in `apps.sysout` from `Go to Room` through highlighted `Make Door` |
| [`notecards-synthetic-card.png`](notecards-synthetic-card.png) | 299 × 58 | [Application profiles](../../medley/application-profiles.md#notecards-activation-does-not-create-a-note) | Synthetic NoteCards Text card showing guest-local NoteFile context, `* Museum card` title, and `Synthetic card body` |
| [`masterscope-refreshed-callers.png`](masterscope-refreshed-callers.png) | 300 × 193 | [Program analysis](../../medley/program-analysis.md#watch-a-call-disappear) | MasterScope returning `(MUSEUM-ROOT)` before redefinition, then `NIL` without a second `ANALYZE`, and `(CONS)` for outbound calls |
| [`sketch-palette-rectangle.png`](sketch-palette-rectangle.png) | 548 × 326 | [Optional software](../../medley/optional-software.md#sketch) | Sketch viewer showing a plain synthetic rectangle beside its attached right-hand command palette |
| [`lafite-no-mail-handler.png`](lafite-no-mail-handler.png) | 200 × 58 | [Optional software](../../medley/optional-software.md#lafite) | Lafite front panel displaying `No Mail Handler Loaded` above `Browse`, `Send Mail`, and `Quit` |
| [`debugger-breakpoint-ok-menu.png`](debugger-breakpoint-ok-menu.png) | 533 × 150 | [Debugging and tracing](../../medley/debugging-and-tracing.md#pause-a-call-then-decide-what-to-do-with-it) | Held `BREAKPOINT` menu highlighting `OK` beside the suspended `(MUSEUM-DOUBLE 7.)` stack frame |
| [`filebrowser-see-font-error.png`](filebrowser-see-font-error.png) | 179 × 31 | [FileBrowser See](../../medley/filebrowser-see.md#what-the-guest-did) | `Failed because Illegal font family` diagnostic and `{DEFAULTFONT/...}` from **See** on synthetic plain text |
| [`file-package-cold-load.png`](file-package-cold-load.png) | 476 × 168 | [File Package](../../medley/file-package.md#restore-from-the-source-file-alone) | Cold-reader Exec transcript showing `(NIL NIL)` before `IL:LOAD` and `(T (IL:MUSEUMFP29) 141)` afterward |
| [`psw-exec-backtrace.png`](psw-exec-backtrace.png) | 208 × 347 | [System observation](../../medley/system-observation.md#psw-inspect-the-keyboard-owner-and-its-stack) | Shaded `EXEC` row above the PSW command grid and attached `Process backtrace` guest Lisp frames |
| [`notecards-cold-browser.png`](notecards-cold-browser.png) | 340 × 266 | [NoteCards cold reopen](../../medley/notecards-reopen.md#part-2-reopen-a-byte-identical-copy-in-a-fresh-reader-session) | Saved one-node `Synthetic browser` card redisplaying `Synthetic root` under its `RO:` band |
| [`loops-icon-browse-class.png`](loops-icon-browse-class.png) | 192 × 29 | [Optional software](../../medley/optional-software.md#loops) | Highlighted `Loops Icon` (above `DInfo`) cascading into `Browse Class` (above `Browse File`) |
| [`inspector-property-menu.png`](inspector-property-menu.png) | 146 × 57 | [Browsing and inspection](../../medley/browsing-and-inspection.md#inspector-property-menu-routing) (linked from [window-menu spec](../../medley/window-menu-reimplementation-specification.md#inspector-alist-with-list-valued-cells)) | Selected `:ALPHA` key with the two-item `Set`/`Inspect` property popup |
| [`grapher-border-action-boundaries.gif`](grapher-border-action-boundaries.gif) | 182 × 89 (3 frames, 2.90 s loop) | [Guided session, Stop 7](../../tour/medley/guided-session.md#7-draw-and-box-a-node-in-grapher) (linked from [Browsing and inspection](../../medley/browsing-and-inspection.md#grapher-make-one-node-stand-out)) | Lower Grapher edit menu, unboxed `ROOT` after `Border` is armed, and boxed `ROOT` after a separate node click |
| [`editbm-seeded.png`](editbm-seeded.png) | 266 × 162 | [EDITBM bitmap editor](../../medley/bitmap-editor.md#transactional-edit-commit-reopen-and-abort) | Seeded `Bitmap Editor` grid and 1:1 preview showing initial pixels `(1,2)` and `(13,6)` before editing |
| [`editbm-stroke-and-erase.png`](editbm-stroke-and-erase.png) | 266 × 162 | [EDITBM bitmap editor](../../medley/bitmap-editor.md#transactional-edit-commit-reopen-and-abort) | Same `Bitmap Editor` window after held left-button L stroke and middle-button erase of `(1,2)` before **OK** |
| [`rooms-amber-back-door-original.png`](rooms-amber-back-door-original.png) | 268 × 14 | [Rooms workflow](../../medley/rooms-workflow.md#what-the-guest-demonstrated) | `Amber` label strip before visiting `Blue`: fixed `Blue` label at left beside dark inverted `Original` Back Door label at right |
| [`rooms-amber-back-door-blue.png`](rooms-amber-back-door-blue.png) | 268 × 14 | [Rooms workflow](../../medley/rooms-workflow.md#what-the-guest-demonstrated) | `Amber` label strip after returning from `Blue`: unchanged fixed `Blue` label at left beside dark inverted Back Door label now reading `Blue` |
| [`masterscope-browser-stale.png`](masterscope-browser-stale.png) | 197 × 82 | [Program analysis](../../medley/program-analysis.md#graphical-path-browser-invalidation-and-click-to-redraw) | `PATHS FROM DD-ROOT` Browser window stippled over stale `DD-ROOT`—`DD-MID`—`DD-OLD` after redefining `DD-MID` (pre-hover) |
| [`masterscope-browser-redrawn.png`](masterscope-browser-redrawn.png) | 197 × 82 | [Program analysis](../../medley/program-analysis.md#graphical-path-browser-invalidation-and-click-to-redraw) | Same `PATHS FROM DD-ROOT` window cleared and redrawn as `DD-ROOT`—`DD-MID`—`DD-NEW` after blank-interior left click |
| [`filebrowser-see-readonly-after-restore.png`](filebrowser-see-readonly-after-restore.png) | 256 × 72 | [FileBrowser See](../../medley/filebrowser-see.md#paired-native-see-test-with-one-private-courier-metrics-file) | Attached prompt `Text is read only--aborted` above `See {DSK}<state>see-input>witness.txt;1` and two synthetic lines after restoring `FONTDIRECTORIES` |

**Rights and exclusion.** Each image and animation relies on
[capture-specific U.S. fair use](../../screenshot-publication-rights-review.md#capture-specific-conclusion).
Credit Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors
and respective rights holders (see the individual reviews for NoteCards, Rooms, and
external LOOPS component credits). No affiliation or endorsement is implied, and
publication grants no sublicense in the underlying interface or software. All curated
PNG and GIF assets in this directory are excluded from any repository-wide software or
content license; raw captures, logs, sidecars, cookies, and guest state remain
unpublished in ignored build trees.

## Exec label

**Capture identity.** Session `medley-tour-workbench-20261212`, generation
`000003-6a342373b70b`, captured `2026-12-13` at `04:19:54.529 UTC`. Maiko's top-level
X11 client was titled `Medley` (window ID `2097153`, screen 0, origin `0,0`,
1222 × 822). Inside it, the boot-created Medley window was titled `Exec (XCL)`.

**Inputs and replay.** With the pinned release installed, run the
[Medley computer-use harness](../../../scripts/medley-computer-use.py) under a fresh
session name and wait for the Exec's initial prompt before sending input. In the
recorded generation, all four intents (`1, 3, 5, 7`) have linked dispatch outcomes
(`2, 4, 6, 8`). No `Return` keys were sent; each complete parenthesized expression
evaluated when its closing `)` arrived.

```sh
h=scripts/medley-computer-use.py
s=medley-label-replay
python "$h" start "$s"
# Wait for the initial prompt inside Exec (XCL).
python "$h" mouse "$s" 85 302 --button 1
python "$h" type "$s" "(defun museum-label (name) (list 'exhibit name))"
python "$h" type "$s" "(museum-label 'medley)"
python "$h" type "$s" '(second *)'
# Wait for MEDLEY and the next numbered prompt before capture.
python "$h" screenshot "$s" exec-label
python "$h" stop "$s"
```

**Release identity.** [Medley release `medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e):
Medley revision `635f9f8fa16766529d24b1d09987369b2bdfcc57`, Maiko revision
`9259716e9a797fefcdb59b6418b00f434c48dc40`. This was a cold launch directly from the
read-only release `full.sysout`, not from a copy placed in or resumed from the
writable guest directory.

| Input | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` | 183306570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `full.sysout` | 11510272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `ldex` | 1285520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| `MEDLEYDIR-INIT.LCOM` | 2489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |

**Isolation and tools.** Linux x86-64, kernel 7.3.0; private Xvfb root screen
1280 × 960 × 24 with TCP listening disabled, XTEST advertised, MIT-SHM absent, and
unauthenticated connections without the private cookie rejected. Launcher preflight
recorded a Bubblewrap launch plan with user, mount, PID, IPC, network, and UTS
isolation, read-only release, X socket, authority, and runtime dependencies, and a
private writable state directory. That record is launch-plan evidence, not a separate
kernel trace of namespace operations.

| Tool | Version, if reported | SHA-256 |
| --- | --- | --- |
| Harness `medley-computer-use.py` | session build | `21bfc6ce418a0e91e31a4ebc3dacc81653252cbb7d7e22e815438b3369ee612f` |
| Launcher `run.py` | session build | `00f6ae23df9baabd99ccd54b79fde64dfe4281181eae497779e17d5b1edd4878` |
| Launcher module `fetch.py` | session build | `2ec9f5237d5dea21891c48e1f51ee8e5c1f7d53615457791f7ae2b268d385358` |
| Python | 3.14.8 | `5c4a05f602b2e901adf6065899af4659229fb7e1290d6da3c3eb8f07e9a1f4a5` |
| Xvfb | X.Org Server 21.1.24 | `492845a50620393ce0dab733c40e09c24a10d188e1df241831253fe6de3de6b5` |
| Bubblewrap | 0.12.0 | `5616498792a5737c97e535d064461fb68c44d03420d6a9c69eb7b7fbcd8ff0bb` |
| `xdotool` | 4.20260303.1 | `2576da9b9e3ec315ef6e7670cfad9f8d303d974d70a9187282fb0cd78c23a20a` |
| `xdpyinfo` | 1.4.0 | `608fca5b3118d7f0b7e4e46d09222dfbda6d8b66a8f2fb402fd197d7a7267711` |
| ImageMagick `magick` | 7.1.2-35 | `e9c890e762be480f62bbfd330fd55b20e5927f84c93baf7e72dd8332ccde384d` |

**Frame and excerpt.** Native scale with no resampling, annotation, or compositing.
The zero-based crop `325x98+10+289` was cut from the full client frame with
`magick SOURCE -crop 325x98+10+289 +repage -strip OUTPUT`. Pixel digests hash decoded
RGB8 bytes in row-major order without alpha.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0001-exec-label.png` (unpublished source) | 1222 × 822 | 5662 | `c86940cdce1c8d5b0467432c00513cb1922b646a53cba4ff158c79f37ea93555` | `620f90baabd185bfd689573057f47e64d31b9ed3d9dfa85ded7f32f6a6ca172e` |
| [`exec-label.png`](exec-label.png) | 325 × 98 | 869 | `cc4bbdc2fac30966c669d7b5ce78d5f7d3e4b1769e64b74105b3d098159663c7` | `ebf70e5188a1b9f1af795e56fabd3febe98e69811e7328e33b6a094b4afa46e7` |

**Termination.** Joined from the same generation's `run.json`: the host forced
termination at `04:20:05.119 UTC` without a guest logout. It sent `SIGTERM` to the
launcher (return code `−15`) and to Xvfb (return code `0`); this does not establish
which signal Maiko itself received. Afterward, the launcher, Xvfb, and supervisor
were all no longer live. The legacy `forced_stop=false` flag indicates only that the
host wrapper did not escalate to `SIGKILL`—not an orderly guest shutdown. The run
records `state_may_be_incomplete=true`, `guest_persistence_verified=false`, and
`private_sysout.status=absent`; the read-only base `full.sysout` matched its launch
digest.

## Editor details

These two separately captured `full.sysout` excerpts support only
[the source and manual comparison](../../medley/software.md#editor-launch-probes);
see the [image-specific review](../../screenshot-publication-rights-review.md#medley-sedit-definition-and-tedit-scratch-text).
Both displayed samples are museum-authored. Neither still demonstrates editing and
committing a definition, saving a document, or applying text styles.

**Sessions and inputs** (all timestamps UTC on `2026-12-13`). Both runs used the same
[release and tools recorded above](#exec-label), except that SEdit's launch-time
harness SHA-256 was `3ee991de308b6e64e4b95f7a1265358ca0c379a8a5149a70547a05d3aedda48e`.
Each ran on its own private Xvfb display and captured the same client title and
geometry (`Medley`, window ID `2097153`, screen 0, origin `0,0`, 1222 × 822). Both
sidecars record XTEST advertised, MIT-SHM absent, and unauthenticated connections
without the cookie rejected.

- **SEdit (`med-editors-probe`, generation `000001-711e5b87ebcc`, captured `04:20:24.007`):**
  In `Exec (XCL)`, type `(defun museum-editor-probe (x) (+ x 42))` and send `Return`,
  then type `(progn (il:editmode 'il:display) (il:editf museum-editor-probe))` and
  send `Return`. The first left-button attempt—button-1 down at `(560,219)` and up at
  `(1050,465)`—did not open the editor. A second gesture moved to `(620,250)`, pressed
  button-1 down there, moved to `(1110,550)` with button-1 held, and released
  button-1. The screenshot follows that successful sweep. Every intent (odd sequences
  `1–19`) has a matching dispatched outcome; all coordinates are relative to the
  `Medley` X11 client.
- **TEdit (`med-editors-tedit`, generation `000001-97d8a4e36fff`, captured `04:20:57.976`):**
  In `Exec (XCL)`, type
  `(il:tedit nil (il:createw (il:createregion 580 120 520 350) "Museum TEdit"))`.
  After TEdit opened, type `Museum text probe` with no pointer click and no `Return`.
  Both intents (`1, 3`) have matching dispatched outcomes.

**Frames and crops.** Cut at native scale with the same ImageMagick pipeline
(`+repage -strip`), with no resampling, annotation, or compositing: `337x55+0+21` for
SEdit and `154x40+580+327` for TEdit. Pixel digests hash decoded RGB8 bytes in
row-major order without alpha.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0005-sedit-sweep.png` (unpublished source) | 1222 × 822 | 2715 | `e91fb212c7e298ddd50db65cd033042a4a2c61a5ab44914a6bcb31a82d1ec9ce` | `da5a2780acf0e5e00ab6e289752b031f7f256c933146885ece12f5020bb514c0` |
| [`sedit-definition.png`](sedit-definition.png) | 337 × 55 | 618 | `bc5c11a9dfa6303a1db9cdc0727e1466092cebf7215256fd396cdcad7f87d42e` | `f05951b12988f3a3ba60cd2473261a9e1cb8ce0bef1927cf0cc17b4bc382472b` |
| `0002-tedit-inserted.png` (unpublished source) | 1222 × 822 | 5729 | `658fc71336021e7015c2a664b317cda44b4a9c06ef22e2050a81b807fadc544a` | `3ecd5c9acaab991d3bc322b074c32c86b4d07d62b196cf262d7de27ec356d01b` |
| [`tedit-scratch-text.png`](tedit-scratch-text.png) | 154 × 40 | 305 | `f230722d684d895226dd3e17cf983163e152a7d342cc31adc9958a8d933cf5bd` | `dbdec01b08cf0aeb83d1913be8bbefd9e25d0e61b4968189605c37f45fc1b601` |

**Termination.** Joined from each generation's `run.json`: the host forced
termination without guest logout at `04:20:44.681 UTC` for SEdit and `04:21:09.568 UTC`
for TEdit. Both stops sent `SIGTERM` to the launcher (return code `−15`) and to Xvfb
(return code `0`); Maiko's own terminating signal is not established. In both records
`forced_stop=false` means no wrapper `SIGKILL` escalation, `state_may_be_incomplete=true`,
and `guest_persistence_verified=false`. No private sysout existed after either stop,
and the read-only base `full.sysout` matched its launch digest.

## Background menu gesture

This five-frame, native-scale teaching animation supports the background-menu gesture
explanation in [A first session in Medley Interlisp](../../tour/medley/guided-session.md)
and the Animated gesture guide in the
[Medley application atlas](../../tour/medley/applications.md); see the
[image- and sequence-specific review](../../screenshot-publication-rights-review.md#medley-background-menu-gesture-animation).
It retains ordered action-boundary captures from one coherent harness interaction, not
a continuous real-time recording. The crop omits the cursor and does not establish
submenu opening or command execution.

**Capture identity.** Session `med-visual-xcl-tour-t13g`, generation
`000001-64d6b7f66499`, captured `2026-12-13` UTC. All five frames came from the same
private X11 client titled `Medley` (window ID `2097153`, screen 0, origin `0,0`,
1222 × 822) on a private Xvfb root screen (`1280 × 960 × 24`, TCP listening disabled,
XTEST advertised, MIT-SHM absent, unauthenticated connections without the private
cookie rejected).

**Release, isolation, and tools.** Cold launch from the read-only packaged `full.sysout`
of [Medley release `medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e)
(Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57`, Maiko
`9259716e9a797fefcdb59b6418b00f434c48dc40`). The launcher preflight recorded a
Bubblewrap launch plan with user, mount, PID, IPC, network, and UTS isolation, read-only
release, X socket, authority, and runtime libraries, and an isolated writable guest
state directory (launch-plan evidence, not a separate kernel trace). Release archive,
base `full.sysout`, `ldex`, `MEDLEYDIR-INIT.LCOM`, host kernel (Linux x86-64 `7.3.0`),
`fetch.py`, Python `3.14.8`, Xvfb `21.1.24`, Bubblewrap `0.12.0`, `xdotool`
`4.20260303.1`, `xdpyinfo` `1.4.0`, and ImageMagick `magick` `7.1.2-35` (used for both
capture and GIF encoding) match the byte sizes and SHA-256 digests recorded in
[Exec label](#exec-label). Session-specific script digests:

| Script | Bytes | SHA-256 |
| --- | ---: | --- |
| Harness `medley-computer-use.py` | 38761 | `768b387ad29540a74a4f1b9587611bd7e6b656fa70ba1109ad5aef16f2039258` |
| Launcher `run.py` | 13832 | `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac` |

**Inputs and replay.** Coordinates are relative to the `Medley` X11 client. Wait for
the booted desktop, then capture a screenshot after each listed action. An unused
warm-up capture (`0001`) preceded all inputs. All five input intents (`1, 3, 5, 7, 9`)
have matching dispatched XTEST outcomes (`2, 4, 6, 8, 10`).

```sh
h=scripts/medley-computer-use.py
s=medley-bg-menu-replay
python "$h" start "$s" --sysout full
# Wait for the booted desktop, then capture after each action:
python "$h" mouse "$s" 683 293                              # frame 0002 (intent/outcome 1/2)
python "$h" mouse "$s" 683 293 --button 3 --phase down      # frame 0003 (intent/outcome 3/4)
python "$h" mouse "$s" 731 260                              # frame 0004 (intent/outcome 5/6; button 3 held)
python "$h" mouse "$s" 683 293                              # frame 0005 (intent/outcome 7/8; held outside)
python "$h" mouse "$s" 683 293 --button 3 --phase up        # frame 0006 (intent/outcome 9/10)
python "$h" stop "$s"
```

**Frames, crop, and encoding.** Identical spatial crop `113x160+677+141` on every
frame with no resampling, overlays, annotations, compositing, or synthesized movement.
Pixel digests hash decoded RGB8 bytes in row-major order without alpha; every decoded
GIF frame hash matches its native-scale raw crop pixel digest bit-for-bit.

| Unpublished raw PNG (1222 × 822) | Captured UTC | Raw bytes | Raw PNG SHA-256 | Raw pixel SHA-256 | Decoded crop / GIF frame pixel SHA-256 | Delay |
| --- | --- | ---: | --- | --- | --- | ---: |
| `0002-menu-ready.png` | `04:41:58.704` | 4833 | `8ae9f79daf83b7f3342f52c5751d1aaf5ed597945e482c21207a5780bcfa138e` | `b580efc88c7cc3a37070f9a0e3b94b9d2b84cfac0b5d38f9683c58ce32ed5a3d` | `74950354bbb604bbbd9e7abd7bed69bd8c09b5e285e2149a49d9d6d82b6db1f3` | 55 cs |
| `0003-menu-pressed.png` | `04:41:59.082` | 5648 | `6fe3f5ad3f46fbb17090a539b5c3fdbd18c401486d5afe83024f182e2ce95cde` | `24263bd142c1571b62e14f8d5ff3ee47bcc9268611486f3a5bdc6368735a6307` | `18648de3bfc4271829a088527e3bc737c175645263c0394c9f020c84f22730cc` | 65 cs |
| `0004-menu-held-exec.png` | `04:42:06.912` | 5687 | `18c8014aeae4baa727c5b8dcd56583e354e2146902905126273094769968c718` | `82a47d08ecd5e536246b51e2db1b83bb418926dfb0fe5d84f1399025ebee9cd5` | `e93f5c4bae0dad42162ed0d3ba8bdb65db2a00ac707c4897f37b117c6e7c62c6` | 75 cs |
| `0005-menu-held-outside.png` | `04:42:15.539` | 5457 | `8b469b00f1fe73787191e8efd6e57fa7898ff4b4c08b3c200031a272d9508479` | `c789cd06a6374da64efdfaeece52617735c5a4d5fe3cf1e09cd67e5b3282698c` | `18648de3bfc4271829a088527e3bc737c175645263c0394c9f020c84f22730cc` | 60 cs |
| `0006-menu-released.png` | `04:42:15.908` | 4844 | `4615bc98b0de91cc483c384b1139a6c243cc710188f53d10d17df2bd63a85039` | `ad8d213903891c0bb3c700e0c792207f75327b43106a7120d74c341d06a85b60` | `74950354bbb604bbbd9e7abd7bed69bd8c09b5e285e2149a49d9d6d82b6db1f3` | 60 cs |

Assembled with ImageMagick `magick` `7.1.2-35` (`e9c890e762be480f62bbfd330fd55b20e5927f84c93baf7e72dd8332ccde384d`), where `A`–`E` are the five raw PNGs above in order:

```sh
magick \( -delay 55 A \) \( -delay 65 B \) \( -delay 75 C \) \( -delay 60 D \) \( -delay 60 E \) \
  -crop 113x160+677+141 +repage -strip -dispose None -loop 0 background-menu-gesture.gif
```

| Curated GIF | Dimensions | Frames | Loop duration | Repeat | Bytes | GIF SHA-256 |
| --- | --- | ---: | --- | --- | ---: | --- |
| [`background-menu-gesture.gif`](background-menu-gesture.gif) | 113 × 160 | 5 (3 distinct states) | 3.15 s | Infinite (`-loop 0`) | 5051 | `dc789b5d903dbd4bfbd9d3a8ab9dbf54227cfc6227ed114aef1554520dab1446` |

**Termination.** Joined from the same generation's `run.json`: `stop_requested` at
`04:42:16.163 UTC` with no direct guest exit observed. The host sent `SIGTERM` to the
launcher (return code `−15`) and to Xvfb (return code `0`), with no wrapper `SIGKILL`
escalation and no live launcher, Xvfb, or supervisor afterward. Recorded flags:
`forced_stop=true`, `wrapper_kill_escalated=false`, `state_may_be_incomplete=true`,
`guest_persistence_verified=false`, and `guest_save_verified=null`. No private sysout
existed afterward, and the read-only base `full.sysout` matched its launch digest. This
is neither an orderly guest logout nor proof of which signal Maiko itself received.

## SEdit edit evaluation

This native-scale `Exec (XCL)` transcript excerpt is embedded in the live SEdit commit
probe in [editor workflows](../../medley/editor-workflows.md#sedit-change-the-live-function-and-complete-the-edit)
([A first session in Medley Interlisp](../../tour/medley/guided-session.md) links to
that dossier without embedding the image); see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-sedit-live-edit-evaluation).
It shows only the `Exec (XCL)` before-and-after evaluation (`50` then `123`); it does
not display the SEdit window, mouse selection, or commit gesture.

**Capture identity and tools.** Session `med-sedit-live-t131`, generation
`000001-c565e9349fd5`, captured `2026-12-13` at `04:42:19.294 UTC`. Same pinned release
(`medley-261130-635f9f8f_260319-9259716e`), cold-launched `full.sysout` (`sysout=full`,
`source_kind=full`), client window (`Medley`, ID `2097153`, screen 0, origin `0,0`,
1222 × 822), private Xvfb policy, Bubblewrap launch-plan isolation, `run.py`
(`7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`), `fetch.py`, and
system tools recorded in [Background menu gesture](#background-menu-gesture), with
harness SHA-256 differences: launch harness `480101f67aa9b77248f10eee61a4037116d575f8bd5d05ce629d2af99364fdb8`
(35355 bytes); capture harness `f91aa4ab84a5357a51ca2bc2c2351298c373c0f52f00f853f8ae6431e696bb09`;
input-log harness digests `480101f67aa9b77248f10eee61a4037116d575f8bd5d05ce629d2af99364fdb8`,
`768b387ad29540a74a4f1b9587611bd7e6b656fa70ba1109ad5aef16f2039258`, and
`b0c17edd2573978cc0fba4d12f7258cb5767017a7574ad0e8235929996013e3b`.

**Inputs (client coordinates; all intents `1–25` matched `dispatched` XTEST outcomes `2–26`):**
move to `(268,300)`; type `(defun museum-edit-witness (x) (+ x 42))`; type
`(museum-edit-witness 8)`; type `(progn (il:editmode 'il:display) (il:editf museum-edit-witness))`;
button-1 up at `(620,250)` (exploratory cleanup), button-1 down at `(620,250)`,
button-2 up at `(1110,550)` (exploratory), button-1 up at `(1110,550)` (completing the
region sweep); middle-button down and up at `(648,295)` inside SEdit; type `73`; send
`ctrl+x`; type `(museum-edit-witness 8)`. `dispatched` records host XTEST delivery, not
guest Lisp interpretation.

**Frame and crop.** Native scale, spatial crop only via
`magick SOURCE -crop 405x123+9+291 +repage -strip OUTPUT`. Pixel digests hash decoded
RGB8 bytes in row-major order without alpha.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0005-sedit-after.png` (unpublished source) | 1222 × 822 | 6937 | `e5fafa174e36d68681e9c4217cbf352fa6001de8463d82c0574968de66181f75` | `99e5c411ff48028acc7fe23019995d41654e974160b60a124320bc8d8a4a1422` |
| [`sedit-edit-evaluation.png`](sedit-edit-evaluation.png) | 405 × 123 | 1049 | `2af97eaf01333f50fb9f9b14fdc8aad8dff0412589b93b24634c5f5f0a12ec4e` | `7d68cb294d80266350a7ad01f6ed021a4dabe97628c317785062aa190a918d88` |

**Termination.** Joined from `run.json`: `termination_reason=launcher_exited` at
`04:43:06.572 UTC`; launcher exited naturally (`returncode=0`, `term_sent=false`,
`forced_kill=false`); host sent `SIGTERM` to Xvfb (`returncode=0`). Recorded flags:
`forced_stop=false`, `wrapper_kill_escalated=false`, `state_may_be_incomplete=false`,
`guest_exit.kind=natural_wrapper_exit` (`direct_status_observed=false`),
`guest_save_verified=null`, and `guest_persistence_verified=false`. A private
`lisp.virtualmem` was present afterward (`11575296` bytes, SHA-256
`cbfa47a9bd398190b313776ef20f9d1566bd77e28a328faabe1256b4b56d5b03`); presence of that
file is not by itself a verified resume check. The read-only base `full.sysout` matched
its launch digest.

## TEdit Put completed

This native-scale TEdit crop is embedded in the persistence probe in
[editor workflows](../../medley/editor-workflows.md#tedit-put-a-native-document-and-get-it-into-a-new-editor)
([A first session in Medley Interlisp](../../tour/medley/guided-session.md) links to
that dossier without embedding the image); see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-tedit-put-completion).
It establishes the `Put ...done` message and updated document title bar; reopening the
written file in a fresh TEdit window is documented separately and not shown here.

**Capture identity and tools.** Session `med-tedit-t131`, generation
`000001-ec902f438697`, captured `2026-12-13` at `04:42:05.325 UTC`. Same pinned release,
cold-launched `full.sysout` (`sysout=full`, `source_kind=full`), client window
(`Medley`, ID `2097153`, 1222 × 822), private Xvfb policy, Bubblewrap launch-plan
isolation, `run.py`, `fetch.py`, and system tools recorded in
[Background menu gesture](#background-menu-gesture), with harness SHA-256 differences:
launch harness `480101f67aa9b77248f10eee61a4037116d575f8bd5d05ce629d2af99364fdb8`
(35355 bytes); capture harness `f91aa4ab84a5357a51ca2bc2c2351298c373c0f52f00f853f8ae6431e696bb09`;
input-log harness digests `480101f67aa9b77248f10eee61a4037116d575f8bd5d05ce629d2af99364fdb8`
and `b0c17edd2573978cc0fba4d12f7258cb5767017a7574ad0e8235929996013e3b`.

**Inputs (client coordinates; all intents `1–27` matched `dispatched` XTEST outcomes `2–28`):**
move to `(268,300)`; type
`(il:tedit nil (il:createw (il:createregion 580 120 520 350) "Museum TEdit"))`; type
`Sparrow trail: text written in TEdit.`, send `Return`, type
`Second line: reopen witness 73.`; exploratory right-button attempts at `(890,416)` and
`(890,336)`→`(885,395)`; middle-button down on title bar at `(890,336)`, release at
`(940,211)` (after an exploratory button-3 up at `(940,211)`) to choose `Put`; type
`{UNIX}<state>museum-tedit-witness.tedit` and send `Return`.

**Frame and crop.** Native scale, spatial crop only via
`magick SOURCE -crop 400x67+580+309 +repage -strip OUTPUT`. Pixel digests hash decoded
RGB8 bytes in row-major order without alpha.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0007-tedit-saved.png` (unpublished source) | 1222 × 822 | 6536 | `ac13a47cd5d98c1d3008ccb6356406fb7b1b367322c8fdff92df37ef47138f4e` | `bcdf6d71feae2914b7ae2cc1b827438d0dec062dfc5e365389f3c2735ef90d92` |
| [`tedit-put-completed.png`](tedit-put-completed.png) | 400 × 67 | 1082 | `f0c7b9d19903d039fef15451ced838a4bde0e599e3f7e0a8f0d679fca86b3e3b` | `c4b36114058b2974c16d3e93c429590a8496e0fb6fc0b56ae9c504124f771091` |

**Termination.** Joined from `run.json`: `termination_reason=launcher_exited` at
`04:43:31.145 UTC`; launcher exited naturally (`returncode=0`, `term_sent=false`,
`forced_kill=false`); host sent `SIGTERM` to Xvfb (`returncode=0`). Recorded flags:
`forced_stop=false`, `wrapper_kill_escalated=false`, `state_may_be_incomplete=false`,
`guest_exit.kind=natural_wrapper_exit` (`direct_status_observed=false`),
`guest_save_verified=null`, and `guest_persistence_verified=false`. A private
`lisp.virtualmem` was present afterward (`11629568` bytes, SHA-256
`cb423c6b14357457dd9565a62ba1a684d2b96ac530fb8088ba58e18d9fd214bb`); the read-only base
`full.sysout` matched its launch digest.

## FileBrowser recomputed

This native-scale FileBrowser excerpt is embedded in the directory-refresh workflow in
[browsing and inspection](../../medley/browsing-and-inspection.md#filebrowser-make-a-directory-listing-current)
([A first session in Medley Interlisp](../../tour/medley/guided-session.md) links to
that dossier without embedding the image); see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-filebrowser-recomputed-listing).
It documents `Recompute` folding a newly added third synthetic file into the listing
and counter (`Total: 3 / 3 pages`); it is not a deletion operation or evidence that
every `Recompute` sub-option was exercised.

**Capture identity and tools.** Session `t13b-files`, generation `000001-900ba0e9fb3d`,
captured `2026-12-13` at `04:41:21.702 UTC`. Intermediate schema-2 record omitting the
top-level `sysout` field; `launch_plan.source_kind=full` and
`launch_plan.source_sysout_sha256` (`895cf07709be...`) joined with `run.json` establish
the cold-launched pinned `full.sysout`. Same pinned release, client window (`Medley`,
ID `2097153`, 1222 × 822), private Xvfb policy, Bubblewrap launch-plan isolation,
`run.py`, `fetch.py`, and system tools recorded in
[Background menu gesture](#background-menu-gesture), with harness SHA-256 differences:
launch harness `f91aa4ab84a5357a51ca2bc2c2351298c373c0f52f00f853f8ae6431e696bb09`
(32808 bytes); capture harness `480101f67aa9b77248f10eee61a4037116d575f8bd5d05ce629d2af99364fdb8`;
input-log harness digests `480101f67aa9b77248f10eee61a4037116d575f8bd5d05ce629d2af99364fdb8`
and `f91aa4ab84a5357a51ca2bc2c2351298c373c0f52f00f853f8ae6431e696bb09`.

**Inputs and fixture setup (client coordinates; all intents `1–29` matched `dispatched` XTEST outcomes `2–30`):**
Before launch, the host fixture created scratch `alpha.txt` and `beta.txt` inside the
guest's private `browser-demo` directory (no real or user files). In `Exec (XCL)`,
left-click `(210,304)` and type
`(il:filebrowser "{DSK}/state/browser-demo/*" nil (list 440 220 600 370))`; interact
with the listing and `FB Commands` strip (`(475,326)`, `(994,338)`/`(994,340)`,
`(995,432)`, `(1125,461)`); create scratch `gamma.txt` in the guest fixture directory
before intent `27`; then left-button press and release `Recompute` at `(989,418)`.

**Frame and crop.** Native scale, spatial crop only via
`magick SOURCE -crop 602x244+440+210 +repage -strip OUTPUT`. Pixel digests hash decoded
RGB8 bytes in row-major order without alpha.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0010-recomputed.png` (unpublished source) | 1222 × 822 | 7925 | `048baeae5a235c3102ada57d37942588e274a7d0e4cbf1f457c07b4d3cda096e` | `7960792d23aa8b4f3945bc3ed960990cbdd4b9857a96443ea41fc2a8de009dbc` |
| [`filebrowser-recomputed.png`](filebrowser-recomputed.png) | 602 × 244 | 2482 | `7720ed639bce01ffaa91541b8d4393a34a69c41a942dbe5fb9f920881604c148` | `6d44c84d75e074609ecb7687617c237533c8595853e950913c35b18160d8bb9e` |

**Termination.** Joined from `run.json`: `termination_reason=stop_requested` at
`04:42:06.129 UTC`, no direct guest exit observed (`guest_exit.kind=not_observed`).
Host sent `SIGTERM` to the launcher (`returncode=-15`) and Xvfb (`returncode=0`), with
no `SIGKILL` escalation. Recorded flags: `forced_stop=true`,
`wrapper_kill_escalated=false`, `state_may_be_incomplete=true`,
`guest_save_verified=null`, `guest_persistence_verified=false`, and
`private_sysout.status=absent`; the read-only base `full.sysout` matched its launch
digest.

## Inspector tagged value

This native-scale Inspector excerpt is embedded in the selection and tagging workflow
in [browsing and inspection](../../medley/browsing-and-inspection.md#inspector-return-a-live-selection-to-the-exec)
([A first session in Medley Interlisp](../../tour/medley/guided-session.md) links to
that dossier without embedding the image); see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-inspector-tagged-value).
It documents the title tag `Museum:` and highlighted nested value `(11)`; evaluator
transfer (`IT`) and behavior on other object types are not established by the still
alone.

**Capture identity and tools.** Session `t13b-inspect`, generation
`000001-cd3a84e424fb`, captured `2026-12-13` at `04:41:55.168 UTC`. Intermediate
schema-2 record omitting the top-level `sysout` field; `launch_plan.source_kind=full`
and `launch_plan.source_sysout_sha256` joined with `run.json` establish the
cold-launched pinned `full.sysout`. Same pinned release, client window (`Medley`, ID
`2097153`, 1222 × 822), private Xvfb policy, Bubblewrap launch-plan isolation,
`run.py`, `fetch.py`, and system tools recorded in
[Background menu gesture](#background-menu-gesture), with harness SHA-256 differences:
launch harness `f91aa4ab84a5357a51ca2bc2c2351298c373c0f52f00f853f8ae6431e696bb09`
(32808 bytes); capture harness `768b387ad29540a74a4f1b9587611bd7e6b656fa70ba1109ad5aef16f2039258`;
input-log harness digests `480101f67aa9b77248f10eee61a4037116d575f8bd5d05ce629d2af99364fdb8`,
`768b387ad29540a74a4f1b9587611bd7e6b656fa70ba1109ad5aef16f2039258`, and
`f91aa4ab84a5357a51ca2bc2c2351298c373c0f52f00f853f8ae6431e696bb09`.

**Inputs (client coordinates; all intents `1–45` matched `dispatched` XTEST outcomes `2–46`):**
left-click `(210,304)` and type
`(il:inspect (list (list :alpha 11) (list :beta 22)) nil (il:createw (il:createregion 510 290 340 220) "Synthetic list"))`;
exploratory clicks at `(248,296)` and `(620,296)`; title-bar middle-button menu drags
from `(670,296)` to `(703,251)` and `(710,276)`, selecting the `(11)` value at
`(573,314)` and probing `(identity il::it)` in `Exec (XCL)` at `(210,340)`; then
title-bar middle-button drag from `(670,296)` to `(705,288)` (`Tag`), typing `Museum`
and `Return`.

**Frame and crop.** Native scale, spatial crop only via
`magick SOURCE -crop 206x53+510+289 +repage -strip OUTPUT`. Pixel digests hash decoded
RGB8 bytes in row-major order without alpha.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0014-tagged.png` (unpublished source) | 1222 × 822 | 6346 | `04e4ff89556a34bc50b295f7cdf345f0c9828e15e49bbc56ff05c0e7a975c8fd` | `15dca950346b4a8d68cef4e47c1db49ff6e7cdbb66fdadf1a6e7db305c7efec2` |
| [`inspector-tagged-value.png`](inspector-tagged-value.png) | 206 × 53 | 447 | `b38580479c1dcc43d3549a29f8c6b5961e3249d60843a89bc58c2b3f4bda7a74` | `aac50617294e74fb937f67d46631ef31f754c1480281a720fb689c2652dce995` |

**Termination.** Joined from `run.json`: `termination_reason=stop_requested` at
`04:42:15.241 UTC`, `guest_exit.kind=not_observed`. Host sent `SIGTERM` to the launcher
(`returncode=-15`) and Xvfb (`returncode=0`), with no `SIGKILL` escalation. Recorded
flags: `forced_stop=true`, `wrapper_kill_escalated=false`,
`state_may_be_incomplete=true`, `guest_save_verified=null`,
`guest_persistence_verified=false`, and `private_sysout.status=absent`; the read-only
base `full.sysout` matched its launch digest.

## Grapher boxed root

**Superseded for active embedding (retained historically).** This native-scale Grapher
excerpt was previously embedded in
[browsing and inspection](../../medley/browsing-and-inspection.md#grapher-make-one-node-stand-out)
and is now superseded for active display by the three-frame
[Grapher Border action-boundary clip](#grapher-border-action-boundaries) embedded at
[Stop 7 of A first session in Medley Interlisp](../../tour/medley/guided-session.md#7-draw-and-box-a-node-in-grapher)
(its 182 × 54 pixels match the top 54 rows of that clip's final frame); see the
[superseded historical review](../../screenshot-publication-rights-review.md#medley-grapher-boxed-root).
The original provenance record below is preserved verbatim.
It shows the visible rectangular border applied to `ROOT` inside the synthetic
four-node tree; no underlying Lisp object mutation is inferred from the still.

**Capture identity and tools.** Session `t13b-graph`, generation `000001-e5f88e331c80`,
captured `2026-12-13` at `04:42:05.503 UTC`. Intermediate schema-2 record omitting the
top-level `sysout` field; `launch_plan.source_kind=full` and
`launch_plan.source_sysout_sha256` joined with `run.json` establish the cold-launched
pinned `full.sysout`. Same pinned release, client window (`Medley`, ID `2097153`,
1222 × 822), private Xvfb policy, Bubblewrap launch-plan isolation, `run.py`,
`fetch.py`, and system tools recorded in
[Background menu gesture](#background-menu-gesture), with harness SHA-256 differences:
launch harness `f91aa4ab84a5357a51ca2bc2c2351298c373c0f52f00f853f8ae6431e696bb09`
(32808 bytes); capture harness `768b387ad29540a74a4f1b9587611bd7e6b656fa70ba1109ad5aef16f2039258`;
input-log harness digests `480101f67aa9b77248f10eee61a4037116d575f8bd5d05ce629d2af99364fdb8`
and `768b387ad29540a74a4f1b9587611bd7e6b656fa70ba1109ad5aef16f2039258`.

**Inputs (client coordinates; all intents `1–29` matched `dispatched` XTEST outcomes `2–30`):**
left-click `(210,304)` and type
`(il:showgraph (il:layoutsexpr '(root (left leaf) right)) (il:createw (il:createregion 575 300 350 220) "Synthetic tree") nil nil t t)`;
two exploratory right-button menu drags from `(680,360)` to `(682,385)` and `(674,411)`;
re-focus `Exec (XCL)` at `(210,345)` and re-run the same `il:showgraph` expression to
restore a clean graph; right-button drag from `(680,360)` to `(682,334)` (`Border`);
left-button press and release on `ROOT` at `(597,315)`.

**Frame and crop.** Native scale, spatial crop only via
`magick SOURCE -crop 182x54+575+280 +repage -strip OUTPUT`. Pixel digests hash decoded
RGB8 bytes in row-major order without alpha.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0010-bordered.png` (unpublished source) | 1222 × 822 | 6424 | `693d3373cc8b901a5a1191f0de7e1ca0814f2ba678f83dc139461bc98370d99e` | `6fc9fa16f4ce4e5c26fc2a9c45e3cde6e3852dfe98801f9bd3040b5121f4abcc` |
| [`grapher-boxed-root.png`](grapher-boxed-root.png) | 182 × 54 | 373 | `4e836036cbf35e12b6eb6c0a382e6942de1e3c2dd61fc598187b313f352e6e2d` | `80acd205c60d834b7a3162acd349a73cc8442b3b8e962228de781e79dcca7e4a` |

**Termination.** Joined from `run.json`: `termination_reason=stop_requested` at
`04:42:29.749 UTC`, `guest_exit.kind=not_observed`. Host sent `SIGTERM` to the launcher
(`returncode=-15`) and Xvfb (`returncode=0`), with no `SIGKILL` escalation. Recorded
flags: `forced_stop=true`, `wrapper_kill_escalated=false`,
`state_may_be_incomplete=true`, `guest_save_verified=null`,
`guest_persistence_verified=false`, and `private_sysout.status=absent`; the read-only
base `full.sysout` matched its launch digest.

## DInfo Lookup menu

This native-scale `IRM DInfo` title-menu crop supports the DInfo navigation section in
[Looking up the Interlisp-D Reference Manual in Medley](../../medley/help-workflow.md#browse-from-the-background-menu); see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-dinfo-lookup-menu).
It ends strictly above the document pane (`y=276` exclusive), retaining zero rendered
manual body and establishing only that `Lookup` appears in the held title menu—not the
destination of a lookup.

**Capture identity and tools.** Session `t134-irm-help`, generation
`000001-ac3566b94184`, captured `2026-12-13` at `04:41:52.786 UTC`. Intermediate
schema-2 record omitting the top-level `sysout` field; `launch_plan.source_kind=full`
and `launch_plan.source_sysout_sha256` joined with `run.json` establish the
cold-launched pinned `full.sysout`. Same pinned release, client window (`Medley`, ID
`2097153`, 1222 × 822), private Xvfb policy, Bubblewrap launch-plan isolation,
`run.py`, `fetch.py`, and system tools recorded in
[Background menu gesture](#background-menu-gesture), with harness SHA-256 differences:
launch harness `f91aa4ab84a5357a51ca2bc2c2351298c373c0f52f00f853f8ae6431e696bb09`
(32808 bytes); capture harness `768b387ad29540a74a4f1b9587611bd7e6b656fa70ba1109ad5aef16f2039258`;
input-log harness digests `480101f67aa9b77248f10eee61a4037116d575f8bd5d05ce629d2af99364fdb8`,
`768b387ad29540a74a4f1b9587611bd7e6b656fa70ba1109ad5aef16f2039258`,
`b0c17edd2573978cc0fba4d12f7258cb5767017a7574ad0e8235929996013e3b`, and
`f91aa4ab84a5357a51ca2bc2c2351298c373c0f52f00f853f8ae6431e696bb09`.

**Inputs (client coordinates; all intents `1–31` matched `dispatched` XTEST outcomes `2–32`):**
left-click `(210,304)` in `Exec (XCL)`; query `HELPSYS`/`DINFO`/`IRM.HOST&DIR`
bindings; test `(il::irm.lookup "zzzmuseumzzznosuchtopiczzz")`,
`(il::irm.lookup "bitblt" (quote il::function))`, and `(il::irm.lookup "bitblt")`;
click `(621,660)` to place the DInfo window; refocus `Exec (XCL)` at `(150,395)` and
inspect `dinfo.currentnode` and `irm.dinfograph` file presence; exploratory right-button
click at `(710,329)` and earlier middle-button `Lookup` drag from `(690,269)` to
`(737,249)` with synthetic miss token `zzzmuseumzzznosuchtopiczzz`; then press and hold
button 2 on the `IRM DInfo` title bar at `(690,269)` and move to `(737,249)` to
highlight `Lookup` during capture.

**Frame and crop.** Native scale, spatial crop only via
`magick SOURCE -crop 168x99+620+177 +repage -strip OUTPUT`. Pixel digests hash decoded
RGB8 bytes in row-major order without alpha.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0012-lookup-highlight.png` (unpublished source) | 1222 × 822 | 12655 | `3c7c045642bced0edfab306d9978c0fad79bc3817727061a1dfa0d78c40b98aa` | `78f7f946bed0c18d91c3fce93442f15bb28b0e845f98cc707fed5b99620d006c` |
| [`dinfo-lookup-menu.png`](dinfo-lookup-menu.png) | 168 × 99 | 546 | `4fc0d905264ed64a5388c5e799dbda128aacb983adf8ef933f460481ec07f053` | `9a38f5e0b9e8335095d48ac24dc4725720dfd0064cc1ccfa41e1cd31dfc98fc6` |

**Termination.** Joined from `run.json`: `termination_reason=launcher_exited` at
`04:43:01.817 UTC`; launcher exited naturally (`returncode=0`, `term_sent=false`,
`forced_kill=false`); host sent `SIGTERM` to Xvfb (`returncode=0`). Recorded flags:
`forced_stop=false`, `wrapper_kill_escalated=false`, `state_may_be_incomplete=false`,
`guest_exit.kind=natural_wrapper_exit` (`direct_status_observed=false`),
`guest_save_verified=null`, and `guest_persistence_verified=false`. A private
`lisp.virtualmem` was present afterward (`11709440` bytes, SHA-256
`0b8387afcebfc3cf70110d8abc83a1046dc5bc0fdcd1e69f1f5d856710141022`); the read-only base
`full.sysout` matched its launch digest.

## CLOS Browser synthetic class

This native-scale `CLOS-browser` crop supports
[CLOS: available at boot](../../medley/application-profiles.md#clos-available-at-boot);
see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-clos-browser-synthetic-class).
It establishes a live graphical `CLOS-browser` window displaying the synthetic
`MUSEUM-SAMPLE` class on a fresh packaged `apps.sysout` launch; absence of Rooms or
NoteCards activation at that point rests on the ordered input record rather than the
cropped pixels alone.

**Capture identity and `apps.sysout` profile.** Session `med-apps-workflows`,
generation `000001-0f2ba6f57630`, captured `2026-12-13` at `04:42:22.831 UTC`. Cold
launch from the read-only packaged `apps.sysout` of pinned release
`medley-261130-635f9f8f_260319-9259716e` (`sysout=apps`, `source_kind=apps`), using
`APPS-INIT.LCOM` rather than `MEDLEYDIR-INIT.LCOM`:

| `apps.sysout` profile input | Bytes | SHA-256 |
| --- | ---: | --- |
| `apps.sysout` | 13567488 | `ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7` |
| `APPS-INIT.LCOM` | 10240 | `4fc7d5834b2e9c19923e6bba038ba7442c4f0e7caf330bfe10b9c15dca0f6933` |

Same release archive, `ldex`, client window (`Medley`, ID `2097153`, 1222 × 822),
private Xvfb policy, Bubblewrap launch-plan isolation, `run.py`, `fetch.py`, harness
(`768b387ad29540a74a4f1b9587611bd7e6b656fa70ba1109ad5aef16f2039258` for launch, inputs,
and capture), and system tools recorded in
[Background menu gesture](#background-menu-gesture).

**Inputs (client coordinates; intents `1–9` matched `dispatched` XTEST outcomes `2–10`):**
left-click `(130,444)` in `Exec (XCL)`; type `(defclass museum-sample () ())`; type
`(clos-browser:browse-class (quote museum-sample))`; left-button press and release at
`(736,246)` to place the `CLOS-browser` window.

**Frame and crop.** Native scale, spatial crop only via
`magick SOURCE -crop 125x40+736+207 +repage -strip OUTPUT`. Pixel digests hash decoded
RGB8 bytes in row-major order without alpha.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0003-browser-placed.png` (unpublished source) | 1222 × 822 | 7864 | `e3b750bbd3d216e7fe076bdfe7b44ddcf002afac47a0b943c75fbae2501d41c3` | `f5f73fc72170f9e42d8955b9c046f38ec935caacbddd2a4b6fc80e6e421fce0b` |
| [`clos-browser-synthetic-class.png`](clos-browser-synthetic-class.png) | 125 × 40 | 263 | `e10de5612e20a018fa331df67ac71a871c210c7daa42892599440c9d09e074ef` | `6be74141e4f5ee2af978c8d432311dc5593c6431e893fe15e692c2c3127e679f` |

**Termination.** Joined from `run.json` (shared with
[Rooms operations menu](#rooms-operations-menu)): `termination_reason=launcher_exited`
at `04:45:30.272 UTC`; launcher exited naturally (`returncode=0`, `term_sent=false`,
`forced_kill=false`); host sent `SIGTERM` to Xvfb (`returncode=0`). Recorded flags:
`forced_stop=false`, `wrapper_kill_escalated=false`, `state_may_be_incomplete=false`,
`guest_exit.kind=natural_wrapper_exit` (`direct_status_observed=false`),
`guest_save_verified=null`, and `guest_persistence_verified=false`. A private
`lisp.virtualmem` was present afterward (`13885952` bytes, SHA-256
`e72343b7291f37c3d625d007a7faa047f26e9a03f4465d96e73d6f55658c64cc`); save/resume was
not independently verified. The read-only base `apps.sysout` matched its launch digest.

## Rooms operations menu

This native-scale Rooms submenu crop supports
[Rooms: from loaded code to a live workspace](../../medley/application-profiles.md#rooms-from-loaded-code-to-a-live-workspace);
see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-rooms-operations-menu).
It shows the held Rooms submenu highlighting `Make Door` inside a synthetic workspace;
door installation and workspace return occurred later and are not shown in this still.

**Capture identity and tools.** Same session, generation, `apps.sysout` /
`APPS-INIT.LCOM` inputs, Xvfb policy, Bubblewrap launch-plan isolation, and tool
digests as [CLOS Browser synthetic class](#clos-browser-synthetic-class)
(`med-apps-workflows`, generation `000001-0f2ba6f57630`), captured `2026-12-13` at
`04:43:16.117 UTC`.

**Inputs (client coordinates; intents `1–27` matched `dispatched` XTEST outcomes `2–28`):**
following intents `1–10` from the CLOS probe above, left-button press and release at
`(1120,640)` to activate Rooms; click `(132,445)` in `Exec (XCL)`; type
`(setq museum-original rooms:*current-room*)`,
`(setq museum-room (rooms:make-room "Museum Test"))`, and
`(rooms:go-to-room museum-room)`; right-button downs at `(720,320)`, `(849,312)`, and
`(865,312)` to open the Rooms submenu and highlight `Make Door`. Repeated button-down
events reflect the recorded harness input, not a claim that repeated downs are the
prescribed user gesture.

**Frame and crop.** Native scale, spatial crop only via
`magick SOURCE -crop 121x106+852+219 +repage -strip OUTPUT`. Pixel digests hash decoded
RGB8 bytes in row-major order without alpha.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0008-rooms-choices.png` (unpublished source) | 1222 × 822 | 3662 | `344672e61c5e7d209945dd015117e31f50f053c649dfdb6e4743a9207793a278` | `cdd178e7ff9385d01d64a72f472ee89fabcda643141e5a3c4159c7a820c01519` |
| [`rooms-operations-menu.png`](rooms-operations-menu.png) | 121 × 106 | 653 | `baaa34834925ab91ec3bce40981b7c2dfccb5d670ca963f38c9ad91b5815e64a` | `3bdc50273df1eec9f657cf74eee5bb37b729ce3a57cdf9794f9af20c5de66347` |

**Termination.** Same `run.json` termination record as
[CLOS Browser synthetic class](#clos-browser-synthetic-class).

## NoteCards synthetic card

This native-scale NoteCards Text card crop supports
[NoteCards: activation does not create a note](../../medley/application-profiles.md#notecards-activation-does-not-create-a-note);
see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-notecards-synthetic-card).
It shows the separate synthetic NoteFile header, modified `* Museum card` title, and
researcher-entered text prior to NoteFile checkpointing; it is not proof of save or
reopening.

**Capture identity and tools.** Session `med-apps-apps`, generation
`000001-0274f51aa87a`, captured `2026-12-13` at `04:45:47.085 UTC`. Same pinned release,
cold-launched `apps.sysout` (`sysout=apps`, `source_kind=apps`) and `APPS-INIT.LCOM`
inputs recorded in [CLOS Browser synthetic class](#clos-browser-synthetic-class), and
same client window (`Medley`, ID `2097153`, 1222 × 822), private Xvfb policy,
Bubblewrap launch-plan isolation, `run.py`, `fetch.py`, and system tools recorded in
[Background menu gesture](#background-menu-gesture), with harness SHA-256 differences:
launch harness `480101f67aa9b77248f10eee61a4037116d575f8bd5d05ce629d2af99364fdb8`
(35355 bytes); capture harness `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`;
input-log harness digests `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`,
`480101f67aa9b77248f10eee61a4037116d575f8bd5d05ce629d2af99364fdb8`,
`768b387ad29540a74a4f1b9587611bd7e6b656fa70ba1109ad5aef16f2039258`, and
`b0c17edd2573978cc0fba4d12f7258cb5767017a7574ad0e8235929996013e3b`.

**Inputs (client coordinates; intents `1–53` matched `dispatched` XTEST outcomes `2–54`):**
left-click `(132,444)` in `Exec (XCL)` and run availability probes for `IL`, `SEDIT`,
`CL`, `CLOS`, `CLOS-BROWSER`, `ROOMS`, and NoteCards symbols plus a synthetic
`museum-sample` class check; activate NoteCards from the desktop/menus (`(730,310)`→
`(780,302)`, `(1122,589)`, `(675,66)`→`(782,104)`→`(731,104)`), create synthetic
NoteFile `{DSK}<state>notefiles>museum.notefile` and dismiss dialogs (`(783,240)`,
`(826,228)`→`(827,229)`); refocus `Exec (XCL)` at `(130,446)`, attempt
`(il:|NC.MakeNoteCard| (quote il:|Text|) "{DSK}<state>notefiles>museum.notefile" "Museum card")`,
then open the NoteFile via
`(setq nf (il:|NC.OpenNoteFile| "{DSK}<state>notefiles>museum.notefile"))` and create
the card via `(setq mc (il:|NC.MakeNoteCard| (quote il:|Text|) nf "Museum card"))`;
place/focus the card at `(720,487)` and type `Synthetic card body.`.

**Frame and crop.** Native scale, spatial crop only via
`magick SOURCE -crop 299x58+720+488 +repage -strip OUTPUT`. Pixel digests hash decoded
RGB8 bytes in row-major order without alpha.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0022-synthetic-card-text.png` (unpublished source) | 1222 × 822 | 13282 | `5286680acea8b48ce0cab7285ba7eda34b5ef474b4032978cdfe9f762376d9a7` | `0e857043fc2f488a4bb2910af98a5e61833dbcb9551a13f9c08fbb9ceffa6577` |
| [`notecards-synthetic-card.png`](notecards-synthetic-card.png) | 299 × 58 | 583 | `1941785dbbedfc4e4e692fb7fac5a27c4e1b10b17cee77c6d42e8967ea326e04` | `d1e39ca32e748e78c1099bfd0795b1bd55c8965e176fa23fc1f5eee42e8342ab` |

**Termination.** Joined from `run.json`: `termination_reason=stop_requested` at
`04:46:48.934 UTC`, `guest_exit.kind=not_observed`. Host sent `SIGTERM` to the launcher
(`returncode=-15`) and Xvfb (`returncode=0`), with no `SIGKILL` escalation. Recorded
flags: `forced_stop=true`, `wrapper_kill_escalated=false`,
`state_may_be_incomplete=true`, `guest_save_verified=null`,
`guest_persistence_verified=false`, and `private_sysout.status=absent`; the read-only
base `apps.sysout` matched its launch digest. The NoteFile checkpoint reported in the
article happened after this capture and before host stop; no sysout save occurred.

## MasterScope refreshed callers

This native-scale `Exec (XCL)` transcript excerpt supports
[Watch a call disappear](../../medley/program-analysis.md#watch-a-call-disappear); see
the
[image-specific review](../../screenshot-publication-rights-review.md#medley-masterscope-refreshed-callers).
It shows MasterScope returning `(MUSEUM-ROOT)` before redefinition, returning `NIL` for
the same `WHO CALLS` query after redefining `MUSEUM-ROOT` without running a second
`ANALYZE`, and reporting `(CONS)` for `WHO DOES MUSEUM-ROOT CALL`. This two-function
scratch case does not establish whole-world analysis completeness.

**Capture identity and tools.** Session `t13q-mscope`, generation `000001-9884ed2fedcd`,
captured `2026-12-13` at `04:49:42.038 UTC`. Cold launch from the read-only packaged
`full.sysout` (`sysout=full`, `source_kind=full`) with `MEDLEYDIR-INIT.LCOM`. Same
pinned release, base `full.sysout`, `ldex`, greet file, client window (`Medley`, ID
`2097153`, 1222 × 822), private Xvfb policy, Bubblewrap launch-plan isolation,
`run.py`, `fetch.py`, and system tools recorded in
[Background menu gesture](#background-menu-gesture), with harness difference: launch,
input-log, and capture harness `40320` bytes, SHA-256
`2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`.

**Inputs (client coordinates; intents `1–33` matched `dispatched` XTEST outcomes `2–34`):**
left-click `(60,300)` in `Exec (XCL)`; evaluate
`(list (fboundp (find-symbol "MASTERSCOPE" "IL")) (fboundp (find-symbol "DEDIT" "IL")))`
with `Return`; define `(defun museum-leaf (x) (list x))` and
`(defun museum-root (x) (museum-leaf x))` (each followed by `Return`); run
`. ANALYZE (MUSEUM-ROOT MUSEUM-LEAF)` and `. WHO CALLS MUSEUM-LEAF`; redefine
`(defun museum-root (x) (cons x nil))`; then re-run `. WHO CALLS MUSEUM-LEAF` and
`. WHO DOES MUSEUM-ROOT CALL` (each followed by `Return`).

**Frame and crop.** Native scale, spatial crop only via
`magick SOURCE -crop 300x193+10+212 +repage -strip OUTPUT`. Pixel digests hash decoded
RGB8 bytes in row-major order without alpha.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0003-updated-query.png` (unpublished source) | 1222 × 822 | 4908 | `33558585610bdfade57ecc77fd2600c0195d00a242bffd831eee727b70af749c` | `25eb4198fcbfe472bf8368568a49a7ae7e2f20897b856f8f83beb0863147c21c` |
| [`masterscope-refreshed-callers.png`](masterscope-refreshed-callers.png) | 300 × 193 | 1340 | `68039007e27890515dd038bfcf0fdf626dd6eaaf945a2452e075b50d8985cbbf` | `8a652e1e857763bbc1f7b377fddc955e143cba03f9aa8255b88e46ecd8d8bcdd` |

**Termination.** Joined from `run.json`: `termination_reason=launcher_exited` at
`04:51:48.079 UTC` (the operator sent `(IL:LOGOUT)` after later probes); launcher
exited naturally (`returncode=0`, `term_sent=false`, `forced_kill=false`); host sent
`SIGTERM` to Xvfb (`returncode=0`). Recorded flags: `forced_stop=false`,
`wrapper_kill_escalated=false`, `state_may_be_incomplete=false`,
`guest_exit.kind=natural_wrapper_exit` (`direct_status_observed=false`),
`guest_save_verified=null`, and `guest_persistence_verified=false`. A private
`lisp.virtualmem` was present afterward (`11580416` bytes, SHA-256
`e2c2262378b381316f6b4bd56832913906e52d74602153781c0d1e085cf94e73`), while save/resume
and direct Maiko exit status were not separately verified. The read-only base
`full.sysout` matched its launch digest.

## Sketch palette rectangle

This native-scale Sketch viewer excerpt supports
[Sketch](../../medley/optional-software.md#sketch); see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-sketch-palette-and-rectangle).
It shows a plain researcher-drawn rectangle beside Sketch's attached right-hand command
palette; the still records the resulting object, not the drag gesture or an export.

**Capture identity and tools.** Session `opt-t13r-sketch`, generation
`000001-7b990923d34e`, captured `2026-12-13` at `04:52:35.600 UTC`. Cold launch from
the read-only packaged `full.sysout` (`sysout=full`, `source_kind=full`) with
`MEDLEYDIR-INIT.LCOM`. Same pinned release, base `full.sysout`, `ldex`, greet file,
client window (`Medley`, ID `2097153`, 1222 × 822), private Xvfb policy, Bubblewrap
launch-plan isolation, `run.py`, `fetch.py`, and system tools recorded in
[Background menu gesture](#background-menu-gesture), with harness difference: launch,
input-log, and capture harness `40320` bytes, SHA-256
`2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`.

**Inputs (client coordinates; intents `1–37` matched `dispatched` XTEST outcomes `2–38`):**
move to `(268,300)` in `Exec (XCL)`; check
`(list (fboundp (quote il:sketch)) (il:infilep "{MEDLEY}/library/sketch/SKETCH.LCOM"))`;
load `(il:load "{MEDLEY}/library/sketch/SKETCH.LCOM")` and advance prompts with three
`space` keys; open background menu via right-button press at `(650,200)` and release at
`(694,49)` (with exploratory button-2 up at `(694,49)`) to launch Sketch; sweep the
viewer region from `(610,260)` to `(1080,645)` (with exploratory button-2 ups); select
the rectangle tool on the attached palette at `(1115,347)`; sweep a rectangle from
`(710,390)` to `(930,515)` (with exploratory button-2 ups).

**Frame and crop.** Native scale, spatial crop only via
`magick SOURCE -crop 548x326+610+261 +repage -strip OUTPUT`. Pixel digests hash decoded
RGB8 bytes in row-major order without alpha.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0010-drawn.png` (unpublished source) | 1222 × 822 | 7239 | `d5d0d18e94a15aba9a4b7019d973773ac037235566603a7aaf98e19e62996ca1` | `4e5bd92033c3125e7c29a61538302f34dc658e0b0f354ed4fdefde20a0999305` |
| [`sketch-palette-rectangle.png`](sketch-palette-rectangle.png) | 548 × 326 | 1599 | `580b246d62d37c78fa6e0205c85cbe1cb28a96be96c5c085baf27dc6215d1a1c` | `12b3c8983ee8f4c712443b7c8a2085ede595835a58a955f8af8d645e30779973` |

**Termination.** Joined from `run.json`: `termination_reason=stop_requested` at
`04:52:49.140 UTC`, `guest_exit.kind=not_observed`. Host sent `SIGTERM` to the launcher
(`returncode=-15`) and Xvfb (`returncode=0`), with no `SIGKILL` escalation. Recorded
flags: `forced_stop=true`, `wrapper_kill_escalated=false`,
`state_may_be_incomplete=true`, `guest_save_verified=null`,
`guest_persistence_verified=false`, and `private_sysout.status=absent`; the read-only
base `full.sysout` matched its launch digest.

## Lafite no mail handler

This native-scale Lafite front-panel excerpt supports
[Lafite](../../medley/optional-software.md#lafite); see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-lafite-unconfigured-mail-handler).
It establishes the displayed `No Mail Handler Loaded` transport status above `Browse`,
`Send Mail`, and `Quit`; it does not verify folder browsing, mail composition, or
delivery.

**Capture identity and tools.** Session `opt-t13r-lafite`, generation
`000001-762853193ad4`, captured `2026-12-13` at `04:51:52.267 UTC`. Cold launch from
the read-only packaged `full.sysout` (`sysout=full`, `source_kind=full`) with
`MEDLEYDIR-INIT.LCOM`. Same pinned release, base `full.sysout`, `ldex`, greet file,
client window (`Medley`, ID `2097153`, 1222 × 822), private Xvfb policy, Bubblewrap
launch-plan isolation, `run.py`, `fetch.py`, and system tools recorded in
[Background menu gesture](#background-menu-gesture), with harness difference: launch,
input-log, and capture harness `40320` bytes, SHA-256
`2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`.

**Inputs (client coordinates; intents `1–21` matched `dispatched` XTEST outcomes `2–22`):**
move to `(268,300)` in `Exec (XCL)`; check
`(list (fboundp (quote il::lafite)) (il:infilep "{MEDLEY}/library/lafite/LAFITE.LCOM"))`;
load `(il:load "{MEDLEY}/library/lafite/LAFITE.LCOM")` and advance prompts with three
`space` keys; open background menu with right-button press at `(650,200)` and navigate
to Lafite's turn-on entry (`(700,192)`, `(770,192)`, `(793,171)` with exploratory
button-2 ups before button-3 release at `(793,171)`).

**Frame and crop.** Native scale, spatial crop only via
`magick SOURCE -crop 200x58+735+92 +repage -strip OUTPUT`. Pixel digests hash decoded
RGB8 bytes in row-major order without alpha.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0008-turn-on.png` (unpublished source) | 1222 × 822 | 6364 | `576ea02c9b1195c0e37c99581b5e09c65ac195daae0666a010d3a7f4466a3829` | `8ea20a90ca047d31c9453987261c17b8e5f9c896ebd7c36dc26a470812ec43be` |
| [`lafite-no-mail-handler.png`](lafite-no-mail-handler.png) | 200 × 58 | 421 | `ba43fcb605b45e46bbf0ebe518962c7ee7151aa687b6e4571d4593bdb5da6d89` | `1ad99f22e1d45aecc4f73f7872cf85e161c73a0814d5048aa7ab0da6ce88b225` |

**Termination.** Joined from `run.json`: `termination_reason=stop_requested` at
`04:52:49.149 UTC`, `guest_exit.kind=not_observed`. Host sent `SIGTERM` to the launcher
(`returncode=-15`) and Xvfb (`returncode=0`), with no `SIGKILL` escalation. Recorded
flags: `forced_stop=true`, `wrapper_kill_escalated=false`,
`state_may_be_incomplete=true`, `guest_save_verified=null`,
`guest_persistence_verified=false`, and `private_sysout.status=absent`; the read-only
base `full.sysout` matched its launch digest.

## Debugger breakpoint OK menu

This native-scale Debugger excerpt supports
[Pause a call, then decide what to do with it](../../medley/debugging-and-tracing.md#pause-a-call-then-decide-what-to-do-with-it);
see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-debugger-breakpoint-ok-menu).
It shows the held middle-button `BREAKPOINT` command menu highlighting `OK` alongside
the `Breakpoint at MUSEUM-DOUBLE.` notice and the adjacent stack lines identifying
`(MUSEUM-DOUBLE 7.)`; it does not show menu release or the subsequent return value.

**Capture identity and tools.** Session `debug-t13x`, generation `000001-4a8cdfc06478`,
captured `2026-12-13` at `04:52:58.741 UTC`. Cold launch from the read-only packaged
`full.sysout` (`sysout=full`, `source_kind=full`) with `MEDLEYDIR-INIT.LCOM`. Same
pinned release, base `full.sysout`, `ldex`, greet file, client window (`Medley`, ID
`2097153`, 1222 × 822), private Xvfb policy, Bubblewrap launch-plan isolation,
`run.py`, `fetch.py`, and system tools recorded in
[Background menu gesture](#background-menu-gesture), with harness difference: launch,
input-log, and capture harness `40320` bytes, SHA-256
`2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`.

**Inputs (client coordinates; intents `1–13` matched `dispatched` XTEST outcomes `2–14`):**
left-click `(156,300)` in `Exec (XCL)`; define `(defun museum-double (n) (+ n n))`;
call `(museum-double 7)`; install a break via `(xcl:break-function 'museum-double)`;
call `(museum-double 7)` again to enter `BREAKPOINT`; press and hold middle button at
`(110,430)` and move to `(124,384)` to highlight `OK` during capture.

**Frame and crop.** Native scale, spatial crop only via
`magick SOURCE -crop 533x150+25+312 +repage -strip OUTPUT`. Pixel digests hash decoded
RGB8 bytes in row-major order without alpha.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0004-debugger-ok-menu.png` (unpublished source) | 1222 × 822 | 6937 | `a410df23b89ceae8befd1722214fc4a7b07f8bf880da73ff167c238f76924627` | `f25e5668e15e58327cd5253b42ff915cf128c2e1ad16118d5fe09e148045ea21` |
| [`debugger-breakpoint-ok-menu.png`](debugger-breakpoint-ok-menu.png) | 533 × 150 | 1221 | `4726cdea7bfc8bc4509d674240ad4a5a528dc67ee92d7cc503401e841c5f0899` | `461aa0594544cac141039b55b01a81419f912fb671fa943588d7d9df432d8664` |

**Termination.** Joined from `run.json`: after later experiments, the operator sent
`(il:logout)` at intent `57`; `termination_reason=launcher_exited` at
`04:54:08.286 UTC`. Launcher exited naturally (`returncode=0`, `term_sent=false`,
`forced_kill=false`); host sent `SIGTERM` to Xvfb (`returncode=0`). Recorded flags:
`forced_stop=false`, `wrapper_kill_escalated=false`, `state_may_be_incomplete=false`,
`guest_exit.kind=natural_wrapper_exit` (`direct_status_observed=false`),
`guest_save_verified=null`, and `guest_persistence_verified=false`. A private
`lisp.virtualmem` was present afterward (`11586560` bytes, SHA-256
`31fa426dfa34b4fd8d1043c17eefde81f6bafd97948d75e25b79d33d3ca1eaab`); direct Maiko exit
status and sysout resume were not separately observed. The read-only base `full.sysout`
matched its launch digest.

## Follow-up studies: shared capture conditions

All six follow-up source captures below are schema-2 records from the
[Medley Xvfb computer-use harness](../../../scripts/medley-computer-use.py) at
1222 × 822 in `Medley` (XID `2097153`, screen 0, origin `(0,0)`). Each ran on Linux
x86-64 kernel `7.3.0` inside a private Xvfb `1280 × 960 × 24` display with XTEST
advertised, MIT-SHM not advertised, cookieless connections rejected, and no TCP
listener requested. Bubblewrap launch plans (not independent kernel traces) specify
separate user, mount, PID, IPC, network, and UTS namespaces, read-only release and X
resources, and writable per-generation `/state`. The pinned
[Medley release `medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e)
pins Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57` and classic X11 Maiko
`9259716e9a797fefcdb59b6418b00f434c48dc40`, `RELEASE=351`, `LDEKBDTYPE=X`. The
read-only base sysout digest was unchanged at exit in every generation.

| Input | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` | 183306570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `full.sysout` | 11510272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `MEDLEYDIR-INIT.LCOM` | 2489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |
| `apps.sysout` | 13567488 | `ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7` |
| `APPS-INIT.LCOM` | 10240 | `4fc7d5834b2e9c19923e6bba038ba7442c4f0e7caf330bfe10b9c15dca0f6933` |
| `ldex` | 1285520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |

| Tool | Version | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| `Xvfb` | 21.1.24 | 2469192 | `492845a50620393ce0dab733c40e09c24a10d188e1df241831253fe6de3de6b5` |
| `bwrap` | 0.12.0 | 97112 | `5616498792a5737c97e535d064461fb68c44d03420d6a9c69eb7b7fbcd8ff0bb` |
| `medley-computer-use.py` | session build | 40320 | `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce` |
| `medley-computer-use.py` | later session build | 44433 | `98e925e2b11060686683a2f20b2f5d6894d75cfe282cf023f39b3dfd836629e1` |
| `run.py` | session build | 13832 | `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac` |
| `fetch.py` | session build | 4075 | `2ec9f5237d5dea21891c48e1f51ee8e5c1f7d53615457791f7ae2b268d385358` |
| `magick` | 7.1.2-35 | 21624 | `e9c890e762be480f62bbfd330fd55b20e5927f84c93baf7e72dd8332ccde384d` |
| `python3.14` | 3.14.8 | 15776 | `5c4a05f602b2e901adf6065899af4659229fb7e1290d6da3c3eb8f07e9a1f4a5` |
| `xdotool` | 4.20260303.1 | 100048 | `2576da9b9e3ec315ef6e7670cfad9f8d303d974d70a9187282fb0cd78c23a20a` |
| `xdpyinfo` | 1.4.0 | 50152 | `608fca5b3118d7f0b7e4e46d09222dfbda6d8b66a8f2fb402fd197d7a7267711` |

Every crop below is one contiguous native-scale region with no resampling, annotation,
or compositing: `magick SOURCE -crop GEOMETRY +repage -strip OUTPUT` (zero-based
origin). Pixel SHA-256 digests hash decoded row-major RGB8 bytes without alpha; each
crop matches the corresponding source rectangle bit-for-bit. Raw PNGs and sidecars
remain unpublished. Listed input intents have linked `dispatched` XTEST outcomes at
consecutive even sequences; host dispatch alone does not prove guest acceptance.
Credit Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors
and respective rights holders (with component-specific NoteCards and LOOPS credits in
their reviews). No endorsement is implied and these pixels are excluded from
repository-wide software and content licenses.

## FileBrowser See font error

[`filebrowser-see-font-error.png`](filebrowser-see-font-error.png) supports
[What the guest did](../../medley/filebrowser-see.md#what-the-guest-did); see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-filebrowser-see-font-error).

**Capture:** `t147-fbsee-fail` / `000001-8c4835531648`, `2026-12-13T05:05:12.276 UTC`,
`full.sysout`, through sequence `10`. Crop geometry `179x31+440+210`. Launch, all
inputs through capture, and this capture used the 40,320-byte harness revision above.

**Inputs (client-relative):** Type
`(il:filebrowser "{DSK}/state/browser-demo/*" nil (list 440 220 600 370))` (intent
`1`), button 1 down/up at `(475,326)` on `beta.txt` (`3/5`), then button 1 down/up on
**See** at `(994,340)` (`7/9`). The
[dossier](../../medley/filebrowser-see.md#what-the-guest-did) documents the separate
controls; no workaround is shown.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0003-see-error.png` (unpublished source) | 1222 × 822 | 7902 | `7c37e9a8d0e4e369a738cf1edbe0113a0ab41dc53b59439a5d598c592b7e71a5` | `b991aeaee3ec4958b69a1185754a59f4b02d37522e970a5c20d4c7039e4310c6` |
| [`filebrowser-see-font-error.png`](filebrowser-see-font-error.png) | 179 × 31 | 358 | `dd15faa7e86467ab664935faf6b3303ec51d66f82624447e731a228cb97af6b4` | `5385ca9dbb74082c167305905313c5c1186fab2491cd962dc340b68e8fecf966` |

**Local join digests (SHA-256):** capture sidecar
`b756d95ee77821f9443433cd9b3196c825dd5ab3b1440cd24fb261c52581fc60`; final `run.json`
`20f0751158caa08110075b2f86f27de5215e306fb95c63261aeee49b425f7dab`; full `actions.jsonl`
`f7dff7cc6bd53fd0a4c2d913d00e8e5d53ea18a3fdf1f86ebbfb22741053aadd`.

**Termination (`05:08:00.566 UTC`):** Joined from `run.json`: harness host stop
(`termination_reason=stop_requested`), launcher `SIGTERM` (`−15`) and Xvfb `0`,
`forced_stop=true`, `state_may_be_incomplete=true`, `wrapper_kill_escalated=false`,
`guest_exit.kind=not_observed`, `guest_save_verified=null`,
`guest_persistence_verified=false`, and `private_sysout.status=absent`.

## File Package cold load

[`file-package-cold-load.png`](file-package-cold-load.png) supports
[Restore from the source file alone](../../medley/file-package.md#restore-from-the-source-file-alone);
see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-file-package-cold-load).

**Capture:** `med-filepkg-t29-reader` / `000001-7be7ea54bf2b`,
`2026-12-13T05:10:10.938 UTC`, `full.sysout`, through sequence `6`. Crop geometry
`476x168+8+237`. Launch used the 40,320-byte harness revision above; all reader inputs
and this capture used the 44,433-byte revision.

**Inputs (client-relative):** Replay the
[reader procedure](../../medley/file-package.md#restore-from-the-source-file-alone)
with only `MUSEUMFP29` (581 bytes, SHA-256
`412d3a20c7ccbd8a6e75ce7fc14b0589e39c7631be06085ab1f13c10f13efd4b`) transferred from
the stopped writer. Intent `1` queries `FBOUNDP` and `WHEREIS`; `3` types
`(il:load "{DSK}<state>MUSEUMFP29.;1")`; `5` repeats the queries and evaluates
`(museum-filepkg-witness 8)`. `(il:logout)` was submitted after capture.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0003-restored.png` (unpublished source) | 1222 × 822 | 6192 | `1f4e961a142bb2cc6eacde4cc84d63a673edd641e494f0cabeca19d1803db176` | `a4d939d201613e7191fb736450edf17778efbbea1e13aedd75c8137cea965ef1` |
| [`file-package-cold-load.png`](file-package-cold-load.png) | 476 × 168 | 2055 | `e5647547e2830cdd00ac66e5f4c6146a1bfd1579746246d566eaf05884e4170f` | `eac371ec120db3b14631899002089dcba7ae39d5acf9eef6474a5749c8eb1d90` |

**Local join digests (SHA-256):** capture sidecar
`a5c90cc249078d3547433366bcf20cbc47f39376f43cbdf866f9a33d25a152b0`; final `run.json`
`fd4c3287203cce833292003e3047d2031a27fb8730ee156aaf3c825fa8448df9`; full `actions.jsonl`
`9ebe376b7772fd62434c265b450a6c1e74b688a19ad05fab148ff217c50e02cb`.

**Termination (`05:10:11.336 UTC`):** Joined from `run.json`: after guest logout,
`termination_reason=launcher_exited`, launcher/Xvfb `0/0`, `forced_stop=false`,
`wrapper_kill_escalated=false`, `state_may_be_incomplete=false`,
`guest_exit.kind=natural_wrapper_exit` (`direct_status_observed=false`),
`guest_save_verified=null`, and `guest_persistence_verified=false`. Unreused private
`lisp.virtualmem`: 11,548,672 bytes, SHA-256
`031385c780f486e1c8bf12830fa3c29b28f8be27a1ccba2dd2818a53867c69df`.

## PSW Exec backtrace

[`psw-exec-backtrace.png`](psw-exec-backtrace.png) supports
[PSW: inspect the keyboard owner and its stack](../../medley/system-observation.md#psw-inspect-the-keyboard-owner-and-its-stack);
see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-psw-exec-backtrace).

**Capture:** `obs-t14c` / `000001-33f9c2bfd39d`, `2026-12-13T05:09:09.005 UTC`,
`full.sysout`, through sequence `32`. Crop geometry `208x347+700+227`. Launch, all
inputs through capture, and this capture used the 40,320-byte harness revision above
(the working-copy harness changed later in this generation: 40,320-byte revision
through sequence `40` and capture `0009`, 44,433-byte revision from intent `41` and
capture `0010` onward).

**Inputs (client-relative):** The initial background attempt missed (`1–8`); in the
[successful attempt](../../medley/system-observation.md#psw-inspect-the-keyboard-owner-and-its-stack),
button 3 down at `(750,270)`, move held to `(798,250)` then release there (`9/11/13`);
move and confirm placement with button 1 at `(700,350)` (`15/17/19`); click
`BACKGROUND` at `(808,282)` (`21/23`), `WHO?` at `(805,299)` (`25/27`), and `BT` at
`(739,300)` (`29/31`). `(il:logout)` was submitted after the later probes.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0006-psw-who-bt.png` (unpublished source) | 1222 × 822 | 6872 | `d29700d8ddb15c42c8a07c876a7eec8422f12fbffd1e8bbb707b75c2ec0a84cf` | `40a3a6f6277b612d05a6899f84cfe660285923ce0174f7ce05784c7ca02f4416` |
| [`psw-exec-backtrace.png`](psw-exec-backtrace.png) | 208 × 347 | 1800 | `3755805d1ecbea9fb65909ee88422edd4af4f1ed3277e8c5cf19c1ae41167742` | `b2b50c6b1197541b4a7648a14df0fed6298c08a10a9680445cd21cc34a8481ed` |

**Local join digests (SHA-256):** capture sidecar
`195f2fa60fda4c4acb1bc883ada57aa85f90361263f76934d69a064a453e3afe`; final `run.json`
`3235acfd72a603a40ef6d07bf6bffe241f1312bc0eb475ef1b00d04bd3baa91d`; full `actions.jsonl`
`52c6c431d5c6d3830c89426993c82e8ab49920918ed55c14a7575d20bd73f7c4`.

**Termination (`05:11:34.808 UTC`):** Joined from `run.json`: after guest logout,
`termination_reason=launcher_exited`, launcher/Xvfb `0/0`, `forced_stop=false`,
`wrapper_kill_escalated=false`, `state_may_be_incomplete=false`,
`guest_exit.kind=natural_wrapper_exit` (`direct_status_observed=false`),
`guest_save_verified=null`, and `guest_persistence_verified=false`. Unreused private
`lisp.virtualmem`: 15,790,080 bytes, SHA-256
`1ccdc745ad53632451a8a1095ae7a0509316b22ecefa7cc713bb8afec89b7fd7`.

## NoteCards cold Browser

[`notecards-cold-browser.png`](notecards-cold-browser.png) supports
[Part 2: Reopen a byte-identical copy in a fresh reader session](../../medley/notecards-reopen.md#part-2-reopen-a-byte-identical-copy-in-a-fresh-reader-session);
see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-notecards-cold-browser-reopen).

**Capture:** `nc-reopen-t146-reader` / `000001-f74454f9b935`,
`2026-12-13T05:08:02.675 UTC`, `apps.sysout`, through sequence `34`. Crop geometry
`340x266+650+434`. Launch, all inputs through capture, and this capture used the
40,320-byte harness revision above.

**Inputs (client-relative):** Follow the
[verified write/reader sequence](../../medley/notecards-reopen.md#hands-on-appssysout-walkthrough-verified-sequence)
using only the checkpointed `reopen.notefile` (43,434 bytes; SHA-256
`3307b46a714b77cbf884aea097fcb366744a4dcf75134190a57b0e45069c19d0`). In the reader,
activation and focus (`1–8`), unbound control (`9/10`), `NC.OpenNoteFile` read-only
(`11/12`), inventory, card lookup, and Text reopen (`13–24`), and click/refocus
(`25–32`) preceded `(il:|NC.EditNoteCard| bc t (il:createregion 650 100 340 245))`
(`33/34`). The NoteFile was closed and `(il:logout)` submitted afterward. NoteCards
pin: `3596e769bc9f8682f865d2bdec99fbd1cb5438b3`.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0004-browser-reopen.png` (unpublished source) | 1222 × 822 | 13369 | `f60314ddfeac3759610d97af6103c01177a7ab7d5a44efd77773108de9ba7c8e` | `55381faf8638143dc39cddb517c7bcef38c42e03b0c62770d782382fd12b7c20` |
| [`notecards-cold-browser.png`](notecards-cold-browser.png) | 340 × 266 | 651 | `4a5dcf209f012af629daaa54bda3de8e804c7e987b4f533cf89aac67726ffd2a` | `3e07915a0ac5ab8c906254f1b3831aa4d277944ee40df0a4985dfc5cf94a17ef` |

**Local join digests (SHA-256):** capture sidecar
`24a238b65c3386198d8c29aa21064949c7323e6fb0b066c9880f8ac54d0ca888`; final `run.json`
`006dbc8ec5f9dde54815c4a63587c82b1b9f814ed32d56317e044684ef16ea75`; full `actions.jsonl`
`3c31952d94eaf5200fe8ff7ffd5bdd60b3edb92cdd637254b397a7ad9a0c8c31`.

**Termination (`05:08:15.347 UTC`):** Joined from `run.json`: after guest logout,
`termination_reason=launcher_exited`, launcher/Xvfb `0/0`, `forced_stop=false`,
`wrapper_kill_escalated=false`, `state_may_be_incomplete=false`,
`guest_exit.kind=natural_wrapper_exit` (`direct_status_observed=false`),
`guest_save_verified=null`, and `guest_persistence_verified=false`. Unreused private
`lisp.virtualmem`: 14,099,968 bytes, SHA-256
`8dd015c2c9720e8f7f02192c82df83765882b8c8bcb310e46fb155f5f2f54738`.

## LOOPS Icon Browse Class

[`loops-icon-browse-class.png`](loops-icon-browse-class.png) supports
[LOOPS](../../medley/optional-software.md#loops); see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-external-loops-icon-menu).

**Capture:** `opt-t13r-loops` / `000001-c06dc34ac6b3`, `2026-12-13T04:53:51.578 UTC`,
`full.sysout`, through sequence `62`. Crop geometry `192x29+650+443`. Launch, all
inputs through capture, and this capture used the 40,320-byte harness revision above.

**Inputs (client-relative):** Use the
[external LOOPS setup](../../medley/optional-software.md#loops), checkout
`8508dd0d9af4b237c4f18c05d6655fefc621dfa3`, with the 46-file `system/*` manifest
SHA-256 `fd49d8f9fd21d7fa31f7f041021da9106c4e7faa96b18cdf62260a465ffce8f6` and the
11,554-byte `LOADLOOPS.DFASL` SHA-256
`ab8626d8a8634a72db5d268dd523fc604c5fb99d2609a0ef89518199ce948a12`. The journal first
targeted Exec and prechecked (`1–4`), set the directory, loaded/activated LOOPS, and
sent Space (`5–16`); it then recorded the first placement and an unsuccessful repeat
(`17–56`). The captured menu comes from button 3 down at `(650,600)` (`57`); the
recorded moves to `(700,449)` and `(775,449)` each also issued button 2 up (`59/61`),
not button 3 up. Selection and final graph placement happen later and are not shown.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0013-lower-menu.png` (unpublished source) | 1222 × 822 | 10468 | `4a1fe06dd8bc2305e020d7588c0dbcca7ebd0b891f6abb86240b2669de1e64e0` | `4811616db600dce817f868c46db3fe6854cafc0db11b19fdc36f69d46ec573cc` |
| [`loops-icon-browse-class.png`](loops-icon-browse-class.png) | 192 × 29 | 416 | `484b876003d665d2bbfb84de90e01c560114e0282a52a24e3e853ee842b7810d` | `ebdfa6c26c0d0c9e7e09cbaa686396396252d84ea8b9a857381ff5e64397c126` |

**Local join digests (SHA-256):** capture sidecar
`3e5a582cb6111c6fdb3e2e837737b74262e632bf9fca5466d71273d0f1960208`; final `run.json`
`e3b6e20d3a1bb6cd9ca7d3128c79a847316ddade018d46c73fc07951cb57b3fc`; full `actions.jsonl`
`2cc5315bb368603f14f4a0ba36a752b0ffe91d18aa0091f16819150350fcc9fc`.

**Termination (`04:54:22.940 UTC`):** Joined from `run.json`: harness host stop
(`termination_reason=stop_requested`), launcher `SIGTERM` (`−15`) and Xvfb `0`,
`forced_stop=true`, `state_may_be_incomplete=true`, `wrapper_kill_escalated=false`,
`guest_exit.kind=not_observed`, `guest_save_verified=null`,
`guest_persistence_verified=false`, and `private_sysout.status=absent`.

## Inspector property menu

[`inspector-property-menu.png`](inspector-property-menu.png) supports
[Inspector property-menu routing](../../medley/browsing-and-inspection.md#inspector-property-menu-routing)
(linked from the
[window-menu reimplementation specification](../../medley/window-menu-reimplementation-specification.md#inspector-alist-with-list-valued-cells));
see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-inspector-property-popup).

**Capture:** `t13y-menus-g` / `000001-4778c94572f4`, `2026-12-13T05:00:56.759 UTC`,
`full.sysout`, through sequence `34`. Crop geometry `146x57+465+585`. Launch, all
inputs through capture, and this capture used the 40,320-byte harness revision above.

**Inputs (client-relative):** Use the
[recorded window-menu fixture](../../medley/window-menu-reimplementation-specification.md#preserved-system-comparison-and-provenance),
loaded by `(with-open-file (s "{UNIX}/state/museum-window-menus.lisp") (eval (read s)))`
(intent `1`). The preceding background/plain-window probes, title cancellation, and
unselected-middle probe were intents `3–27`. Select `:ALPHA` with button 1 down/up at
`(495,609)` (`29/31`); press button 2 elsewhere in the client at `(543,640)` (`33`).
After capture the mouse moved out to `(1138,543)` while held (`35`), then button 2 was
released there (`37`); no property command was chosen.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0007-inspector-property.png` (unpublished source) | 1222 × 822 | 8608 | `a451bfc8e7bf40116ebb685420fe40d651414e9ef436a690506bb7c00b414507` | `f9b74bb9f712020904c638795cdbc8b62f0eb455c2cf3e82aad2e54eb1ecfdbe` |
| [`inspector-property-menu.png`](inspector-property-menu.png) | 146 × 57 | 480 | `5e5eaeab2997f8046e0a387622f9c62b1ab87a66a3580d4d50d79ab9eee3842b` | `77f3f20590769e3a9211e0b0f98c0bc458b579fbb2c6ce686cad52423b6a595c` |

**Local join digests (SHA-256):** capture sidecar
`4d4112f53cda9fd5727f81c4f056387ac312a4d174e888d4392164e89372963e`; final `run.json`
`b5a59b8ee467ac56d51dc35ae6a7daf3a13f4c1f98709752c1954f7e3ccb5299`; full `actions.jsonl`
`dfe9013c79fc76f6643a65bbfbaa9ae1ecaf76e62f3e788c00e3aac33e6cc09f`.

**Termination (`05:01:12.313 UTC`):** Joined from `run.json`: harness host stop
(`termination_reason=stop_requested`), launcher `SIGTERM` (`−15`) and Xvfb `0`,
`forced_stop=true`, `state_may_be_incomplete=true`, `wrapper_kill_escalated=false`,
`guest_exit.kind=not_observed`, `guest_save_verified=null`,
`guest_persistence_verified=false`, and `private_sysout.status=absent`.

## Grapher Border action boundaries

[`grapher-border-action-boundaries.gif`](grapher-border-action-boundaries.gif)
illustrates solely
[Stop 7 of A first session in Medley Interlisp](../../tour/medley/guided-session.md#7-draw-and-box-a-node-in-grapher)
(linked from
[browsing and inspection](../../medley/browsing-and-inspection.md#grapher-make-one-node-stand-out)
without re-embedding), superseding active embedding of the earlier static
[Grapher boxed root](#grapher-boxed-root) still; see the
[image-specific review and credits](../../screenshot-publication-rights-review.md#medley-grapher-border-action-boundaries).
These are three chronological action-boundary snapshots, not a continuous real-time
capture. No `Border` highlight was captured: the first frame retains a highlighted
`STOP` from the right press before movement to `Border`. The prompt window lies outside
the crop (the unpublished middle raw frame shows “Select node to have border
inverted.”). The cursor is not recorded; the ordered input journal and unscaled states,
rather than loop timing or pointer pixels, establish the two-stage modal edit.

**Capture identity and tools:** Session `t13b-graph`, generation
`000001-e5f88e331c80`, intermediate schema-2 record omitting the top-level `sysout` and
`sysout_evidence` fields in `run.json`; `launch_plan.source_kind=full`, the `full.sysout`
filename, and before/after base sysout SHA-256 digests establish the cold-launched
pinned `full.sysout`. X11 client `Medley` (window ID `2097153`, screen 0, origin
`(0,0)`, 1222 × 822). Same release, isolation, tool identities, and termination as
[Grapher boxed root](#grapher-boxed-root) (no new guest session was launched for this
clip). Local join digests (SHA-256): `run.json`
`21b9c55e0bd1a910404e8071638a3f59010f14780f33f12517eb4a7d43e04ba4`; `actions.jsonl`
`77febf22ab5f4b87b4e69e518b1a69f6360fe8044900c3e06b0a310ee96c36da`; frame sidecars
`7262fac7e2724ce98e9ad8193cbff1eb612814359873ede9d691ff5ce4a706b6` (`0008`),
`41d29f65bd8cc4a81f17fedb5f1e331dac2de0e486b58d4a46cf057dbdccc1f3` (`0009`), and
`86ad7e2c549a7488512b50bd989c4e383560ff1946b1f944aadd349f9439a611` (`0010`). Harness
revisions in this generation: launch
`f91aa4ab84a5357a51ca2bc2c2351298c373c0f52f00f853f8ae6431e696bb09` (32,808 bytes);
intents `1–15` and captures through `0007` used
`480101f67aa9b77248f10eee61a4037116d575f8bd5d05ce629d2af99364fdb8` (35,355 bytes);
intents `17–29` and all three selected captures (`0008–0010`) used
`768b387ad29540a74a4f1b9587611bd7e6b656fa70ba1109ad5aef16f2039258` (38,761 bytes).

**Input boundaries (client-relative):** After the earlier graph was closed with `STOP`,
click `Exec (XCL)` at `(210,345)` and type
`(il:showgraph (il:layoutsexpr '(root (left leaf) right)) (il:createw (il:createregion 575 300 350 220) "Synthetic tree") nil nil t t)`
(intents `17/19`). Inside the opened graph:

| Intent / outcome | Harness event | Frame |
| --- | --- | --- |
| `21/22` | Button 3 down in graph interior at `(680,360)` | `0008` |
| `23/24`, `25/26` | Move held to `(682,334)` (`Border`); button 3 up there | `0009` |
| `27/28`, `29/30` | Button 1 down/up on `ROOT` at `(597,315)` | `0010` |

**Frames, crop, and encoding.** Identical spatial crop `182x89+575+280` on each frame
with no resampling, annotation, or compositing:
`magick SOURCE -crop 182x89+575+280 +repage -strip CROP.png`, then
`magick -delay 90 CROP8.png -delay 85 CROP9.png -delay 115 CROP10.png -strip -loop 0 grapher-border-action-boundaries.gif`
(ImageMagick `7.1.2-35`, SHA-256
`e9c890e762be480f62bbfd330fd55b20e5927f84c93baf7e72dd8332ccde384d`). Published GIF:
`182 × 89`, 3 frames, 2.90 s loop, 2492 bytes, SHA-256
`db1c2a126bd8d72e486f73fe6edaa628df545c70222c34bb01d33b55726ac5aa`. Coalesced GIF
frames match raw crop RGB8 pixels (row-major, without alpha) bit-for-bit.

| Unpublished raw PNG (1222 × 822) | Captured 2026-12-13 UTC | Raw bytes | Raw PNG SHA-256 | Raw pixel SHA-256 | Decoded crop / GIF frame pixel SHA-256 | Delay |
| --- | --- | ---: | --- | --- | --- | ---: |
| `0008-menu3.png` | `04:41:43.703` | 7266 | `377d47c7d0274e6fcecd7b3ea22144713017ea245311795f81b1a3687a2933aa` | `3769e1e5fab8ee71b47471afd23eb26ef60e969884cd68f4be771643aa862072` | `2b0a9947ac021f136ee6847d0b385583094b50fc761f47e3e54280fa887046f5` | 90 cs |
| `0009-border-prompt.png` | `04:41:55.646` | 6410 | `4352b1224fcfac19bee66bc3aa69335c22fd9ea9e2ba9b83671ce29d9b7cce68` | `75b17ead1255efccb785f1ff52395aa9a2727f9f363cbee4a2c3d5064b47d87c` | `c44a989f0295b40cb978fc0f2ceb0dae5e0ff330c0376f2a88705f5d4336a0e8` | 85 cs |
| `0010-bordered.png` | `04:42:05.503` | 6424 | `693d3373cc8b901a5a1191f0de7e1ca0814f2ba678f83dc139461bc98370d99e` | `6fc9fa16f4ce4e5c26fc2a9c45e3cde6e3852dfe98801f9bd3040b5121f4abcc` | `06301fc2e9005be91c8b675413f5293510b92defc3d1baa6e465ae37e93b761a` | 115 cs |

**Termination (`04:42:29.749 UTC`):** Joined from `run.json`: harness host stop
(`termination_reason=stop_requested`), launcher `SIGTERM` (`−15`) and Xvfb `0`,
`forced_stop=true`, `state_may_be_incomplete=true`, `wrapper_kill_escalated=false`,
`guest_exit.kind=not_observed`, `guest_save_verified=null`,
`guest_persistence_verified=false`, and `private_sysout.status=absent`; base
`full.sysout` matched its launch digest.

## Deep-dossier studies: shared capture conditions

All four deep-dossier witness sessions below are schema-2 records (`sysout_evidence=verified-launch-plan`)
from the [Medley Xvfb computer-use harness](../../../scripts/medley-computer-use.py) at
1222 × 822 in `Medley` (XID `2097153`, screen 0, origin `(0,0)`). Each ran on Linux
x86-64 kernel `7.3.0` inside a private authenticated Xvfb `1280 × 960 × 24` display with
XTEST advertised, MIT-SHM absent, cookieless connections rejected, and TCP listening not
requested. Bubblewrap `0.12.0` launch plans (pre-exec provenance, not independent kernel
traces) specify unshared user, mount, PID, IPC, network, and UTS namespaces, read-only
release and X resources, and writable generation-private `/state`. Every run booted the
pinned [Medley release `medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e)
(Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57`, Maiko
`9259716e9a797fefcdb59b6418b00f434c48dc40`) with the release archive, `full.sysout` /
`MEDLEYDIR-INIT.LCOM` (EDITBM, MasterScope, FileBrowser See), `apps.sysout` /
`APPS-INIT.LCOM` (Rooms), and `ldex` matching the exact byte sizes and SHA-256 digests in
[Follow-up studies: shared capture conditions](#follow-up-studies-shared-capture-conditions).
Every base sysout matched its launch digest after shutdown, and every session ended via
`(il:logout)` with launcher/Xvfb return codes `0/0`, `termination_reason=launcher_exited`,
`forced_stop=false`, `wrapper_kill_escalated=false`, `state_may_be_incomplete=false`,
`guest_exit.kind=natural_wrapper_exit` (`direct_status_observed=false`),
`guest_save_verified=null`, and `guest_persistence_verified=false` (no private
`lisp.virtualmem` was reopened).

| Tool | Version / build | Bytes | SHA-256 | Sessions |
| --- | --- | ---: | --- | --- |
| `medley-computer-use.py` | deep-dossier build | 47135 | `b9b04201c9119221b3dba050ac6e46c6277423ba9fa356fd1ca08bd4ed9bf273` | All four sessions |
| `run.py` / `fetch.py` | session build | 13832 / 4075 | `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac` / `2ec9f5237d5dea21891c48e1f51ee8e5c1f7d53615457791f7ae2b268d385358` | All four sessions |
| `Xvfb` / `bwrap` / `python3.14` / `xdpyinfo` | `21.1.24` / `0.12.0` / `3.14.8` / `1.4.0` | same as above | Same digests as [Follow-up studies](#follow-up-studies-shared-capture-conditions) | All four sessions |
| `magick` (capture & offline crop) | `7.1.2-35` | 21624 | `e9c890e762be480f62bbfd330fd55b20e5927f84c93baf7e72dd8332ccde384d` | EDITBM & Rooms capture; all offline crops |
| `xdotool` | `4.20260303.1` | 100048 | `2576da9b9e3ec315ef6e7670cfad9f8d303d974d70a9187282fb0cd78c23a20a` | EDITBM & Rooms |
| `magick` (capture) | `7.1.2-34` | 21624 | `90ff65b0488b82000cf05dc6aedadfae89b53af095edb91a101a05298919c0f7` | MasterScope & FileBrowser See |
| `xdotool` | `4.20260303.1` | 100048 | `279f4fad9a9a868577062059a0cf93f63d4216114e0b6799fd98e1a9ef54450c` | MasterScope & FileBrowser See |

Every crop below is one contiguous native-scale rectangle with no resampling, annotation,
or compositing, cut offline with ImageMagick `7.1.2-35` (`e9c890e762be480f62bbfd330fd55b20e5927f84c93baf7e72dd8332ccde384d`):
`magick png:- -alpha off -crop GEOMETRY +repage -depth 8 -strip -define png:exclude-chunk=all PNG24:-`
(zero-based top-left origin). Pixel SHA-256 digests hash decoded row-major RGB8 bytes
without alpha and match the corresponding source rectangle bit-for-bit. Listed input
intents have matching `dispatched` XTEST outcomes at consecutive even sequences (proving
XTEST delivery only, not guest acceptance). Raw PNGs, sidecars, journals, and private
`lisp.virtualmem` files remain unpublished. Credit Interlisp.org, Xerox, Venue, John
Sybalsky, and other historical contributors and respective rights holders (with
Rooms-specific Venue & Xerox Corporation notices noted in its review). No affiliation,
endorsement, or sublicense is implied, and these PNGs are excluded from repository-wide
software and content licenses.

## EDITBM stroke and erase

[`editbm-seeded.png`](editbm-seeded.png) and [`editbm-stroke-and-erase.png`](editbm-stroke-and-erase.png)
support [Transactional edit, commit, reopen, and abort](../../medley/bitmap-editor.md#transactional-edit-commit-reopen-and-abort);
see the [image-specific review](../../screenshot-publication-rights-review.md#medley-editbm-seeded-and-stroke-and-erase-grids).
They show only the pre-**OK** baseline and edited endpoints (not pointer motion, **OK**
commit, `EQ` return-object identity, or **Abort** rollback).

**Capture:** `deep-graphics-t16s-regression-b` / `000001-f2867e415ca2`, `full.sysout`,
captured `2026-12-13` UTC: `0002-ok-before.png` at `07:42:39.842–07:42:39.988 UTC`
(through sequence `18`), `0003-ok-edited.png` at `07:42:42.548–07:42:42.700 UTC` (through
sequence `34`). Identical crop geometry `266x162+705+239` (43,092 pixels).

**Inputs (client-relative):** Intents `1–7` focus Exec `(156,300)`, park at `(970,410)`,
and load `editbm-fixture.lisp` (1,204 B, SHA-256
`dbc2363edf570160fe3025be95ed76b9468c74c02d677b466910d9ed0fef14fa`); `9` invokes
`(museum-editbm-run "ok")`; `11–17` place the editor at `(705,400)` and park at
`(970,410)` before `0002-ok-before.png`. Intents `19–27` hold left button 1 at `(750,340)`,
drag through `(766,340)`, `(782,340)`, and `(782,324)`, and release; `29/31` press and
release middle button 2 at `(734,356)` to erase `(1,2)`; `33` parks at `(970,410)` before
`0003-ok-edited.png`. Native `EDITBMMENU` (`OK`), the separate **Abort** pass, and
`(il:logout)` follow at intents `35–77`. Exact RGB comparison between the two frames
shows 645 changed pixels bounded by `(710,262)..(789,363)` inclusive; decoding the 1:1
preview `16x8+709+259` yields `[(1,2),(13,6)]` before and
`[(2,3),(3,3),(4,3),(4,4),(13,6)]` after.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0002-ok-before.png` (unpublished source) | 1222 × 822 | 5713 | `f62697df242493918b59dac838c03f70e437c3c667bfb32bf1e99a6d14963952` | `51ddf0dd8e76b96ab041a662a8a07b7cf9e5d78bfd3b767f17898c3532875905` |
| [`editbm-seeded.png`](editbm-seeded.png) | 266 × 162 | 926 | `7ed42259de658e6115ce6020d3260322334585c8cd611e11dfb10187708cd2e2` | `0e53f4f178f71accd49b8e6729dcfadebcada6d5b704bedf6854fc7aa863dcc5` |
| `0003-ok-edited.png` (unpublished source) | 1222 × 822 | 5736 | `8635cfafd0efbed7f305ff9c249d0e0413d1a1b59a09bdabd6bf29e039b44d4d` | `cd415c53fef67e6dcd79df851db76d645a5495b85183cd22e6d9fb4fb819e004` |
| [`editbm-stroke-and-erase.png`](editbm-stroke-and-erase.png) | 266 × 162 | 1009 | `103b158942117af433d8dfefcc8b957df6077e7ff36379ac81bf5af39187448e` | `804e45eb5e6610f6812bd3b6844a3e5076af44e32e03dcf86f8c9fd5eb891fd6` |

**Local join digests (SHA-256):** final `run.json` (13,553 B)
`2af3ae9ef93e3234987b22bdd1f3c0530a4761d48d89f46f658156e8be64df7c`; full `actions.jsonl`
(21,887 B, 78 rows / 39 pairs)
`a5c838911ade8a48fade868407ebdb8f2afab12f6734409709ab1d3a0d46b98e`; capture sidecars
`7b7502a7f5d837077ef6102cf004d27e7c7eef14651109f2b88c7448373f5a75` (`0002`, prefix digest
`3c02fbc098a3d7cf3d8dda97c25d3755f9244e7f50ac63b0fa5f5418eaf03bf0`) and
`7cb8c85ea1d7dbd2e0b5ecd41944ed9b4254fbba47d374a611d079e4252295e6` (`0003`, prefix digest
`4a1e3ac19afaea590889f0f547446f7399b7c817f90f174456bec533f17cbe0f`).

**Termination (`07:42:51.914 UTC`):** Joined from `run.json`: clean natural wrapper exit
after `(il:logout)` as summarized in
[Deep-dossier studies](#deep-dossier-studies-shared-capture-conditions). Unreused private
`lisp.virtualmem`: 11,561,984 bytes, SHA-256
`053ac4e2bb551d5427da464f59d3c5410b2d443b2867560c00a69f519fa458a2`.

## Rooms Amber Back Door

[`rooms-amber-back-door-original.png`](rooms-amber-back-door-original.png) and
[`rooms-amber-back-door-blue.png`](rooms-amber-back-door-blue.png) support
[What the guest demonstrated](../../medley/rooms-workflow.md#what-the-guest-demonstrated);
see the [image-specific review](../../screenshot-publication-rights-review.md#medley-rooms-amber-back-door-retargeting).
The two horizontal label strips show only the fixed `Blue` label at left (unchanged) and
the dark inverted Back Door label at right (`Original` → `Blue`) in `Amber`, omitting the
lower fixed `Original` door and all door-panel/knob artwork; route callbacks, traversal
destinations, label materialization, shared window geometry, and room membership come from
the action journal and checkpoint TSVs.

**Capture:** `deep-rooms-c93a98065c2a` / `000001-562ba019b310`, `apps.sysout`, captured
`2026-12-13` UTC: `0003-amber-moved.png` at `07:42:59.005–07:42:59.161 UTC` (through
sequence `24`), `0005-amber-back-from-blue.png` at `07:43:02.179–07:43:02.329 UTC`
(through sequence `36`). Identical crop geometry `268x14+720+296` (3,752 pixels).

**Inputs (client-relative):** Intents `1–13` activate Rooms at `(1120,640)`, focus Exec
at `(132,445)`, load `drr-probe.lisp` (3,181 B, SHA-256
`20d95f1466a346b84ec574958fb894cc172d9a53aaaf2ae4b679041e1f7536ca`), run `(drr-setup)`,
and observe `original-start`; `15/17` left-click `Original`'s fixed `Amber` door at
`(749,332)`; `19–23` observe `amber-first`, move `Shared sentinel`, and observe
`amber-moved` before `0003-amber-moved.png`. Intents `25/27` left-click `Amber`'s fixed
`Blue` door at `(749,332)`; `29` observes `blue-first`; `31/33` left-click `Blue`'s
inverted `Amber` Back Door at `(959,332)`; `35` observes `amber-back-from-blue` before
`0005-amber-back-from-blue.png`. Subsequent clicks on the retargeted Back Door (`37–47`),
fixed `Original` return (`49–53`), and `(il:logout)` (`55`) follow afterward. Exact RGB
comparison between the two strips shows 152 changed pixels bounded by `(937,297)..(979,308)`
inclusive—strictly inside the inverted Back Door label—with the fixed `Blue` band
byte-identical.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0003-amber-moved.png` (unpublished source) | 1222 × 822 | 6144 | `f6b1e099bae4b8e9de5794c98784833a12517cab16ec2c6d727f9306f2a21636` | `cce53077a039e6e119c8d24f674dfb256f1026a6cbb7c4b5cbbddc56a9a8feac` |
| [`rooms-amber-back-door-original.png`](rooms-amber-back-door-original.png) | 268 × 14 | 350 | `2d495a388b38d027b279e0f5c2d5a0ade44f0e9475b9d978feb65bbef8f8886f` | `394a8d42b18e6145dda4de310bb873f6dd97cab00517335c28eb5d1b437d456b` |
| `0005-amber-back-from-blue.png` (unpublished source) | 1222 × 822 | 6071 | `ee2f0ead0aba4026fa6d2c0053e868f16dcbc79a869a0dacffde8eb2e83c464b` | `11ec7337c7c155273bf66e5ec8579434cc2c56073aa7099cce2d15ce2f96ea35` |
| [`rooms-amber-back-door-blue.png`](rooms-amber-back-door-blue.png) | 268 × 14 | 314 | `78ca9c60481be36e9fd582a649d5c2ce70f219339f1840bb0b086d2f7db09084` | `ba2af580a0be638ce881fd4fa2606b0d915d397dec822f0da7923929236d3d1c` |

**Local join digests (SHA-256):** final `run.json` (13,507 B)
`1a69aa977f1c5061fa57036198193234359f2c764b12038303ece562db0fdaba`; full `actions.jsonl`
(15,906 B, 56 rows / 28 pairs)
`b3a2a00ac7bc37e4c78b540d5eee5d436f9f148056b1c04071fd235d78f90c4c`; capture sidecars
`accc724932ad39a7af1564e52b261b285f0b7230e3cd4167d6ebd7fa7a0d86c6` (`0003`, prefix digest
`58028c7026398677050713cc6d3bfbb6ac2f98285f6b45c30397462f0475d273`) and
`37e9f48e368b48a089fa6f862a10960d5a3a6a3f8a70a0d70af568a42f8a601d` (`0005`, prefix digest
`32b51cc5e0f0af8f7e55521e44b73dd10083f235b8149c7d8f15d47d95bdd269`).

**Termination (`07:43:07.298 UTC`):** Joined from `run.json`: clean natural wrapper exit
after `(il:logout)` as summarized in
[Deep-dossier studies](#deep-dossier-studies-shared-capture-conditions). Unreused private
`lisp.virtualmem`: 13,883,904 bytes, SHA-256
`c633f2973a4e69f83f5dcb8d7888e0a4888ad7a4f3143b8faa1bda3859d41c37`.

## MasterScope Browser redraw

[`masterscope-browser-stale.png`](masterscope-browser-stale.png) and
[`masterscope-browser-redrawn.png`](masterscope-browser-redrawn.png) support
[Graphical path browser: invalidation and click-to-redraw](../../medley/program-analysis.md#graphical-path-browser-invalidation-and-click-to-redraw);
see the [image-specific review](../../screenshot-publication-rights-review.md#medley-masterscope-browser-stale-and-redrawn-call-paths).
They show the pre-hover stippled invalidated graph (`DD-OLD`, low contrast under native
stipple) and the click-refreshed graph (`DD-NEW`); hover non-refresh, same guest window
and replacement graph identity, outgoing adjacency, button callbacks, timing, and omission
of repeated `SHOW PATHS`/`ANALYZE` rest on the action journal and guest exports.

**Capture:** `deep-devtools-01f516ec90c9` / `000001-1c73c2de1602`, `full.sysout` with
`{MEDLEY}/library/BROWSER.LCOM` loaded, captured `2026-12-13` UTC: `0003-invalidated.png`
at `07:43:07.871–07:43:08.036 UTC` (through sequence `62`), `0004-redrawn.png` at
`07:43:21.380–07:43:21.538 UTC` (through sequence `96`). Identical crop geometry
`197x82+680+380` (16,154 pixels).

**Inputs (client-relative):** Intents `1–21` focus Exec `(156,300)`, load
`{MEDLEY}/library/BROWSER.LCOM`, define `DD-ROOT`, `DD-MID`, `DD-OLD`, and `DD-NEW` via
`IL:DEFINEQ`, run `. ANALYZE` and `. SHOW PATHS FROM DD-ROOT`, and place the window with
a held left click at `(680,460)`; `23–49` export `initial.out` and record
`*dd-old-graph*`; `51` redefines `DD-MID` to call `DD-NEW` via `IL:DEFINEQ`; `53–61`
export `invalidated.out` before `0003-invalidated.png` (which precedes the hover check).
Intents `63–73` hover `(735,410)` without clicking and export `after-hover.out`; `75/77`
perform a held left click at `(735,410)`; `79–95` return to Exec and export `redrawn.out`
before `0004-redrawn.png`. `(il:logout)` follows at intent `97`. Exact RGB comparison
shows 2,761 changed pixels within `(684,397)..(870,456)` inclusive inside the graph
interior.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0003-invalidated.png` (unpublished source) | 1222 × 822 | 8815 | `f948c50b369d3935ae8941c5be4961956dfd7c24edfda4a647d7958e587b05bc` | `61ed2eac932241e4ee9e9a1c0cac166dcd2e165d29b2308a43cbb245d8b442ab` |
| [`masterscope-browser-stale.png`](masterscope-browser-stale.png) | 197 × 82 | 796 | `22be97a7770c4cef889d464199dcca3f42922c10cb4ad4231e4fc74020447da3` | `ada8ffd12de2a75ec088c0da1bf0c3d9a5f0364661abaab04648452d14bee051` |
| `0004-redrawn.png` (unpublished source) | 1222 × 822 | 8488 | `e63aad9d89bd5ef4a5d030a5217263596c96fb0f00548e90da339c2f4905145e` | `9e414d4df1c7575592826549d6807633a46c731e18e7dc29341fcde250ee23f9` |
| [`masterscope-browser-redrawn.png`](masterscope-browser-redrawn.png) | 197 × 82 | 744 | `8212f11611aff8615ca68a8c0c7c786c668284276143c0b5e3c69d59c490f6e9` | `18c536819f339aa0a4344b634d1b1aadf7a78d5780c96b52f6edc600d32a2e68` |

**Local join digests (SHA-256):** final `run.json` (13,533 B)
`b0829aac8e224745b2f9acb5044e390e467e3d21a64a23dd3289fee6c145c2b3`; full `actions.jsonl`
(28,550 B, 98 rows / 49 pairs)
`2ddd505dbc5ef5e94f90b7ad9f6be5d5b58b885789a87b7c72ba74c52e31e1b8`; capture sidecars
`bc1e1164ffce1d0232234d3bd133b27c03290c9a3a7dc99adc9ed2a6542d6c55` (`0003`, prefix digest
`a56debe56fa6d43ed7007550a803e02bf278e3315abb3354803046e98396c857`) and
`9668342ab0037e26a6a2d751cd518951bdc56050c7b65d82825c3fa0231412bb` (`0004`, prefix digest
`a8a6953f8225d0d50824de687d1333efc02d88d344b840019eeca5f93af4b7a9`).

**Termination (`07:43:21.926 UTC`):** Joined from `run.json`: clean natural wrapper exit
after `(il:logout)` as summarized in
[Deep-dossier studies](#deep-dossier-studies-shared-capture-conditions). Unreused private
`lisp.virtualmem`: 11,564,032 bytes, SHA-256
`0a525ea511ad15559766f80f70d1bc7f10d6717eb2429efac7a1e20edd96c81e`.

## FileBrowser See readonly after restore

[`filebrowser-see-readonly-after-restore.png`](filebrowser-see-readonly-after-restore.png)
supports
[Paired native See test with one private Courier metrics file](../../medley/filebrowser-see.md#paired-native-see-test-with-one-private-courier-metrics-file);
see the [image-specific review](../../screenshot-publication-rights-review.md#medley-filebrowser-see-read-only-viewer-after-metrics-restoration).
It documents the already-open read-only TEdit viewer and its `Text is read only--aborted`
diagnostic after restoring `FONTDIRECTORIES` and pressing `x`; the temporary override,
restoration, unchanged fixture bytes, matched failing stock control
(`deep-filing-control-9b9570ba35a1` / `000001-a6cb5561f71b`, unpublished), and repair
boundary come from the paired guest exports and action journals.

**Capture:** `deep-filing-metrics-9b9570ba35a1` / `000001-3dae6c96fdfe`, `full.sysout`
with generation-private `COURIER00-MRR.MEDLEYPOSTSCRIPTFONT` (6,675 B, SHA-256
`0b2c12f07d946383c972b6fe2cc76f52ec3b270b50daccfe285665a1944091d1`, not distributed here),
captured `2026-12-13` at `07:42:58.232–07:42:58.389 UTC` (through sequence `54`). Crop
geometry `256x72+406+608` (18,432 pixels).

**Inputs (client-relative):** Intents `1–15` focus Exec `(325,420)`, load `see-probe.lisp`
(2,302 B, SHA-256 `fbffbe785e19415c1b4863778ef17244cfa46064592bee868ee0d8067ed2efbe`) on
synthetic `witness.txt` (45 B, SHA-256
`1056326df34d19c5f157ab3dc4936861f862a43a8974ef479aa63109e7448d85`), select the row at
`(580,312)`, and record baseline state; `17–23` redirect PostScript `FONTDIRECTORIES` to
`{UNIX}/state/see-metrics/` and record scoped state; `25/27` left-click unpatched **See**
at `(994,340)`; `29–33` move to `(920,679)` and place the viewer; `35–39` record
`see-after.tsv`; `41–47` restore the original `FONTDIRECTORIES` value and record
`see-restored.tsv`; `49/51` click the open viewer at `(491,654)`; `53` presses `x` before
`0004-readonly.png`. `see-readonly.tsv` (`55–59`) and `(il:logout)` (`61`) follow
afterward.

| PNG | Dimensions | Bytes | PNG SHA-256 | Pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| `0004-readonly.png` (unpublished source) | 1222 × 822 | 8487 | `3104c419293a9f4259c18977502715d67173b74108169e50ed354f06ee806ba1` | `4a7c132ef8edd0c75b92989589740b2af06f451ccff26139b3e9a5e9a7e15335` |
| [`filebrowser-see-readonly-after-restore.png`](filebrowser-see-readonly-after-restore.png) | 256 × 72 | 1414 | `421c747f2dba02497f2a811e945f50fe261d0f99564f20cbd95cd3d1303f0e7c` | `a185837cf512643a03b723cc211e9ef46aef37139d8fc32fcc7d4ff1d9f1e105` |

**Local join digests (SHA-256):** final `run.json` (13,557 B)
`65f41e1626c313a5618ce5f6d9f5273946d3c76d042656f90b1ee5f5738a13e1`; full `actions.jsonl`
(17,521 B, 62 rows / 31 pairs)
`dd68518af958b686046570fdc01d11224f1b7fc098236724d21b4bded8c7d0f6`; capture sidecar
`495a3d6f4e716a147e65e898b770ababa21a0c44aa79ea477697e3cbd92a13aa` (prefix digest
`866f5c1da97d53301228dd7708f7584956b090ae81dcf2a62c48d46f317a0f1f`). Matched stock
control (`deep-filing-control-9b9570ba35a1` / `000001-a6cb5561f71b`, unpublished
`0002-stock-error.png` through sequence `20`): `run.json`
`33f4ae2e99e959a7bbd1db092fb3abae000c53788e37aef625c0ecb657b09acb`, `actions.jsonl`
`f2b1371752b67b3a6c17f5ec7282cda683228eb8684b4958f56cf00a071eb46d`.

**Termination (`07:42:59.933 UTC`):** Joined from `run.json`: clean natural wrapper exit
after `(il:logout)` as summarized in
[Deep-dossier studies](#deep-dossier-studies-shared-capture-conditions). Unreused private
`lisp.virtualmem`: 11,616,768 bytes, SHA-256
`aa03ca1a16242fa9f4fcbd153cfcafedaf322cbf3c31198a0613f2c8eacd5964`.
