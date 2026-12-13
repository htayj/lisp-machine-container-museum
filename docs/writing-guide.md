---
type: Editorial Guide
title: Writing and research guide
description: Conventions for evidence-based, preservation-conscious knowledge-base and guided-tour documentation in the repository's OKF bundle.
tags: [documentation, okf, preservation, research]
timestamp: 2026-12-13T00:42:00-05:00
---

# Writing and research guide

## Purpose and audience

Write for readers interested in Lisp history who may not already know Lisp-machine
terminology. A page should still contain enough technical precision for an emulator
author or preservation researcher to reproduce its conclusions.

The repository is the source of truth. The documentation may later be rendered by a
static-site generator, but it should remain useful as plain Markdown in Git and on a
terminal.

## Open Knowledge Format profile

The `docs/` tree targets the draft [Open Knowledge Format 0.1 specification](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/d44368c15e38e7c92481c5992e4f9b5b421a801d/okf/SPEC.md).
This is a deliberately minimal compatibility layer rather than a commitment to a
particular renderer or agent platform.

Every concept page other than the reserved `index.md` and `log.md` filenames begins
with YAML frontmatter containing:

```yaml
---
type: Artifact Analysis
title: Short human-readable title
description: One sentence suitable for an index or search result.
tags: [genera, preservation]
timestamp: 2026-07-16T10:43:25-04:00
---
```

The `type`, `title`, `description`, and `timestamp` fields are required by this
repository's profile. `tags` is strongly encouraged. Use descriptive, stable types;
current examples include `Artifact Analysis`, `Architecture Note`, `Historical
Article`, `Preservation Note`, and `Editorial Guide`. Update the timestamp only for a
meaningful content change, not formatting churn.

Directory `index.md` files contain no frontmatter. The bundle-root `index.md` is the
sole exception and declares `okf_version: "0.1"`. Indexes should link direct child
concepts and subdirectories with a one-sentence description. A `log.md` is optional;
Git history remains authoritative unless maintaining a reader-oriented update log
becomes useful.

OKF 0.1 is a young draft. Keep the content ordinary Markdown and the metadata small
so a future version change or different static-site generator remains a mechanical
migration.

## Recommended page shape

Use only the sections a topic needs, usually in this order:

1. A direct summary or bottom line.
2. Historical or architectural context.
3. Verified details and how the mechanism works.
4. Local artifact observations or experiments.
5. Practical implications for preservation or emulation.
6. Open questions.
7. Sources and verification date.

Label inference as inference. A local observation proves something about the inspected
artifact, not necessarily every release or every Lisp machine.

## Guided-tour pages

The `docs/tour/` collection is the beginner-facing manual layer. It complements the
evidence dossiers; it does not replace or weaken them.

- Make the primary tour for each system a **linear user story**, not a list of
  catalogue links. Give the reader a small, loosely connected task and introduce
  screen language, gestures, concepts, and applications when the story first needs
  them. End each step by making clear what the reader has learned.
- Keep the exhaustive application atlas as a separate reference layer. The story
  should visit the runnable and visually instructive core; for CADR and Genera,
  the atlas must still account for every D01-D60 area, including infrastructure,
  unavailable products, destructive tools, and hardware-dependent paths. Medley
  is outside the CADR/Genera D01-D60 catalog and keeps its own finite coverage
  register in [Medley coverage and evidence](medley/coverage.md) alongside the
  [Medley application atlas](tour/medley/applications.md).
- Begin with what the reader sees and what to do next. Define unfamiliar Lisp-machine
  vocabulary at first use.
- Give exact entry gestures and a safe first exercise. Say whether a gesture creates
  a new activity, selects an existing window, changes a mode, or invokes a transient
  command.
- Use the release profile named by the page. Do not silently combine System 46,
  maintained System 303, Genera 8.5, or Medley (`lisp`, `full`, and `apps`
  packaged sysouts) behavior.
- Link each tour stop to its evidence dossier. When a program is unavailable,
  hardware-dependent, service-dependent, destructive, or source-only, explain that
  boundary instead of writing a fictional hands-on sequence.
- Account for every D01-D60 application area in the CADR and Genera tour atlases,
  including areas that are infrastructure rather than independently launchable
  programs.
- Prefer one reviewed still for a stable layout and a short animation for a
  transition or key gesture. An animation must have the same capture-specific
  review, provenance, attribution, and license exclusion as a still.
- Use only a continuous recording or ordered action-boundary frames from one coherent
  recorded interaction. Never alternate unrelated endpoint stills and describe the
  result as a demonstration. State the capture mode and never imply timing or
  intermediate behavior that was not recorded.
- Keep animation loops brief and narrowly tied to the instruction. For a hack,
  demonstration, game, or example, a complete bounded clip includes launch, enough
  ordinary operation to establish behavior, and the real stop/exit path—not an
  indefinite run or every state. Do not publish substantial Help text, licensed
  prose, artwork, or a decorative screen reel.
- Repeat the most useful key and gesture loops in an **Animated gesture guide**
  section of the relevant application atlas, so the narrative remains readable while
  the atlas remains useful as a quick control reference.
- Put reviewed CADR animations with the CADR screenshot assets, reviewed Genera
  animations with the Genera screenshot assets, and reviewed Medley animations
  with the Medley screenshot assets (`docs/assets/medley-screenshots/`). Preserve
  intrinsic raster dimensions in the published site; never resample bitmap text
  to a fractional size.

## Source selection

Prefer sources in this order:

1. Original vendor or project manuals and release notes.
2. Contemporary source code and media inventories.
3. Papers, technical reports, and first-person accounts by implementers.
4. Reproducible inspection of the museum's local artifacts.
5. Secondary histories, used with attribution when primary evidence is unavailable.

Link to the exact document or source file, not a search-results page. Pin code links to
a commit when later edits could change the evidence. Include page or section names for
PDF manuals. Add a `Last verified: YYYY-MM-DD` line when a page depends on a changing
external project.

Do not copy long passages from copyrighted manuals or source files. Paraphrase and use
the shortest quotation that establishes a point.

Manuals describe intended and supported behavior, but do not exhaust the Lisp
Machine's implementation or every shipped interaction. An application study must
also inspect its code and, when the artifact is runnable, exercise it through the
appropriate harness. Actively record meaningful behavior, defaults, incomplete
features, and source/manual/runtime contradictions that are not evident from the
manual. Keep those evidence classes separate instead of choosing the most convenient
one as automatically authoritative.

A reimplementation specification has a stricter burden than an architectural study.
Name the exact release or selectable compatibility profiles, record source,
compiled-artifact or world, runtime, manual, and paper evidence separately, and mark
untested claims as test obligations. Define the externally meaningful objects and
state, invariants, transitions, operation ordering, failure and abort behavior,
extension points, and conformance cases. If preserved releases disagree, expose the
difference as profile behavior; do not synthesize a historically nonexistent average.
Do not call a specification complete merely because it inventories public function
names. State the remaining oracle probes and the compatibility grain that the current
evidence can actually support.

Every interactive application specification also needs, directly or through a named
normative in-repository companion, a complete input-binding inventory for each
selected release profile. Record direct keys, modifier-sensitive
variants, pane/mode/context overrides, prefix keys and every reachable multi-stage
leaf, numeric arguments and repeats, pointer and presentation gestures, menu
accelerators, precedence and shadowing, fallthrough, Help exposure, and unbound
behavior. Express prefix families as a tree or equivalent exact mapping and include
an exhaustive conformance test against the effective runtime table. Distinguish
application-owned bindings from inherited window-system, editor, command-processor,
or CLIM bindings. If there are no application-specific bindings, say so and cite the
evidence.

## Local artifact notes

Do not put private absolute paths into publishable pages. Identify an artifact with a
portable record such as:

- filename and release;
- exact byte size;
- cryptographic checksum;
- inspection command and tool revision;
- whether the result came from public or licensed media.

Never check purchased Open Genera archives, extracted proprietary trees, world images,
credentials, host inventories, or other private machine state into the documentation.

## Runtime screenshots and behavioral verification

When a page documents a visible CADR, Genera, or Medley application, subsystem,
or interaction, use that system's Xvfb computer-use harness. Do not rely on
recollection for uncertain window titles, menu entries, commands, interaction
order, or displayed results. Reproduce the behavior, record the input sequence,
and capture the relevant state. If the behavior cannot be reached with
confidence, label it as an open question or `TODO` instead of guessing.

Provide a representative screenshot for each distinct visible state discussed by the
page. Use descriptive alt text and a nearby caption that identifies the image as a
runtime observation and states the application, relevant action, load band, world,
or sysout profile, and verification date. Screenshots support a behavioral claim;
they do not replace source or manual evidence for historical intent, lineage, or
behavior on other releases.

For CADR, Genera, and Medley alike, every raw PNG, JSON sidecar, action log,
disk, world, saved virtual-memory image, configuration, framebuffer dump, and
session state remains in the appropriate ignored computer-use tree
(`build/cadr-computer-use/`, `build/genera-computer-use/`, or
`build/medley-computer-use/`), and fetched Medley release archives and extracted
trees remain in ignored `build/research/medley-dist/`. A screenshot selected for
publication requires an image- and use-specific copyright review. Permission is
one possible basis, but a documented application of U.S. fair use may also
support publication. Do not infer either a blanket ban from a licensed runtime or
blanket permission from public source availability or permissive upstream
software licenses.

The canonical review and selection rules are in
[Publishing runtime screenshots for museum documentation](screenshot-publication-rights-review.md).
In short, publish only images needed as evidence beside substantive criticism,
scholarship, research, or historical analysis. Record the four-factor basis, use only
the number and extent needed, and do not publish bulk sequences, decorative galleries,
substantial Help or manual prose, artwork or third-party media, private data, or
material subject to an unreviewed known contract restriction.

Place a reviewed CADR image in `docs/assets/mit-cadr-screenshots/`, a reviewed
Genera image in `docs/assets/genera-screenshots/`, and a reviewed Medley still or
teaching animation in `docs/assets/medley-screenshots/`. Retain portable
provenance in the article or asset catalog: session and generation, action
sequence, release and artifact identities, dimensions, PNG and pixel hashes, and
clean or forced shutdown status. Use a caption that identifies the runtime
observation, underlying rightsholder interest, fair-use purpose, and lack of
endorsement. Curated screenshot files are excluded from any repository-wide
software or content license unless an asset-specific notice expressly says
otherwise.

Do not publish machine-specific paths or link documentation to ignored build output.
If a capture has not passed review, retain it locally and add an explicit screenshot
TODO that identifies the unresolved issue instead of using a generic permission-only
placeholder.

For Genera, an orderly VLM host exit does not establish that the guest saved or
checkpointed memory. Likewise, a shutdown confirmation accepted by the VLM does not
by itself establish orderly process exit. Record prompt, confirmation, cleanup
progress, and any bounded forced termination as separate observations.

### Medley screenshot review path and provenance schema

Publishing a Medley runtime still or teaching animation follows an explicit
four-step path that does **not** broaden publication rights beyond the existing
capture-specific U.S. fair-use policy:

1. **Capture in private Xvfb:** Capture raw frames only through
   [`scripts/medley-computer-use.py`](../scripts/medley-computer-use.py) on its
   private authenticated `Xvfb` (`MIT-SHM` absent, `XTEST` advertised,
   unauthenticated connections rejected), targeting the originally selected
   `Medley` top-level X window (`1222 × 822` for default `1200 × 800` geometry;
   never root fallback). Keep all raw captures, sidecars, logs, cookies, and
   guest state under ignored `build/medley-computer-use/`.
2. **Crop at native scale:** Cut the smallest contiguous native-scale rectangle
   needed for the behavioral claim (`+repage -strip`; no resampling, overlays,
   annotations, or compositing), omitting the Medley logo, startup paths,
   unrelated desktop windows, Help or manual body prose, installed source, and
   private data. For a staged teaching animation, apply an identical spatial crop
   across ordered action-boundary frames from one coherent recorded interaction,
   verify every decoded GIF frame's RGB8 pixel digest matches its native-scale
   raw crop bit-for-bit, state the capture mode explicitly, and never imply
   real-time latency or omitted cursor motion.
3. **Record a capture- and placement-specific review:** Add a four-factor U.S.
   fair-use analysis (17 U.S.C. § 107) and release/license check in
   [Publishing runtime screenshots for museum documentation](screenshot-publication-rights-review.md)
   before committing any asset. Even though the pinned upstream Medley
   (`635f9f8f`) and Maiko (`9259716e`) repositories carry MIT and permissive
   notices, **do not** treat a software license as blanket permission over
   rendered pixels, typography, or bundled assets. Reusing an already-reviewed
   Medley image in another page (such as a companion tour or atlas page) requires
   its own explicit reassessment entry in the rights review.
4. **Catalog provenance, attribution, and license exclusion:** Place the
   reviewed file under `docs/assets/medley-screenshots/` and add a complete
   portable entry in
   [Curated Medley runtime screenshots](assets/medley-screenshots/index.md).
   Credit Interlisp.org, Xerox, Venue, John Sybalsky, and other historical
   contributors and respective rights holders, state that no affiliation,
   endorsement, or sublicense is implied, and exclude the PNG or GIF from all
   repository-wide software and content licenses.

When recording or auditing Medley harness provenance, preserve the exact schema 2
structure and evidentiary limits defined by
[`scripts/medley-computer-use.py`](../scripts/medley-computer-use.py) and
[`containers/medley/run.py`](../containers/medley/run.py):

- **Three-file schema 2 split:**
  - `run.json` records pinned artifact and tool SHA-256 digests, the pre-exec
    `launch_plan` emitted directly by `containers/medley/run.py` to a private
    `--plan-fd` closed before `exec` (pre-exec launch provenance, not a kernel or
    syscall trace of guest execution), `sysout`, `sysout_evidence`, final outer
    Bubblewrap launcher and `Xvfb` exit codes, `forced_stop`,
    `wrapper_kill_escalated`, `state_may_be_incomplete`, before/after base sysout
    digests, and `private_sysout` (`lisp.virtualmem`) status, byte size, and
    SHA-256.
  - `actions.jsonl` flushes each input `"event": "intent"` (with
    `input_harness` SHA-256 and selected `window`) before XTEST dispatch,
    followed by a linked `"event": "outcome"` (`intent_sequence`,
    `"dispatched"` or `"failed_or_partial"`). `gesture` outcomes also record
    `releases` (each `mouseup`/`keyup` attempt), `stroke_error`, and
    `interrupted_by`. `"dispatched"` proves XTEST delivery only, not guest
    acceptance; confirm visible results with a follow-up capture. If an intent
    lacks an outcome or a `gesture` release is unconfirmed, stop the session
    instead of collecting further evidence from that generation.
  - `captures/NNNN-<label>.json` records `schema`, `session`, `generation`,
    selected `window` (ID, title, screen, geometry), `png_bytes`, `width` and
    `height`, `png_sha256`, `pixel_sha256` (`RGB8, row-major, no alpha`), logged
    `actions` prefix, `provenance`, `xvfb_policy`, `sysout`, `sysout_evidence`,
    `capture_harness`, `launch_plan`, and
    `"termination_evidence": "Join run.json in this generation after shutdown."`
    Because captures happen mid-run, always join termination and persistence
    fields from the same generation's final `run.json`.
- **Termination, save, and resume boundaries:** Outer Bubblewrap wrapper wait
  status (for example `0` after natural `(IL:LOGOUT)` exit, `-15` after an
  observed host `stop` `SIGTERM`, `-9` if host termination escalates to
  `SIGKILL`, or the launcher's naturally produced exit status such as `0` if a
  host `stop` races with natural launcher exit—always preserve the actual
  recorded outer status) is not a direct observation of Maiko's own exit status
  (`guest_exit.direct_status_observed: false`). Stopping a live wrapper via host
  `stop` is never a guest logout or save (`forced_stop: true`,
  `state_may_be_incomplete: true`); calling `stop` on an already-finalized
  generation is idempotent and returns the same final state without signaling.
  Measuring or hashing a present `lisp.virtualmem` proves only the written bytes,
  not semantic save validity or resumability (`guest_save_verified: null`,
  `guest_persistence_verified: false`). Because
  `scripts/medley-computer-use.py start` has no `--resume` option, proving resume
  requires a separate `containers/medley/desktop.py --resume` or
  `containers/medley/run.py --resume` boot and new evaluation against restored
  Lisp state.
- **Schema 1 legacy records and `sysout_evidence`:** Do not apply schema 2
  semantics to earlier local schema 1 records: in schema 1,
  `launcher_preflight` came from a separate invocation rather than pre-exec
  `launch_plan`, and `forced_stop: false` meant only no `SIGKILL` escalation
  rather than ruling out host-initiated `SIGTERM`. Never rewrite historical
  `run.json` files on disk to backfill profile fields; preserve the harness's
  read-only `sysout_evidence` classification verbatim:
  `verified-launch-plan` (strictly verified pre-exec plan), `requested`
  (unverified startup), `legacy-launch-plan` (read-only derivation from earlier
  schema 2 `launch_plan.source_kind`), `legacy-launcher-preflight` (read-only
  schema 1 preflight; not actual-launch provenance), or `legacy-default-inferred`
  (explicit fallback inference to `full` when neither existed).

The system-specific provenance and execution boundaries are documented in
[Operating CADR through the Xvfb computer-use harness](mit-cadr/cadr-computer-use-harness.md),
[Operating Genera through the Xvfb computer-use harness](genera/genera-computer-use-harness.md),
and
[Booting and probing Medley in private Xvfb](medley/runtime.md)
(with reviewed Medley captures cataloged in
[Curated Medley runtime screenshots](assets/medley-screenshots/index.md)).

## Markdown conventions

- Use one H1 heading per file.
- Use lowercase, hyphen-separated filenames.
- Use relative links for other pages and files in this repository.
- Use ordinary fenced code blocks and portable GFM pipe tables.
- Use only the OKF YAML frontmatter described above; avoid renderer-specific fields,
  shortcodes, or link syntax until a site generator has deliberately been selected.
- Link new pages from the relevant collection index. Promote broadly useful entry
  points to [the main index](index.md).

Operational instructions belong primarily in the root README. The knowledge base
should explain history, architecture, formats, provenance, and lessons that outlast a
particular host setup.

## Sources

- Google Cloud Platform, [Open Knowledge Format 0.1 specification](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/d44368c15e38e7c92481c5992e4f9b5b421a801d/okf/SPEC.md),
  revision `d44368c`, verified 2026-07-16.
