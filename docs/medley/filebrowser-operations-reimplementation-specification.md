---
type: Reimplementation Specification
title: Medley Full FileBrowser operations reimplementation specification
description: Defines stock local DSK FileBrowser operations, tested Copy alternatives and version order, and a scoped native See profile using one private Courier metric.
tags: [medley, filebrowser, reimplementation, conformance, preservation]
timestamp: 2026-12-13T08:10:00Z
---

# Medley Full FileBrowser operations reimplementation specification

## Status and reconstruction claim

Stock FileBrowser is a **directory snapshot with immediate local updates for its own successful commands**, not a filesystem watcher. Its selection is row state, not file state: Copy does not move the selection to its new row, Rename does, and Recompute replaces the table and clears the selection. In the specific packaged Full release below, **See** on the selected plain-text file reports a TEdit font-family error instead of leaving a viewer open. That failure is required for the stock profile. In a separate configuration of the **same release**, one private Courier metrics file and a temporary directory override let the unchanged **See** button open a native read-only TEdit viewer. The stock Copy leaves labeled **TEXT** and **BINARY** preserve both tested byte vectors; the four-row binary batch allocates destination versions in ascending source-version order and continues after a stale middle row. Compatibility is limited to the named semantic and behavioral fixtures; it does not include historical API or binary compatibility.

## Compatibility profiles and conformance levels

`FULL-DSK/operations` selects Linux x86-64 release [`medley-261130-635f9f8f_260319-9259716e`][release], `full.sysout`, stock startup and default native FileBrowser strip, one ready browser on an existing, generation-private DSK directory, default info columns, short ASCII regular files, one selected row at command start, unversioned destination not already present, and no deletion marks. A stale selected source that was removed externally is included as a failure case. No patched functions, added fonts or user init files belong to this profile.

Two separately selectable fixture profiles share the same release, sysout, FileBrowser strip, and local DSK substrate:

- `FULL-DSK/copy-modes` keeps the stock configuration but exercises two explicit Copy leaves, a mixed-byte directory snapshot, four selected rows, and one particular same-name destination version family. Inputs and destinations are generation-private; the source browser's pattern excludes the destination directories.
- `FULL-DSK/see-courier` uses the same untouched boot and a single selected synthetic ASCII row. It temporarily sets only the PostScript device's `FONTDIRECTORIES` property to a private directory with the pinned regular Courier metrics file. It is not a release with shipped metrics and must not be substituted for a stock boot.

**L1 (semantic)** covers browser/window ownership, row/selection and command state, and the incorporated native menu dispatch and inventory. **L2 (behavioral)** adds the named fixtures, gestures, results, visible diagnostics and filesystem effects for the selected profile. It does not certify all source-visible alternatives.

No API, historical callable-source, backing-store format, binary, performance, or pixel-identity compatibility is claimed. Do not generalize to `apps.sysout`, `lisp.sysout`, other releases, untested version collisions, UNIX/remote devices, customized menus, spanning directories, arbitrary file types and encodings, or generic PDF/PostScript viewing.

## Evidence ledger and normative language

**MUST** denotes a required effect for the selected profile; follow `RUN` on the exercised path rather than filling a gap from source or manual. A source-only branch is an implementation lead, not an observed requirement outside the named cases.

| Code | Evidence | Boundary |
| --- | --- | --- |
| `SRC` | Pinned [FileBrowser][fb], [TableBrowser][tb], [TTYIN][tty] and [THINFILES][thin] | Readable implementation; does not prove loaded bodies or exact errors on untested targets. |
| `ART` | Stock `full.sysout`, normal verified launch, and shipped `full.dribble` | The build transcript names compiled FileBrowser, TableBrowser, TEdit and THINFILES; not a runtime trace or proof of in-session module reload. |
| `MENU` | [Native menu specification and resident inventory](window-menu-reimplementation-specification.md#filebrowser-table-attached-command-panel-generated-sort) | Ordered records and selected control-flow witnesses; not execution of every leaf. |
| `RUN` | Stock operations oracle below and its private PNG and TSV outputs | Sequence-specific selection, final state and privately observed pixels; not hidden process schedules or absence of transient windows. |
| `COPY` | [Native Copy-mode oracle](../../tests/test_medley_copy_modes.py) and its private captures/byte comparisons | Which roll-out leaf owns the TTY, named prompt defaults, byte identity, version allocation and witnessed per-file continuation; not a stream trace. |
| `SEE` | [Independent failure isolation](filebrowser-see.md#why-a-screen-view-asks-for-a-print-font) and [paired native See regression](filebrowser-see.md#paired-native-see-test-with-one-private-courier-metrics-file) | Matched stock control and private-Courier treatment, including native window and text export and the rejected insertion after restoration. No proof a newly invoked viewer works after restoration. |
| `MAN` | Xerox Medley 1.0 [*Lisp Library Modules*, “FileBrowser”][manual], especially selecting files and the Copy, Rename, See and Recompute descriptions | Historical reference: filename versus directory prompt for Copy, and the separate read-only TEdit viewer for historical `SEE SCROLLABLE & PRETTY`. The latter's outcome agrees with the configured witness, not the unchanged stock control. No paper used as a behavioral oracle. |

## Architecture, ownership and state

FileBrowser owns a browser window, a TableBrowser model/client area and attached heading, counter/title, prompt and **FB Commands** windows. Its native `CREATEW`/`MENUWINDOW` setup assigns TableBrowser row hit-testing, drawing and selection; attached menu commands resolve the main browser before invoking its command function. Device-layer operations resolve DSK names and change files; [the host-files specification](host-files-reimplementation-specification.md) describes DSK mediation. TEdit is a separate Interlisp application reached through FileBrowser's **See** dispatch. No CLIM application frame, command table or presentation translator participates in these paths. (`SRC` [constructor][construct], [row and Copy dispatch][tb], [See dispatch][see]; `MENU`)

| State | Owner and invariant |
| --- | --- |
| Pattern and listing | Browser stores the canonical pattern and a sorted snapshot of matching file rows; the backing directory can change independently. With the fixture, the pattern is `{DSK}<state>fbops>*.*;*`; guest `name.txt;1` describes a versioned DSK name whose first host file is `name.txt`. (`SRC`, `RUN`) |
| Row identity and selection | Each shown regular-file row has its own file data and selection bit. An existing disk filename need not have a row until enumeration or a matching in-browser mutation; a row can survive disappearance of its file until refresh. Deletion mark and selection are separate; no marks are used here. (`SRC`, `RUN`) |
| Totals and displayed attributes | Counter reflects the displayed set, not a separate authoritative file store. In this tiny fixture, each row contributes one page and none is marked deleted. Copy and Rename may reuse source attributes rather than refetch each one. (`SRC` [insert/update][copy-insert], [enumeration][refresh]; `RUN`) |
| Prompt, destination, busy and Abort | Command prompt is a transient TTY owner. The browser has a destination-directory default, a busy monitor and one current abortable process. None is a file commit record. An Abort affordance does not imply rollback of effects made before it runs. (`SRC` [prompt][prompt], [command driver][dispatch], [destinations][copy-name]) |

## Input and gesture binding trees

This page normatively incorporates [the **complete stock strip and generated Sort tree** for the default FileBrowser](window-menu-reimplementation-specification.md#filebrowser-table-attached-command-panel-generated-sort), [native window dispatch precedence](window-menu-reimplementation-specification.md#architecture-state-and-precedence), [popup lifecycle](window-menu-reimplementation-specification.md#popup-lifecycle-failure-and-recovery), and their [runtime inventory test](window-menu-reimplementation-specification.md#conformance-tests-and-oracle-limits). In particular Copy, Recompute and Sort parents are not just submenu labels. Window commands on the title/attachments and rows are different routes. Do not assign row-selection semantics to strip clicks or invoke a parent when a roll-out leaf was picked. The stock THINFILES entry is part of the tree whether or not it is invoked. (`MENU`, `SRC` [menu][fb-menu], [Thin registration][thin])

| Context | Direct gesture or key | Dispatch, precedence and fallthrough |
| --- | --- | --- |
| Ready table, ordinary pointer | Left; middle; right | Replace selection; add; extend/contract range respectively. A tracked drag can preview selection before release; leaving before release can discard the preview. For tested L2, held/released left on `beta.txt;1` selects only beta; left on a different row replaces it. (`SRC` [row dispatch][tb], `MENU`, `RUN`) |
| Ready table, Control | Ctrl+left or Ctrl+middle; Ctrl+right | Remove from selection; range operation can include deleted-but-selectable rows. Prior companion covers selected subsets; deleted and multi-modifier cases are source-only. (`SRC`, `MENU`) |
| Ready table, substrate Copy | Copy key plus eligible pointer selection | Distinct filename insertion route, **not** the persistent **Copy** file operation. Native Copy dispatch takes precedence as specified in the companion; Shift alone is not Copy. There is no CLIM translator. (`SRC` [name insertion][copyfn], `MENU`) |
| Strip | Ordinary left press/hold/release on a parent or tracked roll-out leaf; right-only | Parent/leaf selects that action; right-only takes native window commands, subject to attachment pass-through. Recompute's **Same Pattern** leaf names the same action as the parent. Open Abort is a separate one-item attachment, not a global keystroke. (`SRC` [menu][fb-menu], [window setup][construct], [command driver][dispatch], `MENU`, `RUN`) |
| Idle table and persistent strip | Ordinary character keys, keyboard prefixes, numeric arguments, repeat, menu accelerators | No FileBrowser-owned command key table, key-prefix family, typed command argument, keyboard repeat count or mnemonic dispatch is installed by the constructor. Typing outside a command prompt does not invoke Copy/See/Recompute; the active TTY and native input routes still own their keys. Repeating a menu gesture starts another command, not a numeric-argument expansion. Menu Help is the substrate's item-description path; there is no separate FileBrowser Help-prefix command. **Exec** `fb` is a typed Exec command, not a browser accelerator. (`SRC` [entry and constructor][construct], [menu][fb-menu], `MENU`, [Exec inventory](exec-input-reimplementation-specification.md)) |
| Active filename or directory prompt | Printable text and TTYIN editing; `Ctrl+U` then `Return`; `Return` with destination text | Prompt-local input goes to native `TTYINPROMPTFORWORD` with CR requested and a default candidate. Source adapter uses the ordinary prompt-for-word mode (single line), which also recognizes `Ctrl+X`; do not assume that Space, Tab or Escape is a FileBrowser accept/cancel key. The closed cancel and accept sequences are listed below; other editing, modifier, Help and unbound keys belong to the inherited TTYIN path. (`SRC` [prompt][prompt], [TTYIN adapter][tty], `RUN`) |

The companion's exhaustive ordered strip/Sort **descriptor** comparison is normative for that surface, including label, action and parent paths; it is not exhaustive injection of all buttons or modal inputs. The following source inventory adds **second-stage** prompt/menu contexts the strip descriptor alone cannot express. Their unwitnessed paths must not be mistaken for live inventory closure:

```text
Copy parent | Copy using TEXT FileType | Copy using BINARY FileType | Rename
  no selected row -> diagnostic; no destination
  one row -> filename prompt -> empty/cancel or pathname
  multiple rows -> directory prompt -> empty/cancel, rejected input, or destination
    spanning subdirectories -> retain relative subdirectory names? -> Yes / No / abort
  nonexisting explicit directory -> device ASK path / Copy or Rename anyway? -> Yes / No / abort
See -> first matching specialized viewer, else TEdit on Full
  stock ASCII control -> caught font error, no retained viewer
  private-Courier ASCII fixture -> placement outline + system prompt -> left accepts
    read-only TEdit document and attached prompt -> body click then x rejects insertion
Recompute parent | Same Pattern
  zero marked rows -> enumerate existing pattern
  some marked rows -> Expunge deleted files / Don't expunge / outside-cancel
Recompute -> New Pattern -> same mark guard -> pattern prompt (existing pattern as candidate)
Recompute -> New Info -> attached Info Options
  Length / ByteSize / Pages / Type / Created / Written / Read / Author -> toggle
Recompute -> Set Depth -> Global default / Infinite / 1 / 2 / Other -> numeric input
Recompute -> Shape to Fit | Fix directory dates -> non-prompt command entries
Delete -> Delete Old Versions -> 1 / 2 / 3 / 4 / Other -> numeric input
Hardcopy -> To a file -> output pathname prompt; printer paths excluded
Abort attachment (when armed) -> --Abort-- -> abort recorded command process once
```

`SRC`: [menu options][options], [version picker][versions], [copy/rename destinations][copy-name], [multi-row path][copy-many], [refresh mark guard][refresh], [recompute options][recompute-options], [hardcopy prompt][hardcopy], [Abort][dispatch]. For the positive See branch, region placement precedes opening the document; its body, title and attached prompt are TEdit/native-window contexts, not FileBrowser key bindings. The [TEdit dispatch](editor-input-reimplementation-specification.md#tedit-dispatch-and-lookup-inventory) and [pointer and menu rules](editor-input-reimplementation-specification.md#pointer-menus-help-and-subordinate-contexts) describe that inherited substrate. The separate read-only viewer's full effective binding census is not closed by the scratch-editor lookup test or by the `x` witness. This tree also does not replace the device-owned subtrees for actual hardcopy, Load, or Compile. (`SRC`, `MENU`, `SEE`)

## Lifecycle, operation ordering and failures

**Open and select.** Construction attaches the browser UI, canonicalizes the pattern and starts enumeration separately. Table interaction checks ready state and the browser lock; after enumeration, initial regular-file rows in this fixture have no selection. Left selection in the table changes the selected row, not the directory or file bytes. See the companion for precedence of Copy, Control, right-only and attached-window input. (`SRC` [constructor][construct], [selection gate][ready], [table dispatch][tb]; `MENU`, `RUN`)

**Common driver.** A selection forks a named process. The command driver resolves the browser and leaf, locates the leaf's parent for shading, obtains the browser's monitor, clears the prompt as appropriate, and calls the selected action. Abort can arm a window at the foot of the strip. Unwind clears current update/abort state, hides the Abort attachment, and restores the menu shade as needed. See pre-clears its shade before trying to present the viewer so later cleanup need not raise the browser above that viewer. The driver is not a transaction manager for DSK; cleanup is independent of file success. (`SRC` [driver][dispatch], [See dispatch][see])

**Copy and Rename (`SRC` [command][copy-single], [destination][copy-name], [incremental insertion][copy-insert]; `RUN`).** For one selected row, offer a destination derived from the original basename and the remembered directory or current connected directory, without pinning the old version. In the first Copy the offered default is `{DSK}<state>beta.txt` (the connected directory, not the browser's `fbops` directory). `Ctrl+U` clears the field; `Return` on that empty field cancels before the device call, displays `... aborted`, and MUST leave files and selection unchanged. The active prompt showed command shading and `--Abort--`; both were gone after this cancel. A successful device operation returns its actual new guest name; the browser reports it, removes the old row only on Rename, and inserts the new row only if the returned name matches this browser's pattern/host. For an unused new local destination matching the pattern, Copy MUST keep the source file and its selection, deliver equal bytes to the new host file, and insert the new row unselected. Rename MUST move the original bytes to the new host file, remove the old host file and row, and keep the renamed row selected; it MUST NOT touch another copy. In both cases counters reflect the resulting list. The stock single-row test uses explicit absolute guest pathnames; it does not certify default acceptance, relative path resolution or collisions. The separate Copy-mode fixture below exercises named alternatives. The source updates the remembered directory before calling the device on the accepted explicit destination; failure is not reason to pretend that default never changed.

**Stale-source failure.** If someone removes a host file without refreshing, its existing browser row is still selectable. Trying Copy from that selected stale row to a fresh destination MUST not display a new row or remove the old row, MUST preserve the current selection, and MUST leave the destination absent in the exercised case. The device condition MUST be reported in the browser prompt: `Could not copy {DSK}<state>fbops>alpha.txt;1 because File not found: {DSK}<state>fbops>alpha.txt;1` in this case. An operation returning NIL without a condition is a different source branch (`Could not copy … to …`). No broad guarantee of filesystem rollback follows from catching a condition. The still-ready browser can Recompute. (`SRC` [single-file result handling][copy-single]; `RUN`)

**Recompute.** With no deletion marks, Recompute goes directly to the existing pattern. It rebuilds the table and counters; it does not just add new rows onto the old table and MUST NOT retain the old selection. Both external additions and removals appear on completion, without changing any file bytes. The source clears rows/ready and resets sort/counters before enumerating, builds groups from the generator and marks ready at the end; a generation failure can therefore leave a cleared listing, not the old snapshot. A different run would be needed to certify intermediate timing, error after partial enumeration, active Abort during enumeration, or prompts when delete marks exist. (`SRC` [refresh and guard][refresh]; `RUN`)

**Explicit Copy leaves (`FULL-DSK/copy-modes`).** Both named leaves MUST open the normal single-file destination prompt for one selected row; the Who-line identifies the separate TEXT or BINARY command as the TTY owner. The leaf can move vertically between successive roll-outs, so a fixed absolute release coordinate is not a binding. Both leaves MUST preserve the exact bytes of (a) the mixed ASCII `LF`/`CR`/`CRLF` vector and (b) the binary vector containing `00 ff 80 0d 0a 0d 0a 7f 00 01`, including matching line-ending bytes and NUL/high bytes. Do not reconstruct TEXT as unconditional newline conversion or binary rejection in this fixture. [FileBrowser's source][copy-types] supplies `TYPE` properties to the common Copy action, but the pinned [`COPYFILE` source][fileio-copy] shows byte copying in the public entry point; a nearby internal helper's character-copy path does not establish that the FileBrowser leaves use it. The runtime evidence is bytes and visible dispatch, not how the live device handles every option or encoding. (`SRC`, `COPY`)

**Multi-selection, versions and partial failure (`FULL-DSK/copy-modes`).** Held left on `zulu.txt;1`, then middle on `middle.dat;1`, `alpha.bin;7` and `alpha.bin;2`, selects four rows without moving or opening files. `Copy 4 files to which directory?` offers the remembered `singles` directory from the prior single-file copies; clearing and submitting empty shows an abort and MUST leave that default, the four rows and selection, and fixture directories unchanged. The following BINARY leaf offers that same default. For the batch, remove only the selected `middle.dat` externally without refreshing and submit an existing absolute DSK directory (trailing `/` in the input). Its bare `alpha.bin` already contains the sentinel. The batch MUST:

1. Copy `alpha.bin;2` before `alpha.bin;7`, despite their displayed order being `;7` before `;2`. Allocate destination `;2` to the older source bytes and `;3` to the newer. Preserve the old destination inode/bytes at `alpha.bin.~1~`; the bare name must alias the same host file as `alpha.bin.~3~`. Source versions are not copied literally as destination versions. See the [host-file device contract](host-files-reimplementation-specification.md#dsk-creation-and-repair-ordering) for the separate DSK naming layer.
2. Report the stale `middle.dat;1` as `File not found` and produce no destination for it, without rolling back the prior successes. Copy `zulu.txt;1` afterward. The settled prompt displays the second `alpha` success, stale `middle` failure, then `zulu` success in that order. Since the destination is outside the browser pattern, no destination rows appear. All four original rows remain selected, including the stale row.
3. Offer `out` the next time the four-row Copy prompt opens, despite that partial failure. After separately attempting the stale row alone with an accepted filename in `reject`, the next single-row prompt MUST offer `reject` with the stale **source** basename `middle.dat`, not the previously submitted `missing.dat`. No file is created there. An accepted directory can become the remembered default even if the eventual file operation fails; empty-input cancellation did not change it in the witnessed trial. (`SRC` [multi-row order][copy-many], [per-file result][copy-single], [destination selection][copy-name]; `COPY`)

**See (both profiles).** For a regular selected file in Full, use the `READONLY` action. In source it invokes the first matching `FB.SEE.METHODS` handler; otherwise it invokes `TEDIT-SEE`. The alternative fast viewer is selected only when `OPENTEXTSTREAM` is undefined, not as an error fallback. For the ASCII fixtures the viewer requests the PDF component of `DEFAULTFONT` in addition to working DISPLAY. In the stock control, **See** MUST report `Failed because Illegal font family` with a `DEFAULTFONT` diagnostic, leave no retained viewer open, and leave the witnessed rows, selection and bytes unchanged. The display-only direct call in the isolation study is not a successful stock menu invocation. (`SRC` [See dispatch][see]; `SEE`, `RUN`)

With the selected `FULL-DSK/see-courier` intervention, the device list remains `(DISPLAY PDF)`; do not replace it with a display-only fallback. In the clean fixture **See** MUST ask for a TEdit region in the system Prompt Window, display its placement outline, and after left acceptance open one native TEdit document `See {DSK}<state>see-input>witness.txt;1` with an attached, untitled prompt. The selected source row and all baseline window identities remain; the viewer exposes both synthetic text lines, normalizing input LF to guest CR. The treatment restores the directory property after opening; this MUST NOT dismiss the already-open viewer. Clicking its body and pressing `x` MUST display `Text is read only--aborted`; the projected document stream and original file bytes remain unchanged. This does not guarantee the result of a new See invocation after restoration. See the [reviewed post-restoration capture and treatment provenance](filebrowser-see.md#paired-native-see-test-with-one-private-courier-metrics-file). (`SRC` [viewer call][tedit-see], [placement][tedit-region]; `SEE`)

## Conformance tests and preserved-system comparison

Run the [opt-in oracle](../../tests/test_medley_filebrowser_operations.py) with the verified offline Full archive and the [harness tools on `PATH`](runtime.md). The test starts one named private Xvfb generation and writes only synthetic inputs and traces into its private `/state`; no shipped document is opened. It triggers commands by held pointer gestures and sends prompt text via XTEST. A separate `fbops-state` routine, evaluated in Exec after each action, reads the native table's ordered rows and selected subset and counts open and attached windows. It does not call target command functions or intercept handlers. The host compares the *entire* fixture directory and exact bytes at the command boundaries. Screenshot files and input intents/outcomes remain local. As a stock-reference check, narrow RGB8 hashes gate the initial strip coordinates and distinguish displayed Copy abort, See error and stale-source Copy error from silent no-ops. The variable printed font-object address is not hashed. These fixture checks do not make pixel identity a requirement of a reimplementation. Counter text and viewer absence were also inspected on the private captures; the TSV counts windows/attachments, not counter text, all window identities or transient creation.

```sh
RUN_MEDLEY_FILEBROWSER_OPERATIONS=1 python3 -m unittest discover -v \
  -s tests -p test_medley_filebrowser_operations.py
RUN_MEDLEY_COPY_MODES=1 python3 -m unittest discover -v \
  -s tests -p test_medley_copy_modes.py
RUN_MEDLEY_SEE_METRICS=1 python3 -m unittest discover -v \
  -s tests -p test_medley_see_metrics.py
```

The new Copy oracle uses ordinary FileBrowser interaction (plus Exec only to open the browser and log out). It guards each roll-out leaf's glyphs and each prompt's TTY owner before sending a pathname. It checks settled rows/selection and named defaults in UI crops and compares exact fixture files, including the sentinel's retained inode and the latest version's bare-name alias. The [independent See oracle](../../tests/test_medley_see_metrics.py) runs both profiles in separate fresh boots, compares the selected row and window identities, and verifies the two treatment lines as both rendered text and guest character codes. Pixel comparisons are evidence guards, not compatibility requirements.

| ID | Action and result required in the protected fixture |
| --- | --- |
| `FB-S` | Open `alpha` and `beta`, both unselected; select `beta`; `alpha` remains unselected. Later select stale `alpha` and confirm it replaces the renamed selection. |
| `FB-CANCEL` | Open Copy with beta selected, clear the offered input, submit empty. No new host file or row, `... aborted` visible, beta still selected and settled attachment count restored; visual check confirms no Abort button remains. |
| `FB-COPY` | Copy beta to `copy.txt`; host now has alpha, beta and copy, and copy has beta's exact bytes. Only beta remains selected. |
| `FB-RENAME` | Rename beta to `renamed.txt`; old beta absent, copy untouched, renamed exact bytes with renamed row selected. |
| `FB-SEE` | Choose See on renamed beta data; no persistent viewer, no selection/listing or byte changes, `Failed because Illegal font family` checked in the prompt bitmap. The separate `DEFAULTFONT` line is visible in the private capture. |
| `FB-STALE` | Externally remove alpha and add gamma only within `/state/fbops`; browser still shows alpha and not gamma. Copy stale alpha to `failed.txt`; no such output, stale row stays selected, prompt indicates failed Copy. |
| `FB-REFRESH` | Invoke Recompute; rows sorted as copy, gamma, renamed; alpha missing, no selections, same bytes before and after refresh and after logout. |
| `FB-MENU` | Run the companion's `T-INVENTORY` and native route cases on stock Full, comparing exact ordered descriptors and generated Sort; separately test the unit of gesture and outcome above. |
| `FB-COPY-LEAVES` | Choose the highlighted TEXT and BINARY leaves on each of the two input vectors. Verify that the corresponding TTY prompt owns the input and that all four resulting files match their exact source bytes. |
| `FB-COPY-BATCH` | Add three rows with middle to one left-selected row, cancel one directory prompt, remove only the middle source externally, then invoke BINARY with the existing `out` directory. Check prior/older/newer destination bytes, newest alias, retained source selection, failure between successes, and default persistence after cancel, partial failure and a later fully failed single copy. |
| `FB-SEE-COURIER` | Matched stock control and treatment with the same synthetic row. Only the treatment prompts for placement and opens the read-only document and attached prompt. Restore the directory property and attempt insertion in the open viewer. Require rejection and unchanged selection and contents. |

### Runtime provenance and capture joins

The opt-in passed in `med-fbops-e63c194e1e93`, generation `000001-bd26a2d18652` (schema 2, 2026-12-13 UTC). Harness SHA-256 `6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a`, launcher `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`, and test `f27d143d9db8aee55605d4bb9d36c0df63c9219b0b16c6d856db15026d8ba078`. Toolchain: Python 3.14.8, Bubblewrap 0.12.0, Xvfb 21.1.24, xdotool 4.20260303.1, xdpyinfo 1.4.0 and ImageMagick 7.1.2-35. Bubblewrap unshared user, mount, PID, IPC, network and host-name context, with a read-only release and generation-private writable `/state`. Xvfb used private cookie authentication and no TCP listener; XTEST was advertised and MIT-SHM was not. The selected `Medley` window (XID `2097153`) was 1,222 × 822 at `(0,0)`.

The test opens `{DSK}/state/fbops/*` in `(440 220 600 370)` Interlisp coordinates. At the X window it holds/releases left on beta `(580,326)`, Copy `(989,301)` → `Ctrl+U` → `Return` (empty), Copy again → `Ctrl+U` → type `{DSK}/state/fbops/copy.txt` → `Return`, Rename `(989,314)` → clear/type `{DSK}/state/fbops/renamed.txt` → `Return`, then See `(994,340)`. The host unlinks `alpha.txt` and independently writes `gamma.txt`, both within the private fixture directory; after readback of the stale table, held left at `(580,312)` selects the stale row. Copy then gets `{DSK}/state/fbops/failed.txt` by the same clear/type/submit sequence. Recompute `(989,418)` and the final Exec readback follow. `fbops-state` samples between these commands via Exec focus `(325,420)`; the test's 0.20 s hold and settle waits are delivery aids, not historical timing requirements.

| Local witness (not published) | Journal through sequence | PNG SHA-256 | Decoded RGB8 SHA-256 |
| --- | ---: | --- | --- |
| `0001-initial.png` | 6 | `8f7682cfaf266c9c5bbb097508e173c9896f6ddb3054e3ef33afc6a5be3aa770` | `9d105ebf9d420e894c272030cce2261d32fc10df73bb1cdcffbe2ccc85721082` |
| `0002-selected.png` | 16 | `8845f358c0b7769d325a5e9b01fd7a1fcdb3e984b880c7a21a8759dd215f2387` | `41071e33baa03ad4e8e16c33b4eb306039b0b447d37f241925bb46cf852b50fd` |
| `0003-copy-prompt.png` | 26 | `33b4566306b3ed9e1949ee06ca8e2c1db9a7adc3d9692233588f2dc9bb38ba13` | `81d9c1ca881f7ca338d1aa4dbdc2234a613635840977bb906fca1647e1d4b167` |
| `0004-copy-cancelled.png` | 30 | `63e2ca9d7ddade2e98049fcb8f3b9815936cc64f0ec9253b2caeb9ccaf84ac63` | `2e9eae18d4cd1b645e49b2142a7c37e3590ea7b15b68f6b4df5ff68210cb25ec` |
| `0005-copied.png` | 46 | `10f84073f0d4b8d3fcdd1f91d37631e34972193f0fdf7b4c9a7757293425ebb4` | `dd4839831a3bbbb1b1599d1b056d1bc3aef468d6a0c7d65bc713efc9fac58df5` |
| `0006-renamed.png` | 62 | `d6420b74f175c2bf0722268d90dd055828bdcd53dce0d9e974f9e2239ed3f8ca` | `8d4d8641911dbe7bfc37fb9b6c7fc1b3e1672c7576a99789f4d0539f2f44214b` |
| `0007-see-error.png` | 72 | `823223407441e57f475b1c2072161c08c9c22836c903972d1c63d044cf57500d` | `251337bfa2c3eedb112020b9952665720e27d817ec12c5725db39bd9875e274c` |
| `0008-copy-failed.png` | 104 | `08bd20b0eff351766a7c22262a11969e27007154da5edca92b6b308e68b6f904` | `48e4868e07f8aa6d45b3b05e2296b646a17f0c2fd40b68f1777b036a38af9878` |
| `0009-recomputed.png` | 114 | `e703df53f6be7f9d564c72cb1d081ec876516b422bed02e98424e002126a0058` | `805e9b882ff74b93f2f3d1dc3630e80b9a59e02e4a30cc2f15f4b58b73314f76` |

Ten TSV readbacks counted nine open windows and four attached browser windows at settled points, and asserted the ordered row names and selection flags. The final journal ended at sequence 122, after `(il:logout)`; SHA-256 `a2428b0627b452ff998777d3e18d7827284ba71e6214d1c408387d67c36f49d9`. Both `copy.txt` and `renamed.txt` match all 21 original beta bytes (SHA-256 `c30b869c8730552c6750071408a47fc310a252910918c362de6a2c68027d704e`), and `gamma.txt` is 13 bytes (SHA-256 `8c8866ca41632e6cb6f66495cf54314e08c2789faeba67d07333695115a6bcbc`). The final directory was rechecked after shutdown.

The launcher exited naturally with status 0; the harness then stopped Xvfb with status 0. `forced_stop=false`, `state_may_be_incomplete=false`, and no kill escalation; no direct Maiko status was observed. The base Full checksum matched after exit. The private `lisp.virtualmem` was present (11,590,656 bytes; `81916e298921624490dbe7b9b5db108730c36e7f6497abe70c9191347f3f400f`); its presence does not prove guest save or usable persistence (`guest_save_verified=null`, `guest_persistence_verified=false`).

### Copy modes and paired See provenance

`COPY`: `bind-fbcopy-2e1d42974124` / `000001-de90ab6843a7`, 2026-12-13 UTC, schema 2 and `verified-launch-plan`. Test SHA-256 `c92a758ebc0d726e80635b8b68ef4d1eb03863f03bf50b683eb155541e24eb16`; harness SHA-256 `b9b04201c9119221b3dba050ac6e46c6277423ba9fa356fd1ca08bd4ed9bf273`. Same verified Full release, launcher, private sandbox and selected X client geometry as above; Python 3.14.8, Bubblewrap 0.12.0, Xvfb 21.1.24, xdotool 4.20260303.1, xdpyinfo 1.4.0, ImageMagick 7.1.2-34. The four single-copy submissions completed through action sequences 26, 42, 62 and 78 (ASCII TEXT/BINARY, then binary TEXT/BINARY). Middle-button additions ended at 94; empty cancel through 102; the host unlinked only `cpm/middle.dat` before the next Copy. The next BINARY selection/prompt completed through 112 and accepted `{DSK}/state/out/` through 118. The subsequent `out` default and failed single-file `reject` default were captured through 122 and 144. Input records distinguish XTEST delivery from semantic acceptance.

| Key local witness (not published) | Journal through sequence | PNG SHA-256 | Decoded RGB8 SHA-256 |
| --- | ---: | --- | --- |
| `0011-bytes-text-leaf.png` | 54 | `88402f3002987b2e221dcde66f6ff0e31fcdf504bc1d0560215a1517eea6c6e0` | `91aeec81d70ee5668fbffa892c77c17cf07c09bc82f6a4d58535c47e69efb3b0` |
| `0015-bytes-binary-leaf.png` | 70 | `262f707271de8c4a25bb604d7d40a0897f4249850cb55d77af2095ee0dfe4f1a` | `97ebf218ca11245927401be66d0a4b32e43d97661e54f3f726da06193b06663a` |
| `0020-multi-cancelled.png` | 102 | `535f3009b99b10c391e1438500ad1865229d8a1d475b7f828f4f741752c8afa2` | `502c67e12e8bf10dc80cd84d14b556e7e3ace40c8807d63f27b317c7a41fa194` |
| `0024-multi-results.png` | 118 | `f61512515a0bd6b5f2ecb6a250adf0bdef6554f6cb717bdc0bfb2fa9a168227a` | `8078e6df9e2a29263e8235cb177d10d3bd0c7f242cb8acc32395ba6be755da7f` |
| `0028-single-after-failure-prompt.png` | 144 | `42de3e44bf5ac2bf18483a142a313b6f60f319787465d517478dc32ba02e02f4` | `411b647d084fd97f2d9b7fffb1cb65b95a95cd6cb32ce344df7d4e37a4405c8a` |

`actions.jsonl` SHA-256 `ca8b565c39cc28fec52a3b87a755f69cd44e9861fbc8072db6ca2a1f56cdfaeb`, through 154 after `(il:logout)`; `run.json` `930ef74cd626b75e53b0ed660b2d02afff19111b1f4a930eeb3fa6ba94840a46`. Outputs retained the input hashes: mixed ASCII (16 bytes) `7bca07eab335ad155d1c288480d7bb001339fada0672bd6cd6ac1cf1dc4b02f5`, binary (10 bytes) `5bd97f56a2ab87041b468c0d2e1241aa786aec821c227258d1a4de0f29ab992d`, newer version (8 bytes) `8e4d257c1ea86ce1de11520ddd8e1ceed92df13a327572a1eaa33876d0c0355a`, and prior destination (18 bytes) `b530ac287b88baf923cb3a3c26636c4dde1f1ac22b8495436db8f20fc7cf0de3`. The launcher exited naturally and Xvfb was stopped, return codes `0/0`; `forced_stop=false`, `wrapper_kill_escalated=false`, `state_may_be_incomplete=false`, no direct Maiko status, unchanged base checksum. The unreused private `lisp.virtualmem` was 11,585,536 bytes SHA-256 `fbd7329bd743b3a4f82f6d19de7209dac61878b159dc893dd4d294fbaa09ee85`; no guest save or usable persistence verified.

`SEE`: [paired session and generation provenance](filebrowser-see.md#runtime-provenance) retains the complete control/treatment action and artifact joins. Treatment used only [`COURIER00-MRR.MEDLEYPOSTSCRIPTFONT`][courier] (6,675 bytes, SHA-256 `0b2c12f07d946383c972b6fe2cc76f52ec3b270b50daccfe285665a1944091d1`). The [reviewed treatment still](../assets/medley-screenshots/index.md#filebrowser-see-readonly-after-restore) documents visible read-only rejection after restoring the property, not restoration itself.

## Known unknowns and closure probes

- `TODO-RUNTIME-MODAL`: capture live auxiliary modal trees and prompt-owned keyboard behavior in the disposable browser: cancel New Pattern, enumerate New Info and Set Depth leaves without mutating files, and distinguish numeric picker cancel from accept. Compare raw modifier and unbound-key routing against the inherited TTYIN scope; no exhaustive modal keyboard injection is claimed.
- `TODO-RUNTIME-COPY-ALTERNATIVES` is closed for the two tested vectors, the same-directory batch, the one unversioned same-name destination family, the named prompt defaults and the stale-source continuation sequence. `TODO-RUNTIME-COPY-OTHER-DESTINATIONS`: separately exercise disposable explicit versions, alternate sort modes, cross-directory selections and the retain-subdirectory prompt; compare prompts, attempted order, version allocations and directory/row effects. Neither the current test nor a stale-source error establishes generic atomicity, recovery from a destination-write failure, or TEXT/BINARY equivalence on other devices or external formats.
- `TODO-RUNTIME-ABORT`: in a separate private generation, abort an armed command before acceptance and separately during long enumeration; record table partiality and prompt/lock cleanup. Do not infer later-stage cancel semantics from the empty prompt cancel. Leave destructive commands, services, and actual printer output unexecuted.
- `TODO-RUNTIME-SEE-REPAIR` is closed only for the explicit private-Courier intervention, not for any shipped release with a different font inventory. `TODO-RUNTIME-SEE-FOLLOWUP`: separately witness a new post-restoration **See**, region cancellation/reuse and the effective read-only viewer binding tree (menu descendants, copy-select, scroll, Help, unbound input and cleanup). Do not infer cache eviction, fresh invocation or those bindings from the open-viewer insertion test. (`SEE`)

## Artifact identities and sources

Last verified: 2026-12-13 UTC. Pinned [release inventory](release-inventory.md): Medley source `635f9f8fa16766529d24b1d09987369b2bdfcc57`; Maiko `9259716e9a797fefcdb59b6418b00f434c48dc40`. The verified x86-64 `full.sysout` is 11,510,272 bytes, SHA-256 `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b`; `MEDLEYDIR-INIT.LCOM` is `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034`; `ldex` is `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc`. Fixtures are synthetic; the stock operations and paired See test use ASCII with LF, while the Copy-mode test also uses mixed line endings and a binary vector. Release input, raw captures, action journals, state export and virtual-memory files stay untracked. See the [reviewed refresh and stock See material](browsing-and-inspection.md#filebrowser-make-a-directory-listing-current), [stock diagnostic review](../screenshot-publication-rights-review.md#medley-filebrowser-see-font-error) and [reviewed positive See witness](filebrowser-see.md#paired-native-see-test-with-one-private-courier-metrics-file). **Screenshot TODO:** Copy leaf, batch and failure captures remain local pending capture-specific rights and crop review.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER.TEDIT
[fb]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER
[fb-menu]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L302-L383
[options]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L385-L415
[versions]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L1059-L1103
[construct]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L443-L659
[ready]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L3347-L3372
[prompt]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L736-L810
[copyfn]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L920-L923
[dispatch]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L932-L1048
[copy-types]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L468-L483
[fileio-copy]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FILEIO#L2279-L2309
[copy-single]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L1175-L1240
[copy-many]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L1241-L1334
[copy-insert]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L1371-L1464
[copy-name]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L1466-L1542
[hardcopy]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L1544-L1646
[see]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L1656-L1716
[tedit-see]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT#L435-L454
[tedit-region]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-WINDOW#L585-L603
[courier]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/fonts/medleypostscriptfonts/COURIER00-MRR.MEDLEYPOSTSCRIPTFONT
[refresh]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L2041-L2249
[recompute-options]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L3068-L3150
[tb]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/TABLEBROWSER#L258-L311
[tty]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/TTYIN#L5633-L5687
[thin]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/THINFILES#L151-L158
