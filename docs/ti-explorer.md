---
type: Historical Article
title: Texas Instruments Explorer machines, software and a working Explorer I boot
description: An isolated Meroko boot of Explorer release 4.1+, a disk and application tape inventory, and separate evidence for the Explorer II and MicroExplorer.
tags: [lisp-machine, ti-explorer, meroko, preservation, nlmenu]
timestamp: 2026-12-06T16:32:25-05:00
---

# Texas Instruments Explorer machines, software and a working Explorer I boot

**Three Explorer I worlds reached Lisp Listener 1.** The original Meroko disks boot 4.1+, the 1988 cartridge supplies plain 4.1, and the 1989 cartridge boots 6.0 with the two scoped emulator changes described below. [Release 4.1](#the-release-41-bootable-cartridge) · [Release 6.0](#the-release-60-bootable-cartridge)

On December 6, 2026 we booted a private copy of the three-disk set into Lisp Listener 1. The guest identified Explorer System Release **4.1+**, load band **LOD1** and **EXP1-UCODE 534**. We entered `(+ 19 23)` and read back `42`. The herald listed NLMenu 3.3, RTMS 7.0, NLMenu–RTMS-Interface 3.2, Graphics Editor 4.0, Tree Editor 4.0 and Visidoc 5.0. Other releases of several of these applications survive separately on distribution tapes. [Meroko project and disk downloads](https://www.unlambda.com/index.php?n=Main.Meroko) · [TI cartridge archive](https://bitsavers.org/bits/TI/Explorer/cartridge_tapes/)

![Explorer release 4.1+ reporting NLMenu 3.3, RTMS 7.0, their interface 3.2 and microcode 534](assets/ti-explorer-screenshots/release-and-applications.png)

*Runtime observation.* The herald identifies the versions resident together in this world. The archived application tapes below carry different release labels. [Capture provenance](assets/ti-explorer-screenshots/index.md)

## Which Explorer?

| Target | Machine and emulator evidence |
| --- | --- |
| Explorer I | TI's MIT/LMI-derived NuBus workstation. The Raven processor uses 56-bit microinstructions. Meroko emulates the processor and devices in C. Nevermore is a separate Lisp implementation that grew out of a Raven microcode disassembler. Its October 2005 release report identifies four diagnostics still failing. The museum booted three releases with both Meroko and Nevermore. [TI processor manual](https://bitsavers.org/pdf/ti/explorer/2243144-0001A_Ex1proc_Oct85.pdf) · [Nevermore project report](https://www.unlambda.com/index.php?n=Main.Nevermore) |
| Explorer II | TI's MegaChip implementation uses 64-bit microinstructions. The historical E3 emulator targeted the 16-bit macroinstruction level. Its published milestone was locating and dumping the first function in a band. Unlambda lists N928.LOAD among its band images. [TI processor description](https://bitsavers.org/pdf/ti/explorer/2537187-0001_E2-proc-gen.pdf) · [E3 design and milestone](https://www.unlambda.com/lispm/) · [Band directory](https://www.unlambda.com/lispm/explorer-bands/) |
| MicroExplorer | An Explorer II-family processor on a NuBus card hosted by a Macintosh II-family machine. Bitsavers has a separate MicroExplorer directory including 4.1, 5.0 and 6.x material and a 6.1 Toast image. The Mac host software and board environment are separate recovery dependencies. [Hardware lineage](https://www.unlambda.com/lispm/) · [MicroExplorer media](https://bitsavers.org/bits/TI/MicroExplorer/) |

## Reproducing the Explorer I observation

Use the June 2006 Meroko source and disk archives below. Keep the input archives immutable and unpack the three working disks into a private, writable `X1-DISKS` beside the emulator. The archived source tree contains an old symlink at that name. The June 2006 NUPI implementation opens **c2-d0**, despite the README naming c1-d0. All three archive members in the table are 112,446,208 bytes. The extra disk labeled “hacked” and the standalone extracted load band are unnecessary for this boot. [Emulator source archive](https://www.unlambda.com/download/meroko/meroko-20060610.tar.gz) · [Disk archive](https://www.unlambda.com/download/meroko/X1-DISKS-20060610.tar.gz)

| Input | Bytes or disk-label evidence | SHA-256 before execution |
| --- | --- | --- |
| `meroko-20060610.tar.gz` | 515,741 bytes, includes source, PROMs and NVRAM | `a34269d9e12a05cd662d2605c1e5188eba3af5a27eb3dafabac5c51a4d092c98` |
| `X1-DISKS-20060610.tar.gz` | 94,948,288 bytes, includes the three working disks and a partition utility | `2fa4a8566094dc9a57b8bc98a278b755fe29d69fad1cf301314c4bb0e4652a9a` |
| `c0-d0.dsk` | 18 entries, including BOOT, the two MCR slots and LOD1 labeled release 4.1 for Explorer I | `933a4caa3085d05ba1d6341441e3f20c6aeea8812f50e232123cb99001954cc1` |
| `c0-d1.dsk` | 13 entries, including FIL1 labeled LM File System | `63c28bbd7579f8d503c2b60b4c568aed24d7266a6dae270961425b2d9df48ee0` |
| `c2-d0.dsk` | 12 entries, including PAGE and diagnostic entries for both processor families | `3ae763ec91ec7cd3627f12fa96895c865fc92ee325be5a7dd308f5a87263290e` |

We read the little-endian partition table location at byte 84 of each LABL block, then checked its PRTN signature, entry count and stride in 32-bit words. The counts above are disk observations. The guest independently identified LOD1, MCR1 and FIL1 in its startup display.

**Host build.** We built the archive's SDL frontend with emulator Ethernet disabled on x86-64 Linux, with the SDL 1.2 compatibility library, ncurses and GCC. The archived Makefile needs its Pentium III target flags removed and its duplicate `nubus.o` linker entry reduced to one. The local build used GNU89, `-fcommon`, `DISPLAY_SDL` and 1024 × 864 framebuffer dimensions. We used a literal format in the curses logger, bounded each reversed CPU PROM read to its 2,048 bytes, checked framebuffer word offsets before indexing, and requested a whole-surface SDL refresh when an update was pending. The unmodified PROM loop stopped in the host's checked reader. With that corrected, the old partial-update path still stopped inside SDL 1.2 compatibility code. The whole-surface refresh reached the Listener. These observations apply to this host build. The private research executable had SHA-256 `4b5058aa8cf292598bb8a6203e5ddca7f33634102f02ea13117c2bff4d0862e6`.

**Guest run.** Start `meroko -n` in its private working directory with the archive's PROMs and initial NVRAM (SHA-256 `9d44e408d3c492c2f08bf3634504e9a4a39d7b1b9b0cae90faed247e4c5d715c`). We used Bubblewrap with a private network, process and mount namespace, a private Xvfb, SDL X11 output, dummy audio, no emulator Ethernet, and no guest access to the cluster. The default boot completed without selecting a load band manually. A remote time-service lookup failed and a DECnet background process reported an error. The local Listener still accepted input. The 1024 × 864 raw capture after arithmetic had SHA-256 `16fe52349fbe468e871e9f86bc41c42e1ea451242fb409065b9997793aba1156`. We terminated the emulator process after the observations. Only the FIL1 disk's hash changed in that session. The result establishes interactive execution on a disposable disk set.

## Nevermore and the Explorer I startup monitor

Nevermore 9f1128 also executes the Explorer I startup PROM. The original download linked by Unlambda survives in a May 24, 2011 archive capture. The gzip tar archive has SHA-256 `263ff589e8d369df67623397f4b31393e774781a0ff966bcd55d228936b7c842`. Its README reports a Lisp world boot, partial keyboard interaction and four failing EXPT diagnostics in October 2005. Our December 2026 runs used SBCL 2.6.8, CLX and the Meroko ROM set. The memory-board ROM is the same 2,048-byte input under Nevermore’s expected name. Its extra CPU configuration input is the 256-byte decimal array preserved in Meroko’s `raven_rom.h`, SHA-256 `44887f78c1f1b3cfe6b55fbca84d717763531316692ea0fa332c9d7a92b3a1e4`. No disk is needed for the four startup slot checks. [Original release report](https://www.unlambda.com/index.php?n=Main.Nevermore) · [Archived Nevermore source](https://web.archive.org/web/20110524153836id_/http://www.dridus.com/~nyef/lispm/nevermore/nevermore-9f1128.tgz)

**A micro-PC checkpoint alone can give a false positive.** The unmodified release produced the README’s expected first instruction and reached decimal addresses 85, 171 and 395. Tracing showed that instruction 80 had already set the PROM-disable bit. The processor was stepping through zeroed writable control store and eventually tried to fetch word 16,384 of a 16,384-word array. Instruction 80 is a one-bit deposit at position 12. With M-3 all ones and A-1 equal to hexadecimal `90800000`, the expected MCR write was `90801000`. The running interpreter wrote `90801FFF`, setting bit 11 as well.

In the host Lisp implementation of the byte mask, depositing a single one into an otherwise zero word at bit *n* is equivalent to shifting one left by *n*. The original compiled function gave a right mask of `FFFFFFFF` for index 12. Writing the expression as `(ash 1 right-mask-index)` gave `FFFFF000`. An independent oracle used each of the 32 shifts and 32 widths with an all-ones M source and zero A source. It compared the simulator result with the intersection of the low-bit mask through the wrapped left endpoint and the high-bit mask from the right endpoint. The original function disagreed in 992 of the 1,024 cases under this host build. The equivalent expression agreed in all 1,024.

With that single expression changed, the guest reported slots 2, 4, 5 and 6 passed. The simulator’s keyboard polling break occurred at micro-PC 1917, where its framebuffer character recognizer read the monitor choices for default load, menu load, retest and extended tests. This is a positive startup observation independent of the numeric checkpoints. It establishes the monitor’s slot results on the emulated boards. The sixteen EXPT entries in the historical release report are a separate diagnostic suite.

**The corrected emulator booted Explorer System Release 4.1+ into Lisp Listener 1.** On fresh copies of the three disks used in the Zeta-C package probe, D and Return selected the default load. The guest timed out trying to read the historical nameserver configuration, continued standalone, and accepted `6 dec 2026` followed by Y. Its herald identified LOD1, EXP1-UCODE 534 and 8 MB of physical memory. It reported zero virtual memory and issued a no-swap warning. At the prompt, `(list (* 6 7) (+ 19 23))` returned `(42 42)`. The test delivered make/break scan codes through the emulated keyboard and read the original 1024 × 808 guest framebuffer. A repeat with the 2,048-byte Meroko NVRAM input preloaded also returned both values and issued the same warning. A separate run opened Nevermore’s native CLX window and showed the standalone network choice. [Capture and run identities](assets/ti-explorer-screenshots/index.md#nevermore-listener)

Separate private disk copies reconstructed from the 4.1 and 6.0 cartridges also reached Lisp Listener 1. Each guest evaluated the same form and displayed `(42 42)`. The 4.1 herald identified EXP1-UCODE 534. The 6.0 herald identified the September 8, 1989 LOD1 and EXP1-UCODE 602. Both reported 8 MB physical and zero virtual memory. One extra N arrived at the bare prompt in each run and produced an unbound-variable message before the arithmetic input.

| Cartridge | Starting disk SHA-256, c0-d0 then c0-d1 | Scan-code driver SHA-256 | Final guest framebuffer BMP SHA-256 |
| --- | --- | --- | --- |
| 4.1 | `2610cde90ca275b25d36fdb3a0a4950822d87edee0c81259a06ad51b2f40b2f8`, `f91c65c7fd0bcd680766e991471d7106c5d42eb05b1e506c3a784e7c3478da42` | `0bb22393c182e74d76e19305d204d030a1b7a17f04c7a38a2e5762078d02dfa8` | `536b3dc5fdeecde8963f6149b3de3a4ded997a6de6157fbfd833144ec8f06732` |
| 6.0 | `08fc167119ba8aa7dc21f0b5216314350d022eb31c476abad195461802f71124`, `4aa90c97173a8e743b0d637e844d501a4aa334564963b1a750166eaf6a74bbfb` | `05fc3ba5904e13715c2e202437389c6d872762a4e465d3d4fec6a10237bfc332` | `19f7262d83fd94ac1ec8c1ffdef45ba21cec39307b6561151092308b7dc3dd57` |

Both runs began with the same c2-d0 filesystem disk, SHA-256 `3ae763ec91ec7cd3627f12fa96895c865fc92ee325be5a7dd308f5a87263290e`. The arithmetic result tests the loaded world, keyboard path and console for each profile. The startup monitor’s separate EXPT diagnostic suite still requires a measured run.

![Explorer reports no swap space and prints (42 42) under the two arithmetic expressions](assets/ti-explorer-screenshots/nevermore-listener.png)

*Runtime observation.* The warning and the evaluated result are adjacent on the Nevermore console. Basic Listener evaluation was available under the observed memory configuration. The equivalent Meroko installation reported 104 MB of virtual memory. [Image-specific review](screenshot-publication-rights-review.md#nevermore-listener)

## Matching the Explorer I microcode on tape and disk

Both labeled microcode slots on the Meroko boot disk contain the complete **EXP1-UCODE 534** file preserved on TI’s 4.1 system source cartridge. The cartridge contains 16 LMFL files, including separate MCR, CRASH and TBL members for Explorer I and Explorer II. Its 786,312-byte TAP is inside the ZIP with SHA-256 `e111e817f52308f5d375e63934511f0bc2d7c1855e56c014926678989a240ef3`. [TI 4.1 source cartridge](https://bitsavers.trailing-edge.com/bits/TI/Explorer/cartridge_tapes/2537110-0002E_system_source_tape_4.1_1988.zip)

Read `REL4-1;UBIN;EXP1-UCODE.MCR.534` as 16-bit LMFL elements. The 217,088 payload octets have SHA-256 `628e8cf2ffaf7b460a66cd6b64d144816113f15d1c520637140576a22468578d`. To compare with `c0-d0.dsk`, exchange the first and second pairs of octets within each four-octet group, preserving the order within each pair. The result has SHA-256 `d046c5634b13b3071bf5e1225918fa89c33b9c975361c97fcab2f65703806c0c`. The disk’s PRTN entries identify **MCR1 at block 2807** and **MCR2 at block 3107**, each allocated 300 blocks of 1,024 octets. The first 212 blocks of each slot match the transformed tape file byte for byte. The runtime herald selects MCR1.

The 534 CRASH and TBL files identify themselves as version 1026 in octal, the same version expressed in another radix. Their 8-bit payload lengths are 16,750 and 35,908 octets respectively. The two files describe different conditions. Meroko’s observed instruction halt and the displayed microprogram counter alone do not identify a matching condition. For Explorer II the same cartridge instead gives octal 464 in both tables, or version 308 decimal.

The 6.0 archive also illustrates a preservation trap. The file named *system source tape* contains just five LMFL members, comprising the installer and four HELP text files on bug reporting and the Zmacs Z-to-C conversion. We counted the headers after tape marks and verified the paired 512-octet framing lengths. This archive by itself cannot supply an entire 6.0 source tree. Its ZIP SHA-256 is `d4ac5d26a79fc96a7e118ff0231934ae88beb2585198beae59e8ef70ef6bbac9`. [TI 6.0 source cartridge](https://bitsavers.trailing-edge.com/bits/TI/Explorer/cartridge_tapes/2537110-0002F_system_source_tape_6.0_1989.zip)

## The Release 4.1 bootable cartridge

The 1988 bootable cartridge carries a separate **Release 4.1 load band** and both machine families’ microcode. To reproduce the inventory, extract `19021914.tap` from the ZIP, validate each 512-byte record against its leading and trailing little-endian length, and concatenate the data. Three zero-length tape marks follow the 51,032 data records. The ZIP, TAP and concatenated payload have SHA-256 digests `87edb817009161993b37540478c14d802b8885947f4d78ce31e257a592a8e723`, `96dd6dab392918ed0fa646a2ae9b82486d4d48c3ce6ff24293745f2d2d8d15ca` and `95ecf254167c53d7ea123c66e1c77a0760ee44ed5f913e72099015c68ebb42b1`. [TI bootable Release 4.1 cartridge](https://bitsavers.trailing-edge.com/bits/TI/Explorer/cartridge_tapes/2537110-0001E_bootable_4.1_1988.zip)

The LABL points to the PRTN table at block 2. Read its seven 48-byte entries from byte 64 of that block. Starts and lengths below count 1,024-byte blocks. The end of LOD1 coincides with the end of the cartridge payload.

| Entry | Start | Length | Label comment |
| --- | ---: | ---: | --- |
| BOOT | 3 | 64 | MENUBOOT 39 |
| BOOT | 67 | 64 | BOOT 38 |
| PRIM | 131 | 64 | PRIM 39 |
| CFG1 | 195 | 17 | Initialized:05/01/87 16:53:52 |
| MCRA | 212 | 300 | EXP1-UCODE 534 |
| MCRB | 512 | 300 | EXP2-UCODE 308 |
| LOD1 | 812 | 24,704 | Release 4.1 - 6/2 |

**Explorer I and Explorer II use different comparisons for these artifacts.** All 300 blocks of MCRA match each Meroko MCR slot, including padding. The 217,088-byte Explorer I MCR on the separate source cartridge matches after exchanging halfwords as described above. The 246,784-byte Explorer II MCR on that same source cartridge already matches the beginning of MCRB in its original byte order. LOD1 on the bootable tape has SHA-256 `99164a9181351af1a3016503443396f0b74aa73010c7ec21fa538e69c9be2573`.

**The cartridge world reached Lisp Listener 1.** In a private three-disk Meroko copy, we wrote the 24,704 LOD1 blocks to disk 0 starting at block 3407, then zeroed the rest of its 45,000-block allocation. The other slots kept their original contents. On cold boot, the guest reported Release 4.1, the load band comment `Release 4.1 - 6/2`, microcode 534, 8 MB physical memory and 104 MB virtual memory. Only the system release and microcode appeared in the short herald. At the prompt `(+ 19 23)` returned `42`. This checks the tape load band with the Meroko site and paging disks. It leaves the original cartridge installer sequence untested. A second run used the rebuilt rootless Podman image, fresh disks from the verified distribution and the new cartridge option. Through its private VNC socket the same expression returned 42 (PNG SHA-256 `3f1a0b61a9cd4829b4942c18780d93a940758cf1a3f7441b22ad278bb104f008`). The first private 1,024 × 864 result capture has SHA-256 `e784097dd9768538f4ca5c591b0b1c9dabe58d1bb79bcabc8c625fde1f97587f` and the Linux Meroko executable has SHA-256 `4b5058aa8cf292598bb8a6203e5ddca7f33634102f02ea13117c2bff4d0862e6`. [Boot this world in the container](../containers/ti-explorer/README.md#boot-the-1988-release-41-cartridge-world)

## Container and cold-boot file test

The repository now supplies an OCI launcher for **Explorer I**. Build context `containers/ti-explorer` contains the host-side recipe and Linux patch. First use verifies both archives, selects regular files by name, compiles Meroko privately and installs the writable disks together. TigerVNC serves the 1024 × 864 SDL screen over a private Unix socket. The launch procedure is in the repository README.

On x86-64 Linux with rootless Podman 5.8.9, private networking and the June 2006 inputs, the Listener returned `57` for `(+ 21 36)` entered through the VNC connection. The container-built Meroko executable had SHA-256 `4675cf23d10b2c4430f8905c4cb028057e943d429b370e5dd6a80572401c3490`. A competing launcher exited with a state-lock diagnostic. A separate first boot given a bad source archive rejected the digest before installing a machine.

**Guest file persistence was observed across container removal.** On a disposable disk set the synthetic login was `museum t`. FIL1 is a partition label. Submitting it as a pathname host led to a host lookup error. With the real host FAWLTY-TOWERS, the relative home directory was initially missing. The debugger offered Super-B to create it and retry. After that restart, WITH-OPEN-FILE wrote and closed a file containing the integer `7357`. We stopped and removed the running container, launched a new container with only the existing state mount, logged in and evaluated:

```lisp
(with-open-file (s "fawlty-towers:museum;museum-test.text") (read s))
```

The new Listener returned `7357`. The two full private VNC captures (binary PPM) for arithmetic and cold readback have SHA-256 `c5665eff128698511592e814d711c108e00f0d72c8d9b2ecb8606baf5e4c51eb` and `319e9764006e90763caa8ca03e286b5c2f07458c50cf6555f31e0ac4199cc146`. Shutdown terminated the emulator process. Persistence here covers the closed file and its directory.

## Explorer II and the first compiled call

The museum also ran **E3 against N928.LOAD**. Unlambda provides two different source artifacts. The 103,536-byte working-tree tarball used here has SHA-256 `0da305eaa175cc7514eb71d464c2580b5e1418f2d53dd53e947042dd66d74f6b`. Its larger bzip2 download contains RCS histories and a different directory layout. N928 is 10,003,732 bytes compressed (SHA-256 `b596234521b9c1fe76d429922ae791cfd756cdf193274822be35351fba52a269`) and 32,972,800 bytes decompressed (SHA-256 `b72f7dbf7ea671d49ba31a2d570d3d22c8d3001df17e0c898c116e115e55db40`). [Working source](https://www.unlambda.com/lispm/e3.tar.gz) · [RCS archive](https://www.unlambda.com/download/e3/) · [N928 band](https://www.unlambda.com/lispm/explorer-bands/N928.LOAD.bz2)

The `containers/explorer-ii-e3` diagnostic adapts historical C++ stream headers and template syntax and selects the little-endian host path. E3 loaded the band, resolved the initial function cell at word address `0xa0dac9` to a function at `0x66c000`, and reported current and initial stack groups pointing to `0x4405d`. The first compiled call, opcode 0104 octal, resolved its target to `0x3c2ec8`. The source's compiled-function branch dumps the target and calls `abort()`. An independent host debugger run stopped in specialization 68 decimal of the opcode execution template, called by the macroinstruction engine. The same addresses and terminal abort were observed from the OCI image. The remaining work for a boot includes implementing call-frame transfer and the many instructions still defined as aborting handlers. The last disassembled branch in the trace is not evidence that the guest executed it. [Project milestone and execution model](https://www.unlambda.com/index.php?n=Main.E3)

**The later E3 archive changes which instruction executes first.** The 366,828-byte RCS distribution has SHA-256 `8d21c6daf82944995fb3d88f51ccf91b1f4e6c688d495b8927e233ea7b2a610d`. The working snapshot reads the high half of a function word at an even instruction index. In the RCS history, `memobj.cc` revisions 1.1–1.14 use that ordering. Revision 1.15 on March 5, 2002 changes even indices to bits 15–0 and odd indices to bits 31–16, citing TI’s System Software Design Notes. Revision 1.18 retains that change. In the OCI diagnostic the RCS-tip build resolves the same initial function on the same N928 band. It attempts octal **0155, SET-NIL PDL|77**, and stops in that instruction’s unimplemented handler. The compiled call appears second in the disassembly. The old snapshot instead attempts octal 0104 and stops after resolving its callee. Neither build returns from a guest instruction. [RCS archive](https://www.unlambda.com/download/e3/e3.tar.bz2) · [Reproduce both container traces](../containers/explorer-ii-e3/README.md#compare-the-later-rcs-source)

The RCS tip helps quantify what a boot needs. Of the 128 entries in `mainops.cc`, 127 use `DEFNOP`: its execution routine reports the opcode and aborts. Only CALL-1 with an indicators destination has a handwritten dispatcher, and its compiled-function branch also aborts. Between working revision 1.10 and RCS revision 1.11 of `mainops.cc`, only the C library include spelling changed. A new compiler build alone cannot supply the instruction implementations.

## Three application tapes inspected

The 1987 cartridge images contain implementation files as well as installation metadata. We inspected their framed tape records without loading any restored code. For each tape file, count the first LMFL header after a tape mark and read its NAME and TYPE fields. Include the installer file in the Lisp count. The following are the **3.0 distribution** contents. The **4.1+ running world** reports its installed subsystem versions separately. [Bitsavers cartridge directory](https://bitsavers.org/bits/TI/Explorer/cartridge_tapes/)

| Cartridge | What the tape contains | ZIP SHA-256 |
| --- | --- | --- |
| NLMenu, 2537113-0001B | 38 files. Eighteen LISP, fifteen XLD, two SYSTEM, one TRANSLATIONS, one GRAMMAR and one LEXICON. Includes the site locator for the NLMenu–RTMS interface, grammar compiler, linguist's workbench, lexicographer and Parts and Suppliers example. | `a8f9bf0c619a7a877b957775cba3d3391b58b2d4627b4431cdf635b50e0d12dd` |
| Relational Table Management System, 2537112-0001B | 66 files. Thirty-six LISP, twenty-eight XLD, one TRANSLATIONS and one SYSTEM. Named source/compiled pairs cover database and relation definition, attachment and detachment, and AVL trees. | `3917c3d8dc9be4384832d3240ebcd9adfd5ab3ad6cc94300595d20c5c9f1814a` |
| Grasper, 2537115-0001B | 39 files. Twenty LISP, seventeen XLD, one TRANSLATIONS and one SYSTEM. The directory includes creation, binding, edge, access-macro and destruction modules. All 17 compiled modules loaded on Explorer 4.1+, where the graph API created and enumerated a node. | `a241fd91946f5da86b7a4041b0b1bbee174450192ac61b14ed88d93c14916fda` |

**What NLMenu did.** An application designer supplied a grammar, lexicon and screen description. A user built a sentence from menu choices, and translations mapped it into the application's language. TI describes grammar-testing tools, a lexicographer and generation of database interfaces. The release 2.0 installation guide distinguishes the object kit from the source/object kit. The 3.0 tape supplies independent evidence for the example grammar, lexicon and executable modules. The inspected June 1985 manual and 2.0 installation guide have SHA-256 `dd66737255ab743499bf62249f9345a8dbf709c356238eef065f71b8e5e2f86f` and `9149b0e743ac153884147dca97eb5ba862da43df86e1b02df3414c25fa42fc7f` respectively. [NLMenu user’s guide](https://bitsavers.org/pdf/ti/explorer/2243202-0001_NatLMenu_Jun85.pdf) · [NLMenu 2.0 installation guide](https://bitsavers.org/pdf/ti/explorer/2249971-9901A_NatLMenu2.0.pdf)

**Where the NLMenu–RTMS interface was installed matters for reconstruction.** The 738-byte `SITE;NLMENU-RTMS-INTERFACE.SYSTEM` on the NLMenu 3.0 cartridge points the system loader to `SYS:NLMENU-RTMS-INTERFACE;DEFSYSTEM.LISP`. An independent walk of all LMFL file headers found 34 files under NLMENU-DIR, three under SITE and one under SW-MFG. The RTMS cartridge held 63 under RTMS-DIR, two under SITE and one under SW-MFG. Neither cartridge includes a member in the referenced interface directory. The site locator’s SHA-256 is `8982b6d80e4eca09dc8840904d3b5f475fe77bce3d403a0e2da096b4128dced4`. The Explorer 4.1+ herald separately reports a resident interface version 3.2. [Cartridge directory](https://bitsavers.trailing-edge.com/bits/TI/Explorer/cartridge_tapes/)

The 3.0 Sessioner explicitly selects SQL for Parts-and-Suppliers. Its lexicon represents the start of a Find query as a string. Display Translation reports the parse count, formats a string result with a semicolon, and handles structured translations separately. Execute selects a parse, processes embedded expressions and evaluates the converted result as Lisp. There is no SQL-to-RTMS call in that Execute method. This explains why a displayed SQL sentence is an insufficient test of the database bridge. Compare `START-NLMENU.LISP` (18,070 bytes, SHA-256 `c7383901aff5767d65ad51ef7216c491e99f6eb68bd5d434cf81d4b9a138513e`) and `NLMENU.LISP` (95,533 bytes, SHA-256 `a7e8df1348ace01b51c79542487b6b87bc4e2c55555f17363c55b229b6fad686`). The hashes cover the file data up to each LMFL header’s byte count, before newline conversion. [NLMenu 3.0 cartridge](https://bitsavers.trailing-edge.com/bits/TI/Explorer/cartridge_tapes/2537113-0001B_NLMenu_3.0_1987.zip)

### A working RTMS database on the Explorer

The 4.1+ load band can create a database and retrieve user data with its resident RTMS 7.0. Before login, defining a database reported that login was required. A subsequent retrieve reported that a database must first be restored or defined. In a new cold boot, supplying the local host explicitly to LOGIN returned T. The following forms then ran in Lisp Listener 1.

```lisp
(login 'museum "FAWLTY-TOWERS" nil)
(pkg-goto 'rtms)
(define-database 'museum)
(define-relation 'rocks '(tag (dom stringp) qty (dom numberp)))
(insert 'rocks 'tuple '(("basalt" 17) ("quartz" 25)))
(retrieve 'rocks)
```

Database creation initialized nine system relations, including the catalogs for relations, attributes, domains, views, storage structures and indexes. The user relation accepted both rows. RETRIEVE printed cardinality two, both string/number pairs and the name of the relation as its return value. The test used RTMS directly in the Listener. A separate pair of cold boots tested saving and reopening. A later [NLMenu Execute test](#running-an-rtms-query-from-nlmenu) reached RTMS and displayed the selected row.

![Explorer RTMS printing a two-row result with string and numeric columns](assets/ti-explorer-screenshots/rtms-retrieve.png)

Runtime observation. RTMS displays the database and relation names separately above the projected columns. Both rows contain researcher-supplied data. [Guest capture and disk identities](assets/ti-explorer-screenshots/index.md#rtms-two-row-result)

**Selection, projection and cold reopening.** With the same two rows, the query below displayed one TAG column and the single value `"quartz"`. Raising the threshold to 25 produced zero rows. Both reports continued to display the relation cardinality of two. The final tuple count is the size of the result.

```lisp
(retrieve 'rocks 'project '(tag) 'where '(> qty 20))
(save-database 'museum 'directory "fawlty-towers:museum;")
```

The save first returned NIL when the target directory did not exist. We repeated the experiment on a disposable copy of the earlier sample disk with an existing MUSEUM directory. RTMS reported saving ROCKS and all nine system relations. After stopping the emulator, we copied the resulting disks and started a fresh process. Login, entry to package RTMS and `(load-database 'museum 'directory "fawlty-towers:museum;")` loaded the system-relation XLD files. The first user query then loaded MUSEUM-ROCKS.XLD and returned quartz alone. A full retrieve displayed basalt/17 and quartz/25 again. The order of those load messages distinguishes eager catalog loading from deferred loading of this user relation.

Private sessions `dbprobe6` and `dbprobe7` used the same Meroko executable and isolated display described in the figure record. Initial FIL1 disk SHA-256 `1d87ab8630a410ce606f4daed70fc6fba4d9d718442b39fa65ac6d4cc5730a57`. The disk supplied to the second boot had SHA-256 `35ee1194748ede5f9d87ae44006084f1b66c1a20cc348522a14aee12461cd324`. The save and readback PNGs have SHA-256 `47964b33453da74dfb3bc37cfd24ea12a4a683c675db38f83f8492a71bf3e8e5` and `d385225db6ca8a81baa124bff972f3a648ef965e3b8eb461309b04c2c9a201f4`. Both host sessions stopped after the application returned to the Listener. [Operator instructions](../containers/ti-explorer/README.md#try-the-native-rtms-database)

## Running Grasper on the Explorer

**Grasper has a different data model.** The 3.0 cartridge's STARTER-KIT constructs a universe and five spaces for persistent and seasonal facts about a tree. It gives nodes membership in different spaces and uses typed, directed edges to distinguish composition from color. CREATION returns an existing node when it already belongs to the space, adds the existing node to another space when needed, and creates it when the universe has no such node. On the cold 4.1+ disk the Listener returned NIL for `(find-package "GSP")`, a package object for RTMS, and T for the RTMS retrieval function. The Grasper example is source evidence from its own cartridge. [TI application cartridges](https://bitsavers.org/bits/TI/Explorer/cartridge_tapes/)

In a fresh 4.1+ boot we created the GSP and FASD packages defined by the 3.0 system declaration, then loaded all 17 original XLD modules from the private MUSEUM directory. Each load returned a Lisp Machine pathname. The final module was GLOBAL. At Lisp Listener 1 the following forms returned, in order, a universe, a space, a node, and a one-element list containing the node with the same printed identity.

```lisp
(setq museum-graph (make-instance 'gsp::universe :name "Museum"))
(send museum-graph :cus "Collection")
(send museum-graph :cun "Explorer" "Collection")
(send museum-graph :sun "Collection")
```

**One node can belong to two spaces while its edge belongs to only one.** We created spaces L and G, inserted A in L, repeated that insertion, and inserted A in G. Both returned nodes were `EQ` to the first. We inserted B in L, created edge type P with `:CUG`, and linked A to B using `(send mg :cop "A" "P" "B" "L")`. The results below come from native Grasper, with `mg` passed as the universe. SONG asks for nodes reached along outgoing edges of that type. SING follows incoming edges.

| Query and space | Guest result | Private run and result PNG SHA-256 |
| --- | --- | --- |
| `SONG A, P, L` | `("B")` | `grasper-stepped`, `c7d38c86636cd2388280a36b0469a6f0ce9da4a7feceee815e1e262649f61474` |
| `SONG B, P, L` | `NIL` | `grasper-single-rev`, `3e6b319360789bc18379ebd9a959329dc577148f53de840b5db4a56a341195b8` |
| `SING B, P, L` | `("A")` | `grasper-single-in`, `987b27ac1aacdede46baa7fb4ad4bc64454fa76b847b89e38a5dc5a628f5d478` |
| `SONG A, P, G` | `NIL` | `grasper-single-space`, `3ef58555b526679ae60311d9fa7bd9d313777c44ce564ac5de6f7bb6bcf1947f` |

The forward run displayed B and subsequently reached Meroko’s master-clock stop during a combined trial. Each of the three control runs loaded all 17 modules in a fresh emulator process, issued its own query and returned to the Listener. This separates edge direction and space membership from the later interruption. All displays were 1024 × 864. The host ended the processes after recording the results.

The [offline restoration walkthrough](../containers/ti-explorer/README.md#restore-grasper-30-and-try-a-graph) gives the 17 file sizes, how to create the placeholders, the load order and the example forms.

The 1987 LMFL headers count XLD lengths in **16-bit elements**. For example GRASPER-MACROS declares 4,096 elements, occupying 8,192 octets after removing tape framing. Our first trial copied only 4,096 octets and trapped in the loader. Restoring the complete binary resolved that failure. The verified run `grasper-execution` used local Meroko with SDL/Xvfb and private copies of the guest disks. The host ended the emulator after the query capture. Its 1024 × 864 PNG has SHA-256 `d3a212e7dd322b0ecd4221ea00b5eaa4e572a77bc56775fdad145cdec99815e3`. The ZIP identity is in the cartridge table above. [Original Grasper cartridge](https://bitsavers.trailing-edge.com/bits/TI/Explorer/cartridge_tapes/2537115-0001B_grasper_3.0_1987.zip)

**Zeta-C provides another independent software lead.** Scott Burson's October 2003 release message identifies the sources as public domain and points to `zcdefs.lisp`. The 253,581-byte archive (SHA-256 `93bf3af3b68bac907bfda0501674487483f9fcf5c1faaeeda232f15cc9b7027e`) includes a Yacc grammar, tokenizer, C library, manual source and separate editor integration files. The system definition selects an Explorer compiled-file type and the LMI/TI editor module. The manual selects TI Explorer Release 2.0 as its target. A build on the 4.1+ disk remains to be demonstrated. [Release message](https://bitsavers.org/bits/TI/Explorer/zeta-c/ZETA-C-PD_releaseMail.txt) · [Source archive](https://bitsavers.org/bits/TI/Explorer/zeta-c/ZETA-C-PD.tgz)

The 2003 archive preserves both the tokenizer and the parser in two forms. The system definition starts from their preparsed Lisp files to bootstrap compilation of the C originals. The Explorer initialization has a separate prerequisite. Before creating the CPARSE and ZCLIB packages, `zcinit.lisp` explicitly loads `ZETA-C:SOURCE;EXPLORER-2-PATCHES` to correct package creation. The TI branch in `zcdefs.lisp` also selects that module. The distributed tar archive contains the Genera 7.2 patch file and omits the named Explorer file. A second source tree at the pinned revision has the same two references and likewise lacks the patch file. A faithful Explorer 2.0 build therefore calls for locating that patch. [Released source archive](https://bitsavers.trailing-edge.com/bits/TI/Explorer/zeta-c/ZETA-C-PD.tgz) · [Initialization in the later tree](https://github.com/navoj/clisp-c/blob/217eb93293c21fe74843dc3b17ef50e31cc6b241/zcinit.lisp)

**Explorer 4.1+ rejects the relative package name in the released initializer.** Two cold boots used separate copies of the Parts-and-Suppliers disk set. In the first, `FIND-PACKAGE` returned NIL for C, CPARSE and ZCLIB. After creating a placeholder C package, we evaluated the package-creation expression from `zcinit.lisp` under a fresh function name. The first call, for CPARSE, entered the debugger at PC 93 of MAKE-PACKAGE. The unrecognized keyword was `:RELATIVE-NAMES`, whose argument associated the local nickname GL with GLOBAL. The proposed ZCLIB call in the same list had yet to run.

On the second boot, the Listener established that its MAKE-PACKAGE symbol was the one found in GLOBAL. It created a synthetic base package and a child with `:SIZE 256.` and `:USE` as in the initializer. The child’s use list contained only the base, and a repeated lookup returned the identical package. This isolates the failing option. Simply omitting it would also omit the local GL name. Chapter 5 of the original 4.1 and 6.0 Visidoc Lisp references lists nicknames, size, use and prefix-name in the extended MAKE-PACKAGE interface. Neither chapter lists relative-names. The contents of the missing 2.0 patch and compatibility of the rest of the compiler remain open. [4.1 and 6.0 Visidoc cartridge identities](#which-manuals-shipped-with-visidoc)

Both runs used Meroko executable SHA-256 `4b5058aa8cf292598bb8a6203e5ddca7f33634102f02ea13117c2bff4d0862e6` and the Explorer 4.1+ LOD1 with microcode 534. The three starting disks in controller/drive order 0/0, 0/1 and 2/0 had SHA-256 `933a4caa3085d05ba1d6341441e3f20c6aeea8812f50e232123cb99001954cc1`, `de208be2d6ef06d2e3046bf7448db0ecf5198b38f226bca78572d9071cdd10d2` and `3ae763ec91ec7cd3627f12fa96895c865fc92ee325be5a7dd308f5a87263290e`. The private result and control PNG hashes were `75ec9dc2543385658527bbae78ad1188a43f1c71db2cff03db75c9391b6f8914` and `4669ee137ae9658a6cc4c8e797cd85c1d961acc0b4828ad59de97efa7e85caec`. Both emulator processes were stopped from the host after capture.

## What to investigate on the recovered machine

**NLMenu 3.3 startup was exercised on the 4.1+ disk.** A fresh boot returned an NLM package and true for the function binding of `NLM::SESSIONER`. Calling it brought up the guest login prompt. In a further cold boot we supplied the synthetic name `museum` and the prompt's option to skip the init file. The guest displayed “Running NLMenu” and then a Sessioner 1 process error. The screen did not identify the condition. No grammar selection or database query was observed. The raw package/entry, login and post-login capture hashes are `7ee054c849053d60bdf3d4fb9d76a06e28ae1c63d8761fe3e89bfbde911f787d`, `9e542c9a76f869d65d7060ee89b13e71a6b0f86c278f247ead8b03e173a30b8d` and `82e12713b6dd6887c86972201e1728bb9b79b64de5389332f5a5abeb67134201`. Each boot used disposable disks, isolated networking and host termination. The post-login session changed only the private FIL1 disk.

**A local logical-host mapping reaches the Sessioner chooser.** In a fresh OCI boot, probing the interface registry on the restored logical host led into NET:PARSE-HOST with an unknown historical Goofy host. The 3.0 tape's TRANSLATIONS member maps NLMENU to a physical host obtained from SYS. For the recovered 4.1+ world we gave the logical host a disk-local translation instead. In Lisp Listener 1 enter:

```lisp
(fs:set-logical-pathname-host
  "NLMENU" :physical-host (fs:get-pathname-host "FAWLTY-TOWERS")
  :translations '(("NLMENU" "NLMENU;")))
(nlm::sessioner)
```

At the login prompt enter `museum t` to skip the init file. This also worked in a session where that synthetic user had already logged in. The mapping is in guest memory and can be repeated after a cold boot.

![Explorer NLMenu chooser showing system commands, Parts-and-Suppliers and the user-created interfaces heading](assets/ti-explorer-screenshots/nlmenu-chooser.png)

*Runtime observation.* Both independent container boots reached this menu. The three administrative choices are distinct from the supplied sample. In the second boot, hovering Parts-and-Suppliers highlighted the entry and displayed a grammar-load hint. Clicking it printed the interface name, announced that reading a grammar from disk had started, then raised a Sessioner process error. This narrows the remaining problem to a later stage. The tape contains the two example data files, with LMFL header lengths of 8,447 bytes for the grammar and 7,353 for the lexicon. Their presence on a distribution tape does not establish installation at the new physical path. [Capture provenance and image review](assets/ti-explorer-screenshots/index.md)

**The Parts-and-Suppliers application frame also ran.** The 3.0 tape's native character files have SHA-256 `6d7d44d437a4702ba9db5ef45def4c1fc3cda15b8fdf27d37c5006575a298bba` and `96880803d167cba4ed9cb14a6e8acf6e4aceeb3cc202731f8a8b1ed431c14f20` for grammar and lexicon respectively. The restoration helper under `containers/ti-explorer` selects those exact LMFL records from the verified ZIP. It places them into equal-length, guest-allocated files on a stopped, newly copied disk. The host located the complete placeholders uniquely before writing. This preserves directory metadata and the original TI newline bytes. The prepared FIL1 disk in our run had SHA-256 `17742ce0b2d19e62abd7d9ff336fe670e81c18f29f96e3d2d54379353e16d533`; the restored pre-boot copy had SHA-256 `c279a0d4322768b24e6251479046ceee0b4947d301362414ed474c8826d08c6e`.

We changed the physical portion of the mapping from `NLMENU;` to `MUSEUM;`, where the files were installed. Stock NLMenu then reported both reads complete and lexicon compilation complete. Its last visible operation was writing PARTS-AND-SUPPLIERS-COMPILED.XLD. In an independent cold boot we called the original LOAD-CFG with its optional cache-write flag NIL through a session-local function replacement. Grammar compilation completed and the actual constraint window opened. The launcher README gives the precise forms. This experiment combines the resident NLMenu 3.3 application and the separately preserved 3.0 example data.

![Explorer Parts-and-Suppliers interface showing commands, attributes and nouns](assets/ti-explorer-screenshots/nlmenu-parts-frame.png)

*Runtime observation.* The active example distinguishes Find, Insert, Delete and Change from the selectable nouns and attributes. The full private display also contained Experts, Modifiers, Comparisons, Connectors, System Commands and an output area. A line-buffered repeat captured Meroko reporting a microinstruction halt and master-clock stop after displaying the interface, with UPC 00082. A frozen display can continue accepting VNC connections. The host trace establishes a guest execution limit, and the originating guest condition remains unidentified. [Image provenance](assets/ti-explorer-screenshots/index.md#parts-and-suppliers-frame)

**The native parser translated a synthetic input.** A new cold boot repeated the in-memory cache setting. As the sample entered its menu loop, a temporary Flavors before-method sent the real application its SELECT-ITEM message for “Find” on the Actions pane and “parts” on the Nouns pane, then sent DISPLAY-TRANSLATION. The 3.0 source also routes a left-button selection to SELECT-ITEM. This particular run used method dispatch. The running 3.3 interface displayed **one parse** and **`Select * from PART;`**. The SQL result was generated inside the Explorer. We did not execute it against a populated database. The same master-clock stop followed. The reusable probe forms are in the launcher instructions.

![NLMenu showing Find parts, one parse and Select star from PART](assets/ti-explorer-screenshots/nlmenu-find-parts.png)

*Runtime observation.* The selected sentence and generated SQL remain visible together after the parser updates its output pane. The screenshot establishes the translation independently of the example vocabulary recovered from tape. [Capture provenance](assets/ti-explorer-screenshots/index.md#find-parts-translation)

**Execute returned to the Parts-and-Suppliers frame.** A separate cold boot of Explorer 4.1+ used the same two selection messages and sent `:HANDLE-EXECUTE NIL NIL` in place of Display Translation. A left click chose Parts-and-Suppliers. At 52 seconds the display showed “QUERY: Find parts” followed by “Execution Completed.” The same output remained at 97 seconds, with no relation heading, rows or tuple count. This establishes that the native NLMenu 3.3 handler reached its completion message. A subsequent probe identified what this example gives the evaluator. The separate RTMS Listener experiment above gives a positive control for a populated relation.

The private run `nlexecute5` used Meroko SHA-256 `4b5058aa8cf292598bb8a6203e5ddca7f33634102f02ea13117c2bff4d0862e6` with local SDL/Xvfb, the verified sample disks, and no grammar cache write. The 52- and 97-second 1024 × 864 captures have PNG SHA-256 `8573a0fb533503af5d52cc37d12ec5783f6e13c60432c7d120a2cc5ab1c00141` and `8b89dea140d633ac72e85f9fcae5a0effb8fe5af59e143b20026f374a1ceaa6d`. The host ended the emulator after the last capture. [Launcher and probe forms](../containers/ti-explorer/README.md)

**Why Execute printed no rows.** In a fresh 4.1+ run, a session-local probe called the stock Execute method on the same selection, then inspected the sole selected parse. It passed the target through the guest’s `MAYBE-EVAL` and both `TRANSLATION-CONVERT` passes, in the order used by the 3.0 method. The result was the Lisp **string** `"(Select * from PART)"`. The guest returned T for both `STRINGP` and equality between the result of evaluating that string and the string itself. In the 3.0 source the Execute method evaluates the converted target, discards the resulting value and prints the completion message. That explains the observed result without needing an empty or missing PART relation. The following test supplies a callable RTMS target. The private run `nl-execute-type` used the same emulator and restored sample as above. Its 1,024 × 864 result PNG has SHA-256 `a6d38bb67bb53c4ad0153f9b0b740e5b88dbc561fdfb099850280b515545493a`. [NLMenu 3.0 distribution, NLMENU.LISP and Parts-and-Suppliers lexicon](https://bitsavers.trailing-edge.com/bits/TI/Explorer/cartridge_tapes/2537113-0001B_NLMenu_3.0_1987.zip)

### Running an RTMS query from NLMenu

On Explorer 4.1+, NLMenu 3.3 accepted a researcher-authored one-word grammar and called RTMS 7.0 from its native Execute method. The output pane identified the two-row ROCKS relation and displayed the one projected value `"quartz"`. A call counter reached one before the completion message.

![NLMenu output for Lookup showing ROCKS cardinality two, the matching quartz row, one call and completion](assets/ti-explorer-screenshots/nlmenu-rtms-call.png)

*Runtime observation.* The relation contained basalt with quantity 17 and quartz with quantity 25. The query selected quantities greater than 20 and projected the tag. The result identifies which row passed the filter and demonstrates where application output appeared. [Capture and private disk provenance](assets/ti-explorer-screenshots/index.md#nlmenu-calls-rtms)

The probe retained the existing Parts-and-Suppliers registration, assigned two new data payloads to its private files, and cold-booted with the same in-memory grammar-cache setting as the parser test. The grammar body was `(("s --> lookup" ((1))))`. The lexicon body was `((LOOKUP "Lookup" ACTIONS (USER::MUSEUM-QUERY)))`. Each file began with a Common Lisp mode line, used native Return separators and was space-padded to the original guest file length. The mode line was `;;; -*- Mode:Common-Lisp; Base:10 -*-`. The resulting grammar and lexicon SHA-256 digests were `bf339d576d22a113a83bfc28ed3cdfef45c65c3c244093778e9bf2ebea1b3686` and `3aa94f4740b75bd5fa59bf23f9298bed9a99faf4119f70398c7a9470b4726185`.

Create the MUSEUM database and both rows using the [RTMS fixture above](#a-working-rtms-database-on-the-explorer). From the USER package define the target and the startup method before launching Sessioner. The method uses the `museum-pick` helper from the [launcher instructions](../containers/ti-explorer/README.md). Selecting the registered interface starts its original parser and Execute path.

```lisp
(defvar user::*museum-count* 0)
(defun user::museum-query ()
  (incf user::*museum-count*)
  (let ((*standard-output* nlm::*output-window*))
    (rtms::retrieve 'rtms::rocks 'rtms::project '(rtms::tag)
                    'rtms::where '(> rtms::qty 20))
    (format t "~%Museum call ~S~%" user::*museum-count*)))
(defmethod (nlm::nlmenu :before :nlmenu-loop) ()
  (museum-pick nlm::nlm 'nlm::actions "Lookup")
  (send nlm::nlm :handle-execute nil nil))
```

CMU also reported Garnet 1.2 running on Explorer Common Lisp. The release notes and six sets of source distinguish that historical report from the later Garnet 2.2 port and its CLX requirements. [Garnet on TI Explorer](lisp-machine-preservation-web.md#garnet-on-ti-explorer)

**SNePS has a documented Explorer development and test history.** The SNePS 2.1 maintainer identifies Explorer 4.1 and 6 as the main development environments before the switch to SPARC systems in November 1990. The current-release test list names Explorer I and II running TI Common Lisp Release 6.1. In the 1,032,836-byte CMU archive (SHA-256 `25149170b54109017724c39232476fdd7a6adae1c12189b46c1e57663d4953c5`), the loader selects an Explorer pathname for the distribution and a separate Garnet directory. The compiler tool has Explorer-specific stack handling. The optional XGinseng graphics component was tested with Garnet 2.1. A local SNePS build on the recovered 4.1 or 6.0 world remains unverified. [Maintainer’s release README](https://www.cs.cmu.edu/afs/cs.cmu.edu/project/ai-repository/ai/areas/kr/systems/sneps/readme.txt) · [CMU source archive](https://www.cs.cmu.edu/afs/cs.cmu.edu/project/ai-repository/ai/areas/kr/systems/sneps/rel_1400.tgz)

**The CLAY layout component of WIP was developed on a TI MicroExplorer.** Wolfgang Maaß describes implementing CLAY in Common Lisp and porting it to MacIvory and Symbolics machines under Genera 8.01. Its test environment accepted layout objects, local and global constraints, document types and a choice of heuristics. The WIP team describes CLAY as its layout manager’s positioning component and reports that the integrated WIP prototype ran on Symbolics machines. The author’s machine attribution establishes a MicroExplorer application lead. The executable, TI release and a museum run remain open. [Maaß, implementation chapter](https://www.dfki.de/fileadmin/user_upload/import/9298_maass-1992-constraint-basierte-plazierung-in-multimodalen-dokumenten.pdf#page=66) · [WIP prototype and CLAY, §§3.2 and 6](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/24917/1/RR_92_46.pdf#page=21)

## Which manuals shipped with Visidoc?

The two Visidoc cartridges preserve the chapter files and a compiled name-service component for each release. The most conspicuous addition in 6.0 is a 25-file X manual, numbered 1–24 with Appendix A. The Lisp Reference also gained chapter 30. Of the 114 chapter pathnames shared with 4.1, 43 retain identical file contents and 71 changed. The running Explorer 4.1+ herald identifies its resident Visidoc as version 5.0. The table describes the two cartridges independently of that herald. [1988 cartridge](https://bitsavers.trailing-edge.com/bits/TI/Explorer/cartridge_tapes/2549303-0001A_visidoc_4.1_1988.zip) · [1989 cartridge](https://bitsavers.trailing-edge.com/bits/TI/Explorer/cartridge_tapes/2537110-0003F_visidoc_6.0_1989.zip)

| File group | 4.1 | 6.0 |
| --- | ---: | ---: |
| Tools | 37 | 37 |
| Lisp Reference | 30 | 31 |
| Windows | 21 | 21 |
| I/O | 12 | 12 |
| Network | 10 | 10 |
| Zmacs | 4 | 4 |
| X | 0 | 25 |
| Name-service server (XLD) | 1 | 1 |

To reproduce the comparison, verify ZIP SHA-256 `9520da3763b4ed42dac6327c90de1344c195101fabd9fe4d4fe2a4685ba89fd8` for 4.1 and `9ad3e64f134ed90c73231d67642007ea6e490ca5ee88e924833b5ccedee8a947` for 6.0. Walk the length-framed records in each TAP member. Within each tape file read the LMFL header, skip its second metadata record, concatenate the data records and use both length fields. The LMFL length counts elements of the declared byte size. For the 8-bit chapters one element occupies one octet. A 16-bit XLD element occupies two octets. Compare the chapter bytes by directory, name and type. Both walks consumed all files and found one release-specific `VISIDOC-SERVER` binary under NAME-SERVICE.

For a clean installation comparison, Bitsavers separately lists bootable 4.1 and 6.0 cartridges, system source for 3.0, 4.1 and 6.0, Visidoc and diagnostics. Unlambda exposes selected compiler, disk I/O, kernel, memory-management and microcode sources for lower-level questions. The release and model matter before comparing any of these results with the MIT CADR and Genera collections. [TI cartridges](https://bitsavers.org/bits/TI/Explorer/cartridge_tapes/) · [Selected Explorer system sources](https://www.unlambda.com/lispm/explorer-source/)

Meroko's source carries its own GPL notice. Its README treats the TI PROMs and disks separately, and the running guest displays a TI restricted-rights notice. This article publishes original findings and artifact identities. The ROMs, disks, tape payloads and full guest screens remain private.

## The Release 6.0 bootable cartridge

The 1989 bootable cartridge preserves **Explorer I microcode 602, Explorer II microcode 429 and a Release 6.0 Lisp load band** in a single partitioned tape file. The three bootstrap partitions and the configuration partition are byte-for-byte identical to their counterparts on the 4.1 bootable cartridge. The separate 6.0 system source cartridge discussed above uses LMFL file framing inside its tape records. [TI bootable Release 6.0 cartridge](https://bitsavers.trailing-edge.com/bits/TI/Explorer/cartridge_tapes/2537110-0001F_bootable_6.0_1989.zip)

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| `2537110-0001F_bootable_6.0_1989.zip` | 8,954,304 | `6e0b4e9e6b56197308ac65cd9f3048718e6f23b22860b312065ae5154f0c3f67` |
| `19021920.tap` | 27,734,732 | `94a986f34acd8db64b44047c5331201fd99885fae46c8df5a8850ca622645a23` |
| Concatenated record data | 27,308,032 | `4b6f552bbf5cafd9a696749d674ebfa02a66a211707f8e5160c4ee111af78d57` |

We verified the ZIP member CRCs and walked the TAP with Python 3.14.8. Each of the 53,336 data records has matching 32-bit little-endian length words of 512 before and after its data. Exactly three four-byte zero tape marks follow, with no trailing bytes. The bundled `19021920.log` independently reports one file with the same record count and data length.

In the concatenated data, the `LABL` header’s `PTBL` descriptor at byte 80 points to block 2. The `PRTN` header there declares seven entries of 12 words each, starting at byte 64 within the block. Read the start and length as little-endian 32-bit words after each four-byte entry name. Starts and lengths count 1,024-byte blocks. The entries are contiguous from block 3 through the end of the data. The hashes cover each full extent, including any bytes beyond its logical contents.

| Entry | Start | Blocks | Label comment | Extent SHA-256 |
| --- | ---: | ---: | --- | --- |
| BOOT | 3 | 64 | MENUBOOT 39 | `50bf377a4bbbb5d7763e1913a9eb22e2528f9d4219ad9160885ba23c173614f8` |
| BOOT | 67 | 64 | BOOT 38 | `a3a45eab868f688cc2110d3a127174909007a641e8a285a4ca2aed37cf50dabb` |
| PRIM | 131 | 64 | PRIM 39 | `ce1e8cf0c4e142e86c9698c486ef8e369b5b34ac15d5c696363326f496af4408` |
| CFG1 | 195 | 17 | Initialized:05/01/87 16:53:52 | `1ccb02d80ddcd835cba116f79ec478e4cb47340850a2de5791fa1742f319b829` |
| MCRA | 212 | 300 | EXP1-UCODE 602 | `b4cc9b7f1b2a1e4954b5ce4b1e0bbde4b70a9dfd7855fd71f18b3444ef361852` |
| MCRB | 512 | 300 | EXP2-UCODE 429 | `944bb8eb80c6121e0d9c128f9e0d414a4ab9074f76d9a93fda0b591e03904ecf` |
| LOD1 | 812 | 25,856 | Release 6.0 9-8-89 | `5b50e25495d48190dd0254b8e088c5c67c200ba6b9b0c65a4d2accf02cf5248d` |

The embedded microcode version words at byte 12 of MCRA and byte 8 of MCRB confirm the 602 and 429 labels. As a control, the 4.1 source cartridge’s MCR files match the start of the corresponding 4.1 boot extents after a halfword exchange for Explorer I and directly for Explorer II. Applying those same comparisons to Unlambda’s separately published `ubin.tgz` gives versions **660** and **488**, consistent with the companion tables’ octal **1224** and **750**. Neither those binaries nor the 4.1 source microloads 534 and 308 match the 6.0 extents. Unlambda’s raw `exp1-ucode.mcr` is 233,472 bytes (SHA-256 `f6c3dcbb8cf11f6dd18ddb57b388572222349246872f2a2ef69d13c68dd73625`) and `exp2-ucode.mcr` is 260,096 bytes (SHA-256 `784d2ca42187e6ea2f99fa48e7d2d574ab422f045987a259eada0c33b4921393`). This inventory was verified offline on 2026-12-06. The execution trials below used the Explorer I MCRA. [Unlambda microcode archive](https://www.unlambda.com/lispm/explorer-source/ubin.tgz)

**Release 6.0 cold-boot trials.** In an isolated disk copy we restored the cartridge’s entire MCRA into MCR1 and its LOD1 into LOD1, updated their partition comments and zero-filled the unused load-band allocation. The unmodified Meroko CPU model halted with `MD CLOBBER PROTECTION STOP 7`, reported UPC `13306` in octal and disassembled the preceding unmapped-write instruction. A second trial also installed the cartridge’s MENUBOOT 39 and PRIM 39 into the corresponding disk entries. Both boot logs had SHA-256 `d8e609dae09ac7539317baabe886d57103c900fd4cdca7ab81dbcc322d287e39`. Neither reached the Listener. This distinguishes a reproducible emulator stop from a missing 6.0 microload. [Meroko source distribution](https://www.unlambda.com/index.php?n=Main.Meroko)

A diagnostic build recorded the pending local bus read before the stop. For destination octal 37 only, it waited for a remaining cycle when the read was acknowledged and error-free. It encountered 2,056 instances with one cycle remaining at address `F5E992BC`. Exactly 1,028 returned zero and 1,028 returned all ones. Execution advanced to a different stop: the emulator rejected next-PC value `0x83A99` and reported octal UPC `06054`. The instrumented binary and private log had SHA-256 `999e413b0e681d0fdc018984ef6f88d7de99f502ad7e8ce1f6e641ca9eef8496` and `50f8dd38af4e56c95e983e5ea64d418e037be7b974f97b24aa56100a7f53c227`. This experiment isolates the first software guard. The exact overlap timing of this read and write on a physical Explorer remains unmeasured.

**A scoped CPU change allowed a complete Release 6.0 Listener boot.** TI describes a 64-entry, 20-bit micro-PC stack and a 14-bit control-store address. For both return variants its Table 4-23 explicitly transfers stack bits 13 through 0 into the PC. Meroko’s current-PC return path already clears bit 19. Its delayed path had stopped on the same bit. For the 6.0 profile the launcher waits one final cycle for an acknowledged, error-free read before the overlapping unmapped write and selects the low 14 bits of a delayed return when bit 19 alone is set above the address. The stack continues to hold all 20 bits when read as data. These changes were tested with the 602 microload. Other flag combinations, bus overlaps and processor timing remain outside the verified result. [TI Explorer Processor General Description, October 1985, pp. 4-7, 4-51–4-54 and Table 4-23](https://bitsavers.trailing-edge.com/pdf/ti/explorer/2243144-0001A_Ex1proc_Oct85.pdf)

A rootless Podman run used freshly unpacked disks and the two releases’ shared disk geometry. The 6.0 disk boots stand-alone. After answering No to making that choice the default for a disk-saved band, the guest identified Release 6.0, LOD1 dated 9-8-89, microcode 602, 8 MB of physical memory and 104 MB of virtual memory. In Lisp Listener 1, `(+ 19 23)` returned 42. We defined and compiled a one-argument squaring function. Testing the function cell with `COMPILED-FUNCTION-P` and calling it on 9 returned `(T 81)`. The Linux emulator executable had SHA-256 `4ef5d2706b1df0da1bba3ed465ef891678396eb6e68fd35e21246b3ab1da0688`; the private 1,024 × 864 compiler-result PNG had SHA-256 `eab650b8cf3c19563b96a352b0178df970609726fdddab9aa5034ab801c36450`. The container used a private Unix display socket with networking disabled and was stopped after the test. [Release 6.0 operator instructions](../containers/ti-explorer/README.md#boot-the-1989-release-60-cartridge-world)

![Explorer Listener defining and compiling MUSEUM-SQUARE and returning (T 81) for its compiled status and result](assets/ti-explorer-screenshots/release-6-compiled-function.png)

*Runtime observation.* The first value confirms that the function cell holds a compiled function. The second is its result on 9. [Capture provenance](assets/ti-explorer-screenshots/index.md#release-6-compiled-function)
