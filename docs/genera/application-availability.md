---
type: Preservation Note
title: Genera application availability in the museum
description: What runs in the museum's Open Genera 8.5 world, which products have loadable media, what the separate XL1200 disk adds, and which implementations remain unidentified.
tags: [genera, open-genera, applications, preservation, xl1200]
timestamp: 2026-12-06T15:44:10-05:00
---

# Genera application availability in the museum

**The stock Genera 8.5 world provides a working Lisp workstation. The purchased
release also contains source and compiled modules for Concordia, Statice, and
Joshua. All three require loading. Joshua and its Jericho examples now run in the stock world with private media access.** All five
interactive 8.5 profiles returned no loaded version for any of the three. The
separate application archive matched all 5,075 regular files in the purchased
release's `sys.sct` tree. A world is a saved Lisp session. Files elsewhere on
the installation media become useful to that session only when the guest can
locate and load them. [Media comparison and boot results](preservation-media-cross-check.md)

The [application enablement roadmap](application-enablement-roadmap.md) gives the loading sequence, site prerequisites, and acceptance tests for the remaining work.

[Reviewed application screenshots and provenance](../assets/genera-screenshots/index.md#newly-enabled-applications) link each observed result to its dossier.

## What can I use in Open Genera 8.5?

| World and facility | What the museum verified | Boundary of the observation |
| --- | --- | --- |
| Stock Lisp Listener, Zmacs, Debugger, Inspector, Peek | Evaluated Lisp, opened the editor, examined debugger state, inspected a Lisp object, and browsed live system state. | These are local development tools accessible in the ordinary museum session. |
| Stock Document Examiner, Frame-Up, Notifications | Searched documentation, split a layout and completed it in Frame-Up, and inspected a synthetic notification. | Each observation covers the named operation. |
| Stock Namespace Editor | Changed a synthetic user on the private MUSEUM primary and read back the change after a cold boot. | [Prepare and select the site](namespace-administration-and-editor.md#running-the-private-museum-site). Secondary replication remains untested. |
| Stock Zmail and Converse | Zmail sent mail to CURATOR, opened the delivered Unix mailbox after restart, and sent a threaded reply. Converse exchanged a tagged conversation with a private TCP peer. | [Private SMTP setup](zmail.md#private-smtp-delivery-and-reply). Automatic inbox collection and queued mail remain open. [Converse delivery and reply](../converse-direct-messages-and-notifications.md#a-private-conversation-and-reply-on-stock-85) |
| Other stock activities | Terminal and Flavor Examiner open. Distribute Systems and Restore Distribution open separate specification and restoration frames. | Registration alone cannot establish a successful remote login, distribution build, or restore. File System Maintenance has neither an activity entry nor the expected Select-F binding in this world. |
| CLIM increment | Ran a researcher-written CLIM 72 frame with drawing output and an interactor. | Loaded CLIM Demo 72 and moved tile 15 through its direct puzzle entry. The general chooser trapped on NIL coordinates. Ran all five [tutorial puzzle stages](clim-demonstrations-and-tutorial-reimplementation-specification.md#comparing-the-first-four-tutorial-stages-on-the-clim-increment). Stage one moved tile 15 using the direction buttons. Stages two through five showed a two-tile slide. Both least-squares stages plotted three input points on separate cold boots. |
| Color and Color CLIM increments | Observed the Color and Images systems loaded. Color CLIM also has CLIM 72 loaded. | Images 431.2 on Color registered 14 readable formats, including eight writable formats, and returned zero visible named images. Codec round-trips and color-screen output remain untested. [Registry probe](../images-drawing-and-visual-asset-substrates.md#registry-on-the-color-increment) Color Demo was unloaded. |
| C 440 with private media | The loaded C function returned 42 to Lisp. | [Source and Listener commands](../symbolics-c-fortran-and-pascal-environments.md#running-c-440-on-stock-85) |
| FORTRAN 434 with private media | The loaded FORTRAN integer function returned 42 to Lisp. | [Source and Listener commands](../symbolics-c-fortran-and-pascal-environments.md#running-fortran-434-on-stock-85) |
| Pascal 433 with private media | The Pascal program printed 42 and PASCAL:EXECUTE returned NIL. | [Source and Listener commands](../symbolics-c-fortran-and-pascal-environments.md#running-pascal-433-on-stock-85) |
| Who Calls increment | Verified all-callers mode and recovered the expected caller of a known system function. | The database is specific to this saved profile. |

The launcher defaults to stock and accepts `--world-profile` for the four increments. The four increments booted in
private research sessions with verified parent images and per-world startup
checks. Their run records identify which result can be reproduced in which
profile. [Stock harness operation](../../README.md#genera-headless-computer-use-harness)
· [Live application inventory and individual runtime dossiers](software-areas-and-applications.md)
· [Increment sessions](preservation-media-cross-check.md#what-booted-in-the-museum)
· [Reviewed CLIM frame](../clim-2-on-genera.md#native-frame-probe-on-the-clim-increment)

### Additional application overviews

- [Distribute Systems](../system-construction-patches-worlds-and-distribution.md#distribute-systems-on-open-genera-85) — The empty specification appears beside Add System Specs, Generate Plan and Write Distribution.

- [Restore Distribution](../system-construction-patches-worlds-and-distribution.md#restore-distribution-on-open-genera-85) — Restore Distribution offers separate Initialize Restoration and Perform Restoration commands above the empty system list.

- [Select Key Selector](activities-and-system-menu.md#select-key-selector-on-open-genera-85) — Twelve bindings appear on the right.

- [Keyboard Control](../rpc-embedding-ux-and-macintosh-integration.md#keyboard-control-on-open-genera-85) — The Listener reports that Keyboard Control cannot use this unrecognized keyboard.

- [File Server](../background-services-and-operations-dashboards.md#file-server-on-open-genera-85) — The idle dashboard reports No Shutdown scheduled beside the three shutdown controls.

- [Abacus](genera-hacks-demonstration-suite.md#abacus-on-open-genera-85) — The Abacus displays the researcher-entered value 42 as four raised lower beads in the tens column and two in the units column.

- [Multiple Hollerith Editor](genera-hacks-demonstration-suite.md#multiple-hollerith-editor-on-open-genera-85) — The cut corner orients the simulated card.

- [Address Book](../clim-demonstrations-and-tutorial.md#address-book-on-open-genera-85) — The names pane and selection command identify Museum Curator.

- [CLIM CAD Demo](../clim-demonstrations-and-tutorial.md#clim-cad-demo-on-open-genera-85) — The Setup circuit displays inputs A through D and their connections.

- [Thinkadot](../clim-demonstrations-and-tutorial.md#thinkadot-on-open-genera-85) — The left chute is outlined above the updated diverters and left exit marker.

- [CLIM Lisp Listener](../clim-demonstrations-and-tutorial.md#clim-lisp-listener-on-open-genera-85) — Two return values and the empty-input diagnostic share one CLIM interaction pane.

- [CLIM Plot Demo](../clim-demonstrations-and-tutorial.md#clim-plot-demo-on-open-genera-85) — The city plot appears above the graph options and their source data table.

- [Zmacs Dired](../directory-difference-and-buffer-editors.md#zmacs-dired-on-open-genera-85) — Dired lists catalog.txt and observations.txt in the private example directory.

- [Bitmap Editor](../bitmap-stipple-and-raster-paint-editors.md#bitmap-editor-on-open-genera-85) — The lower edge of the blank raster sits above drawing, transform and gray-plane controls.

- [Stipple Editor](../bitmap-stipple-and-raster-paint-editors.md#stipple-editor-on-open-genera-85) — The Stipple editor debugger offers to skip redisplay of pane SAMPLE.

- [Font Editor](../fed-and-font-editor-generations.md#font-editor-on-open-genera-85) — Font Editor displays its raster controls and character operations beside the empty grid.

- [Graphic Editor](../genera-graphic-editor-and-structured-drawing.md#graphic-editor-on-open-genera-85) — Graphic Editor opens with drawing, selection, transform and view controls beside the canvas.

- [Metering Interface](../metering-and-performance-analysis.md#metering-interface-on-open-genera-85) — The empty run history appears above the six command choices and first-run prompt.

## Which products do we have files for?

The opt-in application-media profile serves the release over private NFSv2. Stock
8.5 read the versioned Joshua definition, reopened guest-created workspace data,
and resolved Joshua through SCT using the SYS translation in the roadmap. A successful
system load followed by a representative operation would establish usability.
The cluster Chaosnet gateway supplies transport and has no FILE server.
[Guest file access](../file-systems-and-file-service.md#genera-85-file-access-paths)

| Product on 8.5 media | Evidence we hold | What would establish a working application |
| --- | --- | --- |
| [Concordia](../concordia-document-and-book-design.md) | 95 files, including 27 Lisp sources and 24 compiled modules. Stock already uses NSage for documentation. | Loaded Concordia 444 and opened its authoring frame. Editing a document, previewing a page, and saving it remain open. Reading Help in Document Examiner exercises a different workflow. |
| [Statice](../statice-persistent-object-and-database-environment.md) | 172 files, including 59 Lisp sources and 77 compiled modules. The stock probe found no loaded Statice system. | Load Statice-Runtime and Statice-Browser, then select the Statice activity. The Browser opens on 8.5. Transaction persistence was verified separately on XL1200. |
| [Joshua and Jericho](../joshua-rule-and-inference-environment.md) | 115 files under Joshua, including 46 Lisp sources and 39 compiled modules. | Loaded Joshua 237.3 and Jericho 237 on stock 8.5. The supplied family-rule query returned the expected `GRAMPS:ME`. |
| [Macsyma 421](../macsyma-421-symbolic-mathematics-environment.md) and [NS electronic-design tools](../ns-electronic-design-family.md) | The release includes 211 compiled Macsyma modules and 176 compiled NS modules. | Macsyma 421.45 opens on 8.5 after installing its pathname translations and asks for a machine-specific product password. Basic-NS 36.35 and Schematic-NS 36.7 load on 8.5. An 8-bit Xvfb screen displays the NS frame, whose interaction pane stops on a Chaos-address error. An algebra result and a working NS design remain unverified. Password prompts were reported on the separate XL1200 profile. |
| Symbolics C, FORTRAN, Pascal, CL-HTTP, CLIM demos and tutorial | The application catalog identifies release files for each. The fresh stock world lacked the three language packages and the probed CL-HTTP systems. | The three compilers ran small programs, CL-HTTP 67.91 served a private file twice, and the CLIM increment ran supplied demos and tutorial puzzle stages. [Enablement roadmap](application-enablement-roadmap.md) |

The file counts describe the archived subtrees and include supporting files.
They do not establish that a product shipped with complete source or that every
dependency is available. [Release file counts](preservation-media-cross-check.md#application-media)
· [Language and layered-product inventory](software-areas-and-applications.md#languages-and-development-products)

## What does the separate XL1200 disk add?

The museum verified the disk, its default Genera 8.3 world, the separate Flavors
Statice world, and the three-file Genera 8.1.1 animation chain offline. Application
behavior in this table comes from the MiSTer maintainer. The museum also booted the layered 8.3 world on the software XL1200
emulator with an 8 MW configuration, verified the Joshua grandparent result,
and recovered a new Statice bank account after restarting the emulator.
[Statice transaction and restart](../statice-persistent-object-and-database-environment.md#a-persistent-statice-account-on-the-xl1200-disk)
[Local boot procedure and observed versions](preservation-media-cross-check.md#booting-the-default-world-and-exercising-its-listener)

| Profile | Upstream evidence |
| --- | --- |
| Layered Genera 8.3 | Joshua/Jericho examples answer queries, the Statice bank example runs, the CLIM 66.3 launcher and 15 Puzzle run, and S-Colorize opens. Concordia lock service was exercised. Saving a document from Concordia remains untested. |
| Layered Genera 8.3, partial results | Illustrate 425 loads and its frame stalls. Macsyma and NS reach license prompts. S-Compositor and S-Convert are listed as untried. |
| Genera 8.1.1 animation world | The maintainer identifies S-Paint, S-Geometry, S-Dynamics, S-Render, and S-Record. The museum booted this world and reached the S-Record options-file error after login. [Local 8.1.1 result](preservation-media-cross-check.md#booting-the-animation-chain-and-starting-s-record) |

[Disk identities and extraction](preservation-media-cross-check.md#the-xl1200-disk)
· [Maintainer's product inventory](https://github.com/jakesjews/Symbolics-XL1200_MiSTer/blob/582b2993999f21af16b0eb14fa3104032c4f10ac/docs/applications.md)
· [Maintainer's application tests](https://github.com/jakesjews/Symbolics-XL1200_MiSTer/blob/582b2993999f21af16b0eb14fa3104032c4f10ac/docs/app-testing.md)

### Which font editor does the XL1200 launch?

**The Genera 8.3 fat-init world can run both editors.** At a fresh Listener, `Select Activity Font Editor` opened the modern Font Editor, and `Select Activity Bitmap Editor` opened its raster-editing counterpart. SCT already reported major version 436 for both Bitmap-Editor and Graphic-Editing. Legacy FED required an explicit load on a separate private overlay. [Editor generations and release boundaries](../fed-and-font-editor-generations.md)

1. At cold boot, `(find-package "FED")` returned a package, but `ZL:FED` had no function binding and `(sct:get-system-version "FED")` returned NIL. The Listener rejected bare `FED` as a command and `Select Activity FED` as an activity. A case-insensitive search for FED or FONT in the activity names returned only Font Editor.
2. Evaluate `(load "XL1200:>sys>unsupported>fed-sysdcl.lisp.4")`, then enter `Load System FED`. SCT found no designated released version, selected the latest, loaded `fed.ibin.1` and applied patch 1.1. It reported FED 1.1 with status `:EXPERIMENTAL`. The mounted filesystem also contains `fed.lisp.1565` and both source and binary for `patch>fed-1>fed-1-1`. The separate modern application has its own site registration and files under `>sys>bitmap-editor>`, including `font-editor.lisp.124` and `font-editor.ibin.31`. [Mounted filesystem census](preservation-media-cross-check.md#census-of-the-mounted-xl1200-filesystem)
3. Evaluate `(zl:fed)`. The legacy control panel offers Set Points, Clear Points and Flip Points above separate black-plane, gray-plane and font operations. The Listener command `Edit Font` selected the same editor. After loading, the Programs menu registry contained `Font Edit` with the form `(ZL:FED)`, and the functions `FED::FED-TOP-LEVEL` and `FED::COM-FED` were bound. The activity lookup for FED still returned NIL. Typing `2` then `x` in the legacy grid produced `X out of range: -2`.

The two runs on December 6, 2026 used independent 8 MW overlays on the read-only disk and emulator identified in the [XL1200 boot procedure](preservation-media-cross-check.md#booting-the-default-world-and-exercising-its-listener). The legacy session `xl-fed-83` ended with overlay SHA-256 `a738c7187a872f93f073eafb2526fa8a9c81fad90e59aacd4ad978fe0a57e55e`. Its reviewed 320 × 167 control-panel crop has PNG SHA-256 `a4c378fcd210aa00f4acc209d17f16fa0a93e5503ded3eb32d2decf5ac9f626e`. The modern session `xl-modern-font-83` ended with overlay SHA-256 `8e1754904ef0b3023e399b6faa9a45e8fcda9028bdc11fc1af5f156cb8640d82`. Both guests accepted Halt Machine and displayed the Continue instruction before their emulators exited with status 0. The legacy working-plane probes found one positive cell in Set mode and then two in Clear mode. Installing, writing and reopening a glyph remains untested. [Reviewed control panel](../fed-and-font-editor-generations.md#xl1200-legacy-fed-11) · [Loaded bindings and source-defined menus](../fed-and-font-editor-generations.md#xl1200-keyboard-inventory)

## Hamburg application exhibition

The University of Hamburg's Symbolics Lisp Machine Museum lists twelve entries in its *Application Software Exhibition*. Seven already had entries in this museum. Five add preservation leads: ImagCalc, Leonardo, NAOS, WIP, and SiteController. The exhibition includes university and industrial research systems as well as commercial products. Checked December 6, 2026. [Hamburg exhibition](https://www.chai.uni-hamburg.de/~moeller/symbolics-info/)

| Hamburg entry | What the exhibit identifies | Evidence in this museum |
| --- | --- | --- |
| [Macsyma](https://www.chai.uni-hamburg.de/~moeller/symbolics-info/literature/9501-NKNS-survey-jsc.ps) | Symbolic mathematics. | Stock 8.5 loaded 421.45 and reached the machine-password prompt. An algebra result remains unverified. [Macsyma dossier](../macsyma-421-symbolic-mathematics-environment.md) |
| [Scope](https://www.chai.uni-hamburg.de/~moeller/symbolics-info/scope.html) | Symbolic and numeric image processing. | No product implementation identified. The two similarly named 8.5 Help files describe Lisp variable scope. [Media cross-check](preservation-media-cross-check.md#coverage-of-the-historical-application-list) |
| [ImagCalc](https://www.chai.uni-hamburg.de/~moeller/symbolics-info/imagcalc.html) | Lynn H. Quam's SRI image-analysis environment. Its 1988 guides and illustrated interface cover multiresolution display, image operators and perspective views. | SRI identifies Image-Calc and CME as predecessors of its surviving F3D/FREEDIUS system. F3D retains named ImagCalc commands, including the histogram and X/Y slices pictured at Hamburg. The original Genera distribution is still unidentified. [SRI project history](https://github.com/SRI-CSL/f3d/blob/93285f582198bfbab33ca96ff71efda539b1bec7/README.md) · [Command descriptions](https://github.com/SRI-CSL/f3d/blob/93285f582198bfbab33ca96ff71efda539b1bec7/f3d-tk/basic-gui/ui-classes.lisp#L613-L646) |
| [Leonardo](https://www.chai.uni-hamburg.de/~moeller/symbolics-info/leonardo/leonardo-1.gif) | Symbolics GmbH marketed an integrated hardware and software graphics system under this name. The brochure identifies S-Geometry for modeling, S-Dynamics for motion, S-Render for rendering and S-Paint for raster painting. | All four names also occur in the maintainer’s account of the XL1200 animation world. The brochure supplies no release numbers. The exact software build used for the exhibit and whether it had a Leonardo-named launcher remain unknown. [XL1200 evidence](preservation-media-cross-check.md#booting-the-animation-chain-and-starting-s-record) |
| [Concordia](https://www.chai.uni-hamburg.de/~moeller/symbolics-info/concordia/concordia.html) | Structured authoring and maintenance of documentation. | Stock 8.5 loaded Concordia 444 from private media and opened the authoring frame. [Concordia dossier](../concordia-document-and-book-design.md) |
| [KEE](https://www.chai.uni-hamburg.de/~moeller/symbolics-info/kee.html) | IntelliCorp's Knowledge Engineering Environment. Hamburg preserves a slide introduction and a worked puzzle example. | Trademark reference on 8.5 media. No identified product implementation. |
| [NAOS](https://www.chai.uni-hamburg.de/~moeller/symbolics-info/naos/naos.html) | Hamburg's street-scene research system. A Genera trajectory editor supplied motion paths, a 3D viewer showed the scene, and an event recognizer interpreted it. The exhibit identifies a Symbolics 3640 for rendering. | Historical project and machine identified. The editor, viewer, and recognizer remain acquisition leads. |
| [WIP](https://www.chai.uni-hamburg.de/~moeller/symbolics-info/wip.html) | DFKI's *Wissensbasierte Informationspräsentation* (knowledge-based information presentation) project. | The authors report XL1200 and MacIvory development in Symbolics Common Lisp, CLOS and Flavors. The presentation planner ran under Genera 8.0. The graphics generator used S-Geometry and S-Render, and text realization used multiple networked Ivory boards. An installable WIP distribution remains unidentified. [Prototype implementation, §6](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/24917/1/RR_92_46.pdf#page=21) · [Presentation planner, §8](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/24916/1/RR_92_45.pdf#page=25) |
| [CL-HTTP](https://www.chai.uni-hamburg.de/~moeller/symbolics-info/symbolics-images/cl-http.gif) | Common Lisp web software illustrated by a historical screen. | The 8.5 media contain system definitions, source, and patches. Loading the server into stock 8.5 enabled a private client to retrieve the fixture twice with HTTP 200. [CL-HTTP dossier](../cl-http-and-contributed-web-systems.md) |
| [S-Products](https://www.chai.uni-hamburg.de/~moeller/symbolics-info/s-products.html) | Symbolics graphics and animation family. Hamburg names S-Paintamation, S-Paint, S-Geometry, S-Dynamics, S-Render, S-Convert, S-Record, S-Utilities and S-Composer. | Partial XL1200 evidence. The 8.1.1 animation world reported PaintAmation 8.10, S-Record 68.7, S-Compositor 12.0 and S-Convert 9.9. S-Record reached its options-file error. Hamburg's spelling *S-Composer* remains an unresolved identification. [World and startup evidence](preservation-media-cross-check.md#booting-the-animation-chain-and-starting-s-record) |
| [Plexi](https://www.chai.uni-hamburg.de/~moeller/symbolics-info/plexi/plexi.GIF) | Neural-network simulation system. The 1989 brochure shows its Network Editor and lists 3600-series, MacIvory and XL400 systems. | Product literature and a historical screen are identified. Implementation media remain open. [Brochure and inspection record](../lisp-machine-preservation-web.md#leads-for-the-genera-collection) |
| [SiteController](https://www.chai.uni-hamburg.de/~moeller/symbolics-info/AITR-1408.pdf) | Philip Greenspun's *Site Controller*, documented in MIT AI Technical Report 1408. The author describes building a Common Lisp system on a Symbolics machine to model terrain and plan earthworks. | Primary technical report only. Look for the author's system files or a preserved installation. Genera Namespace site administration is a separate facility. |

**Scope of the media check.** For the five new leads, a case-insensitive search of the 5,575 paths in `var_lib_symbolics.manifest` (SHA-256 `f33aa90042a4c0adedc3690dafcc0ea3533f1769e6df207d68754698883c53b3`) and the contents of the 1,989 `*.lisp*` and `*.system*` files in the extracted 8.5 `sys.sct` tree found no matching names. The search allowed a separator in ImagCalc and Site Controller and used whole words for Leonardo, NAOS and WIP. A separate recursive search of 11,577 mounted XL1200 pathnames also found none of the five names. Differently named modules and file contents remain open. [XL1200 census](preservation-media-cross-check.md#census-of-the-mounted-xl1200-filesystem)

## Third-party software located through other collections

CMU preserves both the original and Goodwill distributions of **Express Windows**. The latter includes an SCT system registration and an archived Symbolics compilation transcript. It is a candidate for an 8.5 compatibility test. For **SNePS**, the maintainer identifies a 3620 running Genera 7.2 or 8.0 for earlier versions, records patch development on 7.2, and reports that SNePSLOG fails on 7.2. The 2.1 distribution includes Symbolics Ginseng code. Its successful current-release test list includes Explorer I/II 6.1. Genera 8.5 compatibility remains open. Neither package has a museum guest run. [Archive identities and evidence](../lisp-machine-preservation-web.md#leads-for-the-genera-collection) · [SNePS platform record](https://www.cs.cmu.edu/afs/cs.cmu.edu/project/ai-repository/ai/areas/kr/systems/sneps/0.html)

## Which implementations are still missing?

| Product | What the museum can substantiate |
| --- | --- |
| CLOE | The 8.5 archive has the compiled documentation database. The XL1200 returned a CLOE documentation directory and one SAB file. Neither search identified the PC product implementation. |
| Plexi and Scope | No implementation identified. Both files in the promising 8.5 Help directory named `scope/` concern Lisp variable scoping. Symbolics Scope used a Pixar Image Computer. |
| Gatekeeper, Automated Reasoning Tool (ART), ICAD, KEE, Knowledge Craft, Siemens Metal | No verified implementation in the audited holdings. KEE appears in a trademark notice. The XL1200 pathname census found only unrelated document/style filenames for ART and no matches for the other names under the recorded patterns. |
| Symbolics Prolog, SmartStore, Semanticue | Trademark references on the 8.5 media. No matching product source or system declaration identified. |
| Standalone Symbolics X11 Server | Its implementation is absent from the inspected 8.5 media. The release does include CLX and remote X screen support. |

These gaps concern this collection. The historical application list covers products
sold separately by Symbolics and third parties across multiple releases. It gives
no universal roster for a production site. [Historical list cross-check](preservation-media-cross-check.md#coverage-of-the-historical-application-list)
· [CLOE media audit](../cloe-development-and-runtime-environment.md)
· [X11 product inventory](../clx-remote-x-screens-and-x-server-facilities.md)
