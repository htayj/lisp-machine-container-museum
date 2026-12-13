---
type: Application Dossier
title: Turning caller-owned Lisp data into a graph with Medley's MakeGraph
description: A pinned M39 LispUsers full.sysout study of MAKEGRAPH.LCOM verifying depth-bounded construction, boxed repeated-datum nodes, stale-until-update redraws in the same native Grapher window, and a manual-versus-source return difference.
tags: [medley, interlisp, lispusers, makegraph, grapher, preservation]
timestamp: 2026-12-13T08:27:00Z
---

# Turning caller-owned Lisp data into a graph with Medley's MakeGraph

**In the pinned single-state diamond fixture on cold `full.sysout`, Medley's `MAKEGRAPH.LCOM` turned a caller-owned Lisp adjacency structure into a native Grapher window where a repeated datum/state pair expanded on its first visit (`MG-WEST → MG-JOIN → MG-TIP`) and appeared as a separate boxed terminal on revisit (`MG-EAST → MG-JOIN`, `EQUAL` but non-`EQ` node ID).** Editing `MG-WEST`'s successors left the displayed graph stale until `MAKE.GRAPH.UPDATE.WINDOW` replaced the graph inside the exact same window.

Separately, depth-one `MAKE.GRAPH.CONSTRUCT` returned a usable Grapher `GRAPH` record rather than the list of graph nodes described by the bundled manual. This [M39 LispUsers](software-areas-and-applications.md#m39-lispusers-contributions) dossier covers one synthetic single-state fixture on pinned Linux x86-64 `full.sysout` ([release `medley-261130-635f9f8f_260319-9259716e`][release]); it does not test title-menu updates, interactive node callbacks, other sysouts, or broader M39 modules.

## Source, manual, and UI substrate

- **On-disk M39 optional adapter over Grapher:** `MAKEGRAPH` is a contributed LispUsers adapter layered atop `library/GRAPHER.LCOM`, not Grapher itself (for bare editable Grapher, see [browsing and inspection](browsing-and-inspection.md)). On cold `full.sysout`, `(FBOUNDP 'IL::MAKE.GRAPH)` returned `NIL` before explicitly loading `{MEDLEY}/lispusers/MAKEGRAPH.LCOM`—verifying that the selected `IL::MAKE.GRAPH` entry point is unbound at boot, not asserting full module absence or other sysouts/M39 tools. Offline byte comparison (separate from the live test assertions) matched all three release files against the pinned [Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57`][medley] checkout (artifact identity, not independent recompilation):

| Release file under `medley/lispusers/` | Bytes | Git blob ID | SHA-256 |
| --- | ---: | --- | --- |
| `MAKEGRAPH` | 16,795 | `c8ab6b0e1ce1b99b5a71a394c3ddabc118de2aab` | `21c38a72846461b4a1e30fc0aeec09866cba23406c8c1983d6f4af4a2a331534` |
| `MAKEGRAPH.LCOM` | 12,083 | `ecf771c00069b8664a7ac2ed41b26b69507641ff` | `6402e3bd2c1b285f8f0460b0cad4d945920ed90abd1ddd1553367229176b9259` |
| `MAKEGRAPH.TEDIT` | 11,709 | `4ca3e4bf5299e59a3711c222c735f567e73c8344` | `faf33ed04aa243b542ffdd5bd486829b598c7002682d4cc15c9a5effb23c1be2` |

- **Bundled manuals:** [`MAKEGRAPH.TEDIT`][mg-manual] documents datum/state pairs, state-keyed `GRAPH.SPECIFICATION` rules, `MAKE.GRAPH`, `MAKE.GRAPH.CONSTRUCT`, `MAKE.GRAPH.UPDATE.WINDOW`, depth limits, and title-menu updates; [`GRAPHER.TEDIT`][grapher-manual] covers the underlying Grapher display layer. Both are historical documentation, not guaranteed behavioral oracles.
- **Pinned implementation and native substrate (not CLIM):** Readable source spans [`MAKE.GRAPH` and window setup][mg-main], [access-spec evaluation and lattice construction][mg-walk], [native title/content callbacks][mg-cb], and [`MAKE.GRAPH.UPDATE.WINDOW` plus its `GRAPHER` dependency][mg-upd]. Underneath, Grapher's [`LAYOUTLATTICE`][grapher-layout] and [`SHOWGRAPH`][grapher-show] build and display the graph on Interlisp's native `WINDOW`/Grapher stack inside Maiko's single X11 client—**not CLIM**. Because `MAKE.GRAPH` calls `SHOWGRAPH` without Grapher's editable flag, do not assume the bare editable Grapher's right-button edit menu is present; no application-owned keyboard binding tree is claimed here.

## Workflow and opt-in replay

Verify offline prerequisites via [the private Xvfb harness](runtime.md) (`python3 scripts/medley-computer-use.py doctor`) with `python3`, `Xvfb`, `bwrap`, `xdotool`, `xdpyinfo`, and ImageMagick 7 on `PATH`. Ordinary test discovery skips the live guest check; opt in from the repository root with:

```sh
MEDLEY_MAKEGRAPH_LIVE=1 python3 -m unittest discover -v -s tests \
  -p test_medley_makegraph.py
```

The [opt-in test](../../tests/test_medley_makegraph.py) (SHA-256 `9e8aa70b217593588e8b4015634d9e7cc41bce03aa44c948a719ef72c88ef5f0`) boots one fresh `full.sysout` session (`idx-makegraph-<hex>`), writes synthetic semantic exports from the guest, and asserts exact expectations in Python:

1. **Confirm cold absence and load `MAKEGRAPH.LCOM`.** Move the pointer to **Exec (XCL)** (`(156,300)`), export `(FBOUNDP 'IL::MAKE.GRAPH)` (`NIL`), then evaluate `(IL:LOAD "{MEDLEY}/lispusers/MAKEGRAPH.LCOM")`.
2. **Define a synthetic diamond in `CONTEXT`.** Build `*mg-context*` so `MG-ROOT` points to `MG-WEST` and `MG-EAST`, both point to `MG-JOIN`, and `MG-JOIN` points to `MG-TIP`. A single-state rule `MG-WALK` labels each node with `IL::DATUM` and looks up successors in `IL::CONTEXT`, assigning each child state `MG-WALK`.
3. **Check depth-one construction directly.** Call `(IL::MAKE.GRAPH.CONSTRUCT *mg-spec* *mg-roots* *mg-context* 1)` and extract its nodes via `(IL:FETCH (IL::GRAPH IL::GRAPHNODES) IL:OF ...)`, confirming `MG-ROOT` with terminal children `MG-EAST` and `MG-WEST`.
4. **Place and inspect the full graph.** Call `(IL::MAKE.GRAPH NIL "Synthetic MakeGraph" *mg-spec* *mg-roots* *mg-context* NIL NIL T 4)`. Medley enters native window placement (outline); a held left click (`0.35 s` dwell at `(680,480)`) places the window. Move the pointer back to **Exec (XCL)** (`(156,300)`) and export window validity, title, sorted `(datum bordered-p outgoing-data)` rows, and `TONODES` target resolution by `EQ` on `NODEID`.
5. **Mutate caller data, verify staleness, and update explicitly.** Bind `*mg-old-graph*` to the window's `IL::GRAPH` property and change `MG-WEST`'s successor list in `*mg-context*` to `(MG-FRESH)`. Export the window's graph before updating to verify it stays `EQ` and unchanged. Then call `(IL::MAKE.GRAPH.UPDATE.WINDOW *mg-win*)`, confirm it returns the `EQ` window with a new non-`EQ` graph reflecting `MG-WEST → MG-FRESH` and `MG-EAST → MG-JOIN → MG-TIP`, and finish cleanly with `(IL:LOGOUT)`.

## What the guest demonstrated

| Guest export (`guest/`, local only) | Bytes | SHA-256 | Verified observation |
| --- | ---: | --- | --- |
| `cold.out` | 4 | `14fcc52d92b64e2e7ac7b3bd783160c3ab02356339395661739624a4bec0d45a` | `(FBOUNDP 'IL::MAKE.GRAPH)` is `NIL` on cold `full.sysout`. |
| `depth-one.out` | 70 | `e42b9600916e5d8d3d3f0842f255a5966eae0cb9bb5cec57b422a417a4941054` | Depth-1 `MAKE.GRAPH.CONSTRUCT` returns a `GRAPH` record whose `GRAPHNODES` hold `MG-ROOT` and terminal `MG-EAST`/`MG-WEST`. |
| `original.out` | 185 | `efb08280d641d000722322bf8d0d7a7037561a2511a4817310d243a2ea015553` | Valid window `"Synthetic MakeGraph"`; `MG-WEST` targets unboxed `MG-JOIN → MG-TIP`, `MG-EAST` targets boxed terminal `MG-JOIN`; the two `MG-JOIN` IDs are `EQUAL` but not `EQ`. |
| `still-original.out` | 142 | `f9d4077d4f8b5ed2be3572b3debed419fcfe7a44b18419f64aedbcbc6def6e99` | After mutating `MG-WEST`'s context entry, the window's `GRAPH` property remains `EQ` with the original diamond shape. |
| `updated.out` | 148 | `5047aaf9cb88db008de6d8057c63542393d37de43c78662bff3bf3d9222c2d91` | `MAKE.GRAPH.UPDATE.WINDOW` returns the `EQ` window with a new non-`EQ` graph: `MG-WEST → MG-FRESH`, unboxed `MG-EAST → MG-JOIN → MG-TIP`. |

Three findings clarify how `MAKEGRAPH` behaves in practice:

- **Manual-versus-source return on `MAKE.GRAPH.CONSTRUCT`:** `MAKEGRAPH.TEDIT` describes `MAKE.GRAPH.CONSTRUCT` as returning a list of graph nodes, whereas pinned source returns `LAYOUTLATTICE`'s `GRAPH` record directly—verified at runtime by reading `GRAPHNODES` off the returned object.
- **Repeated datum/state nodes are distinct `NODEID` targets:** Source checks revisits using `EQ` on each half of `(datum . state)`. On the diamond fixture, resolving `TONODES` targets by `EQ` on `NODEID` confirmed two distinct `MG-JOIN` nodes whose `(datum . state)` IDs are `EQUAL` but not `EQ`: one unboxed with `MG-TIP`, one boxed terminal. Because Grapher draws plain lines without arrowheads, edge direction is proved by `TONODES` records rather than inferred from pixels; child order was normalized in exports, not asserted.
- **Caller data stays decoupled until explicit redraw:** Mutating `*mg-context*` does not trigger a rebuild. Calling `MAKE.GRAPH.UPDATE.WINDOW` replaces the graph object inside the existing window (keeping window identity, title, and geometry), eliminating the boxed duplicate once `MG-JOIN` has only one parent.

## Runtime provenance

Final opt-in pass: `1/1` in `50.974 s` (ordinary discovery skipped `1`) on `2026-12-13` (UTC), schema 2, `sysout_evidence=verified-launch-plan`. Primary session `idx-makegraph-d862ad46afa8` / `000001-92bd73265c58` (`08:22:19.235Z` start, `08:22:20.450Z` window detected, `08:23:09.962Z` finish): `run.json` (`13,533` B) SHA-256 `bbf46ffc0e2edc88087644c642e57094a13aa5d7b5d1c73454d6a959f00d5c1c`; `actions.jsonl` (`30,740` B, `104` records = `52` intent/outcome pairs, all `dispatched`) SHA-256 `7fd6781ba1942d4f48311c06be7ad10f4ccdc233a684a9d6d0d8c160b051fe99`. Two earlier draft passes (`idx-makegraph-b588611e952e/000001-ef4f801ca336`, `idx-makegraph-6600d553cc8b/000001-77eb2725f165`) also exited naturally; only the final run supplies the evidence here.

Launch artifact pins (read-only mount and offline package/source match; only base `full.sysout` has an after-exit SHA-256 recorded in `run.json`, matching its launch hash; [Maiko `9259716e9a797fefcdb59b6418b00f434c48dc40`][maiko]): archive `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` (`183,306,570` B, `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`), `full.sysout` (`11,510,272` B, `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b`), `MEDLEYDIR-INIT.LCOM` (`2,489` B, `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034`), and Maiko `ldex` (`1,285,520` B, `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc`).

Sandbox and host toolchain: Linux x86-64 kernel `7.3.0`; Python `3.14.8` (`5c4a05f602b2e901adf6065899af4659229fb7e1290d6da3c3eb8f07e9a1f4a5`); Bubblewrap `0.12.0` (`5616498792a5737c97e535d064461fb68c44d03420d6a9c69eb7b7fbcd8ff0bb`, isolated user, mount, PID, IPC, network, and UTS namespaces with read-only release and writable private `/state`; pre-exec launch plan, not a kernel trace); Xvfb `21.1.24` (`492845a50620393ce0dab733c40e09c24a10d188e1df241831253fe6de3de6b5`, `1280×960×24`, XTEST advertised, MIT-SHM absent, TCP disabled, cookieless connections rejected); `xdotool` `4.20260303.1` (`279f4fad9a9a868577062059a0cf93f63d4216114e0b6799fd98e1a9ef54450c`); `xdpyinfo` `1.4.0` (`608fca5b3118d7f0b7e4e46d09222dfbda6d8b66a8f2fb402fd197d7a7267711`); ImageMagick `7.1.2-34` (`90ff65b0488b82000cf05dc6aedadfae89b53af095edb91a101a05298919c0f7`); harness `scripts/medley-computer-use.py` (`47,135` B, `b9b04201c9119221b3dba050ac6e46c6277423ba9fa356fd1ca08bd4ed9bf273`); launcher `containers/medley/run.py` (`7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`); `containers/medley/fetch.py` (`2ec9f5237d5dea21891c48e1f51ee8e5c1f7d53615457791f7ae2b268d385358`, no network fetch). Selected X11 window: `Medley` (XID `2097153`, `(0,0)`, `1222×822`, screen 0; requested guest `1200×800`).

**Ordered journal summary (`104` records = `52` intent/outcome pairs):** `1–2` move pointer to Exec `(156,300)`; `3–10` cold `FBOUNDP`; `11–12` load `MAKEGRAPH.LCOM`; `13–46` define fixture and observers; `47–54` depth-1 export; `55–58` invoke `MAKE.GRAPH`; `59–62` held left click (`0.35 s`) at `(680,480)`; `63–80` move pointer back to Exec `(156,300)` and check `original.out`; `81–92` mutate context and check `still-original.out`; `93–102` call `MAKE.GRAPH.UPDATE.WINDOW` and check `updated.out`; `103–104` `(IL:LOGOUT)`.

**Shutdown:** Natural wrapper exit (`termination_reason=launcher_exited`, launcher `0`, Xvfb `0`, `forced_stop=false`, `wrapper_kill_escalated=false`, `state_may_be_incomplete=false`, `guest_exit.kind=natural_wrapper_exit`, `direct_status_observed=false`, base `full.sysout` unchanged). Private `lisp.virtualmem` (`11,552,768` B, `cbbd4e42830685a8963a40ecfba9b39941ceb5fc28efbec197c50bfd271dd5f7`) was not reopened (`guest_save_verified=null`, `guest_persistence_verified=false`).

**Screenshot TODO (local only):** All three visually inspected `1222×822` captures and sidecars remain local and unpublished pending capture-specific four-factor review under [the screenshot publication rights review](../screenshot-publication-rights-review.md). If a future review considers an original-versus-updated comparison, the graph window and synthetic title sit near `335×81+680+400` in `0002-original.png` and `0003-updated.png` (verify crops independently; exclude `0001-placement.png`, whose outline crosses Exec input). Join termination from `run.json`; pixel hashes cover decoded row-major RGB8 without alpha:

| Local capture (unpublished) | UTC | Last action rec. | Bytes | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | --- | ---: | ---: | --- | --- |
| `0001-placement.png` | `08:22:48.870` | 58 | 8,401 | `38a84d916c0f1b43aa9e921a3ed6f2a0feb14b70106aca4b6d66d3363f7cfc1c` | `cb61f549d378997199339dbe6dfcd1661f4f504d6cce4262ae9e4246a0e20684` |
| `0002-original.png` | `08:22:58.514` | 80 | 9,516 | `0dbf048b33e7027b202dcd7ed8adf9c172dd418cae04d90cdefaec15f8c16780` | `cf2d84b2e8fe93374f12ba3148324ec15ecbd58553a79bc2ba252e4556ebef49` |
| `0003-updated.png` | `08:23:09.509` | 102 | 8,832 | `8e8f2ac50e2b7710e147d150470b880ed7202f1c0271f28dae3de98a5529b707` | `96c8cf8ca110b4c9415e46275a950137d017c4dd427b1c3cfc4f883aa56dd073` |

## Boundaries

- **Manual/source `STATE` residual (untested, not a negative runtime result):** `MAKEGRAPH.TEDIT` mentions a `STATE` binding inside access expressions, whereas `MAKE.GRAPH.ACCESS` binds `DATUM`, `ACCESS.SPEC`, and `CONTEXT`, and `MAKE.GRAPH.CONSTRUCT.BELOW` names the state parameter `NODE.TYPE`; the fixture does not reference `STATE`.
- **Untested features:** `ROOTS` and `FONT` clauses; `EVAL`, `LIST`, `UNION`, and `TRACE` access forms; cyclic inputs and equality of non-symbol data; one datum appearing under multiple states; indefinite depth; default or `NIL` titles; title-menu updates, button/modifier callbacks, selection/abort gestures, subgraphs, and specification self-inspection (`MAKE.GRAPH.SHOW.SPEC`).
- **Scope:** Verifies one synthetic fixture on `full.sysout`; does not establish `lisp.sysout`/`apps.sysout` behavior, sysout `--resume`, or general M39 LispUsers readiness.

Last verified: 2026-12-13 (UTC).

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[medley]: https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57
[maiko]: https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40
[mg-manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/MAKEGRAPH.TEDIT
[grapher-manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/GRAPHER.TEDIT
[mg-main]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/MAKEGRAPH#L17-L21
[mg-walk]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/MAKEGRAPH#L21-L40
[mg-cb]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/MAKEGRAPH#L61-L94
[mg-upd]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/lispusers/MAKEGRAPH#L129-L135
[grapher-layout]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/GRAPHER#L2930-L2953
[grapher-show]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/GRAPHER#L1854-L1923
