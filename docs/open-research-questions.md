---
type: Research Guide
title: Open questions in the museum documentation
description: A reproducible, item-level inventory of research questions, evidence gaps, and TODO references across the museum, with source locations and results of the December 2026 evidence review.
tags: [preservation, research, evidence, inventory]
timestamp: 2026-12-06T09:45:38-05:00
---

# Open questions in the museum documentation

[Download the research-question inventory (CSV)](assets/research/open-questions.csv). Each row includes the page, heading, source passage, and a permanent link to its exact lines. Filter by `page` for a particular application, by `markers` for a named probe such as `TODO-RUNTIME`, or by `basis` to find questions that the author left untagged.

The current inventory covers **2,377 passages on 190 of 218 pages** at revision [`970a06128`](https://github.com/htayj/lisp-machine-container-museum/tree/970a06128c7eb2d0892830e8bd09a7f1a4c22f33/docs). It includes 1,003 passages with TODO or FIXME markers, 35 other question markers, 249 explicit statements of uncertainty, 178 headings and 912 passages of context. Each passage is counted once. Several pages can refer to one missing observation, and a paragraph can describe both a verified result and a remaining question.

The [opening inventory](https://github.com/htayj/lisp-machine-container-museum/blob/b1b1cbc/docs/assets/research/open-questions.csv) recorded 2,098 passages at `731aad9`. During the review we extended the scanner to include untagged statements such as “remains unverified” and the contents of additional verification sections. With the current rules the opening tree has 2,404 entries, including 1,049 explicit marker passages.

## Questions answered in the December review

| Question | Finding and evidence |
| --- | --- |
| Why is the Munching Squares plot blank on Open Genera? | The descriptor rejects the remote X screen before starting the program. A direct call opens the frame at octal 401, then plotting receives an indirect X drawable where the implementation expects an array. The key decoder and number-pane font could be verified separately. [Stock runs and diagnostic](genera/genera-hacks-demonstration-suite.md#munching-squares-on-the-stock-x-console) |
| Why does asking for Gödel demo instructions fail? | Cold discovery found eighteen unloaded descriptors. Asking the GOEDEL file proxy for instructions loads a descriptor registered as GODEL. Instructions work when requested by that registered name. [Cold discovery evidence](genera/genera-hacks-demonstration-suite.md#cold-descriptor-discovery-on-the-x-console) |
| What did the System 46 demonstration binaries contain? | A read through both compiled files recovered the global DEMO entry and four portions of its demonstration, plus the Picture menu's Cycle, Warp and Polygon choices. LMDEMO also supplied application evidence for the NONS and NONM fonts. Running those windows still requires a matching band. [Application inventory](mit-cadr/software-areas-and-applications.md) · [Font evidence](mit-cadr/font-usage-audit.md) |
| When did Converse appear? | The System 79.8 release message dated February 12, 1982 introduces Converse. Later messages independently date changes to incoming display and End-key behavior. Live exchange with a peer remains open. [Chronology and source messages](converse-direct-messages-and-notifications.md) |
| Which operations were actually present in stock Genera? | Runtime lookups resolved five X Remote Screen command names and Document Examiner's Edit Definition. The same profile lacked Edit Documentation in the Document Examiner table. The File Server table resolved Schedule File Server Shutdown and neither password command. [X commands](clx-remote-x-screens-and-x-server-facilities.md) · [Document Examiner](help-self-documentation-and-document-examiner.md) · [File Server](background-services-and-operations-dashboards.md) |
| Which other Genera identifications now have evidence? | Seven released source files identify sixteen font uses. Installed documentation describes eight Statice File System namespace fields and expands Zmail's ECO as Engineering Change Order. Dired returned a retention value of two, temporary types UNBIN and OUTPUT, and NIL for both always offering to expunge and killing the buffer on exit. [Fonts](genera/font-catalog.md) · [Statice namespace](genera/namespace-administration-and-editor.md) · [Zmail](genera/zmail.md) · [Dired](directory-difference-and-buffer-editors.md) |
| What formats does Genera Images actually register? | Images 431.2 on the Color increment registered fourteen readable formats and eight writable formats. It reported zero visible named images. Reading and writing each format still need fixtures. [Format list and session evidence](images-drawing-and-visual-asset-substrates.md#registry-on-the-color-increment) |
| How do the first four CLIM puzzle lessons differ in use? | Stage one moves a single tile using direction buttons. In stages two through four, selecting 14 shifted two tiles and a diagonal selection highlighted the tile without moving it. Each stage ran independently on the private CLIM increment. A source-byte comparison also identified the Browser and Listener selectors as Beta and Lambda. [Tutorial runs and reviewed screenshot](genera/clim-demonstrations-and-tutorial-reimplementation-specification.md#comparing-the-first-four-tutorial-stages-on-the-clim-increment) · [Selector declarations](clim-demonstrations-and-tutorial.md#browser) |

## What would resolve the remaining questions?

- **More work in an existing guest.** The recorded inputs establish selected application states. Testing every modifier and contextual menu in an editor, drawing to an array-backed screen or tracing redisplay after a puzzle move each requires a different observation. [Application specifications and outstanding tests](reimplementation-specification-coverage.md)
- **A controlled second system or service.** An idle dashboard and a saved local namespace object are reproducible. Mail queue retries, a Converse exchange, namespace replica convergence and persistent database pages need configured endpoints and data. [Background services](background-services-and-operations-dashboards.md) · [Namespace administration](genera/namespace-administration-and-editor.md)
- **A different release, licensed product or physical device.** Current questions include running old-window System 46 demos, using LMFS with FEP partitions, accessing activated Macsyma, locating the CLOE PC implementation and observing physical color or audio output. The [Genera availability catalog](genera/application-availability.md) and [CADR application inventory](mit-cadr/software-areas-and-applications.md) identify which media or equipment each conclusion depends on.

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
