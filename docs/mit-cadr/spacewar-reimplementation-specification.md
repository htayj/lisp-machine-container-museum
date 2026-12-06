---
type: Reimplementation Specification
title: Spacewar reimplementation specification
description: Two release-specific contracts for the CADR game, from held keyboard controls and TV blinkers to the ordering of a simulation cycle.
tags: [mit-cadr, lm-3, spacewar, games, tv, reimplementation]
timestamp: 2026-12-06T16:07:00-05:00
---

# Spacewar reimplementation specification

## Reconstruction claim and profiles

Spacewar samples two banks of held controls and advances a shared playfield one cycle at a time. A compatible implementation MUST reproduce the selected release's control decoding, object transitions, cycle order and visible blinker operations. In particular, a ship can fire and leave the screen in the same cycle. Its shot participates in that cycle's collision pass.

| Profile | Entry and display owner | Compatibility level |
| --- | --- | --- |
| **46**, MIT CADR System 46, Git `8e978d7d1704096a63edd4386a3b8326a2e584af` | The loader declares package SPACEWAR, loads game then SHIP font, prints the stop form and starts the process. Global TV roving blinkers draw over the display. | Source-defined game semantics with the original active-low register and debug-mask interface. |
| **303**, maintained LM-3 sys, Fossil `4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91` | Load the game, then call `SPACEWAR:SPACEWAR`. A TV window with a box label and a Lisp Listener owns character blinkers. | Source-defined game and TV integration, with System 303-0 runtime witnesses for initialization, input, numeric ties, object transitions, and automatic restart. |

Normative language uses MUST for a required effect within the chosen profile. Source-level tests below define semantic compatibility. A visual comparison adds the release's SHIP font and display geometry. The profiles reserve general floating-point identity, wall-clock pacing, source API, ABI, band and binary compatibility. The exact half-tie cases below are verified for 303. The 46 numeric witness is source-only. The program's dependencies are the Lisp process scheduler, keyboard, TV blinker operations, font loader and beeper. The 303 flavor inherits TV Listener and window protocols. Neither profile uses CLIM frames, presentations or command tables.

## Evidence and artifact identities

The following public source and compiled font files were independently hashed for this specification. Runtime checks below identify which source paths were exercised in the guest.

| Witness | Portable artifact | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| S46, game | [lmio1/swar.2](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/swar.2) | 24,006 | `476ba7e388a19e73decefb54beacf0e102311f483fef6506510b065128979d98` |
| S46, entry | [lmio1/load.swar](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/load.swar) | 165 | `85085c0460fda2e11fc08ffb497d0bf11430f8d90f0650185181707e90a30c86` |
| F46, sprite font | lmfont/ship.qfasl | 13,059 | `385a8bd82f4d3d0edf35a341fefba0259c30d773230460376a4ae1875a7af553` |
| S303, game | [io1/swar.lisp](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=io1%2Fswar.lisp) | 25,927 | `c37346160f0c9a639a8cec5ea2b77f7b55c74c4fbaaeda9a1e6a6baff3dc06b2` |
| F303, sprite font | fonts/ship.qfasl | 10,136 | `3a659de8e98c1ea337785fae1ddca3c8a9446246e3ea00cdec1db2e48e680b24` |

**Source.** The contracts below follow both files' `INIT`, `DECODE-BITS`, `MOVE-LOOP` and the functions those call. The 303 list sort takes a separate path for lists shorter than 12 entries. [System 303 list sorting](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=sys%2Fsort.lisp&ln=155-189) The TV host witness for 303 selection, prefix Help and key polling is [window/basstr.lisp, KEY-STATE and KBD-SYS-1](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=window%2Fbasstr.lisp).

**Documentation.** The 1979 information record gives the 46 loader form. The System 87 release note records the later manual start route. Neither is a timing oracle. No paper is used to specify game mechanics. [INFO-LISPM, loader notice](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmdoc/info.lispm#L1423) · [System 87, section W](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=doc%2Fsys87.msg)

**Runtime R303.** The verified harness loaded S303 and F303 into Experimental System 303.0 using raw lowercase FILE pathname components. Synchronous `SPACEWAR:INIT` at the top-level Listener and a held left Control passed the start gate. Calling INIT alone creates the objects and returns. The continuous simulation belongs to the subsequent `MOVE-LOOP` in `SPACEWAR-GAME`. The still is evidence for the first of those states. [Recorded inputs and run identity](spacewar-on-the-lisp-machine.md#runtime-verification)

**Runtime R303 transition fixtures.** Session `spacewar-transitions-20261206` exercised the real game routines first as loaded source and then as a QFASL compiled from the same bytes. The numeric and state reports agreed across both passes apart from the function kinds. A separate compiled driver checked suppressed input. The asynchronous restart trial ran the compiled game with temporary fixture and trace hooks. [Guest states and run identity](spacewar-on-the-lisp-machine.md#system-303-numeric-and-state-transition-probes) · [Asynchronous restart trace](spacewar-on-the-lisp-machine.md#automatic-restart-on-system-303)

![Two distinct ship silhouettes occupy opposite parts of the System 303 Spacewar window with the SHIP sun between them after the start gate](../assets/mit-cadr-screenshots/spacewar-game.png)

*Runtime observation, 18 July 2026.* Session `spacewar-d55-20260718`, generation 1, band `System 303-0`. The layout lets a reconstruction check which sprite belongs on each side and how much of the selected window it occupies. The run ended cleanly with both forced-stop and incomplete-state flags false. The catalog records disk, emulator, sidecar, capture and pixel identities. [Capture provenance](../assets/mit-cadr-screenshots/index.md#spacewar-session)

**Image-specific reuse.** This one 768 × 770 crop serves a scholarly comparison of the functional display and its three expressive sprite shapes. Keeping the playfield boundaries makes their placement interpretable. The crop removes the unrelated debugger and contains neither a sprite sheet nor an interaction sequence. It cannot substitute for the game, its media or a font distribution. This use relies on U.S. fair use, with underlying MIT Lisp Machine and LM-3 contributor interests acknowledged. The PNG is excluded from repository-wide licenses. MIT, LM-3 and contributors do not endorse this museum. [Capture-specific rights review](../screenshot-publication-rights-review.md#capture-specific-conclusion)

## State model and initialization

All numbers below are decimal unless prefixed with `#o`. Historical undotted literals use an octal reader base in these profiles. A dot on an integer such as `100.` in the source explicitly selects decimal. The nominal clock is 10 cycles/s and position scale is 1,000 units/dot. Positive x points right, positive y down. Angle zero faces right, positive rotation turns clockwise.

- Keep an ordered active-object list, a separate list each of ships and suns, a free-torpedo stack, a stack of (due cycle, ship) returns, and a nullable end countdown. The symbols FOO and BAR refer to the current ship instances. A ship hidden in hyperspace remains in the ship list. A killed ship stays active.
- Every object carries kind, name, sprite base, a reference to a mutable radius variable, position, velocity, scalar acceleration, angle, angular velocity, cached cosine and sine, collision callback, immovability and a blinker. A ship also has fuel, ammunition, last-shot and last-return cycles and a live/dead/hyperspace flag. A torpedo uses its last-shot field as an expiry deadline.
- Starting presets and enables the persistent Spacewar process. Its top level repeats initialization then the move loop. Each initialization hides old active blinkers, recovers active torpedoes into the free list if absent and clears active, ship, sun, return and end state. 303 additionally eliminates duplicates from the free list.
- **46** uses inclusive x limits 0 through `#o1377` dots and y limits 0 through `#o1530` dots. Place the optional sun at (300,300) dots, FOO at (100,100) and BAR at (500,500).
- **303** loads the font if unbound or false. On first window creation set square inside size to the smaller default screen dimension minus `#o20` (16) dots. Set both minima to 5 dots and both maxima to size minus 6 dots. Reuse the bound window and select it before old-object cleanup. Clear it, print the introduction, wait for the start gate, then clear it again. Let W be maximum minus minimum in internal units and q = floor(W/6). Place the sun, FOO and BAR on the diagonal at floor(W/2), q and W−q respectively, using these values directly as coordinates.
- Instantiate sun if enabled, then FOO, then BAR, pushing each onto the active list. The ships start visible with zero velocity, acceleration and turn, 40 shots and 500 thrust cycles apiece, and both cooldown timestamps at `-#o1000` (−512). FOO faces 0, BAR faces 3.14159 radians. Sun, fuel and ammunition settings take effect at initialization.
- Both releases use SHIP character 0 for torpedoes, 1 for the sun, and 32 consecutive orientations from decimal 64 for FOO and 96 for BAR. Add the nearest-integer orientation index modulo 32, using a full turn of 2 × 3.14159. A blinker origin is ten dots above and left of the converted logical center. The 46 converter adds 500 units and integer-divides by 1,000. The 303 converter uses ROUND. The 46 position update preserves blink phase and remaining time under interrupt exclusion, bypassing work at an unchanged position.

## Effective input-binding inventory

The rows describe held states, independently addressable on each side. Each cell gives the 303 TV name and the 46 **decoded octal mask** respectively. The 46 contract terminates at this register boundary.

| Operation in play | FOO | BAR | Effect in one sample |
| --- | --- | --- | --- |
| Thrust | Left Top / 2 | Right Top / 200 | With nonzero fuel, decrement by one and set engine acceleration. Otherwise set acceleration to zero. |
| Clockwise | Left Super / 40 | Right Super / 4000 | Set positive turn rate. Takes priority over counterclockwise. |
| Counterclockwise | Left Hyper / 20 | Right Meta / 2000 | Set negative turn rate if clockwise is up. With both up, set turn rate to zero. |
| Fire | Left Control / 4 | Right Control / 400 | Attempt one shot, subject to reload and positive supply. |
| Hyperspace | Left Shift / 10 | Right Shift / 1000 | Attempt one departure after checking fire. |

46 snapshots `#o177777 XOR register[#o764126]` once per decode. `RB` reads the raw register. `DB(mask)` substitutes the supplied already-decoded word, including zero, until `DB(NIL)` restores hardware sampling. 303 calls `TV:KEY-STATE` for each tested key in order. Thus simultaneous stable holds have the table result, while a transition between two TV queries can affect only the later query. Both profiles visit FOO before BAR, and skip a ship with any non-null death flag. Held controls repeat by polling. Each sample evaluates thrust, the ordered turn choice, fire, then hyperspace. No release event queue or numeric argument intervenes.

| Context | Dispatch path and fallthrough |
| --- | --- |
| 303 global TV System prefix | Case-fold the following character. W selects an eligible previously selected Spacewar window. With none available it beeps, including the sole already-current window case. Control-W requests creation and beeps because this registration supplies NIL as the create action. Other modifier bits do not choose another game action. System Help or ? lists the registered “Spacewar!” entry under normal TV registry rules. System Rubout cancels. Other leaves belong to TV. Source loading installs the entry, and repeated or shadowing registrations follow TV registry precedence. |
| 303 initialization | Either side of Control, Meta, Super or Hyper admits play. Top and Shift alone leave the wait pending. This is a level test, with no required release before the first play cycle. An already-held start key can therefore also act in play. |
| 46 initialization | The loader starts the process directly. The game has no start-key gate or System-key registration. |
| During play | Only the ten table states affect game input. Other key states, repeated character events, numeric prefixes, pointer buttons/chords and Help have no game leaf. Both ships can act in one cycle. |
| 303 Listener and other TV contexts | Ordinary character editing, evaluation, pointer selection and inherited Help belong to the substrate. Spacewar installs no pane overrides, pointer translators, command menus, accelerators or further prefixes. Its own control explanation appears at initialization. A hidden window waits for exposure before decoding. |

## Cycle and object transitions

1. Start cycle count at zero. If a countdown exists, decrement it and return from the loop immediately on reaching zero or less. Otherwise allow scheduling and wait until machine time is strictly later than the stored deadline (initially the time at entry). In 303 also wait for exposure. Set the next deadline from the **current** time plus the integer quotient of 60 by CPS. A delayed frame advances one cycle.
2. Decode input. Firing requires current cycle **greater than** last shot plus 6 and positive ammunition. Place a torpedo along the current heading, at ship position plus the rounded component of (ship radius + torpedo radius + 2 internal units). Add the rounded forward component of 10,000 units/cycle to the ship's velocity. Debit the shot and stamp the ship before taking a recycled torpedo or allocating one. Set position, velocity and expiry (now + 60), position and show its blinker and push it onto the active list.
3. Departure requires now **greater than** last return plus 50. Push a return for now + 30, hide the blinker, mark hyperspace and remove the ship from active objects. Then process scheduled entries with due cycle **less than** now. Draw the facing angle and velocity angle, stamp last return, then draw x and y. Truncate coordinates and velocity components (speed 15,000), update position and facing, clear the flag, push onto the active list and show it. A fifth draw below 0.12 invokes ordinary ship death. Remove the schedule entry afterward. Since decode already ran, surviving ships next accept input on the following cycle. Stored acceleration and turn can still act on the return cycle.
4. Expire each torpedo whose deadline is strictly less than now. Removal hides its blinker, deletes the object by identity from the active list and pushes it onto the free stack. If there is no countdown, every ship has zero of both supplies and no active torpedo remains, beep and set a 30-cycle countdown.
5. Sort active objects by x, using strict less-than in 46 and less-than-or-equal in 303. For each object A visit later list entries B. Stop its inner scan when min(B.x−A.x, A.x−minimum x) exceeds max(radius A + ship radius, torpedo collision minimum). For each remaining pair truncate the Euclidean distance computed from the direct coordinate differences. A collision requires distance **less than** max(sum of the two live radii, collision minimum). The left-edge scan exception keeps distant pairs eligible for comparison. Thus two objects just inside opposite edges can miss even when wall wrapping would bring them together on the next move.
6. Dispatch each colliding pair immediately, first A then B. For each operand, if its partner is a sun, use the sun-contact policy, otherwise use its own callback. A sun's ordinary callback does nothing. Policy T invokes the operand's own callback, :CORNER zeroes velocity and sets both coordinates to their minima, and other values do nothing. An ordinary torpedo hit uses the removal path above. A first ordinary ship hit zeroes acceleration and turn, sets blink mode, sounds its death signal, sets dead and assigns the full death countdown even if another death started one. Translational velocity survives. Subsequent ordinary hits on the same dead ship do nothing. In 303 the active list is updated immediately, while the scan retains its current outer and inner list cursors. A deleted operand can therefore receive another callback. Each torpedo callback pushes its operand again, even when deletion finds no matching active object. Preserve that multiplicity until initialization deduplicates the free list.
7. Move by the velocity at phase entry. In bounce mode reflect across each exceeded inclusive limit and negate that axis velocity, repeating until inside. In wrap mode subtract one inclusive span (max−min+1 internal unit) on upper overflow or add one span on lower overflow, once per axis. Multi-span overshoot can remain outside. Store the new position but send the **old position** to the blinker. 303 skips immovable objects here. 46 visits them too.
8. Accelerate along the heading sampled before rotation. Add rounded component increments to velocity. Then rotate objects with nonzero turn rate, updating projections and glyph. Correct angle by one full turn at upper overflow (46 uses >, 303 uses ≥) or lower underflow. Finally for each sun and movable active object, take vector d from the **new** object position to the sun. Add the rounded components of `100 × MASS-OF-SUN × d / |d|³` to velocity. Position reflects these velocity changes on the next cycle. Source rounding uses FIXR in 46 and ROUND in 303 for projected increments.

### Verified System 303 cases

The 303 half-tie rule for the exercised `ROUND` calls is nearest integer,
with an exact half choosing the even result. Apply it to pixel coordinates
divided by 1,000 before the ten-dot offset, the sprite orientation index before
reduction modulo 32, and the projected increments for thrust, torpedo position
and velocity, and gravity. Hyperspace return uses truncation for its position
and velocity conversions. Near-half values depend on the intermediate precision.

For the 303 list path with fewer than 12 objects, the source's short sort
makes at most n−1 passes from left to right over adjacent entries. It swaps
when the right x is less than or equal to the left x and stops after a pass
with no swaps. The three-way witness starts with A, B, C in
that order and all three pairs within contact distance. At equal x it dispatches
C/A, C/B, A/B and leaves the free stack B, A, B, C, A, C, top first. With
A.x > C.x > B.x it dispatches B/C, B/A, C/A and leaves A, C, A, B, C, B.
Both leave the active list empty. Use the selected guest sort path for larger
lists. [Exact fixture and guest report](spacewar-on-the-lisp-machine.md#system-303-numeric-and-state-transition-probes)

### Release defaults and extension points

| Quantity, internal units unless stated | 46 | 303 |
| --- | ---: | ---: |
| Forward acceleration per thrust cycle | 200 | 4,000 |
| Turn rate, rad/cycle | 0.30 | 0.50 |
| MASS-OF-SUN | 10,000,000,000 | 200,000,000,000 |
| Torpedo, ship, sun radii | 3,000 / 9,000 / 8,000 | same |
| Minimum pair collision distance | 10,000 | same |
| Sun present / sun collision / wall bounce | T / :CORNER / NIL | same |
| FOO / BAR death beeper argument and duration | #o1000 / #o2000, duration #o100000 | same |

The named variables and their application sites form the tuning interface. The [dossier parameter inventory](spacewar-on-the-lisp-machine.md#complete-tunable-game-parameters) supplies their spellings. The literal bases, values and strict comparisons here govern implementation. For example, the source's six-cycle reload parameter yields a seven-cycle interval between shots. Changing radius variables affects existing objects through indirection. Negative sun mass reverses gravity. Loading DEFVAR defaults preserves already-bound values. Changing CPS or UPD later does not re-evaluate stored parameter initializers. There is no score or saved-match format.

## Failure, suspension and recovery

`STOP-SPACEWAR` hides current active blinkers when the list is bound, then revokes all current process run reasons. In 303, `FREEZE` only revokes run reasons and `RESUME` enables the existing process without presetting it or showing hidden sprites. A new start presets the process and enters initialization again. No score, undo log or automatic rollback is provided. A missing font or failed blinker allocation uses the underlying loader/TV error path. In particular, a failed shot allocation can leave the supply and last-shot time changed. The gravity calculation has no guard for coincident centers when the contact policy leaves them in place. The runtime condition and available restarts depend on the arithmetic substrate.

The 303 range generator scales the low 18 random bits by 1/262144 and interpolates between its endpoints. The 46 function uses parallel PROG initializers: the initializer for the fraction reads the **outer** R while another initializer calls RANDOM for the new local R. An unbound outer R can signal before return placements begin. Preserve this distinction in the historical profile. The expected condition follows the interpreter's binding order and has no runtime witness here. [System 46 PROG implementation](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm/qfctns.438#L311-L350)

## Conformance tests and comparison procedure

Use a private instance with the selected source and font hashes. For deterministic cycle tests disable the sun except when testing gravity or contact, supply stable held states, and record cycle, ordered callbacks, object identity, positions, velocity, resources, deadlines and blinker updates. Compare game state in internal units before comparing pixels. Start each independent fixture from initialized objects. The static mask check covers the 46 encoding. [303 host-key trials](spacewar-on-the-lisp-machine.md#what-the-sdl3-host-keys-actually-did) · [303 transition fixtures](spacewar-on-the-lisp-machine.md#system-303-numeric-and-state-transition-probes)

| Test | Fixture and required result |
| --- | --- |
| Entry and geometry | 46 loader starts directly. 303 INIT on a 768-dot smaller screen requests inside size 752 and bounds 5,000 to 746,000. W is 741,000. The starting FOO, sun and BAR diagonal coordinates are 123,500, 370,500 and 617,500. Compare the three roles and orientations to R303 after synchronous INIT. For sustained play enter through SPACEWAR and trace at least two cycle boundaries. |
| All bindings | Enumerate the 32 five-bit combinations per live ship, crossing both banks for 1,024 stable states. Reset resources, timestamps and headings each trial. Compare actual dispatch to the ten table cells and their ordering, including both turns, simultaneous fire/departure and both players. Repeat all 32 holds for each ship with each non-live flag and the other bank neutral. This passed in 128 guest cases. In 46 test the same vector via inverted raw word and DB, including zero, NIL and each unused register bit. In 303 enumerate every subset of both sides of the four start modifiers, then Top/Shift alone. Test W in both cases with and without Control, with a previously selected window and with none, plus Help, ?, Rubout, unused keys and pointer events. Record matches to TV versus game behavior. Static extraction of both key rows and translation of all 1,024 46 bit vectors passed on 6 December 2026. In the guest, 1,024 stable pairs passed with independent TV shift words, both ships live, full resources and expired cooldowns. The December 303 host trial exercised both Control, Shift, Super and Alt keys separately, three chords and neutral samples. See the [host and guest results](spacewar-on-the-lisp-machine.md#what-the-sdl3-host-keys-actually-did). |
| Move, rotate and redraw | Start FOO facing right at rest away from boundaries. Hold thrust and both turns on cycle 0. Fuel becomes 499, position and cursor stay at the start, x velocity becomes 200 or 4,000 by profile, angular increment is positive. Release all on cycle 1. Logical x advances by that velocity, while the blinker still receives the cycle-0 position. Check 303 half-ties at pixel input (10,500, 11,500) for cursor (0, 2) and angles 1/64 and 3/64 of the full turn for glyphs 64 and 66. Exercise signed thrust, torpedo and gravity ties using the linked fixture. |
| Fire, expiry and reuse | In open space shoot on cycle 0. Expect 39 rounds, initial offset 12,002 along +x and speed 10,000 relative to FOO. Holding Control fails on 6 and succeeds on 7. In an isolated expiry fixture the first torpedo survives 60 and is freed at 61. Release Control, fire after expiry and verify reuse of the most recently freed object and refreshed expiry. Zero supply suppresses allocation. |
| Hyperspace | Fire and depart on cycle 0. The shot remains active, ship remains in SHIPS but absent from OBJECTS. At 30 still hidden, at 31 returned. In 303 supply independent draws with fifth fraction below, then equal to or above, the represented probability threshold to distinguish death from survival. On survival, attempted departure on 81 fails and on 82 succeeds. The 303 fixture also checks that both pre-existing death states suppress all held input, a dead ship still moves, and a returning ship uses stored thrust and turn until the next decode. In 46 compare interpreted range sampling with outer R unbound and with outer R bound to zero. |
| Collision and boundary | Place torpedoes at distance 9,999 then 10,000. Both vanish only in the former trial. Place a pair just inside opposite edges and confirm the direct-distance test misses. Cross the upper limit by one unit and expect the minimum in wrap mode or maximum minus one and reversed velocity in bounce mode. Check the four exact wall cases and both ordered three-way collisions in the linked 303 fixture, including repeated callbacks and free-stack order. |
| Sun and end | Test a moving ship just inside sun contact under :CORNER, T and NIL before the move phase. Compare the corner reset, blinking death with retained velocity and no contact effect respectively. With a stationary object 10,000 units right of the sun, contact disabled, expect gravity to add −10,000 (46) or −200,000 (303) to x velocity after movement. After exhaustion with one torpedo remaining, no countdown begins until its removal. A countdown set on cycle k exits before input on k+30 unless reassigned by another death. |
| Automatic restart | In 303 start asynchronously and pass the gate. Set both ships' supplies to zero and give the only active torpedo deadline 4. Expect the countdown unset through 4, 30 at 5, and 1 at 34. On 35 the old loop must return before decoding. The persistent process runs `INIT` again and waits at the start gate. Confirm the same window, cleared countdown and scheduled returns, hidden old blinkers, and one free entry per recycled torpedo. Pass the gate again and verify fresh ship identities, default resources and a new cycle 0. [Cycle trace and fixture](spacewar-on-the-lisp-machine.md#automatic-restart-on-system-303) |
| Process controls | In 303 hide a running window, wait past its deadline and expose it. Input and movement resume one cycle at a time. Freeze leaves visible objects in place, resume preserves their counters, and stop hides them. Explicitly start a new match and verify fresh ships, clean return queue and available recycled torpedoes. In 46 test stop and fresh start using global blinkers. |

## Open questions and runtime closure

- **TODO-RUNTIME-INPUT.** The stable live-ship dispatch matrix passed on 303. All 128 single-bank holds passed for dead and hyperspace flags on both ship sides. The full start gate, System-W create denial and substrate fallthrough remain open. On 46 run the live fixture through DB and compare raw reads on a matching register implementation. Physical key labels for the 46 masks remain unverified. The stock SDL3 host map and its observed side aliasing are recorded in the [Spacewar dossier](spacewar-on-the-lisp-machine.md#what-the-sdl3-host-keys-actually-did).
- **TODO-RUNTIME-46-NUMERIC.** On a matching 46 guest, compare exact rounding ties, equal-x and three-way collision order, large wrap overshoot, and the outer-R fixture in interpreted and compiled execution. In 303, collision ordering at the switch to the long-list sort remains source-only.
- **TODO-RUNTIME-LIFECYCLE.** The 303 asynchronous exhaustion fixture passed through automatic restart and game stop. Further fixtures cover explicit reentry while running, exposure waits and freeze/resume continuity. A matching 46 game run and playfield capture remain open.

For comparison with R303, follow the [recorded harness route](spacewar-on-the-lisp-machine.md#reproduced-route), keep raw capture and logs in the private session, and join the executed emulator identity from the run record. The reviewed crop has PNG SHA-256 `c61ba8b27ae2bc50e50de89ea58b35e8825d96fc5daebc24cc2244f2417584c6` and decoded 8-bit RGB SHA-256 `fadbc91f7c98825bf1dac2d8a100e9992f6933e934ec58503ad0dff5e8d9cff9`. Both digests were reproduced for this article. Compare the ending flags and base disk identity to the [catalog record](../assets/mit-cadr-screenshots/index.md#spacewar-session). No licensed Genera material enters these profiles.

Last verified: 2026-12-06 (static artifacts and cataloged runtime evidence).
