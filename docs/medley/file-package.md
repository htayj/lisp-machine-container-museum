---
type: Runtime Evidence
title: Saving Lisp definitions with Medley's File Package
description: A private two-process test of filing, writing, and restoring a live Common Lisp definition with the native Interlisp File Package.
tags: [medley, interlisp, file-package, runtime-evidence]
timestamp: 2026-12-13T05:45:00Z
---

# Saving Lisp definitions with Medley's File Package

In Medley, a Lisp function can live and run in memory without belonging to any source file on disk. Interlisp's **File Package** is the native mechanism that tracks which in-memory definitions belong to which source files, writes symbolic source files from live definitions, and re-registers those files when another Lisp image loads them.

In a two-process runtime test on the pinned Linux x86-64 [Medley `full.sysout` release][release], `ADDTOFILE` attached a synthetic Common Lisp function to a new scratch file root so `WHEREIS` found it **before any file existed on disk**. `MAKEFILE` then wrote a 581-byte native symbolic source file (`MUSEUMFP29`), and `IL:LOAD` in a separate, independently booted `full.sysout` process restored both the callable function and its File Package membership. Only that 581-byte source file crossed between the two processes; no saved memory image (*sysout*) was transferred or resumed.

That separates the File Package from the other persistence paths documented in this collection:

| Mechanism | What it saves or updates | Target | Documented in |
| --- | --- | --- | --- |
| **SEdit Done (`Ctrl+X`)** | Installs an edited Lisp definition in the running image | Live guest Lisp memory | [SEdit and TEdit workflows](editor-workflows.md) |
| **File Package `MAKEFILE` + `IL:LOAD`** | Serializes selected typed Lisp definitions to symbolic source and reloads them with file membership | Native symbolic source file (e.g., `MUSEUMFP29`) | This page |
| **TEdit Put + Get** | Serializes and reopens a formatted document (does not install Lisp definitions) | Native `.tedit` document file | [SEdit and TEdit workflows](editor-workflows.md) |
| **`(IL:LOGOUT)` + `--resume`** | Saves and resumes the entire Lisp virtual-memory state | Private `lisp.virtualmem` image | [Runtime evidence](runtime.md) |

This page records a bounded workflow observation in the pinned `full.sysout` profile, not a complete specification or input-binding inventory for every File Package entry point.

## File the definition, then write it

**Runtime observation (2026-12-13 UTC).** Start a fresh packaged `full.sysout` in a private [Medley Xvfb computer-use harness](runtime.md) session. On boot, the top-edge Who-Line showed `Pkg XCL-USER:`, `Rdtbl XCL`, `Tty EXEC`, and `Dir <state> on {DSK}`. That connected directory matters: in this harness, `<state>` is private generation scratch, and a bare File Package root writes there. Do not run this sequence in a user workspace or reuse a file root that is already managed.

Enter each parenthesized form separately in **Exec (XCL)** without pressing `Return`; in this Exec, the closing `)` that balances a top-level list submits the form automatically. Bracketed numbers below identify host XTEST input intents in the writer's action journal, not independent proof of guest acceptance.

1. **Define, call, and query an unfiled function.** Evaluate the three forms below ([writer intents 1, 3, 5]). `DEFUN` returned `MUSEUM-FILEPKG-WITNESS`, calling it on `8` returned `141`, and `WHEREIS` returned `NIL` because the live definition was not yet associated with any file.

   ```lisp
   (defun museum-filepkg-witness (x) (+ (* x 17) 5))
   (museum-filepkg-witness 8)
   (il:whereis (quote museum-filepkg-witness) (quote il:functions))
   ```

2. **Register the function in memory.** Assign the function to a new scratch file root ([writer intent 7]). Exec prompted `create new file MUSEUMFP29 ?`. Press `y` once without `Return` ([writer intent 9]); Exec echoed `yes` and returned `IL:MUSEUMFP29`. Repeating `WHEREIS` ([writer intent 11]) now returned `(IL:MUSEUMFP29)`, yet host inspection of the private scratch directory showed it was **still empty**. Here, "create new file" meant creating the in-image file record and command list (`MUSEUMFP29COMS`), not writing bytes to disk.

   ```lisp
   (il:addtofile (quote museum-filepkg-witness) (quote il:functions) (quote il::museumfp29))
   (il:whereis (quote museum-filepkg-witness) (quote il:functions))
   ```

3. **Write the symbolic source file.** `MAKEFILE` expects the quoted File Package root symbol, not a pathname string. A control call with `(il:makefile "{UNIX}<state>MUSEUMFP29")` ([writer intent 13]) printed `"{UNIX}<state>MUSEUMFP29" is not a SYMBOL.` and wrote nothing. Calling `MAKEFILE` with the quoted root symbol ([writer intent 15]) returned `IL:|{DSK}<state>MUSEUMFP29.;1|`, and the host scratch directory gained `MUSEUMFP29`. Do not carry TEdit's pathname prompt or `LOAD`'s string-pathname convention into `MAKEFILE`.

   ```lisp
   (il:makefile (quote il::museumfp29))
   ```

**Artifact inspection (distinct from screen observation).** Host inspection of the resulting 581-byte `MUSEUMFP29` file (SHA-256 `412d3a20c7ccbd8a6e75ce7fc14b0589e39c7631be06085ab1f13c10f13efd4b`) shows native symbolic source with read and load metadata—not compiled bytecode and not a sysout. It opens with `(DEFINE-FILE-INFO :PACKAGE "INTERLISP" :READTABLE "INTERLISP" :BASE 10)`, followed by a `FILECREATED` header (`"13-Dec-2026 05:09:41"`, `{DSK}<state>MUSEUMFP29.;1`, and `:CHANGES-TO (VARS MUSEUMFP29COMS) (FUNCTIONS XCL-USER::MUSEUM-FILEPKG-WITNESS)`), a `PRETTYCOMPRINT` form, `(RPAQQ MUSEUMFP29COMS ((FUNCTIONS XCL-USER::MUSEUM-FILEPKG-WITNESS)))`, a package-qualified `(CL:DEFUN XCL-USER::MUSEUM-FILEPKG-WITNESS (XCL-USER::X) (+ (CL:* XCL-USER::X 17) 5))`, a `(DECLARE%: DONTCOPY (FILEMAP ...))` index, Interlisp printer-font control bytes (`0x06` sequences), and a terminating `STOP` atom. Notably, the file's `INTERLISP` reader header did not relocate the definition into the `IL` package: the written form preserved its `XCL-USER` symbol qualification.

## Restore from the source file alone

**Runtime observation.** Start a second, independent harness session from the same read-only packaged `full.sysout`. In the recorded test, the reader session was already booted with an empty private scratch directory while the writer ran.

1. **Establish a clean baseline.** Evaluate the first check below in the reader's **Exec (XCL)** ([reader intent 1]). It returned `(NIL NIL)`, confirming that neither a function binding for `MUSEUM-FILEPKG-WITNESS` nor a File Package record for it existed in the fresh image.
2. **Transfer only the source file.** After the writer exited, copy **only** the synthetic `MUSEUMFP29` leaf into the reader's private scratch directory and verify that both copies share the exact SHA-256 digest (`412d3a20c7ccbd8a6e75ce7fc14b0589e39c7631be06085ab1f13c10f13efd4b`). Share no sysout, `lisp.virtualmem`, or other state.
3. **Load and verify.** Evaluate `IL:LOAD` ([reader intent 3]) and then the three-part check ([reader intent 5]), entering each form on a single line (the harness `type` command rejects embedded newlines):

```lisp
(list (fboundp (quote museum-filepkg-witness)) (il:whereis (quote museum-filepkg-witness) (quote il:functions)))
(il:load "{DSK}<state>MUSEUMFP29.;1")
(list (fboundp (quote museum-filepkg-witness)) (il:whereis (quote museum-filepkg-witness) (quote il:functions)) (museum-filepkg-witness 8))
```

`IL:LOAD` printed `{DSK}<state>MUSEUMFP29.;1`, `File created 13-Dec-2026 05:09:41` (guest clock in UTC), and `MUSEUMFP29COMS`, returning `IL:|{DSK}<state>MUSEUMFP29.;1|`. The final check returned `(T (IL:MUSEUMFP29) 141)`: the function was bound, callable with the expected result, and registered with `MUSEUMFP29` in the File Package without calling `ADDTOFILE` again.

![Reader Exec transcript showing NIL NIL before IL:LOAD and T, IL:MUSEUMFP29 membership, and 141 after loading.](../assets/medley-screenshots/file-package-cold-load.png)

*Runtime observation, pinned `full.sysout` (2026-12-13 UTC): the fresh reader's transcript shows `(NIL NIL)` before `IL:LOAD` and `(T (IL:MUSEUMFP29) 141)` afterward. The separate process and byte-identical source transfer are established by the run and artifact records, not this image. Medley interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and respective rights holders. Reproduced for scholarship under U.S. fair use per the [capture-specific rights review](../screenshot-publication-rights-review.md#medley-file-package-cold-load); see [capture provenance](../assets/medley-screenshots/index.md#file-package-cold-load). No affiliation or endorsement is implied, and this PNG is excluded from repository-wide software and content licenses.*

Use `IL:LOAD` only on your own known scratch artifact: it evaluates Lisp forms from the file rather than passively inspecting text.

## How the manual, source, and UI substrate align

Keeping historical manuals, pinned Medley `635f9f8f` source, and runtime behavior distinct explains each step observed above and highlights one nuance where the modern implementation extends the historical manual:

- **Typed membership lives in file commands, not on disk.** Xerox's [*Interlisp-D Reference Manual*, chapter 17][manual] (pp. 17.13, 17.43) defines `WHEREIS` as scanning file-management commands and `ADDTOFILE` as adding a typed name to those commands. In pinned source, [`ADDTOFILE` and `WHATIS`][addtofile] create or update the file's command list and add an unregistered file root to `FILELST`, while [`WHEREIS`][whereis] scans those commands and returns the file root rather than the versioned pathname printed by `MAKEFILE`. Where the historical manual gives `FNS` as `WHEREIS`'s default type, the pinned implementation searches both `FNS` and `FUNCTIONS` when `TYPE` is `NIL`, and can optionally consult the XCL file index when `FILES` is `T`. The live probe passed `(quote il:functions)` explicitly and did not request that index.
- **Writing is separate from filing.** The manual (pp. 17.9–17.10) describes `MAKEFILE` writing whatever the file commands specify, with optional compilation and listing. In pinned source, [`MAKEFILE`][make-start] resolves the in-memory command list and its [write path][make-write] delegates formatting to `PRETTYDEF` before handling optional compilation or listing. This test passed no extra options.
- **Loading evaluates forms and registers the file.** The manual (p. 17.5) describes `LOAD` evaluating expressions until the end marker. In pinned source, [`LOAD`][load] opens the file and delegates to `\LOAD-STREAM`; the [evaluation and termination loop][load-stream] evaluates top-level forms until `STOP` (or `NIL`) and invokes `ADDFILE` for a normal File Package load. That `ADDFILE` step explains why `WHEREIS` immediately reported `(IL:MUSEUMFP29)` in the reader without repeating `ADDTOFILE`.
- **UI substrate and input path (native Interlisp, not CLIM).** This entire workflow ran in Medley's native `Exec (XCL)` command window rather than a separate File Package GUI application or a CLIM frame. [Exec's display reader][exec-read] calls native `TTYIN`, whose [`ENDREAD?`][ttyin-end] predicate can terminate a read as soon as a closing parenthesis balances a sole top-level list. The `create new file MUSEUMFP29 ?` confirmation uses [`ASKUSER`'s native terminal reader][askuser] and its [default `Y`/`N` key list][ask-keys], which accepted a single `y` without `Return` and echoed `yes`. No mouse click or File Package menu gesture was required in this keyboard-only path. On the host, Maiko's [X11 bitmap transfer (`clipping_Xbitblt`)][maiko-display] renders the guest screen into one X11 client window.

## Runtime provenance, shutdown, and limits

Last verified: 2026-12-13 UTC. Both runs used the [Medley computer-use harness](../../scripts/medley-computer-use.py) (schema 2, `sysout=full`, `sysout_evidence=verified-launch-plan`) and the pinned Linux x86-64 [Medley release][release] (Medley `635f9f8fa16766529d24b1d09987369b2bdfcc57`, [Maiko `9259716e9a797fefcdb59b6418b00f434c48dc40`][maiko]). Both launch plans invoked Bubblewrap `0.12.0` with separate user, mount, PID, IPC, network, and UTS namespaces, the extracted release mounted read-only, and per-generation writable `/state` (launch-plan evidence; this probe did not independently trace kernel namespace calls). Host environment: Linux `7.3.0` x86-64, Python `3.14.8`, Xorg Xvfb `21.1.24` (`1280 × 960 × 24`, MIT-SHM not advertised, XTEST advertised, cookieless connections rejected, no TCP listener requested), `xdotool` `4.20260303.1`, `xdpyinfo` `1.4.0`, and ImageMagick `7.1.2-35`. Each run targeted its own `Medley` X11 client window (window ID `2097153`, `1222 × 822` at `(0,0)`, screen `0`).

**Mid-run harness revision and input note.** Both sessions launched with `medley-computer-use.py` SHA-256 `2a4656443df06a5116a903d1ff093493bb4dff69edca99203e0ebf16748bbbce` (`40,320` bytes), [`containers/medley/run.py`](../../containers/medley/run.py) SHA-256 `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`, and `fetch.py` SHA-256 `2ec9f5237d5dea21891c48e1f51ee8e5c1f7d53615457791f7ae2b268d385358`. The working copy of `medley-computer-use.py` changed to SHA-256 `98e925e2b11060686683a2f20b2f5d6894d75cfe282cf023f39b3dfd836629e1` (`44,433` bytes) after writer intent `13`, before capture `0005-makefile.png` and writer intent `15` (and before any reader input or capture): writer intents `1`–`13` and captures `0001`–`0004` used `2a465644...`, while captures `0005`–`0006`, writer intents `15`–`17`, and all reader inputs and captures used `98e925e2...`. Every guest input and capture still went through the harness. An initial mouse-position call was rejected during harness argument validation and dispatched no input; the boot Exec TTY already accepted keyboard input.

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` | 183306570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `full.sysout` (unchanged after both runs) | 11510272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| Maiko `ldex` | 1285520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| `MEDLEYDIR-INIT.LCOM` | 2489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |
| Synthetic `MUSEUMFP29` (both copies verified after shutdown) | 581 | `412d3a20c7ccbd8a6e75ce7fc14b0589e39c7631be06085ab1f13c10f13efd4b` |

- **Writer session:** `med-filepkg-t29-writer`, generation `000001-83f0e66e67c0` (`2026-12-13T05:08:36.929Z`–`05:09:57.025Z`). `(il:logout)` ([intent 17], 9 intents / 9 `dispatched` outcomes across sequences `1`–`18`) preceded shutdown. Final `run.json` SHA-256: `a5a13e3680c46b4b6cd4d18f43d5b2c119d73c5badb5dbd038f138a1831ba22e`; `actions.jsonl` SHA-256: `b9144e9f9c26cb961d03747604270cbfab8fc61c584d5d664c605e246d6308fc`. Its unused private `lisp.virtualmem` was `11,549,696` bytes, SHA-256 `2fcea66672bb0bcc451e2a9a49dc52da25d059b990c89b5b207944b1598dd05e`.
- **Reader session:** `med-filepkg-t29-reader`, generation `000001-7be7ea54bf2b` (`2026-12-13T05:08:36.928Z`–`05:10:11.336Z`). `(il:logout)` ([intent 7], 4 intents / 4 `dispatched` outcomes across sequences `1`–`8`) preceded shutdown. Final `run.json` SHA-256: `fd4c3287203cce833292003e3047d2031a27fb8730ee156aaf3c825fa8448df9`; `actions.jsonl` SHA-256: `9ebe376b7772fd62434c265b450a6c1e74b688a19ad05fab148ff217c50e02cb`. Its unused private `lisp.virtualmem` was `11,548,672` bytes, SHA-256 `031385c780f486e1c8bf12830fa3c29b28f8be27a1ccba2dd2818a53867c69df`.
- **Shutdown boundary:** In each session, `wait` recorded `termination_reason=launcher_exited`, `guest_exit.kind=natural_wrapper_exit`, `direct_status_observed=false`, launcher return code `0`, Xvfb return code `0` after teardown `SIGTERM`, `forced_stop=false`, `wrapper_kill_escalated=false`, `state_may_be_incomplete=false`, `guest_save_verified=null`, and `guest_persistence_verified=false`. Subsequent `stop` calls confirmed both sessions were already stopped. The harness did not directly observe Maiko's exit status or independently verify either private `lisp.virtualmem` as a resumable checkpoint.

**Screenshot publication status:** Only the reviewed reader transcript excerpt (`file-package-cold-load.png`, cropped from `0003-restored.png`) above is published under [the screenshot publication rights review](../screenshot-publication-rights-review.md#medley-file-package-cold-load); all six raw Xvfb captures and their sidecars remain unpublished in ignored harness session trees, and any additional writer or reader capture requires its own per-image review. Stills witness discrete on-screen responses, not key timing, and cannot by themselves establish directory emptiness, byte identity of `MUSEUMFP29`, or process independence—those conclusions rely on host scratch inspection and the session run records. Local witness provenance (`1222 × 822`, decoded row-major RGB8 pixel hashes without alpha):

| Session / last input intent | Local capture (unpublished) | Bytes | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | --- | ---: | --- | --- |
| Writer / 5 | `0001-before-filing.png` | 5943 | `f6f63426e20b40652a3177a7f1034613d80f8a61314e666108add770fc6b6915` | `6280d72504343b62900716b3d15efe31b904d0cd5ff0ea1d1169ccccb2bd381a` |
| Writer / 7 | `0002-create-prompt.png` | 6556 | `1a8c144d660209070e138ca59b9f2d5deca9016d78b34ecfd5a0a56e4ca5e777` | `5cc8f38be1ad4664d40c1d45f8f8339e0a17e79ef6e369f8246f441625871f63` |
| Writer / 11 | `0004-filed-not-written.png` | 6254 | `b3ea5170153c8fdd819ebf1ce05eeab18c1ba24602326a5508358af2e0acec78` | `2ef2879513a6c7fc9ecc0fce2f88a601e531d88e8ca9449e408e2fe133d758eb` |
| Writer / 15 | `0006-source-written.png` | 6480 | `ec1d15a5742e3734cf7537c623a45b096d20a0a2cc2d67bba68c21e4185a6da6` | `f0a33b39c00d7c152c311bb8f13c8fdb94ff697fdade7b8938631f740542ebe9` |
| Reader / 1 | `0001-no-definition.png` | 5565 | `8e9180e2291eda3651b1d79c7cba7d875cb8dd6bb6204843c585eabb141fd17a` | `bbd2248c29fd0808702f058ffffbcafe7141fff5910a2ecc0a9cd8bad0f01082` |
| Reader / 5 | `0003-restored.png` | 6192 | `1f4e961a142bb2cc6eacde4cc84d63a673edd641e494f0cabeca19d1803db176` | `a4d939d201613e7191fb736450edf17778efbbea1e13aedd75c8137cea965ef1` |

**Scope and open questions.** This test establishes a first write of one synthetic Common Lisp function and an explicit full load into a separately booted `full.sysout` process. Untested here: remaking an already-written file after edits, conflict handling, partial or selective loads (`LOADFNS` / `LOADVARS`), other File Package definition types (`FNS`, `VARS`, `RECORDS`, `MACROS`, `STRUCTURES`), `MAKEFILE` compilation or listing options, a combined SEdit-edit-to-`MAKEFILE` sequence, `lisp.sysout` or `apps.sysout` behavior, and historical Xerox Interlisp-D releases.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[maiko]: https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40
[maiko-display]: https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/xbbt.c#L29-L83
[manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/medley-irm/17-FILEPACKAGE.TEDIT
[exec-read]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L636-L657
[ttyin-end]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/TTYIN#L2091-L2116
[askuser]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/ASKUSER#L33-L63
[ask-keys]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/ASKUSER#L824-L825
[addtofile]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FILEPKG#L1800-L1848
[whereis]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FILEPKG#L1072-L1101
[make-start]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FILEPKG#L435-L464
[make-write]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/FILEPKG#L571-L613
[load]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/BOOTSTRAP#L341-L364
[load-stream]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/BOOTSTRAP#L468-L529
