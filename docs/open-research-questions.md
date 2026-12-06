---
type: Research Guide
title: Open questions in the museum documentation
description: A reproducible, item-level inventory of research questions, evidence gaps, and TODO references across the museum, with source locations and results of the December 2026 evidence review.
tags: [preservation, research, evidence, inventory]
timestamp: 2026-12-06T09:27:00-05:00
---

# Open questions in the museum documentation

[Download the research-question inventory (CSV)](assets/research/open-questions.csv). Each row includes the page, heading, source passage, and a permanent link to its exact lines. Filter by `page` for a particular application, by `markers` for a named probe such as `TODO-RUNTIME`, or by `basis` to find questions that the author left untagged.

The opening survey at revision `731aad9` scanned 218 Markdown pages. It found references on 180 pages: 1,049 passages with an explicit marker, 35 other passages containing “open question” or an unchecked box, and 171 section headings with 843 additional passages beneath them. Several articles can cite the same missing observation. A comparison table can contain both completed and proposed tests. These counts describe source passages, not distinct unanswered questions.

## Choosing evidence that can answer a question

| When a page asks for… | Evidence to consult or collect |
| --- | --- |
| The identity of a product, version, system, font or command | Compare the exact release declaration or implementation with the preserved file inventory. Historical attribution may need a contemporary paper, tape record, or named participant. [Preservation web](lisp-machine-preservation-web.md) |
| A state that a previous session may have reached | Match the application, release, ordered actions, capture and final run record. Check the 8.5 stock and increment profiles and the separate 8.3 and 8.1.1 XL1200 worlds. [Genera availability](genera/application-availability.md) |
| The difference between a source prediction and observed behavior | Use an isolated, disposable session and record what actually happened. A visible frame can establish layout while its first drawing operation still fails. [Genera research harness](../README.md#genera-headless-computer-use-harness) |
| An effective input map, exceptional exit or write that survives restart | Identify the installed application, input context and relevant state before and after dispatch or restart. A default source mapping or an installation record alone leaves the runtime question open. [Release-specific specifications](reimplementation-specification-coverage.md) |
| Physical output, another site, an absent product or a historical load band | Record the specific device, peer, licensed distribution or matching band required. A disposable System 303 session cannot establish what ran on System 46. [CADR collection](mit-cadr/index.md) |

## Reading and reproducing the inventory

The scanner reads Markdown from the named Git tree, including section indexes, tours, and asset catalogs. It records literal TODO and FIXME markers wherever they occur, including wrapped paragraphs, binding trees in code fences, and table rows. It also records open-question wording and items under headings about unknowns, open questions, unresolved evidence, blockers, and follow-up work. Under mixed headings the CSV labels otherwise unmarked passages as **section context**. They retain the original evidence and caveats for human review. The register excludes itself.

To inventory a later revision, run the following from the checkout. The CSV includes the full commit ID in each source link.

```sh
python3 scripts/inventory-doc-questions.py HEAD > open-questions.csv
```
