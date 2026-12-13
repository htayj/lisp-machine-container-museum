---
type: Artifact Analysis
title: Linked NoteCards and writable cold reopen in Medley
description: Multi-process apps.sysout studies verifying nested SubBox/FiledCard filing and native pointer icon traversal after read-only cold reopen, alongside writable cold reopen and Browser recompute on a linked FileBox.
tags: [medley, notecards, filebox, persistence, preservation]
timestamp: 2026-12-13T07:56:00Z
---

# Linked NoteCards and writable cold reopen in Medley

**In a fresh read-only `apps.sysout` process, clicking through three nested FileBox link icons (`SubBox` → `SubBox` → `FiledCard`) opened each child card in sequence—from root FileBox down to the edited Text leaf—while leaving the copied NoteFile byte-for-byte unchanged.** A saved six-node Browser also reopened without recomputing, and unclicked sibling and `MuseumLink` cards stayed closed.

A separate three-process `apps.sysout` check verified writable cold reopening on a linked FileBox: editing a Text card, filing a second card, recomputing a four-node Browser, and verifying the saved file read-only in a third process with unchanged bytes. Both studies extend the [one-node, read-only cold reopen](notecards-reopen.md); neither establishes whole-application parity, a complete input-binding inventory, or whether the historical 2021 Browser-card issue was fixed. The [apps desktop specification](apps-desktop-reimplementation-specification.md) covers the separate activation and input-dispatch contract.

## Profile, source, and interpretation

- **Selected profile:** Linux x86-64 classic X11 `ldex`, `RELEASE=351`, `LDEKBDTYPE=X`, [release `medley-261130-635f9f8f_260319-9259716e`][release], `apps.sysout` + `APPS-INIT.LCOM`; [Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57`][medley], [Maiko `9259716e9a797fefcdb59b6418b00f434c48dc40`][maiko], bundled [NoteCards `3596e769bc9f8682f865d2bdec99fbd1cb5438b3`][notecards]. Neither study tests the 2021 `full.sysout` noted in the [NoteCards README][known-issue].
- **Historical manual (corroboration, not a modern oracle):** Xerox/Venue's [*NoteCards User's Guide*, Release 2.0][manual] (retained local PDF `1,036,402` bytes, SHA-256 `d198f00f9e419cb08583cf681b32dcfbf5948cced0156326e27ad6c87f9a135f`) documents left-click link traversal and the two-click nuance where a first click can simply designate the active card (ch. 5, p. 37), `Put Cards Here` and shift-selection (ch. 9, p. 90), FileBoxes as TEdit cards containing sub-FileBoxes or cards without filing cycles (ch. 10, pp. 92–93), Browser roots and link types (ch. 11, p. 112), and checkpointing versus live open cards (Appendix A, p. 195). Both studies control creation, filing, and Browser parameters via Exec rather than replaying every interactive setup menu.
- **Pinned source and UI substrate (not CLIM):**
  - [`NCFILEBOXCARD`][filebox-lines] registers `FileBox` as a subtype of `Text` (native Interlisp windows and TEdit) with embedded filing markers and maps `Put Cards Here` to `NC.FileBoxCollectChildren` (whose interactive selector is bypassed when children are supplied directly).
  - [`NCLINKS` (`NC.MakeChildLink`)][links-child] selects `SubBox` for a FileBox child and `FiledCard` otherwise after checking for duplicates and cycles, while [`NCPROGINT`][progint-lines] restricts `NCP.CardParents` and `NCP.FileBoxChildren` to those two filing labels. Ordinary synthetic links use `NC.MakeGlobalLink` ("global" is an anchor mode within one NoteFile, not a cross-file test).
  - Native left-button traversal in [`NCLINKS`][links-left] dispatches to a destination-type override when present, otherwise [`NC.TraverseLink`][links-traverse] validates the destination and opens it with its NoteFile's read-only flag. [`NCTEXTCARD`][text-ro] raises the dirty-card prompt on read-only conversion, [`NCINTERFACE`][iface-ro] applies TEdit's `TXTREADONLY`, and [`NCCARDS`][cards-pos] implements saved-region reuse (`NC.BringUpCardAtOldPosFlg`).
  - [`NCBROWSERCARD`][browser] traverses selected links from the root when computing a Browser graph, serializes Browser-specific metadata alongside [`NCGRAPHCARD`][graph] substance, and on reopen rebuilds node-to-card associations and the Browser hash before invoking the Graph editor. Browser's internal `BrowserContents` links are distinct from user-authored edges. Text and FileBox cards run on native Interlisp windows and TEdit, and Browser runs on native windows and Grapher—**not CLIM**.
- **Compiled-artifact identity:** Comparing pinned NoteCards `3596e76` against the extracted release tree with `cmp` verified byte-identical readable source and `.LCOM` pairs for `NCCARDS`, `NCDATABASE`, `NCLINKS`, `NCFILEBOXCARD`, `NCBROWSERCARD`, `NCGRAPHCARD`, `NCTEXTCARD`, and `NCPROGINT`. Key source / `.LCOM` SHA-256 pairs: `NCFILEBOXCARD` `b6a2a2d7e75992cdc6b27bd503a6cabcfda38551cf4d6fe3e3efa851ffe0655a` / `07be11fbf7ff1e394ecb7533ece3f2db5e5d3f3a4df1bdf2efaa7b27f240846f`; `NCLINKS` `28bc19aaaaf9652f7467e45ea65adc97f4f41868c4caf152c179532b266e5ef4` / `ac128040b5a77f98ad25724ab21355248c66a742780320f957a2515238a233d1`; `NCPROGINT` `5df9f0fee719da4f13104cd28884ac9f2860899ffd7a98178de49cdf60a8d6ef` / `f9effff958218bd38d57a4c4f3a3a5d7453bd76e2d5b46b21fbc273c00d0368d`. This proves artifact identity, not independent compilation or execution of every source branch.

## Portable replay

Verify offline prerequisites via [the private Xvfb harness](runtime.md) (`python3 scripts/medley-computer-use.py doctor`) with the harness dependencies on `PATH`. Ordinary test discovery skips both live opt-in suites. Every boot starts fresh from `apps.sysout` (never `--resume`), creates an empty private `guest/notefiles` directory **before** clicking **ACTIVATE FEATURES → `NOTECARDS`** (not the same-named **DOCUMENTATION** button) so `APPS-INIT` does not copy shipped examples, verifies that scratch variables start unbound, transfers only closed `.notefile` bytes across boots, and writes synthetic guest state separately for Python oracle assertions. Click **Exec (XCL)** after interactions that move focus to a card so typed forms do not land in TEdit.

### Nested FileBoxes and native icon traversal (`test_medley_notecards_nested.py`)

Opt into the two-process nested filing and pointer-traversal suite ([`tests/test_medley_notecards_nested.py`](../../tests/test_medley_notecards_nested.py), SHA-256 `b9c3decc7d4e54c3cf63e8156bbc26dead40db6b84e5c397408d9bf33dea1410`; default discovery skips one test):

```sh
RUN_MEDLEY_NOTECARDS_NESTED=1 python3 -m unittest discover -v -s tests \
  -p test_medley_notecards_nested.py
```

1. **Author (`nested.notefile`).** Create three FileBoxes (`DN Root`, `DN Middle`, `DN Inner`), three Text cards (`DN Direct`, `DN Leaf`, `DN Related`), and `DN Browser`. Type `Nested witness.` into `DN Leaf` via XTEST, file via `NC.FileBoxCollectChildren` with explicit child lists, add the non-filing `MuseumLink` via `NC.MakeGlobalLink`, and build `DN Browser` rooted at `DN Root` with labels `SubBox`, `FiledCard`, and `MuseumLink` at depth 4. Export synthetic topology, immediate filing projections (`NCP.CardParents`/`NCP.FileBoxChildren`), four inline icons, leaf body, and the six-node/five-edge Browser graph for Python oracle assertions, then checkpoint, close, and `(IL:LOGOUT)`.
2. **Cold read-only Browser check.** Copy only the closed `57,689`-byte `nested.notefile` into a fresh `apps.sysout` boot, open it with `NC.OpenNoteFile` (`DontCreateFlg=T`, `ReadOnlyFlg=T`), and open **only** `DN Browser` with no recompute. Before opening any FileBox or Text card, export and assert the same directed links, immediate filing projections, and saved six-node/five-edge Browser (including the non-filing `MuseumLink` branch).
3. **Three-hop native pointer traversal.** Set native `IL::|NC.BringUpCardAtOldPosFlg|` to `T`—a stock saved-region display preference for deterministic window placement, not a substitute traversal implementation—and open only `DN Root` via `NC.EditNoteCard`. After confirming `DN Root` alone among the six candidate cards is open (the probe never opens child editors), dispatch two left hold/release gestures per hop: first a blank-area click to focus the source TEdit window, then a left hold/release directly on its inline link icon (`DN Root` → `DN Middle` → `DN Inner` → `DN Leaf`). After each hop, the guest writes and the Python oracle asserts that **exactly one** additional card window opened with `NoteCardObject` `EQ` to the expected card and both `NC.ReadOnlyCardP` and TEdit `TXTREADONLY` true. `DN Direct` and `DN Related` are never clicked and never open. Inspect all four inline icon objects/labels and `DN Leaf`'s exact body from the already-open editors, close without checkpoint, `(IL:LOGOUT)`, and verify both author and reader copies of `nested.notefile` remain byte-identical.

### Linked FileBox, writable cold reopen, and Browser recompute (`test_medley_notecards_linked.py`)

Opt into the separate three-process writable reopen suite ([`tests/test_medley_notecards_linked.py`](../../tests/test_medley_notecards_linked.py)):

```sh
RUN_MEDLEY_NOTECARDS_LINKED=1 python3 -m unittest discover -v -s tests \
  -p test_medley_notecards_linked.py
```

1. **Author (`linked.notefile`).** Create an open NoteFile and `NL Box` (`FileBox`), `NL Alpha`, and `NL Beta` (`Text`). Type `Initial alpha.` into Alpha's native TEdit. Through Exec, file Alpha in Box (`NC.FileBoxCollectChildren`), add `MuseumLink` from Alpha to Beta (`NC.MakeGlobalLink`), and create `NL Browser` rooted at Box following `FiledCard` and `MuseumLink` to depth 3. Checkpoint, close, and log out.
2. **Writable cold reopen.** Copy only the closed file, open it via `NC.OpenNoteFile` (`DontCreateFlg=T`, `ReadOnlyFlg=NIL`), and open the saved Browser **before** any recompute to confirm the saved three-node/two-edge graph redisplays. Open Alpha with `NC.EditNoteCard`'s separate `ReadOnly` argument `NIL`, click before its first character, and type `Edited `. Create `NL Gamma`, file it in Box (`NC.FileBoxCollectChildren`), and recompute Browser (`NC.UpdateBrowserCard`), answering **No** to **Want to respecify roots?**. Checkpoint, close, and log out before starting the final reader.
3. **Read-only cold verification.** Copy only the writer's closed output, open it (`DontCreateFlg=T`, `ReadOnlyFlg=T`), and open Browser without recomputing. Export exact text, NoteFile mode, typed cards, directed labeled links, embedded FileBox link icons, Browser root, and graph nodes/edges for oracle comparison. Close without checkpoint, log out, and verify that neither the reader's copy nor earlier copies changed.

## What the guest demonstrated

### Nested filing and read-only pointer traversal

| From | Link label | To | In immediate filing projection? | Pointer hop checked? |
| --- | --- | --- | --- | --- |
| `DN Root` | `SubBox` | `DN Middle` | Yes | Yes |
| `DN Middle` | `SubBox` | `DN Inner` | Yes | Yes |
| `DN Inner` | `FiledCard` | `DN Leaf` | Yes | Yes |
| `DN Root` | `FiledCard` | `DN Direct` | Yes | No (remained unopened) |
| `DN Leaf` | `MuseumLink` | `DN Related` | No | No (included in Browser; remained unopened) |

Three observed UI nuances matter for readers and implementers:

- **Native `Card has been edited` modal on read-only conversion (not a save claim):** Frozen reader captures show **Card has been edited** (**Save Changes** / **Revert**) opening during read-only conversion of every traversed card (`DN Root`, `DN Middle`, `DN Inner`, and `DN Leaf`), despite zero reader edits or typing. The test clicks twice at `(325,420)`: the first click outside the modal dismisses it (consistent with the source's `NIL`/revert path, though neither clicking **Revert** explicitly nor instrumenting the branch was performed), and the second refocuses **Exec (XCL)**. Every resulting TEdit stream reports `TXTREADONLY` true and `nested.notefile` bytes remain unchanged. Which `NC.CardSomehowDirtyP` condition triggered the prompt was not instrumented; do not infer disk modification from the modal.
- **Two-click TEdit focus-then-icon behavior:** In a development run, clicking `DN Middle`'s inline icon without first focusing `DN Root`'s TEdit window only focused TEdit rather than traversing. Focusing a blank spot in the source card before clicking the icon traversed reliably across all three hops, consistent with the Release 2.0 guide's two-click note (p. 37).
- **Do not infer filing semantics from italic marker captions:** In reader captures, `SubBox` link icons can render beside **NOTE CARDS**, even though the stored link records and embedded icon labels are `SubBox`. Marker ordering and caption layout were not diagnosed.

### Writable cold reopen and Browser recompute

| Witness | Underlying NoteFile | Saved or displayed Browser |
| --- | --- | --- |
| Author after creation | `NL Box` holds one embedded `NL Alpha` link icon; directed records `NL Box` → `NL Alpha` (`FiledCard`) and `NL Alpha` → `NL Beta` (`MuseumLink`); Alpha reads `Initial alpha.` | Sole root `NL Box`; 3 nodes and 2 directed edges. |
| Writer before changes | Writable NoteFile; same typed cards, links, embedded icon, and exact text. | Saved 3-node/2-edge graph redisplays with no recompute. |
| Writer after changes | Added `NL Box` → `NL Gamma` (`FiledCard`) and its embedded icon; Alpha reads `Edited Initial alpha.` | **No** on the recompute prompt keeps `NL Box` as root; graph grows to 4 nodes and 3 edges. |
| Third process | Read-only NoteFile retains `NL Gamma`, both filing icons, all three directed records, and edited Alpha body. | Saved Browser displays the 4-node/3-edge graph without issuing a recompute. |

The probe separates **three layers**—persisted NoteCards link records, embedded link icons inside FileBox TEdit substance, and Browser graph adjacency—while also checking internal `BrowserContents` links. A screenshot alone cannot establish link direction or hidden records, and a card inventory alone cannot establish Browser rendering. The oracle checks Browser window identity and exact row multiplicity, not layout pixel parity or traversal order.

**File mode and card-editor mode differ.** In a separate discarded writer trial (`nl-4d1ee9b5839d-writer` / `000001-d4aeff83d423`, ended via host `stop` with no bytes passed onward) on a writable NoteFile, calling `NC.EditNoteCard` with `ReadOnly=T` on Alpha opened the Text editor, rejected typing with **Text is read only--aborted**, and left the body intact. The passing writer uses `NIL` for its Browser and Text editor flags, and the probe deactivates temporary card activations it creates during substance reads.

## Runtime provenance

### Shared release and sandbox baseline

Both studies ran on Linux x86-64 (kernel `7.3.0`, Python `3.14.8`) against [release `medley-261130-635f9f8f_260319-9259716e`][release] (`sysout_evidence=verified-launch-plan`, `apps` profile, `LDEKBDTYPE=X`). Archive (`183,306,570` B, SHA-256 `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`), `APPS-INIT.LCOM` (`10,240` B, `4fc7d5834b2e9c19923e6bba038ba7442c4f0e7caf330bfe10b9c15dca0f6933`), and Maiko `ldex` (`1,285,520` B, `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc`) match the [application-profile pins](application-profiles.md#reproducing-the-observations); the `13,567,488`-byte read-only `apps.sysout` retained SHA-256 `ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7` before and after every boot. Each generation ran under Bubblewrap `0.12.0` (isolated user, mount, PID, IPC, network, and UTS namespaces, read-only release tree and X socket, writable generation-private `/state`; launch-plan provenance, not a syscall trace) inside a private `1280×960×24` Xvfb `21.1.24` display (XTEST advertised, MIT-SHM absent, no TCP listener, cookie required) targeting the single `Medley` X window (XID `2097153`, screen 0, `(0,0)`, `1222×822`).

All passing generations in both studies exited via `(IL:LOGOUT)` and passive `wait` (`termination_reason=launcher_exited`, outer launcher/Xvfb `0/0`, `forced_stop=false`, `wrapper_kill_escalated=false`, `state_may_be_incomplete=false`, `guest_exit.direct_status_observed=false`). Harness `guest_save_verified=null` and `guest_persistence_verified=false` apply to the unreused private `lisp.virtualmem` files; NoteFile persistence is verified independently via guest exports and closed NoteFile SHA-256 digests.

### Nested traversal provenance (`test_medley_notecards_nested.py`)

Opt-in run passed `1/1` in `81.367 s` (`2026-12-13` UTC, starting worktree `17f11b9c3012d8ea381e8e2975af54e31af3ec3f`; ordinary discovery skipped `1`). Recorded toolchain SHA-256 digests (identical across author and reader `run.json`): Python `3.14.8` `5c4a05f602b2e901adf6065899af4659229fb7e1290d6da3c3eb8f07e9a1f4a5`; harness `scripts/medley-computer-use.py` `b9b04201c9119221b3dba050ac6e46c6277423ba9fa356fd1ca08bd4ed9bf273`; launcher `containers/medley/run.py` `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`; `containers/medley/fetch.py` `2ec9f5237d5dea21891c48e1f51ee8e5c1f7d53615457791f7ae2b268d385358`; Bubblewrap `0.12.0` `5616498792a5737c97e535d064461fb68c44d03420d6a9c69eb7b7fbcd8ff0bb`; Xvfb `21.1.24` `492845a50620393ce0dab733c40e09c24a10d188e1df241831253fe6de3de6b5`; `xdotool` `4.20260303.1` `279f4fad9a9a868577062059a0cf93f63d4216114e0b6799fd98e1a9ef54450c`; `xdpyinfo` `1.4.0` `608fca5b3118d7f0b7e4e46d09222dfbda6d8b66a8f2fb402fd197d7a7267711`; ImageMagick `7.1.2-34` `90ff65b0488b82000cf05dc6aedadfae89b53af095edb91a101a05298919c0f7`.

Closed `nested.notefile` (`57,689` bytes) retained SHA-256 `f9b23de71e37500ed3ba123f79e86400db398444ac119f5570665a2e97005c8e` after author close and before/after the read-only reader.

| Session / generation | UTC window; journal records | `run.json` / `actions.jsonl` SHA-256 | Private `lisp.virtualmem` bytes; SHA-256 (not reused) |
| --- | --- | --- | --- |
| `deep-cards-14fe21d36647-author` / `000001-90b02ccd3f03` | `07:48:07.155`–`07:48:53.425`; 84 (42/42) | `8c3a036d6977933ba0126936c48b23c061ab68fbde1b1e088d76c73276da3120` / `97f47c4d283c90bc21103ff7440e450aed3eb543dead4e8817cceee33e628946` | 14,266,880; `670977f4d501b102e3b65d53748ffffdf6d6030b6327aa867369f29147fd7260` |
| `deep-cards-f778cc8974e5-reader` / `000001-038f93b2dbd7` | `07:48:53.728`–`07:49:27.861`; 98 (49/49) | `c0ccac7bda57be1b65c829ec4285ed5e8ed3ee78737c2028dc2fd120078609ca` / `73d43690683eb221a31166fe2f380f159a179aeb814019c9ec17f7d9347aa75d` | 14,280,192; `b314d0b8fdd5fe73405863e4f7cfe510f0f718376943e43907841e4351bd6949` |

Key guest probe/output SHA-256 digests: `dn-probe.lisp` `bb68e2e31db27c0023c3eed14554876931e1bce92294ebb5cb86de2088ad03e3`; author `dn-created.txt` `4945d168cd3c8b14b1fb1ed8d1a3b2be04c0978b1bbeaec88d13083fce45ac92`; reader `dn-cold-browser.txt` `d412ef796b68a649479dce4f3a75484f33000d713b071cc7ec6c10e0dc526053`, `dn-root-only.txt` `57504fa6d09e9440ce8b042bf7343d3c137d29caaa637c701d79c1be7a294b91`, `dn-root-to-middle.txt` `fb7e457620a3cefa152ba132fe3903c4251822100fd29f967c24cff8691b8a45`, `dn-middle-to-inner.txt` `64174bbc6fbf1937fc9bf147afeba70ddf384c1f9552fce2b4d373801e06e91e`, `dn-inner-to-leaf.txt` `6957ba7ae2eb71294953734c962e51074d37e9fe8ebce033f8903921b66a6454`, and `dn-traversed.txt` `11057b6ebc11789256192dc02f4f2cd4191088e80acbb009af7c35d65f00184b`.

**Ordered reader intent sequences (outcome = next even number; 250 ms hold / 350 ms post-release settle; 400 ms form settle):** `13` open read-only, `15` open Browser, `21` cold topology dump, `23` set `NC.BringUpCardAtOldPosFlg`, `25` open `DN Root`, `27–35` dismiss/refocus/probe; `37/39` focus `(680,380)`, `41/43` click `DN Middle` icon `(812,309)`, `45–53` dismiss/refocus/probe; `55/57` focus `(960,380)`, `59/61` click `DN Inner` icon `(1095,309)`, `63–71` dismiss/refocus/probe; `73/75` focus `(680,655)`, `77/79` click `DN Leaf` icon `(712,621)`, `81–89` dismiss/refocus/probe; `95` final topology/icon/body dump, `97` close+logout. (Author filed at `65/67/69`, added `MuseumLink` at `71`, created Browser at `75`, dumped at `81`, and checkpointed/closed/logged out at `83`.) Five earlier exploratory development trials (`2162809978e9`, `7944ba04e40f`→`175c58d8b403`, `c7f975a5df53`→`23ab84a83001`, `5cc10145cd5a`→`98ac109bd024`, `8e9975c50226`→`57cec6dc1cdb`) uncovered fixture issues (256-character `type` limit, modal focus capture, two-click TEdit focus, and inner leaf coordinate); the first author and those four readers were host-stopped by cleanup (`−15/0`, forced/possibly incomplete), while the four precursor authors exited naturally (`0/0`), and none of those trials is acceptance evidence.

| Nested study role / capture (unpublished) | Journal records | PNG bytes | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | ---: | ---: | --- | --- |
| author / `0001-created` | 76 | 12,571 | `226961fddf4a0a7c1f115594b562cadc690d6a7700f1ce2efbe2f3fd92e438c9` | `fbb59ef75c45c2288ab78e0aff6ca1436d6441ef144f79a0beeb376994fbf47c` |
| reader / `0001-cold-browser` | 16 | 11,909 | `8217a3830e3310f9eb10bf4c67614db04fb258951197497b722d00461df0247b` | `b56f0b7ba5ab15b5393a079d90c335653ef7c3dd9405350df4b5a906fc258831` |
| reader / `0002-root-only` | 26 | 12,639 | `4e861e3367b7a0a7c7a3f963589bfc94902598933fae969b0e6dfc4790ac04f5` | `2789e1df1b56aaec5d9329748471bd719f7b8cdbb65faab01dd8e014ef484109` |
| reader / `0003-root-to-middle` | 44 | 12,023 | `f903325bba05283ebcc58fa36a59e16a15ed12f5cd619fc898f326ffc8b408c7` | `c0f48c4bfaad1bc029435de5cc0972df6f151c99d5e6ea0e919ca1728e5e76f0` |
| reader / `0004-middle-to-inner` | 62 | 12,184 | `5e2e60467a3d3f1c4f4e50ef32feb9a5218faad66fd55e8169f4a5cfaf5f2a5c` | `c927fde770ba99bae342adae962538b8c9c1738f98047f8d6356ec50869ff9c8` |
| reader / `0005-inner-to-leaf` | 80 | 11,949 | `7c89935f5dcb9aa61cf2052cd7fd445463025e4dc3f4647ba5ba75d709e977f9` | `8119a15bf6e24e225e2f6f30c73b8d580d0ce5022657b1c3da15a6c3cabaf720` |
| reader / `0006-traversed` | 90 | 11,656 | `612c305606180ac65618c08a7785b66b75e6235736103c6ca0711cdec72402c7` | `08469b4138303ae60382309de6a1d3ac294b3d6afb723b1fe8bc46f63562d600` |

### Writable reopen provenance (`test_medley_notecards_linked.py`)

Harness `scripts/medley-computer-use.py` (last changed at `e3129fabc6495cbd1c9205125709778ef5dd68df`, SHA-256 `6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a` across launch, input, and capture—newer than the [one-node study's](notecards-reopen.md#runtime-and-capture-provenance) harness, not a Medley/NoteCards/Maiko release change); `xdotool` `4.20260303.1`, `xdpyinfo` `1.4.0`, ImageMagick `7.1.2-35`.

| Session / generation | Final journal seq. | Closed `linked.notefile` bytes; SHA-256 | Private `lisp.virtualmem` bytes; SHA-256 (not reused) |
| --- | ---: | --- | --- |
| `nl-6254b803623c-author` / `000001-646489b46518` | 52 | 49,446; `eaa332bae800470b0b7d7705679f8e1c3cf2f2f700378a1b8de8391a02df2081` | 14,155,264; `ecebb89478cbe667d2cfad324617f7c6cb280dd92a625a1f029206c2d0ec3bc2` |
| `nl-3b538f03feb6-writer` / `000001-b54c999eebed` | 58 | 62,763; `3744ad37b4fec42643d9d8d4722130a3f40169e35bd03a27ba68e3f1f894cf69` | 14,153,216; `1ba5b06c11ed0f5e33c5f7e24a07a4ba7353f213117117c76dfaf9a357104ed9` |
| `nl-881aebb5e190-reader` / `000001-e66bbb99c089` | 30 | 62,763; `3744ad37b4fec42643d9d8d4722130a3f40169e35bd03a27ba68e3f1f894cf69` | 14,067,712; `8ff18a2020b196640c947beb15ed4094789471092aa0fa45042b61194f24f9f0` |

Discarded per-card read-only control: `nl-4d1ee9b5839d-writer` / `000001-d4aeff83d423` (final journal sequence `56`, `private_sysout=absent`, host-stopped after failed assertion: launcher/Xvfb `−15/0`, `forced_stop=true`, `state_may_be_incomplete=true`, no kill escalation; no bytes passed to any reader).

| Writable study role / capture (unpublished) | Journal through | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | ---: | --- | --- |
| author / `0001-created` | 44 | `2a8f25944f58b5daf6763601c60dc1fb1f6c7ea6f5f398538ec6a61dd4c043bd` | `9a67e82172ff10db4d9e8f3aad83ad1193999baac43da3c7a7e9029904f3482f` |
| writer / `0001-writable-reopen` | 22 | `a6f018e630e0a12f064fdeb9a708ef68a0a39049476b4b4353852e50cca2dfa3` | `f8a67f9bcc31de70310a2e7483d8cd4213815142418c3d593a612631dd095ec4` |
| writer / `0002-recompute-prompt` | 46 | `47264e7b4fc8adc5a510b9d85ef20f311487233e52af2105b55b5e7bb7e2e796` | `d19d25808bf9c395f9f49ecf861fb84cf0ebd11aa60fbe3efa20316fa448067c` |
| writer / `0003-edited` | 50 | `3ea0146bec693c87c6c012a708e62cab7a406878c582abbb57189e5d84acd8e2` | `6002ad3d9ee64c8e19556a956d20fa8fef90d99867c2652333a7adff3899fe5c` |
| reader / `0001-readonly-reopen` | 22 | `87028692574bd8b97832b88ff83a2802b7a4ebd43d105c68e23459d073385e45` | `75db9c749d9836786213d46dba7abbc9ab7d60502f53f051c5536d4f2f45b9ce` |
| discarded writer / `0003-edited` | 50 | `02045d3b35d984a484ba6b36ffe1067ed3896e35a973dc01292e5d276da2f989` | `3d4cbb0e68339448e7e230c87521eb672e9335d9005d41b660e9b9480b1edd7d` |

**Screenshot TODO (local only):** No capture from either study has undergone capture-specific review of minimum crop, scholarly use, or rights under the [runtime screenshot publication policy](../screenshot-publication-rights-review.md). All raw `1222×822` captures, sidecars, NoteFile copies, and machine state remain in the ignored local session trees; no media is published here. Join final termination from each generation's `run.json` rather than pre-logout sidecars; pixel digests cover decoded row-major RGB8 bytes without alpha, and journal counts include both XTEST intent and outcome records (dispatch alone is not guest acceptance). If curated crops are reviewed later for the nested study, `reader / 0006-traversed` (minimal chain crop) or `reader / 0001-cold-browser` (no-recompute Browser display) are the clearest candidates.

## Boundaries

Together, these two studies verify nested `SubBox`/`FiledCard` filing projections plus three-hop forward native left-click inline-icon traversal after read-only cold reopen (`test_medley_notecards_nested.py`), alongside linked FileBox/Browser writable cold reopen with recompute (`test_medley_notecards_linked.py`). Neither covers writable nested reopen, nested refiling or deletion, duplicate/cyclic/multiple-parent filing, inverse pointer traversal, clicking a non-filing `MuseumLink`, cross-file or parallel links, alternate Browser filters/formats/depths, menu-only Browser setup, interactive `Put Cards Here` shift-selection, FileBox marker ordering or sort preferences, the **Save Changes** branch or root cause of the `Card has been edited` modal, attempted mutation inside the nested study's read-only editors, crash/torn-checkpoint recovery, historical or shipped example NoteFiles, byte-format compatibility, or a general authoring UI contract. Successful Browser redisplay here still does not establish when or whether the historical 2021 README Browser-card failure was fixed, and fresh NoteFile reopening is not virtual-memory sysout restoration.

Last verified: 2026-12-13 (UTC).

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[medley]: https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57
[maiko]: https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40
[notecards]: https://github.com/Interlisp/notecards/tree/3596e769bc9f8682f865d2bdec99fbd1cb5438b3
[known-issue]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/README.md#L6-L9
[manual]: https://interlisp.org/documentation/Notecards-User-Guide-v2.0.pdf
[filebox-lines]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCFILEBOXCARD#L120-L215
[links-child]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCLINKS#L1718-L1734
[links-traverse]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCLINKS#L1902-L1940
[links-left]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCLINKS#L3628-L3642
[progint-lines]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCPROGINT#L1445-L1470
[text-ro]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCTEXTCARD#L256-L282
[iface-ro]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCINTERFACE#L1862-L1884
[cards-pos]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCCARDS#L2642-L2705
[browser]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCBROWSERCARD
[graph]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCGRAPHCARD
