---
type: Reimplementation Specification
title: CLOE 3.1 development and runtime reimplementation specification
description: A manual-bounded contract for Genera-to-PC migration, DOS image startup, Windows CLIM interaction, and delivery restarts, with separate Open Genera comparison evidence.
tags: [genera, cloe, common-lisp, ms-dos, windows, clim, reimplementation]
timestamp: 2026-12-06T08:40:35-05:00
---

# CLOE 3.1 development and runtime reimplementation specification

## Reconstruction claim

A developer on Genera could prepare an application for an Intel PC, compile it **on the PC**, and deliver a saved Lisp program with its own top-level restart. This specification defines the documented behavior at each handoff, including what happens when a saved application restarts, when a logical host already exists, and when the Windows Listener stops accepting ordinary input. A reconstruction can implement and test those decisions without reading a historical image.

Compatibility is partial. The preserved distribution supplies the 3.1 release documentation. The executable Developer, PC compiler, image activator and Windows port remain missing. We reserve historical source compatibility, FAS/VMI interoperability, complete command dispatch, GC or UI timing, and visual identity for comparison against recovered product media. The normative language uses MUST for a requirement of the selected documentary profile and MAY for a permitted choice. A test derived from a manual is a prediction until the corresponding product runs.

## Release profiles and evidence ledger

| Profile | Configuration | Applicable evidence |
| --- | --- | --- |
| Developer 3.1 | Genera 8.1 on a Symbolics development machine, CLOE and SCT (System Construction Tool), optionally Genera CLIM | Installation, migration and activity instructions. The exact patch level and the Developer window's implementation substrate are unknown. |
| Runtime 3.1 | Intel 386/486 PC, DOS 3.1 or later for the base Application Generator | Target compilation, program construction, DOS startup and page backing. |
| CLIM runtime 3.1 | Runtime plus DOS 3.3 or later, Windows 3.0 Standard mode, CLOE CLIM 1.0, optionally the development Listener | Graphics and presentation input depend on a Windows front end. The base terminal and front-end break work without the CLIM Listener. |
| Museum comparison | Open Genera 8.5 base registration probe and a separate Genera CLIM Release 2 demo run | Observations of registration and of a shared-source demo. Neither executes PC code. |

**MAN** means the active contents of the local 3.1 Sage records, numbered in database order. Records 1–12 and 18–32 cover installation and artifacts, 33–43 pathnames, memory, demos and Windows, and 44–59 interaction and release corrections. **ART** identifies the database itself. Re-reading the binary with the repository's inert decoder gave Sage version 7, 61 records, 163,134 bytes, SHA-256 `3d61ad6333f044be120fe85a7c95512259e5f1e4a97252f3046dd5cda8604ea7`. A case-insensitive pathname census under the inspected `sys.sct` found only `doc/cloe/cloe-sig.sab.~92~` containing “cloe”. The dossier supplies the enclosing distribution manifest and the distinction between rendered material and editorial commentary. [Media census](../cloe-development-and-runtime-environment.md#media-census-and-absence-proof) · [Inert decoder](../../scripts/extract-genera-help.py)

**SRC** denotes the shared Genera demo source identified below. **RUN** denotes the two named harness observations. **INF** denotes a choice of representation for testing. No preserved CLOE compiled method, PC runtime observation or contemporary paper supplies an independent oracle for implementation details. The public SCT manual describes migration and target compilation. For this profile, MAN record 30 overrides its older compiled-file suffix with `.FAS`. The public Release 2 CLIM guide describes a CLOE 3.1 product using CLIM 1.0. Its later input-editor table remains a separate comparison. System V Unix installations, the older CLOE-UI demos and editorial references to 4.0 fall outside all three product profiles. [Program Development Utilities](https://bitsavers.org/pdf/symbolics/software/genera_8/Program_Development_Utilities.pdf) · [Common Lisp Interface Manager, Release 2.0](https://bitsavers.org/pdf/symbolics/software/genera_8/Common_Lisp_Interface_Manager__CLIM__Release_2.0.pdf)

## State model and delivery order

An implementation MAY represent the following as separate records (INF). Their distinctions are observable through the operations in the table.

- **Development system** carries SCT name, pretty name, short delivery name, delivery root, components and dependencies. The host knows its definition independently of whether it has loaded the implementation.
- **Migration result** identifies the target root, source or precompiled component set, journals, declarations and compilation plan appropriate to the migration operation.
- **Target installation** holds an activator, a base VMI (virtual-memory image), compiled files, logical-host mappings and temporary page backing. A saved program additionally identifies its entry point, program arguments and loop policy. An ordinary compiled component and a bootable program image have distinct consumers.
- **Interactive state** distinguishes DOS, base Lisp terminal, Windows front end, CLIM frame, focused window, active input editor, selected debugger frame and available restarts. Listener input/history and output history are independently observable. Windows startup, CLIM frame creation and loading the richer Listener are separate operations.

| Operation | Preconditions and ordered effects | Observable boundary |
| --- | --- | --- |
| Enter Developer | Load system CLOE on Genera, then select activity CLOE. For CLIM development, load CLIM and the desired host port in an ordinary Genera Listener, then issue Make CLIM Available in the CLOE Listener. | Developer can use host CLIM. Dependency migration MUST exclude the host CLIM implementation. A debugger entered from an experimental host CLIM frame appears on the CLOE Listener. |
| Migrate application | Define the SCT system and its delivery root. Migrate System transfers source, journals and a target compilation plan. Migrate File transfers an individual file. | Target receives material for its own compiler. A successful source migration alone does not produce a runnable application VMI. |
| Compile and load | Start target Lisp, load the migrated declaration and compile on the target. Documented target compile-system options are `:recompile`, `:version`, `:verbose`, `:compile-print` and `:root-path`. Load the compiled application. | Target compiler output defaults to FAS. The transfer protocol, journal serialization, condition classes and accepted extensions require implementation evidence. |
| Migrate precompiled product | Make the CLOE-FLAVORS definition known to SCT. Migrate the precompiled system and load CLOEFL using its target root. | Target loads existing 386 code. This path provides no rebuild from the transferred binaries. |
| Define and save program | Define a CLIM application frame (implicit program definition), or explicitly supply program name and required argument list to `cloe:define-program`, including NIL for no arguments. Load application code before saving. Save before opening live CLIM windows. | `cloe:save-program` yields a delivery image. The documented `:simulate` route exercises the program without writing that image. Persistence of live window handles is outside the contract. |
| Activate and restart | From DOS, select the image through the activator/wrapper. Select the automatically supplied program-level restart. | If both definition and save specify NIL for `:loop`, exit to DOS. A true setting at either point requests re-entry to the main program (MAN 55). Capture omitted options separately from explicit NIL. |
| Open graphical port | Start CLOE first. Resolve WINFE.EXE on the DOS path or configure its location. Start Windows explicitly with `win:start-windows` or request the CLIM port via `clim:find-port` and `(:cloe)`. | Graphics require Windows. Lisp compilation and file operations can precede startup. The front end wraps terminal output at the edge. Input goes to the focused window, and a click gives focus. |
| Load or close Listener | Load the Listener into a CLIM-equipped runtime. MAN 45 also describes saving a separately invocable Listener executable. With Windows live, close CLOE and then Windows, confirming shutdown. | Distinguish launching a saved Listener from initial DOS activation of the base runtime. Exiting Lisp first can strand Windows. Return and error conventions for repeated port creation and close are unknown. |

Use the profile feature predicates `CLOE` and `SYMBOLICS` on both ends, with `CLOE-DEVELOPER` on the Genera side and `CLOE-RUNTIME` on the PC side. This distinction follows the vendor's environment documentation. Exact 3.1 implementation-version strings await a runtime. [Genera User's Guide](https://bitsavers.org/pdf/symbolics/software/genera_8/Genera_User_s_Guide.pdf)

## Pathnames, storage and host interfaces

**Logical hosts (MAN 34–35).** A host maps to a list of logical-pattern and physical-pattern pairs. Translate matching components into the supplied destination, retaining a wildcard when the corresponding input is wild. A name-preserving rule that changes the directory and type MUST change those components even if the basename is wild. A physical path containing a wild component satisfies the wildcard predicate. Compile-file-pathname can produce a logical result, changing the type to FAS while preserving the logical host.

When writing translations, choose the explicit filename first, then the Lisp variable `*pathname-for-translations*`, then DOS environment variable `CLOETRANS`, then the physical path `\cloe\loghosts.lsp`. When loading translations, the documented operation accepts a host, uses the same fallback chain starting with the variable, and returns NIL without loading if the host already exists. A newly loaded host yields T. An unavailable translation for an undefined host signals an error. The exact file grammar and behavior on interrupted writes remain unknown. DOS `CLOEP` selects page backing with a current-directory default. The page file's lifetime and purpose differ from a saved program's VMI. [Delivery files and naming variants](../cloe-development-and-runtime-environment.md#files-and-serialization-boundary)

**Memory (MAN 36–37, 53).** At startup ephemeral GC is enabled, yet consing initially uses dynamic space until the first GC. An immediate collection at startup requests that first transition. Ephemeral generation count accepts fixnums 1 through 8. Growth pressure can age all generations at the next collection. With age rate zero, pressure drives aging. A positive rate additionally requests aging every N collections. With promotion enabled, survivors of the oldest generation move to dynamic space when generations advance. Turbo mode collects the first ephemeral generation only. Generation byte counts are available when both statistics and verbose reporting are enabled. Statification is optional and recommended before saving the final layer. Heap layouts, thresholds and allocator timing remain unknown.

The CLIM activator reserves extended memory for CLOE starting at `extlow` (default hexadecimal 200000). The interval from hexadecimal 100000 up to that address stays available for Windows. Raising the setting to 300000 leaves two MiB there. The configuration utility changes the activator's startup parameter. This contract concerns address allocation at startup, not a claim to implement the activator binary format.

**Windows calls (MAN 40–43).** With the front end available, the documented callable slice is:

| Interface | Result, default or failure |
| --- | --- |
| `win:select-file-dialog-box window &key default caption` | Integer window ID, default pattern `*.*`, default caption `File Choose`. Return the chosen pathname as a string or NIL on cancellation. |
| `win:notepad &optional file` | Launch Notepad, opening the file when supplied. Lisp return value unknown. |
| `win:command &optional string` | Start a DOS shell. With a command string, run it and return to Windows. Lisp return value unknown. |
| `win:run-windows-application application &optional show` | Launch the named executable. Show defaults to `win::sw_shownormal`. Return T on success, otherwise signal an error carrying the Windows integer error code. |

## Input bindings, precedence and failure recovery

The **normative 3.1 Listener editing inventory** is the dossier's [complete documented 29-action table](../cloe-development-and-runtime-environment.md#complete-documented-cloe-listener-bindings), including both columns, every modifier, the PC Alt/Meta correspondence, and the prose on F3 and Alt-Y. An empty cell supplies no documented binding in that column. Unknown keys must remain unclassified in a comparison report. The separate [generic CLIM controls and input-editor inventory](../cloe-development-and-runtime-environment.md#generic-clim-controls-documented-for-cloe) is normative only for the Release 2 manual comparison, including its dialog and menu qualifications.

The following paths supplement the 29 rows. Each arrow denotes the next input or a resulting state. The relevant witnesses are MAN 21, 44–52 and the dossier's Developer activity, Windows and presentation records.

| Dispatch context | Input path | Effect |
| --- | --- | --- |
| Genera activity selector | Select → K | Enter CLOE Developer. Other Select paths belong to Genera. |
| Base CLIM VMI terminal | Complete form → terminating close parenthesis, space or carriage return | Activate form. Base editor supports rubout. Starting Windows preserves this TTY-style interface in the front end. |
| CLIM Listener command reader | Colon → F1 | Show available commands. |
| CLIM Listener command reader | Colon → partial command → Space or F1 | Space completes as far as possible. F1 shows contextual possibilities or argument assistance. |
| CLIM Listener command reader | Colon → Clear Output History → Return | Clear recorded output. Delete clears current input. The documented precompiled migration command belongs to the migration workflow. |
| CLIM Listener history | F3 → Alt-Y, repeated | Recall the first history form and move backward for editing. Exact exhaustion behavior unknown. |
| CLIM Listener clipboard | F6 with one complete expression | Insert clipboard text as typed input. The prescribed multi-form workflow submits forms individually. |
| CLIM Listener output presentation | Left, Middle, Right | Paste object into input, describe object, or open object-specific menu respectively. Menu leaves depend on the presented object. |
| Break or error | Control-C or signaled error → debugger | Ordinary break. In debugger Control-B means brief backtrace, Control-N next frame away from error and Control-P previous frame toward error. These keys have editing meanings in ordinary Listener input. |
| Debugger | ? or % → restart number (for %) | ? lists commands and restarts. % prompts for the number and selects that restart. Clicking a displayed restart selects it, clicking a backtrace frame selects the frame. Frame objects support description. |
| Unresponsive Listener | Control-F6 → front-end break → Lisp Listener Top Level | Fixed system break bypasses CLIM input. Restart Listener, then clear output history if redisplay overlaps. An hourglass can indicate collection in progress. |
| Windows | Alt-Tab while using the DOS shell, or Alt-F4 with CLOE active → Alt-F4 on Windows → confirm | Switch shell/window context, or follow the orderly documented Windows close sequence. |

MAN does not enumerate all command completions, prefix leaves, presentation translators, menu accelerators, numeric arguments, keyboard repeat, unbound dispatch or delegation to an application frame. In particular the debugger list says it gives *some* commands. Neither the generic demo's command table nor the later CLIM editor tables can fill those holes. Cancellation at an input prompt and selection of the program-top-level restart have different destinations. Mid-migration aborts, partial target files, restart numbering and frame-limit behavior require an oracle before assigning rollback or retry rules.

## Runtime comparison and product screenshot gap

RUN registration evidence comes from `d44-cloe-registration-20260718`, generation 1. In Dynamic Lisp Listener 1, the read-only probe found no CLOE, WIN, CLOE-RUNTIME or CLOE-DEVELOPER package, none of the three CLOE feature flags, and none of five named systems already loaded. The private 8.5 world matched the base after shutdown. Confirmation and cleanup preceded a forced stop. The dossier records the world, VLM, configuration, input and capture hashes. This evidence establishes the starting state of one Genera world. A CLOE product screenshot requires separate Developer or PC media. [Registration probe and shutdown provenance](../cloe-development-and-runtime-environment.md#fresh-genera-85-load-state-observation)

SRC gives a narrow link to a runnable comparison. In the shared CLIM Release 2 demo, `clim/rel-2/demo/listener.lisp.~137~`, lines 135–145 of `lisp-listener-top-level` select command-or-form input from the frame's command table and enable auto-activation for either Genera or CLOE-Runtime. The source file has SHA-256 `ed08efc91dd44336540b3682553fd7cf9ab4b2b5522342dc98d024785bd7ef30`. That conditional gives a concrete reason to compare the input readers. It establishes neither the PC Listener command table nor the return-value display of CLOE 3.1.

In the separate Genera demo run, submitting `(values 17 23)` and then empty input produced two values and a diagnostic. This result supplies a comparison fixture for a restored PC runtime. No reviewed screenshot shows the CLOE Developer, DOS runtime or Windows Listener. The negative registration capture shows a Genera Listener and remains private. [Genera demo observation](../clim-demonstrations-and-tutorial.md#clim-lisp-listener-on-open-genera-85) · [Preservation media cross-check](preservation-media-cross-check.md)

## Conformance tests and open questions

Run the following fixtures against a reconstruction as documentary assertions. For historical comparison record exact release, disk and image identities, selected host/port, initial files and logical-host table, ordered inputs, returned values or conditions, and final files and process state. Use independent copies for each save, cancellation or restart. A result on Genera CLIM counts only for the comparison profile.

| Test | Fixture and action | Pass condition or discriminating observation |
| --- | --- | --- |
| Delivery | Migrate a two-file SCT system whose second file uses a definition from the first. Compile and load in the target, define an entry with NIL arguments, simulate, then save. | Trace orders migration before target compilation and dependency use. Application runs in simulation with no new image, then a saved image starts the entry on activation. Compare the precompiled CLOEFL path separately for load without rebuilding. |
| Restart | Give the disposable program an entry counter. Run all four explicit NIL/T pairs for definition and save, selecting the program-level restart once. | Both NIL returns to DOS. Each pair containing T re-enters the program. Record omitted-key trials separately to establish defaults. |
| Host translations | Supply four distinguishable translation destinations, remove each higher-priority selector in turn, and install a logical rule changing BIN to FAS. Load on fresh and already defined hosts. | Writes use explicit, variable, environment, default in order. Fresh successful load returns T. On an existing host even an unavailable translations file leaves the mapping usable and returns NIL. Undefined host with no mapping signals. Wild and concrete basenames survive type translation. |
| Memory | Compare first allocations before and after an immediate startup GC. With promotion enabled, compare age rate one with zero under low growth pressure. Repeat at one and eight generations. | Initial conses occupy dynamic space despite ephemeral method. A rate of one requests aging on each collection. A rate of zero adds no periodic aging. Log generation occupancy when both reporting controls are enabled. |
| Windows | Start base Lisp from DOS, read a form before opening Windows, request the CLOE port, then open a frame. Cancel and accept the file chooser in separate trials. | Terminal precedes graphical frame. Cancel returns NIL, accepting returns a pathname string. Close the focused CLOE window and then Windows and record the DOS return. |
| TODO-RUNTIME-BINDINGS | On recovered Developer and PC installations enumerate each context's effective tables recursively through prefixes, mode overrides, focused pane and presented type. Capture colon/F1 and debugger ? listings. Exercise both columns of all 29 rows and every supplemental path above with distinguishable buffer, history, output and stack contents. | Verify each leaf's action and resulting context. For every prefix exercise cancellation, one unbound continuation, modifiers, numeric arguments and repeat. Compare menu entries with actual accelerators and translators. Record shadowed and inherited handlers, exhaustion and unknown leaves. A missing table or unexplained extra leaf keeps effective binding compatibility open. |
| TODO-RUNTIME-TRANSFER | Interrupt a two-component migration after the first destination file becomes visible, inventory the target, then retry using the same root. | Determine which files and journal entries persist, whether retry replaces or skips them, and whether the resulting plan compiles. No atomicity assumption. |
| TODO-RUNTIME-LISTENER | Load the PC CLIM Listener and evaluate the two-value fixture, then empty input. Repeat on the base terminal and in the shared demo. Induce an ordinary break in the Listener and use the separate front-end break in a fresh trial. | Compare activation, value count, focus, diagnostics, visible restart choices and resumption destination. Capture a reviewed PC state before claiming visual parity. |
| TODO-RUNTIME-IMAGE | Identify original activator, base and delivered VMI, matching FAS files and a disposable DOS install. Save a tiny program with a known return path, cold-start it and collect loader/version results. | Establish loadable combinations and image identity. File extensions and a successful semantic round trip alone leave byte layout, relocation, foreign calls and ABI unresolved. |

The product tests remain unexecuted. What can be checked today is the release-document binary and record structure, the shared source conditional, the recorded base-world probe, and the Genera comparison capture. Restoring a verified 3.1 distribution would permit the first direct test of the handoff from host migration to PC compilation. [Dossier, artifact inventory and primary manual identities](../cloe-development-and-runtime-environment.md)
