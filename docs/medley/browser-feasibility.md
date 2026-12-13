---
type: Architecture Note
title: "Medley in the browser: upstream evidence, feasibility, and qualification boundary"
description: Offline feasibility assessment separating upstream Medley Online and WebAssembly reports from pinned Emscripten build sources, an inert Full-profile input-identity preflight, absent local browser payloads, strict nonclaims, and minimum qualification jobs—without implementing browser support.
tags: [medley, maiko, webassembly, emscripten, browser, feasibility, preservation]
timestamp: 2026-12-13T08:38:00Z
---

# Medley in the browser: upstream evidence, feasibility, and qualification boundary

**Bottom line:** This museum has **no verified local browser or WebAssembly route**
for Medley Interlisp, has **not built, executed, or implemented** a browser deployment,
and **does not treat native Linux X11 `ldex` runs as evidence of SDL2/WebAssembly
behavior**. Pinned upstream Medley (`635f9f8f`) and Maiko (`9259716e`) repositories do
contain readable Emscripten build and HTML frontend sources, and a 2025 project paper
reports an experimental hosted browser build alongside a separate VNC service. However,
the pinned Medley release manifest (`medley-261130-635f9f8f_260319-9259716e`) ships
**zero** WebAssembly or Emscripten assets, Maiko's Emscripten CI workflow uses an
**unpinned `latest` SDK**, and neither the checked-in HTML nor the packaging scripts
establish persistent guest writeback or offline isolation.

This page is an **offline feasibility and evidence-boundary note**, not an
implementation plan or a claim of browser support.

## Distinct routes, recipes, and evidence classes

Do not collapse hosted VNC access, upstream browser deployment reports, checked-in
Emscripten source recipes, and the museum's isolated Linux X11 harness into one claim.
Every statement below keeps five evidence classes separate: `P` (project paper/web
report), `S` (pinned readable source, not built or run), `A` (offline inspection of
packaged release manifests/archives), `R` (direct local Xvfb runtime observations,
restricted strictly to the museum's native Linux X11 `ldex` baseline), and `O`
(open/untested locally).

| Route or source concept | Evidence class | What is actually established | What is **not** established |
| --- | --- | --- | --- |
| **Upstream Medley Online (hosted VNC)** | `P` only | Young et al. (IEEE CCECE 2025, p. 3, ref. [9]) and [Medley Online][medley-online] report a containerized VNC server with accounts for saved files. | Not checked or run here; proves nothing about current availability, security, deployed commit identity, persistence, or museum reproducibility. |
| **Upstream experimental WebAssembly report (`wasm.interlisp.org`)** | `P` only (`O` locally) | Young et al. (2025, p. 3, ref. [10], accessed by authors `2025-03-16`) and the [Interlisp project page][il-project] link to `wasm.interlisp.org/medley.html` as an experimental browser service. | **Independently untested deployment:** no live site check performed; proves nothing about current availability, deployed commits, build flags, or behavior. |
| **Pinned Emscripten frontend & build recipe (`635f9f8f` + `9259716e`)** | `S` only; `A` negative locally | Pinned Medley (`installers/wasm/medley.html`, `em_build.sh`) and Maiko (`bin/makeright`, `bin/makefile-emscripten.wasm_nl-wasm_nl`, `.github/workflows/buildRelease.yml`) contain readable no-load WebAssembly build and frontend sources. | Zero WASM/Emscripten assets in the pinned Medley release manifest or native tarball; no local Maiko Emscripten archive inspected; no local compilation or localhost browser run performed. |
| **Museum isolated Linux X11 harness (`ldex`)** | `A` + `R` (see [runtime evidence](runtime.md)) | Reproducible, rootless Bubblewrap + private Xvfb execution of pinned `lisp.sysout`, `full.sysout`, and `apps.sysout` on classic X11 `ldex`. | Native X11 `ldex` does **not** stand in for SDL2 or Emscripten/WebAssembly execution. In `apps.sysout`, the **Documentation** strip's `MANUAL` button is specified from source in the [HelpSys and DInfo specification](help-reimplementation-specification.md) without a runtime click and reserved under `TODO-RUNTIME-EXTERNAL`; none of the external URL routes (`PRIMER`, `DOCS`, `MANUAL`, `NOTECARDS`, `ROOMS`) is executed externally or exercises a browser runtime. |

## What pinned upstream WebAssembly sources actually specify (`S`, reviewed offline)

Inspecting the pinned repositories offline (without compiling or running Emscripten)
identifies the concrete architecture—and four concrete preservation hazards—in the
upstream no-load WebAssembly path.

### Medley `635f9f8f` browser frontend and packager

Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57` includes
[`installers/wasm/medley.html`][medley-html] (Git blob
`24ef925bf88ec796d42390913a766c6036304bdc`) and
[`installers/wasm/em_build.sh`][em-build] (Git blob
`069a68153de1fd32752ff9fe573c18ebe24b9a14`), imported on
[2026-11-12 (`be5db0f`)][wasm-import]:

- **Frontend startup (`medley.html`):** Hosts a single SDL canvas, computes the guest
  screen size from clamped viewport dimensions (rounding width down to a multiple of
  32), defaults to `full`, selects `lisp`/`full`/`apps` in ascending override order
  (`apps` takes precedence), and makes source payloads opt-in via `source`/`sources`
  query parameters. It loads `ldesdl.js` alongside generated profile/base/application
  JavaScript package shims and sets `MEDLEYDIR` to a virtual `{DSK}` directory.
- **Asset packaging (`em_build.sh`):** Invokes Emscripten `file_packager` to emit
  separate `.js`/`.data` bundles (compiled files and assets including fonts and DInfo,
  docs, optional source, separate sysout packages, and optional Rooms/NoteCards
  bundles). `lisp` and `full` pair with `MEDLEYDIR-INIT.LCOM` as site init; `apps`
  uses `APPS-INIT.LCOM` plus separate `MEDLEYDIR-INIT.LCOM` and disables `apps` in the
  generated frontend if NoteCards material is absent. It copies Maiko's no-load build
  output and assembles `medley-full-emscripten.tgz` (plus precompressed asset
  variants).

Three source-visible caveats matter directly for any future museum assessment:

1. **Loopback `-nh-host` + `MAIKO_ENABLE_NETHUB` is not no-networking or inert:**
   Maiko's `wasm_nl` recipe defines `MAIKO_ENABLE_NETHUB`, and pinned Maiko
   [`src/main.c` lines 700–702][maiko-main-c] calls `connectToHub()` before
   `sysout_loader()` (line 723). Although `connectToHub()` returns early when no
   hostname is configured, `medley.html` supplies a loopback `-nh-host` argument. Do
   **not** describe the pinned recipe as network-disabled or inert; any future
   qualification must run inside a restrictive offline fixture and verify actual
   network traffic.
2. **`MEDLEY_PRELOAD_CACHE` is a download cache, not guest persistence or resume:**
   `em_build.sh` passes `--use-preload-cache` to cache downloaded `.data` packages in
   IndexedDB under `MEDLEY_PRELOAD_CACHE`. That is a read/preload cache only—neither
   the packaging script nor `medley.html` establishes durable guest file writeback or
   `lisp.virtualmem` resume across reloads.
3. **Optional source-bundle filter hazard (`.venuesysout`):** Unlike the native release
   script [`scripts/release-make-tars.sh`][release-tars] (which explicitly excludes
   `internal/venuesysouts/`), `em_build.sh`'s optional source assembly walks
   `internal/` without excluding `.venuesysout`. By source rules alone, enabling raw
   optional source packaging can include vintage Venue comparison images
   ([historical release profiles](historical-release-profiles.md#vintage-venue-comparison-sysouts-a-s))
   as ordinary source-bundle files. This is a source-review item, not a claim about any
   hosted upstream bundle—and a concrete reason never to adopt that optional bundle
   blindly.

### Maiko `9259716e` Emscripten build path versus legacy preloaded `wasm`

Maiko `9259716e9a797fefcdb59b6418b00f434c48dc40` includes
[`bin/makeright`][makeright] (default VM `RELEASE=351`),
[`bin/makefile-emscripten.wasm_nl-wasm_nl`][maiko-wasm-mk] (Git blob
`3ec7af1e4680ce149546b4578134674b03f7bc16`), and the Emscripten job in
[`.github/workflows/buildRelease.yml`][maiko-ci] (Git blob
`ca9985fa77be031069c022ad146fa9dbea24c7ea`):

- **No-load Emscripten recipe (`wasm_nl`):** The CI job runs `./makeright wasm_nl`
  using `emcc`, SDL2, Asyncify, memory growth, runtime exit, Emscripten filesystem
  support, LZ4, and `MAIKO_ENABLE_NETHUB`, configured to publish
  `<Maiko-tag>-emscripten.tgz`.
- **Unpinned SDK input:** The workflow requests Emscripten SDK **`latest`**, unpinned.
  Pinning the Medley and Maiko Git commits therefore does **not** pin compiled
  WebAssembly bytes or guarantee reproducible compilation with a current toolchain.
- **Separate legacy path (do not conflate):** Maiko also retains an older `wasm`
  makefile and [`src/lde.html`][maiko-lde-html] that preload a single `full` sysout
  during linking and expose `full` only. Do **not** mix that legacy link-time-preloaded
  path with the `wasm_nl` no-load packaging architecture.

## Local artifact boundary (`A`, negative scope)

Offline inspection of the museum's pinned release materials confirms that **no compiled
browser payload is present locally**:

- The cached [Medley distribution manifest][release] (`github-release.json` for
  `medley-261130-635f9f8f_260319-9259716e`, published `2026-12-02` UTC) lists **18
  release assets**, **none** of them WebAssembly or Emscripten packages.
- Listing all `3,047` members of the pinned full Linux tarball
  (`medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz`, `183,306,570` bytes,
  SHA-256 `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`; see
  [release inventory](release-inventory.md)) finds zero compiled `.wasm` binaries,
  build-output `.js`/`.data` shims, or assembled browser frontends. The checked-in
  `installers/wasm/medley.html` in the source checkout is authored source, not a built
  artifact.
- A Maiko CI publishing recipe is **not** asset verification: no
  `maiko-260319-9259716e-emscripten.tgz` archive was inspected locally, no Maiko
  release-assets manifest was read, no live check of `wasm.interlisp.org` was
  performed, and no localhost browser run was attempted.

### Inert Full-profile input-identity preflight

To verify the narrow `full`-profile archive-input identity boundary offline without
extracting any payload, compiling Emscripten, or launching a browser or guest, the
museum includes a read-only metadata preflight
([`scripts/medley-browser-inputs.py`](../../scripts/medley-browser-inputs.py), SHA-256
`56faa47262a94ca97035fb7fcf37d77a88e1067fdd1116a819615667be915f61`) and its offline
unit suite
([`tests/test_medley_browser_inputs.py`](../../tests/test_medley_browser_inputs.py),
SHA-256 `1a8106c7a16b68cfdc6769abe8c42752bc77a375a07bfb645061395a379b82dc`).

The verifier opens the pinned Linux x86-64 release archive on a single regular file
descriptor (`O_RDONLY | O_NOFOLLOW | O_NONBLOCK`, where `O_NOFOLLOW` applies to the
final host archive component), verifies the archive's exact byte size, SHA-256, and
`fstat` fingerprint across the pass, streams the tar without extracting files or
resolving tar links, fails the whole check on archive aliases, unsafe paths, or
case-folded duplicates, and rejects any selected member that is not a regular nonsparse
file (while counting unselected directories and symlinks as excluded without
dereferencing them), checking only the two pinned `full`-profile inputs against the
relative virtual-path spellings in pinned
[`installers/wasm/em_build.sh`, lines 274–278][em-build-full] (specifically lines
277–278, Git blob `069a68153de1fd32752ff9fe573c18ebe24b9a14`; no upstream recipe is
executed):

| Canonical source in pinned archive | Intended upstream virtual path | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| `medley/greetfiles/MEDLEYDIR-INIT.LCOM` | `usr/local/lde/site-init.lisp` | 2,489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |
| `medley/loadups/full.sysout` | `medley/loadups/full.sysout` | 11,510,272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |

- **Verified offline result (`A`, 2026-12-13 UTC, Python 3.14.8):** Across all `3,047`
  logical tar members (stored with a `./` tar prefix; both member SHA-256 digests were
  independently cross-checked via `tar -xOzf` piped to `sha256sum`), the verifier
  accepts only those two regular nonsparse files (emitting zero stdout on any failure),
  counts `2,957` other regular files, `81` directories, and `7` symlinks as excluded
  without dereferencing links, and reports empty `browser_wasm` and `native_sdl`
  **filename-marker lists in this archive** (a scoped archive-name inventory, not a host
  scan or proof of provenance/operability for any filename marker). Consecutive CLI runs
  produce a byte-identical metadata-only JSON report (`1,567` bytes, SHA-256
  `f84608482ad0905ab38f8bb36e598fe3a25d5eee612276607006e45e47392011`) containing no
  extracted payload or host-specific paths, with explicit `qualification` fields:
  `input_identity="verified"`, `boot_dependency_closure="not-evaluated"`,
  `native_sdl_execution="not-run"`, `browser_execution="not-run"`, and
  `redistribution_review="not-performed"`.
- **Bounded local availability check (`A`):** Alongside the 18-asset native release
  manifest and full Linux tarball, scoped inspection of local cached materials found no
  built browser or SDL2 executable: cached `maiko.tar.gz` (SHA-256
  `99e8982fbd38042afd61f611bedb5a9afcecaeea9662fc972425b0b43a950bfa`) is a source archive
  with recipes only; two realized same-version local Maiko Nix packages both ship native
  X11 `ldex` (`DT_NEEDED` on `libX11.so.6`, not `ldesdl`, with binary digests differing
  from one another and from the pinned archive's `ldex`); and checked local source trees
  contain no `emscripten.wasm_nl` output or generated browser release directory. This is
  a local availability observation only, not an audit of other hosts or upstream
  releases.
- **Reproduce offline:**

```sh
python3 -m unittest discover -v -s tests -p test_medley_browser_inputs.py
MEDLEY_BROWSER_INPUTS_ARCHIVE=build/research/medley-dist/medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz \
  python3 -m unittest discover -v -s tests -p test_medley_browser_inputs.py
python3 scripts/medley-browser-inputs.py \
  --archive build/research/medley-dist/medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz
```

Default discovery runs `7` synthetic offline tests and skips `1` real-archive opt-in
test; setting `MEDLEY_BROWSER_INPUTS_ARCHIVE` to the local pinned tarball runs all `8/8`
tests (`1.031 s`–`1.126 s`).

- **Strict scope boundary:** Verifying these two input identities is **not** a boot
  dependency closure or allowlist—upstream `medley.html` also requests
  `medleyfs_lcoms.js` and `medleyfs_docs.js` unconditionally and passes loopback
  `-nh-host`—and does **not** establish browser packaging, WebAssembly or SDL2
  compilation/execution, offline network safety, persistence, profile parity, or
  redistribution permission.

## Minimum offline qualification jobs (proposed future gate, not performed)

If this museum ever authorizes a future browser-feasibility spike—separate from the
already-verified Linux X11 exhibit, and distinct from the museum's separate
[CADR-WEB portable core architecture](../mit-cadr/cadr-web-core-architecture-decision.md)—the
absolute minimum qualification sequence before making any runtime claim would be:

1. **Pin toolchain or upstream binary provenance:** Pin exact `emsdk`, SDL2, compiler,
   and browser versions (or verify provenance and SHA-256 digests for a specific
   upstream no-load Maiko Emscripten release archive). Record SHA-256 hashes for every
   generated output and verify that the packaged sysout and greet file match the
   museum's pinned distribution digests.
2. **Package a narrow `full` allowlist only:** Start with the narrow `full` target
   built from an explicit permitted-payload allowlist. Do **not** adopt raw optional
   source bundles or unreviewed extra images (such as `.venuesysout`).
3. **Run isolated offline static fixtures:** Execute in an authorized, offline browser
   harness with zero external network reachability. Record every requested asset URL,
   confirm zero unexpected endpoint traffic, verify canvas rendering, keyboard and
   pointer input delivery, one simple guest Lisp evaluation, clean guest exit, and
   isolated disposable state across a fresh reload.
4. **Separate persistence and multi-profile claims:** Test a second profile (`apps` or
   `lisp`), durable guest writeback, and cold reopen as independent test obligations—
   never infer them from `MEDLEY_PRELOAD_CACHE` or a normal guest exit.
5. **Complete a rights and data-boundary review:** Audit software, font, documentation,
   and third-party asset redistribution terms and external-connectivity boundaries
   before any deployment or publication.

## Explicit nonclaims

Until those qualification jobs are independently executed and recorded, this museum
makes **zero claims** about:

- whether pinned Medley `635f9f8f` + Maiko `9259716e` currently compile cleanly under
  any specific `emsdk` version;
- screen-dimension behavior (including 32-pixel width rounding), SDL2 pixel/palette
  parity, or visual equivalence against the museum's `1200 × 800` X11 `ldex`
  measurements ([Medley native interface style guide](interface-style-guide.md));
- keyboard/modifier mapping, pointer tracking, Asyncify timing, application
  availability, or persistence/resume parity with the museum's Linux X11 harness; or
- the current status, commit identity, or behavior of upstream `Medley Online` or
  `wasm.interlisp.org`.

## Sources

Last verified: 2026-12-13 (UTC).

- Pinned [Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57`][medley-repo]:
  [`installers/wasm/medley.html`][medley-html],
  [`installers/wasm/em_build.sh`][em-build],
  [2026-11-12 WASM import commit `be5db0f`][wasm-import], and
  [`scripts/release-make-tars.sh`][release-tars].
- Pinned [Maiko `9259716e9a797fefcdb59b6418b00f434c48dc40`][maiko-repo]:
  [`bin/makeright`][makeright],
  [`bin/makefile-emscripten.wasm_nl-wasm_nl`][maiko-wasm-mk],
  [`src/main.c`][maiko-main-c],
  [`.github/workflows/buildRelease.yml`][maiko-ci], and legacy
  [`src/lde.html`][maiko-lde-html].
- Distribution manifest (`A`):
  [Medley release `medley-261130-635f9f8f_260319-9259716e`][release] (18 release
  assets, zero WebAssembly/Emscripten packages).
- Project reports (`P`, unverified here for current deployment): Eleanor Young, Larry
  Masinter, Herb Jellinek, Eric Kaltman, and Abhik Hasnain,
  [*The Medley Interlisp Project: Reviving a Historical Software System*][ccece2025],
  IEEE CCECE 2025, p. 3 and refs. [9]/[10]; Interlisp Project,
  [Medley Online][medley-online] and [Project overview][il-project].
- Museum offline input-identity verifier (`A`, inert metadata preflight only):
  [`scripts/medley-browser-inputs.py`](../../scripts/medley-browser-inputs.py) and
  [`tests/test_medley_browser_inputs.py`](../../tests/test_medley_browser_inputs.py).
- Museum companions:
  [Historical Interlisp-D and maintained Medley VM profiles](historical-release-profiles.md),
  [Release inventory](release-inventory.md),
  [Booting and probing Medley in private Xvfb](runtime.md),
  [HelpSys and DInfo specification](help-reimplementation-specification.md),
  [Medley native interface style guide](interface-style-guide.md),
  [Maiko virtual-machine specification](virtual-machine-reimplementation-specification.md),
  and [Medley sysout specification](sysout-reimplementation-specification.md).

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[medley-repo]: https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57
[maiko-repo]: https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40
[medley-html]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/installers/wasm/medley.html#L10-L50
[em-build]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/installers/wasm/em_build.sh
[em-build-full]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/installers/wasm/em_build.sh#L274-L278
[wasm-import]: https://github.com/Interlisp/medley/commit/be5db0f84771a743e021a920e14db281bdadf880
[release-tars]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/scripts/release-make-tars.sh#L60-L75
[makeright]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/bin/makeright#L54-L87
[maiko-wasm-mk]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/bin/makefile-emscripten.wasm_nl-wasm_nl
[maiko-main-c]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/main.c#L700-L723
[maiko-ci]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/.github/workflows/buildRelease.yml#L486-L556
[maiko-lde-html]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/lde.html
[ccece2025]: https://interlisp.org/documentation/young-ccece2025.pdf
[medley-online]: https://interlisp.org/software/access-online/
[il-project]: https://interlisp.org/project/
