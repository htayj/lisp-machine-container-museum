---
type: Application Dossier
title: From date-format menu to Lisp value in Medley
description: A pinned M39 LispUsers walkthrough loading DATEFORMAT-EDITOR.LCOM, editing a date format through FREEMENU, and reusing the returned DATEFORMAT value in Exec (XCL).
tags: [medley, interlisp, lispusers, freemenu, dateformat]
timestamp: 2026-12-13T06:11:00Z
---

# From date-format menu to Lisp value in Medley

**Medley's `DATEFORMAT-EDITOR` turns a handful of native menu selections into a reusable Lisp value.** Shipped in the pinned Linux x86-64 release as an on-disk [M39 LispUsers](software-areas-and-applications.md#m39-lispusers-contributions) utility rather than a preloaded `full.sysout` application, it opens a native `FREEMENU` panel with a live sample strip. Picking slashes, a long year, a numeric month, and no time updates the fixed sample to `1/01/1988`; choosing **Quit** returns a `DATEFORMAT` list directly to **Exec (XCL)**, where `IL:GDATE` applies it to an unrelated synthetic timestamp to produce `"14/02/2000"`.

This workflow shows an interactive Lisp-machine idiom that desktop utilities rarely expose directly: a graphical editor returning a first-class Lisp configuration object to the caller's expression, rather than writing a hidden preference file or mutating the host clock. It uses synthetic dates only and requires no network access, host services, or external media.

## Loading and running the editor in Exec (XCL)

Start a fresh `full` session through the [private Medley Xvfb harness](runtime.md) (`DATEFORMAT-EDITOR.LCOM` is one of the 204 compiled modules grouped on disk under [M39 LispUsers](software-census-data.md#area-rollup) in the [release archive](release-inventory.md); this run did not audit boot residency across all M39 modules, and the replay oracle specifically confirmed that `CL:FBOUNDP` returned `NIL` for `IL::EDIT-DATEFORMAT` on a cold `full.sysout` boot before loading). Click inside **Exec (XCL)** and enter these two forms one at a time; in this Exec profile, the closing `)` submits each balanced list form without pressing `Return` ([Exec input specification](exec-input-reimplementation-specification.md)):

```lisp
(il:load "{MEDLEY}/lispusers/DATEFORMAT-EDITOR.LCOM")
(setq *museum-date-format* (il::edit-dateformat nil))
```

**Date Format Editor** opens near the current pointer position (`GET-DATEFORMAT-EDITOR` clamps the panel to the pointer's `(LASTMOUSEX, LASTMOUSEY)` coordinates) with `1-Jan-1988 23:56:41` in the white preview strip above its title bar. That timestamp is a fixed constant stored at load time (`$$DATEFORMAT-EDITOR-IDATE`), not the guest or host clock. While the panel is open, the `EDIT-DATEFORMAT` call in **Exec (XCL)** blocks in a cooperative `BLOCK` loop waiting for the menu to return.

Select these four options in order:

1. **DATE → Format → `dd/mon/yyyy`**
2. **DATE → Year → `long`**
3. **DATE → Month → `numeric`**
4. **TIME → Format → `none`**

Each active option inverts to white on black and immediately recomputes the preview strip. Two small behavioral details stand out when watched live:

- **Format choice does not imply numeric month or long year.** Selecting `dd/mon/yyyy` sets only the separator style; **Year → `long`** and **Month → `numeric`** remain independent toggles.
- **Unpadded day digits.** Even though the button reads `dd/mon/yyyy`, the live preview displays `1/01/1988`—the day field is not zero-padded in this configuration.
- **Hold-and-release pointer timing under Xvfb.** Under the harness, rapid `--phase click` dispatches had no effect in the exploratory run, whereas explicit `--phase down`, a hold of roughly 350 ms, and `--phase up` selected each option reliably.

Now click **Quit**. The panel closes and **Exec (XCL)** binds `*MUSEUM-DATE-FORMAT*` to `(IL:DATEFORMAT IL:NO.TIME IL:SLASHES IL:NUMBER.OF.MONTH IL:YEAR.LONG)`. Focus **Exec (XCL)** again and apply that returned value to a different synthetic date:

```lisp
(il:gdate (il:idate "14-Feb-2000 12:34:56") *museum-date-format*)
```

Exec prints `"14/02/2000"`, proving that `GDATE` formatted the new timestamp using the returned structure rather than copying the preview string.

To verify round-trip restoration and cancellation, reopen the editor with the saved format and choose **Abort**:

```lisp
(il::edit-dateformat *museum-date-format*)
```

The panel reopens with the exact same four options highlighted and `1/01/1988` in the preview strip. Choosing **Abort** closes the panel and returns `NIL` without modifying `*MUSEUM-DATE-FORMAT*`. Neither **Quit** nor **Abort** exits Medley. Evaluating `(il:logout nil)` in **Exec (XCL)** ended both disposable runs cleanly through natural wrapper exit; do not treat the resulting private `lisp.virtualmem` as verified resumable state without a separate `--resume` boot check ([runtime evidence](runtime.md)).

**Screenshot publication status:** Raw Xvfb captures of startup, edited preview, **Quit** result, reopened editor, and **Abort** result were inspected locally and remain private in the ignored harness tree. No screenshot is published here pending a capture-specific four-factor review under [the screenshot publication rights review](../screenshot-publication-rights-review.md). While the pinned [Medley MIT license][license] covers the upstream software and bundled documentation, it is not treated as blanket permission for rendered screenshots. Any future minimal crop showing the control-to-preview link should exclude unrelated desktop, logo, and prose, undergo image-specific review, credit Interlisp.org, Johannes A. G. M. Koomen, Xerox, Venue, John Sybalsky, and other historical contributors and respective rights holders, disclaim endorsement, and be excluded from repository-wide licenses.

## UI substrate, historical note, and input surface

**Native Interlisp `FREEMENU`, not CLIM.** The bundled [1989 TEdit note][note], credited to Johannes A. G. M. Koomen, documents the `DATEFORMAT` option list and the **Quit** versus **Abort** return contract. In pinned source, [`DATEFORMAT-EDITOR`][editor] builds its panel with `FREEMENU`, `WINDOWPROP`, `OPENW`, and `CLOSEW` on Interlisp's native window system—it has no CLIM dependency. Where the 1989 note mentions loading a separate `DATEPATCH` file for extended month options, the maintained source's `FILESLOAD` names only `FREEMENU` and the pinned [formatter in `sources/IOCHAR`][formatter] already implements those month options; no `DATEPATCH` load was required here. The pinned source carries a `3-May-2026` `FILECREATED` header (with previous date `19-May-89`), so this run verifies the maintained 2026 release rather than historical Koto or Medley 1.x builds.

**Bounded input surface.** The table below summarizes the application-owned controls declared in [`$$DATEFORMAT-EDITOR-ITEMS`][editor] alongside the inherited [`FREEMENU` mouse dispatcher][freemenu] (for broader desktop and window-menu routing, see [input and windows](input-and-windows.md) and the [window-menu specification](window-menu-reimplementation-specification.md)). This is a bounded dossier and source inventory, not an exhaustive effective binding specification.

| Region | Controls | Behavior (runtime vs. source) |
| --- | --- | --- |
| Top command row | **Quit**, **Abort**, `Default:` **Get**, **Put** | **Runtime:** **Quit** closes the window and returns the `DATEFORMAT` list; **Abort** closes and returns `NIL`. **Source (untested):** **Get** reloads `EDIT-DATEFORMAT-DEFAULT` and refreshes the preview; **Put** stores the current selection into `EDIT-DATEFORMAT-DEFAULT` independently of **Quit**, and **Abort** does not revert that variable. |
| `DATE:` groups | **Format** (`dd-mon-yyyy`, `dd/mon/yyyy`, `none`, `dd mon yyyy`, `mon dd, yyyy??`), **Year** (`long`, `short`), **Month** (`long`, `short`, `numeric`), **Weekday** (`long`, `short`, `none`), **Spaces** (`yes`, `no`) | Radio (`NWAY`) groups: one selection per group, recomputing the preview on change. (`dd/mon/yyyy`, `long`, and `numeric` were exercised live; **Weekday**, **Spaces**, and `DATE: none` were not.) |
| `TIME:` groups | **Format** (`hh:mm:ss`, `hh:mm`, `none`), **Time Zone** (`yes`, `no`) | Same `NWAY` radio behavior. (`TIME: none` was exercised live; `hh:mm` and **Time Zone** were not.) |
| Window frame & background | No editor-specific items | **Source (untested):** closing the window while editing sets `ABORT` via `DATEFORMAT-EDITOR-CLOSEFN`; shrink and reshape are disabled (`DON'T`). In [`FREEMENU`][freemenu], right-clicking an item enters item selection, whereas right-clicking off items falls through to the inherited window menu. |

The editor installs no application-specific keyboard bindings, modifier variants, prefix trees, numeric arguments, repeat commands, presentation translators, or accelerators; keyboard evaluation belongs entirely to **Exec (XCL)**. Its item callbacks ignore the `BUTTONS` argument. `FREEMENU` dispatches on pointer release, suppresses re-entrant clicks while busy, and exposes short help strings on hold for the four top-row momentary buttons. Only the left-button path was exercised live. Middle/right clicks, chords, modifier keys, hold-help prompts, blank-area clicks, title-bar close, **Get**/**Put**, `DATE: none` and **Time Zone** interactions (where source checks `NO.DATE`/`NO.TIME` with `LISTGET` on the accumulated option list—untested live), `lisp.sysout` and `apps.sysout`, and accessibility/keyboard-only paths remain untested.

## Run evidence and opt-in oracle

**Profile and release artifacts.** Public Linux x86-64 release [`medley-261130-635f9f8f_260319-9259716e`][release] (archive 183,306,570 bytes, SHA-256 `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`), Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57`, Maiko [`9259716e9a797fefcdb59b6418b00f434c48dc40`][maiko]. All three `DATEFORMAT-EDITOR*` release files below matched the pinned source checkout byte-for-byte.

| Release path | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley/lispusers/DATEFORMAT-EDITOR` | 14,572 | `139c2e253701c76ee31f2d154d19216a56ea37c22788167e6cc1fdaa55f4eb42` |
| `medley/lispusers/DATEFORMAT-EDITOR.LCOM` | 12,131 | `fb375e51290f3a8bf550ddf6c685c245a785a07a205f3a288ef74f23c6b8606c` |
| `medley/lispusers/DATEFORMAT-EDITOR.TEDIT` | 12,050 | `5c25b18a5d2cac5cb741de385eb78078dbd9176acaceb931f879c7c99fb6ba3d` |
| `medley/loadups/full.sysout` | 11,510,272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `medley/greetfiles/MEDLEYDIR-INIT.LCOM` | 2,489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |
| `maiko/linux.x86_64/ldex` | 1,285,520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |

**Sandbox and host toolchain.** Both runs booted under verified Bubblewrap `0.12.0` launch plans (`sysout_evidence=verified-launch-plan`) with read-only release mount, private writable `/state`, and isolated user, mount, PID, IPC, network, and UTS namespaces (launch-plan evidence, not a separate kernel trace). Private Xvfb `21.1.24` (`1280 × 960 × 24`) advertised XTEST, kept MIT-SHM absent, disabled TCP listening, and rejected cookieless connections. Host tools: Python `3.14.8`, `xdotool` `4.20260303.1`, `xdpyinfo` `1.4.0`, ImageMagick `7.1.2-35`, and harness `scripts/medley-computer-use.py` SHA-256 `6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a`.

**Exploratory visual witness (`date-format-t160-a` / `000001-7c4a946d94e8`, 2026-12-13 UTC).** Selected X11 client `Medley` (XID `2097153`, `(0,0)`, `1222 × 822`). Ordered intents/outcomes (`1–48`): Exec focus and load (`1–6`; an initial `IL:FBOUNDP` check targeted the wrong package and proved nothing about residency); open editor (`7–8`); four ineffective fast clicks (`9–16`); held left selections (`17–32`) at client coordinates `(437,126)`, `(330,159)`, `(420,174)`, and `(453,254)`; **Quit** at `(256,78)`, Exec focus, and `GDATE` (`33–40`); reopen (`41–42`); **Abort** at `(301,78)` (`43–46`); and `(il:logout nil)` (`47–48`). Coordinates are window-relative for this layout, not fixed application defaults. All five raw `1222 × 822` captures remain local and unpublished (pixel digests over row-major RGB8 without alpha):

| Local capture (unpublished) | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | --- | --- |
| `0003-editor-open.png` | `031211d9f7ddc0271d747819bef228ef3cf6b0df7085f18b183bc7d2ee355001` | `c5f75198eef0a0a86e87d7ba9ce196f54f48f0b77e3ee92a05ab265fa3bfd91c` |
| `0005-preview-held.png` | `450fe28e3ef4747acb2eba2fa479e2961cba319725870a6aaf2c67375219f6b1` | `713e7770881e5a231f154b6f784220e992e4b7ccc00ad41e86d75691ec3c3bda` |
| `0006-result.png` | `bcfbc2a787ce23f800932a723a8b0ddd70ecbcc20c6de5c9b6556553f33d944b` | `393e9de3e8ff8905a86d251109d0507ac35e55cb0b34b9ed061fa6f732108b65` |
| `0007-reopen.png` | `211326e3a672884783cd3905a8d807a3cbd6bb412785b1e2b963e865d6fe4262` | `c0c0dbdaf1c87f1408792bf8ab9e8b3e99cbed9c3304d3427f1de841fc8d89c4` |
| `0008-aborted.png` | `87838ad7b2efe7935af97ec3cc10ea2c3bd7b3e4382fe440131c9ce3d372a973` | `fbc76ecb271f0dfa8951b83c33e546ee62633bb9b37f7c96453345d988341f5b` |

Shutdown: `termination_reason=launcher_exited`, launcher/Xvfb return codes `0/0`, `guest_exit.kind=natural_wrapper_exit` (`direct_status_observed=false`), `forced_stop=false`, `state_may_be_incomplete=false`, base `full.sysout` unchanged. Private `lisp.virtualmem` (`11,571,200` bytes, SHA-256 `55539babb6dad8f5745305724c32b3f3a26109a85e778fb5aa021bd730f05887`) was present afterward with `guest_save_verified=null` and `guest_persistence_verified=false` (not resumed).

**Opt-in replay oracle.** Running `MEDLEY_LISPUSERS_LIVE=1 python3 -m unittest discover -v -s tests -p test_medley_lispusers.py` executes [tests/test_medley_lispusers.py](../../tests/test_medley_lispusers.py) (skipped by default offline). Passing replay `med-dateformat-eb2f3375bef9` / `000001-6025c5129790` (15.2 s) matched the `280 × 249` editor-and-preview RGB8 hashes across open, edited preview, and reopen, and wrote the 95-byte guest readback file `guest/date-format-result.out` (SHA-256 `d490c4dac737444a394507b03189a30f81348dc7f5caae9e4ddc176c8ad85b81`) confirming `NIL` from `CL:FBOUNDP` before load, `(IL:DATEFORMAT IL:NO.TIME IL:SLASHES IL:NUMBER.OF.MONTH IL:YEAR.LONG)` from **Quit**, `"14/02/2000"` from `IL:GDATE`, and `NIL` from **Abort**, followed by natural wrapper exit (`0/0`, base sysout unchanged). Replay join digests (SHA-256): `run.json` (`13,537` bytes) `41811bfd123e70f0d96dbc8dc127a3063dde1a231e88c2fbb11b722a2be1b149`; `actions.jsonl` (`12,792` bytes) `5daa6d5b1b6a3c8d0d9c9c18b3d731d146883656385b6f8a77a90c0ed98fabca`. All replay screenshots and state remain local.

**Last verified: 2026-12-13 UTC.**

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[maiko]: https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40
[editor]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/DATEFORMAT-EDITOR#L53-L179
[note]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/DATEFORMAT-EDITOR.TEDIT
[freemenu]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FREEMENU#L2164-L2276
[formatter]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/IOCHAR#L1574-L1641
[license]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/LICENSE
