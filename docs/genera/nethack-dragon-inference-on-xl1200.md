---
type: Artifact Analysis
title: NetHack dragon inference in Joshua on the XL1200
description: Forward RETE joins, two-stage LTMS explanations, graphical trigger and support views, and non-monotonic premise retraction over the NetHack 5.0.0 dragon subgraph in Joshua 237.3 on Genera 8.3.
tags: [genera, joshua, ltms, rete, xl1200, nethack, knowledge-representation]
timestamp: 2026-12-09T15:38:00-05:00
---

# NetHack dragon inference in Joshua on the XL1200

On the preserved Genera 8.3 XL1200 workstation world (`Joshua 237.3`), asserting the 13 entities and 23 active relationships of the [NetHack 5.0.0 dragon armor subgraph](nethack-in-statice-and-joshua.md) caused two forward RETE rules to derive and justify four `ARMOR-BLOCKS-ATTACK` beliefs and four `COUNTERS-DRAGON-BREATH` beliefs automatically. All three dragon-hide body armors countered `RED-DRAGON` (`ATTACK-FIRE`), whereas only `SILVER-DRAGON-SCALES` countered `SILVER-DRAGON` (`ATTACK-COLD`) through `REFLECTION`. Unjustifying the single premise `[BLOCKS-ATTACK REFLECTION ATTACK-COLD]` immediately withdrew the silver-dragon and universal-suit conclusions through Joshua's logic-based truth maintenance system (LTMS) while leaving all three red-dragon beliefs true; re-telling that premise restored the withdrawn beliefs.

This companion records the standalone Joshua 237.3 profile on Genera 8.3, complementing the [Open Genera 8.5 Statice and backward-rule bridge](nethack-in-statice-and-joshua.md#ask-joshua-why-the-armor-matches), the [Joshua product dossier](../joshua-rule-and-inference-environment.md), and the [Joshua 237.3 reimplementation specification](joshua-rule-and-inference-environment-reimplementation-specification.md).

## Release profile and isolated XL1200 setup

Unlike the stock Open Genera 8.5 world—where Joshua must be loaded from release media—the default XL1200 boot world `FEP7:>Genera-8-3-fat-init.ilod.1` (`206,661,120` bytes, SHA-256 `b386b9ab8247ee1eaf2737fef4a562845bc4e9d82be50a1628cdbf6ee0c2b452`) starts with `Joshua 237.3`, `Jericho 237.0`, and `Joshua Metering 206.0` already resident. The run booted read-only `boot0.vhd` (`3,072,000,000` bytes, SHA-256 `75b2f2daf0a483092b18cfe73c275899c13338006ebea989cd3b0beb81117758`) with a fresh private disk overlay on the software XL1200 emulator ([`unya/xl1200-emu` at `e3c4a620`](https://github.com/unya/xl1200-emu/tree/e3c4a6209e1345d53ab776460cf6e58cf95ce8f4), `--ram-mw 8 --autostart --no-debug-sock`), using the verified emulator, hardware core, and clean-room PROM digests documented in the [XL1200 boot profile](preservation-media-cross-check.md#booting-the-default-world-and-exercising-its-listener).

The session (`xl-nethack-joshua-20261209`) ran under `agent-job` inside Bubblewrap 0.12.0 (`--unshare-all`) with an isolated `1280 × 1024 × 24` Xvfb display (`-extension MIT-SHM -nolisten tcp`, live-verified absent via `xdpyinfo`). To avoid X11 keyboard translation during source transfer—on the XL1200 Space-Cadet keymap, unshifted host `[` and `]` map to `(` and `)`, while shifted `{` and `}` emit `[` and `]`—the host packaged [nethack-dragon-joshua.lisp](../../scripts/nethack-dragon-joshua.lisp) (`15,975` bytes, SHA-256 `e154b0683fd8294c37bc7edd2f97d2e94817c317c7bcf48435a85960bda49252`) into a read-only SIMH `.tap` V7 TAR archive (`20,504` bytes, SHA-256 `8e031cddee337a6b25d9c9c40d42883e1e116ae6b0be9bbdf2886d80b3f1c6ed`) attached on SCSI target 5.

At the Dynamic Lisp Listener, log in, extract the module from `SCSI5`, load it, and switch the Listener into package `NETHACK-JOSHUA` with the Joshua readtable:

```lisp
Login LISP-MACHINE
(setq tv:more-processing-global-enable nil)
(cli::read-tar-tape "XL1200:>lispm>" :mode :text)
(load "XL1200:>lispm>nethack-dragon-joshua.lisp")
(in-package "NETHACK-JOSHUA")
(setq *readtable* ji::*joshua-readtable*)
(getf (verify-nethack-dragon-inference "FEP7:>nh-joshua.text.newest") :status)
```

Because `NETHACK-JOSHUA` uses only `JOSHUA` and `SCL`, Command Processor inspection commands whose package filter defaults to `(list *package*)`—such as `Show Joshua Rules` and `Show Joshua Predicates`—isolate the NetHack definitions from the preloaded Jericho demonstrations.

## Input fixture, forward RETE joins, and backward queries

The deterministic builder [generate-nethack-joshua-fixture.py](../../scripts/generate-nethack-joshua-fixture.py) extracts the induced active entity-valued subgraph for the 13 dragon concepts from revision 532 of Cartulary cluster `nethack-5` (`32,031,161`-byte `graph.jsonl`, SHA-256 `0201e1d44f989f3c8bec745a216b0958d1b130750d949a1b81649a37bb3c45df`). That induced subgraph comprises the exact 13 entity rows and 23 relational facts restored in the Statice experiment (36 `:PREMISE` assertions in total across `nh-entity` and the nine graph predicates `blocks-attack`, `conveys-intrinsic`, `deals-attack`, `equips-in-slot`, `grants-intrinsic`, `made-of`, `occupied-by`, `resistant-to`, and `supertype`).

Every base predicate and both forward-derived predicates mix `no-variables-in-data-mixin` with `ltms:ltms-predicate-model` so forward firings install explicit LTMS Horn clauses:

1. **`ARMOR-INTRINSIC-DEFENSE` (`:forward`):** joins `[grants-intrinsic ?armor ?intrinsic]` with `[blocks-attack ?intrinsic ?attack]` to assert `[armor-blocks-attack ?armor ?attack]`.
2. **`SUIT-COUNTERS-DRAGON` (`:forward`):** joins `[equips-in-slot ?armor slot-suit]`, `[armor-blocks-attack ?armor ?attack]`, `[supertype ?dragon class-dragon]`, and `[deals-attack ?dragon ?attack]` to assert `[counters-dragon-breath ?armor ?dragon]`.
3. **`UNIVERSAL-DRAGON-SUIT` (`:backward`):** derives `[universal-dragon-armor ?armor]` on demand when `?armor` satisfies both `[counters-dragon-breath ?armor red-dragon]` and `[counters-dragon-breath ?armor silver-dragon]`.
4. **`EDIBLE-DRAGON-SELF-DEFENSE` (`:backward`):** derives `[corpse-blocks-own-breath ?dragon ?attack]` on demand when a `class-dragon` monster `deals-attack ?attack`, `conveys-intrinsic ?intrinsic`, and `?intrinsic` `blocks-attack ?attack`.

Evaluating `(verify-nethack-dragon-inference "FEP7:>nh-joshua.text.newest")` returned `:PASS` and wrote a 1,986-byte verification record to `FEP7` (extracted from `scratch.ovl` extent `(2, 1424140)`; raw `0x8D` SHA-256 `04f6b9e9fee82681935d6f119c78deb6879b66a9bc021f52ca6d6d8650899cc8`, LF-normalized SHA-256 `b43a2d39ddc36f690ab59b91f09911cbe54a7f73562680f9b4e6f09be7a191e3`):

| Query or check | Mode / truth | Observed Genera 8.3 result |
| --- | --- | --- |
| `[armor-blocks-attack ?armor ?attack]` | Forward LTMS data | `((RED-DRAGON-SCALE-MAIL ATTACK-FIRE) (RED-DRAGON-SCALES ATTACK-FIRE) (SILVER-DRAGON-SCALES ATTACK-COLD) (SILVER-DRAGON-SCALES ATTACK-FIRE))` |
| `[counters-dragon-breath ?armor red-dragon]` | Forward LTMS data | `(RED-DRAGON-SCALE-MAIL RED-DRAGON-SCALES SILVER-DRAGON-SCALES)` |
| `[counters-dragon-breath ?armor silver-dragon]` | Forward LTMS data | `(SILVER-DRAGON-SCALES)` |
| `[armor-blocks-attack red-dragon-scales attack-cold]` | Negative control | `NIL` (also `NIL` for `RED-DRAGON-SCALE-MAIL`) |
| `[counters-dragon-breath red-dragon-scales silver-dragon]` | Negative control | `NIL` |
| `[universal-dragon-armor ?armor]` (`:do-backward-rules nil`) | Data-only check | `NIL` (not stored as a fact) |
| `[universal-dragon-armor ?armor]` (`:do-backward-rules t`) | Backward rule | `(SILVER-DRAGON-SCALES)` |
| `[corpse-blocks-own-breath ?dragon ?attack]` | Backward rule | `((RED-DRAGON ATTACK-FIRE))` |
| `[corpse-blocks-own-breath silver-dragon attack-cold]` | Negative control | `NIL` (`SILVER-DRAGON` has `RESISTANT-TO COLD-RESISTANCE` without `CONVEYS-INTRINSIC`) |

## Command Processor tools and two-stage LTMS explanation

After clearing the Listener display history, `Show Joshua Rules` listed the two forward and two backward rules in `NETHACK-JOSHUA`, `Show Joshua Database [counters-dragon-breath ?armor ?dragon]` displayed the four forward-derived dragon-counter beliefs alongside `False things: None`, a Listener expression contrasted `:VS-SILVER` (`(SILVER-DRAGON-SCALES)`), the `:RED-VS-SILVER` negative control (`NIL`), and `:UNIVERSAL` (`(SILVER-DRAGON-SCALES)`), and `(explain-silver-dragon-counter 3)` invoked `JOSHUA:EXPLAIN` to depth 3 on `[COUNTERS-DRAGON-BREATH SILVER-DRAGON-SCALES SILVER-DRAGON]`.

![Show Joshua Rules, Show Joshua Database, a discriminating silver- versus red-scale query, and a depth-3 JOSHUA:EXPLAIN derivation tree in the Genera 8.3 Listener](../assets/genera-screenshots/xl1200-joshua-nethack-dragon-derivation.png)

*Runtime observation, Joshua 237.3 on Genera 8.3 (XL1200). `Show Joshua Rules` and `Show Joshua Database` inspect the loaded NetHack rules and forward-derived `COUNTERS-DRAGON-BREATH` beliefs, the Listener contrasts `SILVER-DRAGON-SCALES` against the `RED-DRAGON-SCALES` negative control on `SILVER-DRAGON`, and `JOSHUA:EXPLAIN` traces the belief through `SUIT-COUNTERS-DRAGON` and `ARMOR-INTRINSIC-DEFENSE` to five premises. Symbolics and the respective rights holders. Published for research under 17 U.S.C. § 107, without endorsement. The PNG is excluded from repository-wide licenses.* [Image-specific review](../screenshot-publication-rights-review.md#xl1200-joshua-nethack-dragon-derivation) · [Capture provenance](../assets/genera-screenshots/index.md#xl1200-joshua-nethack-dragon-derivation)

## Graphical RETE trigger and LTMS support views

Joshua 237.3 includes two complementary Dynamic Windows graphers that expose different internal structures for the same forward inference:

- **`Graph Forward Rule Triggers`** (`JOSHUA:GRAPH-RETE-NETWORK`) draws the compiled forward RETE topology from rule name through oval pattern-match and `Merge` nodes to the rule-body function, annotating each node with the count of live partial-match environments currently stored there. For `ARMOR-INTRINSIC-DEFENSE`, `[GRANTS-INTRINSIC ?ARMOR ?INTRINSIC]` holds `3` matches (the three dragon suits), `[BLOCKS-ATTACK ?INTRINSIC ?ATTACK]` holds `4` matches (`FIRE-RESISTANCE` on fire, `COLD-RESISTANCE` on cold, and `REFLECTION` on both fire and cold), and `Merge 4` records the four unified join environments passed to `Rule Body ARMOR-INTRINSIC-DEFENSE`.
- **`JOSHUA:GRAPH-TMS-SUPPORT`** draws the backward-pointing LTMS justification DAG for a specific canonical belief using rectangular presentation borders, italic rule or `:PREMISE` labels, and `:reverse-arrow` edges pointing from supporting premises into the justified conclusion.

![Graph Forward Rule Triggers oval RETE network with environment counts 3, 4, and Merge 4 above JOSHUA:GRAPH-TMS-SUPPORT rectangular LTMS justification graph](../assets/genera-screenshots/xl1200-joshua-nethack-rete-and-ltms-graph.png)

*Runtime observation, Joshua 237.3 on Genera 8.3 (XL1200). `Graph Forward Rule Triggers` displays the compiled RETE match and merge counts for `ARMOR-INTRINSIC-DEFENSE`, while `JOSHUA:GRAPH-TMS-SUPPORT` renders the rectangular reverse-arrow LTMS justification graph for `[ARMOR-BLOCKS-ATTACK SILVER-DRAGON-SCALES ATTACK-COLD]`. Symbolics and the respective rights holders. Published for research under 17 U.S.C. § 107, without endorsement. The PNG is excluded from repository-wide licenses.* [Image-specific review](../screenshot-publication-rights-review.md#xl1200-joshua-nethack-rete-and-ltms-graphs) · [Capture provenance](../assets/genera-screenshots/index.md#xl1200-joshua-nethack-rete-and-ltms-graphs)

## Non-monotonic LTMS retraction and restoration

Because `ARMOR-BLOCKS-ATTACK` and `COUNTERS-DRAGON-BREATH` use `ltms:ltms-predicate-model`, forward rule firings install persistent LTMS clauses rather than detached facts. In Joshua's LTMS (`ltms.lisp.~207~`), calling `(unjustify predication)` uninstalls the predication's current supporting clause without deleting its discrimination-net identity or downstream clause incidences, transitioning unsupported consequences from `*true*` to `*unknown*`:

1. **Retracting cold reflection:** Calling `(unjustify (canonical-belief [blocks-attack reflection attack-cold]))` removed `:PREMISE` support from `[BLOCKS-ATTACK REFLECTION ATTACK-COLD]`. LTMS propagated the retraction across both Horn clauses: `[ARMOR-BLOCKS-ATTACK SILVER-DRAGON-SCALES ATTACK-COLD]` and `[COUNTERS-DRAGON-BREATH SILVER-DRAGON-SCALES SILVER-DRAGON]` transitioned to `*unknown*`, `(query-counters-dragon 'silver-dragon)` dropped from `(SILVER-DRAGON-SCALES)` to `NIL`, and the backward query `(query-universal-dragon-armor)` likewise dropped to `NIL`.
2. **Selective survival of orthogonal support:** Because `[BLOCKS-ATTACK REFLECTION ATTACK-FIRE]` remained `*true*`, `[ARMOR-BLOCKS-ATTACK SILVER-DRAGON-SCALES ATTACK-FIRE]` and all three `RED-DRAGON` counter beliefs `(RED-DRAGON-SCALE-MAIL RED-DRAGON-SCALES SILVER-DRAGON-SCALES)` remained `*true*` throughout the retraction.
3. **Re-establishing the premise:** Evaluating `(tell [blocks-attack reflection attack-cold] :justification :premise)` satisfied the remaining literal of the existing `ARMOR-INTRINSIC-DEFENSE` and `SUIT-COUNTERS-DRAGON` LTMS clauses, immediately restoring `(SILVER-DRAGON-SCALES)` for both `(query-counters-dragon 'silver-dragon)` and `(query-universal-dragon-armor)`.

## Source and runtime discrepancy in `Explain Predication`

Exercising the interactive Command Processor command `Explain Predication` (`JI::COM-EXPLAIN-PREDICATION`) on Genera 8.3 exposed a presentation-type mismatch that matches the Joshua 237.3 source (`ptypes-and-commands.lisp.~210~`):

- `database-predication-presentation` is declared as `:abbreviation-for '(and predication-presentation (satisfies has-been-in-database-p))`, and its keyboard `:parser` loops signaling `(sys:parse-ferror "Use the mouse to select a database predication")`.
- `Show Joshua Database` presents each database row under `((database-predication-presentation) :print-truth-value nil)`, which Dynamic Windows expands to `predication-presentation`.
- Joshua installs `(define-presentation-translator predication-identity (predication-presentation predication-presentation :priority 2) ...)` returning bare `predication-presentation` as its target type rather than satisfying the expanded `(and predication-presentation (satisfies has-been-in-database-p))` accept type of `Explain Predication`.

In the live guest, typing `Explain Predication` and a keyboard argument signaled `Use the mouse to select a database predication`, while hovering and left-clicking `[COUNTERS-DRAGON-BREATH SILVER-DRAGON-SCALES SILVER-DRAGON]` in the `Show Joshua Database` output exposed `Super` and `Super-Shift` inspection gestures in the who-line without offering a `Mouse-L` selection gesture. Calling `(joshua:explain predication 3)` directly executes the body of `com-explain-predication` and produces the indented presentation tree shown above.

## Shutdown and artifact provenance

After capturing the graphical views, the guest accepted `Halt Machine` and `Yes`, printed `To continue running, use the Continue command.` and `Lisp stopped itself` at `FEP Command:`, and exited `0` on `SIGTERM` without `SIGKILL` (`forced_stop: false`). No `Save World` was invoked. Post-run verification confirmed `boot0.vhd` retained SHA-256 `75b2f2daf0a483092b18cfe73c275899c13338006ebea989cd3b0beb81117758`, the 198-line ordered `actions` log (`10,836` bytes) hashed to `3ef439e5e0d13376d543a2e4492d6e298fd1e8eb99bba6164f37cbd428398adb`, and the disposable private overlay `scratch.ovl` (`249,888` bytes) hashed to `21cb2f16e336b4f72081d7a2ca6b62a591eda125ee2a78808872d1c363264636`.

Last verified: 2026-12-09.
