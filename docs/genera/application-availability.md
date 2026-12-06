---
type: Preservation Note
title: Genera application availability in the museum
description: What runs in the museum's Open Genera 8.5 world, which products have loadable media, what the separate XL1200 disk adds, and which implementations remain unidentified.
tags: [genera, open-genera, applications, preservation, xl1200]
timestamp: 2026-12-06T07:58:21-05:00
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
| Stock Zmail and Converse | Zmail sent mail to CURATOR, opened the delivered Unix mailbox after restart, and sent a threaded reply. Converse opened its conversation buffer. | [Private SMTP setup](zmail.md#private-smtp-delivery-and-reply). Automatic inbox collection, queued mail and Converse peer chat remain open. |
| Other stock activities | Terminal and Flavor Examiner open. Distribute Systems and Restore Distribution open separate specification and restoration frames. | Registration alone cannot establish a successful remote login, distribution build, or restore. File System Maintenance has neither an activity entry nor the expected Select-F binding in this world. |
| CLIM increment | Ran a researcher-written CLIM 72 frame with drawing output and an interactor. | Loaded CLIM Demo 72 and moved tile 15 through its direct puzzle entry. The general chooser trapped on NIL coordinates. Compiled the five tutorial puzzle stages, moved two tiles in stage five, and exited. Both least-squares stages plotted three input points on separate cold boots. |
| Color and Color CLIM increments | Observed the Color and Images systems loaded. Color CLIM also has CLIM 72 loaded. | A color-screen session and an Images workflow remain untested locally. Color Demo was unloaded. |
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
| Symbolics C, FORTRAN, Pascal, CL-HTTP, CLIM demos and tutorial | The application catalog identifies release files for each. The fresh stock world lacked the three language packages and the probed CL-HTTP systems. | Load the relevant system and compile a small program, serve a local request, or run a supplied demo. |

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

## Which implementations are still missing?

| Product | What the museum can substantiate |
| --- | --- |
| CLOE | The 8.5 archive has the compiled documentation database. The audit found no CLOE product implementation. |
| Plexi and Scope | No implementation identified. Both files in the promising 8.5 Help directory named `scope/` concern Lisp variable scoping. Symbolics Scope used a Pixar Image Computer. |
| Gatekeeper, Automated Reasoning Tool (ART), ICAD, KEE, Knowledge Craft, Siemens Metal | No verified implementation in the audited holdings. KEE appears in a trademark notice. The XL1200 guest filesystem has yet to be inventoried exhaustively. |
| Symbolics Prolog, SmartStore, Semanticue | Trademark references on the 8.5 media. No matching product source or system declaration identified. |
| Standalone Symbolics X11 Server | Its implementation is absent from the inspected 8.5 media. The release does include CLX and remote X screen support. |

These gaps concern this collection. The historical application list covers products
sold separately by Symbolics and third parties across multiple releases. It gives
no universal roster for a production site. [Historical list cross-check](preservation-media-cross-check.md#coverage-of-the-historical-application-list)
· [CLOE media audit](../cloe-development-and-runtime-environment.md)
· [X11 product inventory](../clx-remote-x-screens-and-x-server-facilities.md)
