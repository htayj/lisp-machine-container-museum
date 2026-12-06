---
type: Artifact Analysis
title: "Genera preservation media: Open Genera worlds, XL1200 disk, and VLM lineage"
description: Artifact identities, incremental-world ancestry, application media comparison, and the evidence each release adds to the museum.
tags: [genera, open-genera, vlod, ivory, xl1200, preservation]
timestamp: 2026-12-06T11:12:15-05:00
---

# Genera preservation media

The purchased Open Genera 2.0 distribution already contains the stock Genera 8.5
world, all four incremental worlds, and every application file in the separate
`var_lib_symbolics.tar.gz` collection. The increments give the museum runnable
CLIM 72, Color and Images, and an initialized Who Calls database. The separate
XLIB-patched save provides evidence of a guest-side X11 workaround.
The MiSTer XL1200 disk contains a layered Genera 8.3 world, a Flavors Statice world,
and an older Genera 8.1.1 animation lineage that opens a concrete S-Graphics research
lead.

## Open Genera 2.0 worlds

The museum's purchased `opengenera2.tar.bz2` is 206,213,430 bytes with SHA-256
`89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e`.
Streaming the Unix-compress member `og2/AXP/OSF/VLMBASE200` through `gzip -dc`
exposes a tar containing the VLOD files under `usr/opt/VLM200/lib/symbolics/`.
All five released world members matched the handoff files by size and SHA-256.

| World | Bytes | SHA-256 | Generation | Immediate parent required by header |
| --- | ---: | --- | ---: | --- |
| `Genera-8-5.vlod` | 54,804,480 | `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` | 0 | None |
| `inc-clim-from-Genera-8-5.vlod` | 30,720,000 | `1aa7f16c3a3573b8dc4c49b16cf70e99f8884740dcc63def1b7d74175fc9f829` | 1 | Stock Genera 8.5 |
| `inc-color-from-Genera-8-5.vlod` | 30,924,800 | `2204ba6444f5c6afd834c09b4d97ac03741d2ecb23088f81b05f0e1d6f32aa4a` | 1 | Stock Genera 8.5 |
| `inc-color-clim-from-Genera-8-5.vlod` | 30,105,600 | `c3c1f6a697be88f6c754957de3fcb6eebc915a1447befa692d4aae0baec016c4` | 2 | Color increment |
| `inc-who-calls-from-Genera-8-5.vlod` | 24,125,440 | `40e86b3029c4d098c7e97e3c16af16c0da5223d0356357312b7c4ca75043262c` | 1 | Stock Genera 8.5 |
| `Genera-8-5-xlib-patched.vlod` | 55,623,680 | `69ec8b488a2e0f59bf361aa30048e551b6e243d6268a32de423ab376620cb90c` | 0 | None |

**Color CLIM requires three files.** Its recorded parent timestamp pair
`(b9c6ea4a, 81142c66)` identifies the Color increment. The Color world in turn
requires the stock image, timestamp pair `(b9c6db87, 9fdc1376)`. The CLIM and
Who Calls increments also name the stock pair. The public VLM identifies the
parent by both timestamp words and the preceding generation, so a filename
substitution cannot satisfy that lookup. [VLM parent-world selection at revision
`55b2a3b`](https://github.com/LdBeth/osx-vlm/blob/55b2a3b1cf884f827d85829713587657c435cb29/src/world_tools.c#L699-L723)

The XLIB-patched file records the stock world's pair in its parent fields, but
generation zero makes it a self-contained save. Its own timestamp pair
`(da5cad0c, 51c37cf0)` disqualifies it as the parent of any shipped increment.
Comparing tagged virtual pages at the same guest address, 160 of the 1,337 shared
8,192-word pages differ and the patched image adds 20 pages. These counts measure
the effect of the saved image as a whole. The patch author's procedure identifies
a redefinition of `XLIB:SET-MODIFIER-MAPPING`, and the page comparison alone cannot
attribute individual changes to that redefinition. The museum's stock-world host
preload and the guest-side XLIB patch are independently documented remedies.
[Loomcom patch procedure](https://archives.loomcom.com/genera/genera-install.html#org13acdb2)

The offline check read the cookie and little-endian VLOD v2 header Qs, decoded
generation and timestamps from Qs 3–7, and walked the wired load map from Q 8.
Every entry in these six files was a raw data-page load. For each shared
virtual page the comparison used the 32,768 data bytes and 8,192 tag bytes at
their separately indexed file locations. [VLOD format and load-map mechanics](world-loads-and-vlod.md)

## What booted in the museum

The stock world passed the standard Xvfb harness. The first starts of the five
alternate worlds reached the VLM's `Lisp is running!` marker and failed the
harness's stock-world RFC 868 fingerprint check. The 58-byte empty broadcasts
had the expected endpoint addresses and destination port 37. The stock and
incremental requests used source port 1025, and the XLIB save used 1026. Each
alternate produced the same request digest on repeat boots of that profile.
The control run and all four increment runs that passed the gate opened the
same 1,200 × 900 main client, `Genera on DIS-LOCAL-HOST`.

For the follow-up tests a local preparer checked the exact world and ancestor
hashes, installed the matching recorded request SHA-256 in the run record, and
used the unchanged tracked supervisor. It kept the full packet validation, the
separate successful responder-exit requirement, and both exact X relay markers.
The supervisor's default stock-world setting remains the normal CLI behavior.
The chosen private world occupied the usual `Genera-8-5.vlod` slot, so the
visible filename was shared across profiles. The recorded hashes identify the
actual world. Parent files were placed alongside it for the VLM's search.
[Harness provenance and isolation](genera-computer-use-harness.md)

| Profile | Session, generation | Observed result | Exact RFC 868 request SHA-256 |
| --- | --- | --- | --- |
| Stock | `media-audit-stock`, 2 | Listener responds. The CLIM package and `:CLIM-2` feature are absent. SCT reports the Who Calls system as `:NEWEST`. | `99436b7cb2393ba0d8b1691a9393b2bfdd7a33d7fc976461e721bb074542710c` |
| CLIM | `media-audit-clim`, 3 and 4 | Herald lists CLIM, Genera CLIM, CLX CLIM, PostScript CLIM, and CLIM Documentation at 72.0. SCT returns 72 for CLIM and Genera-CLIM. The CLIM package and `:CLIM-2` feature are present. A researcher-defined frame renders on the native port. | `1af8d65a98aae0c27c6e80e123ed645f150db6d08efdf1d44c69bd952cbe245b` |
| Color | `media-audit-color`, 2 | Herald lists Color 427.1, Graphics Support 431.0, Genera Extensions 16.0, Color System Documentation 10.0, SGD Book Design 10.0, and Images 431.2. The CLIM package and feature are absent. | `3151dc7422f9719be69db0f90ea5762e49426f0b1057359ce6caa33da4afddd8` |
| Color CLIM | `media-audit-color-clim`, 2 | The three-file chain combines the Color and CLIM herald systems above. SCT returns 427 for Color and 72 for CLIM and Genera-CLIM. | `a6d1b6f47adee5ec67e8f8a2b87c03f3ff5b7a38275890d457b51094d52bc535` |
| Who Calls | `media-audit-who-calls`, 2 | The Listener confirms `SI::*WHO-CALLS-MODE*` is `:ALL` and `SI::*WHO-CALLS-DATABASE*` is non-null. The same probe on CLIM, Color, and Color CLIM returned `(:UNINITIALIZED NIL)`. | `5945691edbf1c866625ebfb140bc03ecf441731692636e1e027dedf41be25a78` |
| XLIB-patched | `media-audit-xlib`, 2 | Main X client discovered with validated RFC 868 evidence and successful responder exit. The log has the exact grab substitution but lacks the exact modifier-map substitution. The harness ended the attempt before input. | `21b49048fef83bd72dcd9445c3b201c388af87020e5991c14fafce267b531a59` |

The CLIM and Color CLIM profiles returned `NIL` for loaded CLIM Demo and
CLIM Tutorial. Color Demo, Concordia, Statice, and Joshua likewise returned
`NIL` from the loaded-system query on all five interactive profiles. The Color
sessions establish system residency on the ordinary main screen. Opening a
color display and exercising the Images application commands remain separate
tests.

The Listener actions were three ordered, read-only evaluations entered with
XTEST and Return. The first called `(sct::find-system-named name nil t)` and
`sct:system-version-loaded` for each system, with the loaded-only argument
preventing a filesystem lookup. The second checked the CLIM package and
`:CLIM-2` feature. The third evaluated the following expression in each
incremental world. Generation 2 of the stock control used the first two probes.

```lisp
(list si::*who-calls-mode*
      (not (null si::*who-calls-database*)))
```

The raw evidence captures below remain private. The CLIM frame crop is
published beside its drawing probe. [Native CLIM frame
reproduction](../clim-2-on-genera.md#native-frame-probe-on-the-clim-increment)

| Capture basename | Action records | PNG SHA-256 | Pixel SHA-256 |
| --- | ---: | --- | --- |
| `0004-stock-features.png` | 4 | `d6a5a01b83763dda520cb379b9f98b9fc1c95756e15a9f6a4cd1a01ce2841fdb` | `8a98b235454db4f43d296b3324260d852921642afddf1ba7e54522deb1742980` |
| `0004-clim-pinned-callers.png` | 6 | `de8a51a4f1f006850f7f832ed29481b72e66299e86acf6e5d0ff357f902ff457` | `576f80464b46756b8deb659e80bba8189bddd16196b47f69969954e7024a766e` |
| `0004-color-pinned-callers.png` | 6 | `ee3a80ae6e64ab1f37c6dde9b25af435b28efd8398818b8a00da28952c0a05f5` | `e5e5e200cd9402a11138bdf79658ccdfe9e5915b8db0e77c6c3cbe023d5e25a1` |
| `0004-color-clim-pinned-callers.png` | 6 | `bdc5ebfab353f0535f18f26ca63dab2fd257afb7c4fef550ceac565ac6091e96` | `a25691f1bf6a3e09c880410f9f162e82b5bd6443435641e213c6bbc091bf6d61` |
| `0004-who-calls-pinned-callers.png` | 6 | `809b27fe9d714dfa36ff0e460889422982ac827a9d853c1f357b2d8352e303cb` | `7faa69ac2e3689478289644f38caa08d72023a22b14d598d700f1dd79cd1110f` |

All interactive generations used the private `snap4` VLM and debugger identified
in the harness article, Guix 1.5.0 channel revision
`230aa373f315f247852ee07dff34146e9b480aec`, Python 3.11.14, GCC 15.2.0,
Bubblewrap 0.11.0, Xorg Server 21.1.21, and ImageMagick 6.9.13-5. The process
used the read-only Guix store and exact X socket, disabled MIT-SHM, and ran in
the default isolated network namespace with no external route or file service.
The [capture catalog](../assets/genera-screenshots/#clim-72-native-frame-session)
records the matching runtime helper and configuration hashes.

Each interactive generation confirmed shutdown, began VLM cleanup, then required
bounded forcing (`forced_after_confirmed_shutdown_stall: true`,
`state_may_be_incomplete: true`, launcher exit 137 and Xvfb exit 0). The
XLIB-patched follow-up ended at the startup gate with launcher exit −15 and Xvfb
exit 0, `forced_stop: false` and `orderly_vlm_host_shutdown: false`. The private
worlds remained byte-identical to their start copies. The harness performed no
Save World or host checkpoint operation.

## Application media

`var_lib_symbolics.tar.gz` is 57,752,783 bytes with SHA-256
`07bf8e17cd1fa6d83dcc068ce21757edb1ef78a3ead7160ac51b8e160c541897`.
A streaming `tarfile` scan of its `symbolics/sys.sct/` and the licensed
release's `og2/sys.sct/` compared every regular member by relative pathname,
size, and SHA-256. All **5,075** paths and contents matched, with 495 directory
entries under each prefix. The separate archive supplies a Unix layout with a
`rel-8-5/sys.sct` symlink. It adds zero regular files even outside its
`sys.sct` tree.

| Media subtree | Byte-identical regular members | Included evidence |
| --- | ---: | --- |
| `clim/` | 197 | CLIM source, compiled modules, and release and patch directories |
| `concordia/` | 95 | 27 Lisp sources, 24 compiled modules, and documentation |
| `joshua/` | 115 | 46 Lisp sources, 39 compiled modules, and examples and documentation |
| `statice/` | 172 | 59 Lisp sources, 77 compiled modules, and documentation |
| `contributed/macsyma-421/` | 216 | 211 compiled modules and its manual database |
| `contributed/ns/` | 200 | 176 compiled modules and chip-design system definitions |
| `contributed/cl-http/` | 531 | Source, compiled modules, and support material |

These counts confirm the source and compiled media already covered by the museum's
Genera 8.5 catalog. Optional product activation still requires a usable in-guest
loading path, applicable authorization, and successful loading on the selected world.
[Genera 8.5 applications and programs](software-areas-and-applications.md)

### Coverage of the historical application list

The historical list names 16 example activities, nine Symbolics product entries
(counting each graphics suite once), and seven third-party products. Fourteen
of the 16 activity names map to the stock 8.5 activity table, including Lisp
Listener under `Lisp`. The Debugger is resident. File System Maintenance is
absent from that activity table and its usual Select-F binding is unassigned.
[Historical application list, revision 1381138260](https://en.wikipedia.org/w/index.php?title=Genera_(software)&oldid=1381138260#Applications)
[Live registries and loaded systems](software-areas-and-applications.md#live-activity-and-selection-registries)

| Historical products | Museum evidence |
| --- | --- |
| Concordia, Joshua, Macsyma, NS, Statice | Identifiable 8.5 release files for all five. The private media profile ran a Joshua query and opened Concordia 444. See the [current availability guide](application-availability.md) for load and workflow evidence. |
| S-Graphics and S-Utilities | XL1200 maintainer reports S-Paint, S-Geometry, S-Dynamics, S-Render, and S-Record in the 8.1.1 animation world. In the layered 8.3 world the maintainer reports opening S-Colorize and lists S-Compositor and S-Convert as untried. |
| Plexi and Scope | No identified product media. The two 8.5 help files under `doc/installed-440/scope/` concern lexical and dynamic variable scoping. Their embedded titles establish why the directory name does not identify the Pixar image-processing product. |
| Illustrate | XL1200 maintainer reports Illustrate 425 loads but its editor frame stalls. |
| Ascent Technology Gatekeeper, Inference Corporation ART, ICAD, IntelliCorp KEE, Carnegie Group Knowledge Craft, Siemens Metal | No verified implementation in the audited holdings. The 8.5 trademark reference to KEE establishes the name only. The [XL1200 pathname census](#census-of-the-mounted-xl1200-filesystem) found no product distribution under those names. |

The archive comparison above covers the complete 8.5 application file tree.
The XL1200 results below identify the disk, the worlds, and the source of the
application reports. [Upstream application tests](https://github.com/jakesjews/Symbolics-XL1200_MiSTer/blob/582b2993999f21af16b0eb14fa3104032c4f10ac/docs/app-testing.md)

## The XL1200 disk

The MiSTer source documentation identifies the archived disk by its compressed
SHA-1. The local download matched that value. Its sole extracted member has
2,000,000 sectors at a 1,536-byte stride. Each sector provides 1,280 bytes to
FEPFS, and the image lacks a Microsoft VHD footer. The name `boot0.vhd` is the
MiSTer boot-slot convention for this padded raw disk. [MiSTer core at revision
`582b299`](https://github.com/MiSTer-devel/Symbolics-XL1200_MiSTer/blob/582b2993999f21af16b0eb14fa3104032c4f10ac/Readme.md)
[Internet Archive metadata](https://archive.org/metadata/boot0.vhd)

| Artifact | Bytes | Digest |
| --- | ---: | --- |
| `boot0.vhd.7z` | 229,359,172 | SHA-1 `53d11962da7163762fda8f6f0d9cd43a23c05a4c`, SHA-256 `99346874d8346dd14ffd307fb6571159908c7c3b373691126df63379553662eb` |
| `boot0.vhd` | 3,072,000,000 | SHA-256 `75b2f2daf0a483092b18cfe73c275899c13338006ebea989cd3b0beb81117758` |

Using `tools/fepfs.py ls boot0.vhd` and `tools/fepfs.py get` from that same
MiSTer revision, Python 3.14.8 identified and read the following files from the
disk. Offline extraction of `boot.boot.6` confirmed that it names the fat-init
world. The parent relationships in this table are reported by the core's
maintainer, with the corresponding files and byte lengths corroborated by the local
FEPFS check.
[FEPFS inspection tool](https://github.com/MiSTer-devel/Symbolics-XL1200_MiSTer/blob/582b2993999f21af16b0eb14fa3104032c4f10ac/tools/fepfs.py)
[Maintainer's build notes](https://github.com/MiSTer-devel/Symbolics-XL1200_MiSTer/blob/582b2993999f21af16b0eb14fa3104032c4f10ac/docs/NOTES.md)

| FEPFS member | Bytes | SHA-256 | Role |
| --- | ---: | --- | --- |
| `Genera-8-3-fat-init.ilod.1` | 206,661,120 | `b386b9ab8247ee1eaf2737fef4a562845bc4e9d82be50a1628cdbf6ee0c2b452` | Default layered Genera 8.3 boot world |
| `Genera-8-3-full.ilod.1` | 57,223,680 | `abdaeedfdbef4ea47380f169d24e6edd7744f4ba5da7fc9458b47f447e66fc36` | Parent of the Flavors Statice world |
| `Genera-8-3-flavors-statice.ilod.1` | 9,784,320 | `3e299ddd153030714d230ec19e897372cee3be6e44f672e633b53ff2b79879e8` | Separate Flavors Statice session |
| `animation-mac-6-2.ilod.1` | 101,016,320 | `579b6c6c628789fd4c4a9ada177b4ef2bd57b4d8eb7bfe1d4171dd8586b27931` | Base of the Genera 8.1.1 animation lineage |
| `animation-mac-6-2-y2k.ilod.1` | 3,942,400 | `20b46d5c4c1961d944735fa3caf516939d1f85bfeee87e6924618d0de92fa6cc` | Intermediate animation world |
| `animation-mac-6-2-color.ilod.1` | 8,240,640 | `00da8d832a2dcbc821775505198fe67e014e179548f3f50b1eb3b9ef0032f43f` | Animation increment documented to start the MiSTer color display |

The maintainers report that the animation world has S-Paint, S-Dynamics,
S-Geometry, S-Render, and S-Record. Their Genera 8.3 notes report working CLIM
66.3 demos, Joshua 237.3, Jericho 237.0, and a Statice bank example. They report
that Illustrate 425 loads but its frame stalls, and that Macsyma 421.45 and NS 36
request license passwords. These are upstream observations in their XL1200
profile. The museum corroborated the disk and world files offline. Application
operation and the presence of Scope, Plexi, ICAD, KEE, and the broader S-Utilities
suite remain open in this investigation.
[Maintainer's application inventory](https://github.com/MiSTer-devel/Symbolics-XL1200_MiSTer/blob/582b2993999f21af16b0eb14fa3104032c4f10ac/docs/applications.md)

### Booting the default world and exercising its Listener

A private local Xvfb run booted the verified `boot0.vhd` on unya's emulator
at revision `e3c4a6209e1345d53ab776460cf6e58cf95ce8f4`. The emulator saw
the disk read-only through Bubblewrap and wrote to a separate overlay. Build
the emulator with SDL3 and the clean-room PROM with SBCL, then use the following
options from the emulator checkout with a new private overlay pathname.

```sh
make -C emu
make -C prom
emu/build/ivory-xl1200 --rom prom/build/custom-rom.dump \
  --core-so emu/build/libivory_core.so --ram-mw 8 \
  --disk-overlay "$XL1200_DISK" --overlay-file "$XL1200_OVERLAY" \
  --no-debug-sock --autostart
```

Click the console to capture keyboard input. At the FEP command prompt type
`Hello`, press Return, wait for the prompt, then type `Boot` and press Return.
The Genera 8.3 herald identified `FEP7:>Genera-8-3-fat-init.ilod.1`, 8.0M
physical words and 29.3M swapping words. A 64 MW run on the same disk stopped
with a page-table-area address-space error before the Listener.

In the 8 MW run, `(list :grandparent (gramps::find-own-grandparent))`
returned `(:GRANDPARENT GRAMPS:ME)` without loading additional software.
The herald listed Joshua 237.3, Jericho 237.0, Symbolics Concordia 439.1,
Statice 460.1, Statice Runtime 460.4 and Statice Browser 460.0. The private
`xl-stock` Xvfb capture `boot-35.png` records the query and herald
(PNG SHA-256 `d6300769c1b53e735594d4699b8b4453c4df3d2d294f55e8c8afcab873e88364`).
It awaits individual publication review. The emulator, hardware core, and PROM
SHA-256 values were respectively
`076cfa15b765fd28d8d15e2366897f297f379b105a65804a569510feba9de82f`,
`c90e80fac1f9dd271daade2a8040d8e81a31f04d48722e5a435baf7347a24a3a`, and
`36321788fe8f6c6fbb72807c92ebd4c0c11cd1630725008a9fa690c0556ce197`.
[Emulator source](https://github.com/unya/xl1200-emu/tree/e3c4a6209e1345d53ab776460cf6e58cf95ce8f4)

### Census of the mounted XL1200 filesystem

On December 6, 2026, the 8 MW profile above returned **11,577 distinct versioned pathnames** from the mounted LMFS hierarchy. The recursive query covered the local host, including directories and old file versions. It did not read file bodies, Lisp objects in boot worlds, the contents of other partition files or external volumes. This distinction matters for recovering products sold under one name and installed under another.

1. Start the same fat-init world with a new private writable overlay on read-only disk SHA-256 `75b2f2daf0a483092b18cfe73c275899c13338006ebea989cd3b0beb81117758`. Log in through the Listener. The top-level listing returned seven pathnames and a header with NIL as its first element.
2. Save the list returned by `(fs:directory-list "XL1200:>**>*.*.*")`. Its length was 11,578 including the header. Write each non-NIL pathname's `:string-for-printing` value followed by a newline to a new text file on FEP7. FEP0 signalled that disk unit zero was unmounted.
3. The resulting FEPF header was at disk page 1,424,139. Word 48 gives 575,622 bytes. Its single extent covers 450 consecutive 1,280-byte pages starting at 1,424,140. Read the final version of each page from the private overlay. The text SHA-256 was `ec010abc1a75823a449ff0191efd372a8bd90ce213075b7b2cc3407dfa7cef90`. Replacing each Lisp-machine Return byte (hex 8D) with LF gave `9fbdf9f5fd8df8490178ae49b097e26be2b42c7df7f7c9974b2ef2dfe874654d`. Every line began with the local host prefix. All remained distinct after case folding.
4. Compare each search term against the entire case-folded pathname. A count includes descendants when the match is in a parent directory. The guest independently counted 394 Statice and 16 Joshua matches and displayed the two CLOE entries. Private Xvfb capture `xl-fs-inventory/boot-152.png` has SHA-256 `4913aff8ea5f35cc453d69e448ca9dedd1099a8485c9886c3976d4a738c8e07f`. The guest accepted Halt Machine and displayed its Continue instruction before the emulator stopped. The final overlay SHA-256 was `753ca8b538c27a9cb9e9b2b894077f03712b099eb78ba89541e428e8e0188441`.

| Case-insensitive name search | Result on this mounted filesystem |
| --- | --- |
| Statice, Macsyma, Concordia, Joshua | 394, 238, 108 and 16 paths respectively. These counts establish recognizable installations or supporting files. The separate application probes establish which operations ran. |
| CLOE | Two paths, the directory `sys>doc>cloe` and `cloe-sig.sab.89` inside it. Both are documentation evidence. |
| Hamburg exhibition leads | Zero matches for ImagCalc, Leonardo, NAOS, WIP or SiteController. The ImagCalc and SiteController patterns allowed an intervening character. |
| Other missing software | Zero for Plexi, ICAD, Metal, Gatekeeper, SmartStore and Knowledge Craft, allowing an optional separator in the latter three compound names. KEE bounded by nonletters also returned zero. Six nonletter-bounded ART hits were document/style filenames beginning ART10, ART11 or ART12. |
| S-Graphics | Zero for the strings S-Geometry and S-Render, five for S-Record, including release notes and unrelated names. The independently booted animation chain below still contains runnable application code. |

### Booting the animation chain and starting S-Record

On an independent overlay of the same disk, use the 8 MW emulator setup above.
After `Hello` at the FEP, enter `Load World FEP7:>animation-mac-6-2-color.ilod`
and then `Start`. The local Xvfb run `xl-animation3` reached a Genera 8.1.1
Listener on the monochrome console. Its herald identified the color increment
and listed PaintAmation 8.10, S-Record 68.7, S-Compositor 12.0 and S-Convert 9.9.

`Select Activity S-Record` opened a multi-pane frame and prompted for login.
After login the application tried to open `GRAPHICS:RECORD;CODE;OPTIONS.LISP.NEWEST`.
Its translation named the unavailable `DIS-BLACK-HOST` and the program stopped
at a file-error menu. The next dependency is an identifiable options file
and a working translation for that logical host. Recording and playback remain
untested. The private captures `boot-19.png` and `boot-33.png` retain the
herald and file error (PNG SHA-256 `d5ab14ebffbbcd795eb2b1f5a197f93a1a33279614543759adde4f53c80abb9e`
and `03d0d538772dd1563b5ea73adc935a473bb669134ed58ddfd7f8ba3f22994470`).
The emulator process ended after capture. No guest shutdown or save was observed.

![S-Record file error identifying DIS-BLACK-HOST and the missing options file](../assets/genera-screenshots/s-record-options-file-error.png)

*Runtime observation. S-Record reached its options-file lookup on the XL1200. The error menu identifies the failed pathname and offers to restart the application.*

### Reading the disk with a second implementation

The C11 emulator's standalone `ivory-fep-convert` read the same disk on the
museum host. Built from `emu/src/fep_convert.c` at revision `e3c4a62` with
GCC 14.4.0, `ivory-fep-convert --info boot0.vhd` found the little-endian
`LABL` at page zero, 2,000,000 pages on a 1,536-byte stride, an installed
FEP kernel, and 64 root entries including all three animation worlds.
Its `--extract boot0.vhd animation-mac-6-2-color out ilod 1` returned
“not found”. The extract path reads ordinary 1,280-byte disk pages. The MiSTer
Python tool above successfully recovered that member directly from the padded
disk. [C converter](https://github.com/unya/xl1200-emu/blob/e3c4a6209e1345d53ab776460cf6e58cf95ce8f4/emu/src/fep_convert.c)

The emulator's SCSI implementation handles the padded layout. Its project site
documents a buildable replacement boot PROM, disk overlays, and headless
operation. Together these provide a route to exercising this private disk on a
Linux host without FPGA hardware or an original PROM dump. Boot and animation
display compatibility with this disk remain open. The project's Linux TAP backend
can carry native Chaosnet frames. The built-in CHUDP client for direct
communication with cbridge is a proposed feature. No cluster connection was tested.
[Project site and hardware reference](https://unya.github.io/xl1200-emu/)
[SCSI implementation](https://github.com/unya/xl1200-emu/blob/e3c4a6209e1345d53ab776460cf6e58cf95ce8f4/emu/src/scsi_wd33c93.c)
[Networking implementation and proposals](https://github.com/unya/xl1200-emu/blob/e3c4a6209e1345d53ab776460cf6e58cf95ce8f4/docs/networking-chaosnet-plan.md)

The inspected `jakesjews` MiSTer master points to the same commit as the
museum's pinned MiSTer-devel reference. Its application test notes identify
which observations came from the FPGA. In the fat world, the author reports
running the CLIM 15 Puzzle, opening S-Colorize, and seeing the CAD Demo's
drawing pane collapse. S-Compositor and S-Convert are listed as untried.
These are specific reproduction targets for an XL1200 session.
[MiSTer application tests](https://github.com/jakesjews/Symbolics-XL1200_MiSTer/blob/582b2993999f21af16b0eb14fa3104032c4f10ac/docs/app-testing.md)

### Loomcom's XLIB patch and host binaries

Seth Morabito's guide describes redefining the guest's
`XLIB:SET-MODIFIER-MAPPING` to return immediately, then saving the world.
Loomcom's patched world hashes to the same SHA-256 as the local patched world
in the table above. That procedure predicts the missing modifier-map request
in the museum's startup trace. The trace alone cannot verify the saved function
definition. The guide also documents NFSv2 for access to the release files and
dates its Linux setup experience to around 2018. The separately posted
`vlm-console-channel.lisp` matches release member
`x11/clx/vlm-console-channel.lisp.~37~` byte for byte (17,399 bytes, SHA-256
`1f9143a201d2b5cb2425741ea00bf92f66fcbade4f7c7cb35c1e09d3b527a46d`).
[Installation guide, including Appendix A](https://archives.loomcom.com/genera/genera-install.html)
[Archive index](https://archives.loomcom.com/genera/)

The archive supplies additional comparison binaries. A local header inspection
and SHA-256 pass produced the following identities without executing them.
The guide describes the first two by build host (Core i7 and Core i5).
Both differ from the museum's tested Linux `snap4` executable.
[Archive index](https://archives.loomcom.com/genera/)

| File inspected | Bytes | Format | SHA-256 |
| --- | ---: | --- | --- |
| `genera` | 497,112 | x86-64 little-endian ELF | `2b9cbc71a7affda6949198ba1bfdb5fda595aed5ca12af83795f7ea93454af5a` |
| `genera-i5` | 665,424 | x86-64 little-endian ELF | `73c47896d7b9b7a5cbf581f4d12446681a9475c97c5e4ab15033a232c858cefa` |
| `genera-8-18.gz`, decompressed | 1,073,152 | Alpha COFF executable, identified by file 5.48 | `0f7b40692430aab045e2441b676ece9fc9d6a3d346a339871b75eab78e1c929f` |

## VLM and Portable Genera lineage

- The museum's executable is the historical Linux `snap4` VLM. The verified
  `snap4.tar.gz` has SHA-256
  `e03dd3f2f75a55445aa762dbd2e98ba654d9bda135b54353877f136d2fe34be8`.
  Its VLM is the 1,533,760-byte binary identified in the harness documentation.
  The stock world and debugger members in that historical package are byte-identical
  to the purchased release's world and debugger. The purchased release's Alpha
  `usr/opt/VLM200/bin/genera` is a distinct 1,114,112-byte executable with SHA-256
  `dc92243b4614a6416d077c7f6190e61b25eae256c7d84cac0c1f321c9e71f6a5`.
  [Museum VLM provenance](genera-computer-use-harness.md)
- The browsable historical C source has master revision
  `20510ddc98b52252a406012a50a4d3bbd1b75dd0`, with a 2009 Git commit date and a
  2021 preservation snapshot. This gives the museum a source reference. The
  investigation did not establish a reproducible build relationship to the
  `snap4` binary or a current Portable Genera release.
  [Software Heritage snapshot](https://archive.softwareheritage.org/browse/snapshot/83a932618ea853d922986352837d9337bda555ca/)
  [Browsable revision](https://github.com/Lord-Nightmare/vlm/tree/20510ddc98b52252a406012a50a4d3bbd1b75dd0)
- Symbolics dates Open Genera 2.0 to 1998 and Portable Genera 2.0 to 2021.
  It lists ports for x86-64 and Arm64 Linux and macOS, as well as the DEC Alpha
  lineage. The bare-metal project's history dates Portable Genera 2.0.6 to
  2024-08-17. The current vendor access page describes the Friends of Symbolics
  program as invitation-only and says approved users receive a countersigned
  license and access to `SymbolicsTechnologies/VLM`. A Portable Genera 2.0.6
  installer or world was not verified in the inspected collection.
  [Symbolics product history](https://www.symbolics.biz/genera.html)
  [Friends of Symbolics](https://www.symbolics.biz/license/friends.html)
  [Project chronology](https://genera.vaxbusters.org/history.html)
- The bare-metal project reports progress on physical x86-64 PCs and points
  to `hanshuebner/VLM` under `main/bare-metal`. That path was unavailable to
  anonymous readers at verification time. Access through the official source
  repository, equivalence to Portable Genera, and the experiment's source
  provenance remain open. [Bare-metal project](https://genera.vaxbusters.org/)

DorXNG queries for `Symbolics OpenGenera`, `!iarc OpenGenera`, and
`!gh OpenGenera` helped locate leads. The findings above rely on direct source
checks, pinned revisions, archive metadata, or verified local bytes. The media,
extracted files, and raw run captures remain private. The identified disks,
worlds, and application archives have no redistribution determination in this
investigation.

Last verified 2026-12-06.
