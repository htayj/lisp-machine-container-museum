---
type: Reimplementation Specification
title: Medley offscreen monochrome bitmap reimplementation specification
description: A native-tested, release-bounded contract for Interlisp bitmap access, raster transfers, and thin drawing into a private one-bit bitmap.
tags: [medley, interlisp, graphics, reimplementation]
timestamp: 2026-12-13T06:14:00Z
---

# Medley offscreen monochrome bitmap reimplementation specification

## Status and reconstruction claim

On the pinned Medley **Full** sysout, a client can allocate a one-bit bitmap,
read or update individual pixels, copy or shade clipped rectangles, and draw a
thin line or bitmap-brush point through a display stream without opening a
window. This specification defines that bounded logical-pixel behavior. In
particular, direct `BITBLT` transfers preserve source alignment when clipped
and behave as if the overlapping input
were snapshotted; one-bit `BITMAPBIT` has a more permissive write rule than the
manual advertises. The [native oracle](../../tests/test_medley_bitmap.py)
compares both scalar returns and every logical pixel of its tiny fixtures.

This is a semantic and bounded behavioral contract, not a substitute for the
full graphics API. It does not specify colors, image files, font or glyph
handling, printer dispatch, window or screen effects, bitmap backing-store ABI,
VM instructions, historical application-source compatibility, or timing. No
result is attributed to Lisp, Apps, a historical Xerox sysout, or another host
build merely because they share names.

## Normative language and evidence

A conforming implementation MUST preserve the stated observable results and MAY
use different storage and stepping algorithms. Rules apply within the domain
stated below. `R` controls the observations actually made; `S` supplies source-profile rules
where not independently sampled; `I` marks a reconstruction, not an asserted
historical implementation detail.

| Code | Evidence and limit |
| --- | --- |
| `R` | Fresh packaged `full.sysout` with stock greeting and packaged Linux x86-64 Maiko. Public Lisp calls in the test fixture, ASCII results, and joined schema-2 run/action records. Not a runtime memory or code inspection. |
| `A` | Hashes and pre-exec launch plan identify the release bytes and intended configuration. They do not establish which source body ran or its host execution path. |
| `S` | Pinned readable Medley Lisp: [bitmap and raster wrappers][bitmap], [bit addressing][address], [Maiko redirects][maiko-redirects], [Lisp raster fallback][blt-punt], [shade fallback][shade-punt], [display setup][display] and [drawing][line]. The fallback is not proof of a native fast-path branch. |
| `M` | [Interlisp-D Reference Manual, graphics chapter][manual], sections “Bitmaps,” “Moving Bits Between Bitmaps With BITBLT,” “Drawing Lines,” and “Display Streams.” The pinned Medley tree carries the historical manual chapter with maintenance additions; it is not a release-matched runtime oracle. |
| `I` | Representation-independent algorithms preserving the selected externally observable state. No compiled bodies, binary internals or period-paper claims are used. |

## Compatibility profiles and levels

`Full-Bitmap/1` selects [release `medley-261130-635f9f8f_260319-9259716e`][release],
`full.sysout`, `MEDLEYDIR-INIT.LCOM`, and the packaged `linux.x86_64/ldex`. No
extra software or patch is loaded; the only added code is a test client. The
behavioral core is small ordinary bitmaps (`R` up to 18 pixels wide and 7 high),
small integer coordinates and finite rectangular clips. Level 1 is raw bitmaps
and transfers; Level 2 adds the attached offscreen display stream and sampled
thin drawing. Both exclude allocation maxima and extended graphics interfaces.

The stock Interlisp `IL:` names below are callable public entry points; this
page selects their relevant argument forms, not their complete module or
compiler/macro closure. Every API in the table is resident at startup in the
selected guest (`R`). Source ownership is partial `LLDISPLAY`/`MAIKOBITBLT`
(bitmap transfers), `IMAGEIO` (drawing dispatch), `LLDISPLAY`/`WINDOW`
(display-stream setup), and `ADISPLAY` (display drawing, regions and bitmap
predicates), not a proposed loading order. No CLIM application frame or command
layer participates: [the public drawing functions dispatch image operations][imageops]
to Medley's display-stream backend. There are **no application-owned** keys,
modifiers, prefixes, pointer gestures, menu accelerators, Help leaves, or
unbound-input cases in this offscreen Lisp API. The Exec click and typed form
are harness delivery using the [separate Exec substrate](exec-input-reimplementation-specification.md).

## Bitmap data model and addressing

A bitmap has identity, nonnegative width and height in pixels, one bit per
pixel, and a mutable rectangular raster. `(0,0)` is the bottom left; valid
indices are `0 <= x < width`, `0 <= y < height`. A new bitmap is a distinct
object with cleared logical bits. A zero width or height is valid and has no
addressable pixels. A copy preserves dimensions, depth and pixels in a distinct,
independently mutable bitmap (`R`: `new`, `copy`, `empty`). Zero is off and one
is on; in the manual's ordinary monochrome interpretation these are white and
black, respectively (`M`). Nothing here depends on screen polarity.

**Source addressing, not an exported storage format (`S`
[bit masks][address], [allocation][allocation]).** The one-bit Lisp backing scheme rounds each row up
to `stride = ceil(width / 16)` 16-bit words, with top row first and left pixel
at the high end of its word. In that scheme, the logical address is
`word = (height - 1 - y) * stride + floor(x / 16)` and
`mask = 1 << (15 - (x mod 16))`; zero dimensions have no valid address.
Padding is not another logical column. `R` distinguishes x=15 from x=16,
rows y=0 and y=1, and an attempted write to x=17 from an in-range write. It
cannot establish physical stride, byte order, address, padding values, or
allocator representation. A conforming implementation may store one byte per
pixel or another representation (`I`).

**Sampling and mutation (`S`, `R`).** `BITMAPBIT` checks the logical bounds
before acting. Any out-of-range integer coordinate returns `0` with no write.
In range, it returns the **old** bit: omitted or `NIL` value only reads; integer
`0` clears; any other non-`NIL` object sets. The manual describes an error for
values other than a valid pixel number or `NIL`; the pinned one-bit Lisp path
branches on identity with integer zero and on `NIL`, without that range check.
The preserved runtime accepts a symbol, `-1` and `2` as set requests. Do not
“correct” this profile to reject them, or generalize the exception to color bitmaps.

## Raster transfers and fills

### Alignment, clipping, and return

For raw bitmap-to-bitmap `BITBLT`, NIL origins are zero, source type is `INPUT`
by default, and operation is `REPLACE` by default. For either axis, let `p` be
the original source origin, `q` the original destination origin, `S` the source
length, and `n` the requested length. The Lisp wrapper uses `n = S` when absent,
otherwise `min(n, S-p)` (`S` [bitmap][bitmap]); in particular an absent length
is not extended to make up for a negative `p` (`R`). Define matched coordinates
as `(p+i, q+i)` for `0 <= i < n`. Retain a pair only when both coordinates are
in bounds and the destination coordinate is in the optional clipping interval.
Use both axes together. `CREATEREGION left bottom width height` defines a
rectangle with inclusive left/bottom and exclusive right/top; an absent region
imposes no extra clip (`M`, `S` [region][region], [fallback][blt-punt], `R`).

Clipping discards pairs; it never resets either origin and does not fill with
implicit off bits from outside the source. Nonpositive extent, disjoint clips,
and origins beyond the relevant upper bound can leave an empty transfer. For
the selected raw bitmap cases return `NIL` for no pixels visited, otherwise `T`,
even if the destination is identical after the transfer (`R`: all `clip-*`,
`empty-transfer`, `nonempty-unchanged`). The manual's “bits moved” is not a
count of bit values changed.

### Raster functions, aliasing, and phase

Use the chosen source type to determine effective bit `s`: `INPUT` reads the
source bit, `INVERT` complements the source bit, and `TEXTURE` samples the
texture instead. With original destination bit `d`, apply the following
separate operation stage (`M`; `S` [raster setup][raster-setup]; `R` checks all
four pairs of source and destination bits for each `INPUT`/`INVERT` operation):

| Operation | Result bit |
| --- | --- |
| `REPLACE` | `s` |
| `PAINT` | `d OR s` |
| `INVERT` | `d XOR s` |
| `ERASE` | `d AND NOT s` |

For a same-object copy, consume the bits as they were at transfer entry for the
selected overlapping rectangles. That is an observable snapshot rule, not a
requirement to allocate a temporary bitmap: selecting a safe traversal can
produce the same result (`I`, `S` [overlap path][overlap], `R` horizontal in both
directions across x=16, vertical in both directions, and overlapping XOR).
For distinct bitmaps no source bit changes. No guarantee about shared views,
interrupt granularity, or concurrent observation follows from the final raster.

With `TEXTURE`, `BITBLT` disregards source bitmap and source origin and follows
the same raw bitmap path as `BLTSHADE`. Only the destination rectangle and clip
matter. A NIL extent on either axis runs from that destination origin to the
bound on that axis; NIL texture supplies off bits. In a 7 by 5 bitmap,
`#x8421` put through `(1,1,5,4)` and clip `(2,0,5,4)` sets exactly `(2,1)`,
`(3,2)`, `(4,3)` on a clear destination. The two entry points give identical
pixels and `T` in that case (`R`: `texture`, `texture-clear`,
`texture-default-extent`). This is a witness for the complete clipped operation,
not a general phase rule.

The manual specifies upper-left bitmap anchoring (`M`). The older Lisp
[raster setup][raster-setup] populates four rows high nibble first from a
nonuniform word and derives a row offset from top-down destination y (`S`);
that is not proof of how the packaged Maiko bitmap fast path consumes the tile.
In particular, sampling high-nibble-first rows at `(height - 1 - y) mod 4`
and columns at `x mod 4` with each nibble's high bit at the left would predict
`(3,1)` rather than the observed `(2,1)`. The profile requires the witnessed
nonuniform tile result, not that formula. The general integer-tile mapping,
other textured operations and bitmap-texture representation remain open in the
texture follow-up below.

## Bitmap-backed drawing

Construct a stream with explicit `DSPCREATE bitmap`. It has a destination
reference, logical pen position, origin offset, clipping region, and default
raster operation. Source setup initializes a new display stream with position
and offsets zero, a clip initially covering the bitmap, and `REPLACE` as the
operation (`S` [generic creation][generic-display], [core setup][display],
[clip transform][display-clip]; `M`). Translate a point by adding offsets;
translate the stream's clip in the same space and intersect it with the bitmap
bounds. Pen position is in stream coordinates, not translated pixel indices.
The bitmap stays usable by the direct functions; stream drawing changes its
pixels, not a separate screen buffer (`R`: `line-offset`, `drawpoint`).

**`DRAWLINE`, width NIL or 1, with NIL color/dashing.** Use both
endpoints, so an in-bounds zero-length line writes once. `REPLACE` and `PAINT`
set the covered bits, `ERASE` clears them, `INVERT` toggles once; a NIL operation
uses the stream default. After drawing or successful clipping to nothing, move
the pen to the requested second point, not the last drawn pixel. This pen move
follows validation and drawing: an invalid operation on the tested line signals
before any pixel or pen position changes; the same stream remains usable.
`S` [line dispatch][line], [axis/degenerate paths][line-clip]; `R` `line-horizontal`,
`line-vertical`, `line-erase`, `line-point-and-outside`, `line-error`,
`line-after-error`, `line-offset`.

For horizontal/vertical lines include the integer span between endpoints and
retain only the pixels in the clip. The pinned diagonal source canonicalizes
endpoints by increasing x. For a shallow line advance x by one each step;
advance y in its signed direction when a bucket crosses the major delta. For a
steep line take one signed y step and increment x on crossing. Initialize the
bucket to `floor(major / 2)`; each step adds the minor delta, then wraps at
`>= major`. Thus half-pixel ties advance in the minor direction from the
canonical first endpoint. Clipping in the selected diagonal case preserves
this phase, rather than restarting a line between newly rounded endpoints.
An equivalent reference for these sampled cases is to generate all pixels
then mask the clip (`I`, not asserted for every offscreen diagonal).
`S` [clipping and walker][line-walk]; `R` `(0,0)` to `(6,3)`, its reverse with
XOR, its clipped result, and descending steep `(0,6)` to `(3,0)`.

**`DRAWPOINT` with a small bitmap brush.** Translate the same way as a line;
position the brush at stream coordinate `(x - floor((brush-width-1)/2),
y - floor((brush-height-1)/2))` before translation. In particular the anchor
for a 2 by 2 brush is its lower-left pixel. Copy the mask into the destination
using the stream clip and requested operation (stream default if NIL), but
map `REPLACE` to `PAINT`: zero brush bits do not clear the destination. Do not
move the pen. Return was `NIL` for both a visible mark and an entirely clipped
2 by 2 point; raw-bitmap `BITBLT`'s return convention is not applicable.
`S` [DRAWPOINT method][point]; `R` `drawpoint`, `drawpoint-invert`,
`drawpoint-replace`, `drawpoint-clip`, `drawpoint-outside`.

## Selected callable surface

Names and operation symbols are in the Interlisp `IL` package. Trailing
omissions below correspond to NIL unless an effective default is stated.
Argument order matters: `BITBLT` places destination fourth, `BLTSHADE` second;
`DRAWLINE` and `DRAWPOINT` do not put operation in the same position. Boolean
values are Lisp `T`/`NIL`, not pixels `1`/`0` (`S`, `M`, `R` unless marked).

| Function | Arguments in order | Observable contract in this slice |
| --- | --- | --- |
| `BITMAPCREATE` | `width height [depth]` | Fresh bitmap; NIL depth defaults to 1, or pass 1. Negative integer dimension signals. |
| `BITMAPP`; `BITMAPWIDTH`; `BITMAPHEIGHT`; `BITSPERPIXEL` | `bitmap` | Identity for the predicate on a bitmap; integer dimensions/depth. Predicate gives NIL for other objects (`S`/`M`). |
| `BITMAPBIT` | `bitmap x y [new]` | Old bit; no mutation for NIL or out-of-range. |
| `BITMAPCOPY` | `bitmap` | New independent bitmap. |
| `CREATEREGION` | `left bottom width height` | Rectangular clip value; this slice uses nonnegative dimensions and integer coordinates. |
| `BITBLT` | `source sx sy destination dx dy [width height source-type operation texture clip]` | Raw one-bit destination; `T` on nonempty transfer and NIL otherwise within the sampled domain. |
| `BLTSHADE` | `texture destination [dx dy width height operation clip]` | Raw one-bit destination; same texture-path effects. |
| `DSPCREATE` | `bitmap` | New offscreen display stream. Default screen destination and old-stream argument are excluded. |
| `DSPXOFFSET`; `DSPYOFFSET`; `DSPCLIPPINGREGION` | `value stream` | Set integer origin components or rectangular clip. Source reports previous setting; NIL only queries (`S` [accessors][display-accessors]). |
| `MOVETO`; `DSPXPOSITION`; `DSPYPOSITION` | `x y stream`; `NIL stream`; `NIL stream` | Set or read the logical pen. Primary return of `MOVETO` not asserted. |
| `DRAWLINE` | `x1 y1 x2 y2 width operation stream [color dashing]` | Pixel and pen transitions above; primary return not asserted. |
| `DRAWPOINT` | `x y brush stream [operation]` | Bitmap-mask drawing; NIL in the sampled explicit-REPLACE cases. |

## Failure and recovery boundary

Negative integer width or height signals an error rather than returning an
empty bitmap. This is distinct from the valid zero-dimensional construction,
out-of-range scalar bit access, and empty rectangle transfer. The bitmap and
pen remain unchanged across the invalid `DRAWLINE` operation sampled here;
a subsequent valid stroke succeeds on the same stream (`R`). The source paths
call the Interlisp illegal-argument routine ([constructor][allocation],
[line][line]); the fixture only proves that the call signals to `NLSETQ`,
not the exact condition representation, rendered diagnostic or restart.
No asynchronous rollback, atomicity or recovery contract is inferred.

## Conformance and known unknowns

Use [the native guest test](../../tests/test_medley_bitmap.py) with the verified
[private harness prerequisites](runtime.md#target-profile-and-prerequisites). A candidate
implementation should run the same fixture semantics and match the full `EXPECTED`
rows; the opt-in test is against the preserved runtime, not a host graphics
simulation. Pixel strings list x in increasing order, y=0 first, with `/`
between rows. The parser rejects malformed, duplicate and incomplete records;
comparison rejects any missing or additional case, scalar difference, or pixel
change.

| Group | Discriminating evidence in the fixture |
| --- | --- |
| `B-ADDR` | 17 by 2 creation, prior values, reads, clear, distinct columns 15/16 and rows, independent clone, all four edges, zero width and height. |
| `B-RASTER` | `0011` against `0101` for all eight INPUT/INVERT by operation cases; observe destination and unchanged source separately. |
| `B-CLIP` | Negative source with omitted size, negative destination with paired clip, upper-edge oversize, five empty paths, and a nonempty unchanged PAINT. |
| `B-ALIAS` | Five same-bitmap moves; asymmetric 18-pixel rows expose an unsafe iteration order or wrong raster function. |
| `B-TILE` | Masked non-origin tile phase, alias entry point `BITBLT ... TEXTURE`, white default and omitted extent. |
| `B-DRAW` | Inclusive axis and zero-length strokes, operation/position, diagonal tie/phase and reversal, steep negative slope, offset, sparse bitmap brush, partially and wholly clipped points. |
| `B-ERR` | Both negative constructor dimensions and invalid line operation are trapped with `NLSETQ`. Compare pen and bitmap before/after the rejected line and after a subsequent valid line. This does not assert an exact printed condition or restart. |

| Obligation | Discriminating follow-up; not required for `Full-Bitmap/1` |
| --- | --- |
| `TODO-RUNTIME-LINE` | Compare both directions of small shallow/steep strokes over all octants and edge/corner clips; distinguish a phase-preserving mask from a restarted/re-rounded line. Separately vary width 2, explicit stream default operation, dashing and brush kind; distinguish widening or brush dispatch from the width-one path. |
| `TODO-RUNTIME-TILE` | Compare an asymmetric integer tile over two destination heights, two origins and a shifted clip to distinguish row/column reflection, tile period and destination- versus rectangle-relative phase. Repeat the truth fixture for textured PAINT/ERASE/XOR; test asymmetric bitmap textures and fully clipped shading separately. |
| `TODO-RUNTIME-ERROR` | Under a noninteractive condition handler, compare unknown raster modes, malformed regions, and bad coordinate types against legal control calls; distinguish signaled error, coercion and empty transfer while measuring any mutation. Exact conditions/restarts, recovery from exhaustion, and asynchronous interruption are open. |
| `TODO-RUNTIME-STREAM` | Compare public bitmap and stream `BITMAPBIT` read/write under nonzero offsets and a narrower clip; distinguish pen-relative, stream-local and raw coordinates. Compare translated clips for custom brush sizes and return values of drawing methods beyond the sampled cases. |

Other depths, `MERGE`/color paths, bitmap file I/O, printer image ops,
window/repaint semantics and host rendering are separately scoped work. No
special compatibility or extension hooks are required for the bounded contract;
`IMAGEIO` image-method registration is a source-visible extension surface but
not tested here. The offscreen observations need no desktop screenshot: the
visible desktop is not part of the claim and the test reads the whole *logical*
raster, including pixels that never appear on that desktop.

## Preserved-system comparison and artifact identities

```sh
MEDLEY_BITMAP_LIVE=1 python3 -m unittest discover -v -s tests -p test_medley_bitmap.py
```

Install/verify prerequisites as documented in [Booting and probing Medley](runtime.md).
The test atomically reserves a new session (optional `MEDLEY_BITMAP_SESSION`),
boots the pinned Full release, checks archive/sysout/greeting/runtime digests,
and transfers the original synthetic form through the private guest-state mount.
In order: click Exec `(156,300)` in the selected Medley window, type the
`WITH-OPEN-FILE`/`EVAL` form for `bitmap-probe.lisp`, wait for the terminal
record in `bitmap-result.tsv`, then type `(il:logout)` and wait for the final
record. The harness records linked intent and outcome for all three inputs.
XTEST dispatch alone is not success; the guest-generated output must match.
An incomplete probe retains a private diagnostic capture and uses harness
cleanup rather than continuing an unknown session. No release media, raw
session files or screenshot is reproduced here.

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| `medley-full-linux-x86_64-261130-635f9f8f_260319-9259716e.tgz` | 183,306,570 | `c33741e2dfd023672686ad43ab2bb44cef26a6f4b515ca0ed3e917594b567af1` |
| `medley/loadups/full.sysout` | 11,510,272 | `895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b` |
| `medley/greetfiles/MEDLEYDIR-INIT.LCOM` | 2,489 | `73cc4e57a3bab08803bea4a6dc5efcf3bbb9b826f4705447035a1874b9499034` |
| `maiko/linux.x86_64/ldex` | 1,285,520 | `f7e13d228bd77558d57543b5129ce9700cc92599dd3380bf70b287a7b73802dc` |
| Synthetic `bitmap-probe.lisp` | 6,904 | `dfe268d238968ccd1d525e652614c3175c61f55392765370dc583d44851a1e97` |
| Synthetic `bitmap-result.tsv` (44 cases and terminator) | 2,159 | `15a0433e5d15afc5f2854af15c664fc5264aad9ef2a42f890094dd7caa7daa95` |

`R`: session `med-bitmap-t162-c`, generation `000001-a7535d596059`;
schema 2, `verified-launch-plan`. The selected `Medley` window was ID `2097153`
at `(0,0)`, screen 0, 1222 by 822. Authenticated private Xvfb screen was
1280 by 960 at depth 24 (not the guest bitmap's depth); MIT-SHM was absent,
XTEST advertised, unauthenticated connection rejected, no TCP listening
requested. The pre-exec plan shows a private Bubblewrap user, PID, IPC, network
and UTS namespace, read-only release and X socket, and writable private state;
it is launch provenance, not a kernel trace. `actions.jsonl` pairs 1/2, 3/4,
and 5/6 reported `dispatched`; final process and persistence facts come from
that generation's `run.json`.

Harness SHA-256 `6cd73ad989abbc8af36f86b351a959c4cfd30d5aac63a2ae61976cb6979d439a`,
launcher `7eab70c83903f25719ade9c0c83c31d26887880a7a846c25d553a22194b999ac`,
Bubblewrap 0.12.0 `5616498792a5737c97e535d064461fb68c44d03420d6a9c69eb7b7fbcd8ff0bb`,
Xvfb `492845a50620393ce0dab733c40e09c24a10d188e1df241831253fe6de3de6b5`,
xdotool `2576da9b9e3ec315ef6e7670cfad9f8d303d974d70a9187282fb0cd78c23a20a`,
and Python 3.14.8 `5c4a05f602b2e901adf6065899af4659229fb7e1290d6da3c3eb8f07e9a1f4a5`.
The private run record retains the complete tool and launcher library hash set.

Natural wrapper exit after logout; launcher and Xvfb statuses both 0 (Xvfb
was terminated for cleanup); Maiko's direct exit status was not observed.
`forced_stop`, `wrapper_kill_escalated`, and `state_may_be_incomplete` were
false. The initial and final base digest matched the table. Private
`lisp.virtualmem` was present, 11,585,536 bytes, SHA-256
`186a8e913786f4ac49a241483c2663b881b63a32365bba849333c979ae057bcd`.
The artifact's presence and hash do not attest to a valid save, a resumed
session or persistence of the synthetic bitmaps (`guest_save_verified: null`,
`guest_persistence_verified: false`).

## Sources

- [Public Medley Lisp source](https://github.com/Interlisp/medley/tree/635f9f8fa16766529d24b1d09987369b2bdfcc57)
  at `635f9f8fa16766529d24b1d09987369b2bdfcc57`; [Maiko source revision](https://github.com/Interlisp/maiko/tree/9259716e9a797fefcdb59b6418b00f434c48dc40)
  `9259716e9a797fefcdb59b6418b00f434c48dc40` as release identity. No host implementation study.
- [Xerox *Interlisp-D Reference Manual*, graphics chapter][manual], the maintained
  TEdit copy in the selected Medley source tree. See also the repository's
  [release inventory](release-inventory.md) and [display-font container analysis](display-fonts.md)
  for the distinct topic of serialized font bitmaps.
- Last verified: 2026-12-13.

[release]: https://github.com/Interlisp/medley/releases/tag/medley-261130-635f9f8f_260319-9259716e
[manual]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/docs/medley-irm/26-GRAPHICS.TEDIT
[address]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LLDISPLAY#L408-L456
[bitmap]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LLDISPLAY#L560-L712
[allocation]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LLDISPLAY#L857-L934
[maiko-redirects]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/MAIKOBITBLT#L128-L169
[blt-punt]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LLDISPLAY#L2614-L2759
[shade-punt]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LLDISPLAY#L2506-L2612
[overlap]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LLDISPLAY#L794-L839
[raster-setup]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LLDISPLAY#L718-L791
[region]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/ADISPLAY#L1003-L1015
[generic-display]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/WINDOW#L3309-L3343
[display]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LLDISPLAY#L3188-L3233
[display-accessors]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LLDISPLAY#L3245-L3301
[display-clip]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/LLDISPLAY#L3038-L3069
[imageops]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/IMAGEIO#L867-L895
[line]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/ADISPLAY#L1473-L1626
[line-clip]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/ADISPLAY#L1656-L1752
[line-walk]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/ADISPLAY#L1754-L2097
[point]: https://github.com/Interlisp/medley/blob/635f9f8fa16766529d24b1d09987369b2bdfcc57/sources/ADISPLAY#L2579-L2597
