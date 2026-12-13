---
type: Architecture Note
title: From Xerox Interlisp-D workstations to Medley on Maiko
description: How the original Xerox Lisp environment relates to the maintained release, its languages, and its native window system.
tags: [medley, interlisp, xerox, maiko, architecture]
timestamp: 2026-12-12T23:35:00-05:00
---

# From Xerox Interlisp-D workstations to Medley on Maiko

When you open Medley in this museum, are you running a simulated Xerox workstation? **No—you are running the maintained Interlisp-D software environment on a modern bytecode virtual machine.** What survives intact is the Lisp virtual machine architecture and the integrated environment running inside it; the physical Xerox workstation, its microcode, its peripheral hardware, and its disk boot path do not.

This page documents the museum's pinned profile: the [Medley full Linux x86-64 distribution `medley-261130-635f9f8f_260319-9259716e`](https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e), built from [Medley `635f9f8f`](https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57) and [Maiko `9259716e`](https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40).

## The Xerox lineage

*Where did Interlisp-D come from, and how do names like Dolphin, Dorado, Koto, Lyric, and Medley fit together?*

### From time-sharing to personal Lisp workstations

Interlisp existed before graphical workstations. Its immediate ancestor was BBN-LISP, and BBN and Xerox PARC continued developing it after Daniel Bobrow and Warren Teitelman moved to PARC in 1972. Even on time-sharing terminals, Interlisp treated the **live, running program**—rather than static source files—as the thing you edited: structure editing, an interaction history, incremental changes to definitions, and tools for navigating code were already core ideas before the bitmap desktop arrived. Teitelman and Masinter's [*The Interlisp Programming Environment*](https://interlisp.org/history/bibliography/7t3av4pm/) describes that integration, and the [project timeline](https://interlisp.org/history/timeline/) traces the BBN machinery and the later move to workstations.

**Interlisp-D** brought that environment onto personal computers equipped with a high-resolution bitmap display and a mouse. A [1981 project report](https://doi.org/10.1145/1056743.1056745) presents it as a personal-machine implementation for AI and cognitive science.

### Hardware models vs. software releases

Historical documentation mixes two distinct sets of names that are easy to conflate:

| Category | Names | What they actually identify |
| --- | --- | --- |
| **D-machine workstations (hardware)** | Dolphin, Dorado, Dandelion, Daybreak | Personal Xerox workstation models—not Interlisp versions, and not single-purpose Lisp CPUs |
| **Interlisp-D software releases** | Koto, Lyric, Medley | Named software eras and releases—not hardware models or interchangeable memory images |

**D-machines were a workstation family, not one Lisp-only CPU.** The contemporary [*Alto-Dolphin-Dorado Briefing Blurb*](https://bitsavers.trailing-edge.com/pdf/xerox/parc/Exploring_the_Ethernet_with_Mouse_and_Keyboard_May81.pdf) (pp. 4–6) gives separate hardware descriptions for the Dolphin and Dorado, while the project's [historical account](https://interlisp.org/history/#other-parc-systems) identifies Dandelion with the Xerox 1108/8010 and Daybreak with the 1186/6085. These machines also ran other environments. When running Interlisp-D, machine-specific *microcode* (low-level control programs inside the processor) implemented the Interlisp-D instruction set, and the Lisp environment itself supplied operating-system services. Neither Xerox Star office software nor PARC Smalltalk was the Interlisp-D desktop.

**Koto, Lyric, and Medley were named software releases.** Over time, Xerox added Common Lisp alongside classic Interlisp. Xerox's [Lyric Common Lisp implementation notes](https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/198706_Lyric/3102464_Lyric_Common_Lisp_Implementation_Notes_Jun87.pdf) (June 1987, preface p. iii) distinguish Xerox's extensions from differences with Steele's Common Lisp specification; Venue's [*An Introduction to Medley Release 2.0*](https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/199202_Medley_2.0/An_Introduction_to_Medley_Release_2.0_Feb92.pdf) (February 1992, ch. 1) presents Common Lisp and Interlisp together. The [project history](https://interlisp.org/history/#the-short-history) traces stewardship from PARC through Xerox's AI Systems division, Envos, Venue, and finally the modern preservation project. "Medley" was the last named Xerox/Venue Interlisp-D release and is now the name of the maintained environment. Seeing a feature in today's bundle is not evidence that it shipped on a particular Xerox workstation or in Koto or Lyric; establishing that requires period media or documentation.

## The maintained system's layers

*How does the maintained system get from a Linux executable to a Lisp desktop?* Four layers sit on top of one another:

### 1. Host and virtual machine

**Maiko** is the C implementation of the Interlisp-D bytecode virtual machine, paired with host drivers for display, input, files, and networking. Its [README](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/README.md) documents X11 and SDL display builds.

Instead of booting a Xerox disk or loading a Dorado microcode image, Maiko loads a **`sysout`**—a saved snapshot of Lisp virtual memory (not the host emulator executable and not a workstation filesystem image). In [the pinned entry point](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/main.c#L641-L726), Maiko selects a `sysout`, loads it into Lisp virtual memory, and initializes the interface page before [entering bytecode dispatch](https://github.com/Interlisp/maiko/blob/9259716e9a797fefcdb59b6418b00f434c48dc40/src/main.c#L808-L816).

### 2. Languages and interactive executives

**Interlisp** is both a Lisp dialect and the name of its integrated development tradition. Maintained Medley also supplies Common Lisp and Xerox Common Lisp (`XCL`) extensions inside the same running image:

- [`LISP-PACKAGE`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LISP-PACKAGE) establishes `COMMON-LISP`.
- [`XCL-PACKAGE`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/XCL-PACKAGE) defines `XEROX-COMMON-LISP` using `LISP` and `CONDITIONS`.
- [`CMLEXEC`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/CMLEXEC) defines process-specific **executive** profiles, including an entry for starting a new Interlisp executive.

An *executive* (or Exec) is an interactive evaluator—a prompt that reads an expression, evaluates it, and prints the result. Switching executive profiles changes the package and reader rules for that window; it does not boot another virtual machine. Keep that context in mind when trying commands from older manuals: package prefixes and reader syntax depend on which executive is active. Also note a common false friend: `CLISP`, the older Interlisp language facility documented in the [reference manual manuscript](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/medley-irm/20-CLISP.TEDIT), is *not* the name of the Common Lisp executive.

### 3. Records and object systems

Medley's ecosystem includes several distinct data-structuring and object facilities that should not be blended together:

- **Interlisp `RECORD`:** The [`RECORD` package](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/RECORD) provides named data layouts and field accessors. An application record is not automatically a CLOS instance.
- **Xerox LOOPS:** An independent Xerox system supporting object-oriented and *access-oriented* programming—for example, an annotated value that triggers user code whenever it is fetched or stored ([Stefik et al.](https://interlisp.org/history/bibliography/3vk4ib8t/)).
- **CommonLoops:** [CommonLoops](https://doi.org/10.1145/28697.28700) was a separate Common Lisp object-system design, not another name for the Medley LOOPS package.
- **CLOS in this kit:** The maintained kit's [`clos/README.MD`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/clos/README.MD) identifies *its* CLOS implementation as based on 1991 PCL. The `apps.sysout` build loads it via `CLOS::LOAD-CLOS`; doing so does not install LOOPS.

### 4. The native window system

Interlisp-D drew its own desktop directly onto a bitmap framebuffer. Xerox's [1985 *Interlisp-D Reference Manual*, vol. III](https://bitsavers.trailing-edge.com/pdf/xerox/interlisp-d/198510_Koto/3101274_Interlisp-D_Vol_3_Input_Output_Oct85.pdf) (chs. 27–28) documents bitmaps, `BITBLT` (bit-block transfer for copying rectangular pixel regions), display streams, windows, and window properties.

The pinned [`WINDOW`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW) module still implements that interface: `CREATEW`, `OPENDISPLAYSTREAM`, `WINDOWPROP`, and event and repaint functions. The Lisp guest manages those windows itself while Maiko's host display backend renders the guest display underneath them. Running Medley under X11 does not mean that each guest editor pane has its own X11 window.

## The CLIM boundary

*Does Medley's graphical environment use CLIM or Symbolics Dynamic Windows?*

**No—the desktop and editors in this profile run on the native Interlisp-D window substrate.** This is a positive identification from source code, not an inference from how the screen looks:

- [`SEDIT-WINDOW`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/SEDIT-WINDOW#L136-L172) creates a native window with `IL:CREATEW` and attaches mouse, repaint, and other callbacks through `IL:WINDOWPROP`.
- [`TEDIT-WINDOW`](https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/library/tedit/TEDIT-WINDOW#L431-L504) uses the same native window protocol and binds a text stream to the window.

For application-level examples and the NoteCards boundary, see [Software in the pinned Medley release](software.md). A search of the pinned core, editor, and loadup sources found no CLIM application-frame or presentation definitions on these paths. While that does not rule out every external experiment, it does mean that Medley's CLOS, menu, pane, and stream terminology is not evidence of a CLIM implementation or of a port of Symbolics Dynamic Windows. Compare [CLIM 2 on Genera](../clim-2-on-genera.md) for a system that actually uses CLIM's frame and presentation protocols.

Last verified: 2026-12-12.
