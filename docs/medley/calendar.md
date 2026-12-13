---
type: Application Dossier
title: Month layout, in-place navigation, and a 1900 weekday bug in Medley's Calendar
description: A pinned M39 LispUsers full.sysout study of CALENDAR.LCOM verifying native Left-button in-place month navigation (February–March–February 2000) and isolating a February 1900 weekday placement discrepancy between DAYSIN and DAYOF.
tags: [medley, interlisp, lispusers, calendar, menus, preservation]
timestamp: 2026-12-13T08:29:00Z
---

# Month layout, in-place navigation, and a 1900 weekday bug in Medley's Calendar

**In Medley's contributed `CALENDAR.LCOM` (`Calendar  Version 2.1`), left-clicking the bottom adjacent-month cells moved from February 2000 to March 2000 and back to February 2000 inside the exact same native window—displaying 29, 31, and 29 days respectively—while opening February 1900 correctly showed 28 days but placed February 1 under Wednesday instead of Gregorian Thursday.** Pinned source separates day count (`DAYSIN`, which applies the Gregorian century rule) from starting weekday (`DAYOF`, which omits the century correction), explaining the one-column shift directly.

This [M39 LispUsers](software-areas-and-applications.md#m39-lispusers-contributions) dossier covers bounded month-grid layout and Left-button navigation on cold Linux x86-64 `full.sysout` ([release `medley-261130-635f9f8f_260319-9259716e`][release]). It documents one concrete 1900 defect in one packaged build—not a claim that all pre-1901 dates fail, nor a test of reminders, file persistence, Options, or historical Xerox releases.

## Source, manual, and UI substrate

- **Bundled on-disk M39 module:** On cold `full.sysout`, `(FBOUNDP 'IL::CALENDAR)` returned `NIL` before loading `{MEDLEY}/lispusers/CALENDAR.LCOM` (establishing that the selected `IL::CALENDAR` entry point is unbound at boot, not auditing full module absence or other sysouts/M39 tools). Offline `cmp` against [Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57`][medley] confirmed byte-identical `CALENDAR`, `CALENDAR.LCOM`, and `CALENDAR.TEDIT` files in the release archive (artifact identity, not independent recompilation); the opt-in test also rechecks `CALENDAR.LCOM`'s SHA-256 before and after execution.
- **Historical manual versus maintained release:** Michel Denber's bundled [`CALENDAR.TEDIT`][cal-manual] introduces version **2.04** for Koto or Lyric—not the maintained 2023 **Version 2.1** source here. Section I documents loading `CALENDAR.LCOM`, Left-button in-place replacement, and Middle-button separate windows; §II covers reminder storage; the Functions section documents `(CALENDAR m d yr)` and its returned month number; variable entries name `CALDEFAULTHOST&DIR` and `CALMONTHDEFAULTREGION`. Where the guide quotes an `868×700` month window with small adjacent-month calendars, the shipped source defaults to `500×400` and live bottom cells show three-letter abbreviations (`Opt`, `Jan`, `Mar`). Section IV claims validity between 1700 and 2100, which neither guarantees February 1900 layout nor matches [`CALYEARINRANGE`][cal-range]'s strict `1700 < year < 2100` endpoint check (endpoints untested).
- **Pinned implementation and UI substrate (not CLIM):** [Header defaults][cal-head] declare `Calendar  Version 2.1`, default geometry `(32 32 500 400)`, `TABLEBROWSER`, and `FREEMENU`. The month view runs on native Interlisp [`CREATEW`, `MENU`, `ADDMENU`, and `WINDOWPROP`][cal-win]—**not CLIM**—with [top-level dispatch][cal-top], [Left-button same-window `SHOWMONTH` navigation][cal-nav], [rebuild/geometry offset calculation][cal-show], and [heading/moon/label drawing][cal-draw] (lunar glyphs are visual rendering only, not verified against astronomical data). Source also defines `TB.MAKE.BROWSER` [day views][cal-day] and `FREEMENU` [options][cal-opt] (unexercised here).
- **Why February 1900 disagrees with Gregorian Thursday:** [`DAYOF` and `DAYSIN`][cal-math] are separate functions called independently when [`SHOWMONTH` builds the grid][cal-grid]. `DAYSIN` handles February leap years with the full 4 / 100 / 400 century rule (yielding 28 days for 1900 and 29 for 2000), whereas `DAYOF` uses a 365.25-year term and March-based offset reduced modulo 7 without a Gregorian century correction—placing February 1, 1900 one column early on Wednesday.

## Workflow and opt-in replay

Verify offline prerequisites via [the private Xvfb harness](runtime.md) (`python3 scripts/medley-computer-use.py doctor`) with `python3`, `Xvfb`, `bwrap`, `xdotool`, `xdpyinfo`, and ImageMagick 7 on `PATH`. Ordinary test discovery skips the live guest run; opt in from the repository root with:

```sh
RUN_MEDLEY_CALENDAR=1 python3 -m unittest discover -v -s tests \
  -p test_medley_calendar.py
```

The [opt-in test](../../tests/test_medley_calendar.py) (SHA-256 `b5c4db843f3f917b6cf5c5c993f0ff6f9928fe9b885a0ecce3a3161520728204`) boots one fresh `full.sysout` session (`idx-calendar-<hex>`), writes native window/menu observations from the guest (without invoking any callback from the menu records), and asserts exact grid records and native-window RGB8 crop digests in Python:

1. **Verify unbound entry point and load `CALENDAR.LCOM`.** Focus **Exec (XCL)** (`(150,300)`), load the scratch probe, confirm `(FBOUNDP 'IL::CALENDAR)` is `NIL`, and evaluate `(IL:LOAD "{MEDLEY}/lispusers/CALENDAR.LCOM")`.
2. **Apply two documented fixture knobs (not product defaults).** Set `IL::CALDEFAULTHOST&DIR` to private `"{DSK}<state>"` so first launch skips the interactive reminder-directory prompt (no reminder file is created or loaded). Set `IL::CALMONTHDEFAULTREGION` to `'(630 85 500 400)` to place the month to the right of Exec while keeping the shipped `500×400` interior size (stock `(32 32 …)` overlaps the foreground Exec in this boot layout).
3. **Open February 2000 and navigate in place (`Mar` → `Feb`).** Call `(IL::CALENDAR 2 NIL 2000)` (returning `2`). Confirm one open month window (`Calendar  Version 2.1`, seven Sunday-first columns, 38 date/blank cells, four controls `OUCH`/`OPTIONS`/`PREV`/`NEXT`, bottom labels `Opt`/`Jan`/`Mar`, day 1 at column index `2` = Tuesday, 29 days). Send a held Left click (`300 ms`) at `(1083,674)` on `Mar`, then at `(1015,674)` on `Feb`. Each transition keeps the **`EQ` window** and single `CALMONTHLST` entry (`return 2` in subsequent exports records the original constructor return, not a pointer-click return value). The returned February 2000 grid readback is byte-identical to the initial February 2000 readback (`706` B), while the tight `504×417+632+296` RGB8 window crop intentionally differs slightly because `SHOWMONTH` computes insets differently on creation versus reuse.
4. **Close and compare February 1900 against Gregorian.** Close the window via native `IL::CLOSEW` from Exec (verifying `OPENWP` `NIL` and `CALMONTHLST` `NIL`). Open `(IL::CALENDAR 2 NIL 1900)` in a new window. Confirm 28 days starting at index `3` (Wednesday under Sun–Sat), while Python's independent `calendar.weekday(1900, 2, 1)` converted to Sunday-zero equals `4` (Thursday). Exit cleanly via `(IL:LOGOUT)` and passive `wait`.

## What the guest demonstrated

| Phase | Same `EQ` window? | Month / Year | Start index (Sun=0) | Day count | Gregorian start (Sun=0) | Bottom controls |
| --- | --- | --- | ---: | ---: | ---: | --- |
| `feb-2000` | Initial window | `2 / 2000` | `2` (Tue) | 29 | `2` (Tue) — match | `Opt`, `Jan`, `Mar` |
| `march-2000` | Yes (`EQ`, len 1) | `3 / 2000` | `3` (Wed) | 31 | `3` (Wed) — match | `Opt`, `Feb`, `Apr` |
| `feb-2000-return` | Yes (`EQ`, len 1) | `2 / 2000` | `2` (Tue) | 29 | `2` (Tue) — match | `Opt`, `Jan`, `Mar` |
| `feb-1900` | New window after `CLOSEW` | `2 / 1900` | `3` (Wed) | 28 | `4` (Thu) — **1 col early** | `Opt`, `Jan`, `Mar` |

## Runtime provenance

Two independent frozen opt-in runs passed (`19.562 s` and `19.411 s`; ordinary discovery skipped `1`) on `2026-12-13` (UTC) under schema 2 (`sysout_evidence=verified-launch-plan`), reproducing every guest readback and all four `504×417+632+296` native Calendar window RGB8 crop hashes identically across both runs. The artifact table below lists launch/archive identities (matched offline against Git/release); after exit, `run.json` separately verifies base `full.sysout` unchanged and `test_medley_calendar.py` rechecks `CALENDAR.LCOM`'s SHA-256.

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` | 183,306,570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `medley/lispusers/CALENDAR` | 175,790 | `afcb526f1dc60674700e4627e958ba3e5fc971f8102165f9186d11e4a71e5b8b` |
| `medley/lispusers/CALENDAR.LCOM` | 66,091 | `6700826e4ef547ddc14a0abdc0f8a66ff48bd9d7118b9971a55d512cd23357a2` |
| `medley/lispusers/CALENDAR.TEDIT` | 25,892 | `c7cd364ab7d6f2395e59fd4b7cac4f60b24c02e3ffccccf8719ba5687acb3f0d` |
| `medley/loadups/full.sysout` | 11,510,272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `medley/greetfiles/MEDLEYDIR-INIT.LCOM` | 2,489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |
| `maiko/linux.x86_64/ldex` ([Maiko `9259716e`][maiko]) | 1,285,520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |

| Session / generation | UTC window; duration | `run.json` / `actions.jsonl` SHA-256 | Private `lisp.virtualmem` (`11,746,816` B, not reused) |
| --- | --- | --- | --- |
| `idx-calendar-01fdb37afd9e` / `000001-dd547ad5dd01` | `08:22:22.848`–`08:22:41.930`; `19.562 s` | `8cc54a981bfba121dd66f6e87e0c08f44ff20fb5f5563c353f1eca51fcbe16cd` / `ef21554e35d8fae7aab22d662f0aa3dff91e60f4fb3db9181f8f50127d99d17a` | `5e9bda26ba81c60a82e64d3f33e64e6facb0cdcd313f076ebdb4d7edd78f74e9` |
| `idx-calendar-7611fd9bb4b4` / `000001-9382d6cde202` | `08:23:04.681`–`08:23:23.609`; `19.411 s` | `621a3680ce01bfea297bbe4b24ec41e9702e87710d3c09848c83fc9f78014b99` / `a441214303f158151aece7e6c7beee8ddcd5ceb7f87e8143254fb8e8cf3672d6` | `a977920a4662a950306fe9ee24086b984779965f70d26a80086af97103a07af6` |

Sandbox and host toolchain: Linux x86-64 kernel `7.3.0`; Python `3.14.8`; Bubblewrap `0.12.0` (isolated user, mount, PID, IPC, network, and UTS namespaces with read-only release, exact runtime libraries, X socket, and writable private `/state`; pre-exec launch plan, not a kernel trace; `LDEKBDTYPE=X`); private Xvfb `21.1.24` (`1280×960×24`, XTEST advertised, MIT-SHM absent, no TCP, cookieless connections rejected); `xdotool` `4.20260303.1`; `xdpyinfo` `1.4.0`; ImageMagick `7.1.2-34`; harness `scripts/medley-computer-use.py` `b9b04201c9119221b3dba050ac6e46c6277423ba9fa356fd1ca08bd4ed9bf273`, launcher `containers/medley/run.py` `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`, `containers/medley/fetch.py` `2ec9f5237d5dea21891c48e1f51ee8e5c1f7d53615457791f7ae2b268d385358` (tool binary and shared-library hashes are recorded in each `run.json`). Selected X11 window: `Medley` (XID `2097153`, `(0,0)`, screen 0, `1222×822`; requested viewport `1200×800`).

**Ordered journal (`54` records = `27` intent/outcome pairs, all `dispatched`) and guest exports:** Intents `1/3` focus Exec; `5/7` load probe and write `mc-cold.txt`; `9` load `CALENDAR.LCOM`; `11/13` fixture settings; `15` open Feb 2000; `17/19/21` focus/readback; `23/25` Left on `Mar`; `27/29/31` focus/readback; `33/35` Left on `Feb`; `37/39/41` focus/readback; `43` `CLOSEW` and `mc-closed.txt`; `45` open Feb 1900; `47/49/51` focus/readback; `53` `(IL:LOGOUT)`. First-run guest export SHA-256 digests: `mc-probe.lisp` (`1,716` B) `1197a14d2489eaa35d338785574ea3589f001897c9ecce1ece75bf6d23995345`; `mc-cold.txt` `14fcc52d92b64e2e7ac7b3bd783160c3ab02356339395661739624a4bec0d45a`; `mc-closed.txt` `a702039553b2b973326569d8b4636e4d88148fb2cce2824c96bcd20332d9d5da`; `mc-feb-2000.txt` and `mc-feb-2000-return.txt` (`706` B each, identical) `e589984004a3534c4b445220384f388206f3827d473972da5d3e99f6bfbe8968`; `mc-march-2000.txt` (`722` B) `1a7e0a73f5df069ded995022ecfa55836f6abfae7f69574b8b0f6f61654eee9d`; `mc-feb-1900.txt` (`698` B) `3da1ca36b32f02d0e01da49da7018ece84585ef7e0dc65e4a3f94fdd4adc1eb2`.

**Shutdown and earlier calibration runs:** Both frozen runs ended cleanly via `(IL:LOGOUT)` (`termination_reason=launcher_exited`, launcher/Xvfb `0/0`, `forced_stop=false`, `wrapper_kill_escalated=false`, `state_may_be_incomplete=false`, `guest_exit.kind=natural_wrapper_exit`, `direct_status_observed=false`, base `full.sysout` and `CALENDAR.LCOM` unchanged; `guest_save_verified=null`, `guest_persistence_verified=false`). Three earlier development sessions—two intentionally fail-closed calibration runs (`idx-calendar-4b06094bdd6c/000001-a9be365f4701`, `idx-calendar-a845ee24396d/000001-6e3888190e0a`, host-stopped `−15/0`) and one pre-freeze draft pass (`idx-calendar-7fc6208231a4/000001-0ef1cccde121`, `19.220 s`, natural `0/0`)—are not final test-byte evidence.

**Screenshot TODO (local only):** All raw `1222×822` captures, sidecars, and trace files remain local and unpublished pending capture-specific review under [the screenshot publication rights review](../screenshot-publication-rights-review.md). If a minimal crop is later reviewed, the February 1900 weekday header and first row alone show the bug without extra desktop chrome. Join final termination from `run.json`; pixel hashes below cover decoded row-major RGB8 without alpha for the first frozen run (all four `504×417+632+296` crop RGB8 digests matched identically across both frozen runs):

| Local capture (unpublished) | Action prefix | PNG bytes | PNG SHA-256 | RGB8 SHA-256 | `504×417+632+296` crop RGB8 SHA-256 |
| --- | ---: | ---: | --- | --- | --- |
| `0001-feb-2000` | 16 | 8,063 | `e67af9406de3d8654eca082510c7314b6f1b3f01ea3e39064e88872c8d6f44d2` | `a4fd24b2c2ee611d9c48f684694ed6eb19528f94bdd4a1c3dfcd317c607cdce5` | `1f649d1acfdaa4d7bad99099f2f8072e5e30b97ac30b0d7d224c27a116acb423` |
| `0002-march-2000` | 26 | 7,918 | `4925d665503963c9ee623db92ac326665ac43c0b868415dc7ae438c57a6aee28` | `b09bfece3dd796119e6c849aadbfb409dede1ecaf590e3648f03aff6be386a93` | `70d7e206831002f6c02749e763c6b099274efb01700b839e5b4f5058d28e59a9` |
| `0003-feb-2000-return` | 36 | 7,975 | `be5e88f0fc0e8b52a30a88a29cd7bd33a3a8b75cf1ee55025310a205ad5fd908` | `bdbbabd14eba12068deab816e5070d0fa2f9ec99bf6824b93b73bf70875c4d2e` | `42338b35988f5b2d500a31866f3de239b3abfcfd65b27236d12f0570f69a04a7` |
| `0004-feb-1900` | 46 | 7,645 | `cf2b3c7e397139d54bb284a0cc3760c439b1f44e9e3a226c272e34d930163a64` | `580307e841a957939f035a1d7ea806b4fbc160c28491477137f5dacd39a367fa` | `2b6fbac6c130f1eb41ad1542f4b5578b490d716d4b017569384f5cfc0734f3a0` |

## Boundaries

Untested here: startup year menu and `Other`, year windows and day browsers, Middle-button separate-window navigation, right/group selection, keyboard bindings or chords, resize or alternate window geometry, December–January year wrap, `TODAY`/today highlighting, full Gregorian range or `1700`/`2100` endpoints, lunar-icon astronomical accuracy, hardcopy, Options (`FREEMENU`), all reminder features (creation, scheduling, alerts, deletion, file persistence, almanacs, and Lafite mail integration), sysout `--resume`, and historical Koto or Lyric releases.

Last verified: 2026-12-13 (UTC).

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[medley]: https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57
[maiko]: https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40
[cal-manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/CALENDAR.TEDIT
[cal-head]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/CALENDAR#L1-L73
[cal-top]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/CALENDAR#L608-L682
[cal-opt]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/CALENDAR#L930-L961
[cal-range]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/CALENDAR#L1361-L1368
[cal-math]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/CALENDAR#L1484-L1532
[cal-nav]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/CALENDAR#L2391-L2407
[cal-day]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/CALENDAR#L2408-L2459
[cal-show]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/CALENDAR#L2478-L2584
[cal-win]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/CALENDAR#L2585-L2654
[cal-grid]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/CALENDAR#L2612-L2650
[cal-draw]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/CALENDAR#L2656-L2771
