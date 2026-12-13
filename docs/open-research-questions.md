---
type: Research Guide
title: Open questions in the museum documentation
description: A reproducible, item-level inventory of research questions, evidence gaps, and TODO references across the museum, with source locations and results of the December 2026 evidence review.
tags: [preservation, research, evidence, inventory]
timestamp: 2026-12-13T01:06:00-05:00
---

# Open questions in the museum documentation

[Download the research-question inventory (CSV)](assets/research/open-questions.csv). Each row includes the page, heading, source passage, and a permanent link to its exact lines. Filter by `page` for a particular application, by `markers` for a named probe such as `TODO-RUNTIME`, or by `basis` to find questions that the author left untagged.

The current inventory covers **2,348 passages on 192 of 221 pages** at revision [`01396aa4d`](https://github.com/htayj/lisp-machine-container-museum/tree/01396aa4d79c24419551a69c767cd7454a4ccf88/docs). It includes 826 passages with TODO or FIXME markers, 35 other question markers, 362 explicit statements of uncertainty, 178 headings and 947 passages of context. Each passage is counted once. Several pages can refer to one missing observation, and a paragraph can describe both a verified result and a remaining question.

The [opening inventory](https://github.com/htayj/lisp-machine-container-museum/blob/b1b1cbc/docs/assets/research/open-questions.csv) recorded 2,098 passages at `731aad9`. During the review we extended the scanner to include untagged statements such as “remains unverified” and the contents of additional verification sections. With the current rules the opening tree has 2,404 entries, including 1,049 explicit marker passages.

**Separate Medley Interlisp register:** The pinned December 6 CSV snapshot above predates the museum's separate Xerox Interlisp-D and maintained Medley collection. For Medley's verified evidence, runtime boundaries, and open test obligations across `lisp.sysout`, `full.sysout`, and `apps.sysout`, consult the [Medley coverage and evidence register](medley/coverage.md) and [Medley historical release profiles](medley/historical-release-profiles.md) rather than folding Medley into the CADR/Genera D01–D60 register.

## Questions answered in the December review

| Question | Finding and evidence |
| --- | --- |
| Why is the Munching Squares plot blank on Open Genera? | The descriptor rejects the remote X screen before starting the program. A direct call opens the frame at octal 401, then plotting receives an indirect X drawable where the implementation expects an array. The key decoder and number-pane font could be verified separately. [Stock runs and diagnostic](genera/genera-hacks-demonstration-suite.md#munching-squares-on-the-stock-x-console) |
| Why does asking for Gödel demo instructions fail? | Cold discovery found eighteen unloaded descriptors. Asking the GOEDEL file proxy for instructions loads a descriptor registered as GODEL. Instructions work when requested by that registered name. [Cold discovery evidence](genera/genera-hacks-demonstration-suite.md#cold-descriptor-discovery-on-the-x-console) |
| What did the System 46 demonstration binaries contain? | A read through both compiled files recovered the global DEMO entry and four portions of its demonstration, plus the Picture menu's Cycle, Warp and Polygon choices. LMDEMO also supplied application evidence for the NONS and NONM fonts. Running those windows still requires a matching band. [Application inventory](mit-cadr/software-areas-and-applications.md) · [Font evidence](mit-cadr/font-usage-audit.md) |
| When did Converse appear? | The System 79.8 release message dated February 12, 1982 introduces Converse. Later messages independently date changes to incoming display and End-key behavior. A later 8.5 session exercised a private TCP peer, two-way delivery, and a threaded reply. [Chronology and source messages](converse-direct-messages-and-notifications.md) |
| Which operations were actually present in stock Genera? | Runtime lookups resolved five X Remote Screen command names and Document Examiner's Edit Definition. The same profile lacked Edit Documentation in the Document Examiner table. The File Server table resolved Schedule File Server Shutdown and neither password command. [X commands](clx-remote-x-screens-and-x-server-facilities.md) · [Document Examiner](help-self-documentation-and-document-examiner.md) · [File Server](background-services-and-operations-dashboards.md) |
| Which other Genera identifications now have evidence? | Seven released source files identify sixteen font uses. Installed documentation describes eight Statice File System namespace fields and expands Zmail's ECO as Engineering Change Order. Dired returned a retention value of two, temporary types UNBIN and OUTPUT, and NIL for both always offering to expunge and killing the buffer on exit. [Fonts](genera/font-catalog.md) · [Statice namespace](genera/namespace-administration-and-editor.md) · [Zmail](genera/zmail.md) · [Dired](directory-difference-and-buffer-editors.md) |
| What formats does Genera Images actually register? | Images 431.2 on the Color increment registered fourteen readable formats and eight writable formats. It reported zero visible named images. Reading and writing each format still need fixtures. [Format list and session evidence](images-drawing-and-visual-asset-substrates.md#registry-on-the-color-increment) |
| How do the first four CLIM puzzle lessons differ in use? | Stage one moves a single tile using direction buttons. In stages two through four, selecting 14 shifted two tiles and a diagonal selection highlighted the tile without moving it. Each stage ran independently on the private CLIM increment. A source-byte comparison also identified the Browser and Listener selectors as Beta and Lambda. [Tutorial runs and reviewed screenshot](genera/clim-demonstrations-and-tutorial-reimplementation-specification.md#comparing-the-first-four-tutorial-stages-on-the-clim-increment) · [Selector declarations](clim-demonstrations-and-tutorial.md#browser) |

## Results from the follow-up probes

At the start of this pass, the same scanner counted 1,003 explicit marker passages in revision [`923e1a9`](https://github.com/htayj/lisp-machine-container-museum/tree/923e1a9/docs). That count and the current snapshot above measure marked passages. A single experiment can resolve one question shared by several articles.

| Investigation | What the evidence now establishes |
| --- | --- |
| Private Genera services | CL-HTTP 67.91 served the exact 34-byte fixture twice, although the second access-log write failed. Converse completed a three-message conversation with one identifier. [HTTP receipts](cl-http-and-contributed-web-systems.md#serving-a-text-file-to-a-private-http-client) · [Converse peer and frame](converse-direct-messages-and-notifications.md#a-private-conversation-and-reply-on-stock-85) |
| XL1200 products and LMFS | A recursive list contained 11,577 distinct versioned paths. The two CLOE matches were documentation. Select F opened the eight-command maintenance frame on 8.3. [Disk census](genera/preservation-media-cross-check.md#census-of-the-mounted-xl1200-filesystem) · [Maintenance menu](genera/fsedit-and-file-system-maintenance.md#runtime-and-screenshot-status) |
| Compiled objects and serialization | The System 303 guest exercised all three UNFASL modes and the conflicting output type. Stock Genera produced byte-exact BIN strings and direct integer records. Its generic dispatcher rejected the tested negative integer and ratio. [Compiler and serializer runs](compiled-objects-qfasl-relocation-and-unfasl.md) |
| Arithmetic and CLIM | Replaying the preserved native VLM quotient handler reproduced its truncated rational results. Both compiled CLIM fitting tutorials returned NaNs on the singular guest fixture and agreed on the five tested datasets. [VLM arithmetic](mathematical-and-numeric-facilities.md) · [CLIM fitting tests](genera/clim-demonstrations-and-tutorial-reimplementation-specification.md) |
| CADR architecture and input | The MISC comparison accounts for all 1,024 opcode slots. Spacewar matched all 1,024 stable live-ship input pairs in the guest. Independent host key events also reproduced the left/right modifier aliasing. [MISC map](mit-cadr/cadr-macroinstruction-and-microarchitecture-reimplementation-specification.md) · [Spacewar experiments](mit-cadr/spacewar-on-the-lisp-machine.md) |
| Fonts and missing sources | The usage surveys identified 22 additional CADR roles and 39 additional dedicated Genera uses. The two Statice backup binaries preserve command and log-interface evidence. Backup scheduling and recovery under contention still require a runtime fixture. [CADR audit](mit-cadr/font-usage-audit.md) · [Genera catalog](genera/font-catalog.md) · [Statice](statice-persistent-object-and-database-environment.md) |

## December 6 drawing, terminal and hardware results

| Question | Verified result |
| --- | --- |
| Which behaviors of connected Terminal are observable? | A private TCP peer confirmed the Telnet connection. The stock guest exposed 63 accelerator cells, retained early lines after scrolling, and displayed the selected simulator in the connected label. [Terminal protocol comparison](genera/terminal-bindings-protocols-and-simulators.md#connected-stock-world-comparison) |
| What does XL1200 File System Maintenance do with cached listings? | Refresh kept the previous list after a second local file was created. Decache exposed both files. The nested maintenance panels and contextual directory menu were also exercised. [XL1200 FSEdit](genera/fsedit-and-file-system-maintenance.md) |
| Which drawing state survives saving and reopening? | Native Graphic Editor serialized a nested group, two lines and a transform. Both the reloaded guest and an independent data-only reader recovered the two drawings in order. [Graphic Editor dossier](genera-graphic-editor-and-structured-drawing.md) |
| How closely do CADR drawing and fabrication records agree? | Of 8,854 point-neighbor segments, 8,783 match exactly across 73 paired editor drawings and plot files. The memory and TV wire-wrap decks agreed on all 10,248 endpoints. [Drawing and deck comparisons](mit-cadr/visual-assets-inventory.md) |
| What did the System 303 window primitives actually do? | The guest distinguished hidden-window output policies, restored saved pixels, and exercised menu dispatch, frame constraint failure and overlapping temporary windows. [Native TV evidence](mit-cadr/tv-window-system-reimplementation-specification.md#native-probes-on-system-303-0-december-2026) |
| Which microload and error table belong to the selected CADR? | The MCR1 extent matches the complete released microload after halfword conversion, and all 704 resident error-table entries matched version 323. [Disk and guest checks](mit-cadr/cadr-microcode-microassembler-and-console-debugger-reimplementation-specification.md#selected-disk-microload-and-resident-error-table) |

## Newly resolved editor, language and tape questions

| Question | Observation |
| --- | --- |
| Which Dired commands reach real file operations? | The stock 8.5 guest copied and renamed disposable files, preserved a declined delete, recovered a failed rebuild and exposed 12,672 binding lookups. [Dired results](directory-difference-and-buffer-editors.md#stock-genera-dired-on-a-disposable-file-set) |
| Did the two optional FED implementations run? | Native compilation on System 303 produced a working editor with reversible plane exchange. Separately, loading unsupported FED 1.1 on Genera 8.3 selected an editor distinct from Bitmap-Editor 436. [FED study](fed-and-font-editor-generations.md) |
| What does the Doctor script's Lisp response do? | In the tested CADR guest the printed response precedes a free-variable condition. The same guest established the Multics symbol identity and the four-turn memory fixture. [Doctor run](mit-cadr/doctor.md#the-lisp-response-memory-and-abort-on-system-303-0) |
| Was there a runnable FEP-Tape activity? | On the XL1200 the activity opened with twelve menu commands and an empty file display. The supplied source registers eight accelerator cells. [FEP-Tape comparison](tape-systems-and-tape-utility-frame.md#fep-tape-on-the-xl1200) |
| Can original Japanese and TI language tools execute today? | An MTS guest compiled UtiLisp and ran Prolog/KR queries. The TI Explorer retrieved two researcher-supplied tuples using its resident RTMS database engine. [Japanese systems](japanese-lisp-machines.md) · [TI database test](ti-explorer.md#a-working-rtms-database-on-the-explorer) |

## Namespace, mail and tape results

| Question | Observation |
| --- | --- |
| Did the XL1200’s two Namespace Editors validate the same draft the same way? | The supported editor reported an empty Mail Address. The unsupported TV editor listed four missing attributes together. The latter saved a local Network that a separate Listener lookup could read in the same boot. Two cold boots lost their synthetic Networks while a disk marker survived. [Editor comparison](genera/namespace-administration-and-editor.md#two-namespace-editors-on-the-xl1200) |
| Could stock Zmail read the files it wrote? | Six synthetic formats were written and cold-read. The Tenex writer encoded 2026 as 126. Its reader collapsed the two messages into one. Changing only the year restored both. [Mail format results](zmail-mail-file-format-semantics.md) |
| Did the later LMI Tape Utility Frame require a connected drive to open? | System-B opened the compiled frame on System 303-0. Direct mode selection populated all seven sets of rows. Two cold trials raised trap 1203 on a physical Tape Info click. [Native TFrame results](tape-systems-and-tape-utility-frame.md#compiling-tframe-on-system-303-0) |
| Could a custom font survive a legacy FED file round-trip? | The XL1200 editor saved and reopened a synthetic six-cell glyph under a different font name. The independent readback preserved its advance and left kern. [FED observations](fed-and-font-editor-generations.md) |

Two recent probes also distinguish application completion from persistent data. The Explorer’s shipped “Find parts” grammar generated SQL text. An authored NLMenu grammar called RTMS through the same Execute handler and displayed the single matching row, quartz. A separate RTMS probe recovered its matching row after a cold restart. On the XL1200, the supported and unsupported TAR readers both extracted the same synthetic text but assigned different output types. [NLMenu calling RTMS](ti-explorer.md#running-an-rtms-query-from-nlmenu) · [XL1200 TAR readers](tape-systems-and-tape-utility-frame.md)

On Bogodyne System 500.0, System then Greek–E opened the Site Editor. Compile Files succeeded. Load Site Files applied all three compiled inputs before the editor’s cache update failed. On stock Genera 8.5 a selected spelling correction replaced an underlined word, and repeat scanning distinguished the lifetimes of the two Accept commands. In System 303 Spacewar all 128 blocked-input cases passed, and a three-way collision showed that a removed torpedo can receive another callback in the same pass. [Site Editor session](mit-cadr/site-data-login-and-site-editor.md#lambdadelta-runtime-observation-on-bogodyne-system-5000) · [Spelling sessions](formatting-spelling-and-text-production-utilities.md) · [Spacewar tests](mit-cadr/spacewar-on-the-lisp-machine.md)

## What would resolve the remaining questions?

- **More work in an existing guest.** The recorded inputs establish selected application states. Testing every modifier and contextual menu in an editor, drawing to an array-backed screen or tracing redisplay after a puzzle move each requires a different observation. [Application specifications and outstanding tests](reimplementation-specification-coverage.md)
- **A controlled second system or service.** An idle dashboard and a saved local namespace object are reproducible. Mail queue retries, old Chaos SEND, namespace replica convergence and persistent database pages need configured endpoints and data. [Background services](background-services-and-operations-dashboards.md) · [Namespace administration](genera/namespace-administration-and-editor.md)
- **A different release, licensed product or physical device.** Current questions include running old-window System 46 demos, running salvage against a controlled LMFS fault fixture, accessing activated Macsyma, locating the CLOE PC implementation and observing physical color or audio output. The [Genera availability catalog](genera/application-availability.md) and [CADR application inventory](mit-cadr/software-areas-and-applications.md) identify which media or equipment each conclusion depends on.

## Choosing evidence that can answer a question

| When a page asks for… | Evidence to consult or collect |
| --- | --- |
| The identity of a product, version, system, font or command | Compare the exact release declaration or implementation with the preserved file inventory. Historical attribution may need a contemporary paper, tape record, or named participant. [Preservation web](lisp-machine-preservation-web.md) |
| A state that a previous session may have reached | Match the application, release, ordered actions, capture and final run record. Check the 8.5 stock and increment profiles and the separate 8.3 and 8.1.1 XL1200 worlds. [Genera availability](genera/application-availability.md) |
| The difference between a source prediction and observed behavior | Use an isolated, disposable session and record what actually happened. A visible frame can establish layout while its first drawing operation still fails. [Genera research harness](../README.md#genera-headless-computer-use-harness) |
| An effective input map, exceptional exit or write that survives restart | Identify the installed application, input context and relevant state before and after dispatch or restart. A default source mapping or an installation record alone leaves the runtime question open. [Release-specific specifications](reimplementation-specification-coverage.md) |
| Physical output, another site, an absent product or a historical load band | Record the specific device, peer, licensed distribution or matching band required. A disposable System 303 session cannot establish what ran on System 46. [CADR collection](mit-cadr/index.md) |

## Reading and reproducing the inventory

The scanner reads Markdown from the named Git tree, including section indexes, tours, and asset catalogs. It records literal TODO and FIXME markers wherever they occur, including wrapped paragraphs, binding trees in code fences, and table rows. It also records open-question wording and items under headings about unknowns, open questions, unresolved evidence, blockers, and follow-up work. Under mixed headings the CSV labels otherwise unmarked passages as **section context**. They retain the original evidence and caveats for human review. The `stated uncertainty` category captures wording such as “remains untested” in ordinary prose. The register excludes itself.

To inventory a later revision, run the following from the checkout. The CSV includes the full commit ID in each source link.

```sh
python3 scripts/inventory-doc-questions.py HEAD > open-questions.csv
```
