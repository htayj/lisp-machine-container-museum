---
type: Reimplementation Specification
title: Macsyma 421 on Open Genera 8.5
description: A contract for loading and entering Macsyma 421.45, with release-media specifications for algebra, plotting, command dispatch, and expression editing.
tags: [genera, macsyma, symbolic-mathematics, reimplementation, keybindings]
timestamp: 2026-12-06T14:49:02-05:00
---

# Macsyma 421 on Open Genera 8.5

## Reconstruction claim and release profile

Macsyma 421.45 loads into the stock Open Genera 8.5 Listener and opens a separate activity. On the museum machine its first frame waits for product activation. That is the last observed state. This specification also defines operations that a reconstruction can implement and test from the distribution, including the distinction between evaluating and printing an expression, the order of plot sampling, and structural editing by keyboard.

| Compatibility target | Required comparison |
| --- | --- |
| Startup behavior, stock 8.5 VLM with contributed 421 media | Distinguish absent system, unresolved logical host, loaded system, and selected frame awaiting activation. Compare the visible states below. |
| Release-media semantics, 421 core on the Lisp-machine branch | Reproduce the documented operations for the stated inputs, the compiled menu paths, and the static Display Editor registrations. Report manual-derived results separately from comparisons against an activated 421.45. |
| Compatibility axes we reserve | Effective patched dispatch, general equivalence of algebraic normal forms, historical source/API compatibility, saved files, translated binaries, VLM ABI, timing and pixel identity require further evidence. |

**Normative language.** MUST identifies a requirement within the indicated target. A test marked open gives a comparison to perform. Passing one mathematical fixture establishes only that case.

## Evidence and artifact identities

| Code | Witness and inspection | Scope |
| --- | --- | --- |
| S | Licensed `contributed/macsyma-421/defs/sysdcl.lisp.~382~`, 14,509 bytes, SHA-256 `da1cee54215bdbf769cb8495ac49d40abfebcbae99a0a65446f7b34da70b5943` | System declaration, conditional target selection and module grouping. Lines 509–520 place the Help and structural editor modules in the Lisp-machine branch. |
| B | Released system directory version 28, component directory version 4, patch directory version 93. Direct census of the tree gives 216 files and 4,265,771 bytes. | The installed core has 167 component entries per target. The declaration describes experimental 421.0, the distributed patch directory reaches 421.45, and a writer's world header reports 421.43. The frame banner independently identifies the running patch level. [Release inventory and checksums](../macsyma-421-symbolic-mathematics-environment.md#release-and-artifact-boundary) |
| E | Compiled modules identified below, examined as data. The seven `lispm` binaries include a supervisor, two menu modules, extensions, install, buffer and TeX support. | Registrations, typed presentation names, command metadata and key arguments. Source-level algorithms and patch-time overrides require separate evidence. |
| M | Local engineering manual `manual/engrman.mdoc.~941~`, 1,069,409 bytes, SHA-256 `e0db5fd7482d5044d9d16f04aa800ff8fb3f14bf6385d85b68605b868e054098`. Counting lines beginning with an ampersand gives 2,510 topics. | The contracts below use named topics in this distributed, multi-platform manual. A documented default is an oracle candidate for the VLM. |
| R | Clean-world registration query and private-media Genera Xvfb runs, identified below. | System lookup, load completion, activity entry, activation boundary and host stop only. |
| H | System 46 at Git `8e978d7d1704096a63edd4386a3b8326a2e584af` defines an editing mode in `COM-MACSYMA-MODE`. The System 99 patch-directory header preserved at LM-3 Fossil `4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91` names experimental Macsyma 6.0. Fateman's historical paper describes the language and its multiple representations. | Historical lineage. Neither tree supplies the 421 product bodies. [System 46 mode](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/nzwei/modes.49#L425) · [LM-3 header](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=patch%2Fsystem-99.patch-directory) · [A Review of Macsyma](https://www.bitsavers.org/pdf/mit/macsyma/Fateman_ReviewOfMaxima_1982.pdf) |

In the following table every file has suffix `.vbin.~1~`. Hashes identify the licensed inputs to the static dispatch inventory. The local analysis used the original bytes, including character and symbol records, without loading them into a host Lisp.

| Module | Bytes | SHA-256 |
| --- | ---: | --- |
| `lispm/lmsup` | 38,450 | `2eb2a1f97a50dcb81539eed4abae06a35fb2b6e915189c8b23cd4fb72df1fb5f` |
| `lispm/command-menu` | 37,146 | `38c8da83118b76d87421b7d1b6a7d628c643e083dda9f76f58ae3d0b13f89e41` |
| `lispm/menu-defs` | 267,908 | `a635aeaab233914200d2b163e855234e16dd7cbf6df7a61904a200ae8d72f332` |
| `tools/edctl` | 20,052 | `09dd3a720bd7dc57dde6d6e23b46af757298808826e0ccfa4296e73326903bf9` |
| `tools/edexp` | 17,514 | `0354cf5dde3dc53b042a088871f79bd000ebcdb53c343ea475938b7665c500ab` |
| `tools/edbuf` | 8,908 | `3dc08c3bf9be3d003bfa27a91f11116d765ffe741fe1baad4814bd9cb9ec419e` |
| `system/medit` | 12,352 | `1ffcd08eee058072a9a2a6f04d48e0928de2cc8763e02ebfb7e85610a2358836` |

## Load, selection, failure and recovery

| Initial state | Input and ordering | Observable result (R) |
| --- | --- | --- |
| Clean base | Query the MACSYMA and CLIMAX packages and attempt an error-contained SCT version lookup. | Both package lookups return NIL. The system lookup signals a condition, contained by the probe. The Listener remains usable. |
| Private release available, logical host unresolved | Attempt SCT load before establishing the product's logical pathname translations. | In `roadmap-apps` generation 8 SCT locates the declaration, then stops on the unknown MACSYMA file-server host. Partial module state and retry in that same Lisp process are unknown. |
| Cold private world, media peer available | Log in without an init file, disable More processing, translate SYS to the private media, load `SYS:SITE;MACSYMA.TRANSLATIONS.NEWEST`, issue `Load System Macsyma`, and wait for the ordinary Listener prompt. | Generation 12 reached 421.45. Its capture shows load completion and its final shutdown status is unknown. Generation 14 repeated the cold load. |
| Load complete, Listener selected | Issue `Select Activity Macsyma`. | Generation 14 selected Macsyma Frame 1, identified version 421.45 and waited in `Await License Agreement`. The runtime test MUST stop at this prompt on the museum configuration. |

These are separate state transitions. Counting a successfully delivered selection command as a frame, or a frame as a working algebra prompt, would incorrectly pass generation 12 or 14 respectively. The clean-world session was `d42-macsyma-registration-20260718`, generation 1. Its 36 action records have SHA-256 `31a5bd4e6287d1fd708ea4a8840a4db43fd31c05320c25a9ac8afa779edc9430`. [Clean-world observation](../macsyma-421-symbolic-mathematics-environment.md#controlled-genera-85-observation) · [Private media configuration](application-enablement-roadmap.md)

![Version 421.45 banner and notice that this machine needs a Macsyma password](../assets/genera-screenshots/macsyma-password-prompt.png)

*Runtime observation, roadmap-apps generation 14.* The selected frame identifies the patched product and explains why there is no first algebra result. The crop ends before the machine identifier and registration instructions.

**Reuse of this image.** This article uses one 705 × 126 native-resolution crop to distinguish two claims a preservation test might otherwise conflate, opening the application and reaching its evaluator. Its subject is a functional version and status notice. The crop contains only enough of that one state to identify the release and the interruption. It supplies neither a usable product nor a substitute for the distributed documentation. These four considerations support fair use for this specific comparison under 17 U.S.C. §107. The runtime credits Macsyma, Inc. and MIT. Genera is associated with Symbolics. No endorsement is implied. The screenshot is excluded from project software and content licenses. [Per-image provenance](../assets/genera-screenshots/index.md#macsyma-activation-prompt) · [Image rights and contract review](../screenshot-publication-rights-review.md#newly-enabled-applications)

### Runtime comparison record

In generation 14, the six actions above each have a linked successful delivery outcome. At 12:02:38 UTC on 6 December 2026 the harness captured `0048-step` from main window 4194310, 1200 × 900 at (+72,+55). The crop starts at (+30,+80) in that capture. The private action log SHA-256 through record 12 is `002b0db77cec9e225829ae49120a5e9c4933781061785f4294545222ea1291b9`. The catalog records both PNG and decoded RGB hashes for the source and crop. The published PNG is `0a2f6a9cbf130b308882f2c772824d283be644a3de9c87ed634ccf81552fe52c`.

| Reproduction input | SHA-256 |
| --- | --- |
| Base and private world, 54,804,480 bytes, also equal at stop | `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` |
| Private debugger at start | `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| VLM at exec | `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7` |
| ifconfig and X compatibility preloads at exec, respectively | `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7`, `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1` |
| Time responder and configuration at exec, respectively | `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb`, `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086` |
| Python 3.11.14 toolchain manifest | `3adae999bbe420182f22adc2499fcc82449a46eaf580a362de9c0e718fa6b37d` |

The generation record `runs/generation-0014.json` (SHA-256 `db7dcbee7cb8210f15209e0963275f94aa40c173a2434915f0c8575a7e9a6231`) identifies the tool commands and Bubblewrap filesystem, process and network sandbox. This run enabled the private media peer with no external route. The host observed the shutdown prompt, sent confirmation, observed its acceptance and cleanup progress, then force-stopped the stalled VLM. Launcher exit was 137, Xvfb exit was 0, and run state may be incomplete. The harness made no process checkpoint. In-guest save and checkpoint status are unknown.

## State model and mathematical operations

**S, B, E, M.** SCT owns the installed system. The Genera activity owns the listener, topic and command panes and routes plots to a plot window. In the compiled supervisor the flavor definition for MACSYMA-LISTENER lists TV:NOTIFICATION-MIXIN, TV:PROCESS-MIXIN and DW:DYNAMIC-WINDOW in that order. This identifies the listener substrate directly. The command-menu binary contains DW and presentation-type definitions, and the buffer module references ZWEI. These witnesses extend the declaration-only classification in the substrate survey. They establish TV/Dynamic Windows integration for the frame and ZWEI integration for buffers. Exact loaded flavor precedence is open. CLIMAX is a product package. No CLIM application-frame definition or CLIM dependency has been established for this release. [Substrate survey](../clim-use-across-lisp-machine-software.md#d42--macsyma-421)

An activated session needs a reader with an operator table, variable and function bindings, evaluation options, a current input and result, and a display capable of associating a selected branch with a mathematical object. The representation is an implementation choice (inference). The following **M** rules constrain observable behavior regardless of representation.

| Operation | Input, ordering and required result |
| --- | --- |
| Read, evaluate, display | Read through a terminator, then evaluate. A semicolon requests result display. A dollar terminator suppresses result display while preserving effects such as assignment. `INCHAR` and `OUTCHAR` default to c and d for input and output label prefixes. `DISPLAY2D` defaults true. Turning it off selects one-dimensional display. Test label creation separately for suppressed and failed requests. |
| Factor and expand | For a polynomial over the integers, `FACTOR(exp)` returns factors over that domain. `EXPAND(exp)` distributes products and powers of sums. Compare both the factor structure and the expanded polynomial. Polynomial equality alone would accept an unchanged input to Factor. |
| Evaluate and retain nouns | `DIFF(exp,v)` computes a first derivative. Explicit noun `'DIFF(exp,v)` preserves a derivative expression. `INTEGRATE(exp,v)` may return an integral noun when it cannot find a primitive. Distinguish that ordinary symbolic result from a command error. |
| Part and substitution | In `PART(exp,n1,...,nk)`, apply each index to the part reached at the preceding step. `SUBSTPART(value,exp,...)` returns the reconstructed expression, with index zero selecting an operator. `INFLAG` defaults false and changes which representation is traversed. A selected occurrence needs its path, since two branches can have equal values. |
| Solve and matrix operations | `SOLVE(expr,var)` treats a bare expression as an equation to zero and returns solution equations in a list. Preserve the names of the solved variables. `DET` aliases `DETERMINANT`. Preserve exact numbers for the integer fixtures below. |
| Batch | Read terminated commands in file order. `BATCH` echoes the commands and yields to the console at end of file, serious error or user interruption. `BATCHLOAD` runs silently without per-command labels. `BATCON(true,true)` resumes at the interrupted command and continues to end of file. Prior side effects make the choice of restart line observable. |
| Plot | For `PLOT(y,x,low,high)`, the first sample is at low even if low exceeds high. Use equally spaced samples, with initial `PLOTNUM` of 100 for the ordinary two-dimensional range. Map the smaller x to the left. With the INTEGER range option sample every integer inclusively. A list range supplies its own x values. A curve expression must yield a floating numerical ordinate after numerical evaluation. A symbolic ordinate is an error. |
| Help and extensions | Keep separately selectable Describe, Usage, Example, Demo, Primer and Apropos routes. The Help index associates named topics with optional links and actions. A topic lookup need not have an example. User-defined operators, mouse commands, editor key assignments and loaded packages can change dispatch. Record these changes before comparing results. |

Exact simplifier rule ordering, polynomial factor algorithms, numerical tolerances, branch choices and output layout for general inputs remain open. The installed component families identify suppliers for rational functions, solving, integration, plotting and translation. Their names are insufficient to fix those algorithms. [Component families](../macsyma-421-symbolic-mathematics-environment.md#system-architecture)

## Input bindings and context

**Normative inventories (B, E, M).** For the frame, incorporate both tables in [Complete top-level command menu](../macsyma-421-symbolic-mathematics-environment.md#complete-top-level-command-menu) and [Complete recovered nested menu inventory](../macsyma-421-symbolic-mathematics-environment.md#complete-recovered-nested-menu-inventory). Join each topic to its listed commands and each command to its own listed nested panel, preserving shared entries on every path. The recovered data has eight topics, 69 top-level commands and 49 nested panels with 264 distinct nested names. For inherited editing, use the [Genera Zmacs binding inventory](zmacs-keybindings.md) within its stated coverage.

| Context | Effective operation to implement within the media target |
| --- | --- |
| Activity entry | The observed text entry is `Select Activity Macsyma`. Compiled lmsup also contains a system-program menu entry and an ADD-SELECT-KEY registration with immediate value 65 (A). Test Select followed by A against the live global selector before claiming that effective shortcut. |
| Topic under pointer | Left selects topic, middle opens related options, right opens actions. |
| Command under pointer | Left requests typed arguments, middle offers related commands or Describe, right offers prompt, description, example or related actions as applicable. The Symbolics menu-style preference defaults to MOUSE. With KEYBOARD use the displayed item number followed by `;`. The manual permits a fallback when a style is unavailable. |
| Mathematical presentation | Meta-Left expands and Meta-Right factors the selected expression. Control-Meta-Middle requests a replacement for Substpart. Control-Meta-Left replaces the operator. Control-Meta-Shift-Middle requests Subst. Super-Left reveals and Super-Right elides. Control-Meta-Right offers Distrib, Evaluate, Multthru, Radcan, Ratsimp, Ratexpand, Simplify, Trigexpand, Trigreduce, Trigsimp or Other. |
| Display line | Middle names the `DLINE-IDENTITY` handler. Its user-visible result and priority when a subexpression is also under the pointer remain open. [Gesture inventory](../macsyma-421-symbolic-mathematics-environment.md#direct-manipulation-of-mathematical-output) |
| Computation and break | Control-] reports progress, Control-Abort returns to the innermost Macsyma top level, Control-Suspend enters a break. Within that break `EXIT;` resumes and `ABORT;` abandons the computation. Partial mutation and the exact Genera debugger handoff remain open. |
| Macsyma Zmacs buffer | Control-Shift-E evaluates a region through Generic Evaluate Region. The 421 media and manual give Indent Relative for Tab. Evaluate Buffer, Evaluate Region, Compile Buffer and Translate Buffer are named commands. TeX conversion can prompt in the minibuffer and insert into a buffer. |
| Linear editor | `MEDIT(exp)` edits text. Omission selects the previous edit, or the value saved by INPUT_SAVE if newer. The manual also mentions Control-E for an Input Editor in 419 and later. Its applicability to this VLM context remains open. |
| Help | A query ending in `?` requests command-line Help. In the structural editor the same character instead describes a key. |

In the stock System 452.22 Zwei Macsyma mode, Tab resolved to Indent Nested.
The effective binding after loading Macsyma 421 still needs a runtime comparison.
[Stock mode lookup](zmacs-keybindings.md#general-mode-deltas)

### MEDIT command grammar

Within MEDIT, an optional signed decimal count belongs to the text command. `nC` and `nR` move forward and backward. `nStext$` searches for the nth occurrence, going left for a negative count. `(` and `[` cross a balanced group to the left, `)` and `]` cross to the right. `nD` deletes characters and `nK` kills through the nth carriage return, with `0K` killing to the left. Both overwrite one save register. `GR` inserts its contents. `Itext$` inserts text and leaves the cursor to its right. Omitting the insertion argument reuses the previous insertion string. Two dollar signs terminate the command sequence and another pair at the outer prompt exits and evaluates. The manual labels these as selected commands. The compiled editor also names up-line and down-line operations whose keystrokes remain unresolved. (M, EDITOR and MEDIT. E, system/medit.)

### Display Editor registrations

**E.** These tables specify the recovered default registrations in the three core modules. To reproduce the inspection, locate the load-time SET-KEY forms, follow repeated references to the same operator and command symbol, and read their one-character arguments, lists of alternatives, or two successive character arguments. The first registrations in edexp and edbuf name forward-branch and copy-region. In edexp the three-argument list record at decimal byte offset 2402 registers backward-branch with two alternatives. In edbuf the four-argument record at 7360 registers the two-stage select-buffer command. Offsets are zero-based in the files identified above. Numeric literals below are hexadecimal Genera character words, not host keycodes. C means Control and M means Meta. Codes whose physical legends were not independently verified remain numeric.

| Direct input in structural editor | Command, in matching order for grouped inputs |
| --- | --- |
| C-F or `0019`, C-B or `0018` | Forward branch, backward branch |
| C-P or `010B`, C-N or `0001`, `<` or `0017` | Previous level, next level, top level |
| C-A, C-E, M-F, M-B | First branch, last branch, grow region, shrink region |
| C-D, C-K, C-R, C-T | Delete region, kill following branches, replace region, transpose branch |
| S or C-S, C-V | Simplify region, evaluate region |
| `+`, `*`, `/`, `^` | Add to, multiply, divide, exponentiate the region |
| E, F, D, I, M, P, R, `:` | Expand, factor, differentiate, integrate, multiply through, partial fractions, rationally simplify, assign expression |
| C-C, M-C, M-I, M-R | Copy region, copy expression, insert expression, replace expression |
| M-A or M-<, M-E or M->, M-P, M-N | First, last, previous, next expression in buffer |
| M-T, M-D, M-K, C-L or `008C` | Transpose expression, delete expression, kill following expressions, new window |
| C-^, `009F` | Apply Control or Meta, respectively, to the next key. Dispatch the resulting character in context. The read-key metadata also names a Control-Meta prefix. Its example mentions C-C, which edbuf registers for copy-region. Effective precedence requires the live test. |
| 0 through 9, each plain, C, M or C-M | Accumulate a numeric argument. All 40 combinations are present. |
| Minus, plain, C, M or C-M. C-U | Negate argument. C-U multiplies the repeat count by four. |
| `?` or `0086`, either plain, C, M or C-M | Describe key. Read the key to describe, including any prefix, and report the associated command or undefined key. |
| M-X, C-G, Space, `~`, C-Z, `029F` | Read an extended command name, abort current editor command, refresh display, enter Lisp debug, exit editor, evaluate a Macsyma expression |
| C-X | Read a second key in the C-X table below. |

| After C-X | Leaf |
| --- | --- |
| B | Select buffer. An empty response selects the previously selected buffer. |
| C-B | List buffers. |
| C-C | Exit editor. |
| C-E | Evaluate Macsyma expression. |
| C-G | Quit current command. |
| C-Z | Return to Emacs. |

The extended-command reader dispatches by long name. Its inventory includes the operations above and Assign Key, Describe Command and List Keys. Assign Key requests the command and then the actual key. List Keys enumerates the single-character and C-X tables separately. Preserve an undefined-key outcome for misses in either table. The binary has distinct diagnostics for an undefined key, a prefixed miss and an undefined command. Physical key normalization, long-name aliases and fallback into inherited editor facilities remain runtime questions.

The editor tracks a buffer list, current and previous buffer, current expression, and selected region within the expression. Branch motion preserves region width and stops at the last branch when moving forward would overrun it. The editor retains a distinction between passing an argument and iterating a command. For example, a numeric argument to replace-region requests insertion without evaluating the replacement. Treating every numeric argument as a loop count changes the expression. Minibuffer expression input ends with a semicolon. The empty-buffer case has an editor diagnostic. Abort, failed-command recovery, and retention of earlier edits after failure must be compared at the editor's own top level. (E, edmac, edctl, edexp, edbuf and edlm.)

## Conformance tests and runtime closure probes

Record the selected target, loaded patches and extensions, options, prior input labels, ordered input, result and final context. Use synthetic variables in a fresh working session. Compare exact values and expression structure before rendered text. The startup row has historical runtime witnesses. The following mathematical and editor fixtures describe expected results or discriminating observations for a separately authorized, activated installation.

| Test | Setup and input | Pass condition or open observation |
| --- | --- | --- |
| START | Compare clean lookup, load with unresolved product host, cold configured load, and selection in that order across the identified runs. | The four outcomes match the state table. Only the selected generation 14 frame provides runtime evidence of the prompt. |
| READ | Submit `d42v:7$` then `d42v+2;`. Repeat the second request with DISPLAY2D false. | First assignment has no result display. The next value is exactly 9 in both display modes. Capture labels and prompt separately. |
| ALG | With unbound x, submit `factor(x^2-9);`, then expand its result. Compare `diff(x^3,x);` and its quoted noun form. | Factoring gives linear factors equivalent to x−3 and x+3, expansion restores the polynomial, differentiation gives 3x², noun retains its derivative operator. Factor order, operand print order and label case are open. |
| PATH | Compare `part([a,[b,c]],2,1);` and `substpart(z,[a,[b,c]],2,1);` with unbound symbols. Compare FIRST on x+y under both INFLAG settings. | First pair yields b and [a,[z,c]]. Under the manual's INFLAG example FIRST changes from y to x when switching from false to true. Capture actual operand order in 421.45. |
| SOLVE | Submit `solve(3*x-6,x);` and `det(matrix([2,3],[4,5]));`. | A list containing x=2 and the exact integer −2, respectively. |
| PLOT | Collect samples from a curve that records each x before returning x², with low 3, high 1, INTEGER. Repeat with an unbound symbolic ordinate. | Successful evaluations visit 3, 2, 1, with horizontal positions increasing left to right from 1 to 3. The symbolic ordinate gives an error. Record whether a partial plot remains and whether a second valid request reuses the same window. |
| FILE | In a disposable file, assign a variable with a dollar terminator then use it in a semicolon-terminated expression. Run BATCH and BATCHLOAD from equivalent initial states. | Both evaluations see the assignment. Compare the echoed commands and per-file labels against the silent route. Interrupt after the first command in a separate run and record the first command revisited by BATCON. |
| TEXT | In MEDIT move to a known position, delete two characters, then delete one more. Yank with GR. Test insertion with and without its text argument and exit on a valid expression. | Only the most recent deletion is yanked. Omitted insert text repeats the last explicit insertion. Evaluation occurs on final exit. |
| TODO-RUNTIME-BINDINGS | On a clean activated frame, enumerate every topic, command, nested action, numbered menu, enabled option and typed presentation. In each pane inventory modifier/button combinations and chords, menu accelerators, Help, inherited entries and unbound inputs. In the Display Editor dump List Keys and both tables, recursively enumerate prefix and M-X leaves, test modifier-prefix equivalences and context overrides. Compare all paths against both normative inventories and the tables above. Repeat after assigning one disposable binding. | For every entry record raw input, resolved key/path, context, winning handler, shadowed handler or fallthrough, Help report, argument and outcome. Exercise the safe action or observe command resolution before an irreversible effect. Compare no argument, zero, negative, repeated C-U and an explicit count. Check prefixed and direct misses. Record additional or missing leaves, including MEDIT commands and any runtime changes from patches. Effective binding conformance remains open until the enumeration and dispatch agree. |
| TODO-RUNTIME-ABORT | In an activated disposable session suspend a finite calculation after it records a marker. Resume once and abort on a second trial. Cancel a typed replacement in the Display Editor. | Distinguish resumed from restarted evaluation by marker count. Record prior bindings, partial mutations, labels, focus and recovery prompt. Compare cancellation before and after submitting the replacement. |
| TODO-RUNTIME-PANES | Use a harmless expression with two equal subexpressions. Select just one, invoke replacement, then test middle-click on a whole output line. Open Help and one named plot. | Record which occurrence changed, the result of DLINE-IDENTITY, actual Help navigation, plot ownership and default display settings. The existing frame crop cannot resolve these questions. |

## Known unknowns

The algebra listener, plot window, structural editor and their post-activation failure paths have no museum runtime captures for this profile. Product internals, licensed Help text, registration data and raw captures remain private. The specification's new static binding evidence can be checked without those runtime observations.

Local artifact and archived harness records inspected 2026-12-06.
