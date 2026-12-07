---
type: Preservation Roadmap
title: Roadmap for running Genera applications and site services
description: Sequenced work and acceptance tests for private release media access, optional products, CLIM examples, site services, and XL1200 application recovery.
tags: [genera, open-genera, preservation, applications, networking, xl1200]
timestamp: 2026-12-07T13:19:31-05:00
---

# Roadmap for running Genera applications and site services

**Stock Open Genera 8.5 can read the purchased release, load Joshua and Jericho, and return the expected answer to the supplied grandparent inference example.** That exercises the common dependency for most optional 8.5 products. CLIM Demo can then use the same media path on the CLIM increment. The private MUSEUM primary now supports persistent namespace edits. Zmail delivery and replies work with the private SMTP peer. Converse exchanged messages and a threaded reply with the private TCP peer.

The milestones below are proposed work. The [availability guide](application-availability.md) records what already works, including the stock development tools and the locally exercised CLIM 72 frame. The [historical list cross-check](preservation-media-cross-check.md#coverage-of-the-historical-application-list) identifies products whose implementation media we still need to find.

## 1. Give one private 8.5 guest access to the release

**Verified guest media access.** The harness's `prepare-media` command stages the
verified archive, private workspace and NFSv2 userspace tools under the session.
The `roadmap-apps` preparation was checked against the separate archive by
relative path and digest for all 5,075 release files. Start with
`--application-media` on the prepared session. In the Listener evaluate these
forms one at a time.

```lisp
(zl:login "LISP-MACHINE" :host "DIS-EMB-HOST" :load-init-file nil)
(fs:set-logical-pathname-host
 "SYS" :physical-host "DIS-EMB-HOST" :rules nil :site-rules nil
 :translations (list (list "**;*.*.*" "DIS-EMB-HOST:/var/lib/symbolics/sys.sct/**/*.*")))
(list :resolved (not (null (sct:find-system-named "Joshua" nil))))
```

Stock 8.5 in `roadmap-apps`, generation 2, read character code 59 from the
versioned `site/joshua.system.~12~` and wrote and reopened `guest-test.txt` in
`/work`. The Listener returned `(:WORKSPACE "museum-media")`; the host-side
private file contained the same line. Capture `0003-step` has PNG SHA-256
`e9a72a813dca13cd5302d52cf261fff3bce019669d9d3b292fff32fc510308a7`.
Capture `0006-step` records SCT reading the Joshua translations and returning
`(:RESOLVED T)`. Retaining the distribution site's pathname rules had previously
sent this request to the unreachable `DIS-SYS-HOST`.

1. Create a separate opt-in research profile for application loading. Keep the documented stock harness as the isolated control, including its exact X and time-service checks. Stage the licensed release privately, preserve the versioned filenames and directory layout, and give the guest a separate writable workspace for generated files. Keep the release input read-only.
2. Prototype a guest-visible file service within the research network. Start with NFSv2 and mount protocol v1, which the guest implements and the historical Linux setup used. Establish the guest's system host and logical pathname translations. A host bind mount alone provides no Genera file-access path. The cluster Chaosnet gateway offers no FILE service and is unnecessary for this milestone.
3. From the Listener, resolve a versioned file through `SYS:`, read it, and compare its contents with the staged copy. Write and reopen a small test file in the workspace. Ask the System Construction Tool (SCT) to resolve the `Joshua` definition and its component pathnames. Record the first failing operation if any lookup fails.
4. In a fresh session, run `Load System Joshua`, then load `Jericho`. Run a supplied example with a known answer, such as the grandparent query. Record the loaded versions, exact inputs, and answer. Repeat from a clean guest so the result is reproducible without a manually prepared saved world.

[File-access implementation](../file-systems-and-file-service.md#genera-85-file-access-paths) · [Historical NFS setup](https://archives.loomcom.com/genera/genera-install.html) · [SCT loading](../system-construction-patches-worlds-and-distribution.md) · [Joshua and Jericho](../joshua-rule-and-inference-environment.md)

## 2. Make the shipped increments and graphical examples usable

The CLIM, Color, Color CLIM, and Who Calls increments passed private research boots. The launcher now selects these worlds with `start --world-profile`, checks increment and parent hashes, and validates the profile-specific time request. The CLI boot of Color CLIM in session `roadmap-color-clim`, generation 1, passed both X gates and confirmed time-service completion. Shutdown required forced cleanup after the known stall. Color CLIM requires both the Color parent and stock 8.5. The Who Calls increment also passed a functional lookup. Session `roadmap-who-calls`, generation 1, used `SI::MAP-OVER-CALLERS` on `SI::CHECK-WHO-CALLS-MODE-FOR-LOOKUP-MAYBE-WARN` and found the expected caller `SI::WHO-CALLS`. Capture `0001-verified-caller.png` records the Listener result `(:FOUND-WHO-CALLS T)` (PNG SHA-256 `8526e34a521162c31e161580c44c20ec0d606eddd2ee9768a055bdd3f3b9637b`, pixel SHA-256 `4db4a4e50b214d868b613e9bce2777ae46b0b7abc013c9f5f0161b71893048e0`). The private sidecar joins the two action records to the world, toolchain, and display identities. Shutdown again required forced cleanup after confirmation. [Increment identities and boot results](preservation-media-cross-check.md#what-booted-in-the-museum)

![The Who Calls increment finds SI::WHO-CALLS among callers of the tested lookup function](../assets/genera-screenshots/who-calls-verified-caller.png)

*Runtime observation. The Who Calls increment finds SI::WHO-CALLS among callers of the tested lookup function.*

| Target | Dependency and acceptance test |
| --- | --- |
| CLIM Demo 72 | Verified the compiled load and one legal 15 Puzzle move via its direct entry. The general chooser stopped on NIL sheet-position coordinates. The separately supplied test body must be loaded before the launcher's Test Suite entry can exercise it. |
| CLIM Tutorial | Compiled and loaded five puzzle stages on the CLIM increment with workspace output and `Compile-Tutorial`. Stage one moved tile 15 in both directions. Stages two through four slid two tiles, highlighted a diagonal selection without moving it, reset and exited. Stage five slid two tiles and exited. [Cold boots and reviewed stage-one frame](clim-demonstrations-and-tutorial-reimplementation-specification.md#comparing-the-first-four-tutorial-stages-on-the-clim-increment) Both least-squares versions opened and accepted three plotted points on separate cold boots. Both source stages produced the same [host-tested fit coefficients and failure states](clim-demonstrations-and-tutorial-reimplementation-specification.md#least-squares-coefficients-and-failure-state). Both compiled stages also produced [guest coefficients and NaNs for degenerate inputs](clim-demonstrations-and-tutorial-reimplementation-specification.md#native-genera-least-squares-results). Fit Curve menu dispatch and equation display still need a Genera run. |
| Hacks 440 | Private release media enabled WORM on stock 8.5 at depth 24, including counted drawing, free run, pause and prompt exit. TV-BUG hit a CLX upload error there. At depth 8 it returned on input or automatic completion and left raster damage. The remaining display test is clean motion and XOR restoration on a compatible display. [Stock X results](genera-hacks-demonstration-suite.md#tv-bug-and-worm-runtime-provenance) |
| Color Demo and Images | On Color or Color CLIM, establish a working color screen, load Color Demo, draw a known test pattern, and display a known sample through Images. Record the selected display and output. Residency of Color and Images on the ordinary display was already verified. |

[CLIM Demo and Tutorial inventory](../clim-demonstrations-and-tutorial.md) · [Images and display evidence](../images-drawing-and-visual-asset-substrates.md)

## 3. Load the layered applications from private media

These tests can proceed independently after guest media access works. Give each run its own inputs and writable output. A successful SCT load establishes residency. The last column defines the additional evidence for an application someone can use.

| Product | Additional dependency or open question | First user-visible result |
| --- | --- | --- |
| Concordia | Verified Concordia 444 loads and its authoring frame opens on stock 8.5. Use the private workspace and establish the locking service or configuration required for saving. | Author and preview a short document, save it, close it, and reopen it. Record preview and persistence separately if locking blocks the save. |
| Statice | Runtime 466.1, Server 466.2 and Browser 466 operated a [disposable DBFS store](statice-vlm-page-store.md) on stock 8.5. A temporary adapter forwarded two backing-file metadata operations during setup. The Browser selected Beta at 20 and committed a balance edit. Separate reads verified both conflict policies. On XL1200, [Complete Restore](statice-xl1200-transaction-probes.md#complete-backup-compare-and-restore-on-synthetic-tape) replaced a modified target from a private SCSI tape. | Compare reverse invalidation and recovery across separate DBFS clients. |
| Macsyma 421 | Load the supplied MACSYMA translations before the system. Stock 8.5 reaches patch 421.45. Selecting Macsyma opens its frame and requests a machine-specific product password. Upstream observed a password prompt on XL1200. | A valid product activation is needed to reach the algebra prompt and test polynomial factorization. |
| NS design tools | Basic-NS 36.35 and Schematic-NS 36.7 load. Use an 8-bit screen to reach the NS frame. Resolve the Chaos-address error in its interaction pane and verify application authorization. Gate-Array-NS, PCB-NS, and VLSI-NS each depend on Schematic. | Create and reopen a small schematic using a private library. Verify one edit in each additional tool before marking that tool usable. |

[Concordia](../concordia-document-and-book-design.md) · [Statice](../statice-persistent-object-and-database-environment.md) · [Macsyma](../macsyma-421-symbolic-mathematics-environment.md) · [NS dependencies and password machinery](../ns-electronic-design-family.md)

## 4. Configure a disposable site for networked applications

Begin with two private endpoints and synthetic identities. Give the guest a writable private namespace database, define the site, hosts, users, addresses and service mappings, and verify that the guest resolves the peer. Enable services individually. The stock world already opens Zmail, Converse, and Namespace Editor. Their empty frames are the baseline for these tests.

| Workflow | What to configure | Evidence of completion |
| --- | --- | --- |
| Namespace administration | [Prepare MUSEUM and select EXHIBIT](namespace-administration-and-editor.md#running-the-private-museum-site). | Verified CURATOR and EXHIBIT lookup and a Project edit that survived a stock guest restart. Secondary replication remains open. |
| Zmail delivery and retrieval | Use the [private SMTP peer and NFS mailboxes](zmail.md#private-smtp-delivery-and-reply). Introduce the optional Mailer when testing queued or store-and-forward delivery. | Verified direct delivery from LISP-MACHINE, explicit mailbox retrieval by CURATOR after restart, and delivery of a threaded reply to the sender. Automatic inbox collection and queued delivery remain open. |
| Converse peer chat | Configure the private MUSEUM hosts, synthetic users and TCP CONVERSE mapping, then start the tracked fixture. | QSend, the incoming answer and QReply shared one identifier. The peer recorded delivery and the guest displayed three entries. [Private exchange](../converse-direct-messages-and-notifications.md#a-private-conversation-and-reply-on-stock-85) |
| Terminal and CL-HTTP | Stock Terminal reached a synthetic private TCP peer and exchanged data under Telnet. CL-HTTP 67.91 served a synthetic page to a private client twice. | An authenticated login and remote command need an endpoint implementing those functions. [Terminal negotiation and history](../network-terminal-applications-reimplementation-specification.md#stock-genera-connected-session) Both HTTP bodies matched. Repeat durable logging and compare HEAD with GET. [Private service run](../cl-http-and-contributed-web-systems.md#serving-a-text-file-to-a-private-http-client) |
| Printing and distribution | Configure the relevant Print/PostScript systems and a private spool destination. Give Distribute Systems and Restore Distribution disposable source and destination storage. | Recover a print job at the sink. Separately distribute a tiny researcher-authored system, restore it, and compare its files. |

The existing cluster gateway could later support a Chaosnet interoperability experiment. These local tests depend on actual application endpoints, user records, and storage. A route to the gateway supplies none of those by itself. [Namespace Editor](namespace-administration-and-editor.md) · [Zmail transports](zmail.md) · [Converse peer evidence](../converse-direct-messages-and-notifications.md) · [Network services](../network-services-and-site-utilities.md) · [Hardcopy](../hardcopy-press-printing-and-plot-output.md)

## 5. Close remaining tool, platform, and media gaps

| Work item | Next decision or test |
| --- | --- |
| Symbolics C, FORTRAN, Pascal, compiler and conversion tools | Stock 8.5 compiled and ran arithmetic examples with C 440, FORTRAN 434 and Pascal 433. All three produced 42. Exercise Conversion Tools against a private sample and inspect the resulting edits. |
| Font Editor, Bitmap Editor, and Metering Interface | Color CLIM with private application media opens all three frames. Load Graphic-Editing before Bitmap-Editor for the raster editors, or load Metering for the measurement interface. Graphic-Editor also opens after the raster systems load. Stipple Editor breaks during sample redisplay. Create and edit a synthetic glyph or bitmap in a private session. Meter a small known function and inspect the report. On the XL1200 8.3 fat-init world the modern 436 activities open at boot and the unsupported legacy FED 1.1 runs after loading its declaration and system. The legacy grid edit and signed argument are verified. Test Save Char, Write File and reopening an expendable glyph separately on each overlay. [Entries and controls](../fed-and-font-editor-generations.md#xl1200-legacy-fed-11) |
| File System Maintenance and FEP-Tape | The usual Select-F entry is absent and the FEP-Tape activity failed selection on stock 8.5. Establish a compatible world and backing device or filesystem before testing maintenance on disposable media. The 8.5 VLM release excludes LMFS. |
| XL1200 hardware profile | Booted the verified padded disk with an 8 MW configuration and a private overlay. Verified display, keyboard input, and the resident 8.3 Joshua grandparent example. Verified the Statice bank tutorial persisted a new account across two cold boots of the same overlay. Reproduce the Illustrate frame stall. Booted the separate 8.1.1 animation chain. S-Record 68.7 opens a frame but needs its options file on an unavailable file host. Resolve the file and test S-Graphics and S-Utilities in their respective worlds. |
| Patched XLIB world and VLM shutdown | The patched world reaches the main X client but misses a modifier-map marker. Verify its guest-side behavior and define a profile-specific acceptance test before calling it interactive. Track the historical VLM's confirmed cleanup stall and forced termination independently of application success. |
| Unidentified products | Keep a provenance and media search open for CLOE implementation media, Plexi, Scope, Gatekeeper, ART, ICAD, KEE, Knowledge Craft, Siemens Metal, and the other gaps in the availability guide. Require identifiable product files or world evidence before scheduling load tests. |

[Application and utility inventory](software-areas-and-applications.md) · [XL1200 disk and VLM findings](preservation-media-cross-check.md) · [Harness behavior and shutdown](genera-computer-use-harness.md) · [Missing implementations](application-availability.md#which-implementations-are-still-missing)

The [Hamburg exhibition cross-check](application-availability.md#hamburg-application-exhibition) adds five media searches to this milestone: ImagCalc, Leonardo, NAOS, WIP, and SiteController. Record a release-specific distribution, system definition, or installed-world identity before adding a load test.

## Recording a completed milestone

Update the availability guide and the relevant product dossier with the exact release, world and parents, loaded system versions, fixture configuration, ordered operation, observed result, and shutdown status. For visible Genera behavior use the museum harness and retain the session and capture provenance. Keep licensed media, generated objects, databases, and raw captures in ignored private storage. When a step stalls, record the last successful operation and the outstanding dependency so the next run can start from verified evidence. [Runtime evidence requirements](genera-computer-use-harness.md) · [Screenshot publication review](../screenshot-publication-rights-review.md)
