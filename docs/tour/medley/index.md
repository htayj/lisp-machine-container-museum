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
The reviewed stills and per-stop dossiers come from separate cold-launched sessions,
distinct from the continuous single-generation replay (`med-tour-t149-verify`); resuming
a saved `lisp.virtualmem` requires a separate boot via `desktop.py --resume` or
`containers/medley/run.py --resume`.

## Choose how to read

1. [**Start the linear guided session**](guided-session.md) if this is your first visit.
   Read it from top to bottom for exact forms, mouse gestures, recovery habits, safe
   saving, and the continuous `scripts/medley-tour.py` replay record.
2. Keep [**Finding your way around Medley Interlisp**](orientation.md) open as a compact
   reference for the booted desktop, three mouse buttons, guest TTY ownership, X11 key
   mapping, `{DSK}` versus `{UNIX}` files, and lifelines.
3. Use the [**Medley Interlisp application atlas**](applications.md) after the story for
   the finite map of preloaded, activated, on-disk, and out-of-profile Medley
   facilities—separating required, loaded, activated, and invoked status—alongside the
   **Animated gesture guide**.
4. Take the hands-on route into **`apps.sysout`** with
   [**Reopening a saved Medley NoteFile in a fresh process**](../../medley/notecards-reopen.md),
   which creates and checkpoints a synthetic NoteFile, Text card, and one-node Browser
   card and reopens a byte-identical copy read-only in a second cold `apps.sysout`
   process.
5. Consult [**Interlisp and Medley**](../../medley/index.md) for the underlying evidence
   dossiers, including [editor workflows](../../medley/editor-workflows.md),
   [browsing and inspection](../../medley/browsing-and-inspection.md),
   [FileBrowser `See` analysis and scoped `IL::TEDIT-SEE` workaround](../../medley/filebrowser-see.md),
   [online-manual lookup](../../medley/help-workflow.md),
   [input and windows](../../medley/input-and-windows.md), and
   [runtime evidence](../../medley/runtime.md).

The atlas is intentionally separate from the story. It accounts for `apps.sysout`
activation layers (`Rooms`, `NoteCards`, `CLOS`), unexercised tools, sandbox-blocked
network and printing paths, and out-of-profile historical systems that cannot honestly be
folded into a `full.sysout` beginner session.

## The story's route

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

The guided tour embeds only its reviewed native-scale Exec transcript still and a short
five-frame action-boundary gesture loop for the Background menu; reviewed application
stills remain beside their full provenance in the linked evidence dossiers.

[Begin: A first session in Medley Interlisp →](guided-session.md)
