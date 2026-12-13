# Curated Medley runtime screenshots

This catalog records the reviewed, native-scale Medley runtime excerpts and teaching
animation published in the museum: an Exec transcript for
[A first session in Medley Interlisp](../../tour/medley/guided-session.md) and
[Finding your way around Medley Interlisp](../../tour/medley/orientation.md), two editor
details for the [pinned-release editor comparison](../../medley/software.md#editor-launch-probes)
and [application atlas](../../tour/medley/applications.md), a staged background-menu
gesture animation for the Medley guided tour and atlas, ten `full.sysout` workflow
stills for [editor workflows](../../medley/editor-workflows.md),
[browsing and inspection](../../medley/browsing-and-inspection.md),
[DInfo online help](../../medley/help-workflow.md),
[program analysis](../../medley/program-analysis.md),
[optional software](../../medley/optional-software.md), and
[debugging and tracing](../../medley/debugging-and-tracing.md), and three `apps.sysout`
stills for [Medley application profiles](../../medley/application-profiles.md).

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
| [`grapher-boxed-root.png`](grapher-boxed-root.png) | 182 × 54 | [Browsing and inspection](../../medley/browsing-and-inspection.md#grapher-make-one-node-stand-out) (linked from [Guided session](../../tour/medley/guided-session.md)) | Grapher `Synthetic tree` showing `ROOT` boxed after `Border`, with edges to `RIGHT`, `LEFT`, and `LEAF` |
| [`dinfo-lookup-menu.png`](dinfo-lookup-menu.png) | 168 × 99 | [DInfo help workflow](../../medley/help-workflow.md#browse-from-the-background-menu) | Held `IRM DInfo` title menu highlighting `Lookup` above `Expanded Menu`, with zero manual body retained |
| [`clos-browser-synthetic-class.png`](clos-browser-synthetic-class.png) | 125 × 40 | [Application profiles](../../medley/application-profiles.md#clos-available-at-boot) | `CLOS-browser` in `apps.sysout` displaying the single synthetic class node `MUSEUM-SAMPLE` |
| [`rooms-operations-menu.png`](rooms-operations-menu.png) | 121 × 106 | [Application profiles](../../medley/application-profiles.md#rooms-from-loaded-code-to-a-live-workspace) | Rooms submenu in `apps.sysout` from `Go to Room` through highlighted `Make Door` |
| [`notecards-synthetic-card.png`](notecards-synthetic-card.png) | 299 × 58 | [Application profiles](../../medley/application-profiles.md#notecards-activation-does-not-create-a-note) | Synthetic NoteCards Text card showing guest-local NoteFile context, `* Museum card` title, and `Synthetic card body` |
| [`masterscope-refreshed-callers.png`](masterscope-refreshed-callers.png) | 300 × 193 | [Program analysis](../../medley/program-analysis.md#watch-a-call-disappear) | MasterScope returning `(MUSEUM-ROOT)` before redefinition, then `NIL` without a second `ANALYZE`, and `(CONS)` for outbound calls |
| [`sketch-palette-rectangle.png`](sketch-palette-rectangle.png) | 548 × 326 | [Optional software](../../medley/optional-software.md#sketch) | Sketch viewer showing a plain synthetic rectangle beside its attached right-hand command palette |
| [`lafite-no-mail-handler.png`](lafite-no-mail-handler.png) | 200 × 58 | [Optional software](../../medley/optional-software.md#lafite) | Lafite front panel displaying `No Mail Handler Loaded` above `Browse`, `Send Mail`, and `Quit` |
| [`debugger-breakpoint-ok-menu.png`](debugger-breakpoint-ok-menu.png) | 533 × 150 | [Debugging and tracing](../../medley/debugging-and-tracing.md#pause-a-call-then-decide-what-to-do-with-it) | Held `BREAKPOINT` menu highlighting `OK` beside the suspended `(MUSEUM-DOUBLE 7.)` stack frame |

**Rights and exclusion.** Each image and animation relies on
[capture-specific U.S. fair use](../../screenshot-publication-rights-review.md#capture-specific-conclusion).
Credit Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors
and respective rights holders. No affiliation or endorsement is implied, and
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

This native-scale Grapher excerpt is embedded in the node-editing workflow in
[browsing and inspection](../../medley/browsing-and-inspection.md#grapher-make-one-node-stand-out)
([A first session in Medley Interlisp](../../tour/medley/guided-session.md) links to
that dossier without embedding the image); see the
[image-specific review](../../screenshot-publication-rights-review.md#medley-grapher-boxed-root).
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
