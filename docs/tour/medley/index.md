# Medley Interlisp tour

Begin with [**A first session in Medley Interlisp**](guided-session.md). It is the
primary hands-on tour: a linear user story in which you evaluate and reuse a live Lisp
value in **Exec (XCL)**, practice Medley's hold-and-release **Background menu** gesture,
edit and commit a live function in **SEdit**, save and reopen a native document in
**TEdit**, refresh a disposable directory in **FileBrowser**, hand a live nested value
back to the Exec with **Inspector**, mark a node in **Grapher**, and finish by saving
virtual memory cleanly with `(IL:LOGOUT)` and resuming it later.

The tour uses one pinned Interlisp Project release for Linux x86-64:
[`medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e)
(Medley `635f9f8f`, Maiko `9259716e`), booted from the packaged read-only `full.sysout`
inside the museum's rootless Bubblewrap sandbox—interactively in a nested `Xephyr`
window via [`containers/medley/desktop.py`](../../../containers/medley/desktop.py),
headlessly per stop in private `Xvfb` via
[`scripts/medley-computer-use.py`](../../../scripts/medley-computer-use.py), or
continuously across Stops 1–7 and `(IL:LOGOUT)` in one fresh generation via
[`scripts/medley-tour.py`](../../../scripts/medley-tour.py). *Maiko* is the virtual
machine that runs Medley on modern hosts; a *sysout* is a saved Lisp memory image.
The reviewed stills, action-boundary clips, and per-stop dossiers come from separate
cold-launched sessions, distinct from the continuous single-generation replay
(`med-tour-t149-verify`); resuming a saved `lisp.virtualmem` requires a separate boot
via `desktop.py --resume` or `containers/medley/run.py --resume`.

## Choose how to read

1. [**Start the linear `full.sysout` guided session**](guided-session.md) if this is your
   first visit. Read it from top to bottom for exact forms, mouse gestures, recovery
   habits, safe saving, and the continuous `scripts/medley-tour.py` replay record.
2. Continue into **`apps.sysout`** with
   [**Exploring CLOS, Rooms, and NoteCards in Medley's `apps.sysout`**](apps-session.md):
   a hands-on guided tour across **four separate, independent fresh sessions**
   (**A1**, **A2**, **B**, and **C**) covering CLOS and `CLOS-browser`
   ([Session A1](apps-session.md#session-a1-exercise-clos-and-clos-browser-in-a-fresh-boot)),
   Rooms activation and settled **Go to Room** versus **Make Door** switching
   ([Session A2](apps-session.md#session-a2-activate-rooms-in-a-fresh-boot-and-compare-two-ways-of-switching-workspaces)),
   NoteCards activation and NoteFile creation with Text and one-node Browser
   cards ([Session B](apps-session.md#session-b-writer-activate-notecards-create-a-notefile-and-author-text-and-browser-cards)),
   cold-process read-only reopening
   ([Session C](apps-session.md#session-c-cold-reader-reopen-a-byte-identical-copy-read-only-in-a-fresh-process)),
   safe exits, and verified failure traps.
3. Keep [**Finding your way around Medley Interlisp**](orientation.md) open as a compact
   reference for the booted desktop, three mouse buttons, guest TTY ownership, X11 key
   mapping, `{DSK}` versus `{UNIX}` files, and lifelines.
4. Use the [**Medley Interlisp application atlas**](applications.md) after the stories
   for the finite map of preloaded, activated, on-disk, and out-of-profile Medley
   facilities—separating required, loaded, activated, and invoked status—alongside the
   **Animated gesture guide**.
5. Consult [**Interlisp and Medley**](../../medley/index.md) for the underlying evidence
   dossiers, including [editor workflows](../../medley/editor-workflows.md),
   [browsing and inspection](../../medley/browsing-and-inspection.md),
   [FileBrowser `See` analysis and scoped `IL::TEDIT-SEE` workaround](../../medley/filebrowser-see.md),
   [online-manual lookup](../../medley/help-workflow.md),
   [application profiles (`lisp`, `full`, `apps`)](../../medley/application-profiles.md),
   [`apps.sysout` desktop activation and input dispatch](../../medley/apps-desktop-reimplementation-specification.md),
   [fresh-process NoteFile reopening](../../medley/notecards-reopen.md),
   [input and windows](../../medley/input-and-windows.md), and
   [runtime evidence](../../medley/runtime.md).

The atlas is intentionally separate from the guided stories. It accounts for unexercised
tools, sandbox-blocked network and printing paths, and out-of-profile historical systems
that cannot honestly be folded into beginner sessions.

## The stories' routes

**Primary `full.sysout` session** ([guided-session.md](guided-session.md)):

```text
Exec (XCL) live evaluation and result reuse
  → Background menu hold-and-cancel gesture
  → SEdit live function edit and Ctrl+X commit
  → TEdit Put, Quit, and Get native document round trip
  → FileBrowser directory listing and manual Recompute
  → Inspector ALIST selection, IT←selection handoff, and tagging
  → Grapher editable tree, Border, and STOP
  → Safe (IL:LOGOUT) / --resume versus host stop
```

**Dedicated `apps.sysout` sessions** ([apps-session.md](apps-session.md), kept in
separate fresh boots rather than chaining mixed activations—with CLOS and Rooms split
into independent **A1** and **A2** sessions):

```text
Session A1 (fresh apps.sysout — CLOS, active at boot): Choose slotted DEFCLASS + MAKE-INSTANCE or zero-slot DEFCLASS + CLOS-browser → (IL:LOGOUT)
Session A2 (separate fresh apps.sysout — Rooms, no CLOS-browser): Activate Rooms → make/enter room → settled Go to Room vs. Make Door → (IL:LOGOUT)
Session B: Empty /state/notefiles/ → Activate NoteCards → Create/Open NoteFile → Text + Browser cards → Checkpoint, Close & (IL:LOGOUT)
Session C: Cold apps.sysout + copied NoteFile only → Open read-only → Reopen Text (Revert) → Separately reopen Browser → Close & (IL:LOGOUT)
```

The `full.sysout` guided tour embeds only its reviewed native-scale Exec transcript still
and two short action-boundary gesture clips: a five-frame loop for the Background menu
([Stop 2](guided-session.md#2-open-and-cancel-the-background-menu)) and a three-frame
loop for Grapher's two-stage **Border** edit
([Stop 7](guided-session.md#7-draw-and-box-a-node-in-grapher)). Other reviewed
application stills (including the three `apps.sysout` stills linked from
[apps-session.md](apps-session.md) and the cold-reopen Browser card still in
[fresh-process NoteFile reopening](../../medley/notecards-reopen.md#part-2-reopen-a-byte-identical-copy-in-a-fresh-reader-session))
remain embedded beside their full provenance in the linked evidence dossiers per the
museum's capture-specific publication reviews (see the
[curated Medley screenshot catalog](../../assets/medley-screenshots/index.md)).

[Begin: A first session in Medley Interlisp (`full.sysout`) →](guided-session.md) · [Next: Exploring CLOS, Rooms, and NoteCards (`apps.sysout`) →](apps-session.md)
