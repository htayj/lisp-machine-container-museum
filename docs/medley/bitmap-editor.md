---
type: Application Dossier
title: Editing monochrome bitmaps interactively with Medley's EDITBM
description: Reproducible full.sysout workflow for native IL:EDITBM demonstrating held-pointer strokes, middle-button erase, 1:1 preview parity, in-place OK commit, and Abort error-exit rollback, plus the lisp.sysout MODERNWINDOW contrast.
tags: [medley, interlisp, editbm, graphics, bitmap, preservation]
timestamp: 2026-12-13T08:00:00Z
---

# Editing monochrome bitmaps interactively with Medley's EDITBM

In the pinned Linux x86-64 `full.sysout`, **`IL:EDITBM` (M22) is a transactional pixel editor for an existing one-bit bitmap, not just a single-cell toggle.** Invoked on a seeded `16 × 8` monochrome bitmap, it edits a working copy in a magnified grid alongside a live 1:1 preview: held left-button drags paint pixels across consecutive cells, middle-button presses erase pixels, **OK** closes the editor, writes the modified raster back into the caller's bitmap in place, and returns that same (`EQ`) object, whereas **Abort** closes the editor, leaves the committed bitmap unchanged, and exits via a nonlocal error (`ERROR!`, caught by `IL:NLSETQ` as `NIL` rather than a normal `(NIL)` return).

Two profile and manual contrasts matter immediately for readers and researchers:

- **Menu label divergence from the 1985 manual:** Xerox's October 1985 [*Interlisp-D Reference Manual*][irm-editbm] (§27.1.3) calls the discard command **Stop**, whereas the pinned Medley source and live `full.sysout` popup menu label it **Abort** (and perform an explicit `ERROR!` exit). Do not project modern labels or return semantics back onto the 1985 runtime.
- **Profile boundary (`lisp.sysout` vs. `full.sysout`):** Although `LOADUP-LISP` loads `HLDISPLAY` (which defines `IL:EDITBM`), calling `(il:editbm (il:bitmapcreate 8 8))` in `lisp.sysout` fails during window placement on undefined `IL:MODERNWINDOW`—a helper supplied by `MODERNIZE` in `LOADUP-FULL` (see [application profiles](application-profiles.md#read-the-profile-before-reading-the-desktop)).

This dossier documents the interactive native `EDITBM` user interface on `full.sysout`; it is distinct from the non-interactive [offscreen monochrome bitmap reimplementation specification](bitmap-reimplementation-specification.md) (`tests/test_medley_bitmap.py`) and does not claim behavioral coverage of `library/EDITBITMAP` (`IL:EDIT.BITMAP`), `Paint` (`PAINTW`), or `Snap` (`SNAPW`).

## Transactional edit, commit, reopen, and abort

**Runtime observation (2026-12-13 UTC, pinned `full.sysout`).** The opt-in native oracle in [`tests/test_medley_editbm.py`](../../tests/test_medley_editbm.py) exercises two back-to-back `IL:EDITBM` sessions on the same `16 × 8 × 1` bitmap (`*museum-editbm-input*`), seeded via `IL:BITMAPBIT` at `(1,2)` and `(13,6)` (logical lower-left origin `(0,0)`). Every edit inside the editor is delivered strictly through native pointer input via the [private Xvfb harness](runtime.md)—no application hooks, replaced functions, direct menu-handler calls, or VM instrumentation.

After each invocation exits, the guest writes exact dimensions, depth, return disposition, and all 128 logical bits (`y = 0` first) for both the caller's input bitmap and any returned bitmap. Independently, the host decodes the visible 1:1 actual-size preview crop (`16 × 8` at offset `+709,+259` inside the `1222 × 822` client window, reversing top-down screenshot rows against guest bottom-up coordinates) across four stages and verifies that both post-exit preview crops match the pre-editor desktop background:

| Stage | Complete set of black logical coordinates `(x,y)` (origin lower-left; all other bits `0`) | Verified result |
| --- | --- | --- |
| Seed and initial 1:1 preview | `(1,2) (13,6)` | `16 × 8 × 1` bitmap opens with exact seeded bits |
| Edited preview before **OK** | `(2,3) (3,3) (4,3) (4,4) (13,6)` | Held left drag paints the four-cell L; middle press erases `(1,2)` |
| **OK** commit, return, and reopened preview | `(2,3) (3,3) (4,3) (4,4) (13,6)` | Caller's original updated in place; returned object is `EQ` to input (`outcome=same-object`); reopening displays the committed bits |
| Edited preview before **Abort** | `(2,3) (3,3) (4,3) (4,4) (5,5) (6,5)` | Held left drag adds `(5,5) (6,5)`; middle press erases `(13,6)` |
| **Abort** exit | `(2,3) (3,3) (4,3) (4,4) (13,6)` | Editor closes; committed original unchanged; `IL:NLSETQ` returns `NIL` (`outcome=error-exit`, not normal `(NIL)`) |

Step by step on the canonical `1222 × 822` layout (coordinates are Maiko window-relative, top-down Y, specific to this pinned placement and not universal across desktops):

1. **Place the editor (`OK` pass).** Evaluate `(museum-editbm-run "ok")` in `Exec (XCL)`, which wraps `(il:editbm *museum-editbm-input*)` in `IL:NLSETQ`. Move the rubber-band box to `(705,400)` and hold/release button 1 to place the **Bitmap Editor** window (an instantaneous placement click can be missed by guest polling).
2. **Stroke and erase.** Hold button 1 at cell `(2,3)` (`(750,340)`), drag across `(3,3)` (`(766,340)`), `(4,3)` (`(782,340)`), and `(4,4)` (`(782,324)`), and release—painting an L across four 16-pixel grid cells. Press and release button 2 at `(1,2)` (`(734,356)`) to erase the seeded lower-left pixel. Both the magnified grid and the 1:1 preview update immediately.
3. **Commit with `OK`.** Hold button 2 on the gray field outside both the preview and grid (`(854,260)`) to open the native `EDITBMMENU` popup, move to **OK** (`(913,240)`), and release. The editor window closes, restoring the underlying desktop pixels; guest readback confirms `outcome=same-object` (`EQ` to `*museum-editbm-input*`) and all 128 committed bits.
4. **Reopen, alter, and discard with `Abort`.** Evaluate `(museum-editbm-run "abort")` and place the window at `(705,400)`. The 1:1 preview shows the committed five-pixel pattern. Hold button 1 across `(5,5)` (`(798,308)`) and `(6,5)` (`(814,308)`), then press button 2 at `(13,6)` (`(926,292)`) to erase the upper-right pixel. Hold button 2 on the gray field (`(854,260)`), observe the popup item labeled **Abort** (not **Stop**), move to **Abort** (`(913,253)`), and release. The editor closes and restores the desktop pixels; guest readback confirms `outcome=error-exit` (`result=not-a-bitmap`) and all 128 bits of `*museum-editbm-input*` remain at the **OK**-committed state.

![Bitmap Editor before editing: two shaded grid cells, one near the lower left and one near the upper right.](../assets/medley-screenshots/editbm-seeded.png)
![The same grid after editing: an L of four shaded cells, the lower-left seed gone, the upper-right seed retained.](../assets/medley-screenshots/editbm-stroke-and-erase.png)

*Runtime observation, pinned `full.sysout` (2026-12-13 UTC): native-scale crops of the `Bitmap Editor` window before editing (first, seeded baseline) and after the recorded held left-button L stroke and middle-button erase of `(1,2)` prior to **OK** (second). The magnified grid and top-left 1:1 preview agree, while `(13,6)` remains unchanged. These two stills document pre-**OK** endpoints only—not pointer motion, **OK** commit, `EQ` return-object identity, or **Abort** rollback, which come from the ordered action journal and guest bit readback. Medley interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and respective rights holders; no affiliation or endorsement is implied. Reproduced for scholarship under [documented U.S. fair use](../screenshot-publication-rights-review.md#medley-editbm-seeded-and-stroke-and-erase-grids), with full provenance in the [curated Medley screenshot catalog](../assets/medley-screenshots/index.md#editbm-stroke-and-erase), and excluded from repository-wide software and content licenses.*

## Architecture, source, manual, and UI substrate

- **UI substrate (native Interlisp-D, not CLIM):** [`EDITBM`][editbm] constructs a native window via `CREATEW`, attaches `SCROLLFN`, `RESHAPEFN`, `REPAINTFN`, `BUTTONEVENTFN`, and `CLOSEFN` window properties, adapts the frame via [`MODERNWINDOW`][modernize], opens command popups with native `MENU`, and paints both the magnified grid and 1:1 preview using native `BITBLT`/`BITMAPBIT` operations inside Maiko's single X11 client window. No CLIM application frame, command table, or presentation layer participates.
- **Transactional copy and exit path (`S`):** For an ordinary `BITMAPP` input, [`EDITBM`][editbm] initializes `ORIGBM` to the input and edits a fresh `(BITMAPCOPY ORIGBM)` working copy (`BM`). After calling `SPAWN.MOUSE`, it waits on `(WINDOWPROP BMW 'FINISHEDFLG)`, removes its `CLOSEFN` before calling `CLOSEW`, and then branches on `FINISHEDFLG`: `T` (**OK**) copies `BM` back into `ORIGBM` with `BITBLT` and returns `ORIGBM`, whereas any other non-`NIL` value (`KILL` from **Abort**) terminates with `(ERROR!)`. Note that source treats `CursorBitMap`, `REGIONP`, and `WINDOWP` inputs differently (for instance, `CursorBitMap` is edited in place and restored on error); do not generalize ordinary-bitmap commit/abort isolation to those unexercised branches.
- **Grid strokes and command menu (`S`):** [`EDITBMBUTTONFN`][editbm-btn] dispatches clicks inside `GRIDINTERIOR` to [`\SHADEBITS`][shadebits], which polls pointer movement while a button stays held, chooses the edit color when `LEFT` is down or the opposite color otherwise, calls `BITMAPBIT`, and updates both the preview and grid cell (this explains the observed set/erase strokes without claiming all-speed interpolation). Pressing a non-left button outside both `GRIDINTERIOR` and `DISPLAYREGION` opens [`EDITBMMENU`][editbm-menu], whose **OK** item sets `FINISHEDFLG` to `T` and whose **Abort** item sets `FINISHEDFLG` to `KILL`. The separate [`EDITBMCLOSEFN`][editbm-close] also sets `KILL` when the window is closed from its title menu (source-only here; not exercised live).
- **Load staging (`S`):** [`LOADUP-LISP`][loadup-lisp] loads `HLDISPLAY` (compiled on disk as `sources/HLDISPLAY.LCOM`, SHA-256 `4a03729e6a1a43ef9ae74a224364ae590e6541b1739808f9ad2d8149e0687fbc`; do not equate an on-disk `.LCOM` file with direct extraction from the booted sysout), while [`LOADUP-FULL`][loadup-full] adds `MODERNIZE` and the separate higher-level [`library/EDITBITMAP`][editbitmap] package (`IL:EDIT.BITMAP`).
- **Historical manual comparison (`M`):** Xerox's *Interlisp-D Reference Manual*, Vol. III (October 1985, Xerox 3101274), [§27.1.3, printed pp. 27.4–27.6 (PDF pp. 162–164)][irm-editbm] (verified offline against `irm3.pdf`, `20,023,277` bytes, SHA-256 `852cee876d42190f4bb5d21f17466866ba8d5701f09834b97c2b5b7fbab1b28c`) describes left-button setting, middle-button erasing, magnified grid versus actual-size preview, copy-based editing, committing with **OK**, and discarding with **Stop**. The pinned Medley runtime agrees on the transactional copy and left/middle semantics while using the menu label **Abort** rather than **Stop**; the 1985 manual does not establish return or error-exit semantics, so do not project this build's explicit `ERROR!` exit onto the 1985 runtime without a historical oracle.

## Reproduction and runtime provenance

Run the opt-in native oracle offline from the repository root with the verified cached release archive and the [private Xvfb harness prerequisites](runtime.md#target-profile-and-prerequisites) on `PATH` (omit `MEDLEY_EDITBM_SESSION` to allocate a unique `deep-graphics-<uuid>` name):

```sh
MEDLEY_EDITBM_LIVE=1 python3 -m unittest discover -v -s tests -p test_medley_editbm.py
```

Without `MEDLEY_EDITBM_LIVE=1`, the test skips (`1 skipped`). With opt-in enabled, [`tests/test_medley_editbm.py`](../../tests/test_medley_editbm.py) (SHA-256 `a854ff286a0bd540661732c5c3f35d5950a294c9742ba35aae9c14363b73d1ae`) passed in two consecutive fresh generations (`18.613 s`, then `18.694 s` after tightening termination assertions).

**Canonical witness (`deep-graphics-t16s-regression-b` / `000001-f2867e415ca2`, 2026-12-13 UTC `07:42:33.473–07:42:51.914`, window detected `07:42:34.540`):**

- **Release and source pins:** [Release `medley-261130-635f9f8f_260319-9259716e`][release]; Medley source `635f9f8fa16766529d24b1d09987369b2bdfcc57` (`sources/HLDISPLAY` SHA-256 `9b55a29ca57a1207338b10fbb9534bf7e487ad8032445381d377823984de826e`), Maiko source `9259716e9a797fefcdb59b6418b00f434c48dc40`. Schema 2, `sysout_evidence=verified-launch-plan`.
- **Sandbox and X11 environment:** Linux x86-64 kernel `7.3.0`; private Xvfb `:451` (`1280 × 960 × 24`, MIT-SHM absent, XTEST advertised, TCP listening not requested, cookieless connections rejected); selected top-level `Medley` window XID `2097153`, `(0,0)` on screen 0, `1,222 × 822` pixels. Bubblewrap `0.12.0` unshared user, mount, PID, IPC, network, and UTS namespaces with read-only release mount and X socket and writable generation-private `/state` (launch-plan provenance, not a syscall trace).
- **Ordered action intents (`actions.jsonl`, 39 odd intents with IDs `1–77`, each paired with a `dispatched` even outcome for 78 total rows; ~0.2 s dwell after each mouse dispatch):** `1–7` focus Exec `(156,300)`, move `(970,410)` for boot baseline, return `(156,300)` and load `editbm-fixture.lisp`; `9–17` invoke `(museum-editbm-run "ok")` and place at `(705,400)`; `19–33` left drag `(750,340) → (766,340) → (782,340) → (782,324)`, middle erase `(734,356)`, move out `(970,410)`; `35–41` middle hold `(854,260)`, move to **OK** `(913,240)`, release, move out; `43–53` return to Exec, invoke `(museum-editbm-run "abort")`, place at `(705,400)`; `55–65` left drag `(798,308) → (814,308)`, middle erase `(926,292)`, move out; `67–73` middle hold `(854,260)`, move to **Abort** `(913,253)`, release, move out; `75–77` return to Exec and evaluate `(il:logout)`.

| Artifact / tool / session record | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` | 183,306,570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `full.sysout` (unchanged before/after) | 11,510,272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `MEDLEYDIR-INIT.LCOM` | 2,489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |
| Maiko `ldex` | 1,285,520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| `scripts/medley-computer-use.py` | 47,135 | `b9b04201c9119221b3dba050ac6e46c6277423ba9fa356fd1ca08bd4ed9bf273` |
| `containers/medley/run.py` / `fetch.py` | 13,832 / 4,075 | `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac` / `2ec9f5237d5dea21891c48e1f51ee8e5c1f7d53615457791f7ae2b268d385358` |
| Python `3.14.8` / Xvfb `21.1.24` / Bubblewrap `0.12.0` | 15,776 / 2,469,192 / 97,112 | `5c4a05f602b2e901adf6065899af4659229fb7e1290d6da3c3eb8f07e9a1f4a5` / `492845a50620393ce0dab733c40e09c24a10d188e1df241831253fe6de3de6b5` / `5616498792a5737c97e535d064461fb68c44d03420d6a9c69eb7b7fbcd8ff0bb` |
| ImageMagick `7.1.2-35` / `xdotool` `4.20260303.1` / `xdpyinfo` `1.4.0` | 21,624 / 100,048 / 50,152 | `e9c890e762be480f62bbfd330fd55b20e5927f84c93baf7e72dd8332ccde384d` / `2576da9b9e3ec315ef6e7670cfad9f8d303d974d70a9187282fb0cd78c23a20a` / `608fca5b3118d7f0b7e4e46d09222dfbda6d8b66a8f2fb402fd197d7a7267711` |
| `run.json` / `actions.jsonl` | 13,553 / 21,887 | `2af3ae9ef93e3234987b22bdd1f3c0530a4761d48d89f46f658156e8be64df7c` / `a5c838911ade8a48fade868407ebdb8f2afab12f6734409709ab1d3a0d46b98e` |
| `editbm-fixture.lisp` | 1,204 | `dbc2363edf570160fe3025be95ed76b9468c74c02d677b466910d9ed0fef14fa` |
| `editbm-ok.txt` / `editbm-abort.txt` | 481 / 350 | `629201a3c3e0040fcdc2cc05bc3c09608ea6d019ca00532a0a1d54e6476635b9` / `4cfe623715b2f4c4d621b9c69e6510e5015549a5772c81a1cc169f37cf68bb7a` |
| Private `lisp.virtualmem` (unresumed) | 11,561,984 | `053ac4e2bb551d5427da464f59d3c5410b2d443b2867560c00a69f519fa458a2` |

| Local capture (`1222 × 822`, unpublished) | Journal through sequence | Bytes | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | ---: | ---: | --- | --- |
| `0001-boot.png` | 4 | 4,794 | `ba24d44ce808a61224914b37706573965b888a3c4969e06b31c0a69208475820` | `1ea9d220e3b78cefc7416ec162526c27e8fe076fbb2dff9a84c54984f2da14ed` |
| `0002-ok-before.png` | 18 | 5,713 | `f62697df242493918b59dac838c03f70e437c3c667bfb32bf1e99a6d14963952` | `51ddf0dd8e76b96ab041a662a8a07b7cf9e5d78bfd3b767f17898c3532875905` |
| `0003-ok-edited.png` | 34 | 5,736 | `8635cfafd0efbed7f305ff9c249d0e0413d1a1b59a09bdabd6bf29e039b44d4d` | `cd415c53fef67e6dcd79df851db76d645a5495b85183cd22e6d9fb4fb819e004` |
| `0004-ok-menu.png` | 36 | 6,562 | `b7693f98262aeca1139468f10a414cedec26b14e160c8e1db2dc52aa77ab56e1` | `6ded6e3dfc3ad2655a0cf8b122e3de8da971c4023e91ffd4fbdecc5cab67ba0f` |
| `0005-ok-closed.png` | 42 | 5,430 | `55d07f0f3530512a782514e30afa466684b7f382c334074bd90f951261898a1c` | `d89378daac3ceea2a00a019298b23fb37da5777e17d4e6b2b580537a8869ed9d` |
| `0006-abort-before.png` | 54 | 5,899 | `f21dfaf98e0b0bf1486cb9d35fef60020beb86e50815817007dd2e8851fe34bd` | `78f633ab110bf23335fc0d3c8423118eee631138f32f0f146db8df735b6a3efd` |
| `0007-abort-edited.png` | 66 | 5,901 | `120982e33bfbabfbcfc32661df121fffea4e831d67d3df63e0a4879dcb62af46` | `871e4c373758ed03ff88e042d4f2f553009612ac219dc756c31102f318b82ae4` |
| `0008-abort-menu.png` | 68 | 6,735 | `992a4abe5627a3ca5eb5177cca05d6714e57349559a5c62de2d2db791ef2e905` | `f02a1838794144e7b8436151de0615ba16e82090032026e42c39c1bf872c02ee` |
| `0009-abort-closed.png` | 74 | 5,565 | `05cb28f19dfc63d3bdd63740832ff601fc66dc9674a3b3041663d42331b222d5` | `05b4ad3314474a83613b7ea62fef725c6f978896658f66fd65468a3551f8faf9` |

**Shutdown and secondary runs.** After `(il:logout)`, the canonical generation ended cleanly (`status=stopped`, `termination_reason=launcher_exited`, outer launcher and Xvfb return codes `0/0`, `guest_exit.kind=natural_wrapper_exit`, `direct_status_observed=false`, `forced_stop=false`, `wrapper_kill_escalated=false`, `state_may_be_incomplete=false`, no live tracked processes, base `full.sysout` hash unchanged, `guest_save_verified=null`, `guest_persistence_verified=false`). The private `lisp.virtualmem` was not reopened and does not attest to saved bitmap persistence. Earlier runs (`deep-graphics-t16s-probe` / `000001-6a1478fd5f50` and `deep-graphics-t16s-regression-a` / `000001-4aef53ba436a`) also exited cleanly (`0/0`) and produced byte-identical `editbm-ok.txt` and `editbm-abort.txt` transcripts.

**Published excerpts vs. remaining local captures (TODO):** Two native-scale pre-**OK** crops (`editbm-seeded.png` from `0002-ok-before.png` and `editbm-stroke-and-erase.png` from `0003-ok-edited.png`, each `266 × 162`) have passed capture-specific review and are embedded above; all full `1222 × 822` raw PNGs and JSON sidecars remain unpublished in the ignored session tree. The **Abort** pass UI (`0007-abort-edited.png` and `0008-abort-menu.png` showing the native **Abort** menu label) has not been submitted for publication and remains a local-only TODO pending any future separate review under [screenshot publication rights](../screenshot-publication-rights-review.md).

## Limits and open questions

This dossier is a bounded workflow witness, not a complete input-binding inventory or an interactive reimplementation specification. Untested here:

- Other packaged sysouts (`apps.sysout`) and historical Xerox Interlisp-D or Medley releases.
- Separate M22 tools and commands: `library/EDITBITMAP` (`IL:EDIT.BITMAP`), `Paint` (`PAINTW`), `Snap` (`SNAPW`), and `EDITBMMENU` items beyond **OK** and **Abort** (`Reset`/`Clear` including `VISIBLE` vs. `WHOLE`, `Blacken`, `ClearBits`, `Show Coordinates`, `Grid On/Off`, `GridSize←`, `ShowAsTile`, `Cursor←`, and `Color`).
- Non-ordinary `EDITBM` inputs (`CursorBitMap`, `REGIONP`, `WINDOWP`, symbol/variable names, or zero-dimension bitmaps), title-bar **Close** (`EDITBMCLOSEFN`), scrolling/reshaping/sub-window viewports (`Move` in `EDITBMWINDOWMENU`), fast drag interpolation or cross-boundary strokes, modifier chords, right-button behavior, Help exposure, and sysout `--resume` persistence.

Last verified: 2026-12-13 UTC.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[irm-editbm]: https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/198510_Koto/3101274_Interlisp-D_Vol_3_Input_Output_Oct85.pdf#page=162
[loadup-lisp]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-LISP#L95-L111
[loadup-full]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/loadups/LOADUP-FULL#L82-L94
[editbm]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/HLDISPLAY#L1511-L1681
[editbm-close]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/HLDISPLAY#L1898-L1912
[editbm-btn]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/HLDISPLAY#L1925-L1967
[editbm-menu]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/HLDISPLAY#L2060-L2121
[shadebits]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/HLDISPLAY#L2794-L2847
[modernize]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/MODERNIZE#L106-L125
[editbitmap]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/EDITBITMAP
