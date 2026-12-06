---
type: Historical Article
title: LEXIPHAGE, the Lisp Machine word eater
description: The purpose, animation mechanics, font use, attribution, and three preserved source forms of the LEXIPHAGE display demo.
tags: [mit-cadr, lm-3, graphics, demos, fonts, preservation]
timestamp: 2026-12-06T16:07:06-05:00
---

# LEXIPHAGE, the Lisp Machine word eater

## Conclusion

`LEXIPHAGE` is a display demo that renders a word and makes a moving mouth consume it
from left to right. The LM-3 System 303 demo registry describes its purpose directly
as “the word eater” and says that it is based on a hack by John Doty. That supports
the purpose and underlying-hack attribution; it does **not** establish that Doty wrote
every preserved implementation.

In System 46 it lives in `LMIO; HACKS`, which the contemporary Lisp Machine Manual
describes as a collection of useful functions whose organization had not yet been
settled. The later System 303 menu supplies a clearer demo context than the earlier
source does.

LEXIPHAGE is not a lexical analyzer, text editor, or data-destruction utility. The
CADR versions change screen pixels only. Both accept optional display text, defaulting
to `LEXIPHAGE`; System 46 returns `LEXIPHAGE!`, while the System 303 rewrite returns
`Lexiphage!`.

In a System 303-0 run, the jaws crossed the E of `MUSEUM` after erasing the first
three letters. The last letter disappeared before the temporary window closed, and
the Listener regained selection and accepted another command.

## Preserved implementations

Three related source forms survive in the public material:

| Source | Display input | Mouth mechanism | Evidence boundary |
| --- | --- | --- | --- |
| `MOON; LEXIPH 12` | A separately stored `LEXIMG PHAGE` bitmap | Two trigonometric line-segment jaws drawn and erased by PDP-10 TV routines | A separate PDP-10/TV Lisp implementation. The source does not state its chronological relationship to the CADR versions. |
| System 46 `LMIO1; HACKS 189` | Optional text rendered in `43VXMS` | Rebinds the line rasterizer's point callback so a per-scanline frontier erases the text behind two jaw edges | The compact historical CADR implementation. |
| LM-3 System 303 `DEMO; OHACKS 39` | Optional centered text rendered in `43VXMS` | Draws and erases filled jaw and tooth triangles in a dedicated window | A later window-system rewrite and the source of the explicit word-eater and John Doty description. |

The common behavior strongly indicates a family relationship, but no inspected
comment supplies a complete porting history. It would be unsafe to call any one file
“the original” solely from its directory, syntax, or apparent age.

## Purpose and attribution

System 303 registers the function in `HACKS:DEMO` with
[`DEFDEMO "Lexiphage"`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&ln=352-354&name=demo%2Fohacks.lisp.39).
The short description explicitly supplies both “word eater” and “based on a hack by
John Doty.” A preserved 1980 System 46 implementation does not include that prose, so
the later registry is valuable corroborating context from the LM-3 Fossil tree.

The preserved program sources do not explain the construction of the name. A later
retrospective does, but belongs to a different evidence class.

### Retrospective origin account

A [Lexiphage history page](https://www.kaleberg.com/lexiphage/index.html), revised in
2001 after correspondence with John Doty, reproduces his recollection that he wrote
an original version possibly in late 1972 on an HP desktop calculator at the National
Scientific Balloon Facility. In that account, other one-line-display animations
inspired a word to enter, be chomped, and end with a burp effect. The page parses the
name as roots meaning “word” and “eater” and says the program was later reimplemented
on the MIT-AI PDP-10 for the Knight display.

This is useful retrospective evidence and is consistent with System 303's direct
“based on a hack by John Doty” statement. It is nevertheless a recollection relayed
by a third-party page almost three decades later. It neither dates nor assigns
authorship to the preserved source files. The page also describes an ITS version that
accepted an arbitrary word and used an old-English font, whereas the preserved
`moon/lexiph.12` loads a fixed bitmap. They must not be assumed to be the same
revision. No inspected evidence supports associating the mouth with a particular
commercial character.

## How the System 46 CADR version works

The complete compact implementation is only 44 lines in
[`hacks.189`, lines 470-513](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/hacks.189#L470-L513).
After the `HACKS` file is loaded, its public shape is:

```lisp
(LEXIPHAGE &optional (TEXT "LEXIPHAGE"))
```

It is noninteractive: there are no keyboard reads or controls in this function.

### Text and state

The function first requires `FONTS:43VXMS`; if the font is unbound, it reports an
error asking for `LMFONT; 43VXMS QFASL`. It then:

1. creates or reuses a text-output structure using only `43VXMS`;
2. clears it and writes the requested text at raster position octal `(140, 60)`, or
   decimal `(96, 48)`;
3. records the cursor's resulting right edge, so traversal follows rendered width
   rather than character count; and
4. clears a 94-entry, 16-bit array that stores one horizontal frontier per scanline.

The public AST describes `43VXMS` as a 43-pixel-high proportional raster font. Text
beginning at y=48 therefore fits within the jaw's approximately y=44 through y=92
span. That fit is derived from the metrics and geometry; no comment explicitly says
it was the design rationale. See the museum's
[`43VXMS` specimen sheet](../assets/mit-cadr-fonts/sheets/43vxms.png) and the broader
[font usage audit](font-usage-audit.md).

### A line rasterizer turned into an erasing frontier

The key technique is a dynamic binding of `DRAW-PLOT`'s function cell to
`LEXIPHAGE-1`. The normal `DRAW-LINE` routine still chooses the raster points for two
jaw edges, but each point now passes through the replacement callback.

For every scanline, `LEXIPHAGE-1` remembers the previous jaw x-coordinate. When the
new point moves right, it clears all pixels between the old and new frontiers; when it
moves left, it removes the old frontier point. It then records and illuminates the new
point. The result is a moving outline with a horizontally cleared region behind it:
the pre-rendered word disappears as the jaws pass.

This is a small but instructive example of Lisp Machine dynamism. The program reuses
the generic line algorithm while temporarily replacing the low-level operation that
a plotted point means.

### Jaw motion

The source file declares base 8, so its undecorated geometry constants are octal. For
each x position, it draws two lines from a common point at y=68 decimal to endpoints
at `(x + d, 36 + d)` and `(x + d, 100 - d)`. The endpoints are symmetric around the
centerline. `d` advances from 8 through 25 decimal, closing the mouth, then resets to
8. An empty 512-iteration loop paces each step; it establishes no portable frame rate.

After the traversal reaches the rendered right edge, the function returns
`"LEXIPHAGE!"` without waiting for input.

## How the LM-3 System 303 rewrite works

System 303's
[`demo/ohacks.lisp.39`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&ln=258-354&name=demo%2Fohacks.lisp.39)
keeps the same premise but replaces the callback trick with window drawing methods:

1. Load `43VXMS` if necessary and create a 300-pixel-tall saved-bits window.
2. Measure the optional string, center it horizontally and vertically, and render it.
3. Pause in a fixed busy loop so the user can read the word.
4. Move an apex from 64 pixels left of the word until the mouth's leading edge has
   passed about 23 pixels beyond its right edge.
5. Cycle a vertical opening value from 24 down to zero, drawing upper and lower filled
   triangular jaws plus smaller tooth triangles.
6. After another fixed delay, erase the jaw shapes and filled regions swept behind
   them. Repeating this one pixel farther right consumes the text.

The file's base is 8, but the named `MOUTH-X`, `MOUTH-Y`, and `TOOTH-Y` constants use
trailing decimal points and therefore specify decimal widths of 40, 4, and 10 pixels.
The bare `100`, `30`, and `HALF-STRING-HEIGHT` value `30` are octal, accounting for
the 64- and 24-pixel values above. The target string remains font-rendered raster
text; the jaws and teeth are graphics primitives, not characters from a mouth font.
As in System 46, there is no keyboard control inside `LEXIPHAGE` itself.

The `HACKS` system definition loads `OHACKS`, and `DEFDEMO` adds the resulting form to
the interactive `HACKS:DEMO` menu. Direct calls to `HACKS:LEXIPHAGE` also appear in
preserved diagnostic material, but the demo menu is the source-backed presentation
context.

System 303 uses the TV window system directly. The function instantiates
`TV:WINDOW`, selects it with `TV:WINDOW-CALL`, and sends `:DRAW-TRIANGLE` to the
sheet. Its HACKS registration and direct call have no CLIM application frame or
protocol dependency. [OHACKS 39](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=demo%2Fohacks.lisp.39&ln=258-354)

### System 303 runtime verification

On 2026-12-06, generation 5 of the private Xvfb session `hacks-motion` cold-booted
System 303-0. In Lisp Listener 1, complete the date dialogue and confirm with Y.
Use the local `LISPM` bridge identity and a synthetic placeholder to load the Lisp
setup file from lowercase raw directory `motion`. The setup disables More and
loads these objects in order. The two demonstration objects were built with the
guest compiler from the pinned sources during earlier generations. The unsuffixed
sources matched `hakdef.lisp.17` and `ohacks.lisp.39` byte for byte.
[Bridge procedure](cadr-computer-use-harness.md#loading-public-source-through-the-isolated-file-bridge) · [Earlier HACKS builds](cadr-hacks-display-sound-and-novelty-suite.md#graphical-demos-on-system-303-0)

| Bridge directory and file | Bytes | SHA-256 |
| --- | ---: | --- |
| `motion/hakdef.qfasl` | 11,748 | `c8723e8bd171ff6f6c179f3a30a4986146b20c9d610e2a5c99debaab17e30071` |
| `tree/fonts/43vxms.qfasl` (matches release file `43vxms.qfasl.10`) | 18,012 | `752b981e761ebe1a8a055ca367f00ab611183018823ca342bd668bd662b63438` |
| `motion/ohacks.qfasl` | 9,432 | `6f641cace316dc23f5307175940b3f122bc87cc1d4d870e243aede36a4e5b8cc` |

The load transcript lists package HACKS for both demo objects and package FONTS
for the font. The Listener returned `(T T)` for the function and font binding
checks. After clearing the Listener, type the form below and send Return through
the harness as a separate key action.

```lisp
(let* ((before tv:selected-window)
       (result (hacks::lexiphage "MUSEUM")))
  (list result (eq before tv:selected-window)))
```

The first call returned `("Lexiphage!" T)`. A separate instrumented call used
`TRACE` on `(:METHOD TV:GRAPHICS-MIXIN :DRAW-TRIANGLE)`. Its entry hook copied
each argument list into memory without printing and measured the selected sheet
and string on the first entry. After unwinding the trace, it wrote the records
in call order through the bridge. The 143,652-byte `lextrace.txt` has SHA-256
`c431803678c2d56387656690374b7a0f4f88397bcdfe18de5498ed63b73134bc`.
The interior measured 764 × 296, and `MUSEUM` measured 286 pixels. All 3,340
triangle argument lists matched the predicted order, coordinates and raster
operations. Negative fractional tooth offsets rounded down before the upper
jaw reflected them. [Trace expectations and remaining pixel checks](../lexiphage-reimplementation-specification.md#system-303-runtime-observation)

After `(trace)` returned NIL, repeat the direct call with the tracing removed.
The harness delivered Return at 15:25:14 −05:00. The temporary sheet disappeared
and the Listener again printed `("Lexiphage!" T)`, confirming restoration of the
same selected window. Then type `(+ 20 17)` and send a second Return at 15:25:19.
Lisp Listener 1 printed decimal `37`, confirming guest delivery after return.
The private action and outcome logs pair 17 successful harness actions.

**Private display evidence.** FFmpeg 9.0.2 captured the native 768 × 963
`LOCAL-CADR [running]` X11 client (XID 2097204, origin 0,0) as lossless FFV1.
The 3,952,001-byte recording `museum-full.mkv` decodes to 361 frames at a
host sampling rate of 60 fps. SHA-256 is
`23576149983840b040c80858535652c05b3fa2189537e08f955236668bc56989`.
Each extracted PNG decoded to the same eight-bit RGB bytes as its selected
video frame. The two Listener stills were captured independently by the
harness and checked against their sidecars.

| Private capture | Observed state | PNG SHA-256 | RGB SHA-256 |
| --- | --- | --- | --- |
| Frame 0, `frame-0.png` | Complete centered `MUSEUM`. The visible ink spans x=241…521 and y=128…166 in client coordinates. | `27c44a9995deb72406587f144485a73da09c94df9b2c941c1ae3e13d5eda80a6` | `72692e79c76d1c482bc3fe2d7781bf12e6c38cdbdf8e9ffd53bbfdbfffc93ea9` |
| Frame 78, `frame-1.png` | `MUS` erased, jaws crossing E, U and M still visible. | `e5a92f9d5e1662d2fa209ee4e02f8ad77ff6e9c146ecf466aa02e63055d3a936` | `a320028f0942fed3f9b1f85f63b9340ef7c1e98387a9a808323b6ef8dc4ff4aa` |
| Frame 138, `frame-2.png` | Jaws at the right edge of the original word area, with all letters erased. | `545e8f24f92efb2720b3556a1ccf9f3abb7349d0db8b0cb4691e9a76a3b7cf4b` | `c56c0f7419ac6347937aafd7208e586169852a9270fc6ffd4e9a7ff29db3b99c` |
| Frame 180, `frame-3.png` | Temporary sheet gone, with the result in Lisp Listener 1. | `8087e7ec76d8df38a74d9d156c7e6236ff260ec62181fbb541a1c213d3766aec` | `6434890cb4b5fcfb38cbaf513d0d782a3cbf4b3f07a0d526cf01a73617259f17` |
| `0221-lexiphage-museum-full-return.png` | Harness still of the returned string and true selection check. | `31eb5155a7d88e0fe7511a409f36227afedaaddeb8d21613af0256e6bf531522` | `41bcc72008273bd6db7a4b18c74fa055d43bc0b760c60c8ada15c46f03684093` |
| `0222-lexiphage-key-verified.png` | Harness still showing the follow-up command and `37`. | `6aa9eb8d8ebc248e982e72892ab1e5e41e5c4a97d7aa758979f587031046feca` | `93f9b8fa18e7d89554adc0a6dfe3fb5665a716df9409290fd1f9ab04cc28efb1` |

![The outlined jaw overlaps E, with empty space to its left and UM still visible](../assets/mit-cadr-screenshots/system-303-lexiphage-crossing.png)

*Runtime observation.* In System 303 frame 78 the jaw has erased the first three letters of the researcher-supplied word. Its outline intersects the E while the U and M retain ink. The blank area in the crop preserves the position of the erased letters. A separate Genera run captured the corresponding crossing on its own display. [System 303 capture and rights record](../assets/mit-cadr-screenshots/index.md#system-303-lexiphage) · [Genera observation](../lexiphage-reimplementation-specification.md#genera-85-runtime-observation-and-image-specific-reuse)

**Run identity and shutdown.** The 269,562,880-byte public distribution disk
SHA-256 was `4e2ddb91e0f71b70fcc80aff1a8484594251f4765d7f94a5b429b64cca136a00`
at start and on an independent rehash after stop. The private disk SHA-256 was
`bb16e46ad81decfe1efe691d36b6aa4ce3fd4ffb82474365de3520989d397cb5`
at both points. Current public and private copy-time Fossil fields were null
for the archive exports. The System, site and Chaos archive pins, private tree
hashes at copy and start, private machine-file hashes and Nix tool versions
match the D23 fixture. All three tree-change flags were false. The harness used
Python 3.14.8, Xvfb 21.1.24, xdotool 4.20260303.1 and ImageMagick 7.1.2-35.
The manifest SHA-256 is
`3adae999bbe420182f22adc2499fcc82449a46eaf580a362de9c0e718fa6b37d`.
The start-time and execution-time usim SHA-256 both equal
`c1fbc3d7fe0122a9cd76988897f01703030354701db67be360aebd23ad9b946f`.
The sidecars record the start-time value, and `run.json` records both.
usim and Xvfb exited with status 0 and all three recorded process IDs were gone.
The final record has `forced_stop=false` and `state_may_be_incomplete=false`.
Its SHA-256 is `2963d7c49c51071055440b35f9bb9ca1e1bf99d410b8f4a5306db251bb71b8e4`.
The private `verification.json` records the independently checked hashes of the
capture set, input logs and final native framebuffer. Its SHA-256 is
`480cd7c807899da98462797370d310ca6e693e74521c4050b64c8c4d417a9e1f`.
[D23 archive pins and private fixture hashes](../compiled-objects-qfasl-relocation-and-unfasl.md#a-complete-ship-inspection-through-the-local-file-bridge)

## The separate PDP-10 TV Lisp form

[`moon/lexiph.12`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/moon/lexiph.12#L1-L88)
uses a different graphics environment. `DISPLAY-LEXIPHAGE` clears a raw TV array and
attempts to fill it from `DSK:MOON;LEXIMG PHAGE`. After a two-second pause, `GOBBLE`
moves paired line-segment jaws toward the right while sine and cosine tables close the
mouth. Low-level PDP-10 assembly routines control real-time execution and line
drawing.

The same jaw engine also serves `CHOMP-BAG`, which loads a separate `BAG LUNCH`
bitmap, and a `HAKMEM` entry point that directs the effect to a specified TTY. These
names demonstrate reuse of the animation mechanism; they do not establish why the
main function was named LEXIPHAGE.

The public snapshot contains the Lisp source, a compiled `lexi.phage` artifact, and
the referenced image under the host-normalized name `moon/leximg.phage`. It does not
contain the separate `BAG LUNCH` bitmap used by `CHOMP-BAG`. Reproducing and capturing
the exact PDP-10 display remains a runtime `TODO`, but the main LEXIPHAGE image input
is not missing.

## Preservation record

The System 46 and PDP-10 observations use the public
[`mietek/mit-cadr-system-software`](https://github.com/mietek/mit-cadr-system-software/tree/8e978d7d1704096a63edd4386a3b8326a2e584af/src)
snapshot at Git commit `8e978d7d1704096a63edd4386a3b8326a2e584af`:

| File | Size | SHA-256 |
| --- | ---: | --- |
| `src/lmio1/hacks.189` | 29,390 bytes | `041b2d551f22a136adbc162c8b4d17c64825bef28356b02cdd4a417d2518a871` |
| `src/moon/lexiph.12` | 10,705 bytes | `ef898c430dfddb6a41481e6578de383e88a02c6a1ee473b23ea19e6df6f16e95` |
| `src/moon/lexi.phage` | 5,428 bytes | `05a70c9aa284a0c8b2bbdf6575009abfd5a08361623e2b8de7db29811805ea30` |
| `src/moon/leximg.phage` | 10,120 bytes | `078f2d1cf897423d34319c2ae9d7d3b320928154b071edeee3d0a056f4d57a76` |

The LM-3 observations use the public `sys` Fossil repository's
[`system-303` check-in](https://tumbleweed.nu/r/sys/info/4df393c68d7f083ce42d5c377039d26043cc18a9),
`4df393c68d7f083ce42d5c377039d26043cc18a9`:

| File | Size | SHA-256 |
| --- | ---: | --- |
| `demo/ohacks.lisp.39` | 20,605 bytes | `762ecaf7d5b2c21c860d01be4fcbc81265cb2b9d25c7aa18feefa6ac2745ecb0` |
| `io1/hacks.lisp.190` | 29,454 bytes | `af883767227b6035e65919c72443e30fdad7d9b33d70aa166a627c5ab0137b33` |

System 303 is a maintained LM-3 restoration branch. Its explicit description and
rewritten implementation are corroborating CADR-family sources, not evidence that its
exact UI was present in System 46.

## Open questions

- What is the exact authorship and porting sequence among the PDP-10 TV, System 46,
  and later window-system implementations?
- Does “based on a hack by John Doty” refer to the idea, the first implementation, or
  a specific intermediate version?
- Where is the separate `BAG LUNCH` bitmap referenced by `CHOMP-BAG`?
- How does the animation look on a matching System 46 band? The System 303
  recording samples one emulator run. Native pacing and the exact pixels
  written by each triangle remain open.
- Did contemporary documentation explain the name? None was found in the inspected
  public trees.

## Sources

- MIT CADR System 46,
  [`LMIO1; HACKS 189`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio1/hacks.189#L470-L513).
- Separate PDP-10 TV Lisp source,
  [`MOON; LEXIPH 12`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/moon/lexiph.12#L1-L112).
- Lisp Machine Manual,
  [`HACKS` introduction](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmman/fd_hac.50#L1-L7).
- LM-3 `sys` Fossil repository, System 303,
  [`DEMO; OHACKS 39`](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&ln=258-354&name=demo%2Fohacks.lisp.39).
- Kaleberg,
  [Lexiphage definition and retrospective John Doty account](https://www.kaleberg.com/lexiphage/index.html),
  revised after correspondence dated 6 May 2001.

Last verified: 2026-07-17.
