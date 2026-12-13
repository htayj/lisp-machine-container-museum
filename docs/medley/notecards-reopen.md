---
type: Artifact Analysis
title: Reopening a saved Medley NoteFile in a fresh process
description: A hands-on apps.sysout round trip separating fresh-process NoteFile reopening, Text card recovery, and saved one-node Browser card redisplay from earlier single-session checks.
tags: [medley, notecards, persistence, preservation]
timestamp: 2026-12-13T05:45:00Z
---

# Reopening a saved Medley NoteFile in a fresh process

**A fresh `apps.sysout` process reopened a byte-for-byte copy of a synthetic NoteFile read-only, recovered the exact edited body of a Text card, and separately redisplayed a saved Browser card containing one root node.** The [pinned NoteCards README][known-issue] warns that Browser cards created and saved on a 2021 `full.sysout` broke on reopening. This witness did not reproduce that failure for the minimal one-node graph tested here, but it does **not** establish when or whether the historical problem was fixed. The 2021 README provides no failing NoteFile, graph shape, error text, or reproduction steps, and the museum did not boot the 2021 sysout.

This study extends the [single-process application profile study](application-profiles.md#notecards-activation-does-not-create-a-note) on Linux x86-64 [release `medley-261130-635f9f8f_260319-9259716e`][release] with NoteCards `3596e769bc9f8682f865d2bdec99fbd1cb5438b3`. It does not generalize to historical Xerox workstations or to resuming a saved memory image (`lisp.virtualmem`). Keep two similarly named NoteCards windows distinct: a **Browser card** visualizes NoteCards' internal card-and-link graph, whereas the neighboring **NC FileBrowser** that opens on activation only lists `.notefile` files in a directory and does not test Browser-card reopening.

## Separate witnesses: file, text, Browser

### How this differs from the prior single-session check

The earlier [`med-apps-apps` witness](application-profiles.md#notecards-activation-does-not-create-a-note) verified NoteCards activation, interactive `NoteFile Ops` → `Create` (producing a closed `museum.notefile`), opening that NoteFile, editing a single `Text` card (`* Museum card` / `Synthetic card body.`), and checkpointing/closing it to 41,631 bytes—all inside **one** `apps.sysout` session that ended via host `stop`. It never tested reopening the file in a cold process and never created or reopened a `Browser` card.

This two-process walkthrough isolates three separate claims across two independent `apps.sysout` boots (`nc-reopen-t146-author` and `nc-reopen-t146-reader`):

1. **Cold NoteFile reopen:** Opening an independent byte-identical copy of `reopen.notefile` read-only with no-create in a fresh `apps.sysout` process (verified via `BOUNDP` and never touching the writer's `lisp.virtualmem`) enumerates both synthetic cards alongside the five standard NoteFile cards.
2. **Text-card recovery:** Reopening the `Text` card in the reader restores the exact typed body (`Fresh process text witness.`).
3. **Browser-card redisplay:** Reopening the `Browser` card in the reader triggers lazy loading of `NCBROWSERCARD.LCOM` and `NCGRAPHCARD.LCOM` and visibly renders the saved `Synthetic root` node without running **Recompute Browser**.

### Hands-on `apps.sysout` walkthrough (verified sequence)

Run both sessions through the [Medley computer-use harness](runtime.md) after confirming prerequisites offline with `python3 scripts/medley-computer-use.py doctor`. Wait for the **Exec (XCL)** prompt before sending input, submit each balanced Lisp form as its own single-line `type` command (the closing `)` evaluates without `Return`), and use deliberate left `mouse --phase down` / short pause / `--phase up` clicks on buttons and focus targets. Coordinates below match the `1222×822` `Medley` window in this layout and are not universal UI bindings.

#### Part 1: Create, edit, and checkpoint in the writing session

1. **Start a fresh `apps` generation and guard the scratch directory.** Boot `start <author-session> --sysout apps`. **Before** activating NoteCards, create an empty `notefiles` directory inside that generation's private `guest` directory (`/state/notefiles` inside Bubblewrap). This prevents [the activation code][activate] from copying shipped release example notefiles.
2. **Activate NoteCards and focus Exec.** Hold and release left on **NOTECARDS** under **ACTIVATE FEATURES** (`(1122,589)` in the witness), then click **Exec (XCL)** (`(335,412)`).
3. **Create the NoteFile and a synthetic Text card.** Unlike the interactive `Create` button in the prior study (which created a closed NoteFile), these flags allocate and open the NoteFile without its per-file control menu; the `CREATEREGION` argument positions the card explicitly in guest screen coordinates:

   ```lisp
   (setq nf (il:|NC.CreateNoteFile| "{DSK}<state>notefiles>reopen.notefile" nil nil nil nil nil nil t nil t))
   (setq root (il:|NC.MakeNoteCard| (quote il:|Text|) nf "Synthetic root" nil nil nil nil (il:createregion 650 410 310 190)))
   ```

4. **Type text into the Text card.** Click inside the **Synthetic root** card body (`(672,230)`) and type `Fresh process text witness.`
5. **Create a one-node Browser card rooted on the Text card.** Refocus **Exec (XCL)** (`(332,420)`). Because `NC.MakeNoteCard` returned a window in this profile, retrieve its underlying NoteCards object with `WINDOWPROP`, then create a `Browser` card at depth `1` (leaving link-type and layout defaults in place and bypassing interactive setup prompts):

   ```lisp
   (setq rc (il:windowprop root (quote il:|NoteCardObject|)))
   (setq bw (il:|NC.MakeNoteCard| (quote il:|Browser|) nf "Synthetic browser" nil (list (quote il:rootcards) (list rc) (quote il:depth) 1) nil nil (il:createregion 650 100 340 245)))
   ```

   Watch **Exec (XCL)** report on-demand loading of `NCBROWSERCARD.LCOM` and `NCGRAPHCARD.LCOM` while **Synthetic browser** opens displaying the **Synthetic root** node.
6. **Checkpoint, close, and log out cleanly.** Refocus **Exec (XCL)** (`(324,407)`). (The witness also read `(setq bc (il:windowprop bw (quote il:|NoteCardObject|)))`.) Checkpoint the NoteFile, close it (dismissing both card windows), and exit through guest logout:

   ```lisp
   (il:|NC.CheckpointNoteFile| nf)
   (il:|NC.CloseNoteFile| nf nil t)
   (il:logout)
   ```

   Wait passively (`wait <author-session> --timeout 15`) until the launcher exits. In the witness, the closed private `reopen.notefile` measured **43,434 bytes** with SHA-256 `3307b46a714b77cbf884aea097fcb366744a4dcf75134190a57b0e45069c19d0`.

#### Part 2: Reopen a byte-identical copy in a fresh reader session

1. **Start a second, independent `apps` generation and copy only the NoteFile.** Boot `start <reader-session> --sysout apps` from the read-only packaged `apps.sysout`—do **not** reuse or resume the writer's `lisp.virtualmem`. Before activating NoteCards, create the reader generation's private `guest/notefiles` directory and copy **only** `reopen.notefile` into it on the host (`cp --reflink=never`), verifying byte-for-byte equality with `cmp` and `sha256sum`.
2. **Activate NoteCards and focus Exec.** Hold and release left on **NOTECARDS** (`(1122,589)`), then click **Exec (XCL)** (`(322,414)`).
3. **Confirm clean Lisp state, open read-only without creating, and enumerate cards.** Submit each form separately:

   ```lisp
   (list (boundp (quote nf)) (boundp (quote root)) (boundp (quote bw)))
   (setq nf (il:|NC.OpenNoteFile| "{DSK}<state>notefiles>reopen.notefile" nil t nil nil nil t nil nil nil nil nil t))
   (setq all (il:|NCP.AllCards| nf))
   (loop for card in all collect (list (il:|NC.RetrieveType| card) (il:|NC.RetrieveTitle| card)))
   (setq rc (loop for card in all when (equal (il:|NC.RetrieveTitle| card) "Synthetic root") return card))
   (setq bc (loop for card in all when (equal (il:|NC.RetrieveTitle| card) "Synthetic browser") return card))
   ```

   The `BOUNDP` check printed `(NIL NIL NIL)`, confirming no variables carried over from the writer. The explicit no-create and read-only arguments distinguished reopening the copied file from silently creating a new one and returned a NoteFile object. Enumeration returned `(IL:|Text| "Synthetic root")` and `(IL:|Browser| "Synthetic browser")` alongside five standard NoteFile cards (`Table of Contents`, `Orphans`, `To Be Filed`, `Link Labels`, and `Registry`). *Exec note:* an initial `MAPCAR` attempt with a bare `(lambda ...)` failed in this Exec with `Undefined car of form LAMBDA`, so the witness switched to `LOOP`; that console error was unrelated to NoteFile or Browser handling.
4. **Reopen the saved Text card.**

   ```lisp
   (il:|NC.EditNoteCard| rc t (il:createregion 650 410 310 190))
   ```

   **Synthetic root** opened under an `RO:` NoteFile band showing `Fresh process text witness.`. Although no edit had been made in the reader, a **Card has been edited** popup (**Save Changes** / **Revert**) appeared during this call; selecting **Revert** (`(379,408)`) dismissed it, kept the same body visible, and let Exec print the window object. Treat that prompt strictly as an observed UI state—not evidence of a disk write or an explanation of what originally triggered it.
5. **Separately reopen the saved Browser card.** Refocus **Exec (XCL)** (`(314,437)`) and invoke `NC.EditNoteCard` on `bc` rather than `rc`:

   ```lisp
   (il:|NC.EditNoteCard| bc t (il:createregion 650 100 340 245))
   ```

   **Exec (XCL)** again printed the on-demand load of `NCBROWSERCARD.LCOM` and `NCGRAPHCARD.LCOM` and returned a window object. **Synthetic browser** displayed the boxed **Synthetic root** node under its own `RO:` band, with no **Recompute Browser** command issued. Finding a title and type in `NCP.AllCards` alone would not prove that the Browser editor reconstructed its graph; this separate rendered display is the positive Browser witness.

   ![Read-only Synthetic browser card containing one boxed node labeled Synthetic root.](../assets/medley-screenshots/notecards-cold-browser.png)

   *Runtime observation, pinned `apps.sysout` (2026-12-13 UTC): after the read-only cold reopen, the saved **Synthetic browser** displays **Synthetic root** under its `RO:` band. The recorded input journal establishes that no recompute command was issued, while the separate session records and file digests establish the cold process and byte-identical, unchanged NoteFile; this still does not establish multi-node or writable reopen. NoteCards credited to Venue & Xerox Corporation and respective contributors and rights holders; Medley interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and respective rights holders. Reproduced for scholarship under U.S. fair use per the [capture-specific rights review](../screenshot-publication-rights-review.md#medley-notecards-cold-browser-reopen); see [capture provenance](../assets/medley-screenshots/index.md#notecards-cold-browser). No affiliation or endorsement is implied, and this PNG is excluded from repository-wide software and content licenses.*
6. **Close and log out cleanly, then re-verify hashes.**

   ```lisp
   (il:|NC.CloseNoteFile| nf nil t)
   (il:logout)
   ```

   Wait passively (`wait <reader-session> --timeout 15`). Afterward, both the reader's copy and the writer's original `reopen.notefile` kept the exact pre-open SHA-256 (`3307b46a714b77cbf884aea097fcb366744a4dcf75134190a57b0e45069c19d0`).

## Why reopening a Browser card is a separate check

**Historical manual.** Xerox's [*NoteCards User's Guide*, Release 2.0][manual], chapter 11, “Browser Cards” (p. 112), describes selecting a starting card or FileBox and link types to render a graph; Appendix A, “Notefile Checkpointing” (p. 195), separates an open NoteFile's cached card parts and index from on-disk state written by checkpointing. Those passages document Xerox's historical design, not guaranteed behavior of the pinned Linux release. The present round trip used direct Lisp calls rather than the manual's graphical Browser setup prompts.

**Pinned source and packaged code.** The [database layer][database] delegates checkpointing to a device-specific operation after attempting to save dirty open cards unless told to skip them. The [card dispatcher][cards] loads a card's substance and invokes its type-specific `EditFn`, releasing acquired permissions if no window is returned. [`NCBROWSERCARD`][browser] registers `Browser` as a subtype of `Graph`: its `PutFn` writes Browser-specific fields (roots, link labels, format, special specs, depth, legend, and saved linking information) before delegating Graph serialization, and its `GetFn` reads those fields before delegating Graph deserialization. `NC.BringUpBrowserCard` then rebuilds browser-node/card associations and the browser hash array, restores saved link metadata, invokes the Graph editor, and attaches Browser window properties. That stack is native Interlisp windows and Grapher—**not CLIM**—and `Text` cards use native TEdit ([source][text]). In the verified release archive, both `NCBROWSERCARD` and `NCBROWSERCARD.LCOM` matched the pinned NoteCards checkout byte for byte under `cmp` (SHA-256 `44fc8b5ccfdfcc09b67230808d2831fda3d5c2a8960dba13ca5aeee7f0ebb341` and `a62e71cd64ad2607c8ec39282c08413181ebcee408bfb8d9e1b4adf16ce85e90`, respectively). That verifies artifact identity, not independent recompilation.

**Limits and open questions.** A single root node exercises creation, checkpoint/close, cold-process deserialization, lazy module load, and native Graph display, but leaves open: multi-node graphs with links between distinct notes, multi-links, alternate graph layouts, editing a Browser graph after reopen, menu-only Browser creation, cross-file targets, writable reopen, historical NoteFile format conversion, crash recovery, FileBoxes, and shipped example NoteFiles. The cause of the unexpected **Card has been edited** prompt on read-only Text reopen also remains uninvestigated. In a discarded preliminary session (`nc-reopen-t146-write`), passing the atom `IL:*GRAPH*` as the programmatic `FORMAT` option caused `TYPE-MISMATCH` in `CDR` via `FMEMB` during Browser *creation* because the source expects a list; the successful run omitted that option, copied nothing from the failed run, and that creation-time argument error is not evidence for the 2021 README's saved-card reopen problem.

## Runtime and capture provenance

Both evidence sessions booted with `--sysout apps` (`sysout_evidence="verified-launch-plan"`) on Linux x86-64, kernel `7.3.0`, inside private Xvfb `1280×960×24` servers with XTEST enabled, MIT-SHM absent, no TCP listener requested, and cookie-less connections rejected. Bubblewrap `0.12.0` configured separate user, mount, PID, IPC, network, and UTS namespaces exposing the release tree and X socket read-only plus a writable generation-private `/state`. Captures targeted the single host X window `Medley` (XID `2097153`, screen 0, origin `(0,0)`, `1222×822`), which renders Maiko's [emulated display][maiko-x]. Host toolchain: Python `3.14.8`, Xvfb `21.1.24`, Bubblewrap `0.12.0`, `xdotool` `4.20260303.1`, `xdpyinfo` `1.4.0`, ImageMagick `7.1.2-35`. The harness SHA-256 recorded across launch, input, and capture was `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce`. Read-only `apps.sysout` kept SHA-256 `ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7`; archive, greet-file, and Maiko `ldex` identities match the [application profile artifact table](application-profiles.md#reproducing-the-observations).

| Session / generation | Final cleanup | Private `lisp.virtualmem` (not reused) |
| --- | --- | --- |
| `nc-reopen-t146-author` / `000001-8c89f93cf403` | Guest logout then passive wait; launcher/Xvfb `0/0`; not forced, state not marked incomplete | 14,120,448 bytes; `02b49fd84745ea49137458967bc4b520f753600f4fd219bdb41054ed8c79f543` |
| `nc-reopen-t146-reader` / `000001-f74454f9b935` | Guest logout then passive wait; launcher/Xvfb `0/0`; not forced, state not marked incomplete | 14,099,968 bytes; `8dd015c2c9720e8f7f02192c82df83765882b8c8bcb310e46fb155f5f2f54738` |
| `nc-reopen-t146-write` / `000001-a598f6a7ff79` (discarded control) | Host stop after creation error; launcher/Xvfb `-15/0`; forced, state may be incomplete; no kill escalation | Absent |

Outer launcher return codes are not direct observations of Maiko's exit status (`guest_exit.direct_status_observed=false`). No private `lisp.virtualmem` was rebooted (`guest_save_verified=null`, `guest_persistence_verified=false` in the harness record); this round trip specifically verifies a separate NoteFile rather than sysout resume. Ordered XTEST intent and outcome records live in the capture sidecars and generation input logs, and visible guest responses—not XTEST dispatch alone—establish acceptance.

**Screenshot publication status.** Only the reviewed Browser window excerpt (`notecards-cold-browser.png`, cropped from `reader` / `0004-browser-reopen`) above is published under [the screenshot publication rights review](../screenshot-publication-rights-review.md#medley-notecards-cold-browser-reopen). All five raw captures below and their sidecars remain local and unpublished in the ignored session tree; any additional capture from these runs requires its own image-specific review. The already-reviewed [Text card image](application-profiles.md#notecards-activation-does-not-create-a-note) comes from an earlier, pre-checkpoint single-session run and is not evidence of reopening. Pixel hashes below cover decoded row-major RGB8 bytes without alpha.

| Session suffix / capture | Input journal through sequence | PNG SHA-256 | Pixel SHA-256 |
| --- | ---: | --- | --- |
| `author` / `0001-browser-made` | 26 | `7d0ffbf312c49baa8aa27a6fbc097c456bbf419c33f138a645069301aa06af9d` | `ed4cfee99292a0281f7eb8f2a78321f72201ba73663cabed5327d236ba615f71` |
| `author` / `0002-checkpoint` | 34 | `b3a6e41e3bec6923940101f168fa0fa0559fbe41623b09b5462c9039ad634824` | `4dcfaf24e6039755f81736e4b9658ec870ca29d374f3e23467f3746e48cad460` |
| `reader` / `0003-text-settled` | 28 | `3983d36b1d3bc7b1aac73043b5881dc1fc96ff3ce8b417f841c6e905d2f1efd5` | `7bf322281ec16fc294f1288d5fd0db1745b1163b389e52fa65bab32b898a0bcb` |
| `reader` / `0004-browser-reopen` | 34 | `f60314ddfeac3759610d97af6103c01177a7ab7d5a44efd77773108de9ba7c8e` | `55381faf8638143dc39cddb517c7bcef38c42e03b0c62770d782382fd12b7c20` |
| `write` / `0005-browser-created` (format argument error) | 26 | `2a20bdefb83d05f7af76500ad7c0f7043166bec0c1220ed5caa31ec6d784a2df` | `fb838f9f0fe6ca50137c007b80a8fbc1adc446e1ec324e25d8531f91b85eca2a` |

Last verified: 2026-12-13 (UTC).

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[known-issue]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/README.md#L6-L9
[manual]: https://interlisp.org/documentation/Notecards-User-Guide-v2.0.pdf
[activate]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/greetfiles/APPS-INIT#L38-L94
[database]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCDATABASE#L2153-L2310
[cards]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCCARDS#L1854-L1928
[browser]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCBROWSERCARD
[text]: https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/system/NCTEXTCARD
[maiko-x]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xlspwin.c#L114-L183
