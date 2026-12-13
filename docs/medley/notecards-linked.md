---
type: Artifact Analysis
title: Linked NoteCards and writable cold reopen in Medley
description: A synthetic FileBox, labeled links, and a multi-node Browser checked across independent apps.sysout processes.
tags: [medley, notecards, filebox, persistence, preservation]
timestamp: 2026-12-13T05:52:00Z
---

# Linked NoteCards and writable cold reopen in Medley

**Three fresh `apps.sysout` processes verified that a scratch NoteFile could
be reopened writable, edited, and then reopened read-only with the edited text,
both FileBox entries, and the saved four-node Browser intact.** The read-only
process did not recompute the Browser or change the NoteFile bytes. This extends
the [one-node, read-only cold reopen](notecards-reopen.md); it does not establish
whole-application parity or a complete input-binding inventory. The [apps desktop
specification](apps-desktop-reimplementation-specification.md) covers the separate
activation and input-dispatch contract.

## Profile, source, and interpretation

- **Selected profile:** Linux x86-64 classic X11 `ldex`, `RELEASE=351`,
  `LDEKBDTYPE=X`, [release `medley-261130-635f9f8f_260319-9259716e`][release],
  `apps.sysout` + `APPS-INIT.LCOM`; Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57`,
  Maiko `9259716e9a797fefcdb59b6418b00f434c48dc40`, bundled NoteCards
  `3596e769bc9f8682f865d2bdec99fbd1cb5438b3`. This does not test the 2021
  `full.sysout` described in the [NoteCards README][known-issue].
- **Historical manual, not a modern oracle:** Xerox's [*NoteCards User's Guide*,
  Release 2.0][manual], chapter 11 (“Browser Cards”, p. 112), describes a graph
  built from starting cards and chosen links; Appendix A (p. 195) separates
  checkpointing a NoteFile from ordinary work on open cards. This study controls
  the roots, labels, and placement through Exec rather than replaying all
  interactive setup menus.
- **Pinned source:** [`NCFILEBOXCARD`][filebox] implements `FileBox` as a subtype
  of `Text`, with embedded filing markers and a `Put Cards Here` action. That
  operation delegates to `NC.MakeChildLink` in [`NCLINKS`][links], which chooses
  `FiledCard` for a Text child and `SubBox` for a FileBox child, and checks for
  duplicate children and filing cycles. The synthetic ordinary link is made
  via `NC.MakeGlobalLink`, where “global” is an anchor mode; the fixture stays
  within one NoteFile, not a cross-file link test.
- **Pinned source:** [`NCBROWSERCARD`][browser] traverses selected links from the
  root when computing the graph, then stores Browser-specific fields and delegates
  the graph substance to [`NCGRAPHCARD`][graph]. On reopen it restores saved
  linking metadata, rebuilds node-to-card associations and the Browser hash,
  and invokes the Graph editor. The Browser's own internal contents links are
  not the user-authored edges the graph follows. FileBox and Text use native
  Interlisp windows and TEdit; Browser uses native windows and Grapher, **not
  CLIM**.
- **Compiled-artifact boundary:** Packaged readable `NCCARDS`, `NCDATABASE`,
  `NCLINKS`, `NCFILEBOXCARD`, `NCBROWSERCARD`, `NCGRAPHCARD`, `NCTEXTCARD` and
  their seven `.LCOM` counterparts are byte-identical to the respective pinned
  NoteCards checkout files (`cmp`). This establishes artifact identity, not
  successful independent compilation or exact parity with an older release.

## Portable replay

Run offline prerequisites via [the private Xvfb harness](runtime.md) and use
its `doctor` command. The ordinary test suite does not start Medley; to opt in:

```sh
RUN_MEDLEY_NOTECARDS_LINKED=1 python3 -m unittest discover -v -s tests \
  -p test_medley_notecards_linked.py
```

The [test](../../tests/test_medley_notecards_linked.py) is the exact ordered
input recipe. Each boot makes a new, empty `guest/notefiles` before activation
so `APPS-INIT` does not copy shipped examples. It uses only
`{DSK}<state>notefiles>linked.notefile`, transferring only closed NoteFile bytes
between generations. Do not copy or resume `lisp.virtualmem`. The helper dumps
only synthetic state separately from screenshots. Each boot verifies that its
fixture variables start unbound. A held left click activates **NOTECARDS**;
click **Exec (XCL)** after interactions that transfer focus to a card (typing
an Exec form into a focused FileBox otherwise inserts it into TEdit instead).

1. **Author.** Create an open NoteFile and `NL Box` (`FileBox`), `NL Alpha`
   and `NL Beta` (`Text`). Type `Initial alpha.` into Alpha's native TEdit.
   Through Exec, file Alpha in Box (`NC.FileBoxCollectChildren`), create a
   `MuseumLink` from Alpha to Beta (`NC.MakeGlobalLink`), and create
   `NL Browser` rooted at Box with explicit link types `FiledCard` and
   `MuseumLink`, depth 3. Checkpoint, close, and log out.
2. **Writable cold reopen.** Copy only the closed file, open it via
   `NC.OpenNoteFile` with `DontCreateFlg=T` and `ReadOnlyFlg=NIL`, and open the
   saved Browser editor **before** any recompute to confirm the saved
   three-node/two-edge graph redisplays. Open Alpha with `NC.EditNoteCard`'s
   separate `ReadOnly` argument false, click before its first character, and
   type `Edited `. Create `NL Gamma`, file it in Box
   (`NC.FileBoxCollectChildren`), and recompute Browser from its existing roots
   (`NC.UpdateBrowserCard`): respond **No** to **Want to respecify roots?**.
   Checkpoint and close this writable copy and exit before the final
   verification process starts.
3. **Read-only cold verification.** Copy only the writer's closed output, open
   it with `DontCreateFlg=T` and `ReadOnlyFlg=T`, and open the Browser without
   recomputing. Compare the exact text, NoteFile mode, typed card set, directed
   labeled NoteCards links, embedded FileBox link icons, Browser root, and exact
   graph-node and adjacency sets. Close and log out, then verify the reader did
   not change the file and none of the earlier independent copies changed during
   later sessions.

## What the guest demonstrated

| Witness | Underlying NoteFile | Saved or displayed Browser |
| --- | --- | --- |
| Author after creation | `NL Box` contains one embedded `NL Alpha` link icon. The directed records are `NL Box` → `NL Alpha` (`FiledCard`) and `NL Alpha` → `NL Beta` (`MuseumLink`). Alpha reads `Initial alpha.` | Sole root `NL Box`; 3 nodes and 2 directed graph edges, following those same endpoints. |
| Writer before changes | Writable NoteFile, same typed cards, links, embedded icon and exact text. | The saved 3-node/2-edge graph redisplays with no recompute. |
| Writer after changes | Added `NL Box` → `NL Gamma` (`FiledCard`) and its embedded icon; Alpha reads `Edited Initial alpha.` | **No** on the recompute prompt keeps `NL Box` as the root; the graph now has 4 nodes and 3 edges. |
| Third process | Read-only NoteFile has the new Text card, both filing icons, all three directed records, and the exact edited Alpha body. | Opening the saved Browser displays the same new branch without issuing a recompute. |

The guest probe distinguishes **three things**: persisted NoteCards link
records; the embedded link icons inside FileBox text substance; and the
Browser's graph adjacency. It also checks the separate `BrowserContents` links
that associate the Browser with its displayed cards. A screenshot alone cannot
establish direction or hidden link records; a typed-card inventory alone cannot
establish that the Browser editor opened or drew a branch. The replay checks that
the Browser window is open and associated with the enumerated Browser card,
then checks every root, node and edge with exact row multiplicity. It does not
assert layout pixel parity or traversal order.

**File mode and card-editor mode differ.** In a separate discarded writer trial
(`nl-4d1ee9b5839d-writer` / `000001-d4aeff83d423`, ended via host `stop` with
no bytes passed to any reader) with a writable NoteFile, requesting
`NC.EditNoteCard` with `ReadOnly=T` for Alpha opened the Text editor, but input
produced **Text is read only--aborted** and left the original body intact. The
successful run uses `NIL` for the writer's Browser and Text editor flags. The
probe also releases temporary card activations it creates for its
TEdit-substance reads rather than relying on leaving the Box cached and active
across the filing operation.

## Runtime provenance

All three runs selected `apps` (`sysout_evidence=verified-launch-plan`); artifact
sizes and hashes for the archive, `APPS-INIT.LCOM`, and `ldex` match the
[application-profile pins](application-profiles.md#reproducing-the-observations).
The 13,567,488-byte `apps.sysout` retained SHA-256
`ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7` at every
boot and after every exit. The unmodified computer-use harness in this study
last changed at `e3129fabc6495cbd1c9205125709778ef5dd68df` and measured
`6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a` at launch,
input, and capture. This is newer than the [one-node study's](notecards-reopen.md#runtime-and-capture-provenance)
harness, not a change to the Medley, NoteCards, or Maiko release profile.

Linux x86-64 kernel `7.3.0`, Python `3.14.8`, Bubblewrap `0.12.0`, Xvfb `21.1.24`,
xdotool `4.20260303.1`, xdpyinfo `1.4.0`, ImageMagick `7.1.2-35`. Bubblewrap
isolated user, mount, PID, IPC, network, and UTS namespaces with a read-only
release tree and X socket and a writable generation-private `/state`. Each
private X server was `1280×960×24` with XTEST, without MIT-SHM, with no TCP
listener requested, and rejected a cookie-less connection. The selected X
window was `Medley` (`2097153`, screen 0, origin `(0,0)`, `1222×822`).

Guest `(IL:LOGOUT)` and passive `wait` finished each successful generation with
launcher/Xvfb `0/0`, `forced_stop=false`, `state_may_be_incomplete=false`, and no
kill escalation. Those are wrapper results, not direct Maiko exit status
(`guest_exit.direct_status_observed=false`). The harness left
`guest_save_verified=null` and `guest_persistence_verified=false`; no private
memory file was resumed. The persistence claim is for the separate NoteFile,
verified by the declared guest export and byte comparison.

| Session / generation | Final journal sequence | Closed `linked.notefile` bytes; SHA-256 | Private `lisp.virtualmem` bytes; SHA-256 (not reused) |
| --- | ---: | --- | --- |
| `nl-6254b803623c-author` / `000001-646489b46518` | 52 | 49,446; `eaa332bae800470b0b7d7705679f8e1c3cf2f2f700378a1b8de8391a02df2081` | 14,155,264; `ecebb89478cbe667d2cfad324617f7c6cb280dd92a625a1f029206c2d0ec3bc2` |
| `nl-3b538f03feb6-writer` / `000001-b54c999eebed` | 58 | 62,763; `3744ad37b4fec42643d9d8d4722130a3f40169e35bd03a27ba68e3f1f894cf69` | 14,153,216; `1ba5b06c11ed0f5e33c5f7e24a07a4ba7353f213117117c76dfaf9a357104ed9` |
| `nl-881aebb5e190-reader` / `000001-e66bbb99c089` | 30 | 62,763; `3744ad37b4fec42643d9d8d4722130a3f40169e35bd03a27ba68e3f1f894cf69` | 14,067,712; `8ff18a2020b196640c947beb15ed4094789471092aa0fa45042b61194f24f9f0` |

The discarded per-card read-only control was `nl-4d1ee9b5839d-writer` /
`000001-d4aeff83d423` (final journal sequence `56`, `private_sysout=absent`).
The harness stopped it after the failed assertion (launcher/Xvfb `−15/0`,
`forced_stop=true`, `state_may_be_incomplete=true`, no kill escalation); none
of its file bytes were handed to a reader.

**Screenshot TODO (local only):** No capture-specific review of the minimum
necessary crop, scholarly use, or rights under the
[runtime screenshot publication policy](../screenshot-publication-rights-review.md)
was undertaken. Raw captures, sidecars, NoteFile copies, and machine state
remain in the ignored session tree; no media is published here. Session and
generation join each capture sidecar to final `run.json`; PNG and decoded
row-major RGB8 (no alpha) hashes verify the capture bytes and pixels. Journal
sequence numbers include both XTEST intent and outcome; they are not guest
acceptance evidence on their own.

| Session role / capture | Journal through | PNG SHA-256 | RGB8 SHA-256 |
| --- | ---: | --- | --- |
| author / `0001-created` | 44 | `2a8f25944f58b5daf6763601c60dc1fb1f6c7ea6f5f398538ec6a61dd4c043bd` | `9a67e82172ff10db4d9e8f3aad83ad1193999baac43da3c7a7e9029904f3482f` |
| writer / `0001-writable-reopen` | 22 | `a6f018e630e0a12f064fdeb9a708ef68a0a39049476b4b4353852e50cca2dfa3` | `f8a67f9bcc31de70310a2e7483d8cd4213815142418c3d593a612631dd095ec4` |
| writer / `0002-recompute-prompt` | 46 | `47264e7b4fc8adc5a510b9d85ef20f311487233e52af2105b55b5e7bb7e2e796` | `d19d25808bf9c395f9f49ecf861fb84cf0ebd11aa60fbe3efa20316fa448067c` |
| writer / `0003-edited` | 50 | `3ea0146bec693c87c6c012a708e62cab7a406878c582abbb57189e5d84acd8e2` | `6002ad3d9ee64c8e19556a956d20fa8fef90d99867c2652333a7adff3899fe5c` |
| reader / `0001-readonly-reopen` | 22 | `87028692574bd8b97832b88ff83a2802b7a4ebd43d105c68e23459d073385e45` | `75db9c749d9836786213d46dba7abbc9ab7d60502f53f051c5536d4f2f45b9ce` |
| discarded writer / `0003-edited` | 50 | `02045d3b35d984a484ba6b36ffe1067ed3896e35a973dc01292e5d276da2f989` | `3d4cbb0e68339448e7e230c87521eb672e9335d9005d41b660e9b9480b1edd7d` |

## Boundaries

No recovery from crash/torn checkpoint, duplicate or cyclic filing exercise,
sub-FileBox, cross-file target, parallel links between the same two notes,
alternate Browser format, menu-only Browser setup, or historical/shipped example
NoteFile is covered. Even successful redisplay here does not establish when or
whether the historical Browser reopen failure was fixed. The read-only Text
editor's prompt behavior is out of scope: this oracle inspects Text substance
separately from interactive Text reopen. The test does not prove byte-format
compatibility or a general authoring UI contract.

Last verified: 2026-12-13 (UTC).

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[known-issue]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/README.md#L6-L9
[manual]: https://interlisp.org/documentation/Notecards-User-Guide-v2.0.pdf
[filebox]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCFILEBOXCARD
[links]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCLINKS
[browser]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCBROWSERCARD
[graph]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCGRAPHCARD
