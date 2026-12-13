---
type: Guided Tour
title: A first session in Medley Interlisp
description: A linear hands-on tour through Medley's Exec (XCL), background menu gesture, SEdit live editing, TEdit save and reopen, FileBrowser, Inspector, Grapher, and safe logout and resume.
tags: [medley, interlisp, common-lisp, sedit, tedit, filebrowser, inspector, grapher, tour, animation, user-story]
timestamp: 2026-12-13T05:49:00Z
---

# A first session in Medley Interlisp

**What you will do:** Sit down at Medley Interlisp as a museum curator building a tiny
exhibit kit. Starting in one interactive Lisp window, you will define a label maker and
reuse its live list result, practice Medley's press-and-hold Background menu without
accidentally launching anything, modify a live Lisp function in memory with **SEdit**,
contrast that by saving and reopening a native document in **TEdit**, refresh a
disposable directory in **FileBrowser**, pull a live nested value back into the Exec
from **Inspector**, box a node in **Grapher**, and finish by saving your live image
cleanly with `(IL:LOGOUT)` and resuming it later.

**What you are running:** This tour targets one pinned Linux x86-64 release—[Medley
`medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e)
([Medley `635f9f8f`](https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57),
[Maiko `9259716e`](https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40)
classic X11 `ldex`)—cold-launched from the packaged read-only `full.sysout` with
`MEDLEYDIR-INIT.LCOM` inside the museum's rootless Bubblewrap sandbox. *Maiko* is the
virtual machine that runs Medley on modern Linux; a *sysout* is a saved Lisp memory
image. Follow the [Medley launcher guide](../../../containers/medley/README.md) to fetch
and verify the archive, then launch either:

- **Interactive desktop (recommended for working straight through):**
  `python3 containers/medley/desktop.py --state-dir build/research/medley-dist/desktop-state`
  opens one nested `Xephyr` window titled **Medley (isolated)**.
- **Headless private Xvfb (for reproducing individual recorded probes):**
  `python3 scripts/medley-computer-use.py start <session>` boots a fresh disposable
  generation in an isolated `1280 × 960 × 24` Xvfb server (`Medley` client `1222 × 822`).
- **Automated continuous replay (Stops 1–7 plus `(IL:LOGOUT)` in one fresh generation):**
  `python3 scripts/medley-tour.py [med-tour-<unused>]` replays this pinned `full.sysout`
  walkthrough end to end through `scripts/medley-computer-use.py` using only private
  harness input and synthetic fixtures, then waits passively for clean logout (it does
  not exercise `--resume`).

Keep [Finding your way around Medley Interlisp](orientation.md) open as a compact
control reference and use the [Medley Interlisp application atlas](applications.md)
afterward for tools outside this `full.sysout` walkthrough.

## Before touching anything: one story, two kinds of recorded evidence

Three habits will keep you oriented throughout this session:

1. **Everything lives inside one host window.** Medley draws its own overlapping
   windows, menus, and editors inside a single X11 client. Moving the pointer over a
   window does **not** move keyboard focus: keystrokes go to whichever Lisp process
   currently owns the **guest TTY**. Left-click inside a window before typing into it.
2. **Three mouse buttons mean three different jobs.** X11 buttons 1, 2, and 3 map to
   Medley's **Left** (*red*), **Middle** (*yellow*), and **Right** (*blue*) buttons.
   Popup menus are **press-and-hold**: hold a button down, slide onto an entry, and
   release to invoke it—or slide **outside** the menu grid before releasing to cancel.
3. **Separate per-stop witnesses plus one continuous replay.** The reviewed screenshots,
   animation, and per-stop dossiers below were recorded on **separate fresh cold-launched
   `full.sysout` generations**, including optional error probes (the TEdit focus trap and
   FileBrowser's `See` failure). **Separately**, the deterministic replay driver
   [`scripts/medley-tour.py`](../../../scripts/medley-tour.py) verified **Stops 1–7 and
   the `(IL:LOGOUT)` save-and-exit half of Stop 8 consecutively inside one cold-launched
   `full.sysout` generation** (`med-tour-t149-verify` / `000001-84e3a4d4dead`). Resuming
   a saved `lisp.virtualmem` always requires a separate boot via `desktop.py --resume` or
   `containers/medley/run.py --resume` because `scripts/medley-computer-use.py start` has
   no `--resume` option. See
   [How the story maps to recorded sessions](#how-the-story-maps-to-recorded-sessions)
   and [Continuous single-generation replay (`scripts/medley-tour.py`)](#continuous-single-generation-replay-scriptsmedley-tourpy).

If you replay any stop with scripted XTEST input (`scripts/medley-computer-use.py`),
always move the pointer *before* changing button state and separate `--phase down` and
`--phase up` with a brief pause (roughly `0.25–0.6 s`). Maiko's button events do not
carry cursor coordinates into its event ring, and instantaneous synthetic clicks missed
in several recorded witnesses ([input and windows](../../medley/input-and-windows.md#x-pointer-to-guest-window-and-menu)).
Inside one continuous session, shared window and Grapher popups also remember the last
selected item's vertical offset (`CHANGEOFFSETFLG`), so always follow menu labels
visually rather than memorizing fixed screen coordinates.

## 1. Focus the Exec, define a label maker, and reuse its live result

**What you see:** When `full.sysout` finishes booting, four elements appear inside the
single `Medley` window: a stippled gray desktop background, a **PromptWindow**, a Medley
logo panel, and an upper-left window titled **Exec (XCL)**. An *Exec* is Medley's
interactive Lisp prompt: it reads an expression, evaluates it, and prints the result.
`XCL` identifies the Xerox Common Lisp executive used in this window (package
`XCL-USER`, readtable `XCL`). Wait until a numbered prompt appears (recorded sessions
started at `2>`).

**What to do:** Left-click inside **Exec (XCL)** near the prompt. This directs keyboard
input to the existing window; it does not create a new window or change modes. Type this
definition on one line, lowercase as shown:

```lisp
(defun museum-label (name) (list 'exhibit name))
```

Do **not** press `Return`. In `Exec (XCL)`, typing the final `)` of a complete
parenthesized list form submits it immediately. Here `defun` defines a one-argument
function named `museum-label`, `(list 'exhibit name)` builds a two-element list, and the
apostrophe (`'`) *quotes* `exhibit` so Lisp keeps it as literal symbol data instead of
reading a variable.

**What happens:** The Exec prints `MUSEUM-LABEL` (Common Lisp prints ordinary symbol
names in uppercase) and advances to prompt `3>`. Now call the function on the quoted
symbol `medley`, again with no `Return`:

```lisp
(museum-label 'medley)
```

The Exec prints `(EXHIBIT MEDLEY)`—a single Lisp list containing two symbols—and
advances to `4>`. Next, pull out the second element of that live list without retyping
it:

```lisp
(second *)
```

Here `*` is not multiplication (which sits first inside parentheses, as in `(* 2 3)`).
As a standalone variable in Common Lisp, `*` always holds the primary Lisp value
returned by the previous evaluation. `SECOND` reads its second element, so the Exec
prints `MEDLEY` and waits at `5>`.

![Medley Exec (XCL) transcript showing prompts 2 through 5: defining museum-label, calling (museum-label 'medley) to produce (EXHIBIT MEDLEY), and evaluating (second *) to print MEDLEY.](../../assets/medley-screenshots/exec-label.png)

*Runtime observation, 2026-12-13 UTC: native-scale 325 × 98 excerpt from **Exec (XCL)**
in the pinned `full.sysout` after defining `museum-label`, calling
`(museum-label 'medley)`, and extracting `MEDLEY` with `(second *)`. Credit
Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and
respective rights holders. Published as
[fair-use evidence](../../screenshot-publication-rights-review.md#medley-exec-define-call-and-reuse-a-value),
without vendor endorsement and excluded from repository-wide licenses. See the
[capture and replay record](../../assets/medley-screenshots/index.md#exec-label).*

*Scope note:* Immediate submission at `)` was witnessed for complete parenthesized list
forms in `Exec (XCL)` (matching the [pinned `CMLEXEC` line reader](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L474-L490));
do not generalize that rule to bare atoms or other Exec profiles without testing them.

**What you learned:** You defined a live function in memory without touching a file,
submitted complete list forms in `Exec (XCL)` on the closing parenthesis, and operated
directly on the returned Lisp object through `*`.

## 2. Open and cancel the Background menu

Before opening editors and browsers, practice the menu gesture you will use everywhere—
and the safest escape hatch in Medley: canceling a popup without running a command.

**What to do:** Move the pointer onto an empty patch of the stippled gray desktop
background (away from **Exec (XCL)**, **PromptWindow**, and the logo). Press and **hold**
the **Right** button (X button 3). Do not release yet.

**What happens:** Medley opens its 11-item **Background menu**: `DInfo`, `FileBrowser`,
`Chat`, `PS Orientation`, `Idle`, `SaveVM`, `Snap`, `Hardcopy`, `EXEC`, `PSW`, and
`TEdit` (witnessed on `full.sysout` in both `med-input-t12d` and
`med-visual-xcl-tour-t13g`). While keeping the Right button held:

1. Slide onto `EXEC`—the row highlights in inverse video, showing what would run if you
   released now.
2. Slide back **outside** the menu grid—the highlight clears.
3. Release the Right button—the menu disappears and nothing launches.

![Medley's background menu opens; the EXEC row highlights, clears, and the menu closes.](../../assets/medley-screenshots/background-menu-gesture.gif)

*Runtime observation, 2026-12-13 UTC: native-scale 113 × 160 teaching animation from the
pinned `full.sysout` retaining five ordered action-boundary frames across three distinct
visual states (3.15 s loop)—not a continuous real-time recording. Hold Right on empty
desktop, move over `EXEC` without selecting it, move outside the menu, and release to
dismiss. This crop omits a visible cursor and does not establish submenu opening or
command execution. Credit Interlisp.org, Xerox, Venue, John Sybalsky, and other
historical contributors and respective rights holders. Published as
[fair-use evidence](../../screenshot-publication-rights-review.md#medley-background-menu-gesture-animation),
without affiliation or endorsement and excluded from repository-wide software and
content licenses; publication grants no sublicense in the underlying interface. See
[capture and encoding provenance](../../assets/medley-screenshots/index.md#background-menu-gesture).*

*Source and atlas notes:* Separately from this runtime capture, pinned
[`DOBACKGROUNDCOM` in `sources/WINDOW`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L727-L750)
implements the background-menu branch when no window lies under the cursor. The same
clip is repeated as a quick control reminder in the application atlas's
[Animated gesture guide](applications.md#animated-gesture-guide).

**Recovery and sandbox boundaries:** Moving off a popup grid before releasing cancels
window and application menus too (witnessed on SEdit's and TEdit's title-bar menus).
Keep in mind that a label appearing in the Background menu does not mean every backing
service exists inside the museum's `--unshare-net` sandbox: `Chat` has no network or
host shell, and `Hardcopy → To a printer` has no configured printer
([orientation](orientation.md#files-sysouts-saving-and-safe-boundaries)).

**What you learned:** Medley's menus are press-and-hold popups that track the pointer
while held and cancel cleanly when you release outside the menu grid.

## 3. Edit a live function in SEdit and commit it into memory

On CADR and Genera, Zmacs edits both code and prose in one editor. Medley splits those
jobs: **SEdit** is a graphical *structure editor* that edits live Lisp definitions in
memory rather than plain-text source files.

**What to do:** Click inside **Exec (XCL)** to make sure it owns the guest TTY, then
enter these three forms one at a time (each submits on its closing `)` with no
`Return`):

```lisp
(defun museum-edit-witness (x) (+ x 42))
(museum-edit-witness 8)
(progn (il:editmode 'il:display) (il:editf museum-edit-witness))
```

Notice the `IL:` prefix: while sitting in Xerox Common Lisp (`Exec (XCL)`), classic
Interlisp functions live in the `INTERLISP` (`IL`) package. Before SEdit opens,
`(museum-edit-witness 8)` prints `50`.

1. **Sweep out SEdit's window:** Because no existing SEdit region is open, Medley waits
   for you to mark a rectangle. Move to an open upper-left corner (`(620,250)` in the
   recorded witness), press and hold **Left**, drag to an opposite corner (`(1110,550)`),
   and release **Left** (if scripting, pause briefly—roughly `0.6 s` after positioning
   and `0.4 s` before releasing). A window titled
   `SEdit MUSEUM-EDIT-WITNESS Package: XCL-USER` opens showing `(+ X 42)`, and the guest
   TTY transfers automatically to SEdit.
2. **Insert a new operand structurally:** Press and release **Middle** at the first
   digit of `42` (`(648,295)` in the witness), then type `73`. Notice what happens:
   SEdit **inserts `73` as a separate operand before `42`**, turning the body into
   `(+ X 73 42)` and prefixing the title bar with `*` to show uncommitted edits—it does
   not overwrite `42` character by character.
3. **Commit into live memory:** Press **`Ctrl+X`** (`Done`, without compile). The
   PromptWindow announces `New FUNCTIONS definition for MUSEUM-EDIT-WITNESS.`, the
   leading `*` disappears, SEdit stays open, and the guest TTY returns to **Exec**.
4. **Verify immediately in Exec:** Type `(museum-edit-witness 8)`—with no second
   `DEFUN`, no explicit re-evaluation of the body, and no file load. It prints **`123`**.

**Title-bar contrast and closing:** To compare the two window layers on the *exact same
title bar*, hold **Middle** on SEdit's title bar **before pressing `Ctrl+X`, while SEdit
still owns the guest TTY**, to open SEdit's own `Commands` menu (slide off and release to
cancel). In the continuous replay probes (`med-tour-t149-guard`), holding Middle *after*
`Ctrl+X` had returned the TTY to Exec did not open `Commands`, even after clicking the
title bar first; moving that optional hold before `73` and `Ctrl+X` succeeded in
`med-tour-t149-verify`. Afterward—once `Ctrl+X` has committed and `(museum-edit-witness
8)` prints `123`—hold **Right** on the same title bar to open Medley's generic Window
menu (`Close`, `Snap`, `Paint`, `Clear`, `Bury`, `Redisplay`, `Hardcopy`, `Move`,
`Shape`, `Shrink`), slide to **`Close`**, and release
([SEdit input ownership](../../medley/input-and-windows.md#sedit-which-layer-owns-a-binding)).

**Blockers and recovery:** Sweeping too small a rectangle or combining rapid synthetic
button transitions triggers a region-too-small error (observed in preliminary run
`med-editors-t131`; an inadequate `ed` region also entered a debugger in
`med-input-t12d`). Sweep a generous rectangle deliberately, or pass an explicit region
to `sedit:sedit` as documented in
[input and windows](../../medley/input-and-windows.md#runtime-observations-and-reproduction).

**Evidence and limits:** See the full runtime trace, source links, and reviewed Exec
evaluation still (`sedit-edit-evaluation.png`) in
[SEdit: change the live function and complete the edit](../../medley/editor-workflows.md#sedit-change-the-live-function-and-complete-the-edit).
This stop proves live definition installation after `Done` (`Ctrl+X`); it does not test
File Package source saving, `Done & Compile` (`C-C`), `Abort` (`M-A`), or reloading the
edit after a restart.

**What you learned:** SEdit edits live Lisp structure directly in memory; `Ctrl+X`
(`Done`) installs the updated definition into the running image without touching a
source file, and Middle vs. Right on the same title bar reach two different layers of
the window system.

## 4. Write, Put, Quit, and Get a native document in TEdit

SEdit changed a function inside Lisp memory. **TEdit** is Medley's separate formatted
document editor, and its save model writes a document file to disk.

**What to do:** Click inside **Exec (XCL)** and open a blank TEdit window with a
predictable size (passing `NIL` as the first argument opens a scratch document instead
of treating a string as a filename):

```lisp
(il:tedit nil (il:createw (il:createregion 580 120 520 350) "Museum TEdit"))
```

The closing `)` submits the form and switches keyboard ownership to `Tty TEdit`.

1. **Type two scratch lines:** Type `Sparrow trail: text written in TEdit.`, press
   `Return`, and type `Second line: reopen witness 73.`. A leading `*` appears in the
   title bar to mark unsaved text.
2. **Save with Put:** Hold **Middle** on TEdit's title bar to open TEdit's command menu.
   (Right-clicking in the text body does not open a menu, and Right-holding on the title
   bar opens Medley's generic Window menu instead—slide off and release if you open it
   by mistake.) Slide to the root **`Put`** item (not its `Plain-Text` submenu) and
   release Middle. At `Put to:`, type `{UNIX}<state>museum-tedit-witness.tedit` and
   press `Return`.
   - The prompt reports `Put to {UNIX}<state>museum-tedit-witness.tedit...done`, the `*`
     clears, and the title changes to `Tedit {UNIX}<state>museum-tedit-witness.tedit`.
   - *Device and format note:* Inside the sandbox, `/state` is your single writable
     directory. Prefixing `{UNIX}` writes a literal POSIX filename with no Interlisp
     version numbers (unlike `{DSK}` in the next stop; see
     [host files](../../medley/host-files-reimplementation-specification.md)). The
     resulting host file (`1,246` bytes; SHA-256
     `13a78a0ec6e30d88cb8110bc16174567fba1565c4f1bb68c2e8cd189a7e8312e` in standalone
     `med-tedit-t131`, `c6ba3bee4ddfd85c7c7fbb4890ff9e822b3b04db5aa1c1439c8d7e1a7faa7276`
     in continuous `med-tour-t149-verify`) is a native TEdit version-3 binary document
     ending in trailer `0x7aba`—not plain text, even though its opening text bytes are
     ASCII-readable. Its SHA-256 changes across runs because
     [`\TEDIT.PUT.TRAILER`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-FILE#L2047-L2065)
     embeds a per-run big-endian `IDATE` word immediately after `DATE:` at byte offset
     `1229`.
3. **Quit and open an empty second editor:** Hold **Middle** on the title bar, slide to
   **`Quit`**, and release. The original window closes immediately. Left-click inside
   **Exec (XCL)** and launch a fresh, blank editor under a new title:
   ```lisp
   (il:tedit nil (il:createw (il:createregion 580 120 520 350) "Museum Reopen"))
   ```
4. **Reopen with Get:** Hold **Middle** on the new window's title bar, slide to root
   **`Get`**, and release. At `GET from:`, type
   `{UNIX}<state>museum-tedit-witness.tedit` and press `Return`. Both lines reappear in
   `TEdit#2` under the file-qualified title with no dirty `*`. If you are continuing
   straight to Stop 5 in the same session, hold **Middle** on the title bar and choose
   **`Quit`** again to clear `TEdit#2` cleanly (as `scripts/medley-tour.py` does).

**Blocker and recovery (the guest TTY focus trap):** Moving the pointer back over
**Exec (XCL)** without clicking does **not** return keyboard input to the Exec! In the
recorded witness (`med-tedit-t131`), typing `(IL:LOGOUT)` after merely moving the
pointer inserted `(IL:LOGOUT)` straight into TEdit as document text instead of running
it. **How to recover:** hold **Middle** on TEdit's title bar and choose **`Quit`**.
Because the buffer now has unsaved edits, TEdit prompts
`Not saved yet; LEFT to Quit anyway.` Left-click inside TEdit to discard the accidental
text and close the window, then **Left-click inside Exec (XCL)** to reclaim the TTY.

**Evidence and limits:** See the full witness, file-byte verification, and reviewed
`Put`-done still (`tedit-put-completed.png`) in
[TEdit: Put a native document and Get it into a new editor](../../medley/editor-workflows.md#tedit-put-a-native-document-and-get-it-into-a-new-editor).
This stop verifies saving and reopening scratch text within the same guest boot; rich
formatting (`Looks`) and cold-start reopening were not tested.

**What you learned:** TEdit persists native documents to files via Middle-title `Put`
and `Get` rather than modifying live Lisp definitions, and you practiced recovering when
a window keeps the guest TTY after the pointer leaves it.

## 5. Enumerate and refresh a disposable directory in FileBrowser

Now inspect files on disk through Medley's native directory browser, **FileBrowser**.

**Safe fixture first:** Never point FileBrowser at a host home directory or files you
want to protect. Inside your session's private writable state directory (`/state` inside
the sandbox—your `--state-dir` for `desktop.py`, or the active generation's `guest/`
directory for `medley-computer-use.py`), create a disposable `browser-demo/` folder with
two short ASCII files (each ending with LF):

- `alpha.txt`: `ALPHA: one\n` (SHA-256 `5fd709f93105e95ee2dca244f0eb3f09dc454567264ffb1ee0ef4dfa09866180`)
- `beta.txt`: `BETA: two\nextra line\n` (SHA-256 `c30b869c8730552c6750071408a47fc310a252910918c362de6a2c68027d704e`)

Keep a third file—`gamma.txt` (`GAMMA: three\n`, SHA-256
`8c8866ca41632e6cb6f66495cf54314e08c2789faeba67d07333695115a6bcbc`)—ready to add *after*
the browser opens.

**What to do:** Left-click **Exec (XCL)** and open FileBrowser on the disposable folder
using the `{DSK}` device:

```lisp
(il:filebrowser "{DSK}/state/browser-demo/*" nil (list 440 220 600 370))
```

**What happens:** FileBrowser normalizes the title to
`{DSK}<state>browser-demo>*.*;*` and lists `alpha.txt;1` and `beta.txt;1` (`Total: 2 / 2
pages`, `Deleted: 0 / 0 pages`) under **Name**, **Pages**, **Created**, and **Author**,
with the **FB Commands** strip attached on the right. The `;1` suffix comes from `{DSK}`
version-number semantics even though the host files carry no version suffix
([host files](../../medley/host-files-reimplementation-specification.md)).

1. **Select a row and peek at Sort:** Left-click `beta.txt;1` (using a brief hold if
   scripted; an instantaneous synthetic click missed in the witness). A small selection
   triangle appears beside the filename. Clicking **`Sort`** opens a popup offering
   `Name`, `SIZE`, `CREATIONDATE`, and `AUTHOR`; click outside it to dismiss without
   re-sorting.
2. **Add a file and refresh manually:** Create `gamma.txt` inside `browser-demo/`.
   Notice the listing does not update by itself—FileBrowser enumerates on demand rather
   than watching the filesystem. Left-click the main **`Recompute`** entry on the left
   side of its row (away from its submenu arrow). `gamma.txt;1` appears and the tally
   updates to `Total: 3 / 3 pages`.
3. **Close the browser:** Hold **Right** on FileBrowser's title bar, slide to
   **`Close`**, and release. The attached prompt, table, counters, and command strip
   disappear; Medley itself stays running.

**Known blocker and safety boundary:** In the museum's `full.sysout` witness, clicking
**`See`** on selected `beta.txt;1` failed with `Failed because Illegal font family` and
a `DEFAULTFONT` diagnostic in the browser prompt. The dedicated follow-up dossier
([Why Medley FileBrowser See fails on plain text](../../medley/filebrowser-see.md),
summarized in
[browsing and inspection](../../medley/browsing-and-inspection.md#filebrowser-make-a-directory-listing-current))
traced that failure to `TEDIT-SEE` requesting a `PDF` font component against PostScript
metrics (`fonts/medleypostscriptfonts/`) omitted from the packaged release, and verified
a scoped, session-local display-only `LET` around `IL::TEDIT-SEE` for reading a private
plain-text file—without altering `DEFAULTFONT`, FileBrowser's **`See`** menu item, the
release tree, or the launcher. Use **`Recompute`**—not **`See`**—as the working
FileBrowser step here, and avoid destructive items (`Delete`, `Expunge`) outside
disposable fixtures.

**Evidence:** See the full witness, source comparison, and reviewed post-`Recompute`
still (`filebrowser-recomputed.png`) in
[FileBrowser: make a directory listing current](../../medley/browsing-and-inspection.md#filebrowser-make-a-directory-listing-current).

**What you learned:** FileBrowser presents `{DSK}`-versioned directory listings with an
attached command strip, requires manual `Recompute` after external directory changes,
and closes independently through the generic Right-title Window menu.

## 6. Inspect a live association list and hand a value back to the Exec

FileBrowser acted on files; **Inspector** opens live Lisp objects in memory and lets you
pass a selected sub-object straight back to your Exec—not as copied screen characters,
but as the actual Lisp value.

**What to do:** Left-click **Exec (XCL)** and open Inspector on a freshly allocated
association list (a list of entries whose first element acts as a key), so you never
risk touching system data:

```lisp
(il:inspect (list (list :alpha 11) (list :beta 22)) nil (il:createw (il:createregion 510 290 340 220) "Synthetic list"))
```

1. **Choose how to view the list:** Because the second argument (`ASTYPE`) is `nil`,
   Inspector pops up a viewer chooser (**DisplayEdit**, **TtyEdit**, **Inspect**,
   **As a record**, **As an ALIST**). Select **`As an ALIST`** (use explicit press and
   release if scripted; an instantaneous click missed in the witness). The rows render
   as `:ALPHA (11)` and `:BETA (22)`. (Each entry's `CAR` is the key and its `CDR` is
   the value, which is why the value is the one-element list `(11)` rather than `11`.)
   If the Exec partly overlaps the inspector, left-click the inspector's title bar to
   raise it.
2. **Select a value and transfer it to `IL::IT`:** Left-click the first **value** `(11)`
   —not the key `:ALPHA`. `(11)` highlights in inverse video. Hold **Middle** on the
   Inspector's title bar (showing `ReFetch`, `IT←datum`, `IT←selection`, `Add tag`),
   slide to **`IT←selection`**, and release.
3. **Read the live value in Exec:** Left-click inside **Exec (XCL)** and type:
   ```lisp
   (identity il::it)
   ```
   It prints `(11)`—the exact live one-element list you highlighted in Inspector, bound
   to the Lisp variable `IL::IT`.
4. **Tag the window without mutating the object:** Hold **Middle** on the Inspector's
   title bar again, choose **`Add tag`**, type `Museum` at the `Tag>` prompt, and press
   **`Return`** (unlike complete list forms in Exec, this line prompt requires `Return`).
   The title bar gains the prefix `Museum:` (`Museum: ((ALPHA 11) (BETA 22))`) while the
   underlying list remains unchanged.
5. **Close the inspector:** Hold **Right** on the title bar, slide to **`Close`**, and
   release.

**Safety boundary:** Inspector's property menu also offers `Set`, and Xerox's manual
explicitly warns that Inspector provides **no undo**. This stop inspects, transfers, and
tags without mutating any Lisp object.

**Evidence:** See the full witness and reviewed tagged-selection still
(`inspector-tagged-value.png`) in
[Inspector: return a live selection to the Exec](../../medley/browsing-and-inspection.md#inspector-return-a-live-selection-to-the-exec).

**What you learned:** Inspector exposes structured views of live Lisp data, uses
Middle-title **`IT←selection`** to hand a selected object straight into `IL::IT` for
further Lisp computation, and lets you label windows with `Add tag` without modifying
the inspected value.

## 7. Draw and box a node in Grapher

Medley also includes a reusable interactive diagram editor, **Grapher**, which underlies
MasterScope call graphs, Spy profiles, NoteCards browsers, and the CLOS Class Browser.

**What to do:** Left-click **Exec (XCL)** and display a small editable tree.
`LAYOUTSEXPR` turns each list's first element into a parent label and the remaining
elements into children (an atom is a leaf); the final `t` turns on interactive editing:

```lisp
(il:showgraph (il:layoutsexpr '(root (left leaf) right)) (il:createw (il:createregion 575 300 350 220) "Synthetic tree") nil nil t t)
```

**What happens:** **Synthetic tree** opens with `ROOT` linked to `RIGHT` above and
`LEFT` below, and `LEFT` linked to `LEAF`. (Notice the vertical sibling order does not
match the printed input order; do not assume a general sibling-order contract from this
example.)

1. **Box the root node:** Hold **Right inside the white graph body**—not on the title
   bar! Inside an editable graph, Right opens Grapher's own edit menu instead of the
   generic Window menu. Slide to **`Border`** and release. The PromptWindow asks you to
   pick a node. Left-click **`ROOT`**. A rectangle appears around `ROOT`, leaving the
   other labels and edges untouched. (Clicking a node during an armed `Border` prompt
   uses Grapher's modal node reader rather than an ordinary node-selection callback.)
2. **Exit Grapher:** Hold **Right** inside the white graph body again, slide to
   **`STOP`**, and release. The graph window closes cleanly. Because popup placement can
   shift between invocations, follow the **`STOP`** label rather than a fixed coordinate.

![Three Grapher views: lower edit menu with Border available, unboxed ROOT after the menu disappears, and boxed ROOT after choosing the node.](../../assets/medley-screenshots/grapher-border-action-boundaries.gif)

*Runtime observation, pinned `full.sysout` (2026-12-13 UTC): native-scale 182 × 89 teaching animation retaining three chronological action-boundary frames (90/85/115 cs, 2.90 s edited loop)—not a continuous real-time recording. The first frame precedes pointer motion to **Border**, so **STOP** is still highlighted and no command has been selected. After releasing on **Border**, `ROOT` remains unboxed until the separate left click on `ROOT` draws the box. The crop omits the prompt and cursor; no frame shows **Border** highlighted, and the loop reset is not a guest undo. Interface credited to Interlisp.org, Xerox, Venue, John Sybalsky, and other historical contributors and respective rights holders; reproduced for scholarship under U.S. fair use per the [capture-specific rights review](../../screenshot-publication-rights-review.md#medley-grapher-border-action-boundaries), with no affiliation or endorsement implied and excluded from repository-wide software and content licenses. See [capture and encoding provenance](../../assets/medley-screenshots/index.md#grapher-border-action-boundaries).*

**Non-claim note:** In the recorded witness, trying `Directed` on this synthetic tree
produced no clear visual change, so `Border` is the verified visual edit; other edit
menu items (moving nodes, adding/deleting links, relabeling) were not exercised here.

**Evidence:** See the full runtime trace, source comparison, and raw witness digests in
[Grapher: make one node stand out](../../medley/browsing-and-inspection.md#grapher-make-one-node-stand-out)
(which links back to this Stop 7 clip rather than repeating the superseded static still).

**What you learned:** Inside an editable Grapher window, Right-hold in the body opens
Grapher's own edit menu, `Border` arms a modal node pick, and `STOP` closes the graph.

## 8. Save your session cleanly—and resume it safely

Medley draws a sharp line between **saving and exiting from inside Lisp** and **stopping
the container from the host**. Do not confuse the two.

### Save your live image and exit cleanly

1. **Left-click inside Exec (XCL)** to be certain the Exec owns the guest TTY (remember
   the TEdit focus trap in Stop 4).
2. Type the Interlisp logout form (again, the closing `)` submits it immediately):
   ```lisp
   (IL:LOGOUT)
   ```

Medley writes its live virtual memory to `/state/lisp.virtualmem` inside your
`--state-dir` and exits cleanly (outer Bubblewrap launcher return code `0`,
`forced_stop=false`, `state_may_be_incomplete=false` in the museum's logout witnesses).

### Resume that saved image later

The headless computer-use harness (`scripts/medley-computer-use.py`) has **no `--resume`
option**—every harness `start` cold-boots a fresh generation from a read-only base
sysout. To repeat this save-and-resume step, launch interactively with `desktop.py` (or
directly with `containers/medley/run.py`), pointing at the **same** desktop
`--state-dir` and passing `--resume` explicitly:

```sh
python3 containers/medley/desktop.py --state-dir build/research/medley-dist/desktop-state --resume
```

Keep four safety rules from the
[Medley launcher guide](../../../containers/medley/README.md#3-safe-logout-and-resume)
in mind:

- **Existing saves are protected from accidental overwrite:** a fresh launch *without*
  `--resume` refuses to start if `lisp.virtualmem` already exists in `--state-dir`. Pick
  a new `--state-dir` when you want a clean slate, and never share one `--state-dir`
  between concurrent Medley instances.
- **`--resume` constraints:** `--resume` boots only a regular file `lisp.virtualmem`
  (symlinks are rejected) and cannot be combined with `--sysout apps` or
  `--sysout lisp`.
- **Guest memory image, not a host checkpoint:** `lisp.virtualmem` is written by Medley
  itself; it is not a Linux process snapshot.
- **File presence vs. verified persistence:** Seeing `lisp.virtualmem` on disk after
  `(IL:LOGOUT)` proves only that bytes were written (`guest_save_verified` stays `null`
  and `guest_persistence_verified` stays `false` in single-run harness records,
  including the continuous `scripts/medley-tour.py` replay). Actual state survival
  across `--resume` was verified separately in
  [`containers/medley/README.md`](../../../containers/medley/README.md#verification-and-experimental-evidence)
  by booting a saved `lisp.virtualmem` on a new private `Xvfb` and evaluating a new
  expression against a Lisp value set in the first run.

### Ending without saving (host stop)

**A host stop is never a Lisp logout or save:** interrupting Medley from the host does
not itself save memory and discards any unsaved in-memory Lisp state (if a desktop
`--state-dir` already held an earlier `lisp.virtualmem`, host interruption does not
write an updated save). The interactive desktop launcher and the headless harness handle
interruption separately:

- **Interactive desktop (`containers/medley/desktop.py`):** In
  [`containers/medley/desktop.py`](../../../containers/medley/desktop.py#L82-L91)
  ([signal handling](../../../containers/medley/desktop.py#L110-L117)), closing the
  outer `Xephyr` window causes `desktop.py` to detect that the nested X server exited,
  terminate the outer launcher PID (escalating if it does not exit in time, with
  Bubblewrap tearing down the guest via `--die-with-parent`), and exit with an error
  message. Pressing `Ctrl+C` (`SIGINT`) triggers the same launcher and `Xephyr`
  termination in `finally`, and `desktop.py` exits with status `130` (`128 + SIGINT`).
- **Headless harness (`scripts/medley-computer-use.py stop <session>`):** In the
  recorded `medley-host-stop` interruption (and the other schema-2 `stop` runs), the
  supervisor sent `SIGTERM` to the outer Bubblewrap launcher only (observed launcher
  return code `-15`, Xvfb exit `0`, no wrapper `SIGKILL` escalation), recorded
  `forced_stop=true` and `state_may_be_incomplete=true`, and left no `lisp.virtualmem`
  in that fresh generation's state directory
  ([runtime evidence](../../medley/runtime.md#host-stop-versus-guest-logout-and-saving)).

Use a host stop deliberately when you want to discard a disposable experiment or recover
from a stalled guest interaction—do not treat a forced stop as an orderly guest exit.

**What you learned:** `(IL:LOGOUT)` from a focused Exec saves Medley's virtual memory to
`lisp.virtualmem` for explicit `--resume` on the same desktop `--state-dir` (the
headless harness has no `--resume`), whereas closing `Xephyr`, pressing `Ctrl+C`, or
running harness `stop` forcibly interrupts the launcher from the host, does not itself
save memory, and discards unsaved in-memory state without touching the read-only base
`full.sysout`.

## Where to go next

- [**Finding your way around Medley Interlisp**](orientation.md) — compact reference
  for the desktop, mouse buttons, guest TTY, X11 key mapping
  (`scripts/inspect-medley-input.py`), `{DSK}` vs. `{UNIX}`, and lifelines.
- [**Medley Interlisp application atlas**](applications.md) — finite map of every
  preloaded, activated, on-disk, and out-of-profile facility (including `DInfo`/
  `HelpSys`, `PSW`, `Debugger`, `MasterScope`, `File Package`, and `apps.sysout`
  programs `Rooms`, `NoteCards`, and `CLOS`), plus the
  [Animated gesture guide](applications.md#animated-gesture-guide).
- [**Reopening a saved Medley NoteFile in a fresh process**](../../medley/notecards-reopen.md)
  — the museum's hands-on route into **`apps.sysout`**: creating and checkpointing a
  synthetic NoteFile, Text card, and one-node Browser card, then reopening a byte-exact
  copy read-only in a second cold `apps.sysout` process.
- [**Looking up the Interlisp-D Reference Manual in Medley**](../../medley/help-workflow.md)
  — hands-on live probes of `DInfo` and `HelpSys` in the pinned `full.sysout`.
- [**Committing a Lisp definition and reopening a TEdit document**](../../medley/editor-workflows.md),
  [**Browsing files, inspecting Lisp objects, and editing graphs**](../../medley/browsing-and-inspection.md),
  and [**Why Medley FileBrowser See fails on plain text**](../../medley/filebrowser-see.md)
  — the underlying runtime dossiers, reviewed single-use application stills, full action
  logs, and the scoped display-only `IL::TEDIT-SEE` workaround.
- [**Interlisp and Medley**](../../medley/index.md) — the full Medley knowledge base.

## How the story maps to recorded sessions

All runtime observations behind this walkthrough target one pinned distribution on Linux
x86-64: [Medley release `medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e)
— archive `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz`
(`183,306,570` bytes, SHA-256
`c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1`), read-only base
`full.sysout` (`11,510,272` bytes, SHA-256
`895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b`, unchanged after
every run), Maiko `ldex` (`1,285,520` bytes, SHA-256
`f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc`), and
`MEDLEYDIR-INIT.LCOM` (`2,489` bytes, SHA-256
`73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034`).

### Separately recorded per-stop witnesses

The reviewed published screenshots, gesture animation, and per-application dossiers come
from separate fresh cold-launched generations recorded on `2026-12-13` UTC (including
optional blocker probes not repeated in the continuous replay):

| Tour stop | Recorded session / generation | Exit and persistence record | Primary evidence |
| --- | --- | --- | --- |
| 1. Exec label & `*` reuse | `medley-tour-workbench-20261212` / `000003-6a342373b70b` | Host `SIGTERM` (`-15`), no `SIGKILL`, `state_may_be_incomplete=true`, no private sysout | [Asset catalog `#exec-label`](../../assets/medley-screenshots/index.md#exec-label) |
| 2. Background menu gesture | `med-visual-xcl-tour-t13g` / `000001-64d6b7f66499` (plus `med-input-t12d` / `000002-b14038f5de35`) | Host `stop` (`SIGTERM` `-15`), `forced_stop=true`, `state_may_be_incomplete=true`, no private sysout | [Asset catalog `#background-menu-gesture`](../../assets/medley-screenshots/index.md#background-menu-gesture), [input and windows](../../medley/input-and-windows.md#runtime-observations-and-reproduction) |
| 3. SEdit edit & `Ctrl+X` commit | `med-sedit-live-t131` / `000001-c565e9349fd5` (title-bar contrast in `med-input-t12d` / `000003-853ab5078ea7`; failed sweep in `med-editors-t131` / `000001-1d4f751b94f5`) | Guest `(IL:LOGOUT)`, launcher exit `0`, `forced_stop=false`, `state_may_be_incomplete=false`, private `lisp.virtualmem` (`11,575,296` B, not resumed) | [Editor workflows](../../medley/editor-workflows.md#sedit-change-the-live-function-and-complete-the-edit) |
| 4. TEdit `Put` / `Quit` / `Get` | `med-tedit-t131` / `000001-ec902f438697` | Guest `(IL:LOGOUT)`, launcher exit `0`, `forced_stop=false`, `state_may_be_incomplete=false`, private `lisp.virtualmem` (`11,629,568` B, not resumed); host leaf `museum-tedit-witness.tedit` (`1,246` B, SHA-256 `13a78a0e...`) | [Editor workflows](../../medley/editor-workflows.md#tedit-put-a-native-document-and-get-it-into-a-new-editor) |
| 5. FileBrowser `Recompute` | `t13b-files` / `000001-900ba0e9fb3d` | Host `stop` (`SIGTERM` `-15`), `forced_stop=true`, `state_may_be_incomplete=true`, no private sysout | [Browsing and inspection](../../medley/browsing-and-inspection.md#filebrowser-make-a-directory-listing-current) |
| 6. Inspector `IT←selection` & tag | `t13b-inspect` / `000001-cd3a84e424fb` | Host `stop` (`SIGTERM` `-15`), `forced_stop=true`, `state_may_be_incomplete=true`, no private sysout | [Browsing and inspection](../../medley/browsing-and-inspection.md#inspector-return-a-live-selection-to-the-exec) |
| 7. Grapher `Border` & `STOP` | `t13b-graph` / `000001-e5f88e331c80` | Host `stop` (`SIGTERM` `-15`), `forced_stop=true`, `state_may_be_incomplete=true`, no private sysout | [Browsing and inspection](../../medley/browsing-and-inspection.md#grapher-make-one-node-stand-out) |
| 8. `(IL:LOGOUT)` / `--resume` vs. host `stop` | `medley-logout` / `000002-7cc7455a9a9f`; `medley-host-stop` / `000002-8e3648090bc4`; separate `--resume` private-Xvfb verification | `medley-logout`: launcher `0`, `lisp.virtualmem` (`11,548,672` B, SHA-256 `f2f5f6c0...`); `medley-host-stop`: launcher `-15`, no sysout; `--resume` evaluated a new form against prior Lisp state | [Runtime evidence](../../medley/runtime.md#what-the-two-witness-runs-prove), [`containers/medley/README.md`](../../../containers/medley/README.md#verification-and-experimental-evidence) |

### Continuous single-generation replay (`scripts/medley-tour.py`)

Distinct from the per-stop witnesses above, [`scripts/medley-tour.py`](../../../scripts/medley-tour.py)
replays Stops 1–7 and the `(IL:LOGOUT)` save-and-exit half of Stop 8 consecutively in
one cold-launched `full.sysout` generation on the exact same pinned Linux x86-64 release
(`medley-261130-635f9f8f_260319-9259716e`, Medley `635f9f8f`, Maiko `9259716e` `ldex`,
`MEDLEYDIR-INIT.LCOM`) inside private `1280 × 960 × 24` Xvfb (`-nolisten tcp -noreset
-extension MIT-SHM`, XTEST enabled, MIT-SHM absent, unauthorized connections rejected)
and rootless Bubblewrap (`user`, `mount`, `PID`, `IPC`, `network`, and `UTS` namespaces,
dropped capabilities, read-only release mount, writable generation-private `/state`).

**Usage and tests** (with the headless harness tools from
[`containers/medley/README.md`](../../../containers/medley/README.md#host-requirements-and-limitations)
on `PATH`):

```sh
python3 scripts/medley-tour.py [med-tour-<unused>]
python3 -m unittest discover -s tests -p 'test_medley_tour.py' -v
```

- The driver accepts an optional unused `med-tour-*` session name (rejecting existing
  sessions, including stopped ones), verifies the pinned `full.sysout` launch plan and
  `1222 × 822` `Medley` client geometry before sending input, emits ordered JSON
  provenance to stdout, and stops cleanly on any mismatch.
- It uses **no undocumented gestures, no host desktop, no application instrumentation or
  private APIs, and no pre-seeded state**: every interaction uses ordinary public XTEST
  input through `scripts/medley-computer-use.py`, and the only external directory write
  is the three synthetic files created under the generation's private
  `/state/browser-demo/`.
- Narrow RGB8 subregion hashes across `51` ordered captures act as a pinned-profile
  visual oracle (excluding clock/calendar, object addresses, and blinking carets), not a
  general screen reader or cross-release specification. XTEST dispatch alone never
  proves guest acceptance; visual checkpoints, host fixture checks, and exit records do.
- [`tests/test_medley_tour.py`](../../../tests/test_medley_tour.py) runs `6` offline
  unit tests without an X server or release archive and skips `1` opt-in live replay
  test unless `MEDLEY_TOUR_LIVE_SESSION` is set to an unused `med-tour-*` name.

**Final verified driver witness:** `med-tour-t149-verify` / `000001-84e3a4d4dead`
(`2026-12-13T05:20:32.708Z`–`05:22:29.464Z`), targeting `Medley` window ID `2097153` at
`(0,0)`, screen `0`, `1222 × 822`. Recorded artifact and toolchain identities:
`scripts/medley-tour.py` SHA-256
`617405bb152d3a9699f8955175e22abd6faa1e403339335619f578560c276724`,
`scripts/medley-computer-use.py` SHA-256
`6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a`,
`containers/medley/run.py` SHA-256
`7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`; host Linux `7.3.0`
x86-64, Python `3.14.8`, Bubblewrap `0.12.0`, Xvfb `21.1.24`, `xdotool` `4.20260303.1`,
`xdpyinfo` `1.4.0`, ImageMagick `7.1.2-35`. Generation `run.json` SHA-256
`7cc1c7a6c00ea887dea3246c6467cea4ddc212a17c1a83fbf7c4812f28ba0b5c`; `actions.jsonl`
`76,975` B, SHA-256 `a0bc4956df6136ae1853217c8923292aff33780d626787d258af24b1529e5e3d`
(`136` paired intents and outcomes; final `(IL:LOGOUT)` intent `271`). All `51` visual
checkpoints matched on the first pass, and the opt-in live unit test passed (`116.970 s`),
followed by `6` passed / `1` skipped offline.

**Unchanged base, private save, and resume boundary:** Passive `wait --timeout 25`
observed `termination_reason="launcher_exited"`, outer launcher exit `0` (guest Maiko
exit status not directly observed), Xvfb exit `0` after teardown `SIGTERM`, no launcher
escalation, no live tracked processes, `forced_stop=false`, and
`state_may_be_incomplete=false`. Read-only base `full.sysout` kept its launch SHA-256
(`895cf077...`). Medley wrote private `lisp.virtualmem` (`11,694,592` B, SHA-256
`5b977c6d6a64df46a9034795b7fb0b2f2ca02fe1f0fa0b26d80ae1d5d27e4b41`), leaving
`guest_save_verified=null`, `guest_persistence_verified=false`, and
`resume_exercised=false`. Presence of `lisp.virtualmem` does not prove persistence across
reboot: `scripts/medley-computer-use.py start` has no `--resume` option (reproducible
via `python3 scripts/medley-computer-use.py start --help`), so resuming always requires
a second boot via `desktop.py --resume` or `containers/medley/run.py --resume`.

**Exact stop variations in the continuous replay (and diagnostic runs):**

- **Stop 3 (SEdit `Commands` timing):** The optional Middle-title `Commands`
  hold-and-cancel runs **before** typing `73` and pressing `Ctrl+X`, while SEdit owns
  the guest TTY (`0009-03-sedit-middle-title.png`). In earlier continuous attempts
  (`med-tour-t149-probe` and corrected guard `med-tour-t149-guard` /
  `000001-7cb335532537`), holding Middle *after* `Ctrl+X` returned TTY to Exec did not
  open `Commands`, even after clicking SEdit's title bar first. Right-title `Close`
  runs afterward on the same title-bar anchor `(850, 258)` once `(museum-edit-witness 8)`
  prints `123` without an extra focus click.
- **Stop 4 (TEdit cleanup and per-run `IDATE`):** After reopening
  `museum-tedit-witness.tedit` (`1,246` B, trailer `0x7aba`, SHA-256
  `c6ba3bee4ddfd85c7c7fbb4890ff9e822b3b04db5aa1c1439c8d7e1a7faa7276` due to the per-run
  `IDATE` word) in `TEdit#2`, the driver performs a second clean Middle-title `Quit` so
  the desktop is clear before Stop 5. It does not trigger the deliberate guest-TTY focus
  trap (witnessed separately in `med-tedit-t131`).
- **Stops 5–7 (shared popup Y-offsets and omitted probes):** The driver omits
  FileBrowser `See`, Inspector `ReFetch`/`Set`, and Grapher `Directed` (all covered by
  the separate per-stop dossiers). Within one session, shared popup menus retain their
  last-selected Y-offset: [`DOWINDOWCOM`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L688-L725)
  reuses `WindowMenu` with `CHANGEOFFSETFLG='Y'`
  ([`MENU`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/MENU#L603-L618)),
  so closing SEdit shifted `Close` near mouse-down Y in FileBrowser and Inspector;
  [`GRAPHEDITCOMMANDFN`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/GRAPHER#L1041-L1065)
  reuses `EDITGRAPHMENU` with `CHANGEOFFSETFLG=T`, so first-use `Border` opened at
  `Y=412` and shifted `STOP` to `Y=384`. In exploratory probe `med-tour-t149-probe`
  (`000001-e69d616e66fa`), reusing standalone per-stop coordinates canceled `Close` in
  FileBrowser/Inspector and selected `Add Link` instead of `Border` in Grapher.
- **Stop 8 (pre-logout prompt check):** The driver focuses Exec with a held Left click
  and checks the visible `15>` prompt rather than the WhoLine TTY field. An intermediate
  attempt (`med-tour-t149-final` / `000001-fc7ebac5cf46`) confirmed Stops 1–7 (including
  pre-`Done` SEdit `Commands`) but aborted before sending `(IL:LOGOUT)` when the
  top-left WhoLine field was blank despite `15>` and a visible caret, exiting cleanly via
  host `stop` (launcher `-15`, Xvfb `0`, `forced_stop=true`,
  `state_may_be_incomplete=true`, no private sysout).

All `51` raw captures from `med-tour-t149-verify` remain local in the ignored session
tree—no duplicate or unreviewed images are published here. Selected raw checkpoint
digests (RGB8 pixels exclude alpha):

| Local capture (`med-tour-t149-verify`) | Through sequence | PNG SHA-256 | RGB8 pixel SHA-256 |
| --- | ---: | --- | --- |
| `0002-01-exec-result.png` | 12 | `cac18e9a7a8a90ff5c0fa7c8509e1bf787468a2742bcc80a5e1fe292762fe5a1` | `4f9ad69667e99904aa2dcc53c742ba87e6653173349333c393f161adc4c5605b` |
| `0004-02-background-exec-highlight.png` | 18 | `3c5e058785b8e2ba2049edf2112d170865aac74b542fcce3ec17c062f17cde19` | `1acb983f8ffd9fdb8f77e05b00fa5d1b25c5b257c682b0826ea0440e5d1da130` |
| `0009-03-sedit-middle-title.png` | 46 | `30fbbe896fbe68f7252e8a90063653f7ba47b15bec4bec7491c1a524d09afd08` | `f74062dd4d2430334396aea8ae7b6631d4aa0f043184665160196d5cf7e2ba07` |
| `0012-03-sedit-after.png` | 62 | `5c97902053a8546036d127f1ee7a71cccdb390a01bff1b81279efd802a2d91ae` | `332a84efba5d1acb122c91c14b1ae81d4c67ee8524ec044685d46c0a1c6bbef4` |
| `0025-04-tedit-reopened.png` | 124 | `7e1166a307144df7dea110b1e1bce6bb8a722319c74f45e5e04723b7ee29cd21` | `34977d49efebffb5ee3198a5fd98d2555ca4d68e0d2697a679f59b3e16d701ff` |
| `0032-05-browser-recomputed.png` | 164 | `8d50c33f0ba05f35b809a1c3b0ce817bdd1b90eabef03b83fc19afad52f1e4ad` | `a26a0ba2ec84d7ef16d73f9bd85d45b1e6ddb5bac7d65cd4379f3df7f60d3d46` |
| `0042-06-inspector-tagged.png` | 226 | `81a362dbfb209dcba704a2073f908c239a99ae1abcfad1e828eed2fd36637133` | `fc3d204e7f98a59a689ba58ce01106a98164ce40a2845cd581955fdbeaa316f2` |
| `0048-07-grapher-bordered.png` | 256 | `423a61038440bf7384c7e972800da41f34d9a7e40e8295b7b711e8a4c67f191f` | `26d8b5bc63e67bde8b76ceef25da5b560e9dddbcc68e5e6f1f21143b94887e96` |
| `0051-08-exec-before-logout.png` | 270 | `28d16dcdf03a486eefd102f0d8c3119fc826489230091032576dc76a396f7ae5` | `20159b5cd5dd229fe2c184b343c580f0f6fd5c0bf3b0d574c8b04760fdb3d45d` |

**Companion manuals and pinned sources:**

- [*Medley Reference Manual*, chapter 13, “Medley Executives”](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/medley-irm/13-EXECUTIVE.TEDIT)
  and [`DO-EVENT` / line reader in `CMLEXEC`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L295-L321)
  ([lines 474–490](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L474-L490)).
- [`DOBACKGROUNDCOM` and `DOWINDOWCOM` in `WINDOW`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L688-L750),
  [`MENU` offset persistence](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/MENU#L603-L618),
  [`GRAPHEDITCOMMANDFN`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/GRAPHER#L1041-L1065),
  and [`\TEDIT.PUT.TRAILER`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-FILE#L2047-L2065),
  plus the per-application source and manual citations in
  [editor workflows](../../medley/editor-workflows.md),
  [browsing and inspection](../../medley/browsing-and-inspection.md), and
  [FileBrowser `See` analysis](../../medley/filebrowser-see.md).

**Open boundaries (TODO):** Not yet verified in this tour profile are resuming the
continuous replay's saved `lisp.virtualmem` in a second boot (`medley-computer-use.py
start` has no `--resume`), reopening a TEdit `.tedit` document after a cold restart,
SEdit File Package saving / `C-C` (`Done & Compile`) / `M-A` (`Abort`), whether
restoring `fonts/medleypostscriptfonts/` alone resolves FileBrowser's **`See`** menu
item, in-session `SaveVM`, multi-node or menu-driven NoteCards graphs beyond the
fresh-process one-node [NoteFile reopen walkthrough](../../medley/notecards-reopen.md),
and dedicated `apps.sysout` walkthroughs for `Rooms` and `CLOS`.

Last verified: 2026-12-13.
