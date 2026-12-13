# Interlisp and Medley

**Medley** is the living continuation of Xerox PARC's Interlisp-D workstation
environment—a separate Lisp-machine lineage from MIT's CADR/LM-3 and Symbolics
Genera. Rather than emulating a physical Xerox D-machine, this exhibit runs one
pinned 64-bit Linux x86-64 release from the Interlisp Project:
[`medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e)
(Medley `635f9f8f` on the **Maiko** bytecode virtual machine `9259716e`).

By default, the launcher starts Maiko with `full.sysout`—a *sysout* is a saved
Lisp virtual-memory image, not a workstation disk image or the host emulator
binary—inside a rootless Bubblewrap sandbox. Medley keeps its own
[coverage and evidence register](coverage.md) and is not part of the museum's
CADR/LM-3 and Genera D01–D60 catalog.

## First-launch orientation

These commands run from the repository root on x86-64 Linux with unprivileged
user namespaces, Bubblewrap, Python 3.11+, and Xephyr over an outer X11 or
Xwayland display. See the [launcher guide](../../containers/medley/README.md)
for Debian-family and NixOS package sets, `--sysout lisp` / `--sysout apps`
options, and headless Xvfb automation.

1. **Fetch and verify the pinned release** (183,306,570 bytes; SHA-256
   `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`). The
   archive and extracted files stay under ignored `build/research/medley-dist/`:

   ```sh
   python3 containers/medley/fetch.py
   ```

2. **Open an isolated desktop window** titled **Medley (isolated)** (default
   `1200×800` drawing area inside a private Xephyr server; the host X socket is
   never mounted into the container):

   ```sh
   python3 containers/medley/desktop.py --state-dir build/research/medley-dist/desktop-state
   ```

   For automated or headless runs on a private Xvfb, use
   `scripts/medley-computer-use.py` or [`containers/medley/run.py`](../../containers/medley/run.py)
   directly.

3. **Talk to the Exec, then save and exit cleanly:**
   - A fresh `full.sysout` boot opens a desktop with **Exec (XCL)**, an
     interactive Common Lisp prompt. Left-click inside it and type an expression
     such as `(+ 19 23)`; in this Exec, the closing `)` submits the form
     immediately without pressing Return.
   - Evaluate `(IL:LOGOUT)` in the Exec to write a private `lisp.virtualmem`
     memory image and exit cleanly. Resume that saved image later with the same
     state directory:

     ```sh
     python3 containers/medley/desktop.py --state-dir build/research/medley-dist/desktop-state --resume
     ```

   - Closing the outer window, pressing Ctrl+C, or stopping the launcher from
     the host is **not** a guest save and discards unsaved Lisp memory. A fresh
     launch refuses to overwrite an existing `lisp.virtualmem` in the same
     state directory; pass `--resume` or choose a new `--state-dir`.
   - CADR and Genera keystrokes do not apply here. Inside the single host X
     window, Medley manages its own windows and menus—right-clicking the
     background and clicking window title bars open different Interlisp menus.

## Choose a pathway

- **Run and configure Medley:** Follow the
  [launcher guide](../../containers/medley/README.md) for dependencies, desktop
  and headless Xvfb workflows, Bubblewrap namespace boundaries, and
  [`containers/medley/run.py`](../../containers/medley/run.py).
- **Try a short guided exercise:** Follow
  [A first session in Medley Interlisp](../tour/medley/guided-session.md) to
  define a small exhibit-label function in `Exec (XCL)`, call it, and reuse the
  result without writing files. It is a starting exercise, not a full
  application atlas.
- **Understand the architecture and lineage:** Read
  [From Xerox Interlisp-D workstations to Medley on Maiko](history-and-architecture.md)
  to separate D-machine hardware from releases (Koto, Lyric, Medley), trace the
  Maiko and language layers, and see why Medley's native Interlisp-D window
  system is not CLIM.
- **See what software ships where:** Use the
  [software guide](software.md) to separate what boots in `lisp.sysout`
  (SEdit), `full.sysout` (TEdit, FileBrowser, Grapher, MasterScope, HelpSys),
  and `apps.sysout` (Rooms, NoteCards, CLOS) from loadable libraries and
  external packages such as LOOPS. Inclusion in the guide does not by itself
  establish that a program runs in this release.
- **Trace keyboard, mouse, and menus:** Read
  [Medley input, window dispatch, and menu selection](input-and-windows.md) for
  how Maiko maps X11 keys once at startup, queues device state, and lets
  Interlisp route keyboard TTY ownership and pointer menus.
- **Check what the museum ran:** See [runtime evidence](runtime.md) for the
  isolated Xvfb boot, XCL evaluation, `(IL:LOGOUT)` persistence, and host-stop
  observations, and the
  [curated Medley screenshots](../assets/medley-screenshots/index.md) for
  fair-use provenance and capture hashes (excluded from repository-wide
  licenses).
- **Check coverage and limits:** Read the
  [coverage and evidence register](coverage.md) for what this collection
  establishes and what remains untested.

## Study the release artifacts

- [Release inventory](release-inventory.md) catalogs all 2,959 regular files
  and seven symbolic links shipped on disk—three release sysouts, an internal
  starter image, 310 display font files, and the bundled NoteCards tree—distinct
  from what boots by default or lives in separate historical repositories.
- [Display fonts](display-fonts.md) inspects the 310 shipped display-font
  containers (306 version 2 and four version 1) and their direct, indirect, and
  missing-character fallback (*slug*) dispatch without extracting glyphs.
- [Online help](online-help.md) explains how HelpSys links the Interlisp-D
  Reference Manual hash index (`IRM.HASHFILE`), `IRM.DINFOGRAPH`, and TEdit
  files, with a bounded offline inspection of the index buckets.

## Reimplement a layer

Each specification below targets the pinned Linux x86-64 release and declares
its own compatibility profile, exclusions, and remaining test obligations:

- [Sysout reimplementation specification](sysout-reimplementation-specification.md)
  covers the interface page, file-to-virtual page map, and Maiko 3.51 loading
  order for the three shipped sysouts.
- [Host files reimplementation specification](host-files-reimplementation-specification.md)
  covers `{UNIX}` versus `{DSK}` pathname conversion, version recognition, and
  local regular-file open and mutation semantics.
- [Virtual machine reimplementation specification](virtual-machine-reimplementation-specification.md)
  covers 70 Maiko `RELEASE=351` bytecodes for operand-stack operations,
  small-integer arithmetic, branches, and pre-service fallback handoff.
- [XCL evaluation reimplementation specification](xcl-evaluation-reimplementation-specification.md)
  covers top-level evaluation and `+`/`*`/`/` history semantics for an
  already-read ordinary form in `Exec (XCL)`, not the window system or VM
  instructions.

## Outside this release

See [Medley in the museum](../lisp-machine-preservation-web.md#medley-in-the-museum)
in the preservation web for the trail from archived Xerox PARC pages and
separate historical artifacts—such as the Grammar Writer's Workbench
`lfg.sysout` image—to the modern Interlisp Project repositories.
