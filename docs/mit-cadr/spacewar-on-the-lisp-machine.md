---
type: Historical Article
title: Spacewar on the MIT Lisp Machine
description: A source- and runtime-grounded dossier on the CADR and LM-3 Spacewar game, including every control, simulation rule, tunable parameter, SHIP sprite font, lineage changes, and a reviewed live capture.
tags: [mit-cadr, lm-3, spacewar, games, graphics, fonts, runtime]
timestamp: 2026-12-06T16:07:00-05:00
---

# Spacewar on the MIT Lisp Machine

The Lisp Machine Spacewar is a complete two-player real-time game, not a static
graphics demonstration. Two ships share a wraparound or reflecting playfield,
accelerate and rotate under player control, fire limited-lifetime torpedoes, feel
inverse-square gravity from an optional sun, collide, and can escape temporarily
through risky hyperspace. Its maintained LM-3 form is also unusually Lisp-machine
specific: the playfield is a selectable window and a Lisp Listener, every moving
object is rendered as a character blinker, and the `SHIP` raster font is a sprite
sheet containing the sun, torpedo, and rotated ship images.

This page documents two public implementations:

- the released MIT CADR System 46 source at commit
  [`8e978d7`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/swar.2),
  whose accompanying loader starts the game immediately; and
- the maintained LM-3 System 303 implementation at Fossil check-in
  [`4df393c`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=io1%2Fswar.lisp),
  which adds the dedicated window, introductory display, System-key selection,
  abstract key-state input, and several tuning and lifecycle changes.

The runtime claims are narrower than the source claims. On 18 July 2026, the
repository's isolated System 303 harness loaded the exact public source and public
`SHIP` QFASL through its local FILE server, displayed the introductory window, and
entered a live game. The resulting playfield showed both ship designs and the sun.
A December run traced the [SDL3 host keys through the guest decoder](#what-the-sdl3-host-keys-actually-did). Both host Control keys fired the same ship.

## What it looks like

![A live System 303 Spacewar playfield with the two opposed ships and central sun](../assets/mit-cadr-screenshots/spacewar-game.png)

The capture shows the initial live playfield after the start modifier was pressed.
The left ship begins near the upper-left pointing right, the right ship near the
lower-right pointing left, and the sun at the center. The published image is a
768-by-770 crop of the exact framebuffer: it retains the complete Spacewar window
and removes only an unrelated split-screen debugger beneath it. No retained pixel
was redrawn.

The outlines are glyphs, not vector paths or independent bitmap objects. The
[`SHIP` specimen sheet](../assets/mit-cadr-qfasl-fonts/sheets/ship.png) shows the
underlying public raster font. The game directly addresses a torpedo and sun plus
two runs of 32 ship orientations, beginning at character `@` for the left design
and the backquote character for the right design. The recovered QFASL contains 67
glyphs; Spacewar's source directly assigns 66 character positions. No source-backed
purpose has been established for the remaining recovered glyph, so this page does
not invent one.

## Starting, selecting, pausing, and stopping

### Released System 46 path

The public loader [`lmio1/load.swar`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/load.swar)
declares the `SPACEWAR` package, loads `lmio1;swar` and `lmfont;ship`, prints the
form used to stop the game, and calls `SPACEWAR:SPACEWAR`. A contemporary
`INFO-LISPM` record gives the compact user route:

```lisp
(load "lmio1;load swar")
```

The released implementation creates a process and global roving blinkers. It does
not define the later `SPACEWAR-WINDOW`, introductory Listener, or System `W` entry.

### Maintained System 303 path

System 87 release notes instead say to load `SYS:IO1;SWAR` and call the entry point:

```lisp
(spacewar:spacewar)
```

`SPACEWAR` presets and enables the reusable `Spacewar` process. `INIT` loads
`SYS:FONTS;SHIP QFASL` if necessary, creates and selects a square
`SPACEWAR-WINDOW`, explains the controls, and waits until any Control, Meta, Super,
or Hyper modifier is depressed. It then clears the explanatory display, creates
the sun and both ships, and enters the simulation loop.

The maintained implementation registers System key `W` with the label
`Spacewar!`. This selects or creates the Spacewar window through the ordinary TV
system-key registry. The three explicit lifecycle operations are:

| Operation | Effect established by source |
| --- | --- |
| `SPACEWAR:SPACEWAR` | Preset the persistent process to `SPACEWAR-TOP-LEVEL` and enable it. The top level repeatedly initializes and runs games. |
| `SPACEWAR:FREEZE` | Revoke every current run reason from the Spacewar process, stopping simulation activity without deleting the game objects. |
| `SPACEWAR:RESUME` | Enable the existing Spacewar process again. |
| `SPACEWAR:STOP-SPACEWAR` | Hide every current object blinker and revoke all run reasons, stopping the process and removing ships, torpedoes, and sun from view. |

`FREEZE` and `RESUME` are additions in the maintained source; the System 46
version supplies only start and stop. Neither version has a score table, single
player mode, network mode, save file, or independent settings dialog in the
inspected source.

## Complete player controls

The game reads the two physical shift-key banks as ten separate continuous
controls. The names and directions below follow `SHIP-KEY-ALIST` and its source
comment; they are not inferred from modern keyboard conventions.

| Ship | Lisp-machine key | Direct action |
| --- | --- | --- |
| Left ship, `FOO` | Left Top | Accelerate forward while fuel remains. |
| Left ship, `FOO` | Left Super | Turn right at `SHIP-TURNING-RATE`. |
| Left ship, `FOO` | Left Hyper | Turn left at `SHIP-TURNING-RATE`. |
| Left ship, `FOO` | Left Control | Fire a torpedo when ammunition remains and the reload interval has elapsed; holding the key fires at the maximum allowed rate. |
| Left ship, `FOO` | Left Shift | Enter hyperspace when its reload interval has elapsed. This is Shift, deliberately not the Hyper key used for turning. |
| Right ship, `BAR` | Right Top | Accelerate forward while fuel remains. |
| Right ship, `BAR` | Right Super | Turn right at `SHIP-TURNING-RATE`. |
| Right ship, `BAR` | Right Meta | Turn left at `SHIP-TURNING-RATE`. |
| Right ship, `BAR` | Right Control | Fire under the same ammunition and reload rules. |
| Right ship, `BAR` | Right Shift | Enter hyperspace under the same delay, random-return, and failure rules. |

There is one additional start-only input: while the introductory display is
visible, depressing any Control, Meta, Super, or Hyper key begins the game. The
start predicate does not include Top or Shift. Once play begins, the simulation
polls the ten side-specific states above on every cycle rather than consuming
ordinary input characters.

The System 46 program implements the same logical five controls per ship with raw
bits from the keyboard's Unibus register at octal address `764126`. It also exposes
`RB` for reading that register and `DB` for substituting a debugging bit mask. The
maintained source removes the hardware address, bit table, `RB`, and `DB`; it uses
`TV:KEY-STATE` names such as `:LEFT-CONTROL`. That is a real portability change,
not merely a spelling update.

## Simulation and rendering architecture

### Clock and coordinate system

The maintained game requests ten cycles per second (`CPS = 10`) and uses 1,000
internal position units per display dot (`UPD = 1000`). Each cycle:

1. waits until the next scheduled time;
2. waits if the Spacewar window is not exposed;
3. decodes held controls;
4. returns any ships whose hyperspace delay has expired;
5. expires old torpedoes and checks the end condition;
6. detects collisions;
7. moves, accelerates, and rotates objects; and
8. applies gravity.

The order matters. A held control alters acceleration or angular velocity before
movement physics later in the same cycle; gravity is applied after the position
update and therefore affects subsequent movement. This ordering is an
implementation finding not stated on the introductory screen.

The maintained window chooses its inside size from the smaller screen dimension
minus 20 dots. The playable minimum is five dots inside each edge and the maximum
is six dots short of the computed size. System 46 instead hard-codes a much larger
coordinate rectangle, with maxima of 1,377 by 1,530 dots, and renders through
global roving blinkers rather than a dedicated square window.

### Objects and sprite glyphs

Each sun, ship, or torpedo is an `OBJECT` array structure. Its fields include type,
sprite base character, collision radius symbol, position and velocity, acceleration,
orientation and angular velocity, unit-vector projections, collision function,
immovability, ammunition and fuel, last-fire and last-hyperspace cycles, blinker,
and death state.

The rendering is deliberately small:

- a ship is a `TV:CHARACTER-BLINKER` whose character changes among 32 consecutive
  glyphs as its angle changes;
- a torpedo is another character blinker using the first sprite character;
- the sun uses the next sprite character and is marked immovable; and
- object motion changes the blinker's cursor position after rounding internal
  coordinates to display dots.

This design makes the font part of the executable visual logic. Removing or
replacing `FONTS:SHIP` does not merely change typography; it removes the shapes
that communicate object type and direction. The broader sprite-font evidence is
cataloged in [the CADR visual-assets inventory](visual-assets-inventory.md#graphical-fonts-as-sprite-and-symbol-stores)
and [font-usage audit](font-usage-audit.md#direct-runtime-uses).

### Motion and the playfield edge

With the default `WALL-BOUNCE = NIL`, movement corrects an out-of-range coordinate
by one inclusive playfield span. A large enough displacement can leave the
coordinate outside the playfield after that correction. Setting wall bounce to
true reflects both position and the corresponding velocity component and repeats
until both coordinates are inside the walls. The movement routine places the
blinker at the pre-move coordinates after storing the new logical position.

The collision detector sorts all objects by horizontal position, then stops
comparing once later objects are too far away. This normally reduces the work from
all-pairs quadratic scanning toward a linear pass. The left-edge exception can
keep opposite-edge pairs in the scan. The distance calculation still uses their
direct coordinate differences, so a pair can sit one unit inside each opposite
wall without touching. [System 303 movement and collision source](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=io1%2Fswar.lisp)

The effective collision threshold is the greater of the two objects' summed radii
and `TORP-TORP-COLLISION-DISTANCE`. The latter is intentionally larger than two
torpedo radii, making defensive torpedo-to-torpedo interception easier. The same
minimum applies to any pair whose radii sum to less than it, a broader effect noted
in the source comment.

### Sun and gravity

The sun is stationary and does not itself take collision damage. Every movable
object receives an acceleration directed toward each sun, scaled by the inverse of
the squared distance. The default collision policy is `:CORNER`: contact sets an
object's velocity to zero and moves it to the minimum horizontal and vertical
coordinates. Setting the policy to true instead invokes the object's ordinary
collision function; setting it to another value, including `NIL`, leaves no
source-defined collision effect.

### Torpedoes, death, and the end of a game

A fired torpedo begins just beyond the firing ship's and torpedo's combined radii.
Its velocity is the ship's current velocity plus a forward component, so it
inherits the motion of its launcher. Firing decrements the ship's supply and
records the current cycle. Each torpedo becomes eligible for removal after its
lifetime, and collided or expired torpedo objects are kept on a free list for
reuse rather than repeatedly allocated.

A ship collision stops its acceleration and rotation, makes its blinker flash,
and sounds a ship-specific death tone—1,000 for `FOO`, 2,000 for `BAR`—for the
same fixed duration. It also schedules the game to end after the death delay.

If no ship has fuel or torpedoes and no fired torpedo remains on screen, the game
beeps and schedules the same delayed ending. `SPACEWAR-TOP-LEVEL` then starts a new
game rather than terminating the process. The inspected implementation does not
record a winner, count kills, or preserve results across that restart.

### Hyperspace

Hyperspace removes the ship from the active-object list and hides its blinker.
After the delay, the ship returns at a random position, with a random orientation
and a fixed-magnitude velocity in a random direction. It has a 12 percent chance
of immediately invoking its death function. The reload timer is recorded on
return, so the source-defined delay between entries is measured from reappearance,
not departure.

## Complete tunable game parameters

Changing parameters from the Spacewar Listener is described by the program itself
as a traditional part of the game. The following table accounts for every
user-designated parameter before the source's “not interesting for the user”
boundary.

| Variable | Maintained default | Meaning and when it takes effect |
| --- | ---: | --- |
| `SHIP-ACCELERATION` | 4,000 internal units per cycle squared | Forward engine acceleration while Top is held. |
| `SHIP-TURNING-RATE` | `0.50` radians per cycle | Signed angular velocity selected by the two turn keys. |
| `SHIP-TORP-SUPPLY` | 40 per ship | Ammunition copied into each ship at game initialization. |
| `TORP-RELOAD-TIME` | 6 cycles, 0.6 seconds | Minimum interval between successful shots. |
| `TORP-VELOCITY` | 10,000 internal units per cycle | Forward velocity added to the firing ship's velocity. |
| `TORP-RADIUS` | 3 dots | Torpedo contribution to ordinary collision distance. |
| `SHIP-RADIUS` | 9 dots | Ship contribution to collision distance and torpedo launch offset. |
| `TORP-LIFETIME` | 60 cycles, 6 seconds | Time from firing until expiration. |
| `TORP-TORP-COLLISION-DISTANCE` | 10 dots | Minimum collision threshold used when summed radii are smaller. |
| `SHIP-FREQ-ALIST` | `FOO` 1,000; `BAR` 2,000 | Death-beep tone chosen by ship name. |
| `WALL-BOUNCE` | `NIL` | False wraps through edges; true reflects position and velocity. |
| `DEATH-DELAY` | 30 cycles, 3 seconds | Delay between a death or exhausted game and the next initialization. |
| `SHIP-FUEL-SUPPLY` | 500 cycles, 50 seconds of thrust | Fuel copied into each ship when a game starts and decremented only during acceleration. |
| `SUN-FLAG` | `T` | Whether `INIT` creates a sun. Takes effect at the next game initialization. |
| `SUN-COLLISION-FLAG` | `:CORNER` | True means ordinary collision, `:CORNER` relocates and stops the object, other values have no defined effect. |
| `MASS-OF-SUN` | expression corresponding to 2,000 in the source's ten-dot acceleration convention | Strength of inverse-square gravitational acceleration. Negative values produce repulsion, the example suggested by the introductory display. |
| `SUN-RADIUS` | 8 dots | Sun contribution to collision distance. |
| `HYPERSPACE-RELOAD-TIME` | 50 cycles, 5 seconds | Minimum time after a return before another entry. |
| `HYPERSPACE-DELAY` | 30 cycles, 3 seconds | Time spent hidden and absent from physics. |
| `HYPERSPACE-DEATH-PROBABILITY` | `0.12` | Probability of dying immediately on return. |
| `HYPERSPACE-VELOCITY` | 15,000 internal units per cycle | Fixed magnitude of randomly directed return velocity. |

`CPS`, `UPD`, and `HALF-UPD` define the simulation quantization rather than an
ordinary game option. Because most defaults are expressed through them, changing
those constants after the file is loaded does not automatically recompute values
already stored in the parameter variables.

## System 46 to System 303 changes

The two files retain the same object model, collision families, gravity,
hyperspace rules, game-ending logic, and five controls per player. Their differences
show how a hardware-oriented demonstration became an integrated window-system
application.

| Area | Released System 46 | Maintained System 303 |
| --- | --- | --- |
| Display ownership | Global roving blinkers and fixed screen coordinates. | Dedicated boxed Listener window sized to the current screen; simulation waits while it is not exposed. |
| Discovery | Load script starts the process and prints the stop form. | Source registers System `W`; `SPACEWAR` documents that it creates and selects the window. |
| Introduction | No source-defined introductory window. | Multi-paragraph control display and modifier-to-start gate. |
| Keyboard | Raw inverted Unibus bit register, fixed octal masks, and `RB`/`DB` diagnostic hooks. | Side-specific `TV:KEY-STATE` names, eliminating the physical register address and debug mask. |
| Lifecycle | Start and stop. | Start, `FREEZE`, `RESUME`, and stop. |
| Playfield | Fixed 1,378-by-1,531-dot coordinate extent. | Square extent derived from the current screen. |
| Engine tuning | Acceleration `20`, turning `0.30`, sun mass `1,000` in the source's display-scale convention. | Acceleration `40`, turning `0.50`, sun mass `2,000`; several division/fix operations modernized to `TRUNCATE` or `ROUND`. |
| Blinkers | Older `TV-DEFINE-BLINKER` and direct slot/function operations. | Window-owned `TV:MAKE-BLINKER` objects and message-based character, position, and visibility changes. |
| Object motion | The movement loop updates every object, including the sun. | Explicitly skips immovable objects, consistent with the sun's `OBJECT-IMMOVABLE-FLAG`. |

The maintained code also removes duplicate free torpedoes during initialization.
These are source-established implementation differences; they should not be turned
into a claim that every historical intermediate system changed at the same time.

## Runtime verification

### Reproduced route

Session `spacewar-d55-20260718`, generation 1, booted the repository's fresh
`System 303-0` disk under Xvfb. The local Chaos host was `LOCAL-BRIDGE`; the FILE
server root exposed the public System tree as `tree`. Ordinary `MAKE-PATHNAME`
components are canonicalized to uppercase, which does not identify the lowercase
Unix files reliably. The successful route therefore used raw components:

```lisp
(load (fs:make-pathname
        :host "LOCAL-BRIDGE"
        :raw-directory '("tree" "io1")
        :raw-name "swar"
        :raw-type "lisp"))

(load (fs:make-pathname
        :host "LOCAL-BRIDGE"
        :raw-directory '("tree" "fonts")
        :raw-name "ship"
        :raw-type "qfasl"))
```

The source reported that it loaded into package `SPACEWAR`; the font reported
package `FONTS`. Calling `SPACEWAR:INIT` synchronously selected the real window and
displayed its own introduction. A held left Control key satisfied the source-defined
start predicate. The live playfield then showed both opposed ship glyphs and the
central sun. The runtime did not contact an external peer, alter the public source
trees, or write the base disk.

The initial attempt to call the asynchronous `SPACEWAR` entry from inside an
unrelated nested Listener debugger left the background process unable to claim its
display cleanly. That was harness setup noise, not a game defect. Returning to the
Listener top level and invoking `INIT` produced the expected window. The article's
behavioral claims rely on that successful state and the source, not on the failed
exploratory screens.

### What the SDL3 host keys actually did

In a fresh Experimental System 303.0 guest, both host Control keys fired
**FOO's** torpedo. Right Shift sent FOO into hyperspace. BAR kept all 40 shots
and never left the active list. The SDL3 default map sends the left and right
host keys in each tested pair to a common Cadet scancode. The guest still has
separate left and right shift-state words. A host can therefore produce distinct
X key events yet reach the same game control.
[SDL3 default mapping](https://tumbleweed.nu/r/usim/file?ci=330d8248ec2e12af071e287920e681600f75df9ffd854aada5f8a64c9adad64d&name=sdl3-keyboard-default-mapping.defs) · [Cadet scancodes](https://tumbleweed.nu/r/usim/file?ci=330d8248ec2e12af071e287920e681600f75df9ffd854aada5f8a64c9adad64d&name=sdl3-keyboard-cadet-scancodes.defs) · [Guest KEY-STATE](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=window/basstr.lisp&ln=535-557)

| X key or chord held at the sample | Guest state seen by `TV:KEY-STATE` | Observed result of one `DECODE-BITS` call |
| --- | --- | --- |
| Control_L, then separately Control_R | Left Control | FOO's ammunition fell from 40 to 39 to 38. Each sample added a torpedo. |
| Super_L or Super_R | Left Super | FOO acquired positive angular velocity. BAR's remained zero. |
| Alt_L or Alt_R | Left Meta | Both ships had zero turn rate. BAR's counterclockwise action requires Right Meta. |
| Shift_L or Shift_R | Left Shift | FOO's dead flag became `HYPERSPACE` and FOO left the active list. The next neutral sample followed a due return and found FOO active again. |
| Control_L + Control_R | Left Control | One FOO shot. |
| Super_R + Alt_R | Left Super and Left Meta | FOO acquired positive angular velocity. |
| Control_R + Shift_R | Left Control and Left Shift | FOO spent its fourth shot, leaving 36. The fourth torpedo was active while FOO was in hyperspace. |
| All released | None of the twelve sampled side-specific states | Neither ship turned or fired. Both retained 500 fuel throughout the host trial. |

**Probe procedure.** Load the maintained game and SHIP file through the raw FILE
pathnames above and call `INIT` synchronously. Pass the introduction with left
Control, release it and wait for both real ships. For each trial the host held
the named keys, then published a numbered ticket in a private scratch directory.
The guest read twelve TV states (Top, Super, Hyper, Control, Shift and Meta on
each side), called the loaded game's `DECODE-BITS` once and wrote each ship's
fuel, acceleration, turn sign, ammunition, dead flag and the active object types
before the host released the keys. The full host sequence was neutral, left
Control, neutral, right Control, neutral, left Super, right Super, left Alt,
right Alt, neutral, left Shift, neutral, right Shift, neutral, both Controls,
right Super + right Alt, right Control + right Shift, neutral.

The probe advanced the cycle counter by 100 per sample and called the ordinary
hyperspace return routine before each decode, with return mortality bound to
zero. The timing made each isolated action eligible. Continuous movement,
reload timing and random mortality require different tests. The selected SDL3
default table assigns neither Top nor Hyper to a host key. A different emulator
keymap or keyboard backend is a separate profile.

**Independent host trace.** Two runs used the harness's symbolic xdotool
commands. On the traced repeat, a right Control request produced both X keycodes
37 and 105. To isolate the right key, a third run used one numeric
`XTestFakeKeyEvent` per intended press or release on the authenticated display,
with the harness window's focus verified before dispatch. The X server's
`xinput test-xi2 --root` trace matched all 28 intended transitions in order.
The left/right X keycode pairs were Control 37/105, Shift 50/62, Super 133/134
and Alt 64/108. The 18 guest reports were byte-identical across all three runs.
Concatenated in trial order they have SHA-256
`5589b1c648b879f85af63fc2ba4c678c2b7740248e034ad888ecac0ae1456c01`.
The numeric run's raw X trace has SHA-256
`e6dd52baf58b21ac6f168c993320e1a90cc84b230a65b207be49d80a596b6aea`.

**Guest decoder check.** A separate compiled probe crossed all 32 five-control
states for FOO with all 32 for BAR. It rebound the two TV shift-state words for
one call to the real `DECODE-BITS` per pair. For each side the five selected
actions were thrust, positive turn, negative turn, fire and hyperspace. The
corresponding decimal bit weights were 4, 64, 128, 16, 1 on the left and
4, 64, 32, 16, 1 on the right. The probe restored both ships to the active list,
cleared their death flags, set fuel to 500, shots to 40 and both last-action
timestamps to −512, and decoded at cycle 100. It checked each ship's exact
acceleration, fuel, signed turn rate, ammunition, hyperspace flag and active-list
membership. The result `(1024 NIL)` means 1,024 cases completed with no first
mismatch. This includes turn precedence, independent BAR thrust and fire, and
firing and departing in the same decode. The inputs here were guest state words.
Only the XTEST trials above establish host-key reachability.

**December session provenance.** Session `spacewar-input`, generation 1, used
the 269,562,880-byte System 303-0 distribution disk. The base and private start
digest was `4e2ddb91e0f71b70fcc80aff1a8484594251f4765d7f94a5b429b64cca136a00`.
The public base retained this digest and the stopped private disk hashed to
`bb16e46ad81decfe1efe691d36b6aa4ce3fd4ffb82474365de3520989d397cb5`.
The run record gives identical `usim_sha256_at_start` and
`usim_sha256_at_exec` values of
`c1fbc3d7fe0122a9cd76988897f01703030354701db67be360aebd23ad9b946f`.
The archive pins, private System/site/Chaos tree hashes at copy and start,
three private microcode and symbol file hashes, and toolchain versions match
the [D23 fixture identity table](../compiled-objects-qfasl-relocation-and-unfasl.md#a-complete-ship-inspection-through-the-local-file-bridge).
Archive inputs have null Fossil checkout fields. The final run record (6,679
bytes, SHA-256 `29a59bf1d495589e0c9ceb61afb946edfc1f35606f68490faacffcaa71e7d6a1`)
records exit status 0 for both processes, `forced_stop=false` and
`state_may_be_incomplete=false`.

The private 768 × 963 capture `0042-numeric-17` records the right Control +
right Shift trial (PNG `08547da327767a221fbae479ee93ade2784834be6f19457ff10a9f6a4a89e61a`,
RGB `bd08f0fbb812c05bb39137fde517f46b05e53cdde85dbdd0dd6712f5f59af123`).
The guest report identifies the ship and ammunition change. Capture
`0036-matrix-return` records the exhaustive result (PNG
`6751e86313a8393ab0897fa464425446c41c0c3cdddac7c3c0309f723f07c6b0`,
RGB `dbd21ad778cb06a2471bc33220be2f406867a4aa08be0b6eb9a522dad437c287`).
Its screen also retains an earlier interpreted probe's reporting error. The
reported matrix result came from the compiled probe, with source SHA-256
`79048e158f5a2cdef34539b87afb286bae46f80fb4677c7c580ef355305bd1d1` and
QFASL SHA-256 `53a6c6f3c2580243558bb19ccea9fe1f7f921d5e83c625ba163d5afa4f2a641d`.
Both full-screen captures remain private. The reviewed July still above provides
the playfield context.

### System 303 numeric and state-transition probes

The follow-up reused the `spacewar-input` FILE loader, `SW-MASK` and `SW-RESET`
in a fresh System 303-0 guest. After synchronous `INIT` and a left Control press,
the probes supplied synthetic state to the running Lisp definitions. Collision
and movement used real character blinkers. The collision logger called the
ordinary torpedo callback before recording the remaining objects and free list.
For deterministic hyperspace returns the probe replaced `RANDOM-IN-RANGE` for
one call, logged every requested range, and restored the original function.
All probe numbers below are decimal.

| Probe | Guest observation |
| --- | --- |
| Exact half ties | `ROUND` on −2.5 through 2.5 in steps of 1 returned −2, −2, 0, 0, 2, 2. The same quotients resulted from integer coordinates −2,500 through 2,500 divided by 1,000. The real cursor conversion at (10,500, 11,500) placed the blinker at (0, 2) relative to the inside margins. Setting FOO's angle to 1/64 then 3/64 of the game's full turn selected glyphs 64 and 66. |
| Projected increments | FOO at (30,000, 40,000), initially at rest, with acceleration 2 and projections (0.25, −0.75) acquired velocity (0, −2). With both radii zero and torpedo speed 2, its shot started at (30,000, 39,998) with velocity (0, −4). A sun at (30,020, 40,000) with mass parameter 6 gave stationary objects 20 units left and right horizontal increments of +2 and −2 respectively. |
| Three torpedoes | Starting in list order A, B, C at y = 30,000, 31,000, 32,000, equal x = 30,000 produced callback pairs C/A, C/B, A/B. Setting the respective x coordinates to 32,000, 30,000, 31,000 produced B/C, B/A, C/A. Each pair called its first operand before its second. The first pair removed both torpedoes from the live list, yet the scan reached them again. The equal-x trial ended with an empty live list and free stack B, A, B, C, A, C, in top-first order. |
| Contact boundary | Two torpedoes on the same y hit at horizontal separation 9,999 and missed at 10,000. Two torpedoes at x = 20,001 and 59,998 with y = 30,000 and 31,000 survived opposite one another with x walls at 20,000 and 59,999. |
| Wall correction | With x limits [20,000, 29,999], y limits [40,000, 49,999] and FOO starting at (29,000, 41,000), velocity (999, −1,000) landed exactly on the walls. Velocity (1,000, −1,001) wrapped to (20,000, 49,999). Velocity (11,000, −11,001) wrapped once to (30,000, 39,999), still one unit outside on both axes. In bounce mode the latter case landed at (20,002, 49,997) with its original velocity after two reflections per axis. All four cases placed the blinker at (19, 31), the old position after scaling and the ten-dot offsets. |

The death and hyperspace fixture started at cycle 100 with BAR's last return
at 50. BAR could depart at 101 and remained hidden at its due cycle 131.
FOO's ordinary death at 101 switched its blinker to `:BLINK`, cleared thrust and
turn, kept its (1,200, −400) velocity, and set the countdown to 30. A repeat
hit left a synthetic countdown of 11 untouched. Holding all five controls in
both guest banks changed neither ship's resources during decode. In the
subsequent movement phase FOO moved from (22,000, 26,000) to (23,200, 25,600)
and BAR stayed at (22,222, 33,333) with its stored acceleration 77 and turn
−0.5.

The separate compiled decoder probe checked 128 blocked cases. It applied all
32 held combinations to each ship with its death flag set to `T` and then
`HYPERSPACE`, keeping the other bank neutral. It reset supplies and cooldowns
before each decode and compared the flagged ship's motion, resources, visibility
and active membership, along with active-list order and the return schedule.
The result `(128 NIL)` records no mismatches.

At cycle 132, in order, the return routine requested two draws over a full turn,
one per coordinate range, and one in [0, 1). Injecting angles 0 and 0,
coordinates (35,300.5, 40,200.5), and the represented death probability itself
made BAR return alive, visible, and active at (35,300, 40,200) with velocity
(15,000, 0). The schedule was empty and the last-return stamp was 132. The
remaining phases could immediately move BAR to (50,300, 40,200) and raise its x
velocity to 15,077 from stored thrust. The next decode accepted Right Top and
debited fuel. A second, directly scheduled return at cycle 164 used a final
draw of 0 and left BAR active and blinking with its motion controls zeroed,
its new translational velocity intact and the countdown reassigned to 30.

The guest produced matching measurements after loading the game as source and
after compiling the same source bytes with `COMPILER:QC-FILE` and loading the
QFASL. The interpreted driver checked the loaded function kinds before
each pass. The compiler warned about local bindings of `PI` and the use of
`PROCESS-PRESET`. Compilation and the measured cases completed.

### Automatic restart on System 303

The asynchronous probe entered through `SPACEWAR:SPACEWAR` from the top-level
Lisp Listener. It forwarded `INIT`, `DECODE-BITS`, and `GAME-EXPIRE` to the
real compiled functions, with temporary hooks to inject a fixture and record
the cycle and object state. Two separate left Super presses passed the
original introduction and the introduction after automatic restart.

At the first cycle's decode, the fixture set both ships' fuel and ammunition to
zero, sent BAR into hyperspace with a forced due cycle of 1,000, and added a
torpedo with deadline 4 at (25,000, 59,000). The real game loop retained the
torpedo and left the countdown unset through cycle 4. At cycle 5 expiry
removed it and exhaustion set the countdown to 30. The loop reached decode
and expiry through cycle 34, with countdown 1, and reentered `INIT` with
countdown 0 before any decode on cycle 35.

At cycle 34 the hook also supplied a visible synthetic torpedo at the same
position with two references to it on the free stack. Reinitialization kept
the window, hid the old active blinkers, cleared the pending hyperspace return
and countdown, and retained one free entry per test torpedo. After the second
Super press it installed new FOO and BAR objects with 500 fuel, 40 shots, zero
velocity, and cooldown timestamps of −512. The first decode of the new match
had cycle 0. The probe froze there for capture, then called `STOP-SPACEWAR`
and restored the hooks. The guest reported no remaining run reasons and all
three active blinkers hidden.

**Follow-up artifacts.** The fixture names below are relative to the FILE
bridge's scratch `probe` directory. They identify the local harness payloads.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `transitions.lisp` | 7,896 | `1602f2c68d56c9ba600a3038462240c4dbaf75a81f86fc93fbe6155bbd49e55f` |
| `swar-copy.qfasl` | 21,390 | `0c86bbfb23ffe5ff963da68b0aebb8e37c535fa92a29e1649a80bb04d3d411d7` |
| `source-final.txt` | 2,550 | `38ed17e47947b591d1560b0eb2e8ad1fbc1a03b15e88a56884911a70562291fc` |
| `compiled-final.txt` | 2,602 | `faf011c7d1a844b1282ddcdbb3245aa30da780b859ef9f370c142cd345cdd3b1` |
| `blocked.lisp` | 1,277 | `8356ecf65a597c941a8dc87ae7741614277288773b74d39465ed78fb25a76ca5` |
| `blocked.qfasl` | 1,850 | `fbc46c569fa1d7df5335654d1dcfe74d5734216962dbcfbf34a5cdf6756a3648` |
| `blocked.txt` | 10 | `4bea216ecf5acf0c8ac4a77cce91714a55fa5ad54c82a1b6f2fe4c74a8df974f` |
| `restart.lisp` | 3,494 | `07d2cdb73c8ce39650cf0b2e001262724d936f30ba598503a31262406ff74068` |
| `restart.txt` | 1,473 | `eabf5bc049e6dd56bc312482b10f81b5f5572bf2becec0596d03a2fb3933f3f4` |

Private 768 × 963 captures from session `spacewar-transitions-20261206`,
generation 1, document the action boundaries. The existing reviewed playfield
image shows the same viewport and the two ship roles.

| Capture | State | PNG SHA-256 | RGB SHA-256 |
| --- | --- | --- | --- |
| `0030-compiled-result` | Compiled game returned from the transition fixture | `5485d30d9a1b84570f584c1cddfc0279553932bdbd04ef62c8db841ba68ff139` | `efebd31526ef633300270d63e465b33e3c616ea06c4b3a2f7596a36ce33156f5` |
| `0033-restart-gate` | Introduction after countdown expiry, before the second Super press | `9268f51789d5e61b928d33e7e5721b121bf30d24242d71e36ae82d9c52c65d04` | `87ddbeef05474f1b4abd6b03222e58276914ee11d80b0d6fe2b09d87dbdbbb53` |
| `0034-restarted-field` | New match frozen on cycle zero | `32ca5e82a9085965862cf9a15e5eecd4f5ad5b54d36fd3cdd1e68ab267b09df9` | `8ebe79cfe549fc20fe3f746126b7923b8c0fd7a4144a4e4a9d53d4d0a96e1fe2` |

The ordered host commands are recorded in the private `actions.log` (SHA-256
`4db35b357c35e5850e2dd07b4d824a9dc45ef4c7f4041182d8db587401746a8e`).
The exclusive session cold-booted the 269,562,880-byte System 303-0 disk.
The base before and after and the private disk at start had SHA-256
`4e2ddb91e0f71b70fcc80aff1a8484594251f4765d7f94a5b429b64cca136a00`.
The stopped private disk hashed to
`bb16e46ad81decfe1efe691d36b6aa4ce3fd4ffb82474365de3520989d397cb5`.
The start and execution-time emulator hashes in `run.json` were both
`c1fbc3d7fe0122a9cd76988897f01703030354701db67be360aebd23ad9b946f`.
The public archive pins, private System/site/Chaos tree hashes at copy and start,
private microcode and symbol file hashes, and toolchain versions match the
[D23 run identity table](../compiled-objects-qfasl-relocation-and-unfasl.md#a-complete-ship-inspection-through-the-local-file-bridge).
Fossil revision fields at public start and private copy are null for these
archives. The final 6,880-byte run record has SHA-256
`1434bd487722840ba7740798c3a7a74a092f0b8bf894666cb695c14e109d6c69`.
It records exit status 0 for usim and Xvfb, `forced_stop=false` and
`state_may_be_incomplete=false`.

### Capture and session identity

The following table identifies the July initialization session.

| Item | Recorded value |
| --- | --- |
| Guest | Experimental System 303.0; load band `System 303-0` |
| Session interval | 2026-07-18 11:48:05–12:17:26 EDT |
| Public and private-start disk SHA-256 | `bb16e46ad81decfe1efe691d36b6aa4ce3fd4ffb82474365de3520989d397cb5` |
| Public System check-in | `4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91` |
| Public emulator revision | `330d8248ec2e12af071e287920e681600f75df9ffd854aada5f8a64c9adad64d` |
| Executed emulator SHA-256 | `707a77d23e28ea1c45ae0eb0145dc181fa7ba649b9defc30044d4f847ac2c5be` |
| Toolchain manifest SHA-256 | `3adae999bbe420182f22adc2499fcc82449a46eaf580a362de9c0e718fa6b37d` |
| Raw capture | `0031-spacewar-game-started.png`, 768 by 963; PNG SHA-256 `550d87596d4cc2efd1be24ab58f8955dedf509d9b8515ee98e4492fc2d577f91`; decoded-pixel SHA-256 `356fb32cb25aae5b83aa324cecc4d508900a8accf0217aabd3f7e9eee82a96a5` |
| Curated crop | `spacewar-game.png`, 768 by 770; PNG SHA-256 `c61ba8b27ae2bc50e50de89ea58b35e8825d96fc5daebc24cc2244f2417584c6`; decoded-pixel SHA-256 `fadbc91f7c98825bf1dac2d8a100e9992f6933e934ec58503ad0dff5e8d9cff9` |
| Raw sidecar | 4,412 bytes; SHA-256 `1589849578c31e5c4952052f874c1d891c5fff7a0f27a56a8c377264c4311d83` |
| Final run record | 6,836 bytes; SHA-256 `23ae924f1a71fd7aaa2def9f1a8a2e99f76d05422af1d96752cd7494405981bc` |
| Shutdown | Clean; no forced stop, complete state, emulator and Xvfb exit status zero, public base disk unchanged |

## Artifact provenance

All local paths below are repository-relative descriptions. Licensed Genera media
was not used for this dossier.

| Artifact | Bytes | SHA-256 | Use |
| --- | ---: | --- | --- |
| Maintained `io1/swar.lisp` | 25,927 | `c37346160f0c9a639a8cec5ea2b77f7b55c74c4fbaaeda9a1e6a6baff3dc06b2` | System 303 implementation and runtime-loaded source |
| Released `lmio1/swar.2` | 24,006 | `476ba7e388a19e73decefb54beacf0e102311f483fef6506510b065128979d98` | System 46 comparison |
| Released `lmio1/load.swar` | 165 | `85085c0460fda2e11fc08ffb497d0bf11430f8d90f0650185181707e90a30c86` | Contemporary entry and stop route |
| Maintained `fonts/ship.qfasl` | 10,136 | `3a659de8e98c1ea337785fae1ddca3c8a9446246e3ea00cdec1db2e48e680b24` | Runtime-loaded sprite font |
| Released `lmfont/ship.qfasl` | 13,059 | `385a8bd82f4d3d0edf35a341fefba0259c30d773230460376a4ae1875a7af553` | System 46 public font witness |
| Recovered `SHIP` JSON | 35,051 | `3010fa088808509fe6594b7abf4ca971120fbfba9cd7c94baa73956738543599` | Public normalized glyph evidence |
| Recovered `SHIP` BDF | 15,009 | `0d092631e4f8936e324e271262c3e4b992c6221a8ab11d23efa4fbb0705e7097` | Public interoperable bitmap font |
| Recovered `SHIP` specimen PNG | 8,407 | `f4538c4e64de8f530e4ea670ec5b02a58df4185371a32ced9bce109ad607562b` | Human-readable sprite inventory |
| Maintained `doc/sys87.msg` | 38,059 | `59decde8a629f81ddad5f468f1d04b6e71d89d3acd30dde6725334a9dd8cc045` | System `W` release-note entry and invocation |
| Released `lmdoc/info.lispm` | 74,127 | `84f158cfbf9c0a758955f9cdfb6ca874f79696ea5d1b793576205678fcfbae67` | 1979 loader instruction |

## Findings and open questions

- **Observed:** the maintained public source and QFASL load and produce a live game
  in the isolated System 303 harness.
- **Source-established:** all controls, defaults, physics, collision rules,
  Listener integration, and System-key behavior above.
- **Interpretation:** the shift from raw Unibus bits and global blinkers to named
  key states and a selectable Listener window is an integration and portability
  change, while the game model remains recognizably the same.
- **Open:** verify sustained thrust and independent two-player steering through a host backend that can deliver both Cadet banks. The [default SDL3 run](#what-the-sdl3-host-keys-actually-did) measured single-decode torpedoes, turn commands, hyperspace departure and a controlled return.
- **Open:** the recovered `SHIP` font has one glyph beyond the 66 character
  positions directly assigned by the inspected game. Its intended use remains
  unknown.
- **Open:** authorship and the exact revision chain between the 1979 information
  record, released System 46 file, and maintained System 303 edits require a
  separate history study. This page does not infer authorship from package or file
  names.

## Sources

- MIT CADR System Software, [released System 46 `swar.2`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/swar.2),
  [`load.swar`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/load.swar),
  and [`SHIP` QFASL](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmfont/ship.qfasl),
  commit `8e978d7d1704096a63edd4386a3b8326a2e584af`.
- Maintained LM-3 System source, [System 303 `io1/swar.lisp`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=io1%2Fswar.lisp),
  Fossil check-in `4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91`.
- [CADR compiled-QFASL font recovery](compiled-qfasl-font-recovery.md) and
  [font-usage audit](font-usage-audit.md), for the tracked `SHIP` recovery and its
  source-established role.
- [CADR computer-use harness](cadr-computer-use-harness.md), for the isolated
  runtime and provenance model used by the live observation.
