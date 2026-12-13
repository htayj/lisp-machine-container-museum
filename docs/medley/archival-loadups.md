---
type: Artifact Analysis
title: "Four February 2021 Medley Git loadups: inert metadata and comparison"
description: Offline authentication and inert IFPAGE/FPTOVP header analysis of four February 2021 Interlisp/medley Git sysout blobs (lisp, full, xlisp, xfull35) compared against vintage Venue and maintained 2026 Medley loadups without booting or redistributing payloads.
tags: [medley, sysout, preservation, archives, metadata]
timestamp: 2026-12-13T08:47:00Z
---

# Four February 2021 Medley Git loadups: inert metadata and comparison

**Four binary `.sysout` blobs recorded in `Interlisp/medley`'s February 14, 2021 commit (`4e5f0be`)—`lisp.sysout`, `full.sysout`, `xlisp.sysout`, and `xfull35.sysout`—have now been authenticated byte for byte against their pinned Git blob SHA-1 identities and inspected inertly as `maiko-release-351` headers.** None is byte-identical to either preserved Venue comparison image (`internal/venuesysouts/{lisp,full}.venuesysout`) or to any of the four maintained 2026 distribution sysouts.

These four files are authenticated to the **February 14, 2021 upstream Git tree**, **not** authenticated as commercial-period 1985–1992 Xerox, Envos, or Venue releases—nor does the Git commit date establish when their bytes were built. No image was booted, executed, or redistributed: raw binary payloads remain strictly local and untracked, and this page records reproducible metadata only. For the broader historical taxonomy and negative commercial-period archive scope, see [Historical Interlisp-D and maintained Medley VM profiles](historical-release-profiles.md#vintage-venue-comparison-sysouts-a-s).

## Upstream Git identity and bounded verification

The pinned public source tree is [`Interlisp/medley` commit `4e5f0beafbeb9a7ec2ebc06a2c763bd41f74dac6` (`loadups/`)][feb2021-tree], subtree `8f40f1d10d3da2d047310315525cc56d769ab715`, dated `2021-02-14` (`-08:00`), where all four entries are mode `100644` blobs. Two weeks later, the [March 2, 2021 commit `8989d55080be0379c97e85e9f90f59c12983120b`][mar2021-del] deleted those exact `xlisp.sysout` and `xfull35.sysout` blob IDs (verified offline with read-only `git diff-tree --raw` against its parent).

| Tree basename (`4e5f0be:loadups/`) | Bytes | Verified Git blob SHA-1 | Measured SHA-256 |
| --- | ---: | --- | --- |
| `lisp.sysout` | 8,241,152 | `a246472c8eb6f959ae7ce4aca80763638f4c2f4e` | `6e36d89c5e500cfe8d7b12909349a8c4e21ceb087773c9131c0fd47088868ac4` |
| `full.sysout` | 10,059,776 | `c237f85f54725052dcca722de86410a199027008` | `8325eb809476fef1373f7bb25a4f9cbc991493b54599533c035e211a7004dffe` |
| `xlisp.sysout` | 9,332,736 | `cb85ef643c8a986f20966e71142177a62ebef5a4` | `c1de97c1ba8786d9b80213250b38cea69f01e460c58feed680a4c9c572f6ab82` |
| `xfull35.sysout` | 11,180,032 | `5304413d7c4d44654e57ffd080380a3e96c21328` | `f44bdee7f919f19c0569d832168ddf66a4b089367e1d0e122ffe96b6a8a253de` |

Because a Git blob SHA-1 hashes `blob <decimal-byte-count><NUL>` followed by the file bytes, an exact blob-ID match also binds the byte length encoded in Git's object identity; the SHA-256 digests and exact byte counts above were measured directly and reproduced by the sysout inspector. In the museum's partial local clone (`GIT_NO_LAZY_FETCH=1`), `git cat-file -s` could not resolve these four objects either before or after acquisition—the verified bytes live only in the local ignored research cache, not in the partial Git object store and not in tracked repository history.

**Bounded acquisition record (2026-12-13 UTC, recorded from the acquisition run and not independently repeated offline):** Exactly four unauthenticated HTTPS `GET` requests were issued against `raw.githubusercontent.com/Interlisp/medley/4e5f0beafbeb9a7ec2ebc06a2c763bd41f74dac6/loadups/<file>` using `curl 8.22.0` (`env -i`, config disabled, `--proto '=https'`, `--noproxy '*'`, no redirects or retries, 5 s connect / 25 s total timeout, 32 MiB size cap, `umask 077`). Each temporary `.part` file was promoted only after HTTP `200` and exact Git blob SHA-1 verification. Public GitHub access is **not** a redistribution license determination; no binary payload is committed or uploaded here.

## Inert header analysis: two distinct 2021 pairs

All four verified files were inspected offline without booting using [`scripts/inspect-medley-sysout.py`](../../scripts/inspect-medley-sysout.py) (SHA-256 `9a360c7726df541d95e390840eabc43a251c4c60d7d66fc2f756ca922c942292`, Python `3.14.8`; format rules in the [sysout specification](sysout-reimplementation-specification.md)). Every image passed as a `maiko-release-351` structural match with identical baseline header invariants: effective VM size `64` MiB (`131,072` 512-byte pages), saved `process_size = 64`, `key = 5603` (`0x15e3`), `machinetype = 3` (`\MAIKO`), `minbversion = 11008`, `bversion = 0`, `storagefullstate = 0`, `dllastvmempage = 131071`, `fptovpstart = 1023`, and `max_virtual_page = 32767`.

Beneath those shared `RELEASE=351` invariants, the four 2021 files split cleanly into two distinct header pairs:

| Image (`4e5f0be`) | `lversion` | `minrversion` | `rversion` | File pages | Skipped `FPTOVP` entries | `ndirtypages` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `lisp.sysout` | 39424 | 5682 | 12174 | 16,096 | 2 | 8,458 |
| `full.sysout` | 39424 | 5682 | 12174 | 19,648 | 2 | 8,458 |
| `xlisp.sysout` | 35010 | 35010 | 12164 | 18,228 | 299 | 9,028 |
| `xfull35.sysout` | 35010 | 35010 | 12164 | 21,836 | 299 | 9,028 |

Two structural contrasts stand out—strictly as header facts, not proofs of derivation, build date, or bootability:

- **2021 `lisp`/`full` versus maintained 2026 sysouts:** The 2021 `lisp.sysout` and `full.sysout` pair shares `lversion = 39424`, `minrversion = 5682`, and `process_size = 64` with the maintained 2026 distribution images, but records a lower `rversion = 12174` (versus `14040` in the maintained release loadups and `13761` in build-only `starter.sysout`).
- **2021 `xlisp`/`xfull35` versus vintage Venue comparison sysouts:** The 2021 `xlisp.sysout` and `xfull35.sysout` pair shares `lversion = minrversion = 35010` with the preserved Venue comparison images (`internal/venuesysouts/{lisp,full}.venuesysout`), but differs in `rversion` (`12164` versus Venue `4484`/`5266`) and saved `process_size` (`64` versus Venue `0`).

Passing `inspect-medley-sysout.py` establishes bounded `IFPAGE`/`FPTOVP` structural parsing only; it does **not** establish Maiko runtime admission, memory safety, or interactive bootability.

## Comparison against Venue and maintained 2026 images

All six comparison sysouts below were rehashed offline (Git `2.56.0` with `GIT_NO_LAZY_FETCH=1`; tarball members hashed directly from the pinned `183,306,570`-byte archive `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz`, SHA-256 `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`, without extracting to disk; see [release inventory](release-inventory.md#saved-images-and-selected-artifact-identities)):

| Known comparison image | Bytes | SHA-256 | Header baseline (`historical-release-profiles.md`) |
| --- | ---: | --- | --- |
| Venue `lisp.venuesysout` | 8,862,208 | `5aa7f321c612d58de5dd339673c972134c6a9ce2f6dd72dedcc8413bf81498a4` | `lversion=minrversion=35010`, `rversion=4484`, `process_size=0` |
| Venue `full.venuesysout` | 11,501,056 | `ee96a909415802672789aa0a51527785acd98a514a5058d7173591d15f0d2f29` | `lversion=minrversion=35010`, `rversion=5266`, `process_size=0` |
| Maintained `lisp.sysout` | 9,193,472 | `280a4a3bde7c146f392f0726c940747711f4b8aae81816262d9a89604a060f90` | `lversion=39424`, `minrversion=5682`, `rversion=14040`, `process_size=64` |
| Maintained `full.sysout` | 11,510,272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` | `lversion=39424`, `minrversion=5682`, `rversion=14040`, `process_size=64` |
| Maintained `apps.sysout` | 13,567,488 | `ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7` | `lversion=39424`, `minrversion=5682`, `rversion=14040`, `process_size=64` |
| Maintained build-only `starter.sysout` | 9,274,368 | `40d99fe7c955fe0e8dd0f6c7d3488f377ec13d69c3ed7d9a29640a7ca348b296` | `lversion=39424`, `minrversion=5682`, `rversion=13761`, `process_size=64` |

The two Venue Git blob IDs (`44901faaf0ffa3331ee93bd99300b07e763b6916` and `055d3bff8b9e7d355a2c9a27491abe7744e52d42`) match identically at both [November 2020 `e9a80b1` (`loadups/`)][venue-import] and [maintained `635f9f8f` (`internal/venuesysouts/`)][venue-dir]; neither overlaps any of the four February 2021 blob IDs.

## Offline verification and opt-in inert test

With the pinned local partial clone, pinned release archive, and locally retained four-file directory in place (offline with `GIT_NO_LAZY_FETCH=1`, no network, and no guest execution), all ten comparison digests—the four February 2021 blobs, the two pinned Venue blobs, and the four streamed maintained archive members—were independently verified offline as distinct via `git hash-object --no-filters`, `git ls-tree`, `sha256sum`, `tar -xOzf`, and `python3 scripts/inspect-medley-sysout.py`.

The opt-in inert regression test ([`tests/test_medley_archival_loadups.py`](../../tests/test_medley_archival_loadups.py), SHA-256 `07e1e444a34c69402cb757a59d1788f21173f2bf0dddc6ea0adf62a0c1ba2305`) skips cleanly when `MEDLEY_ARCHIVAL_LOADUPS_ROOT` is unset, fails on an invalid or missing directory, and—when pointed at the local four-file directory—verifies exact regular-file lengths, Git blob SHA-1 OIDs, raw SHA-256 digests, and `inspect-medley-sysout.py` `IFPAGE`/profile fields for all four images without fetching, writing, or executing them:

```sh
MEDLEY_ARCHIVAL_LOADUPS_ROOT="<local-four-file-dir>" \
  python3 -m unittest discover -v -s tests -p test_medley_archival_loadups.py
```

## Boundaries

- **Not authenticated to commercial-period releases:** None of the four February 2021 Git blobs is authenticated as a 1985–1992 commercial Xerox Koto, Lyric, Medley 1.x, or Venue Medley 2.0/2.01 system image; negative archive scope for commercial-period sysouts remains unchanged ([historical release profiles](historical-release-profiles.md#negative-archive-scope-a-p)).
- **No build-date or derivation claim:** Git commit `4e5f0be` (`2021-02-14`) dates repository inclusion, not when any image's bytes were built. Shared `lversion`/`minrversion` values do not prove lineage or equivalence.
- **Inert inspection only:** No image was booted under Maiko or any D-machine emulator, no Lisp heap objects or symbols were extracted, and no binary payload or screenshot is published.

Last verified: 2026-12-13 (UTC).

[feb2021-tree]: https://github.com/Interlisp/medley/tree/4e5f0beafbeb9a7ec2ebc06a2c763bd41f74dac6/loadups
[mar2021-del]: https://github.com/Interlisp/medley/commit/8989d55080be0379c97e85e9f90f59c12983120b
[venue-import]: https://github.com/Interlisp/medley/commit/e9a80b11443e3fdc0c7d208a7d1c3bacdc63a72a
[venue-dir]: https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57/internal/venuesysouts
