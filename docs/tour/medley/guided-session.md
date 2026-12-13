---
type: Guided Tour
title: A first session in Medley Interlisp
description: Define a small exhibit-label function in Medley's Exec, call it, and reuse its live list result without retyping.
tags: [medley, interlisp, common-lisp, tour]
timestamp: 2026-12-13T04:28:00Z
---

# A first session in Medley Interlisp

**What you will do:** You are making a tiny label for a museum exhibit. In one
window, without creating a file or copying text off the screen, you will define a
function that builds labels, call it for Medley, and pull the exhibit's name back
out of the live result.

**What you are running:** Launch the pinned `full.sysout` from
[Medley release `medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e)
(Medley `635f9f8f`, Maiko `9259716e`) through the museum's
[Medley computer-use harness](../../../scripts/medley-computer-use.py). *Maiko* is
the virtual machine that runs Medley on modern Linux; a *sysout* is a saved Lisp
memory image. Each run starts fresh from the distributed, read-only `full.sysout`
rather than resuming an earlier session. For setup, history, and preservation
context, see [Interlisp and Medley](../../medley/index.md).

## 1. Focus the Exec and define a label maker

**What you see:** When this image finishes booting, an upper-left window is
already open and titled **Exec (XCL)**. An *Exec* is Medley's interactive Lisp
prompt: it reads an expression, evaluates it, and prints the result. `XCL`
identifies the Common Lisp executive used in this window. Wait until a numbered
prompt appears (the recorded session began at `2>`).

**What to do:** Left-click inside **Exec (XCL)** near the prompt. This directs
keyboard input to the existing window; it does not create a new window or change
modes. Then type this definition on one line, lowercase as shown:

```lisp
(defun museum-label (name) (list 'exhibit name))
```

Do not press `Return`. In this Exec, typing the final `)` of a complete
parenthesized expression submits it immediately.

Here is what each piece says:

- `defun` defines a new function named `museum-label` that takes one argument,
  `name`.
- `(list 'exhibit name)` builds a two-element list starting with the symbol
  `EXHIBIT`.
- The apostrophe (`'`) *quotes* `exhibit` so Lisp keeps it as literal data
  instead of looking up a variable with that name.

**What happens:** The Exec prints `MUSEUM-LABEL` and advances to the next numbered
prompt (`3>`). Common Lisp prints ordinary symbol names in uppercase; `MUSEUM-LABEL`
is the name of the function you just defined, not a finished exhibit label yet.

**What you learned:** You defined a live function directly in memory without
creating a file, and saw that **Exec (XCL)** evaluates a complete list form as
soon as its closing parenthesis arrives.

## 2. Build a label and reuse the live result

**What to do:** At the next prompt, call your new function on the quoted symbol
`medley`:

```lisp
(museum-label 'medley)
```

Again, the closing `)` submits the expression with no `Return` key. The Exec
prints `(EXHIBIT MEDLEY)`—a single Lisp list containing two symbols—and advances
to prompt `4>`.

Now ask for the second element of that result without retyping the list:

```lisp
(second *)
```

Here `*` is not multiplication (which would appear first inside parentheses, as
in `(* 2 3)`). As a standalone variable in Common Lisp, `*` always holds the
primary value returned by the previous evaluation. `SECOND` reads the second item
of that list, so the Exec prints `MEDLEY` and waits at `5>`.

![Medley Exec (XCL) transcript showing prompts 2 through 5: defining museum-label, calling (museum-label 'medley) to produce (EXHIBIT MEDLEY), and evaluating (second *) to print MEDLEY.](../../assets/medley-screenshots/exec-label.png)

*Runtime observation, 2026-12-13 UTC: native-scale 325 × 98 excerpt from
**Exec (XCL)** in the pinned `full.sysout` after defining `museum-label`,
calling `(museum-label 'medley)`, and extracting `MEDLEY` with `(second *)`.
Credit Interlisp.org, Xerox, Venue, John Sybalsky, and other historical
contributors and respective rights holders. Published as
[fair-use evidence](../../screenshot-publication-rights-review.md#medley-exec-define-call-and-reuse-a-value),
without vendor endorsement and excluded from repository-wide licenses. See the
[capture and replay record](../../assets/medley-screenshots/index.md#exec-label).*

**What you learned:** The Exec does not merely print text to a scrollback buffer.
It keeps the actual Lisp object your expression returned, so the next form can
inspect that live value directly.

## 3. Finish the session

When you are done, stop your named harness session from the host (for example,
`python scripts/medley-computer-use.py stop <session>`).

This exercise does not teach saving or resuming work. In the recorded session,
the host ended the run forcibly without a guest logout or save. The host wrapper
did not need to escalate to `SIGKILL`, but that still is **not** an orderly guest
shutdown, and nothing was persisted to a private sysout. To see how a guest
`(IL:LOGOUT)` differs from a host stop in this release, read
[runtime evidence](../../medley/runtime.md).

## What was checked

- **Runtime:** All three forms were submitted to the already open **Exec (XCL)**
  in the pinned `full.sysout`, in the exact order shown above, with no `Return`
  keys sent. That observation applies to parenthesized list forms in this Exec
  and is not a claim about other Exec types or non-list input such as bare atoms.
- **Manual:** The [*Medley Reference Manual*, chapter 13, “Medley Executives”](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/medley-irm/13-EXECUTIVE.TEDIT)
  (stored in native TEdit format) describes the Exec's read–evaluate–print cycle,
  result history, and distinct Exec types.
- **Source:** [`DO-EVENT` in the pinned `CMLEXEC`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L295-L321)
  evaluates the input, updates Common Lisp result variables (including `CL:*`),
  and prints the returned values. The
  [line reader](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC#L474-L490)
  returns immediately once it reads a complete list as the first form, which
  explains both immediate submission at `)` and why `(second *)` operates on the
  list object itself rather than on printed characters.

Last verified: 2026-12-13.
