---
type: Guided Tour
title: Exploring CLOS, Rooms, and NoteCards in Medley's apps.sysout
description: A novice-friendly hands-on guided tour of Medley's apps.sysout across separate independent sessions—covering CLOS and CLOS-browser, Rooms direct switching versus Make Door, NoteCards activation and cold-process NoteFile reopening, plus safe exits and failure recovery.
tags: [medley, interlisp, common-lisp, apps, clos, rooms, notecards, tour, user-story]
timestamp: 2026-12-13T06:20:00Z
---

# Exploring CLOS, Rooms, and NoteCards in Medley's `apps.sysout`

**What you will do:** Step beyond Medley's default `full.sysout` workbench into the
present Medley release's maintainer-built extended application image, **`apps.sysout`**.
Across **separate, independent fresh `apps.sysout` sessions** (never concatenating
unverified workflows), you will exercise **CLOS** (`DEFCLASS`/`MAKE-INSTANCE` or
zero-slot `DEFCLASS` + **`CLOS-browser`**), activate **Rooms** in its own fresh boot
to compare two completely different ways of switching workspaces (a direct **Go to
Room** switch versus installing and clicking a live-session **Make Door** portal),
activate **NoteCards** inside a guarded scratch folder to create, edit, checkpoint, and
close a synthetic NoteFile with a **Text** card and a one-node **Browser** card, and
finally boot a fresh cold reader process to reopen a byte-exact copy of that NoteFile
read-only.

**What you are running:** This tour targets one pinned Linux x86-64 release—[Medley
`medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e)
([Medley `635f9f8f`](https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57),
[Maiko `9259716e`](https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40)
classic X11 `ldex`, and bundled
[NoteCards `3596e76`](https://github.com/Interlisp/notecards/tree/3596e769bc9f8682f865d2bdec99fbd1cb5438b3))—cold-launched
from the packaged read-only **`apps.sysout`** with **`APPS-INIT.LCOM`** inside the
museum's rootless Bubblewrap sandbox. Do not assume that behavior observed here applies
to `full.sysout`, `lisp.sysout`, resumed user images, or period Xerox D-machines.

If you have not used Medley yet, start with
[**A first session in Medley Interlisp**](guided-session.md) and keep
[**Finding your way around Medley Interlisp**](orientation.md) open for Medley's three
mouse buttons, press-and-hold menus, guest TTY focus rules, and X11 key mapping. For
the broader catalog of Medley facilities, see the
[**Medley Interlisp application atlas**](applications.md).

## Before touching anything: read the `apps.sysout` desktop—and do not chain unverified sessions

Follow the [Medley launcher guide](../../../containers/medley/README.md#1-fetch-and-verify-the-release)
to fetch and verify the release archive (or run
`python3 scripts/medley-computer-use.py doctor` offline before using the headless
harness). Then launch **`apps.sysout`** using one of two isolated paths:

- **Interactive desktop (recommended for working through by hand):**
  ```sh
  python3 containers/medley/desktop.py --sysout apps --state-dir build/research/medley-dist/apps-session-a
  ```
  Opens one nested `Xephyr` window titled **Medley (isolated)** (`1200 × 800` drawing
  area). Use a **distinct `--state-dir`** for each independent session below; a fresh
  launch refuses to overwrite an existing `lisp.virtualmem` in the same directory.
- **Headless private Xvfb (for reproducing the museum's recorded harness probes):**
  ```sh
  python3 scripts/medley-computer-use.py start <session> --sysout apps
  ```
  Boots a fresh disposable generation in an isolated `1280 × 960 × 24` Xvfb server
  (`Medley` client `1222 × 822`) with `sysout_evidence="verified-launch-plan"`. Every
  harness `start` cold-boots from the read-only packaged sysout; there is no `--resume`
  flag ([runtime evidence](../../medley/runtime.md#how-the-harness-workflow-works)).

### What looks different when `apps.sysout` boots

Wait for the numbered **Exec (XCL)** prompt before typing—seeing the host `Medley`
window appear only means Maiko opened its X11 surface, not that Lisp initialization has
finished ([runtime evidence](../../medley/runtime.md#worked-example-boot-evaluate-and-log-out)).
Compared with `full.sysout`, a cold `apps.sysout` boot looks subtly different
([concurrent three-profile witness](../../medley/runtime.md#concurrent-three-profile-boot-and-logout-witness-lisp-full-apps),
[application profiles](../../medley/application-profiles.md#read-the-profile-before-reading-the-desktop)):

1. **Startup log and lower Exec placement:** `APPS-INIT.LCOM` runs first (there is no
   `APPS` banner on the logo panel), invokes ordinary `MEDLEYDIR-INIT.LCOM` and
   `BACKGROUND-YIELD.LCOM`, loads `HELPSYS.LCOM` with an IRM graph read, and positions
   **Exec (XCL)** lower on the left than in `full.sysout` (witness sessions clicked
   roughly `(130, 444)` to `(335, 420)` inside the `1222 × 822` client window rather
   than `(210, 304)`).
2. **Two separate right-margin button groups:** Along the right edge, `APPS-INIT` places
   **ACTIVATE FEATURES** (`NOTECARDS`, `ROOMS`) and **DOCUMENTATION** (`PRIMER`, `DOCS`,
   `MANUAL`, `NOTECARDS`, `ROOMS`). Notice that `NOTECARDS` and `ROOMS` appear in
   **both** strips! The **DOCUMENTATION** buttons only call `Apps.ShowDoc` on external
   URLs—they do **not** activate features and cannot reach the network inside the
   museum's `--unshare-net` sandbox
   ([desktop specification](../../medley/apps-desktop-reimplementation-specification.md#activation-and-ownership)).
3. **Loaded in memory is not the same as activated on the desktop:** `LOADUP-APPS`
   already loaded **CLOS**, **Rooms**, and **NoteCards** into `apps.sysout`, so symbols
   like `CL:DEFCLASS`, `CLOS-BROWSER:BROWSE-CLASS`, `ROOMS:RESET`, and
   `IL:|NC.BringUpNoteCardsIcon|` are bound before you click anything. However, only
   **CLOS** (`CLOS Browse Class` in the Background Menu) is activated automatically at
   boot; **Rooms** and **NoteCards** wait for their **ACTIVATE FEATURES** buttons to
   wire up their menus, backdrops, control icons, and browsers.
4. **Native Interlisp-D UI—not CLIM:** CLOS-browser, Rooms, and NoteCards all run on
   Medley's native `WINDOW`/`SCREEN` layer, `WINDOWPROP` callbacks, native menus,
   `TEdit`, and `Grapher`—none uses CLIM application frames, ports, or presentations
   ([desktop specification](../../medley/apps-desktop-reimplementation-specification.md#normative-language-and-evidence-ledger),
   [CLIM boundary](../../medley/history-and-architecture.md#the-clim-boundary)).

### Why this tour uses separate independent fresh sessions

Do **not** concatenate CLOS, Rooms, and NoteCards—or unverified combinations within
them—into one long session. In a museum mixed-activation test (`med-desktop-test-t14n-c`
/ `000001-0455cf3235ad`), activating Rooms *after* creating and closing a scratch
NoteFile removed both activation buttons and painted the `Original` backdrop, but the
prior **Exec (XCL)** became unreachable and the session had to be terminated with a host
`stop`
([desktop specification](../../medley/apps-desktop-reimplementation-specification.md#preserved-system-comparison-and-provenance)).
Likewise, the clean settled `Go to Room` versus `Make Door` discriminator ran in fresh
`apps.sysout` boots without `CLOS-browser` open, and testing cold NoteFile persistence
genuinely requires a **second** fresh `apps.sysout` process that never touches the
writer's `lisp.virtualmem`.

Accordingly, this walkthrough keeps every feature walk in its own fresh `apps.sysout`
boot matching the museum's verified session boundaries (with Session A split into two
independent fresh walks—**A1** for CLOS and **A2** for Rooms—rather than concatenating
slotted-class instantiation, `CLOS-browser`, and the Rooms discriminator in one
unwitnessed run):

```text
Session A1 (fresh apps.sysout — CLOS, already active at boot):
  Choose either witnessed branch (do not concatenate without noting it):
    • Branch 1 (med-apps-apps): slotted DEFCLASS + MAKE-INSTANCE
    • Branch 2 (med-apps-workflows): zero-slot DEFCLASS + CLOS-browser
  → (IL:LOGOUT)

Session A2 (separate fresh apps.sysout — Rooms, no CLOS-browser):
  Activate Rooms → make/enter room → settled Go to Room vs. Make Door → (IL:LOGOUT)

Session B (fresh apps.sysout, empty /state/notefiles/):
  Activate NoteCards → NoteFile Create (closed) vs. Open → Text card + Browser card
  → Checkpoint, Close, and (IL:LOGOUT)

Session C (fresh apps.sysout, byte-identical copy of reopen.notefile only):
  Activate NoteCards → BOUNDP clean-slate check → Open read-only (no-create)
  → Reopen Text card (Revert prompt) → Separately reopen Browser card → Close & (IL:LOGOUT)
```

**Input habit check:** Remember from
[A first session in Medley Interlisp](guided-session.md#before-touching-anything-one-story-two-kinds-of-recorded-evidence)
that hovering does **not** move keyboard focus (Left-click inside **Exec (XCL)** before
typing), balanced list forms in `Exec (XCL)` submit on their closing `)` without
`Return`, and scripted XTEST clicks should move first and bracket `--phase down` /
`--phase up` with a brief pause (`0.25–0.4 s`) because instantaneous synthetic clicks
missed activation buttons and menus in recorded probes
([application profiles](../../medley/application-profiles.md#reproducing-the-observations)).
If you need a visual refresher on Medley's press-and-hold popup grammar before starting,
review the [Background menu gesture animation](guided-session.md#2-open-and-cancel-the-background-menu)
(repeated in the [Animated gesture guide](applications.md#animated-gesture-guide)).

---

## Session A1: Exercise CLOS and `CLOS-browser` in a fresh boot

Start a fresh `apps.sysout` session (`desktop.py --sysout apps --state-dir ...` or
`medley-computer-use.py start <session-a1> --sysout apps`). Wait for the numbered
**Exec (XCL)** prompt, and do **not** click either **ACTIVATE FEATURES** button.

### 1. Confirm what is already active before feature activation

**What to do:** Move onto an empty patch of stippled desktop background and press and
**hold Right** (X button 3). Scan the Background Menu, then slide **outside** the menu
grid and release Right to cancel.

**What happens:** **`CLOS Browse Class`** is already present in the Background Menu on
a cold `apps.sysout` boot, while neither **`Rooms`** nor **`NoteCards`** appears there
yet (`Apps.ActivateCLOS` runs during `APPS-INIT`, whereas Rooms and NoteCards wait for
their buttons).

### 2. Choose one of the two witnessed CLOS branches

In Common Lisp, **CLOS** (*Common Lisp Object System*) defines data types called
*classes* with optional named fields (*slots*), keyword initialization arguments
(`:initarg`), and accessor functions (`:reader`). Medley's `apps.sysout` ships a
PCL-based CLOS plus a graphical **CLOS-browser** built on `WEB-EDITOR` and `Grapher`—
separate from classic Interlisp `RECORD` and external Xerox `LOOPS`.

The museum verified two separate CLOS paths in independent sessions rather than running
`CLOS-browser` on a slotted class in the same recording. Left-click inside
**Exec (XCL)** near its prompt and run **either** witnessed branch (each balanced form
submits on its closing `)` with no `Return`):

- **Alternative 1 — Slotted class + `MAKE-INSTANCE` (`med-apps-apps`):**
  ```lisp
  (defclass museum-sample () ((label :initarg :label :reader museum-label)))
  (museum-label (make-instance 'museum-sample :label "synthetic"))
  ```
  The first form prints `MUSEUM-SAMPLE`; the second constructs a live instance with slot
  `LABEL` set to `"synthetic"`, reads it back through `museum-label`, and prints
  `"synthetic"`
  ([application profiles](../../medley/application-profiles.md#clos-available-at-boot)).

- **Alternative 2 — Zero-slot class + graphical `CLOS-browser` (`med-apps-workflows`):**
  ```lisp
  (defclass museum-sample () ())
  (clos-browser:browse-class 'museum-sample)
  ```
  *(In the scripted harness session, `'museum-sample` was entered equivalently as
  `(quote museum-sample)`.)* Medley prompts you to position the window outline; move to
  an open spot on the desktop (`(736, 246)` in the recorded `1222 × 822` layout) and
  press and release **Left**. A window titled **`CLOS-browser`** opens displaying the
  single **`MUSEUM-SAMPLE`** node.

**Visual reference (linked per reuse policy):** See the reviewed native-scale
`CLOS-browser` still (`clos-browser-synthetic-class.png`) in
[CLOS: available at boot](../../medley/application-profiles.md#clos-available-at-boot)
and its
[capture provenance](../../assets/medley-screenshots/index.md#clos-browser-synthetic-class).
*(Per the museum's capture-specific fair-use review, that image remains embedded in its
evidence dossier rather than duplicated here.)*

**Scope note:** Alternative 1 verifies live slotted `DEFCLASS` and `MAKE-INSTANCE`;
Alternative 2 verifies zero-slot `DEFCLASS` and direct `CLOS-BROWSER:BROWSE-CLASS`
before Rooms or NoteCards activation. The Background Menu's
`CLOS Browse Class → all in a package` submenu and interactive class-graph editing
remain untested.

### 3. Log out of Session A1 before starting Rooms

Left-click inside **Exec (XCL)** and log out cleanly (closing `)` submits without
`Return`):

```lisp
(IL:LOGOUT)
```

In the headless harness, wait passively with
`python3 scripts/medley-computer-use.py wait <session-a1> --timeout 15` until the outer
launcher exits cleanly (`0`, `forced_stop=false`, `state_may_be_incomplete=false`).

**What you learned:** `apps.sysout` boots with CLOS and `CLOS-browser` already active
before you touch the **ACTIVATE FEATURES** strip, and `CLOS-browser` renders live
Common Lisp classes on Medley's native graph/window substrate rather than CLIM.

---

## Session A2: Activate Rooms in a fresh boot and compare two ways of switching workspaces

Start a **separate fresh `apps.sysout` boot** (`desktop.py --sysout apps --state-dir
<dir-a2>` or `medley-computer-use.py start <session-a2> --sysout apps`) with **no**
`CLOS-browser` open—matching how `med-rooms-t14n` and `med-desktop-test-t14n-d-rooms`
isolated the two switching paths. *(The interactive discriminator `med-rooms-t14n`
named its synthetic room `"Museum Test"`, matching the commands below; the automated
conformance run `med-desktop-test-t14n-d-rooms` used `"Desktop room"`. An earlier
separate session, `med-apps-workflows`, also activated Rooms after zero-slot
`CLOS-browser` and exercised door return only.)*

**What Rooms is:** Rooms is Xerox PARC's virtual-desktop workspace manager inside
Medley's single host X11 window. Each *room* stores a name, a backdrop pattern, a list
of window *placements* (geometry and visibility for native Interlisp windows—without
cloning those windows), any *included* rooms (every room implicitly includes
**`Pockets`**, which holds **`PromptWindow`**), and the room's saved guest TTY process
([desktop specification](../../medley/apps-desktop-reimplementation-specification.md#rooms)).

### 1. Activate Rooms from the feature strip

**What to do:** Move to **`ROOMS`** under **ACTIVATE FEATURES**—*not* the separate
`ROOMS` button under **DOCUMENTATION**—and perform a deliberate Left press, short
pause, and release (`(1120, 640)` in the recorded `1222 × 822` layout).

**What happens:**

- The **`ROOMS`** button under **ACTIVATE FEATURES** disappears (the separate
  **DOCUMENTATION → `ROOMS`** button stays untouched).
- `PromptWindow` prints a Rooms availability notice.
- The bare stippled background changes into the **`Original`** workspace backdrop.
- Holding Right on the backdrop now includes **`Rooms`** in the Background Menu, and
  Rooms installs room-aware **`Move`** and **`Close`** adaptations on generic window
  menus ([desktop specification](../../medley/apps-desktop-reimplementation-specification.md#rooms-menu-window-overrides-and-button-gestures)).

### 2. Create and enter a synthetic workspace

**What to do:** Left-click inside **Exec (XCL)** and enter these three forms one at a
time (closing `)` submits each without `Return`):

```lisp
(setq museum-original rooms:*current-room*)
(setq museum-room (rooms:make-room "Museum Test"))
(rooms:go-to-room museum-room)
```

**What happens:** Medley switches to a new workspace whose backdrop reads
**`Museum Test`**. **`PromptWindow`** remains visible (inherited through `Pockets`),
while your earlier **Exec (XCL)** disappears from view. It has **not** been closed or
deleted—its placement simply belongs to **`Original`**, not to **`Museum Test`**.

### 3. Compare the two interactive switching paths in the `Rooms` menu

Medley's **`Rooms`** submenu gives you two very different ways to get back to
**`Original`**:

| Approach | Menu leaf | What it opens | Immediate effect | When to use it |
| --- | --- | --- | --- | --- |
| **1. Direct switch** | **`Go to Room`** (settled while Right-held) | **`Go to room`** room picker | Switches straight to **`Original`** and restores `Exec (XCL)` (no button-type prompt) | One-time jump to any registered room |
| **2. Install a live-session portal** | **`Make Door`** (settled while Right-held) | **`Select Room`**, then **`Select Button Type`**, then placement click | Installs a reusable **`Original`** door inside the current live **`Museum Test`** room without switching yet (no persistence across logout/reboot is proved); **Left-clicking the door** switches to **`Original`** | Frequent travel between two live workspaces |

Practice **both** paths in order so you can feel the difference immediately
([Rooms discriminator `med-rooms-t14n`](../../medley/application-profiles.md#rooms-from-loaded-code-to-a-live-workspace),
[desktop specification](../../medley/apps-desktop-reimplementation-specification.md#rooms)):

#### Approach 1: Direct switch via settled `Go to Room`

1. Move onto empty **`Museum Test`** backdrop (`(720, 320)` in the witness), press and
   **hold Right** to open the Background Menu.
2. While holding Right, slide onto **`Rooms`** and move horizontally across its right
   chevron (`(849, 312)` → `(865, 312)`) to open the **Rooms** submenu (`Go to Room`,
   `Make Room`, `Edit Room`, `Delete Room`, `Retrieve Windows`, `Suites`, `Make Door`).
3. Slide onto **`Go to Room`** (`(906, 226)`), **pause briefly so `Go to Room` stays
   highlighted while Right is still held**, and release Right **at that same position**.
4. A small chooser titled **`Go to room`** appears. Left-click **`Original`**
   (`(944, 193)`).

**What happens:** Medley immediately restores the **`Original`** backdrop along with
your original **Exec (XCL)**—with no `Select Button Type` prompt and no door created.

#### Approach 2: Install a live-session portal via `Make Door` and click it

1. Left-click inside **Exec (XCL)** in **`Original`** and return to your synthetic room:
   ```lisp
   (rooms:go-to-room museum-room)
   ```
2. On the **`Museum Test`** backdrop, hold **Right**, open the **`Rooms`** submenu
   again, **move onto `Make Door` and settle there while Right is still held**, and
   release Right **at that same spot** (`(906, 408)` in the witness).
   - *Watch the labels, not old coordinates!* Reopening a cascading Medley submenu can
     anchor vertically on its previously selected entry. Always read the highlighted
     row text before releasing; in `med-rooms-t14n`, an intervening attempt that assumed
     prior coordinates picked `Go to Room` again before the successful `Make Door`
     branch.
3. A chooser titled **`Select Room`** opens (note the different title from `Go to room`
   above). Left-click **`Original`**.
4. A second chooser titled **`Select Button Type`** opens (listing live registered types
   sorted by name: `Ark`, `Door`, `Porthole`, `Round-Ark`, `Shadowed`, `Stretchy-Ark`,
   `Stretchy-Round-Ark`, `Transparent`). Left-click **`Door`**.
5. Medley waits for placement. Left-click an open spot on the **`Museum Test`**
   backdrop (`(750, 438)` in the witness) to install the **`Original`** door. Notice
   that installing a door does **not** switch rooms yet.
6. Now **Left-click the installed `Original` door** (`(790, 398)`).

**What happens:** Clicking the door switches you back to **`Original`** and restores
**Exec (XCL)**.

**Visual reference (linked per reuse policy):** See the reviewed native-scale Rooms
submenu still (`rooms-operations-menu.png`, highlighting `Make Door`) in
[Rooms: from loaded code to a live workspace](../../medley/application-profiles.md#rooms-from-loaded-code-to-a-live-workspace)
and its
[capture provenance](../../assets/medley-screenshots/index.md#rooms-operations-menu).
*(Notice what that earlier still also illustrates as a pitfall: in `med-apps-workflows`,
jumping directly to `Go to Room`'s coordinate inside a single `mouseup` without first
settling while held dispatched the already-highlighted **`Make Door`** leaf instead,
opening `Select Room` and `Select Button Type`. Always settle while held and verify the
chooser title!)*

**Scope note:** Direct `Go to Room`, `Make Door` placement, and plain Left door click
are runtime-witnessed. Middle-button door chords (edit/copy/move/delete/help),
`Copy`-modified `WITH-BUTTON` branches, baggage Move/Copy switching chords, Rooms
window-close confirmation, and suite save/restore remain source-only and untested
([desktop specification](../../medley/apps-desktop-reimplementation-specification.md#conformance-tests-and-known-unknowns)).

### 4. Finish Session A2 cleanly

Left-click inside **Exec (XCL)** in **`Original`** and log out cleanly (closing `)`
submits without `Return`):

```lisp
(IL:LOGOUT)
```

If using the headless harness, wait passively with
`python3 scripts/medley-computer-use.py wait <session-a2> --timeout 15` until the outer
launcher exits cleanly (`0`, `forced_stop=false`, `state_may_be_incomplete=false`). Do
**not** activate NoteCards inside this Rooms session—start a clean `apps.sysout` boot
for Session B below.

**What you learned:** Activating Rooms transforms Medley's stippled desktop into named
workspaces with per-room window visibility, and settling on **`Go to Room`** (direct
one-time switch via `Go to room`) behaves completely differently from settling on
**`Make Door`** (multi-step door wizard via `Select Room` → `Select Button Type` →
placement, followed by Left-clicking the door).

---

## Session B (Writer): Activate NoteCards, create a NoteFile, and author Text and Browser cards

Start a **brand-new, independent `apps.sysout` session** (`desktop.py --sysout apps
--state-dir <dir-b>` or `medley-computer-use.py start <author-session> --sysout apps`).
Wait for the **Exec (XCL)** prompt—and stop before clicking **NOTECARDS**!

**What NoteCards is:** NoteCards is Xerox PARC's hypertext system of typed cards stored
inside a **NoteFile** (`.notefile`). Three distinct layers matter right away:

- **NC FileBrowser** lists `.notefile` files on disk—it is a directory browser, *not* a
  hypertext graph.
- **Text cards** hold editable prose and open in Medley's native **TEdit** editor.
- **Browser cards** draw NoteCards' internal card-and-link graph and open in Medley's
  native **Grapher** (via `NCBROWSERCARD` and `NCGRAPHCARD`).

### 1. Mandatory guard: pre-create an empty `notefiles` directory

**Before** clicking `NOTECARDS`, create an **empty** `notefiles` directory inside this
session's private writable state directory (`/state/notefiles` inside Bubblewrap—that
is `<dir-b>/notefiles` for `desktop.py`, or
`build/medley-computer-use/<author-session>/<generation>/guest/notefiles` for
`medley-computer-use.py`).

**Why this matters:** When neither `NOTEFILESDIR` nor `MEDLEY_USERDIR` is set,
[`Apps.InitNotecards`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/greetfiles/APPS-INIT#L38-L94)
falls back to `LOGINDIR/notefiles` (`/state/notefiles`). If that directory does not
exist yet, activation copies shipped release example NoteFiles into your state
directory. Pre-creating an empty `notefiles/` guarantees a clean, 100% synthetic
sandbox
([application profiles](../../medley/application-profiles.md#notecards-activation-does-not-create-a-note),
[NoteFile reopen](../../medley/notecards-reopen.md#hands-on-appssysout-walkthrough-verified-sequence)).

### 2. Activate NoteCards

**What to do:** Perform a deliberate Left press, brief pause, and release on
**`NOTECARDS`** under **ACTIVATE FEATURES**—not under **DOCUMENTATION**—(`(1122, 589)`
in the recorded `1222 × 822` layout).

**What happens:**

- The **`NOTECARDS`** activation button disappears and the remaining **`ROOMS`** button
  shifts upward into its former slot (do **not** click `ROOMS` in this session; the
  **DOCUMENTATION** strip stays unchanged).
- The NoteCards session icon—with three hit strips (**`Card`**, **`NoteFile`**,
  **`Other`**)—appears beside `PromptWindow`.
- An empty **NC FileBrowser** opens scoped to `/state/notefiles`.
- **`NoteCards`** is added to the Background Menu (selecting it later only raises or
  flashes the session icon via `NC.BringUpNoteCardsIcon`; it does not re-run
  initialization).

### 3. Understand how NoteFile creation works (menu `Create` leaves a *closed* file!)

Activating NoteCards does **not** create a NoteFile or any cards. Two verified creation
routes show an important NoteCards rule:

- **Interactive menu route (good to know and verified in `med-apps-apps` and
  `med-desktop-test-t14n-d`):**
  1. Left-hold on the **`NoteFile`** strip of the NoteCards icon (`(675, 66)`) to open
     **`NoteFile Ops`**, slide to primary **`Create`**, and release.
  2. Type `{DSK}<state>notefiles>museum.notefile` and press **`Return`**, then click to
     place the per-file control window (`museum;1`).
  3. Notice that **`New Cards`** and **`Special Cards`** are **greyed out**! Primary
     **`Create`** deliberately leaves the new NoteFile **closed** (`Create and Open` is
     a separate unexercised submenu item).
  4. To open that file interactively via **NC FileBrowser**: first click **`Recompute`**
     in **`FB Commands`** (creating a file from the icon does *not* auto-refresh the
     already-open browser), Left-click the listed file row to select it, and then click
     **`Open`** in **`FB Commands`** (placing the separate Table of Contents window when
     prompted). Clicking **`Open`** with no row selected displays
     `No files are selected` and opens nothing
     ([desktop specification](../../medley/apps-desktop-reimplementation-specification.md#nc-filebrowser-same-substrate-different-installed-command-menu)).
  5. *Common mistake (`med-apps-apps`):* Passing a filename string to
     `NC.MakeNoteCard`—instead of an **open NoteFile object** returned by
     `NC.OpenNoteFile`—fails with **`ARG NOT NoteFile`**.

- **Direct round-trip route (recommended for Sessions B & C, verified end-to-end in
  `nc-reopen-t146-author`):**
  Left-click inside **Exec (XCL)** (`(335, 412)` in the witness) and create and open
  `reopen.notefile` directly without its per-file control menu, then create a synthetic
  **Text** card in one clean sequence (remember the vertical bars `|...|` around
  mixed-case Interlisp symbol names in Common Lisp):

  ```lisp
  (setq nf (il:|NC.CreateNoteFile| "{DSK}<state>notefiles>reopen.notefile" nil nil nil nil nil nil t nil t))
  (setq root (il:|NC.MakeNoteCard| (quote il:|Text|) nf "Synthetic root" nil nil nil nil (il:createregion 650 410 310 190)))
  ```

  Each balanced form submits on its closing `)` without `Return`. **Synthetic root**
  opens as a TEdit-backed Text card under the NoteFile context band.

### 4. Type body text into the Text card

**What to do:** Left-click inside the **Synthetic root** card body (`(672, 230)` in the
witness) and type:

```text
Fresh process text witness.
```

The text appears in the card body and its title bar shows a dirty `*` marker until
checkpointed.

**Visual reference (linked per reuse policy):** See the reviewed native-scale synthetic
Text card still (`notecards-synthetic-card.png`, captured before checkpoint in the
earlier single-session `med-apps-apps` witness) in
[NoteCards: activation does not create a note](../../medley/application-profiles.md#notecards-activation-does-not-create-a-note)
and its
[capture provenance](../../assets/medley-screenshots/index.md#notecards-synthetic-card).
*(Note: that still shows a pre-checkpoint single-session card; it does not depict
saving or cold-process reopening.)*

### 5. Create a one-node Browser card rooted on the Text card

Because `NC.MakeNoteCard` returned a window (`root`) in this profile, retrieve its
underlying NoteCards card object via `WINDOWPROP`, then create a **`Browser`** card at
depth `1` with default link and layout options.

**What to do:** Left-click inside **Exec (XCL)** (`(332, 420)`) to reclaim the guest
TTY, then submit these two forms one at a time (no `Return`):

```lisp
(setq rc (il:windowprop root (quote il:|NoteCardObject|)))
(setq bw (il:|NC.MakeNoteCard| (quote il:|Browser|) nf "Synthetic browser" nil (list (quote il:rootcards) (list rc) (quote il:depth) 1) nil nil (il:createregion 650 100 340 245)))
```

**What happens:** Watch **Exec (XCL)** report lazy, on-demand loading of
`NCBROWSERCARD.LCOM` and `NCGRAPHCARD.LCOM`, while **`Synthetic browser`** opens
displaying the **`Synthetic root`** node in a native Grapher view
([NoteFile reopen](../../medley/notecards-reopen.md#hands-on-appssysout-walkthrough-verified-sequence)).

*Avoid this argument trap:* In the museum's discarded control run
(`nc-reopen-t146-write`), passing a bare atom `IL:*GRAPH*` as the programmatic `FORMAT`
option raised `TYPE-MISMATCH` in `CDR` via `FMEMB` at creation time because
`NCBROWSERCARD` expects a list. Leaving `FORMAT` at its default (as above) avoids that
creation-time error.

### 6. Checkpoint, close, and log out cleanly

**Do not skip checkpointing and closing!** Checkpointing a NoteFile saves card data to
`/state/notefiles/reopen.notefile`; `(IL:LOGOUT)` saves Lisp virtual memory to
`/state/lisp.virtualmem`. They are completely separate mechanisms.

**What to do:** Left-click inside **Exec (XCL)** (`(324, 407)`) so you are certain the
Exec is visible and owns the guest TTY, then enter these three forms in order:

```lisp
(il:|NC.CheckpointNoteFile| nf)
(il:|NC.CloseNoteFile| nf nil t)
(il:logout)
```

**What happens:** `NC.CheckpointNoteFile` saves the open cards and flushes the NoteFile
to disk, `NC.CloseNoteFile` closes the NoteFile and dismisses both card windows, and
`(IL:LOGOUT)` exits Medley cleanly (`wait <author-session> --timeout 15` in the
harness; outer launcher exit `0`, `forced_stop=false`, `state_may_be_incomplete=false`).
In the recorded witness (`nc-reopen-t146-author`), the closed private `reopen.notefile`
measured **43,434 bytes** (SHA-256 `3307b46a...`).

**What you learned:** NoteCards activation wires up controls without creating notes,
pre-creating empty `/state/notefiles/` prevents copying release examples, primary
`Create` leaves a NoteFile closed, `Text` cards use native TEdit while `Browser` cards
lazy-load `NCBROWSERCARD`/`NCGRAPHCARD` on native Grapher, and checkpointing + closing
a NoteFile is separate from `(IL:LOGOUT)`.

---

## Session C (Cold Reader): Reopen a byte-identical copy read-only in a fresh process

Now verify that your NoteFile genuinely survives on its own—without resuming the
writer's `lisp.virtualmem` or carrying over any Lisp variables.

### 1. Boot a second fresh `apps.sysout` session and copy *only* `reopen.notefile`

1. Launch a **completely fresh** `apps.sysout` session using a **new `--state-dir`**
   (for `desktop.py`) or a fresh `medley-computer-use.py start <reader-session> --sysout
   apps`. Do **not** copy or resume Session B's `lisp.virtualmem`.
2. **Before** activating NoteCards, create an empty `notefiles/` directory inside the
   reader's private state directory and copy **only** `reopen.notefile` into it from
   Session B's state directory (set `author_state` and `reader_state` to your actual
   Session B and Session C state-directory paths):
   ```sh
   author_state="PATH_TO_SESSION_B_STATE"
   reader_state="PATH_TO_SESSION_C_STATE"
   cp --reflink=never "$author_state/notefiles/reopen.notefile" "$reader_state/notefiles/reopen.notefile"
   cmp "$author_state/notefiles/reopen.notefile" "$reader_state/notefiles/reopen.notefile"
   sha256sum "$reader_state/notefiles/reopen.notefile"
   ```
   Save that pre-open SHA-256 so you can prove the read-only session left the file
   untouched.

### 2. Activate NoteCards, prove a clean Lisp slate, and open read-only without creating

**What to do:** Deliberately Left press-and-release **`NOTECARDS`** under **ACTIVATE
FEATURES** (`(1122, 589)`), then Left-click inside **Exec (XCL)** (`(322, 414)`) and
submit these forms one at a time (closing `)` submits each without `Return`):

```lisp
(list (boundp (quote nf)) (boundp (quote root)) (boundp (quote bw)))
(setq nf (il:|NC.OpenNoteFile| "{DSK}<state>notefiles>reopen.notefile" nil t nil nil nil t nil nil nil nil nil t))
(setq all (il:|NCP.AllCards| nf))
(loop for card in all collect (list (il:|NC.RetrieveType| card) (il:|NC.RetrieveTitle| card)))
(setq rc (loop for card in all when (equal (il:|NC.RetrieveTitle| card) "Synthetic root") return card))
(setq bc (loop for card in all when (equal (il:|NC.RetrieveTitle| card) "Synthetic browser") return card))
```

**What happens:**

- The `BOUNDP` check prints **`(NIL NIL NIL)`**, proving no Lisp variables carried over
  from Session B.
- The explicit **no-create** and **read-only** flags in `NC.OpenNoteFile` prove Medley
  reopened your copied file rather than silently creating a new blank one.
- Enumeration lists **`(IL:|Text| "Synthetic root")`** and
  **`(IL:|Browser| "Synthetic browser")`** alongside the five standard NoteFile cards
  (`Table of Contents`, `Orphans`, `To Be Filed`, `Link Labels`, and `Registry`).
- *Exec syntax quirk:* In the recorded reader witness, calling `MAPCAR` with a bare
  `(lambda ...)` failed in `Exec (XCL)` with `Undefined car of form LAMBDA`. Using
  `LOOP` (as above) avoided that console error cleanly.

### 3. Reopen the saved Text card—and handle the observed `Card has been edited` prompt

**What to do:** In **Exec (XCL)**, open `rc`:

```lisp
(il:|NC.EditNoteCard| rc t (il:createregion 650 410 310 190))
```

**What happens:** **`Synthetic root`** opens under an **`RO:`** NoteFile band showing
the exact saved body **`Fresh process text witness.`**.

**Observed UI quirk to expect:** Even though you made no edit in the reader, a
**`Card has been edited`** popup (**Save Changes** / **Revert**) appeared during this
call in the recorded witness. Left-click **`Revert`** (`(379, 408)` in the witness) to
dismiss it cleanly—the exact body stays visible and Exec prints the returned window
object. Treat that popup strictly as an observed UI state (its cause remains
uninvestigated; it is not evidence of a disk write).

### 4. Separately reopen the saved Browser card

Enumerating `"Synthetic browser"` in `NCP.AllCards` does **not** prove the Browser
editor can reconstruct its graph. Reopening the Browser card itself is a separate check
([Why reopening a Browser card is a separate check](../../medley/notecards-reopen.md#why-reopening-a-browser-card-is-a-separate-check)).

**What to do:** Left-click inside **Exec (XCL)** (`(314, 437)`) and invoke
`NC.EditNoteCard` on `bc`:

```lisp
(il:|NC.EditNoteCard| bc t (il:createregion 650 100 340 245))
```

**What happens:** **Exec (XCL)** again prints the lazy on-demand load of
`NCBROWSERCARD.LCOM` and `NCGRAPHCARD.LCOM` and returns a window object, while
**`Synthetic browser`** displays the boxed **`Synthetic root`** node under its own
**`RO:`** band—with no **Recompute Browser** command issued.

**Visual reference (linked per reuse policy):** See the reviewed native-scale cold-reopen
Browser card still (`notecards-cold-browser.png`) in
[Reopening a saved Medley NoteFile in a fresh process](../../medley/notecards-reopen.md#part-2-reopen-a-byte-identical-copy-in-a-fresh-reader-session)
and its
[capture provenance](../../assets/medley-screenshots/index.md#notecards-cold-browser).
*(Per the museum's capture-specific fair-use review, that image remains embedded in its
evidence dossier rather than duplicated here.)*

**Honest boundary on the 2021 NoteCards README warning:** The
[pinned NoteCards README](https://github.com/Interlisp/notecards/blob/3596e769bc9f8682f865d2bdec99fbd1cb5438b3/README.md#L6-L9)
warns that Browser cards saved on a 2021 `full.sysout` broke on reopening. This
one-node read-only walkthrough did **not** reproduce that failure on this pinned
`apps.sysout`, but it does **not** establish when or whether the 2021 issue was fixed.
Multi-node linked graphs, FileBoxes, and writable NoteFile reopening are outside the
scope of this one-node read-only walkthrough and are documented separately in
[Linked NoteCards and writable cold reopen in Medley](../../medley/notecards-linked.md);
editing a Browser graph after reopen, menu-only Browser setup, and shipped example
NoteFiles remain untested.

### 5. Close read-only, log out cleanly, and verify byte-exact immutability

**What to do:** Left-click **Exec (XCL)** if needed and run:

```lisp
(il:|NC.CloseNoteFile| nf nil t)
(il:logout)
```

Wait passively for clean exit (`wait <reader-session> --timeout 15` in the harness;
launcher exit `0`, `forced_stop=false`, `state_may_be_incomplete=false`). Run
`sha256sum` again on both Session B's original and Session C's copy of
`reopen.notefile`: both retain the exact pre-open digest, confirming the read-only
reader never modified the file on disk.

**What you learned:** A checkpointed NoteFile transfers cleanly into a brand-new cold
`apps.sysout` process independently of `lisp.virtualmem`, read-only open recovers exact
Text card prose (dismissing an unexpected `Card has been edited` prompt with `Revert`),
and reopening a saved one-node Browser card lazy-loads `NCBROWSERCARD`/`NCGRAPHCARD`
and renders its saved graph without recomputation.

---

## Safe exits, saving, failures, and recovery

### Keep three exit and persistence concepts separate

1. **NoteFile persistence (`NC.CheckpointNoteFile` + `NC.CloseNoteFile`):** Writes your
   NoteCards database to `/state/notefiles/*.notefile`. Closing a NoteFile does **not**
   exit Medley or write `lisp.virtualmem`.
2. **Guest virtual-memory logout (`(IL:LOGOUT)` in a focused Exec):** Writes Medley's
   live memory image to `/state/lisp.virtualmem` and exits cleanly (outer Bubblewrap
   launcher exit `0`, `forced_stop=false`, `state_may_be_incomplete=false`). Keep three
   strict limits in mind
   ([launcher guide](../../../containers/medley/README.md#3-safe-logout-and-resume),
   [runtime evidence](../../medley/runtime.md#host-stop-versus-guest-logout-and-saving)):
   - To resume a saved desktop image later, pass `--resume` on the **same** desktop
     `--state-dir` **without** `--sysout apps` (`desktop.py --resume` cannot be
     combined with `--sysout apps` or `--sysout lisp`, and `medley-computer-use.py
     start` has no `--resume` flag).
   - A fresh launch *without* `--resume` refuses to start if `lisp.virtualmem` already
     exists in `--state-dir`; always pick a fresh `--state-dir` for a new session.
   - Seeing `lisp.virtualmem` on disk proves bytes were written, not that resuming an
     `apps.sysout` virtual-memory snapshot reconstructs Rooms or NoteCards state
     (`guest_save_verified=null`, `guest_persistence_verified=false` across all recorded
     `apps.sysout` runs).
3. **Host stop (never requests a Lisp save):** Interrupting Medley from the host does
   **not** request a guest Lisp save, discards any unsaved in-memory Lisp state (if a
   desktop `--state-dir` already held an earlier saved or resumed `lisp.virtualmem`,
   host interruption simply does not write an updated save), and leaves read-only base
   `apps.sysout` unchanged. The desktop launcher and headless harness behave distinctly:
   - **Interactive desktop (`containers/medley/desktop.py`):** Closing the outer
     `Xephyr` window or pressing `Ctrl+C` (`SIGINT`) terminates the outer launcher PID
     (with Bubblewrap tearing down the guest via `--die-with-parent`) and exits with an
     error message or status `130`; it does not write harness JSON stop flags.
   - **Headless harness (`scripts/medley-computer-use.py stop <session>`):** In the
     recorded schema-2 `stop` runs, the supervisor sent `SIGTERM` to the outer
     Bubblewrap launcher only (observed launcher return code `-15`, Xvfb exit `0`,
     no wrapper `SIGKILL` escalation), recorded `forced_stop=true` and
     `state_may_be_incomplete=true`, and left no `lisp.virtualmem` in those fresh
     generations' state directories
     ([runtime evidence](../../medley/runtime.md#host-stop-versus-guest-logout-and-saving)).

   Use a host stop deliberately when recovering from a stuck guest state or discarding
   a scratch experiment—never treat it as a Lisp logout or save.

### Verified failures, traps, and how to recover

| Symptom or trap | Why it happens | Verified recovery or safe habit |
| --- | --- | --- |
| Clicking **`NOTECARDS`** or **`ROOMS`** does not activate the feature | You clicked the **`DOCUMENTATION`** strip (which runs `Apps.ShowDoc` / external URLs blocked by `--unshare-net`) or sent an instantaneous synthetic click | Deliberately press, pause briefly, and release Left on the button under **`ACTIVATE FEATURES`** |
| Choosing **`Go to Room`** opens **`Select Room`** and **`Select Button Type`** instead | Releasing without first settling on `Go to Room` while Right-held dispatched the highlighted **`Make Door`** leaf (or cascade re-anchoring shifted rows) | Hold Right, dwell on the exact target label before releasing at the same point, and read the chooser title (`Go to room` vs. `Select Room`); release off-menu to cancel |
| Activating Rooms after NoteFile work makes **Exec (XCL)** unreachable | Witnessed in mixed-activation probe `med-desktop-test-t14n-c` | Keep Rooms and NoteCards in **separate fresh `apps.sysout` sessions**; end a stuck mixed session via host `stop` |
| Shipped example NoteFiles appear in `/state/notefiles/` | `/state/notefiles/` did not exist when `NOTECARDS` was activated | Always create an empty `notefiles/` directory inside your session's state directory *before* clicking `NOTECARDS` |
| Per-file **`New Cards`** / **`Special Cards`** controls are greyed out, or `NC.MakeNoteCard` returns `ARG NOT NoteFile` | Primary `NoteFile Ops → Create` leaves the file **closed**, and `NC.MakeNoteCard` requires an open NoteFile object rather than a filename string | Open the file first (in **NC FileBrowser**: `Recompute` → click the file row → `Open`; or in Exec: `(setq nf (il:\|NC.OpenNoteFile\| "..."))`) |
| Clicking **`Open`** in **NC FileBrowser** prints `No files are selected` | Creating via the icon does not refresh the browser, or no row is selected | Click **`Recompute`**, Left-click the `.notefile` row, then click **`Open`** |
| Programmatic Browser creation raises `TYPE-MISMATCH` in `CDR` via `FMEMB` | Passing a bare atom (such as `IL:*GRAPH*`) as `FORMAT` instead of a list (`nc-reopen-t146-write`) | Omit `FORMAT` to use the verified default (`(list (quote il:rootcards) (list rc) (quote il:depth) 1)`) |
| `(mapcar (lambda ...) all)` fails with `Undefined car of form LAMBDA` | Bare `(lambda ...)` form error witnessed in `nc-reopen-t146-reader` | Use the verified `LOOP` forms shown in Session C |
| **`Card has been edited`** popup appears on read-only Text reopen | Observed UI state in `nc-reopen-t146-reader` (cause uninvestigated) | Click **`Revert`**; the saved body stays visible and the file on disk remains unmodified |
| Typing `(IL:LOGOUT)` does not exit Medley (`med-apps-apps`) | **Exec (XCL)** was hidden or did not own the guest TTY | Left-click inside a visible **Exec (XCL)** first (after returning to `Original` if in Rooms), or terminate a disposable session via host `stop` (which does not request a Lisp save and records `forced_stop=true` / `state_may_be_incomplete=true` in the headless harness) |

---

## Where to go next

- [**A first session in Medley Interlisp**](guided-session.md) — the primary `full.sysout`
  hands-on tour covering `Exec (XCL)`, Background menu, SEdit, TEdit, FileBrowser,
  Inspector, Grapher, and `(IL:LOGOUT)` / `--resume`.
- [**Finding your way around Medley Interlisp**](orientation.md) — compact control
  reference for mouse buttons, guest TTY ownership, X11 key mapping, `{DSK}` vs.
  `{UNIX}`, and lifelines.
- [**Medley Interlisp application atlas**](applications.md) — finite map of every
  preloaded, activated, on-disk, and out-of-profile Medley facility plus the
  [Animated gesture guide](applications.md#animated-gesture-guide).
- [**What Medley's lisp, full, and apps images can do at boot**](../../medley/application-profiles.md)
  — profile comparison across `lisp.sysout`, `full.sysout`, and `apps.sysout`, plus
  the three reviewed `apps.sysout` runtime stills (`clos-browser-synthetic-class.png`,
  `rooms-operations-menu.png`, and `notecards-synthetic-card.png`).
- [**Medley `apps.sysout` desktop activation and input dispatch**](../../medley/apps-desktop-reimplementation-specification.md)
  — release-bounded A0/A1 specification, complete activation and menu trees, and the
  opt-in automated conformance oracle (`RUN_MEDLEY_APPS_DESKTOP=1 python3 -m unittest
  discover -s tests -p test_medley_apps_desktop.py` in
  [`tests/test_medley_apps_desktop.py`](../../../tests/test_medley_apps_desktop.py)).
- [**Reopening a saved Medley NoteFile in a fresh process**](../../medley/notecards-reopen.md)
  — full two-process NoteFile round-trip dossier, source analysis of `NCBROWSERCARD`,
  the reviewed cold-reopen Browser card excerpt (`notecards-cold-browser.png`), and
  local capture digests.
- [**Linked NoteCards and writable cold reopen in Medley**](../../medley/notecards-linked.md)
  — separate three-process NoteFile study exercising a FileBox, labeled links, writable
  cold reopen + text edits, and a four-node Browser card.
- [**Booting and probing Medley in private Xvfb**](../../medley/runtime.md) — harness
  command reference (`doctor`, `start --sysout`, `wait`, `stop`), isolation boundaries,
  and multi-profile boot provenance.

## How this tour maps to recorded sessions

All runtime claims above target one pinned Linux x86-64 distribution—[Medley release
`medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e)—using
archive `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` (`183,306,570` B,
SHA-256 `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`), read-only
base `apps.sysout` (`13,567,488` B, SHA-256
`ad8df51476b73d5b13353a28c8f90a3aa64936af803710de7e0b0e60a197f1c7`, unchanged after
every run), `APPS-INIT.LCOM` (`10,240` B, SHA-256
`4fc7d5834b2e9c19923e6bba038ba7442c4f0e7caf330bfe10b9c15dca0f6933`), Maiko `ldex`
(`1,285,520` B, SHA-256
`f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc`), and bundled
NoteCards `3596e769bc9f8682f865d2bdec99fbd1cb5438b3`. All sessions ran on Linux x86-64
inside private `1280 × 960 × 24` Xvfb (`MIT-SHM` absent, `XTEST` advertised, no TCP
listener, cookie-less connections rejected; `Medley` window ID `2097153`, `1222 × 822`)
and rootless Bubblewrap (`user`, `mount`, `PID`, `IPC`, `network`, and `UTS` namespaces,
read-only release tree, generation-private `/state`).

| Tour step or boundary | Recorded session / generation | Exit and persistence record | Primary evidence |
| --- | --- | --- | --- |
| Cold `apps.sysout` boot & logout | `med-profiles-t130-apps` / `000001-83d5c9684f56` (`verified-launch-plan`) | Guest `(IL:LOGOUT)` + passive `wait`, launcher `0`, `forced_stop=false`, `state_may_be_incomplete=false`; private `lisp.virtualmem` (`13,797,376` B, not resumed) | [Runtime evidence](../../medley/runtime.md#concurrent-three-profile-boot-and-logout-witness-lisp-full-apps) |
| Session A1 (Alternative 1): Slotted CLOS `DEFCLASS`/`MAKE-INSTANCE` | `med-apps-apps` / `000001-0274f51aa87a` (`legacy-launch-plan`; exclusive witness of the slotted class + `MAKE-INSTANCE` check before NoteCards work) | Host `stop` after later NoteFile checkpoint/close (`-15`, `forced_stop=true`, `state_may_be_incomplete=true`, no private `lisp.virtualmem`) | [Application profiles](../../medley/application-profiles.md#clos-available-at-boot) |
| Session A1 (Alternative 2): Zero-slot `DEFCLASS`, `CLOS-browser` (and separate later Rooms activation + door return) | `med-apps-workflows` / `000001-0f2ba6f57630` (`verified-launch-plan`; zero-slot `museum-sample`, no `MAKE-INSTANCE`, jump-on-release door path only) | Guest `(IL:LOGOUT)`, launcher `0`, `forced_stop=false`, `state_may_be_incomplete=false`; private `lisp.virtualmem` (`13,885,952` B, not resumed) | [Application profiles](../../medley/application-profiles.md#clos-available-at-boot), [Asset catalog `#clos-browser-synthetic-class`](../../assets/medley-screenshots/index.md#clos-browser-synthetic-class), [`#rooms-operations-menu`](../../assets/medley-screenshots/index.md#rooms-operations-menu) |
| Session A2: Settled `Go to Room` vs. `Make Door` discriminator (separate fresh boots, no `CLOS-browser`) | `med-rooms-t14n` / `000001-63275582f56a` & automated `med-desktop-test-t14n-d-rooms` / `000001-364128416b39` (`verified-launch-plan`; interactive run uses `"Museum Test"`, automated run uses `"Desktop room"`) | Guest `(IL:LOGOUT)` + passive `wait`, launcher `0`, `forced_stop=false`, `state_may_be_incomplete=false`; private `lisp.virtualmem` not resumed | [Desktop spec `#rooms`](../../medley/apps-desktop-reimplementation-specification.md#rooms), [`#preserved-system-comparison-and-provenance`](../../medley/apps-desktop-reimplementation-specification.md#preserved-system-comparison-and-provenance) |
| Session B: Interactive `Create` (closed), `ARG NOT NoteFile`, NC FileBrowser `Recompute`/select/`Open`, Text + Browser dispatch | `med-apps-apps` / `000001-0274f51aa87a` (`legacy-launch-plan`); automated `med-desktop-test-t14n-d` / `000001-1a8b2478925f` (`verified-launch-plan`); empty-selection `Open` in `med-desktop-t14n` / `000001-828138e8089b` | `med-apps-apps`: host `stop` (`-15`, `forced_stop=true`, no sysout; closed `museum.notefile` `41,631` B); `med-desktop-test-t14n-d`: guest `(IL:LOGOUT)`, launcher `0`, `forced_stop=false` (closed `desktop.notefile` `43,421` B) | [Application profiles](../../medley/application-profiles.md#notecards-activation-does-not-create-a-note), [Desktop spec](../../medley/apps-desktop-reimplementation-specification.md#preserved-system-comparison-and-provenance), [Asset catalog `#notecards-synthetic-card`](../../assets/medley-screenshots/index.md#notecards-synthetic-card) |
| Session B & C: Two-process NoteFile creation, checkpoint/close, and cold read-only Text + one-node Browser reopen | `nc-reopen-t146-author` / `000001-8c89f93cf403` and `nc-reopen-t146-reader` / `000001-f74454f9b935` (`verified-launch-plan`); creation-time `FORMAT` error control `nc-reopen-t146-write` / `000001-a598f6a7ff79` | Author & reader: guest `(IL:LOGOUT)` + passive `wait`, launcher `0`, `forced_stop=false`; `reopen.notefile` (`43,434` B, SHA-256 `3307b46a...`) unchanged across read-only reopen; control: host `stop` (`-15`) | [NoteFile reopen](../../medley/notecards-reopen.md#runtime-and-capture-provenance), [Asset catalog `#notecards-cold-browser`](../../assets/medley-screenshots/index.md#notecards-cold-browser) |
| Mixed Rooms-after-NoteCards warning | `med-desktop-test-t14n-c` / `000001-0455cf3235ad` | Host `stop` after prior Exec became unreachable following mixed activation | [Desktop spec `#preserved-system-comparison-and-provenance`](../../medley/apps-desktop-reimplementation-specification.md#preserved-system-comparison-and-provenance) |

**Media reuse note:** No new screenshots are published or embedded on this page. The
four reviewed `apps.sysout` excerpts (`clos-browser-synthetic-class.png`,
`rooms-operations-menu.png`, and `notecards-synthetic-card.png` in
[application profiles](../../medley/application-profiles.md), plus
`notecards-cold-browser.png` in [NoteFile reopen](../../medley/notecards-reopen.md))
are approved solely for their respective evidence dossiers under
[the museum's capture-specific rights review](../../screenshot-publication-rights-review.md)
and are linked there with their full provenance and fair-use notices rather than
re-embedded here.

**Open boundaries (scoped to this walkthrough; TODO):** Outside the verified steps of
this `apps.sysout` tour are resuming an `apps.sysout`-saved `lisp.virtualmem` across a
restart, `CLOS Browse Class → all in a package` and class-graph editing, Rooms
middle-button/Copy/baggage chords and suite persistence (including whether installed
doors persist across logout/reboot), `NoteFile Ops → Create and Open`, the root cause
of the read-only Text `Card has been edited` prompt, and safe mixed activation of Rooms
and NoteCards in a single session. Likewise, this one-node read-only NoteCards
walkthrough does not exercise multi-node linked Browser graphs, FileBoxes, or writable
NoteFile reopening—see the separate three-process study in
[Linked NoteCards and writable cold reopen in Medley](../../medley/notecards-linked.md)
for those workflows (editing a Browser graph after reopen, cross-file links, and
shipped example NoteFiles remain untested there as well).

Last verified: 2026-12-13.
