---
type: Application Dossier
title: Multi-room routes, Back Doors, and shared window placements in Medley Rooms
description: A pinned apps.sysout workflow exercising fixed and inverted Back Doors across three named Rooms and verifying independent per-room geometry for one shared native Interlisp window.
tags: [medley, rooms, workspaces, windows, preservation]
timestamp: 2026-12-13T08:00:00Z
---

# Multi-room routes, Back Doors, and shared window placements in Medley Rooms

**Across three named Rooms (`Original`, `Amber`, and `Blue`) on the pinned Linux x86-64 `apps.sysout`, six real left-button clicks on unmodified native Rooms doors demonstrated two core workspace behaviors: a Back Door targets only the immediately preceding named room rather than popping a navigation stack, and a single shared native window retains independent geometry per room while remaining hidden—not closed or destroyed—in rooms without a placement.** Returning from `Blue` to `Amber` via `Blue`'s inverted `Amber` Back Door retargeted `Amber`'s *same* inverted Back Door from `Original` to `Blue`. Clicking it again reentered `Blue`; returning to `Original` required `Amber`'s separate fixed `Original` door. Meanwhile, moving the shared `Shared sentinel` window inside `Amber` updated `Amber`'s placement to `(635 265 130 60)` without disturbing `Original`'s `(625 135 130 60)` placement, and visiting `Blue` hid it cleanly.

This [M12 Rooms](software-areas-and-applications.md#m12-rooms) study deepens the museum's earlier single-switch and door-installation checks in [application profiles](application-profiles.md#rooms-from-loaded-code-to-a-live-workspace) and the [Apps guided tour](../tour/medley/apps-session.md). For activation ownership, full Rooms popup menu trees, and window-menu overrides, see the [`apps.sysout` desktop specification](apps-desktop-reimplementation-specification.md#rooms). This dossier covers one bounded three-room graph on cold [Medley release `medley-261130-635f9f8f_260319-9259716e`][release] (`apps.sysout` + `APPS-INIT.LCOM`); it does not test suite persistence, room inclusions, or historical Xerox workstations.

## Historical manual, pinned source, and UI substrate

- **Historical manual (corroboration, not a modern oracle):** Envos's *ROOMS, Medley Release* (Document 300001, September 1988; [pinned scan `rooms/rooms-manual.pdf`][rooms-manual], `23,269,880` bytes, SHA-256 `3b578cd44c925612726d6d8a9bb6f8bb410890310237efa4590f1618b9bf53ad`, identical in the release tree) describes shared window identity with per-room regions and placement copying on printed pp. 4-1–4-3 (PDF pp. 40–42), and inverted Back Doors that retarget upon room entry on p. 5-4 (PDF p. 49). Those passages document historical intent rather than proving that every menu path, modifier chord, or variant behaves identically in the maintained Linux build.
- **Pinned source (Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57`, Maiko `9259716e9a797fefcdb59b6418b00f434c48dc40`):**
  - [`ROOMS-INTERACTIVE`][rooms-interactive] (SHA-256 `a714b2c1a9d0e1ef885cc36e1debfdc277d7baeedd0fb3122c0f4131139a6b30`): `MAKE-DOOR` captures a fixed destination room name, whereas `MAKE-BACK-DOOR` builds an inverted button whose `:TEXT-FORM` and `:ACTION` read `*BACK-DOOR-ROOM-NAME*`. On named-to-named room entry, `BACK-DOOR-ENTRY-FUNCTION` sets `*BACK-DOOR-ROOM-NAME*` to the departing room's name. `INTERACTIVE-COPY-PLACEMENT` delegates to `INTERACTIVE-MOVE-OR-COPY-PLACEMENT` with the copy flag set—the same placement path behind the window menu's `Copy to another room`. (Unnamed-room branches were not exercised.)
  - [`ROOMS-CORE`][rooms-core] (SHA-256 `e79486f0f2b7f543db4e8be23b62d6dae51ce6a2a7f678fef72960e67d6131d4`): `COPY-PLACEMENT` copies region and property slots while keeping the exact same `PLACEMENT-WINDOW` reference; `MOVE-PLACEMENT` with copy enabled retains both placement records. During transitions, `GO-TO-ROOM-INTERNAL` updates departing placements (`UPDATE-PLACEMENT`), hides departing windows, invokes entry hooks while the departing room is still current, assigns the target room, and restores target placements (`PLACE-PLACEMENT`).
  - [`ROOMS-BUTTONS`][rooms-buttons] (SHA-256 `5a880037c76bc3a180fa2dd041155c22a5f892c5d80ba4ea8d90f0324a8d5e20`) and [`ROOMS-D`][rooms-d] (SHA-256 `84f6c567e4d3c11b63915814d1cd4a44e84081818e8e79a9542655f6e1f11b2c`): `MAKE-BUTTON-WINDOW` allocates a native Interlisp window with `IL:CREATEW`, installs `BW-BUTTONEVENTFN`, and refreshes dynamic button text through `UPDATE-BUTTON` on repaint and top events; `MOVE-WINDOW`, `WINDOW-REGION`, and `WINDOW-VISIBLE-P` operate directly on native window regions and screen visibility.
- **UI substrate (not CLIM):** Rooms manages native Interlisp-D windows, window placements, and `ROOMS-BUTTONS` windows inside Maiko's single emulated X11 `Medley` window (`1222×822`). It has no CLIM application frame, port, or presentation layer.

## Portable workflow and opt-in replay

Verify offline prerequisites via [the private Xvfb harness](runtime.md) (`python3 scripts/medley-computer-use.py doctor`), with `python3`, `Xvfb`, `bwrap`, `xdotool`, `xdpyinfo`, and ImageMagick 7's `magick` on `PATH`. Ordinary test discovery skips live guest launches; opt into the replay from the repository root with:

```sh
RUN_MEDLEY_ROOMS_ROUTES=1 python3 -m unittest discover -v -s tests \
  -p test_medley_rooms_routes.py
```

The [opt-in test](../../tests/test_medley_rooms_routes.py) (SHA-256 `b58351bc35989826b68ae604b492c2efd4d4097fb94273780953985b2b721962`) boots a fresh `apps.sysout` session (`deep-rooms-<hex>`) inside generation-private state and keeps fixture setup strictly separate from measured GUI door transitions:

1. **Activate Rooms and set up the three-room fixture.** A held left click on **ACTIVATE FEATURES → `ROOMS`** (`(1120,640)`) activates Rooms, clicking **Exec (XCL)** (`(132,445)`) focuses the Exec, and a subsequent Exec form loads the scratch probe. Using stock Rooms constructors rather than re-testing interactive menu placement, the setup creates `Amber` and `Blue`, copies the stock Exec placement into both rooms via `ROOMS::MOVE-PLACEMENT` (so every checkpoint can query the same REPL without installing transition hooks), creates `Shared sentinel` at guest region `(625 135 130 60)` (`(left bottom width height)`) in `Original`, and copies its placement to `Amber` via `ROOMS::INTERACTIVE-COPY-PLACEMENT`. It also places one room-local sentinel at `(800 125 130 60)` in each room (`Original sentinel`, `Amber sentinel`, `Blue sentinel`), installs fixed doors (`Amber` in `Original`; `Blue` and `Original` in `Amber`) via `ROOMS::MAKE-DOOR`, and installs inverted Back Doors (`amber-back` in `Amber`; `blue-back` in `Blue`) via `ROOMS::MAKE-BACK-DOOR`.
2. **Traverse six edges through unmodified GUI door clicks.** After setup, all six room transitions run strictly through real XTEST left down/up clicks (~260 ms dwell) on the visible door windows, invoking the unmodified `BW-BUTTONEVENTFN` callback with no guest transition form or hook assisting the click:
   - Click `Original`'s fixed **`Amber`** door → observe `amber-first`.
   - Move `Shared sentinel` inside `Amber` via native `ROOMS::MOVE-WINDOW` to `(635 265 130 60)` → observe `amber-moved` (the only mutating Lisp form between setup and logout).
   - Click `Amber`'s fixed **`Blue`** door → observe `blue-first`.
   - Click `Blue`'s inverted **`Amber`** Back Door → observe `amber-back-from-blue` (confirming `amber-back` now displays `Blue`).
   - Click `Amber`'s inverted **`Blue`** Back Door → observe `blue-again`.
   - Click `Blue`'s inverted **`Amber`** Back Door → observe `amber-again`.
   - Click `Amber`'s fixed **`Original`** door → observe `original-return`.
3. **Verify each checkpoint and log out cleanly.** At each of the eight checkpoints, the guest writes a TSV recording the current room name, on-screen membership (`ROOMS::ALL-WINDOWS`), placement membership via `ROOMS:FIND-PLACEMENT` and `ROOMS::PLACEMENT-WINDOW` for the exact same `EQ` window objects, the live `ROOMS::WINDOW-REGION` of `Shared sentinel` (or `NIL` when hidden), and the materialized button label (`ROOMS::TEXT-STRING` of `ROOMS::BUTTON-TEXT`, not merely `*BACK-DOOR-ROOM-NAME*`), which the Python oracle asserts alongside a local screenshot. `(IL:LOGOUT)` ends the session cleanly.

## What the guest demonstrated

| Checkpoint | Current room | Local sentinel visible | `Shared sentinel` region | Visible fixed / inverted door labels |
| --- | --- | --- | --- | --- |
| `original-start` | `Original` | `Original sentinel` | `(625 135 130 60)` | fixed `Amber` |
| `amber-first` | `Amber` | `Amber sentinel` | `(625 135 130 60)` | fixed `Blue`, `Original` / inverted `Original` |
| `amber-moved` | `Amber` | `Amber sentinel` | `(635 265 130 60)` | fixed `Blue`, `Original` / inverted `Original` |
| `blue-first` | `Blue` | `Blue sentinel` | absent (`NIL`) | inverted `Amber` |
| `amber-back-from-blue` | `Amber` | `Amber sentinel` | `(635 265 130 60)` | fixed `Blue`, `Original` / inverted `Blue` |
| `blue-again` | `Blue` | `Blue sentinel` | absent (`NIL`) | inverted `Amber` |
| `amber-again` | `Amber` | `Amber sentinel` | `(635 265 130 60)` | fixed `Blue`, `Original` / inverted `Blue` |
| `original-return` | `Original` | `Original sentinel` | `(625 135 130 60)` | fixed `Amber` |

Three behavioral results stand out:

- **One-step Back Door retargeting, not a history stack:** Comparing `amber-moved` with `amber-back-from-blue` shows `Amber`'s two fixed doors at left unchanged while its single inverted Back Door switches label and destination from `Original` to `Blue`. Clicking `amber-back` then returns to `Blue` (`blue-again`) instead of unwinding back to `Original`; only `Amber`'s fixed `Original` door completes `original-return`.
- **Shared identity with distinct per-room geometry:** Across all eight checkpoints, `Shared sentinel` kept placement membership `Original,Amber` for the exact same window object. Relocating it to `(635 265 130 60)` in `Amber` persisted across `amber-back-from-blue` and `amber-again`, left `Blue` free of it without destroying the window, and restored `(625 135 130 60)` upon `original-return`.
- **Room-local window isolation:** `Original sentinel`, `Amber sentinel`, and `Blue sentinel` shared the same `(800 125 130 60)` guest coordinates and appeared exclusively in their own rooms (for example, `blue-first` showed only `Blue sentinel` and `Blue`'s inverted `Amber` door among the fixture windows).

![In Amber before visiting Blue, the fixed door's light label at left reads Blue; the dark Back Door label at right reads Original.](../assets/medley-screenshots/rooms-amber-back-door-original.png)
![Back in Amber after visiting Blue, the light Blue label is unchanged; the dark Back Door label now reads Blue.](../assets/medley-screenshots/rooms-amber-back-door-blue.png)

*Runtime observation, pinned `apps.sysout` (2026-12-13 UTC): native-scale horizontal label strips from `Amber` before visiting `Blue` (`amber-moved`, first) and after returning from `Blue` (`amber-back-from-blue`, second). Within each strip, the fixed `Blue` label at left stays unchanged while the dark inverted Back Door label at right retargets from `Original` to `Blue` (the lower fixed `Original` door and door-panel graphics lie outside the strip). These stills show rendered labels only—not the route callback, traversal destination, materialized label query, shared window placement, or room membership, which come from the ordered action journal and guest TSV exports. Medley and Rooms interfaces credited to Venue & Xerox Corporation, Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and respective rights holders; no affiliation or endorsement is implied. Reproduced for scholarship under [documented U.S. fair use](../screenshot-publication-rights-review.md#medley-rooms-amber-back-door-retargeting), with full provenance in the [curated Medley screenshot catalog](../assets/medley-screenshots/index.md#rooms-amber-back-door), and excluded from repository-wide software and content licenses.*

**Bounded input surface.** Live pointer coverage in this study consists of left press/release on **ACTIVATE FEATURES → `ROOMS`**, **Exec (XCL)** focus, and six unmodified left-button presses dispatched to `BW-BUTTONEVENTFN` on native Rooms door windows. Broader background and window-menu trees, `Move`/`Close` window overrides, and middle/modifier door gestures remain cataloged in the [`apps.sysout` desktop specification](apps-desktop-reimplementation-specification.md#rooms-menu-window-overrides-and-button-gestures) and are not re-exercised here.

## Runtime provenance

Two fresh opt-in runs passed (`15.373 s` and `15.444 s`; ordinary discovery skipped) on `2026-12-13` (UTC) under schema 2 (`sysout_evidence=verified-launch-plan`), producing byte-identical guest TSV files across all eight checkpoints. Release artifacts match the [application-profile pins](application-profiles.md#reproducing-the-observations): public archive `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` (`183,306,570` bytes, SHA-256 `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`), read-only base `apps.sysout` (`13,567,488` bytes, SHA-256 `ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7`, verified unchanged before and after both runs), `APPS-INIT.LCOM` (`10,240` bytes, SHA-256 `4fc7d5834b2e9c19923e6bba038ba7442c4f0e7caf330bfe10b9c15dca0f6933`), and Maiko `ldex` (`1,285,520` bytes, SHA-256 `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc`).

Host toolchain and sandbox: Linux x86-64 kernel `7.3.0`, Python `3.14.8`, Bubblewrap `0.12.0` (SHA-256 `5616498792a5737c97e535d064461fb68c44d03420d6a9c69eb7b7fbcd8ff0bb`, isolated user, mount, PID, IPC, network, and UTS namespaces with read-only release mount and writable private `/state`; launch-plan provenance, not a kernel trace), Xvfb `21.1.24` (SHA-256 `492845a50620393ce0dab733c40e09c24a10d188e1df241831253fe6de3de6b5`, `1280×960×24`, XTEST advertised, MIT-SHM absent, TCP disabled, unauthenticated connections rejected), `xdotool` `4.20260303.1`, `xdpyinfo` `1.4.0`, ImageMagick `7.1.2-35`, harness `scripts/medley-computer-use.py` SHA-256 `b9b04201c9119221b3dba050ac6e46c6277423ba9fa356fd1ca08bd4ed9bf273`, and launcher `containers/medley/run.py` SHA-256 `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`. Both runs targeted host X window `Medley` (XID `2097153`, screen 0, `(0,0)`, `1222×822`).

| Session / generation | UTC start → end | `run.json` / `actions.jsonl` SHA-256 | Private `lisp.virtualmem` (`13,883,904` B, not reused) |
| --- | --- | --- | --- |
| `deep-rooms-c93a98065c2a` / `000001-562ba019b310` (primary) | `07:42:52.139` → `07:43:07.298` | `1a69aa977f1c5061fa57036198193234359f2c764b12038303ece562db0fdaba` / `b3a2a00ac7bc37e4c78b540d5eee5d436f9f148056b1c04071fd235d78f90c4c` | `c633f2973a4e69f83f5dcb8d7888e0a4888ad7a4f3143b8faa1bda3859d41c37` |
| `deep-rooms-c69ba00a73ec` / `000001-c248f97a9264` (repeat) | `07:42:36.695` → `07:42:51.829` | `fb7a30e0434183d99b2129500396448be4e2df80aca91be86fa034a233fdecac` / `e42961aa172d432cba2b9cc77b54fc6072136bd28beb06f6210648e7d94a105d` | `c0e757e9a3859d0b87119e3c0f4d57423672645716d32fc907937d34a489118e` |

Shared guest probe and representative TSV digests (identical across primary and repeat): `drr-probe.lisp` `20d95f1466a346b84ec574958fb894cc172d9a53aaaf2ae4b679041e1f7536ca`; `drr-amber-back-from-blue.tsv` `72592988fb803496d1c8af2d0b4ea04959775198ab8c240eec8088d69f72056a`; `drr-original-return.tsv` `8fd3fa5219adce3a2ff824c4bb9381c441cfd440579b570b9c9e696bf5369698`.

**Ordered input journal (both runs: 28 intents, 28 `dispatched` outcomes; odd numbers are intents and the next even numbers are linked outcomes):** `1,3` activate Rooms `(1120,640)`; `5,7` focus Exec `(132,445)`; `9` load probe; `11` setup; `13` observe `original-start`; `15,17` click `Original` fixed `Amber` door `(749,332)`; `19` observe `amber-first`; `21` move `Shared sentinel`; `23` observe `amber-moved`; `25,27` click `Amber` fixed `Blue` door `(749,332)`; `29` observe `blue-first`; `31,33` click `Blue` inverted `Amber` door `(959,332)`; `35` observe `amber-back-from-blue`; `37,39` click `Amber` inverted `Blue` door `(959,332)`; `41` observe `blue-again`; `43,45` click `Blue` inverted `Amber` door `(959,332)`; `47` observe `amber-again`; `49,51` click `Amber` fixed `Original` door `(749,447)`; `53` observe `original-return`; `55` `(IL:LOGOUT)`.

**Shutdown and persistence boundary:** Both final runs ended via `(IL:LOGOUT)` and passive `wait` with outer launcher/Xvfb `0/0`, `forced_stop=false`, and `state_may_be_incomplete=false`. Outer wrapper exit codes do not directly observe Maiko's child exit status (`guest_exit.direct_status_observed=false`), and neither private `lisp.virtualmem` was reopened (`guest_save_verified=null`, `guest_persistence_verified=false`). Three earlier test-development runs that failed on scratch-fixture bugs (quoted syntax, Exec region selection, and keeping `CREATEW` over `OPENW`) were force-stopped by cleanup and are not claims about Rooms.

**Published excerpts vs. remaining local captures (TODO):** Two native-scale `268 × 14` door-label strips (`rooms-amber-back-door-original.png` from `0003-amber-moved.png` and `rooms-amber-back-door-blue.png` from `0005-amber-back-from-blue.png`) have passed capture-specific review under [the screenshot publication rights review](../screenshot-publication-rights-review.md#medley-rooms-amber-back-door-retargeting) and are embedded above. All eight full `1222×822` raw captures and sidecars remain unpublished in the ignored session tree, and captures showing `Shared sentinel` placement geometry and room-local sentinel isolation (such as `blue-first` and `original-return`) remain local-only without publication review (Exec scroll contents differ between `original-start` and `original-return` and are not part of the layout claim). Join final termination from `run.json` rather than pre-logout sidecars; pixel digests below cover decoded row-major RGB8 bytes without alpha for the primary run (`deep-rooms-c93a98065c2a` / `000001-562ba019b310`; the repeat run recorded matching stems and action sequences, with some PNG/RGB8 hashes differing in its local sidecars):

| Primary capture (unpublished) | Last action seq. | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | ---: | --- | --- |
| `0001-original-start` | 14 | `41710fd9784d18ec89d3f7545fccc4b15bb564514bcdfc1d564d12b7baee3e91` | `5c1f93e55c25a6b3fea0d14a371ef2e0bb1e9f4d1caf5edd551e1a809a0f9dfe` |
| `0002-amber-first` | 20 | `0b89f7d2f71f113f767bdcc08b4586306c12580a346af8fdb6ad7192eef95063` | `d9023653773c53cf4aeb522fdbbfa08a39c6a06ab4a9971a821b3b06ed7ce8fe` |
| `0003-amber-moved` | 24 | `f6b1e099bae4b8e9de5794c98784833a12517cab16ec2c6d727f9306f2a21636` | `cce53077a039e6e119c8d24f674dfb256f1026a6cbb7c4b5cbbddc56a9a8feac` |
| `0004-blue-first` | 30 | `29667ec962e2e4c4b5af87548846d8bf67135eb9b26ce06cc3bbdd1f501288e3` | `81855a541967999d7f95b7505987dd903aea43d52acd7032d7d52343be41f2e3` |
| `0005-amber-back-from-blue` | 36 | `ee2f0ead0aba4026fa6d2c0053e868f16dcbc79a869a0dacffde8eb2e83c464b` | `11ec7337c7c155273bf66e5ec8579434cc2c56073aa7099cce2d15ce2f96ea35` |
| `0006-blue-again` | 42 | `6e267d03233f9faa2ec9b9fc8a36a8514f0d28d19721a5b51b5a14b224790691` | `79b31c4e0ff3f89290dae2c8ad5dca90ea5905be99ae43dcc5115bb39b179453` |
| `0007-amber-again` | 48 | `184cc3fd08e8f3b0b68cf21974ad913a5d1294fc22a7e339128ccf9db3bb7e5a` | `2d61aeac1b70c83bd08d68dcf1b18188e953b366fb05414264ecfbb74446c3a3` |
| `0008-original-return` | 54 | `51aa3608f6022622e104348bf30e154959ca76845e246dae3b73f5c3261e04cc` | `b799a424084246557951cceb509b87687986eef21228426d88ac0baf79c227c7` |

## Boundaries

This study exercises one three-named-room graph and one independent placement copy and programmatic move. It does not cover general multi-window layouts, placement precedence, room inclusion or inheritance geometry, icon/shrink state, z-ordering, monitor/session persistence, suite save/reload, Overview or unnamed rooms, `Pockets` behavior, missing or deleted room names, interactive `Move to another room` versus `Copy to another room` menu commands, or baggage chords. Native door input here verifies left-button acceptance only—not middle-click edit/copy/move/delete/help actions, modifier chords, cancellation, Help strings, or menu-driven Back Door creation and placement. The stock Exec was shared across all three rooms purely for observation and establishes no claim about general TTY restoration or multiple Exec windows. `Shared sentinel` was moved via native `ROOMS::MOVE-WINDOW`, not interactive pointer dragging. No sysout `--resume` was attempted, and Maiko's own child exit status is not directly measured.

Last verified: 2026-12-13 (UTC).

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[rooms-manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/rooms/rooms-manual.pdf
[rooms-interactive]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/rooms/ROOMS-INTERACTIVE
[rooms-core]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/rooms/ROOMS-CORE
[rooms-buttons]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/rooms/ROOMS-BUTTONS
[rooms-d]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/rooms/ROOMS-D
