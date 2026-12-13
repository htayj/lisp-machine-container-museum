# Curated Medley runtime screenshots

This catalog records the three reviewed, native-scale Medley runtime excerpts published
in the museum: one Exec transcript for [A first session in Medley Interlisp](../../tour/medley/guided-session.md)
and two editor details for the [pinned-release editor comparison](../../medley/software.md#editor-launch-probes).

| Curated PNG | Size | Used in | What it establishes |
| --- | --- | --- | --- |
| [`exec-label.png`](exec-label.png) | 325 × 98 | [Guided session](../../tour/medley/guided-session.md) | Prompts `2>`–`5>` in `Exec (XCL)` defining `museum-label`, calling it, and extracting `MEDLEY` via `(second *)` |
| [`sedit-definition.png`](sedit-definition.png) | 337 × 55 | [Software guide](../../medley/software.md#editor-launch-probes) | SEdit window title (`Package: XCL-USER`) and two rendered lines of the synthetic Lisp definition |
| [`tedit-scratch-text.png`](tedit-scratch-text.png) | 154 × 40 | [Software guide](../../medley/software.md#editor-launch-probes) | TEdit modified-document title (`* Museum TEdit`) above one line of synthetic typed text |

**Rights and exclusion.** Each image relies on [capture-specific U.S. fair use](../../screenshot-publication-rights-review.md#capture-specific-conclusion).
Credit Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors
and respective rights holders. No affiliation or endorsement is implied. These three
PNGs are excluded from any repository-wide software or content license; raw captures,
logs, sidecars, cookies, and guest state remain unpublished in ignored build trees.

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
