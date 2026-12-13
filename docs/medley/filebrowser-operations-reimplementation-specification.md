---
type: Reimplementation Specification
title: Medley Full FileBrowser operations reimplementation specification
description: Defines and tests one stock local DSK FileBrowser workflow, from row selection through Copy, Rename, Recompute, and the packaged See failure.
tags: [medley, filebrowser, reimplementation, conformance, preservation]
timestamp: 2026-12-13T06:15:00Z
---

# Medley Full FileBrowser operations reimplementation specification

## Status and reconstruction claim

Stock FileBrowser is a **directory snapshot with immediate local updates for its own successful commands**, not a filesystem watcher. Its selection is row state, not file state: Copy does not move the selection to its new row, Rename does, and Recompute replaces the table and clears the selection. In the specific packaged Full release below, **See** on the selected plain-text file reports a TEdit font-family error instead of leaving a viewer open. That failure belongs to the compatibility profile; a repaired font installation would be a different profile.

## Compatibility profiles and conformance levels

`FULL-DSK/operations` selects Linux x86-64 release [`medley-261130-635f9f8f_260319-9259716e`][release], `full.sysout`, stock startup and default native FileBrowser strip, one ready browser on an existing, generation-private DSK directory, default info columns, short ASCII regular files, one selected row at command start, unversioned destination not already present, and no deletion marks. A stale selected source that was removed externally is included as a failure case. No patched functions, added fonts or user init files belong to this profile.

- **L1 (semantic):** browser/window ownership, row/selection and command state, and the incorporated native menu dispatch and inventory below.
- **L2 (behavioral):** L1 plus the named fixture, physical gesture, result, visible diagnostic and filesystem cases below. L2 does not certify all source-visible alternatives.

No API, historical callable-source, backing-store format, binary, performance, or pixel-identity compatibility is claimed. Do not generalize to `apps.sysout`, `lisp.sysout`, other releases, DSK version collisions, UNIX/remote devices, customized menus, directory hierarchies, mixed file types, or generic PDF and PostScript viewing.

## Evidence ledger and normative language

**MUST** denotes a required effect for the selected profile; follow `RUN` on the exercised path rather than filling a gap from source or manual. A source-only branch is an implementation lead, not an observed requirement outside the named cases.

| Code | Evidence | Boundary |
| --- | --- | --- |
| `SRC` | Pinned [FileBrowser][fb], [TableBrowser][tb], [TTYIN][tty] and [THINFILES][thin] | Readable implementation; does not prove loaded bodies or exact errors on untested targets. |
| `ART` | Stock `full.sysout`, normal verified launch, and shipped `full.dribble` | The build transcript names compiled FileBrowser, TableBrowser, TEdit and THINFILES; not a runtime trace or proof of in-session module reload. |
| `MENU` | [Native menu specification and resident inventory](window-menu-reimplementation-specification.md#filebrowser-table-attached-command-panel-generated-sort) | Ordered records and selected control-flow witnesses; not execution of every leaf. |
| `RUN` | Stock operations oracle below and its private PNG and TSV outputs | Sequence-specific selection, final state and privately observed pixels; not hidden process schedules or absence of transient windows. |
| `SEE` | [Independent See isolation study](filebrowser-see.md#why-a-screen-view-asks-for-a-print-font) | Command/standalone controls plus font-device diagnosis in this release; does not demonstrate a repaired stock menu. |
| `MAN` | Xerox Medley 1.0 [*Lisp Library Modules*, “FileBrowser”][manual], especially selecting files and the Copy, Rename, See and Recompute descriptions | Historical reference; its successful standalone See workflow is not observed in this Full profile. No paper used as a behavioral oracle. |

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
See -> first matching specialized viewer, else TEdit on stock Full (no viewer controls on fixture error)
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

`SRC`: [menu options][options], [version picker][versions], [copy/rename destinations][copy-name], [multi-row path][copy-many], [refresh mark guard][refresh], [recompute options][recompute-options], [hardcopy prompt][hardcopy], [Abort][dispatch]. This is not a substitute for the editor- and device-owned subtrees reached by out-of-profile operations (e.g. actual hardcopy, Load or Compile). The full modal/modifier execution census remains an explicit test obligation.

## Lifecycle, operation ordering and failures

**Open and select.** Construction attaches the browser UI, canonicalizes the pattern and starts enumeration separately. Table interaction checks ready state and the browser lock; after enumeration, initial regular-file rows in this fixture have no selection. Left selection in the table changes the selected row, not the directory or file bytes. See the companion for precedence of Copy, Control, right-only and attached-window input. (`SRC` [constructor][construct], [selection gate][ready], [table dispatch][tb]; `MENU`, `RUN`)

**Common driver.** A selection forks a named process. The command driver resolves the browser and leaf, locates the leaf's parent for shading, obtains the browser's monitor, clears the prompt as appropriate, and calls the selected action. Abort can arm a window at the foot of the strip. Unwind clears current update/abort state, hides the Abort attachment, and restores the menu shade as needed. See pre-clears its shade before trying to present the viewer so later cleanup need not raise the browser above that viewer. The driver is not a transaction manager for DSK; cleanup is independent of file success. (`SRC` [driver][dispatch], [See dispatch][see])

**Copy and Rename (`SRC` [command][copy-single], [destination][copy-name], [incremental insertion][copy-insert]; `RUN`).** For one selected row, offer a destination derived from the original basename and the remembered directory or current connected directory, without pinning the old version. In the first Copy the offered default is `{DSK}<state>beta.txt` (the connected directory, not the browser's `fbops` directory). `Ctrl+U` clears the field; `Return` on that empty field cancels before the device call, displays `... aborted`, and MUST leave files and selection unchanged. The active prompt showed command shading and `--Abort--`; both were gone after this cancel. A successful device operation returns its actual new guest name; the browser reports it, removes the old row only on Rename, and inserts the new row only if the returned name matches this browser's pattern/host. For an unused new local destination matching the pattern, Copy MUST keep the source file and its selection, deliver equal bytes to the new host file, and insert the new row unselected. Rename MUST move the original bytes to the new host file, remove the old host file and row, and keep the renamed row selected; it MUST NOT touch another copy. In both cases counters reflect the resulting list. The test uses explicit absolute guest pathnames; default acceptance, relative path resolution, typed Copy variants and collisions are not certified. The source updates the remembered directory before calling the device on the accepted explicit destination; failure is not reason to pretend that default never changed.

**Stale-source failure.** If someone removes a host file without refreshing, its existing browser row is still selectable. Trying Copy from that selected stale row to a fresh destination MUST not display a new row or remove the old row, MUST preserve the current selection, and MUST leave the destination absent in the exercised case. The device condition MUST be reported in the browser prompt: `Could not copy {DSK}<state>fbops>alpha.txt;1 because File not found: {DSK}<state>fbops>alpha.txt;1` in this case. An operation returning NIL without a condition is a different source branch (`Could not copy … to …`). No broad guarantee of filesystem rollback follows from catching a condition. The still-ready browser can Recompute. (`SRC` [single-file result handling][copy-single]; `RUN`)

**Recompute.** With no deletion marks, Recompute goes directly to the existing pattern. It rebuilds the table and counters; it does not just add new rows onto the old table and MUST NOT retain the old selection. Both external additions and removals appear on completion, without changing any file bytes. The source clears rows/ready and resets sort/counters before enumerating, builds groups from the generator and marks ready at the end; a generation failure can therefore leave a cleared listing, not the old snapshot. A different run would be needed to certify intermediate timing, error after partial enumeration, active Abort during enumeration, or prompts when delete marks exist. (`SRC` [refresh and guard][refresh]; `RUN`)

**See.** For a regular selected file in Full, use the `READONLY` action. In source it invokes the first matching `FB.SEE.METHODS` handler; otherwise it invokes `TEDIT-SEE`. The alternative fast viewer is selected only when `OPENTEXTSTREAM` is undefined, not as an error fallback. For the ASCII fixture the stock viewer attempts to coerce `DEFAULTFONT` to the PDF device in addition to the working DISPLAY component; the packaged PostScript metrics omission is tied to the conversion failure by the separate isolation study. **See** MUST report `Failed because Illegal font family` with a `DEFAULTFONT` diagnostic, leave no viewer open, and leave bytes, rows and selection unchanged in this profile. A scoped display-only direct call in the separate study opens a native read-only editor but is **not** a successful stock **See** and is not a substitute for this result. (`SRC` [See dispatch][see]; `SEE`, `RUN`)

## Conformance tests and preserved-system comparison

Run the [opt-in oracle](../../tests/test_medley_filebrowser_operations.py) with the verified offline Full archive and the [harness tools on `PATH`](runtime.md). The test starts one named private Xvfb generation and writes only synthetic inputs and traces into its private `/state`; no shipped document is opened. It triggers commands by held pointer gestures and sends prompt text via XTEST. A separate `fbops-state` routine, evaluated in Exec after each action, reads the native table's ordered rows and selected subset and counts open and attached windows. It does not call target command functions or intercept handlers. The host compares the *entire* fixture directory and exact bytes at the command boundaries. Screenshot files and input intents/outcomes remain local. As a stock-reference check, narrow RGB8 hashes gate the initial strip coordinates and distinguish displayed Copy abort, See error and stale-source Copy error from silent no-ops. The variable printed font-object address is not hashed. These fixture checks do not make pixel identity a requirement of a reimplementation. Counter text and viewer absence were also inspected on the private captures; the TSV counts windows/attachments, not counter text, all window identities or transient creation.

```sh
RUN_MEDLEY_FILEBROWSER_OPERATIONS=1 python3 -m unittest discover -v \
  -s tests -p test_medley_filebrowser_operations.py
```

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

## Known unknowns and closure probes

- `TODO-RUNTIME-MODAL`: capture live auxiliary modal trees and prompt-owned keyboard behavior in the disposable browser: cancel New Pattern, enumerate New Info and Set Depth leaves without mutating files, and distinguish numeric picker cancel from accept. Compare raw modifier and unbound-key routing against the inherited TTYIN scope; no exhaustive modal keyboard injection is claimed.
- `TODO-RUNTIME-COPY-ALTERNATIVES`: try both text and binary leaves against harmless CR/LF and binary fixtures plus multi-selection into a unique destination; compare exact bytes, same-name version allocation, destination defaults after cancel/failure, and per-file failure order. No generic atomicity or collision guarantee is implied by the single fresh destination probe.
- `TODO-RUNTIME-ABORT`: in a separate private generation, abort an armed command before acceptance and separately during long enumeration; record table partiality and prompt/lock cleanup. Do not infer later-stage cancel semantics from the empty prompt cancel. Leave destructive commands, services, and actual printer output unexecuted.
- `TODO-RUNTIME-SEE-REPAIR`: keep the stock test unchanged; if a separately identified release includes working metrics, test the native **See** menu under that profile before claiming a positive viewer path. (`SEE`)

## Artifact identities and sources

Last verified: 2026-12-13 UTC. Pinned [release inventory](release-inventory.md): Medley source `635f9f8fa16766529d24b1d09987369b2bdfcc57`; Maiko `9259716e9a797fefcdb59b6418b00f434c48dc40`. The verified x86-64 `full.sysout` is 11,510,272 bytes, SHA-256 `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b`; `MEDLEYDIR-INIT.LCOM` is `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034`; `ldex` is `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc`. Fixtures are the original ASCII bytes in the test, with LF. Release input, captures, action journals, state export and any virtual-memory files stay untracked. Only independently [reviewed existing refresh and See material](browsing-and-inspection.md#filebrowser-make-a-directory-listing-current) is published; this page does not publish new Copy/Rename/cancel/error raw captures (**Screenshot TODO:** separate rights and crop review for distinct new states). See the [specific See diagnostic review](../screenshot-publication-rights-review.md#medley-filebrowser-see-font-error).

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
[copy-single]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L1175-L1240
[copy-many]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L1241-L1334
[copy-insert]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L1371-L1464
[copy-name]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L1466-L1542
[hardcopy]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L1544-L1646
[see]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L1656-L1716
[refresh]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L2041-L2249
[recompute-options]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/FILEBROWSER#L3068-L3150
[tb]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/TABLEBROWSER#L258-L311
[tty]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/TTYIN#L5633-L5687
[thin]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/THINFILES#L151-L158
