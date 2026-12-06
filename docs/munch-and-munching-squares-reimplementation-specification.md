---
type: Reimplementation Specification
title: MUNCH and Munching Squares
description: Release-specific plotting, switch-register, keyboard and lifecycle contracts for the System 46, LM-3 System 303 and Open Genera versions of MUNCH.
tags: [mit-cadr, lm-3, genera, demonstrations, graphics, reimplementation]
timestamp: 2026-12-06T14:31:45-05:00
---

# MUNCH and Munching Squares

## Reconstruction claim and release profiles

MUNCH toggles one pixel per accumulator step. Its 16 switches set the *increment* added at each step. For example, a zero register repeatedly inverts the origin. It does not freeze the drawing. A reconstruction MUST preserve that distinction and the selected release's input loop. The historical terminal program retains the register across calls. The later four-pane programs retain a window across calls and start a fresh traversal on every entry.

| Profile | Entry and dependencies | Compatibility target |
| --- | --- | --- |
| S46 | USER-package MUNCH in the MIT System 46 composite HACKS file, current terminal sheet, keyboard primitives and public fonts | Direct terminal call with optional parameter, including its two keyboard-row branches |
| S303 | MUNCH 17 in the maintained LM-3 System 303 tree, HACKS package, HAKDEF registration and TV constraint frame | Direct call or the Munching Squares leaf of the HACKS menu |
| G85 | Open Genera 2.0 / Genera 8.5, HACKS 440.0, MUNCH 4010, non-CADR reader features, local screen and terminal for descriptor launch | Direct call, legacy chooser leaf or MUNCHING-SQUARES descriptor revision 9 |

Level 1 requires the arithmetic and ordered raster transitions. Level 2 adds the selected profile's complete application-owned input, layout, display updates and exit behavior. In the normative language below, MUST identifies a requirement derived from the selected source. The compatibility levels reserve historical Lisp ABI and compiled-file compatibility, clock rate, exact font rasterization and host key mapping. Munching Tunes is a separate sound program. The named normative companions for the surrounding launchers are the [System 303 HACKS specification](mit-cadr/cadr-hacks-display-sound-and-novelty-suite-reimplementation-specification.md) and the [Genera HACKS specification](genera/genera-hacks-demonstration-suite-reimplementation-specification.md).

## Evidence and artifact identities

The public S46 witness is Git commit `8e978d7d1704096a63edd4386a3b8326a2e584af`. The separate maintained S303 witness is Fossil check-in `4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91`. Private Genera identities below refer to licensed installation media. Byte counts and SHA-256 distinguish source and compiled witnesses. Verification date 2026-12-06.

| Profile and file | Bytes | SHA-256 | Evidence used |
| --- | ---: | --- | --- |
| S46, `src/lmio1/hacks.189` | 29,390 | `041b2d551f22a136adbc162c8b4d17c64825bef28356b02cdd4a417d2518a871` | Lines 190–305, terminal loop and arithmetic. Lines 307–356, switch closure and font drawing. [Source](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/hacks.189#L190-L356) |
| S46, `src/lmio1/hacks.qfasl` | 22,884 | `da2a263d4762bbae56bdae4188bc42685d86e7638a59d4fdfc92c90150a80f60` | Compiled artifact identity. Which source produced it and which band loaded it are unresolved. |
| S303, `demo/munch.lisp.17` | 12,190 | `5f4b9408e1485709dfc04d5a587465a8f3244c6132df793ffd3feaa75bc7622e` | Lines 8–169, switch mixin. Lines 185–344, panes, loop, dispatch and registration. [Source](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=demo%2Fmunch.lisp.17) |
| G85, `SYS:DEMO;MUNCH.4010` | 15,724 | `f81fb365c3357a2c72e95e5af4c01694c499d1e0abc618c71d6e0603aa67610e` | Lines 60–213, switch mixin. Lines 233–414, TV frame, feature-selected bindings, loop and registration. |
| G85, `SYS:SITE;MUNCHING-SQUARES.DEMO.9` | 3,627 | `03129976aee043b47f4c08e2c5a6af5af6334115a12986a8527aeb1a7c10940d` | Descriptor requires Hacks and supplies zero options, local-screen and local-terminal restrictions, instructions and legal-notice callback. Run calls MUNCH with no argument. |
| G85, `demo/munch.vbin.~4~` | 10,226 | `dfc087f0082a8529cc1c14b13e23ac95d53603d8313a3114a99fba014e79383b` | Compiled media identity. Instruction-level equivalence to 4010 has not been established. |

The System 46 manual identifies the role of the composite HACKS file. HAKMEM items 146–147 explain the PDP-1 display lineage and XOR relation, and item 175 supplies the equal-population successor. Neither document specifies the Lisp-machine keyboard. Where embedded instructions disagree with a branch, the branch determines the source contract and a physical keyboard trial remains due. [Manual](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmman/fd_hac.50#L1-L7) · [HAKMEM, MIT AI Memo 239](https://dspace.mit.edu/handle/1721.1/6086) · [MUNCH dossier](mit-cadr/munch.md)

## State model and plotting contract

Use guest sheet coordinates measured in pixels, increasing rightward and downward. Let V be the current register value, A the accumulator, and B the existing raster. Fixtures use initial unsigned 16-bit V. All three sources accept an explicit initial value before applying any input-result mask. A wider integer can therefore appear in the initial number display while only its low sixteen bits influence the trajectory. None validates the initial argument as a 16-bit integer.

1. Initially A is zero. At each plotting iteration set A to (A + V) modulo 65,536.
2. Let x be the low byte of the updated A and h its high byte. Toggle the low bit of B at (originX + x, originY + (x XOR h)). Preserve the other bits.
3. In S46, originX is inside-left plus half the inside width truncated to an integer minus 128. OriginY is inside-top plus **99** (octal 143). S303 and G85 center each axis independently at inside-start plus half of (inside-extent minus 256), truncated toward zero. Capture offsets once on entry. Within the drawing loop, test for hardware character availability before each step. A full framebuffer refresh on each keyboard poll would erase historical state.
4. For positive V the cycle length is 65,536 divided by gcd(V, 65,536). The mapping from accumulator to local coordinate is invertible. Thus two cycles restore every original bit. This is a mathematical inference that supplies a timing-independent oracle.

The drawing substrate is the terminal's TV sheet in S46 and a TV Flavors bordered constraint frame with a shared I/O buffer in S303 and G85. The MUNCH modules perform sheet access and register their own pane methods. G85's outer descriptor can appear as a Dynamic Windows presentation. The application installs no CLIM frame, port, command table or presentation translator. [Substrate evidence](clim-use-across-lisp-machine-software.md#d53--munch-and-munching-squares)

## Entry, redisplay, exit and failure

**S46.** At load the special value MUNCH is octal 401 (257). A non-NIL argument, including zero, replaces it. If unbound at entry without an argument the fallback is 1. Temporarily install CPTFONT and 43VXMS, remember the sheet's screen array and clear the terminal. Create the global switch closure only if unbound. It captures the sheet, so reentry on a different terminal does not implicitly retarget the switches. Draw the register first with NIL (force all switches off), then with V. Print V with PRINC in 43VXMS at (0,0) after clearing to end of line. Its number base follows the printer environment. The closure centers 16 glyphs using a 23-pixel pitch and draws at inside-top plus 432 (three quarters of octal 1100). TOG is loaded on demand. High-order switches are leftmost.

Poll a character without waiting. When one is present, dispatch it and poll again before drawing. For each accepted numeric operation, including an unchanged result or Form, zero A, mask V to 16 bits, erase the 256-square field, update switches, then reprint V. With no character, enter the prepared-sheet loop. Break returns NIL and the temporary font bindings unwind. The register and altered screen survive exit. There is no screen snapshot to restore. The global V may have been changed before a later drawing or font operation fails.

**S303 and G85.** Cache the frame, initially absent. Create it with edges (96,88,608,704) in decimal. From top to bottom allocate NUMBER (one line, label Munching Squares), BITS (remaining space), SREG (fraction 0.2 in the constraints), HELP (seven lines). Save the selected window, expose the frame, select BITS, then start with the argument or 257. Clear BITS, print V in octal at (0,0) in the cleared NUMBER pane and set SREG. Run initially enabled. The numeric handler masks its result to 16 bits, zeros A, clears the **entire BITS pane**, prints V and sets SREG in that order. Run status survives this operation. Stop and Go change only run status. With no input while stopped, wait for one item and push it back so that the normal dispatcher handles it exactly once. While running, a dispatch is followed by the hardware-polled plotting loop. The source distinguishes the software input queue from hardware availability. It gives no bound on the latency of a queued mouse update.

End throws to the plotting catch with NIL. Both normal return and nonlocal exit through the protected body deactivate the cached frame and reselect the saved window, in that order. Each new call clears the plot and starts with A zero and its own initial V. Failures during initial construction precede this protection. The source provides sequential drawing effects with no rollback, automatic retry or secondary cleanup guarantee if deactivation itself fails. Invalid initial types can reach printing, bit operations or addition before an error. Exact condition/restart behavior and tiny-sheet out-of-bounds raster access are substrate obligations.

**Switch-pane rendering.** Set cell width to the integer quotient of inside width by 16. Accept new geometry only if the TOG base glyph width is strictly less than the cell width and its height strictly less than the available height. Center a glyph within each cell by truncating the half differences. Size or margin changes recompute accepted spacing. Leftover pixels at the right belong to the last cell. In the default switch style select glyphs starting at octal 60, adding the bit value and two times the color bit. The color bit alternates by groups of three, counted from the low end. Refresh without restored bits invalidates the cached register image and draws all cells. Otherwise scan right to left and update changed bits. The update code advances the cached scan word during comparison, so its old-glyph erase-width argument uses the *next* cached bit. An implementation comparing primitive calls must preserve this detail. New glyph choice uses the current value bit. Refresh HELP when bits were lost or when size changed.

## Complete application input inventory

The table is the dispatch tree for one delivered guest character. Operands use the pre-dispatch value. A numeric leaf always takes the reset path, including an unchanged result. “Row” selects a position in the next table. An empty match there consumes the input with no application state change. There is no application repeat count, numeric argument, menu accelerator or command prefix. Repetition delivers independent events. In S46 Help has a second, blocking input stage.

| Action | S46 | S303 | G85 non-CADR |
| --- | --- | --- | --- |
| Exit | Break | End | End |
| Next higher integer of equal population, then mask (zero maps to zero) | Escape | N | N |
| Append digit d as 8V + d | 0–9 | 0–9 | 0–7 |
| Zero | Clear | Clear-Input | Clear-Input |
| Increment | + | +, Space, Hand-Up | +, Space |
| Decrement | — | Hand-Down | minus |
| Shift left, insert zero | < | minus, Hand-Left | <, tilde |
| Shift left, insert one | code octal 025 | = | = |
| Shift right one | > | Hand-Right | > |
| Restart with V unchanged | Form | Clear-Screen | Clear-Screen |
| Pause / resume | — | Hold-Output or Stop-Output / Resume | Square / Resume |
| Help | ? prints instructions and waits. **Any** next character, including Break or another ?, acknowledges, forces the switch closure off and takes the regular reset/redraw path with unchanged V. | Persistent pane | Persistent pane, or descriptor instructions before launch |
| Otherwise | Old or new row according to secondary keyboard return value | S303 row | G85 row |

| Bit (0 is rightmost) | S46 old keyboard | S46 new keyboard | S303 | G85 |
| ---: | --- | --- | --- | --- |
| 0 | Back-Next | backslash | backslash | Complete |
| 1 | LF | LF | grave accent | Page |
| 2 | CR | CR | ) | Backspace |
| 3 | colon | apostrophe | ( | ) |
| 4 | semicolon | semicolon | P | ( |
| 5 | L | L | O | P |
| 6 | K | K | I | O |
| 7 | J | J | U | I |
| 8 | H | H | Y | U |
| 9 | G | G | T | Y |
| 10 | F | F | R | T |
| 11 | D | D | E | R |
| 12 | S | S | W | E |
| 13 | A | A | Q | W |
| 14 | Rubout | W | Tab | Q |
| 15 | VT | Q | Network | Tab |

**Precedence and modifiers.** S46 first masks to octal 377 and uppercases. A false or absent second keyboard value selects the old row, true selects the new. Its Help advertises Space, M and Circle-Plus, but those delivered codes match no explicit action. Circle-Plus is octal 015 in the symbolic name table, distinct from 025. S303 compares commands with CHAR-EQUAL (ignores bits, font and case), extracts the character field for digit arithmetic and uppercases that field for the row. G85 also compares commands with CHAR-EQUAL, but the I-machine comparison in SYS2;STRING.326 lines 278–300 requires equal control bits, ignoring font and folding standard alphabetic case when both characters have zero bits. The row fallback strips bits with MAKE-CHAR before uppercasing. Thus a delivered modified Q still toggles its row switch in G85 while a modified N misses both tests. This refers to the guest character after keyboard translation. [S46 character names](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm2/macros.102#L115-L134) · [S303 character comparisons](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys2%2Fcharacter.lisp&ln=159-166)

**Pointer and queue.** S46 owns no pointer handler. S303 and G85, running or paused, handle any delivered SREG button mask or chord identically. For pane-local x ≥ 0 compute bit = 15 − min(15, trunc(x / cell-width)). Ignore y and button identity. Compute the new absolute value by toggling that bit in the pane's current value *before* scheduling the worker. The worker installs that value, updates the visible switches, then the pane's after-method injects a tagged new-value list into shared keyboard input. When BITS consumes that list, use its second element as the numeric result. Other list tags have no action. Two clicks evaluated against the same old value can schedule the same replacement. Do not impose an atomic toggle at dequeue. Motion in SREG shows a hollow blinker at the cell glyph origin minus two pixels on both axes. End of mouse handling hides it. Other panes have no MUNCH button, motion or presentation action. Keyboard ownership remains with the selected BITS pane. Generic window-manager gestures, global interrupts, chooser highlights and descriptor operations follow the named launchers or TV substrate.

## Runtime evidence and screenshot coverage

On System 303-0 the compiled MUNCH 17 frame started at octal 401. Space advanced it to 402 and typing 1 shifted the value and appended the digit to produce 4021. The plot and switch strip changed. End returned NIL to the Listener. A separate chooser trial returned to the menu and exited with Quit. The private continuous capture spans 162 frames. [Input, run, capture and disk provenance](mit-cadr/cadr-hacks-display-sound-and-novelty-suite.md#four-demos-on-system-303-0)

![Munching Squares showing octal 4021, a square raster of plotted points, and sixteen switches below it.](assets/mit-cadr-screenshots/system-303-munch-4021.png)

*System 303-0 runtime observation.* The octal display and switch strip show the result of the same digit input while the plot is active. [Capture and rights record](assets/mit-cadr-screenshots/index.md#system-303-munch-at-octal-4021)

The isolated G85 base-world probe found no MUNCH function and no loaded Hacks system. Descriptor discovery reached a site-login prompt. Its 54,804,480-byte base VLOD has SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672`. Shutdown in that session accepted confirmation, began cleanup and required bounded force. Later media-enabled sessions loaded Hacks 440 and reached the MUNCH frame on the stock X console. [Isolated and media-enabled observations](genera/genera-hacks-demonstration-suite.md#runtime-observation-and-screenshot-status)

**G85, direct entry.** Two cold boots of stock 8.5 with private release media opened the frame at octal 401. The plot pane stayed blank and a Listener error notification appeared. Selecting that notification in generation 2 exposed an array access to a 510 × 365 indirect X drawable. In the released drawing loop the current screen array supplies both the old and new pixel. The observed X screen cannot provide the array that this path expects. Direct entry establishes the frame layout but leaves successful plotting, pause and normal exit unverified on this console. [Diagnostic and capture record](genera/genera-hacks-demonstration-suite.md#munching-squares-on-the-stock-x-console)

**G85, loaded functions.** In generation 3, mapping the installed 16-key row through `MUNCH-PROCESS-CHAR` with value zero returned every successive power of two from 1 through 32768. From value 3 the digits 0 through 7 returned decimal 24 through 31; 8 and 9 returned NIL. The equal-population successor returned 0, 5 and 65536 for inputs 0, 3 and 32768, respectively, before any caller mask. A freshly constructed frame with the default edges reported **FONTS:CPTFONT** as the NUMBER pane's current font. These probes used function arguments and the actual pane accessor. Physical key delivery and font changes after a resize still require observation. [Run identities](assets/genera-screenshots/index.md#munching-squares-on-stock-open-genera)


## Conformance tests and known unknowns

Record profile, release and artifact identities, initial sheet geometry, ordered guest events, V, A, run flag, destination sheet, affected coordinates and cleanup. The following fixtures are source-derived acceptance tests. Use a recording raster and inject polls at specified iteration boundaries so that host scheduling cannot change the expected result.

| Test | Setup, action and required result |
| --- | --- |
| First points and rollover | From zero raster, V=257 yields (1,0), (2,0), (3,0) as the first three local toggles. At step 255 expect (255,0), at step 256 expect (0,1). With V=32768 expect (0,128), (0,0), then the first coordinate again, now erased. With V=0 the origin alternates and A stays zero. |
| Full-cycle raster | For V=257 require 65,536 unique coordinates, A=0 at the end, every pixel inverted once and the next cycle restoring the initial pattern. Seed the surrounding sheet with sentinel bits outside the field and compare after plotting, independently of the startup clear. |
| Origin | Use inside-left=4, top=7, inside width=513 and height=513. For the first V=257 point expect sheet (133,106) on S46 and (133,135) on S303/G85. |
| Numeric transitions | From V=3 request the equal-population successor and expect 5. From 32768 expect 0 after masking. From 65535 increment to 0. From V=1 digit 9 yields 17 on S46/S303 and leaves 1 with no reset on G85. S46 Form and windowed Clear-Screen must zero A even when V is unchanged. |
| Pause | On windowed profiles run exactly three steps at V=257, stop, poll empty, resume. The next point must be (4,0). Repeat with Clear-Screen while stopped. Observe no toggle until Resume and then (1,0). |
| Binding enumeration | Inject every deliverable character code with each deliverable combination of modifier and font bits into both S46 keyboard-row cases, Help acknowledgement, and each windowed run state. Compare branch, consumed count, V, A, run flag, and reset trace to the two tables. Test lowercase and repeated row keys, unmatched Help, modified N and Q, digits 8 and 9, and successive ? then Break in S46. Inject every button/chord over every pane, misses, and all sixteen cells, testing the first and last pixel of each and the right remainder. Enumerate the launcher paths in each normative companion. Log global interception separately from a consumed unbound character. |
| Switch redraw and queue | Start paused at V=0. Click the leftmost cell, observe SREG=32768 before the tagged input is consumed, then number text 100000 (octal) and A=0 afterward. Inject the same absolute event a second time after seeding a plot pixel and require a second clear. On a refresh with lost bits count 16 glyph writes. A subsequent unchanged value causes zero glyph writes. A cell exactly as wide as its base glyph fails the geometry test. |
| Reentry and abort | Enter with 0, increment twice and exit. Reenter without an argument. Expect V=2 and the captured terminal switch closure on S46, V=257 and the same deactivated-then-exposed frame on S303/G85. On a nonlocal exit after selection trace frame deactivation before reselection. On S46 trace restoration of the temporary font map and retention of the changed terminal contents. |

**TODO-RUNTIME-BINDINGS.** Pair a matching S46 band and keyboard route, log both values from the keyboard poll and test the advertised keys against the delivered octal codes. In S303 and G85 run the complete enumeration above twice, once by injecting guest events and once via the actual keyboard for every mapped leaf. Compare intercepted keys, case, modifiers, click-worker ordering and Help visibility. A guest character oracle alone cannot establish physical key legends.

**TODO-SCREENSHOT.** The S303 native plot and two keyboard changes are recorded above. Its paused pointer path and complete timed plot trace remain open. On the stock G85 X console the revision-9 descriptor [refused the remote screen](genera/genera-hacks-demonstration-suite.md#cold-descriptor-discovery-on-the-x-console). Use a local, array-backed screen for the positive G85 interaction. Enter at 257, pause, clear, click bit 15, verify octal 100401 while paused, then resume and exit. Capture the application while paused, a bounded point trace after restart and the previous window after exit. For S46 use a matching band and the direct call, record Form and Break and the surviving terminal contents. Review each candidate frame before publication. Retain the harness generation, ordered actions, screen and artifact hashes and actual shutdown flags. A timed trace still requires a screen with an array-backed drawing surface. Exact plot pixels, timing and behavior after a size change remain open.
