# Curated Genera runtime screenshots

The [newly enabled applications](#newly-enabled-applications) section records sixteen crops from December 6, including two from the separate XL1200 emulator.

The original collection contains thirty-six narrowly selected screen captures used to document
visible application behavior in the museum's Genera 8.5 world, plus ten short
runtime animations assembled from ordered captures within one coherent session. Thirty-three stills are exact
byte-for-byte copies of captures produced by the Xvfb computer-use harness. The two
Hardcopy images and the CLIM frame are documented crops of raw captures. The licensed
world, raw sessions, JSON sidecars, logs, and all other captures remain untracked.

## Rights basis and scope

These thirty-six images were reviewed on 2026-07-18, 2026-07-19, 2026-07-26, and 2026-12-06
for their specific uses in the linked museum articles and specifications. They
reproduce sparse,
predominantly functional application screens in
direct support of nonprofit historical criticism, comment, scholarship, and runtime
verification. The repository-wide
[screenshot publication rights review](../../screenshot-publication-rights-review.md)
records the capture-specific analysis and publication policy. The project relies on
the case-specific fair-use analysis in
[17 U.S.C. section 107](https://www.copyright.gov/title17/92chap1.html#107): the
documentary purpose is different from operating the software, the visible material is
largely functional, only the states needed to substantiate the discussion are shown,
and the images cannot substitute for Genera, its source, its documentation, or a
software license. The Copyright Office's
[Compendium section 721.10](https://copyright.gov/comp3/chap700/ch700-literary-works.pdf)
also distinguishes copyrightable screen expression from purely functional elements,
layouts, blank forms, and de minimis menu screens.

This is a preservation-project assessment, not legal advice, a declaration that the
screens are in the public domain, or permission to publish arbitrary Genera output.
It does not cover a bulk screenshot gallery, full Help or manual text, source listings,
fonts, pictures, worlds, or any other licensed material.

The archive's `og2/NOTICE.TEXT;119` (5,387 bytes; SHA-256
`79c3d4053e3c6e1a5fe4f4640a2344c657513dfc82649b9393bf63c97780d256`)
asserts proprietary rights and refers to a separate written license agreement; that
agreement is not present in the inspected archive. The captures are therefore not
represented as vendor-authorized redistribution. They are included only under the
limited fair-use rationale above. Genera and Symbolics names and marks belong to
their respective owners, and this project is not affiliated with or endorsed by
Symbolics.

**Project-license exclusion:** no license covering the repository's original code or
prose is extended to these third-party screen displays. Downstream users receive no
additional permission from this project beyond rights they may independently have
under applicable law.

## Approved specification uses

- The [linear Genera working-session tour](../../tour/genera/guided-session.md),
  [orientation](../../tour/genera/orientation.md), and
  [application atlas](../../tour/genera/applications.md) may use the reviewed
  stills and ten animations cataloged below. These uses are limited to teaching
  the exact visible Listener, System Menu, Zmacs, Help, buffer-presentation,
  character-style, Document Examiner, Presentation Inspector, Frame-Up, Debugger,
  Accepting Values, compiler, communications, and administration states beside
  substantive release-bounded explanation. Each GIF retains actual ordered
  action-boundary states from one Genera 8.5 interaction. Presentation Inspector and
  Frame-Up remain still images because their earlier endpoint alternations did not
  record a coherent interaction.

For these animations specifically, the purpose is nonprofit instruction and
criticism of verified gestures, activity selections, and context changes; the
displayed material is predominantly functional; only action-boundary frames needed
to make each interaction legible are retained; and the inert loops cannot select
an activity, operate Genera, or substitute for the world, source, documentation,
fonts, or a license. Those four factors support the same limited fair-use conclusion
as the source stills. `scripts/build-tour-animations.sh` verifies the reviewed GIF
digests and frame counts without rebuilding them from unrelated tracked stills.

- [`zmacs-character-style-prompt.png`](zmacs-character-style-prompt.png) is embedded
  only in [Inks, faces, and character styles in Symbolics
  Genera](../../genera/inks-faces-and-character-styles.md). Its use is limited to
  the visible Zmacs buffer, test text, mode line, and live `Change style of character
  to [default NIL.NIL.NIL]:` prompt reviewed on 2026-07-26. It does not establish
  every completion, menu, device-font mapping, successful mutation, persistence
  path, source-to-world identity, exact font identity, or general Genera appearance.

- [`dynamic-lisp-listener-multiple-values.png`](dynamic-lisp-listener-multiple-values.png)
  is also embedded in the [Lisp Listeners and editable input reimplementation
  specification](../../lisp-listeners-reimplementation-specification.md). Its use
  there is limited to the Dynamic Lisp Listener's visible interactor, scrolling,
  prompt, cursor, who-line, and value-line ordering reviewed on 2026-07-19; the
  startup notice remains incidental context and the image is not a generic Genera
  illustration.
- [`debugger-dynamic-choices.png`](debugger-dynamic-choices.png) is also embedded in
  [Ragged window borders in Symbolics Genera](../../genera/ragged-window-borders.md).
  Its additional use is limited to the visible top ragged edge, straight side edges,
  left and bottom scroll margins, and bottom label surrounding the synthetic
  Debugger/Listener state reviewed on 2026-07-18 and re-reviewed on 2026-07-26. The
  image does not establish an active side-ragged state, the loaded source identity,
  every viewport transition, or general Genera appearance.
- [`system-menu.png`](system-menu.png) is also embedded in the [program selection,
  activities, and window management reimplementation
  specification](../../program-selection-activities-and-window-management-reimplementation-specification.md).
  Its use there is limited to the live Genera 8.5 popup's visible three-column
  organization, labels, highlighted **Refresh** item, pointer documentation, border,
  drop shadow, and surrounding screen relationship reviewed on 2026-07-19. It does
  not prove target-window, registry, callback, destructive-operation, or saved-layout
  state; the startup notice remains incidental context, and the image is not a generic
  Genera illustration.
- [`system-menu.png`](system-menu.png) is also embedded in the [CADR and Genera
  interface style guide](../../cadr-and-genera-interface-style-guide.md). Its use
  there is limited to criticism and implementation guidance about the visible title,
  columns, type hierarchy, current-item outline, border, hard lower-right shadow,
  framed Listener, scrollbar, label, and bottom status relationship reviewed on
  2026-07-26. It is not a decorative design asset and does not establish hidden menu
  behavior, exact unmeasured dimensions, or general Genera appearance.
- [`accepting-values-gc-options.png`](accepting-values-gc-options.png) is also
  embedded in the [CADR and Genera interface style
  guide](../../cadr-and-genera-interface-style-guide.md). Its use there is limited
  to criticism and implementation guidance about the visible textual grouping,
  indentation, inline alternatives, bold current choices, italic constraints,
  printed action presentations, and bottom pointer documentation reviewed on
  2026-07-26. Its volatile values are not treated as release defaults or
  configuration advice, and it is not a decorative form template.
- [`screen-editor-menu.png`](screen-editor-menu.png) and
  [`frame-up-split-layout.png`](frame-up-split-layout.png) are also embedded in the
  [Screen Editor and Frame-Up layout design reimplementation
  specification](../../screen-editor-and-frame-up-layout-design-reimplementation-specification.md).
  Their use there is limited respectively to the visible Genera 8.5 operation menu
  and the researcher-created two-display-pane Frame-Up model, command transcript,
  and four-region application layout reviewed on 2026-07-19. They do not establish
  hidden handler contents, mutation, Undo, generated code, Preview, or general pixel
  identity; startup/debugger text remains incidental context.
- [`emergency-break-arithmetic-evaluation.png`](emergency-break-arithmetic-evaluation.png)
  is also embedded in the [Emergency Break and degraded interaction paths
  reimplementation
  specification](../../emergency-break-and-degraded-interaction-paths-reimplementation-specification.md).
  Its use there is limited to the Genera 8.5 cold-load client's sparse functional
  display, the explicit Emergency Break/breakpoint identity, the researcher-entered
  `(+ 40 2)` form and `42` result, and the independent 1024-by-768 client geometry
  reviewed on 2026-07-19. It does not establish every entry gesture, editor key,
  nested-debugger state, recovery branch, or screen-save transition, and it is not a
  generic Genera illustration.
- [`zmacs-editor-menu.png`](zmacs-editor-menu.png),
  [`zmacs-help-dispatcher.png`](zmacs-help-dispatcher.png),
  and [`zmacs-two-window-layout.png`](zmacs-two-window-layout.png)
  are also embedded in the [EINE, ZWEI, and Zmacs editor-family
  reimplementation
  specification](../../eine-zwei-and-zmacs-editor-family-reimplementation-specification.md).
  Their use there is limited to the visible fifteen-action Editor menu, one
  functional Help-dispatcher state, and two-pane relationship reviewed on
  2026-07-19. They do not establish hidden
  comtabs or translator ownership, command effects, source-to-world identity,
  exact fonts, timing, or general Genera pixel identity; startup text is
  incidental context.
- [`zmacs-help-dispatcher.png`](zmacs-help-dispatcher.png) and
  [`document-examiner-initial.png`](document-examiner-initial.png) are separately
  approved for the [D07 Help, self-documentation, and Document Examiner
  reimplementation
  specification](../../help-self-documentation-and-document-examiner-reimplementation-specification.md).
  Their use there is limited to the one-line Genera Zmacs dispatcher and the
  1200-by-900 Standard Document Examiner arrangement, populated Current Candidates,
  empty Bookmarks, Commands interactor, and eight menu-item positions reviewed on
  2026-07-19. They do not establish physical F12 identity, leaf/gesture effects,
  boxed menu cells, the 950-pixel threshold, Small layout, pop-up Help, optional
  commands, licensed documentation content, or general Genera appearance.
- [`zmacs-edit-buffers-marked-delete.png`](zmacs-edit-buffers-marked-delete.png)
  is approved for the [directory, difference, and buffer editors
  reimplementation
  specification](../../directory-difference-and-buffer-editors-reimplementation-specification.md).
  Its use is limited to the true Genera 8.5 Edit Buffers heading, action column,
  buffer row, read-only mode line, and visible result of lowercase `d` reviewed
  on 2026-07-19. It does not prove command dispatch beyond the recorded action,
  deletion execution, `Abort` semantics, List Buffers presentation behavior,
  Dired behavior, or source-to-world identity.
- [`zmail-reader-empty.png`](zmail-reader-empty.png) and
  [`zmacs-text-mail-template.png`](zmacs-text-mail-template.png) are approved for
  the [D08 ZMail and mail composition reimplementation
  specification](../../zmail-and-mail-composition-reimplementation-specification.md).
  The first use is limited to the visible empty summary/message arrangement,
  20-cell main menu, and three short operational hints after local login. The
  second is limited to the blank To/Subject template, body separator, and Text
  Mail mode line that distinguish Zmacs composition from the reader; the residual
  Zmail/dither region at right is incidental and does not specify a complete
  application-frame geometry. Neither image establishes internal pane identity,
  pointer or presentation dispatch, collection contents, draft ownership, command
  effects, service configuration, background/load ordering, save or transport
  success, source-to-world identity, exact fonts, or general Genera pixel identity.
- [`converse-empty.png`](converse-empty.png) and
  [`notifications-synthetic-record.png`](notifications-synthetic-record.png) are
  approved for the [D09 Converse, direct messages, and Notifications
  reimplementation
  specification](../../converse-direct-messages-and-notifications-reimplementation-specification.md)
  and [historical evidence
  dossier](../../converse-direct-messages-and-notifications.md).
  Their use is limited to the blank Converse entry form and structural layout, and
  the separate Notifications viewer containing one researcher-authored retained
  record, reviewed on 2026-07-19. They do not establish message delivery, reply or
  peer behavior, command dispatch beyond the action log, notification ordering or
  timing, source-to-world identity, exact fonts, or general Genera pixel identity.
- [`terminal-disconnected.png`](terminal-disconnected.png) is approved for the
  [D10 network terminal applications reimplementation
  specification](../../network-terminal-applications-reimplementation-specification.md)
  and [historical dossier](../../network-terminal-applications.md), and normative
  [System 452.1 Terminal
  companion](../../genera/terminal-bindings-protocols-and-simulators.md). Its use is
  limited to the live `Connect: (the name of a host)` prompt, initial `Terminal 1`
  label, blank terminal surface, left scrollbar, who-line and relative geometry
  reviewed on 2026-07-19. It does not establish completion choices, connection,
  negotiation, command dispatch, scrollback, simulators, source-to-world identity,
  exact fonts, or general Genera pixel identity.

## Source sessions

### Zmacs session

| Field | Recorded value |
| --- | --- |
| Session | `zmacs-research`, generation 1 |
| Run interval | 2026-07-18 00:08:49 through 00:32:25 EDT |
| Licensed archive | `opengenera2.tar.bz2`, 206,213,430 bytes; SHA-256 `89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e` |
| Base and private world | `Genera-8-5.vlod`, 54,804,480 bytes; SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` at start and stop |
| VLM and debugger | VLM SHA-256 `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`; debugger SHA-256 `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| Harness | execution-time Python source SHA-256 `bc9276ac766913bc15018dd334a2a2704ae5a926e1fcbc30ccfcff08af8cb48a` |
| Toolchain | `manifest.scm` SHA-256 `3adae999bbe420182f22adc2499fcc82449a46eaf580a362de9c0e718fa6b37d`; Guix revision `230aa373f315f247852ee07dff34146e9b480aec` |
| Selected client | `Genera on DIS-LOCAL-HOST`, XID 4194310, 1200 by 900 pixels at client position `(72,55)` |
| Isolation | Separate user, mount, network, PID, IPC, and hostname namespaces; no external route or guest-visible host file service; MIT-SHM live-verified absent |
| Complete action log | 74 records: 37 intents and 37 linked outcomes; 35,050 bytes; SHA-256 `8f7ca2510a6f3cc74ee6d72cdd3b3fd875de2df48075e330993b5507a655d721` |
| Final run record | 22,655 bytes; SHA-256 `7a372b6985f81cf2ad713dc89037177e0d411f266f4c3d17125838844284391a` |

### Character-style prompt session

| Field | Recorded value |
| --- | --- |
| Session | `ink-face-20260726`, generation 1 |
| Run interval | 2026-07-26 07:25:57 through 07:30:39 EDT |
| Licensed archive | `opengenera2.tar.bz2`, 206,213,430 bytes; SHA-256 `89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e` |
| Base and private world | `Genera-8-5.vlod`, 54,804,480 bytes; SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` at start and stop |
| VLM and debugger | VLM SHA-256 `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`; debugger SHA-256 `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| Compatibility and configuration at execution | `ifconfig-bypass.so` `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7`; `x-compat.so` `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1`; RFC 868 responder `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb`; configuration `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086` |
| Harness | execution-time Python source SHA-256 `c47ca320afb058d802ebd469fd9183e60ce5106eea15044295e98412700a5fcc`; shell entrypoint `e10d07a1c745d37044f1a97903455d334d6dcdb0c1d0e6854598e10fab24fa05` |
| Toolchain | `manifest.scm` SHA-256 `3adae999bbe420182f22adc2499fcc82449a46eaf580a362de9c0e718fa6b37d`; Guix revision `230aa373f315f247852ee07dff34146e9b480aec` |
| Selected client | `Genera on DIS-LOCAL-HOST`, XID 4194310, 1200 by 900 pixels at client position `(72,55)` |
| Isolation | Separate user, mount, network, PID, IPC, and hostname namespaces; no external route or guest-visible host file service; MIT-SHM and the reserved relay-extension name live-verified absent; both exact X relay substitutions and the one-shot RFC 868 reply observed |
| Complete action log | 18 records: nine intents and nine linked successful dispatch outcomes; 9,184 bytes; SHA-256 `10ca9183792ce2930cf59261d454040e4bf1031caf8509bc38281b4a61b563d3` |
| Selected-capture sidecar | `0004-change-typein-style-mod2.json`, 13,723 bytes; SHA-256 `1c58bda1943b5987096b76da4537fd669cb3b19be91e9128ea9ef1710bdce3bd` |
| Final run record | 25,777 bytes; SHA-256 `32a4ec00b82dbd0de5ead349842ccabc173c35beaa4be2bd2fc5d002dbc948c8` |

The ordered interaction selected Zmacs, inserted the researcher-authored line
`Plain text, then styled text`, recorded one semantic key probe that Zmacs reported
as undefined, and then dispatched `Control` plus the X `mod2` path and `J`. The
selected capture is the resulting style prompt. This proves that visible prompt in
this world; it does not prove that the host chord is a portable physical-keyboard
recipe or that later exploratory input changed a style successfully.

### Edit Buffers session

| Field | Recorded value |
| --- | --- |
| Session | `d06-edit-buffers-genera-20260719`, generation 1 |
| Run interval | 2026-07-19 12:30:11 through 12:32:01 EDT |
| Licensed archive | `opengenera2.tar.bz2`, 206,213,430 bytes; SHA-256 `89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e` |
| Base and private world | `Genera-8-5.vlod`, 54,804,480 bytes; SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` at start and stop |
| VLM and debugger | VLM SHA-256 `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`; debugger SHA-256 `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| Compatibility and configuration at execution | `ifconfig-bypass.so` `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7`; `x-compat.so` `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1`; RFC 868 responder `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb`; configuration `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086` |
| Harness | execution-time Python source SHA-256 `c47ca320afb058d802ebd469fd9183e60ce5106eea15044295e98412700a5fcc`; shell entrypoint `e10d07a1c745d37044f1a97903455d334d6dcdb0c1d0e6854598e10fab24fa05`; namespace helper `17a3e297930eef45a6f59a349f92ec1f6dc99b2c4d5caa2392dc0521636af01c`; VLM helper `cbf9ee0520b4892325266ed17afba8f1b663e7d266fea6d80de9cf98de17d2f8` |
| Toolchain | `manifest.scm` SHA-256 `3adae999bbe420182f22adc2499fcc82449a46eaf580a362de9c0e718fa6b37d`; Guix revision `230aa373f315f247852ee07dff34146e9b480aec` |
| Selected client | `Genera on DIS-LOCAL-HOST`, XID 4194310, 1200 by 900 pixels at client position `(72,55)` |
| Isolation | Separate user, mount, network, PID, IPC, and hostname namespaces; no external route or guest-visible host file service; MIT-SHM and the reserved relay-extension name live-verified absent; both exact X relay substitutions and the one-shot RFC 868 reply observed |
| Complete action log | 26 records: 13 intents and 13 linked outcomes; 13,240 bytes; SHA-256 `a6e95256eb5f29113b39c6a95954246d4d63785c3a700d8591b31947eda89fe5` |
| Selected-capture sidecar | `0004-edit-buffers-delete-mark.json`, 13,753 bytes; SHA-256 `4ec46072af80c0f2b048c7e73a449bd4ea6076f8aac8ed6b575b30262be48016` |
| Final run record | 26,188 bytes; SHA-256 `cd12c4a5b93b628835df86af5eef3c511c93fbbb205a955a401d19134a61f48b` |

The ordered input was deliberately explicit. `Select E` entered Zmacs. The harness
then recorded `keydown Control_L`, `keydown x`, `keyup x`, `keyup Control_L`,
followed by `keydown Control_L`, `keydown Shift_L`, `keydown b`, `keyup b`,
`keyup Shift_L`, and `keyup Control_L`. The resulting screen identified
`Zmacs (Edit Buffers) *Edit-Buffers-1* (RO)`, which distinguishes this true
`Control-X Control-Shift-B` application from the earlier List Buffers capture.
Lowercase `d` then put `D` in the row's action column. A later dispatch of the
harness's `abort` alias did not leave this mode and therefore supports no claim
about Edit Buffers' Abort command; that later frame remains local.

### Core applications session

| Field | Recorded value |
| --- | --- |
| Session | `core-dossiers-20260718`, generation 1 |
| Run interval | 2026-07-18 03:59:21 through 04:08:08 EDT |
| Licensed archive | `opengenera2.tar.bz2`, 206,213,430 bytes; SHA-256 `89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e` |
| Base and private world | `Genera-8-5.vlod`, 54,804,480 bytes; SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` at start and stop |
| VLM and debugger | VLM SHA-256 `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`; debugger SHA-256 `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| Harness | execution-time Python source SHA-256 `bc9276ac766913bc15018dd334a2a2704ae5a926e1fcbc30ccfcff08af8cb48a`; shell entrypoint SHA-256 `e10d07a1c745d37044f1a97903455d334d6dcdb0c1d0e6854598e10fab24fa05` |
| Toolchain | `manifest.scm` SHA-256 `3adae999bbe420182f22adc2499fcc82449a46eaf580a362de9c0e718fa6b37d`; Guix revision `230aa373f315f247852ee07dff34146e9b480aec` |
| Selected client | `Genera on DIS-LOCAL-HOST`, XID 4194310, 1200 by 900 pixels at client position `(72,55)` |
| Isolation | Separate user, mount, network, PID, IPC, and hostname namespaces; no external route or guest-visible host file service; MIT-SHM live-verified absent |
| Complete action log | 66 records: 33 intents and 33 linked outcomes; 31,489 bytes; SHA-256 `02df861d873714eb7f75e4fe450d65ec4c965cc407717f0725e1e49e34bb3565` |
| Final run record | 25,569 bytes; SHA-256 `03f497f39e3afc2d34916f6ab817a6664cde14a32224031bf52f90443ea94810` |

### Frame-Up session

| Field | Recorded value |
| --- | --- |
| Session | `layout-tools-20260718`, generation 1 |
| Run interval | 2026-07-18 04:45:37 through 04:54:45 EDT |
| Licensed archive | `opengenera2.tar.bz2`, 206,213,430 bytes; SHA-256 `89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e` |
| Base and private world | `Genera-8-5.vlod`, 54,804,480 bytes; SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` at start and stop |
| VLM and debugger | VLM SHA-256 `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`; debugger SHA-256 `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| Harness | execution-time Python source SHA-256 `bc9276ac766913bc15018dd334a2a2704ae5a926e1fcbc30ccfcff08af8cb48a`; shell entrypoint SHA-256 `e10d07a1c745d37044f1a97903455d334d6dcdb0c1d0e6854598e10fab24fa05` |
| Toolchain | `manifest.scm` SHA-256 `3adae999bbe420182f22adc2499fcc82449a46eaf580a362de9c0e718fa6b37d`; Guix revision `230aa373f315f247852ee07dff34146e9b480aec` |
| Selected client | `Genera on DIS-LOCAL-HOST`, XID 4194310, 1200 by 900 pixels at client position `(72,55)` |
| Isolation | Separate user, mount, network, PID, IPC, and hostname namespaces; no external route or guest-visible host file service; MIT-SHM live-verified absent |
| Complete action log | 28 records; 13,301 bytes; SHA-256 `0e8cc59f1dda23f0f34484911ade97928b986c55dcbdd54f4d79507e85a42e24` |
| Final run record | 25,545 bytes; SHA-256 `90171c2f3881211b699160ccf43a11010fef820111ca549635496ce252536956` |

The ordered interaction was: invoke Frame-Up with `Select Q`; capture its default
one-pane model; make one exploratory Left click in the pane with no resulting layout
change; open the generic right-button Operation menu, then dismiss it without a
selection; choose **Split Pane** from Frame-Up's command menu; select the printed
`PANE-1` presentation; complete `Horizontally`; capture the resulting two-pane model;
choose **Done**; verify return to the prior Listener; and stop the private session.
The selected image is the one successful layout result, not the exploratory sequence.

### Debugger and Screen Editor session

| Field | Recorded value |
| --- | --- |
| Session | `debuggers-d12-genera-20260718`, generation 2 |
| Run interval | 2026-07-18 04:55:22 through 05:18:00 EDT |
| Licensed archive and world | `opengenera2.tar.bz2`, 206,213,430 bytes, SHA-256 `89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e`; base and private `Genera-8-5.vlod`, 54,804,480 bytes, SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` at start and stop |
| Harness and isolation | Python harness SHA-256 `bc9276ac766913bc15018dd334a2a2704ae5a926e1fcbc30ccfcff08af8cb48a`; the same separate user, mount, network, PID, IPC, and hostname namespaces and route-free network boundary described above |
| Complete action log | 80 records; 41,352 bytes; SHA-256 `c865f298f1710ffd67237ed52a6a7abd8fc72dba38e37a6b8387483e09b96386` |
| Final run record | 22,969 bytes; SHA-256 `e83a9a7896b44b028d115f0da452b35f38d841bfeead1b805439814984688e03` |

The ordered interaction deliberately signaled project-owned errors, exercised the
ordinary Debugger and Display Debugger, evaluated and navigated only synthetic stack
content, recovered to the Listener, opened the live System Menu, entered Screen Editor,
inspected its fixed operation menu, exited without changing geometry, and initiated
shutdown. Only the three minimal functional states selected below are published.

### Document Examiner session

| Field | Recorded value |
| --- | --- |
| Session | `d06-d07-genera-20260718`, generation 3 |
| Run interval | 2026-07-18 05:36:27 through 05:38:54 EDT |
| Licensed archive and world | Same identified archive and byte-identical 54,804,480-byte `Genera-8-5.vlod` base/private world as above |
| Harness and isolation | Same pinned harness and namespace boundary as above |
| Complete action log | 8 records; 3,905 bytes; SHA-256 `e2a4fc8c15f9f108245f20bb8604767e4789ae9874b6afeec3de751894aa0eb9` |
| Final run record | 25,592 bytes; SHA-256 `75ab0372da63728ffeaad0d08aa4ac65e639485d7478eb8f9740485e9d09a83c` |

The ordered interaction invoked Document Examiner with `Select D`, captured its
initial command-oriented frame, invoked computed Help and a completion prompt for
analysis, dismissed them, and initiated shutdown. The richer Help and candidate-list
screens remain ignored; only the sparse initial application frame is published.

### Flavor Examiner and CLOS session

| Field | Recorded value |
| --- | --- |
| Session | `flavors-d16-genera-20260718`, generation 1 |
| Run interval | 2026-07-18 05:39:23 through 05:42:11 EDT |
| Licensed archive and world | Same identified archive and byte-identical 54,804,480-byte `Genera-8-5.vlod` base/private world as above |
| Harness and isolation | Same pinned harness and namespace boundary as above |
| Complete action log | 12 records; 5,953 bytes; SHA-256 `e40e7fb78ca413c69a5b40ac19af160f5cc51fd47e74bb211b1873a4496e35ce` |
| Final run record | 25,689 bytes; SHA-256 `8d9815ad729e1dd6e92c71eed80238a0b5786deb6dc897ee8116780da90b2901` |

The ordered interaction selected the Flavor Examiner; displayed components, instance
variables, and functions for `DW:PROGRAM-FRAME`; observed its three-result history
rotation; returned to a Listener; and used the command processor's distinct CLOS
superclass command on `CLOS:STANDARD-OBJECT`. No definition was edited or dumped.

### Trace, Stepper, and call-analysis session

| Field | Recorded value |
| --- | --- |
| Session | `d13-analysis-genera-20260718`, generation 1 |
| Run interval | 2026-07-18 05:18:42 through 05:35:21 EDT |
| Licensed archive and world | Same identified archive and byte-identical 54,804,480-byte `Genera-8-5.vlod` base/private world as above |
| Harness and isolation | Same pinned harness and namespace boundary as above |
| Complete action log | 70 records; 33,665 bytes; SHA-256 `baa9b2806a8fa1adb3add0aac399c4112d99e0f4f316ad5bf665456dc2b133db` |
| Final run record | 25,715 bytes; SHA-256 `0dd0b4de5446bdc6dc29c5289e967106ff761151a15f84694f2deb4f5d8742f3` |

The ordered interaction inspected the initially empty breakpoint and mode-trace
tables; defined small project-owned caller/callee functions; traced and called them;
entered the Stepper; inspected its live one-line operation summary; exited; exercised
call analysis and breakpoint setup/removal; removed the trace; and initiated shutdown.
The selected frame shows the synthetic trace/Stepper state rather than installed prose.

### Zmail and Zwei Mail-mode session

| Field | Recorded value |
| --- | --- |
| Session | `zmail-d08-genera-20260718`, generation 1 |
| Run interval | 2026-07-18 05:45:15 through 05:58:11 EDT |
| Licensed archive and world | Same identified archive and byte-identical 54,804,480-byte `Genera-8-5.vlod` base/private world as above |
| Harness and isolation | Same pinned harness and namespace boundary as above |
| Complete action log | 46 records; 22,038 bytes; SHA-256 `2a65002bf6dcf12b12fb5e364b8aeca652f90b83b1270677687c7c5c3785db72` |
| Final run record | 25,641 bytes; SHA-256 `70612937b74496027fb1981586dbd11dd8651fd786fdedd394d20a158c94747c` |

The ordered interaction selected Zmail; completed a local `LISP-MACHINE` login
without entering mail credentials or reading mail; inspected the empty reader and
its functional menus; attempted integrated composition until the unavailable
`DIS-SYS-HOST` file service established the site boundary; returned to Zmail;
entered the distinct Zmacs Text Mail mode; left the blank draft without a recipient
or body; and initiated shutdown. Only the empty reader and blank composition
template are published.

### Presentation Inspector session

| Field | Recorded value |
| --- | --- |
| Session | `d11-presentation-inspector-20260718`, generation 2 |
| Run interval | 2026-07-18 06:16:01 through 06:27:04 EDT |
| Licensed archive and world | Same identified archive and byte-identical 54,804,480-byte `Genera-8-5.vlod` base/private world as above |
| Harness and isolation | Same pinned harness and namespace boundary as above |
| Complete action log | 80 records; 38,236 bytes; SHA-256 `407e6b7484790c0a4f04876b12292d5794f5ca0400b6bbc364b5b2f3a3052227` |
| Final run record | 25,887 bytes; SHA-256 `057f7c25ff0782b21ac57014ffb813141b77d0dd190dd9cb67be27218d6c315a` |

The ordered interaction evaluated the researcher-entered values `42` and
`:MUSEUM-PROBE`; opened the Presentation Debugging menu over the integer; invoked
the Presentation Inspector; exercised context, hierarchy, handler, applicability,
and `Detailed` reports; switched to and recovered the processless frame through the
System Menu; exited to verify buffered Listener input; and initiated shutdown. The
selected images show the initial synthetic-object inspection and one functional
handler-analysis page, not installed Help or a general handler database extract.

### Converse and Notifications session

| Field | Recorded value |
| --- | --- |
| Session | `d09-converse-notifications-genera-20260718`, generation 2 |
| Run interval | 2026-07-18 06:39:03 through 06:42:39 EDT |
| Licensed archive and world | `opengenera2.tar.bz2`, 206,213,430 bytes, SHA-256 `89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e`; base/private `Genera-8-5.vlod`, 54,804,480 bytes, SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` at start and stop |
| VLM and debugger | VLM 1,533,760 bytes, execution SHA-256 `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`; debugger 346,880 bytes, SHA-256 `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| Compatibility binaries and configuration | ifconfig preload 15,248 bytes, execution SHA-256 `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7`; X preload 21,280 bytes, execution SHA-256 `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1`; private `.VLM` 285 bytes, execution SHA-256 `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086` |
| Harness sources | Python harness SHA-256 `bc9276ac766913bc15018dd334a2a2704ae5a926e1fcbc30ccfcff08af8cb48a`; Guix shell entrypoint `e10d07a1c745d37044f1a97903455d334d6dcdb0c1d0e6854598e10fab24fa05`; namespace helper `17a3e297930eef45a6f59a349f92ec1f6dc99b2c4d5caa2392dc0521636af01c`; VLM helper `cbf9ee0520b4892325266ed17afba8f1b663e7d266fea6d80de9cf98de17d2f8` |
| Preload and responder sources | ifconfig source SHA-256 `a4d126dbb6fd6f4903835bbb41c39652cfc53c91e942267dc9166c1c938c36e7`; X-compatibility source `4db1dee8e71d5ddc5cfd8289ecc3607738370ac97f856853786cfe713e94e392`; RFC 868 source/private/execution hash `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb` |
| Toolchain | Guix manifest SHA-256 `3adae999bbe420182f22adc2499fcc82449a46eaf580a362de9c0e718fa6b37d`; Guix channel commit `230aa373f315f247852ee07dff34146e9b480aec`; Python 3.11.14, Bubblewrap 0.11.0, Xorg server 21.1.21, GCC 15.2.0, ImageMagick 6.9.13-5 |
| Sandbox and network | Bubblewrap separate user, mount, network, PID, IPC, and hostname namespaces; read-only Guix store/helpers/private X socket; writable private runtime; host root/session metadata/unrelated sockets hidden; route-free `tun0` at guest `10.0.0.2/24` and host `10.0.0.1/24`; no default/external route or host file service |
| X server and relay proof | Xvfb launched with MIT-SHM disabled and live-verified absent; replacement extension live-verified absent; the exact eight-byte GrabServer/GetModifierMapping relay substitution and exact 148-byte SetModifierMapping relay substitution were both observed before `running`; nonmatching writes remained delegated byte-for-byte |
| RFC 868 proof | One raw-Ethernet request/reply; evidence SHA-256 `dfda6dea0f6b27fed3ad07ef600e6ff27ee07f71644bed22052538ad78122e3f`; completion SHA-256 `8838c53eec5e8b5e895961b8b398da29c89c8e108ba3f4a805cd04cf1d250a29`; responder exit status 0 |
| Selected client | Main window `Genera on DIS-LOCAL-HOST`, XID 4194310, 1200 by 900 pixels at client position `(72,55)` |
| Complete action log | 14 records; 6,881 bytes; SHA-256 `742d8554f5273038b99e555d1262afbbbdb4dc2f0096f2a55f1357d7827eec03` |
| Final run record | 26,055 bytes; SHA-256 `1ffacb2809fa4aee90e12fb7ff65413d1e443e0471adc82e1af2265743ad15f7` |
| Shutdown and persistence | Prompt observed, `yes` sent and accepted, cleanup progress observed, then forced after the confirmed Cold Load mutex stall; `forced_stop=true`, `state_may_be_incomplete=true`, orderly host shutdown false; harness invoked no Save World/checkpoint, private/base world remained unchanged, guest Save World/checkpoint status unknown |

The ordered interaction logged in locally; selected the empty Converse activity;
opened its local Help for analysis; selected the initially empty Notifications
activity; returned to a Listener; disabled only fallback notification pop-ups in
unsaved state; submitted the researcher-authored record `Museum runtime probe D09`
through `TV:NOTIFY`; returned to Notifications; and initiated shutdown. The Help,
login, Listener, and duplicate empty-state captures remain ignored. A generation-1
preflight invoked the Python entrypoint outside the pinned Guix environment and
failed before the VLM started; it produced no guest input and is not part of the
runtime evidence.

### Namespace Editor session

| Field | Recorded value |
| --- | --- |
| Session | `d20-namespace-editor`, generation 1 |
| Run interval | 2026-07-18 06:55:42 through 06:59:22 EDT |
| Licensed archive and world | Same identified archive and byte-identical 54,804,480-byte `Genera-8-5.vlod` base/private world as above |
| VLM and debugger | VLM SHA-256 `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`; debugger SHA-256 `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| Harness and isolation | Python harness SHA-256 `bc9276ac766913bc15018dd334a2a2704ae5a926e1fcbc30ccfcff08af8cb48a`; the same separate user, mount, network, PID, IPC, and hostname namespaces and route-free network boundary described above |
| Selected client | `Genera on DIS-LOCAL-HOST`, XID 4194310, 1200 by 900 pixels at client position `(72,55)` |
| Complete action log | 4 records; 2,014 bytes; SHA-256 `ee358e6f0258353aa8fb140ccb911404bbc9330c6a1e275dddcc484e0c2bc62d` |
| Final run record | 25,524 bytes; SHA-256 `18178cacf97f914422d92b4324d051ecb34e292be48b0727f58949cef592bde7` |

The ordered interaction typed `Select Activity Namespace Editor`, observed the
empty frame, pressed Help once, and initiated shutdown. It did not select, create,
edit, save, revert, or delete an object; set or define a site; change services; log
in to a server; or perform network discovery. Help produced no visible change in
this empty context. Only the pre-Help frame is published.

### Runtime and compiler session

| Field | Recorded value |
| --- | --- |
| Session | `d22-runtime-compiler-genera-20260718`, generation 1 |
| Run interval | 2026-07-18 07:47:20 through 07:53:34 EDT |
| Licensed archive | `opengenera2.tar.bz2`, 206,213,430 bytes; SHA-256 `89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e` |
| Base and private world | `Genera-8-5.vlod`, 54,804,480 bytes; SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` at start and stop |
| VLM and debugger | VLM SHA-256 `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`; debugger SHA-256 `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| Harness and isolation | Python harness SHA-256 `bc9276ac766913bc15018dd334a2a2704ae5a926e1fcbc30ccfcff08af8cb48a`; the same separate user, mount, network, PID, IPC, and hostname namespaces and route-free network boundary described above |
| Selected client | `Genera on DIS-LOCAL-HOST`, XID 4194310, 1200 by 900 pixels at client position `(72,55)` |
| Complete action log | 22 records; 10,979 bytes; SHA-256 `f0a226c73117f7124a5fc24aab9db597bc832d3d2f65a0c9cc4577b01c832c63` |
| Final run record | 25,911 bytes; SHA-256 `dbca54eaedbb043f1325edb4579fe6b6db4bb0de2e159d40088914d763a9fec2` |

The ordered interaction defined, compiled, invoked, macroexpanded, and disassembled
only a researcher-written squaring function; displayed the read-only Lisp context
and garbage-collector status; and tested the default `Show Expanded Lisp Code`
behavior. A later unsupported raw-keyword attempt entered input correction, so the
article does not call the in-guest cleanup verified. No Save World occurred, and the
unchanged private world discarded all unsaved state. Only the two minimal screens
selected below are published; correction-mode and cleanup candidates remain ignored.

### Accepting Values and CLIM-presence session

| Field | Recorded value |
| --- | --- |
| Session | `d28-d29-ui-clim-20260718`, generation 3 |
| Run interval | 2026-07-18 08:34:17 through 08:45:02 EDT |
| Licensed archive | `opengenera2.tar.bz2`, 206,213,430 bytes; SHA-256 `89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e` |
| Base and private world | `Genera-8-5.vlod`, 54,804,480 bytes; SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` at start and stop |
| VLM and debugger | VLM SHA-256 `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`; debugger SHA-256 `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| Harness and isolation | Python harness SHA-256 `bc9276ac766913bc15018dd334a2a2704ae5a926e1fcbc30ccfcff08af8cb48a`; the same separate user, mount, network, PID, IPC, and hostname namespaces and route-free network boundary described above |
| Selected client | `Genera on DIS-LOCAL-HOST`, XID 4194310, 1200 by 900 pixels at client position `(72,55)` |
| Complete action log | 28 records; 13,857 bytes; SHA-256 `4a9092f81f257295b8be15311418e57e9eaad5f7299fcebab532d6860f928041` |
| Final run record | 25,623 bytes; SHA-256 `877e3ab3b4c53579ce9bb134b21ccdf0c8946d2b9ed0184c9c26b65343a03edc` |

The ordered interaction opened `Set GC Options`, moved through its live Accepting
Values form, and deliberately changed no option. A read-only CLIM-status expression
was mistakenly entered while a Boolean field still owned input; the type checker
rejected it, and the input was removed before the selected capture. The pointer then
rested on the printed Abort presentation, causing the bottom documentation line to
identify its left- and right-button action. A left click aborted the form and returned
to the Listener. Two subsequent read-only queries established that this fresh world
had neither a registered system name containing `CLIM` nor a `CLIM` package or
`:CLIM` feature. Those Listener screens remain ignored because they add no distinctive
CLIM interface evidence. Generation 1 stopped before launch because another VLM was
still active; generation 2 failed before a guest started because its experimental
launcher named a nonexistent sandbox shell. Neither preflight produced guest input.

### Hardcopy forms session

| Field | Recorded value |
| --- | --- |
| Session | `d35-hardcopy-20260718`, generation 1 |
| Run interval | 2026-07-18 09:18:52 through 09:24:15 EDT |
| Licensed archive | `opengenera2.tar.bz2`, 206,213,430 bytes; SHA-256 `89fb3e76b91d612834dea950b603acf8f9dbacacdd0b1c3c284a2d36e` |
| Base and private world | `Genera-8-5.vlod`, 54,804,480 bytes; SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` at start and stop |
| VLM and debugger | VLM SHA-256 `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`; debugger SHA-256 `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| Harness and isolation | Python harness SHA-256 `bc9276ac766913bc15018dd334a2a2704ae5a926e1fcbc30ccfcff08af8cb48a`; the same separate user, mount, network, PID, IPC, and hostname namespaces and route-free network boundary described above |
| Selected client | `Genera on DIS-LOCAL-HOST`, XID 4194310, 1200 by 900 pixels at client position `(72,55)` |
| Complete action log | 26 records; 12,926 bytes; SHA-256 `d9d0a62d68eb59d55a2f1b92c4ac58c531da908b6c2d553d061fd148da947024` |
| Final run record | 25,549 bytes; SHA-256 `1a386587ee7118616f89db38c944225e4fbc20f4ae377d1ef94ef61105ac511f` |

The ordered interaction queried the two default-printer variables, enumerated the
six live hardcopy formats, and queried the loaded versions of Hardcopy, Press,
GPrint, Print, and PostScript. An exploratory attempt to treat the screen-option
template helpers as conses entered the Debugger and was aborted. The session then
opened the `Hardcopy File` form and the numeric-argument Screen hardcopy form and
aborted each through its printed **Abort** presentation. It never chose **Done**,
captured a requested screen, loaded another system, opened an output file, contacted
a printer, or submitted a request. The selected crops retain only the two forms;
the raw frames, Listener transcript, and debugger remain ignored.

### Network-service registry session

| Field | Recorded value |
| --- | --- |
| Session | `d46-network-services-genera-20260718`, generation 2 |
| Run interval | 2026-07-18 10:57:31 through 10:59:10 EDT |
| Licensed archive | `opengenera2.tar.bz2`, 206,213,430 bytes; SHA-256 `89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e` |
| Base and private world | `Genera-8-5.vlod`, 54,804,480 bytes; SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` at start and stop |
| VLM and harness | VLM SHA-256 `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`; Python harness SHA-256 `bc9276ac766913bc15018dd334a2a2704ae5a926e1fcbc30ccfcff08af8cb48a`; shell entrypoint SHA-256 `e10d07a1c745d37044f1a97903455d334d6dcdb0c1d0e6854598e10fab24fa05` |
| Selected client and isolation | `Genera on DIS-LOCAL-HOST`, XID 4194310, 1200 by 900 at `(72,55)`; separate user, mount, network, PID, IPC, and hostname namespaces; no external/default route or guest-visible host file service |
| Complete action log | 2 records; 1,681 bytes; SHA-256 `6594cfb4374da911d4d97874aac1d4a81a0a86b556cbb18f7d8fe392e0627be1` |
| Final run record | 25,910 bytes; SHA-256 `c09bf2bdd43a9a5ea46a46b88d69fed3bf90e535cc8f5495c8e1a85cfda72810` |

The ordered interaction entered one researcher-authored, read-only expression that
reported server policy, the registry count, and selected registered/enabled pairs;
captured the result; and initiated shutdown. It enabled no service, contacted no
peer, opened no output file, and displayed no installed Help. A generation-1
preflight failed before the VLM ran because it was invoked outside the required Guix
wrapper; it produced no guest input and is not runtime evidence.

### Emergency Break publication session

| Field | Recorded value |
| --- | --- |
| Session | `d04-emergency-break-publication-20260719`, generation 1 |
| Run interval | 2026-07-19 08:13:46 through 08:16:36 EDT |
| Licensed archive | `opengenera2.tar.bz2`, 206,213,430 bytes; SHA-256 `89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e` |
| Base and private world | `Genera-8-5.vlod`, 54,804,480 bytes; SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` at start and stop; the private copy never diverged |
| VLM and debugger | VLM, 1,533,760 bytes, SHA-256 `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`; debugger, 346,880 bytes, SHA-256 `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| Harness | execution/start-time Python source SHA-256 `6f8c65bdc2f814a8408f92eb05d3fac68eafefefe889bd02e570059694145497`; shell entrypoint SHA-256 `e10d07a1c745d37044f1a97903455d334d6dcdb0c1d0e6854598e10fab24fa05`; configuration SHA-256 `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086` |
| Compatibility inputs | `ifconfig` preload binary SHA-256 `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7`, source SHA-256 `a4d126dbb6fd6f4903835bbb41c39652cfc53c91e942267dc9166c1c938c36e7`; X preload binary SHA-256 `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1`, source SHA-256 `4db1dee8e71d5ddc5cfd8289ecc3607738370ac97f856853786cfe713e94e392` |
| RFC 868 responder | source/private helper SHA-256 `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb`; successful completion record SHA-256 `d1c57167d845ff86bc50a8dd3780097a83d347111b3eb8d2be9d39c18f6891cb`; request/reply evidence SHA-256 `91ed212108e206db1ca30f7f5e93e395e4aa0251573cf7ef1811b4ce533df0e2`; responder exit status 0 |
| Toolchain and isolation | `manifest.scm` SHA-256 `3adae999bbe420182f22adc2499fcc82449a46eaf580a362de9c0e718fa6b37d`; Guix revision `230aa373f315f247852ee07dff34146e9b480aec`; `bubblewrap-filesystem-process-and-network-sandbox` with separate user, mount, network, PID, IPC, and hostname namespaces; `bubblewrap-unprivileged-user-and-network-namespace` with no external/default route or guest-visible host file service; MIT-SHM live-verified absent |
| Main client | kind `main`, `Genera on DIS-LOCAL-HOST`, XID 4194310, 1200 by 900 at `(72,55)` |
| Captured client | kind `cold-load`, `INTERNET|10.0.0.2 Cold Load Stream`, XID 2097154, 1024 by 768 at `(100,100)` |
| Complete action log | 42 records, 21,072 bytes; SHA-256 `0e3563bb5af99754dd00e08f294cdfc235e9bc2988b019c418342073f794bcdd` |
| Selected-capture sidecar | 13,788 bytes; SHA-256 `e5259cc5f29efed2e37823de150e91ab424319d41fcaa4330b264fd8cc2ec84f` |
| Final run record | 26,329 bytes; SHA-256 `2616944b7809fef78267e69aa00ac7d73b2abae104fff1cec16fc36a52edbc4b` |
| Publication boundary | The selected PNG alone passed the image- and D04-use-specific fair-use review. The licensed world, raw captures, sidecars, action log, and session remain ignored, and no repository-wide code or content license extends to the displayed third-party screen. |

The ordered interaction targeted the main client; opened the System Menu with the
Shift/right-button gesture while retaining the complete exploratory attempts in the
action log; highlighted and selected **Emergency Break**; targeted the separately
identified cold-load client; typed the researcher-authored form `(+ 40 2)`; sent its
End activation as host `KP_End`; captured the resulting `42`; sent host `F5` to the
cold-load client for the mapped Resume gesture; verified the main Listener was
restored in a separate ignored capture; and initiated shutdown. Every recorded input
intent has a linked successful XTEST-dispatch outcome. The screenshot proves the
displayed breakpoint state and evaluation; source and the ordered record, rather than
the still alone, ground entry and return semantics.

### D10 Terminal disconnected-state session

| Field | Recorded value |
| --- | --- |
| Session | `d10-network-terminal-genera-20260719`, generation 1 |
| Run interval | 2026-07-19 20:18:06 through 20:38:02 EDT |
| Licensed archive | `opengenera2.tar.bz2`, 206,213,430 bytes; SHA-256 `89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e` |
| Base and private world | `Genera-8-5.vlod`, 54,804,480 bytes; SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` at start and stop; private world never diverged |
| VLM and debugger | VLM, 1,533,760 bytes, SHA-256 `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`; debugger, 346,880 bytes, SHA-256 `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| Harness sources | Python harness SHA-256 `c47ca320afb058d802ebd469fd9183e60ce5106eea15044295e98412700a5fcc`; shell entrypoint `e10d07a1c745d37044f1a97903455d334d6dcdb0c1d0e6854598e10fab24fa05`; namespace helper `17a3e297930eef45a6f59a349f92ec1f6dc99b2c4d5caa2392dc0521636af01c`; VLM helper `cbf9ee0520b4892325266ed17afba8f1b663e7d266fea6d80de9cf98de17d2f8` |
| Compatibility/configuration | `ifconfig-bypass.so` SHA-256 `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7`; `x-compat.so` `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1`; configuration `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086` |
| RFC 868 responder | source SHA-256 `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb`; request/reply evidence `9163230e81e79c3aacde0feec0696d27492c9cbdd35fff720fe0a201d3f37f0c`; completion `a66cdf575a8dfb03d0163ddaeab89d2f9c049b3c00ad510b0f0413855983ef00`; reply frame `fc78c98de8206205493d91250425dc5caadf53a7e824b98043f487f050909a68`; responder exit status 0 |
| Toolchain and isolation | Guix manifest SHA-256 `3adae999bbe420182f22adc2499fcc82449a46eaf580a362de9c0e718fa6b37d`, channel `230aa373f315f247852ee07dff34146e9b480aec`; separate user, mount, network, PID, IPC and hostname namespaces; no external/default route or guest-visible file service; MIT-SHM and reserved relay-extension name live-verified absent; both exact X relay substitutions observed |
| Selected client | kind `main`, `Genera on DIS-LOCAL-HOST`, XID 2097158, 1200 by 900 at `(72,55)` |
| Capture and sidecar | `0003-terminal-disconnected.png`, 1,364 bytes; sidecar 13,757 bytes, SHA-256 `0dd4484920d5e20fa96f11ea4e30dba32c9823e170a9422cb20ed09eb1ad1e9b` |
| Action prefix at capture | 4 records, SHA-256 `e0cdc56994bf9a29b69d4c5f08391df47821eeec0ff418d11f5561bc2437dc52` |
| Complete action log | 6 records: three intents and three linked successful outcomes; 3,158 bytes; SHA-256 `96928167fa6e35b4810ad2bfe6c9c9fdd639be084c09e44df8ac902266b84d83` |
| Final run record | 26,230 bytes; SHA-256 `dff005f4dfd273ccdb95bff977bdea5750765af25ff79aa4ac6e697129087b3c` |
| Publication boundary | The exact PNG alone passed the image- and D10-use-specific fair-use review. Licensed world, raw captures, Help screen, sidecar, action log and session remain ignored; no repository-wide license extends to the displayed third-party screen. |

The ordered interaction completed the local non-network login, invoked `Select T`,
captured the untouched Terminal frame, and later pressed Network-Help solely to verify
the live command surface. The Help frame contains licensed prose and remains ignored.
The capture proves the prompt, initial label, blank surface, scrollbar, who-line and
geometry only. The isolated namespace exposed no peer or external route.

Each screenshot sidecar captured the prefix of the action log that existed when the
PNG was installed. Counts below include both the recorded intent and its linked
outcome, so six records represent three attempted actions. The sidecar's prefix hash
makes preceding exploratory input visible rather than silently reducing provenance to
the final keystroke.

## Capture mapping and actions

| Curated image | Raw capture filename | Immediate action and visible state | Captured at | Action-log prefix |
| --- | --- | --- | --- | --- |
| [Zmacs Editor menu](zmacs-editor-menu.png) | `0003-zmacs-editor-menu-held.png` | After `Select E`, move to `(400,300)` and press button 3; Editor menu captured while the button remained down | 2026-07-18 00:11:39 EDT | 6 records; SHA-256 `d80550180a298297506a1d60a9772e73ab86cde6af850de4bf8a684b562173fa` |
| [Zmacs Help dispatcher](zmacs-help-dispatcher.png) | `0007-zmacs-help-f12.png` | Host `F12` reached the editor Help dispatcher after the recorded host-key mapping probes | 2026-07-18 00:15:09 EDT | 18 records; SHA-256 `74994458c5f79f2773143fc3cdeb585ea23140f8766cdf78194859908e768d91` |
| [Zmacs two-window layout](zmacs-two-window-layout.png) | `0015-zmacs-view-two-windows.png` | `Control-X 3` split the editor and selected a new `*Buffer-2*` in the lower pane | 2026-07-18 00:19:12 EDT | 44 records; SHA-256 `41598ed68d07a206267e646ec48f64ac3b29c8af45c6cca4fb103fc266262782` |
| [Zmacs List Buffers report](zmacs-list-buffers.png) | `0016-zmacs-list-buffers.png` | `Control-X Control-B` opened List Buffers typeout; the visible legend says `+` identifies a new file or nonempty non-file buffer | 2026-07-18 00:19:28 EDT | 46 records; SHA-256 `4d0ae13df04c4c4f5c89c2453d4f013fdb9f6ad5b1da78df64b5950b5409bd27` |
| [List Buffers pointer documentation](zmacs-list-buffers-pointer-documentation.png) | `0018-zmacs-buffer-entry-mouse-doc.png` | Pointer moves to `(65,48)` and then `(70,76)` while List Buffers is visible; the captured bottom line remains generic and does not prove a row-presentation hit | 2026-07-18 00:19:51 EDT | 50 records; SHA-256 `d84d95879b22ff53144746a18feb3e311eb52ae3bca5ab52366edf1fe3aa24d4` |
| [List Buffers generic Operation menu](zmacs-list-buffers-generic-operation-menu.png) | `0019-zmacs-buffer-entry-menu-held.png` | Button 3 pressed while List Buffers was displayed; the visible menu contains generic Marking and Yanking, System, and Window operations and does not prove a row-presentation hit | 2026-07-18 00:20:05 EDT | 52 records; SHA-256 `ee7709dfed79a93b6a5ab8a7dd215e01b239b06a1b2ce8ec9ee2d6ab3ea97e65` |
| [Zmacs Edit Buffers with a delete mark](zmacs-edit-buffers-marked-delete.png) | `0004-edit-buffers-delete-mark.png` | After the exact recorded `Control-X Control-Shift-B` chord opened Edit Buffers, lowercase `d` put `D` in the current row's action column; no marked action was executed | 2026-07-19 12:31:18 EDT | 24 records; SHA-256 `86718baaa5ec312c3e2422ddf886c98b299de7b3d6ac35a0458ecd9f103967f1` |
| [Zmacs character-style prompt](zmacs-character-style-prompt.png) | `0004-change-typein-style-mod2.png` | After selecting Zmacs and entering a researcher-owned test line, dispatch the style command through the recorded X `mod2` path; the live prompt shows the null style default | 2026-07-26 07:29:29 EDT | 10 records; SHA-256 `aaf6f0f6e7352a031efb93b60232e540195dbcc2852968ea5bb1842bbd5d1866` |
| [Dynamic Lisp Listener multiple values](dynamic-lisp-listener-multiple-values.png) | `0002-listener-multiple-values.png` | Evaluate the project-owned form `(values 17 23)`; the Listener prints both values on separate lines | 2026-07-18 04:00:04 EDT | 2 records; SHA-256 `05564580417f9901acb71585872e56a8bf5fe0b4004f7e8251528b3d7c9506a2` |
| [System Menu](system-menu.png) | `0004-system-menu.png` | Hold Shift and button 3 over the Listener; the observed three-column System Menu appears | 2026-07-18 04:00:48 EDT | 10 records; SHA-256 `0f09c1ed08ca140069792249c6a9235cc857277382605bc2152bf1e2c491012c` |
| [Emergency Break arithmetic evaluation](emergency-break-arithmetic-evaluation.png) | `0005-emergency-break-arithmetic.png` | Select **Emergency Break** from the main client's System Menu; in the separately targeted `cold-load` client type `(+ 40 2)` and send End; the breakpoint prints `42` | 2026-07-19 08:15:35 EDT | 40 records; SHA-256 `f9e8fa29298c2d6c48f5a190bc6aadcebd353fcd941f8d1df8fe94ab03a74398` |
| [Inspector probe list](inspector-list.png) | `0006-inspector-list.png` | Enter the project-owned probe `'(alpha (beta . gamma) #(1 2 3))`; history and the bottom object pane display the result | 2026-07-18 04:01:23 EDT | 16 records; SHA-256 `69d0ab419aea81284fef70fa24d26285950cfff2e78bd40a3c6e354920b50b13` |
| [Peek Processes](peek-processes.png) | `0009-peek-processes.png` | Select Peek's Processes mode; live process columns and timer headings appear | 2026-07-18 04:02:16 EDT | 22 records; SHA-256 `c8f3c54d6f8ccd95e8b942df194a4c9daa7c1bf3e41be89ef3aa4be5f9d75c29` |
| [Frame-Up split layout](frame-up-split-layout.png) | `0012-frame-up-split-complete.png` | Invoke Frame-Up with `Select Q`, choose **Split Pane**, point at `PANE-1`, and complete `Horizontally`; two equal display panes and the exact command transcript appear | 2026-07-18 04:53:57 EDT | 26 records; SHA-256 `ff67d57b9d36482395c5d5afc288bf7fd6aa86d9919593171882d927e3fbd2c9` |
| [Debugger dynamic choices](debugger-dynamic-choices.png) | `0002-standard-debugger.png` | Signal the project-owned `Museum debugger probe D12` condition; the ordinary Debugger displays its selected frame and two condition-specific restart choices before any proceed operation | 2026-07-18 04:59:26 EDT | 2 records; SHA-256 `d545f919f2348dfbc662c5297dfe3c100d92504d3cbe4f42fadadd56dbcca195` |
| [Display Debugger layout](display-debugger-layout.png) | `0018-display-debugger-after-skip-history.png` | After the documented internal-entry caveat and skipping one failed history-pane redisplay, the pane-oriented debugger shows its command matrix, backtrace, condition choices, code, interactor, and frame-variable panes | 2026-07-18 05:12:04 EDT | 50 records; SHA-256 `4d07957d627597908df05cd34e03f3ad5b942490300f790855b78a7ab07a9bb4` |
| [Screen Editor menu](screen-editor-menu.png) | `0029-edit-screen-menu.png` | Choose **Edit Screen** from the live System Menu; the complete operation menu and current pointer documentation appear before exiting without a layout change | 2026-07-18 05:16:50 EDT | 76 records; SHA-256 `477e0cbbd983afb4e7f162e29bb1020ff6cb660860885e63c22340d2c9ce0c30` |
| [Document Examiner initial frame](document-examiner-initial.png) | `0002-document-examiner-initial.png` | Invoke `Select D`; the Standard Document Examiner opens with its six functional surfaces and eight-item command menu before Help or search output is requested | 2026-07-18 05:37:15 EDT | 2 records; SHA-256 `aeb83393dc85ed3d90ab081717e341a7b01068090e6bcda5080778f61b6b831b` |
| [Flavor Examiner three-result history](flavor-examiner-three-result-history.png) | `0005-flavor-three-result-history.png` | Run the components, instance-variables, and functions commands on `DW:PROGRAM-FRAME`; the application retains all three results in its source-defined rotation | 2026-07-18 05:40:49 EDT | 8 records; SHA-256 `993216233ad206a2cdbe1bdd040139d0b63aa170badc3bd2824d65bf793bca47` |
| [CLOS superclass command](clos-standard-object-superclasses.png) | `0007-clos-standard-object-superclasses.png` | From the Listener run `Show Class Superclasses Standard-Object`; the separate CLOS command surface prints the live superclass chain | 2026-07-18 05:41:39 EDT | 12 records; SHA-256 `e40e7fb78ca413c69a5b40ac19af160f5cc51fd47e74bb211b1873a4496e35ce` |
| [Trace and Step entry](trace-and-step-entry.png) | `0006-step-entry.png` | Trace and call the project-owned leaf function, then enter `Step`; the display retains the initial breakpoint/callers observations, trace entry/exit, and live `Eval:` prompt | 2026-07-18 05:21:40 EDT | 20 records; SHA-256 `d9893872872078f0be051e781f49e1e6ef15d4922213009e4775dbdfef17006a` |
| [Empty Zmail reader](zmail-reader-empty.png) | `0011-zmail-login-complete.png` | Complete the local non-mail-service login; the empty summary/message layout, 20-cell main menu, and short operational hints appear without displaying a message | 2026-07-18 05:53:10 EDT | 24 records; SHA-256 `31f193b620c8d0cf62cbe9bbcc7744c6582f3d16db47aa4a93a84ec17ff0a150` |
| [Zmacs Text Mail template](zmacs-text-mail-template.png) | `0017-zwei-mail-mode.png` | Enter `Control-X M` in Zmacs; the blank To/Subject template, body separator, and Text Mail mode line distinguish this composition mode from the Zmail reader | 2026-07-18 05:55:56 EDT | 38 records; SHA-256 `b9f03911419f23c845e23fcc0739984c42e667daf7ec3176d89c399b486a7064` |
| [Presentation Inspector on an integer](presentation-inspector-integer.png) | `0023-1013-integer-inspector-initial.png` | Invoke Presentation Inspector over the researcher-entered `42`; the copied contexts, listener, and complete ten-command menu appear | 2026-07-18 06:19:59 EDT | 46 records; SHA-256 `88282423fc56526cb4f5edccd1e1b5b858f7e614b39c80cb5192a374cc5b2313` |
| [Presentation Inspector handler report](presentation-inspector-handler-report.png) | `0024-1014-show-handlers-all.png` | Run **Show Handlers All Presentations** for the synthetic integer; the first page reports priorities, gestures, menus, and categorized candidates | 2026-07-18 06:20:40 EDT | 48 records; SHA-256 `ec33b4886744a75f573f29d8437453eef34d54ce9adc1ad70e9f6117f1313cc0` |
| [Empty Converse activity](converse-empty.png) | `0003-converse-empty.png` | Invoke `Select C` after local login; the untouched full-screen editor shows only its `To:` template, structural separator, scrollbar, and send/exit mode line | 2026-07-18 06:40:24 EDT | 4 records; SHA-256 `afc0151f07823c9af72cd8fd5bf0e6366aed171422bb7059b89ea48c38693132` |
| [Notifications with a synthetic record](notifications-synthetic-record.png) | `0007-notifications-probe.png` | After a researcher-owned `TV:NOTIFY` call with fallback pop-ups disabled, `Select N` shows the one retained synthetic record in the separate title/typeout/menu frame | 2026-07-18 06:41:56 EDT | 14 records; SHA-256 `742d8554f5273038b99e555d1262afbbbdb4dc2f0096f2a55f1357d7827eec03` |
| [Empty Namespace Editor](namespace-editor-empty.png) | `0002-namespace-editor-empty.png` | Type `Select Activity Namespace Editor`; the frame displays `(No Object)`, the `Namespace:` prompt, its pane layout, and all thirteen direct menu labels without site data | 2026-07-18 06:58:30 EDT | 2 records; SHA-256 `5cd5b9f231cd5a42affad3c570baf3c9867d5f8b0a74b37a1dc4dde97e69fd62` |
| [Compiler, macroexpansion, and disassembly](compiler-macroexpand-disassembly.png) | `0003-compiler-runtime.png` | Compile and invoke the researcher-written `MUSEUM-D22-SQUARE`; show result `81`, the Common Lisp `WHEN` expansion, and the four-line Ivory disassembly | 2026-07-18 07:50:15 EDT | 10 records; SHA-256 `3ba56222116e9f22d9f09ac1e171c45c423e27022aa44e2bb5c265ad02ad4a1e` |
| [Lisp context and GC status](lisp-context-gc-status.png) | `0004-lisp-context-gc.png` | Run read-only `Show Lisp Context` and `Show GC Status`; display the current syntax/package/bases and volatile collector state without changing a GC option | 2026-07-18 07:51:12 EDT | 14 records; SHA-256 `06350866c7bc152656bba6561de4bc422983924c87d621dfb39c26449681f667` |
| [Accepting Values GC-options form](accepting-values-gc-options.png) | `0008-accepting-values-exit-attempt.png` | After removing rejected input without changing an option, leave the pointer on the form's printed Abort presentation; the full typed form and its context-sensitive mouse documentation are visible immediately before the successful abort | 2026-07-18 08:43:22 EDT | 18 records; SHA-256 `771404e2d041bfa1d9ba90ca52460d2b1841e9c0468ae377603b7d8152a4069a` |
| [Hardcopy File options](hardcopy-file-options.png) | `0006-hardcopy-file-form.png` | Invoke the read-only `Hardcopy File` form after enumerating live defaults and formats; crop its complete 625-by-264-pixel form before aborting without a request | 2026-07-18 09:20:54 EDT | 18 records; SHA-256 `75cc5ff5fde85e9f63f0c60c808dd86410772db12d7f017562c37cd2157fbf50` |
| [Screen hardcopy options](screen-hardcopy-options.png) | `0008-screen-hardcopy-form.png` | Invoke numeric-argument screen hardcopy; crop the complete option form before aborting without capture or output | 2026-07-18 09:21:27 EDT | 24 records; SHA-256 `4afccf9b2c4beb16863839e7c1a6c180f1078b1f636343dfb1c2fc882dc0969c` |
| [Disabled network-service registry](network-service-registry-disabled.png) | `0001-service-registry.png` | Read the two policy variables, count 47 registrations, and print selected registered/enabled pairs; every selected service is disabled and optional Domain/Site-NAMES contacts are absent | 2026-07-18 10:58:40 EDT | 2 records; SHA-256 `6594cfb4374da911d4d97874aac1d4a81a0a86b556cbb18f7d8fe392e0627be1` |
| [Terminal disconnected state](terminal-disconnected.png) | `0003-terminal-disconnected.png` | Complete local login and invoke `Select T`; the untouched Terminal displays `Connect: (the name of a host)`, `Terminal 1`, a blank output surface, left scrollbar and who-line before any peer or Help interaction | 2026-07-19 20:18:51 EDT | 4 records; SHA-256 `e0cdc56994bf9a29b69d4c5f08391df47821eeec0ff418d11f5561bc2437dc52` |
| [Open System Menu interaction](open-system-menu.gif) | `tour-record-genera-20260726`, captures `0002`–`0003` | Actual Shift-Right dispatch from the logged-in Listener | 2026-07-26 | GIF SHA-256 `a8c4cb479c7b804afa70ac9a33228b774a77dadd9b8032e28ca402258f4ca9ce`; two ordered frames |
| [Select Editor interaction](select-editor.gif) | Same session, captures `0004`–`0006` | Listener, actual Select prefix, and selected Zmacs | 2026-07-26 | GIF SHA-256 `33aeae918fc2735240cca79c53bb10b327b399771d519ca08011a870c4743939`; three ordered frames |
| [Open Zmacs Help interaction](open-zmacs-help.gif) | Same session, captures `0007`–`0008` | Actual contextual Help dispatch | 2026-07-26 | GIF SHA-256 `bc78eaf5d455778df6a8d34ff288d9b381ef5f5175e4789b952b3c5821d5f05d`; two ordered frames |
| [Open Zmacs Editor menu interaction](open-zmacs-editor-menu.gif) | Same session, captures `0009`–`0010` | Actual held Right-button menu gesture | 2026-07-26 | GIF SHA-256 `c7ac8802ee7cb64a5308cc24c8cedc768a9d194999fc22a410a6b5cceb77ec70`; two ordered frames |
| [Buffer presentation operation](operate-on-buffer.gif) | Same session, captures `0011`–`0014` | List Buffers, pointer documentation, and actual operation menu | 2026-07-26 | GIF SHA-256 `d109f0c0892863ba1c32f5ba6f2fb4da0176bd58d8a415fae1b777d59f721c3d`; four ordered frames |
| [Character-style prompt interaction](prompt-character-style.gif) | Same session, captures `0015`–`0018` | Invoke Change Typein Style and reach its prompt | 2026-07-26 | GIF SHA-256 `82fce2a6bf04e3bcd91873e1dbdcadff0c6527e4cc63685c6d2d6ed5d36419c4`; four ordered frames |
| [Select Document Examiner interaction](select-document-examiner.gif) | Same session, captures `0019`–`0021` | Listener, actual Select prefix, and Document Examiner | 2026-07-26 | GIF SHA-256 `f45801299dd2af736ad433c1fddc4854d594ba6f2a513ebec626fea9bbb3b2da`; three ordered frames |
| [Enter Debugger interaction](enter-debugger.gif) | Same session, captures `0022`–`0024` | Type and signal the synthetic error | 2026-07-26 | GIF SHA-256 `f0445943483a8228f5f91e5293f4c545069d289b9e7648767339b5655c1f7c8a`; three ordered frames |
| [Accepting Values interaction](open-gc-options.gif) | Same session, captures `0030`–`0033` | Open Set GC Options and move to the next field; no option committed | 2026-07-26 | GIF SHA-256 `3284022bb14e2b35a199ed1fb6c8da539e026c18bdfe437edc5fbb1c565bab3a`; four ordered frames |
| [Compiler tools interaction](macroexpand-and-disassemble.gif) | Same session, captures `0025`–`0029` | Define and compile `TOUR-SQUARE`, then macroexpand and disassemble | 2026-07-26 | GIF SHA-256 `310eea1cbbca44d767a7ad32738e494e1ff1c6cb0ced1816dc70ef1288f99a65`; five ordered frames |

## Tour animation identities

All ten files use a 1200-by-900 logical canvas and infinite looping. They retain
ordered action-boundary captures rather than claiming real-time timing. ImageMagick's
lossless changed-region optimization may store later frames as smaller rectangles
while preserving that logical canvas.

| Animation | Bytes | Frames | GIF SHA-256 |
| --- | ---: | ---: | --- |
| `open-system-menu.gif` | 31,822 | 2 | `a8c4cb479c7b804afa70ac9a33228b774a77dadd9b8032e28ca402258f4ca9ce` |
| `select-editor.gif` | 51,843 | 3 | `33aeae918fc2735240cca79c53bb10b327b399771d519ca08011a870c4743939` |
| `open-zmacs-help.gif` | 9,898 | 2 | `bc78eaf5d455778df6a8d34ff288d9b381ef5f5175e4789b952b3c5821d5f05d` |
| `open-zmacs-editor-menu.gif` | 8,349 | 2 | `c7ac8802ee7cb64a5308cc24c8cedc768a9d194999fc22a410a6b5cceb77ec70` |
| `operate-on-buffer.gif` | 11,077 | 4 | `d109f0c0892863ba1c32f5ba6f2fb4da0176bd58d8a415fae1b777d59f721c3d` |
| `prompt-character-style.gif` | 14,709 | 4 | `82fce2a6bf04e3bcd91873e1dbdcadff0c6527e4cc63685c6d2d6ed5d36419c4` |
| `select-document-examiner.gif` | 64,129 | 3 | `f45801299dd2af736ad433c1fddc4854d594ba6f2a513ebec626fea9bbb3b2da` |
| `enter-debugger.gif` | 91,041 | 3 | `f0445943483a8228f5f91e5293f4c545069d289b9e7648767339b5655c1f7c8a` |
| `open-gc-options.gif` | 60,481 | 4 | `3284022bb14e2b35a199ed1fb6c8da539e026c18bdfe437edc5fbb1c565bab3a` |
| `macroexpand-and-disassemble.gif` | 154,010 | 5 | `310eea1cbbca44d767a7ad32738e494e1ff1c6cb0ced1816dc70ef1288f99a65` |

## Tour animation session provenance

| Item | Recorded value |
| --- | --- |
| Session | `tour-record-genera-20260726`, generation 1; Genera 8.5 |
| Ordered evidence | 126 harness action records; action-log SHA-256 `118ff537c8918e402590ab8bba770d06354af064d6b6d1125ac6c6fbf478fbf7` |
| Animation boundary | Only captures `0002`–`0033` named above are published; later exploratory GC-form exit attempts are excluded |
| World boundary | Licensed base and private VLOD identities, debugger, VLM, preloads, responder, configuration, Bubblewrap namespaces, selected X window, toolchain, and every dispatched input remain in the ignored run record |
| Capture method | Native 1200-by-900 harness screenshots installed atomically after each recorded input outcome; ordered action-boundary animation, not independent real-time video |
| Shutdown | Confirmation accepted and cleanup began, then the known current-VLM Cold Load channel mutex stall required bounded force; not orderly |
| Persistence | Private world unchanged; the harness did not invoke Save World and created no host checkpoint |

### CLIM 72 native frame session

| Field | Record |
| --- | --- |
| Session | `media-audit-clim`, generation 4, museum revision `d5dba4610bdaebd5cb3fd30f6f3183216fa7e8f8` |
| Archive and staged base | Purchased archive SHA-256 `89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e`. Stock world SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672`. |
| Private world chain | `inc-clim-from-Genera-8-5.vlod`, 30,720,000 bytes, SHA-256 `1aa7f16c3a3573b8dc4c49b16cf70e99f8884740dcc63def1b7d74175fc9f829`, in the configured world slot. The hashed stock world is the immediate parent in the same private search directory. |
| Debugger and VLM | `VLM_debugger` SHA-256 `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a`, `snap4` VLM at execution SHA-256 `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7` |
| Execution-time helper and configuration hashes | `ifconfig-bypass.so` `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7`, `x-compat.so` `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1`, RFC 868 responder `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb`, `.VLM` `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086` |
| Toolchain and namespaces | Guix 1.5.0 channel revision `230aa373f315f247852ee07dff34146e9b480aec`, Python 3.11.14, GCC 15.2.0, Xorg Server 21.1.21, Bubblewrap 0.11.0, ImageMagick 6.9.13-5. Separate user, mount, PID, IPC, hostname, and network namespaces, exact X socket with MIT-SHM absent, read-only Guix store, and private TAP with no external route or guest file service. |
| Startup | Exact request `1af8d65a98aae0c27c6e80e123ed645f150db6d08efdf1d44c69bd952cbe245b`, validated reply and responder exit 0, both exact X relay substitutions observed. |
| Action sequence | Enter in order the display function, application-frame definition, and frame execution forms in the [CLIM probe](../../clim-2-on-genera.md#native-frame-probe-on-the-clim-increment), using XTEST and Return. The capture's six intent/outcome records have SHA-256 `6f4972c519c660bb7f82e18c5af7199c9dba2f235e38de6a7551c562fd1224e6`. |
| Raw capture | `0005-clim-native-frame.png`, 2026-12-06 10:33:46 UTC, 1,978 bytes. Main client `Genera on DIS-LOCAL-HOST`, XID 4194310, 1,200 × 900 at (72, 55). PNG SHA-256 `59b94de6b27115020d217657c2bbecaaf06e0a1033ddfa8d5be96e3125c2a5c0`, normalized-pixel SHA-256 `1b49f6b79e3a8f6e7e30d9d4e7d110f3269c19f5a803d42057612d29f133927a`. |
| Published asset | [CLIM native frame](clim-native-frame.png), ImageMagick 6.9.13-5 crop `320x160+0+0` with `+repage`. The decoded crop pixels match the same region of the raw capture. Attribution and the project-license exclusion above apply. [Capture-specific fair-use review](../../screenshot-publication-rights-review.md#clim-72-native-frame-reviewed-2026-12-06) |
| Shutdown and persistence | Prompt observed, confirmation sent and accepted, cleanup progress observed, then bounded forced stop after the confirmed stall. `forced_stop: true`, `state_may_be_incomplete: true`, launcher 137, Xvfb 0. The private world kept its execution input digest. The harness invoked no Save World and created no host checkpoint. |

## Image identities

The PNG digest covers the exact tracked file bytes. The pixel digest covers the
SHA-256 of the decoded image normalized by ImageMagick to alpha-off, 8-bit RGB
bytes. The two Hardcopy crops and the CLIM frame crop are the only transformed legacy
stills. The
Hardcopy crops were made with ImageMagick 7.1.2-27: raw
`0006-hardcopy-file-form.png` used `625x264+0+0`, and raw
`0008-screen-hardcopy-form.png` used `1134x157+0+167`; both used `+repage` and no
other transform.

| Curated image | Bytes | Dimensions | PNG SHA-256 | Normalized-pixel SHA-256 |
| --- | ---: | ---: | --- | --- |
| `clim-native-frame.png` | 600 | 320 by 160 | `5f6e740e36b9363c393a8514ca8b093ccb3de514e4357f8b56ee928bf47df588` | `8f31411d38b181f30809fd8f4bcfd80aab2ba6dd33e743cac13d74dedffd3773` |
| `zmacs-editor-menu.png` | 4,169 | 1200 by 900 | `723851fb4b7b20cc6c0c6aa966c7be6326e82d3934ce2de5a3dddeb7b036c69c` | `c4a8d52560a183ae835995a8ce8101a9fb9344d61fd7c748087b905068b7b0db` |
| `zmacs-help-dispatcher.png` | 2,846 | 1200 by 900 | `3bb262dd10fbc7e641a749a9047af753fc7886774815d88321e8c5a925a26c28` | `9faf0e0c2fc57d3f81df27896cffaad1e6a4afeafa7fc4b64051702c97dcb474` |
| `zmacs-two-window-layout.png` | 2,781 | 1200 by 900 | `812a7a2a218e0974899fc49cd46f85a903aa98f07083b6a82b759c4dcad95690` | `c7de742a69646cf37ec00d59e4a745d9327637f110cdd0088de7b17cf5cc5f43` |
| `zmacs-list-buffers.png` | 3,473 | 1200 by 900 | `970c299ec6f091dd2895022bd24935abb897931110b592e8c3517cde6a936963` | `83a075cd975ab0acd61ecf357a3b577fa17fd734985d8452a8c766126da6ff82` |
| `zmacs-list-buffers-pointer-documentation.png` | 3,073 | 1200 by 900 | `21bc8582103ceca9cb77b8c4201afb3f5795e4cb1346751141a55bb409fde3eb` | `2f02cae693e344712b4ab0b9d83cd24c23c1189e227764f21c535866856e9670` |
| `zmacs-list-buffers-generic-operation-menu.png` | 3,658 | 1200 by 900 | `4aa320fc70babdaff198cccb13f64731780faf71ee07de6bd7da0badc090585f` | `57a71c53d12eac6afe5ac4697ffaa341570fce5e928322e4713ee547dfe3d256` |
| `zmacs-edit-buffers-marked-delete.png` | 2,097 | 1200 by 900 | `72ab740da8adc1cbe6c1b784ece34679b5b21d12ad01a54a686d53badc1b1de0` | `61469b3f957c209b6860ef00c273393968fc0b735a49466ccce01b992b5ce133` |
| `zmacs-character-style-prompt.png` | 1,545 | 1200 by 900 | `e83d3cd7c59bdae6c6b3d2054af57602aa2f9e99cb07378ac497ca1755bbcf09` | `67474be07dd5519bc7f1935deb084ccf18b0855087a5e9c5eb77747e84cfbf7e` |
| `dynamic-lisp-listener-multiple-values.png` | 11,824 | 1200 by 900 | `39061d7b9ea5b55428020cfaf7558b5566c101ab56822cbd951905c520c3ebac` | `99003664b87974790051046a01a9579ffa77b48e25e2d7c406e7c87e42ee5c37` |
| `system-menu.png` | 15,215 | 1200 by 900 | `e1a8a968d891e68e9f4315ee7d943d4b0b1fb70b103226402ba64d23f91a5d66` | `3a233d323b245d7d7da5587b014bd47ac12f29fa239972871c9f22e6b32358af` |
| `open-system-menu.gif` | 31,822 | 1200 by 900 canvas, two ordered frames | `a8c4cb479c7b804afa70ac9a33228b774a77dadd9b8032e28ca402258f4ca9ce` | Action-boundary provenance is retained above |
| `emergency-break-arithmetic-evaluation.png` | 1,712 | 1024 by 768 | `b7edcce3ba94e9601335ac280438988d5ae40451c1f2235f2b5fe786f8736eb6` | `219c9bce8d7771553141df4873aced28255317f6e7b1cd9700c61ef5ac834445` |
| `inspector-list.png` | 3,471 | 1200 by 900 | `f58fc2395aae855c5db1fe42752684d200373afb3fa8be6e13334c6835514234` | `17201261652263d7f8474829636ca6dc003d7c75f88cf98ca32ce3ab75413ba6` |
| `peek-processes.png` | 9,715 | 1200 by 900 | `495197133b56601af46a6bda975643d46a3de66fe17eca927969c66ad3a65920` | `b44a3d83b78d71591adbad3896280b8d1ef573586dd17b31db46db0f42ddd02d` |
| `frame-up-split-layout.png` | 2,940 | 1200 by 900 | `74925b70d33db0041b024d9fd68c2132d10f071839fc9cd688d09c0385966bb0` | `c74dcb59fac25239f723eb3be43327c39866f6a1533fe2838a8b2f94bb51b90a` |
| `debugger-dynamic-choices.png` | 12,762 | 1200 by 900 | `2b768105e7f32ded7bfc746669184d7e0d46fcc683d2c97217d94afbfe88044d` | `770360dcb7b9b46f454e1314c58b7d3794ab1b0bb109dfa2aefe675d27a73134` |
| `display-debugger-layout.png` | 17,025 | 1200 by 900 | `cf6f7a40fc8cf47317e386c85fc9055edb12d7971e9031d9d9877914a3ca94ba` | `d8a52573ebd410c456cc2b2a0adcf22dbcb8bf736e1d1b5aef4f488fe01e770a` |
| `screen-editor-menu.png` | 14,224 | 1200 by 900 | `c917789c97344cd4b0a5e23ffa0949b3292b197a76a105d96933e90e9992231d` | `1c2ba250dffe05ce195acb029cc1748c0053a049e7da7ef3ff1851ec31a620e0` |
| `document-examiner-initial.png` | 6,475 | 1200 by 900 | `2579d041983693aec1a794ba1efa23ca70e21421c2a2ca5b7eaab8d39e908834` | `0f6cf810c2665a4f3d36c6ec6fce918d3149d2489c1c01a3cef77545365d7bdc` |
| `flavor-examiner-three-result-history.png` | 14,236 | 1200 by 900 | `59fedf36cf98ca2a2b6b66a2e26a4c61cbf8e4c5ace187ad0fda213272978af4` | `45b8207457cafc59e8760b098f6455e498ef4debef8f840a2abd3a6c9b69fcfd` |
| `clos-standard-object-superclasses.png` | 12,015 | 1200 by 900 | `434dd770bec9bff8b0f67d078099b1b9622bf7b8e29ee73144a6f18d339e3f0a` | `f669af2afa6fb2585902b82a0cd64079bdaea38c9e734d21395874f555e9bb87` |
| `trace-and-step-entry.png` | 11,429 | 1200 by 900 | `30f2de809a3be93f5a595b04ae6944b099d47b8bafb07ed18add96fdfdc7d823` | `134cb3a3c972dfbc6ff16929b77298924f4aecf1ad48d6ad0091cf9f6e40a155` |
| `zmail-reader-empty.png` | 4,471 | 1200 by 900 | `a947dc4d80238ef0bea331d383603865a4eb653cd2903c2b23cd65217742aab7` | `b4d8c37c43d839b0983d35c244950c1649668bd70ace82a2c2b5bd9ffab12d66` |
| `zmacs-text-mail-template.png` | 3,180 | 1200 by 900 | `6462902049b81435b2fb7cff480be055f660978bb12a4d5ea49dea091bb7c62c` | `945ae06da781538b6def4937592b1bee5fbbd9d6f0ad0117b276f757ec846e67` |
| `presentation-inspector-integer.png` | 4,653 | 1200 by 900 | `240d4984b574d3abe11db37a11da8007efa39ff387ffda7147c63230bc76da06` | `e1ea7d8b38e54fea970bb2bf7fe072c62b144a511cfc4c17837514f545e8188d` |
| `presentation-inspector-handler-report.png` | 13,409 | 1200 by 900 | `ed1f6ebeca006ef2bcb32cf583e5612bd1de37dd986042718f633c4a3652828c` | `cd910558adbb31907b404f5bc933da956aa5a200450c0d4ece8899dc4833204e` |
| `converse-empty.png` | 1,532 | 1200 by 900 | `8a8360166f24aa0d0e6b2ce2df29c9e3f3ac0ad963b2af93e5d78208dabff043` | `425d5c9c3b353fa7bb93aa824c1b85a55cbb44e4989da1841ccad8b2c6566bc9` |
| `notifications-synthetic-record.png` | 1,803 | 1200 by 900 | `8b9d2ed2c941eb23f344a37f839757d46e9a5e7b97aebf4780dc1af4518b7592` | `3819127ac6504aa52c226e1118a52d91ba46b301bad9b9ec365bc55acdb99d74` |
| `namespace-editor-empty.png` | 2,921 | 1200 by 900 | `258afd1127848af24d2c3cc91ae6c369b5fa8febbda7b5e79742baace765582c` | `3b0b4de8249126f4e790474c13498edcd9e10f195b23ea0944204dcdcce3f7b7` |
| `compiler-macroexpand-disassembly.png` | 11,335 | 1200 by 900 | `9513c57e3828fcbe9e0eb462a3a23028ee21839cc2b5647edf3fe0163a8e9c54` | `f7efa4b4db72adda7163413544242adb718e6e50c68fff3d4565cc85b06ea9d4` |
| `lisp-context-gc-status.png` | 10,115 | 1200 by 900 | `71082f97ab314ad7787fda0eefc561b4fe614d4c5e6a8f3675a92b4bd2df2cd8` | `13018bbd28f52df8a46c4ab16b069c7bbf53f2105139f6164576668d0fbaaa98` |
| `accepting-values-gc-options.png` | 14,325 | 1200 by 900 | `9fe2a3f5b81a8f42f57a3af663b6a9d1f0476a7f01887adb5a8be1e6e807f408` | `71e069fe48b569ab0f3d11b63f50e963a47708a8159a73caf21d4d84b70a1b65` |
| `hardcopy-file-options.png` | 5,013 | 625 by 264 | `a75bfa31f5782ec688517827faf667aa45b4e16ffa7cf14bee151a04d3f0d6bc` | `5d792ad595418506a03da00fcc036ccc40931d35c6adcef173a5fb1e978a49ca` |
| `screen-hardcopy-options.png` | 3,747 | 1134 by 157 | `e683fad45a0567fa1e9fbb89e1e9b09dd6c2d1fad30686bdb6d08f6f6ca7eefe` | `5be6ac1ec1c7dbd4add570a921a759220e9a6f17fac8a0df2b9f75b4d490c974` |
| `network-service-registry-disabled.png` | 12,950 | 1200 by 900 | `ad1298d44c6adb84b8114b7e7eff261fe949292d58dd92e89e994b7f5c40a6a2` | `9524047c4186bcbdbbca9ecdaa4472cbb32e8631cbc295a629d933d2a96a3743` |
| `terminal-disconnected.png` | 1,364 | 1200 by 900 | `767a9da73f8ec9c24b778cca9337a1f4cfcd66ed69527f48ac6a79edd4b2616c` | `33a071812b9d5467d9b94df81cc367a3012f1f88c778a464c31359174feddbca` |

## Shutdown and persistence results

### Zmacs session

The shutdown prompt was observed, `yes` was sent and accepted, and cleanup progress
was observed. The VLM then encountered the reproduced Cold Load channel mutex stall
and required bounded host termination. The final record is therefore
`forced-stopped`, with `forced_stop=true`,
`forced_after_confirmed_shutdown_stall=true`, `state_may_be_incomplete=true`, and
`orderly_vlm_host_shutdown=false`.

The base and private world hashes remained identical. The harness did not invoke
Genera's Save World and created no host-process checkpoint. Whether an independent
in-guest save or checkpoint occurred remains unknown; no persistence claim is inferred
from the screenshots.

### Character-style prompt session

The shutdown prompt was observed, `yes` was sent and accepted, and cleanup progress
was visible before the known Cold Load channel mutex stall required bounded host
termination. The final record sets `forced_stop=true`,
`forced_after_confirmed_shutdown_stall=true`, `state_may_be_incomplete=true`, and
`orderly_vlm_host_shutdown=false`.

The private world remained byte-identical to the base world. The harness invoked
neither Save World nor a process checkpoint; `save_world_performed` and
`guest_checkpoint_created` remain unknown, the unsaved editor state was discarded,
and no session process remained.

### Edit Buffers session

The stop path observed the VLM prompt, sent confirmation, and observed cleanup
progress, but did not record confirmation acceptance before the supervisor timeout.
The bounded fallback then stopped the remaining processes. The final record is
therefore `forced-stopped`, with `forced_stop=true`,
`forced_after_confirmed_shutdown_stall=false`, `state_may_be_incomplete=true`, and
`orderly_vlm_host_shutdown=false`. It must not be described as the separately
confirmed Cold Load mutex stall seen in other runs.

The private and base worlds remained byte-identical, and the private world did not
change during the run. The harness invoked neither Save World nor a host-process
checkpoint; `save_world_performed` and `guest_checkpoint_created` remain unknown.
No marked buffer action was executed before shutdown, and no session process remained.

### Core applications session

This session reached the same bounded shutdown condition after the shutdown prompt
was observed, `yes` was accepted, and cleanup progress appeared. The known cold-load
channel mutex stall then required host termination. Its final record says
`forced_stop=true`, `forced_after_confirmed_shutdown_stall=true`,
`state_may_be_incomplete=true`, and `orderly_vlm_host_shutdown=false`. The private
world remained byte-identical to the base, no Save World or host-process checkpoint
was requested, and no session process remained after cleanup.

### Frame-Up session

After the documented split, **Done** returned Frame-Up to the preceding Dynamic Lisp
Listener. The harness then reached the same confirmed shutdown and cleanup stall as
the other Genera sessions and performed bounded host termination. The final record
says `forced_stop=true`, `forced_after_confirmed_shutdown_stall=true`,
`state_may_be_incomplete=true`, and `orderly_vlm_host_shutdown=false`. The unsaved
Frame-Up model was discarded, the private and base world hashes remained identical,
no Save World or process checkpoint was requested, and no session process remained.

### Debugger, Document Examiner, Flavor Examiner, and trace sessions

Each of the four later sessions reached the same known Cold Load channel mutex stall
after the shutdown prompt was observed, `yes` was accepted, and cleanup progress was
visible. Bounded host termination followed. Their final records therefore set
`forced_stop=true`, `forced_after_confirmed_shutdown_stall=true`,
`state_may_be_incomplete=true`, and `orderly_vlm_host_shutdown=false`.

In every case the private world remained byte-identical to the base world, the harness
requested neither Save World nor a process checkpoint, and cleanup left no session
process running. This establishes isolation of the observation; it does not turn the
forced stop into an orderly guest shutdown.

### Zmail and Presentation Inspector sessions

Both sessions reached the same known Cold Load channel mutex stall after the
shutdown prompt was observed, `yes` was accepted, and cleanup progress was visible.
Bounded host termination followed. Their final records set `forced_stop=true`,
`forced_after_confirmed_shutdown_stall=true`, `state_may_be_incomplete=true`, and
`orderly_vlm_host_shutdown=false`.

For both runs the private world remained byte-identical to the base world, the
harness invoked neither Save World nor a process checkpoint, unsaved Lisp state was
discarded, and no session process remained. The unchanged world files establish the
isolation result; they do not imply that the bounded forced stop was an orderly guest
shutdown.

### Converse and Notifications session

The shutdown prompt was observed, `yes` was accepted, and cleanup progress was
visible before the known Cold Load channel mutex stall required bounded host
termination. The final record sets `forced_stop=true`,
`forced_after_confirmed_shutdown_stall=true`, `state_may_be_incomplete=true`, and
`orderly_vlm_host_shutdown=false`.

The private world remained byte-identical to the base world. The harness invoked
neither Save World nor a process checkpoint, the researcher-created notification and
option change were discarded with unsaved Lisp state, and no session process
remained.

### Namespace Editor session

The shutdown prompt was observed, `yes` was accepted, and cleanup progress was
visible before the known Cold Load channel mutex stall required bounded host
termination. The final record sets `forced_stop=true`,
`forced_after_confirmed_shutdown_stall=true`, `state_may_be_incomplete=true`, and
`orderly_vlm_host_shutdown=false`.

The private world remained byte-identical to the base world. The harness invoked
neither Save World nor a process checkpoint, no namespace mutation was attempted,
and no session process remained. This establishes observation isolation, not an
orderly VLM host exit.

### Runtime and compiler session

This session reached the same confirmed shutdown and cleanup stall after the prompt
was observed and confirmation accepted. Its final record sets `forced_stop=true`,
`forced_after_confirmed_shutdown_stall=true`, `state_may_be_incomplete=true`, and
`orderly_vlm_host_shutdown=false`; bounded host termination left no VLM or Xvfb
process. The base and private worlds remained byte-identical, the harness invoked no
Save World or process checkpoint, and the synthetic function and all other unsaved
Lisp state were discarded.

### Accepting Values and CLIM-presence session

This session reached the same confirmed shutdown and cleanup stall after the prompt
was observed and confirmation accepted. Its final record sets `forced_stop=true`,
`forced_after_confirmed_shutdown_stall=true`, `state_may_be_incomplete=true`, and
`orderly_vlm_host_shutdown=false`; bounded host termination left no VLM or Xvfb
process. The private world never diverged from the base-world hash, the harness
invoked no Save World or process checkpoint, and all unsaved interaction state was
discarded. The unchanged world establishes observation isolation; it does not make
the bounded forced stop an orderly guest shutdown.

### Hardcopy forms session

The shutdown prompt was observed, `yes` was accepted, and cleanup progress was
visible before the known Cold Load channel mutex stall required bounded host
termination. The final record sets `forced_stop=true`,
`forced_after_confirmed_shutdown_stall=true`, `state_may_be_incomplete=true`, and
`orderly_vlm_host_shutdown=false`; no session process remained afterward.

The private world remained byte-identical to the base world. The harness invoked
neither Save World nor a process checkpoint, both forms were explicitly aborted,
no print request was submitted, and all unsaved interaction state was discarded.

### Network-service registry session

The shutdown prompt was observed, confirmation was sent and accepted, and cleanup
progress was visible before the known stall required bounded host termination. The
record sets `forced_stop=true`, `forced_after_confirmed_shutdown_stall=true`,
`state_may_be_incomplete=true`, and `unsaved_lisp_state_discarded=true`. The private
world remained byte-identical to the base world, and the harness invoked neither Save
World nor a checkpoint. The unchanged world establishes observation isolation, not
an orderly VLM exit.

### Emergency Break publication session

The shutdown prompt was observed, `yes` was sent and accepted, and cleanup progress
was visible before the reproduced Cold Load channel mutex stall required bounded
host termination. The final record sets `forced_stop=true`,
`forced_after_confirmed_shutdown_stall=true`, `state_may_be_incomplete=true`,
`orderly_vlm_host_shutdown=false`, `vlm_forced_stop=true`, and
`xvfb_returncode=0`; the launcher return code is 137. This was not an orderly VLM
host shutdown.

The private world stayed byte-identical to the base world for the entire run. The
harness did not invoke Save World or create a host-process checkpoint;
`save_world_performed` and `guest_checkpoint_created` remain unknown, and the final
record marks the unsaved Lisp state discarded. These facts establish the bounded
publication observation and lack of world-file mutation, not a general persistence
claim.

### D10 Terminal session

The shutdown prompt was observed, `yes` was sent and accepted, and cleanup progress
was observed before the reproduced Cold Load channel mutex stall required bounded
host termination. The final record sets `forced_stop=true`,
`forced_after_confirmed_shutdown_stall=true`, `state_may_be_incomplete=true`,
`orderly_vlm_host_shutdown=false`, and `unsaved_lisp_state_discarded=true`; the
launcher return code is 137. This was not an orderly VLM host shutdown.

The private world remained byte-identical to the base world. The harness did not
invoke Save World or create a host-process checkpoint. `save_world_performed` and
`guest_checkpoint_created` remain unknown except for those negative harness facts.
The selected screenshot precedes the later raw Help probe and establishes only the
initial disconnected state.

See [Zmacs in Symbolics Genera](../../genera/zmacs.md) for the behavior these images
support and [the Genera computer-use harness](../../genera/genera-computer-use-harness.md)
for the capture and isolation model.

The character-style prompt supports
[Inks, faces, and character styles in Symbolics
Genera](../../genera/inks-faces-and-character-styles.md).

The core-session captures support [the Dynamic Lisp Listener](../../genera/dynamic-lisp-listener.md),
the [D01 Listener specification](../../lisp-listeners-reimplementation-specification.md),
[activities and the System Menu](../../genera/activities-and-system-menu.md),
the [D02 program-selection specification](../../program-selection-activities-and-window-management-reimplementation-specification.md),
and [Inspector and Peek](../../genera/inspector-and-peek.md).

The Frame-Up and Screen Editor captures support
[Screen Editor and Frame-Up](../../screen-editor-and-frame-up.md) and
[the D03 Screen Editor and Frame-Up specification](../../screen-editor-and-frame-up-layout-design-reimplementation-specification.md).

The Emergency Break capture supports
[Emergency Break and the cold-load stream](../../emergency-break-and-cold-load-stream.md)
and [the D04 Emergency Break and degraded interaction paths
specification](../../emergency-break-and-degraded-interaction-paths-reimplementation-specification.md).

The Edit Buffers capture supports [Directory, difference, and buffer
editors](../../directory-difference-and-buffer-editors.md) and the
[D06 reimplementation
specification](../../directory-difference-and-buffer-editors-reimplementation-specification.md).

The later captures support
[the Genera Debugger and Display Debugger](../../genera/debugger-and-display-debugger.md),
[Help and Document Examiner](../../help-self-documentation-and-document-examiner.md),
[Flavors, CLOS, and the Flavor Examiner](../../flavors-clos-and-flavor-examiner.md), and
[Trace, Stepper, breakpoints, and call analysis](../../trace-stepper-breakpoints-and-call-analysis.md).

The Zmail and Presentation Inspector captures support
[Zmail and mail composition](../../genera/zmail.md), the
[D08 ZMail and mail composition reimplementation
specification](../../zmail-and-mail-composition-reimplementation-specification.md),
and [the Presentation Inspector](../../genera/presentation-inspector.md).

The Converse and Notifications captures support
[Converse, direct messages, and notifications](../../converse-direct-messages-and-notifications.md)
and the [D09 reimplementation
specification](../../converse-direct-messages-and-notifications-reimplementation-specification.md).

The Terminal capture supports the
[network terminal dossier](../../network-terminal-applications.md) and
[D10 reimplementation specification](../../network-terminal-applications-reimplementation-specification.md),
including its normative [Genera Terminal
companion](../../genera/terminal-bindings-protocols-and-simulators.md).

The Namespace Editor capture supports
[Genera Namespace administration and editor](../../genera/namespace-administration-and-editor.md).

The compiler and status captures support
[Lisp runtime, compiler, and development environment](../../lisp-runtime-compiler-and-development-environment.md).

The Accepting Values capture supports
[Dynamic Windows and presentation-based interaction](../../dynamic-windows-and-presentation-based-interaction.md).

The Hardcopy crops support
[Hardcopy, Press, printing, and plot output](../../hardcopy-press-printing-and-plot-output.md).

## Newly enabled applications

Each entry links to the analysis where the crop is used. Coordinates are measured from the upper left of the raw capture and given as width × height plus x and y offsets. PNG and RGB hashes use SHA-256. Crops retain the original pixels at native scale. The [December application review](../../screenshot-publication-rights-review.md#newly-enabled-applications) covers these uses.

### Concordia authoring frame

[concordia-authoring-frame.png](concordia-authoring-frame.png) · [Application analysis](../../concordia-document-and-book-design.md)

Concordia opens an empty Zmacs authoring buffer beside Editor commands and Collected Record Names. Authoring and saving a document remain untested.

Source `roadmap-apps/0033-product`, generation 10, 2026-12-06T11:52:04+00:00, 1200 × 900. Action log through record 10, SHA-256 `d19b24fd55535d4e58630714da096636bb44ce8e56757daa26ad93e63cfcb344`. Recorded shutdown status `forced-stopped`, forced stop `True`.

| Crop | Raw PNG / RGB | Published PNG / RGB |
| --- | --- | --- |
| `1200x850+0+0` | `9a11de55d6075ecab5dd4271ada336557d42037c2951902d26802c462b244215` / `5b5feed8a904cec2a46c31291fc095708a0d0fb5b388f15c5a3dc27d27c9bf07` | `cdff929917c2355898a179361bb10430adefeff6b279af4bc4a5e35410d2a02c` / `189f992578aa06b972f333f71b23c4eed86966960a3f5432f6c1ec06319b04ee` |

### Statice Browser before opening a database

[statice-browser-unopened.png](statice-browser-unopened.png) · [Application analysis](../../statice-persistent-object-and-database-environment.md)

The stock 8.5 Statice Browser offers Open Database and Query while Current Candidates and Queries are empty.

Source `roadmap-apps/0044-product`, generation 13, 2026-12-06T11:57:09+00:00, 1200 × 900. Action log through record 14, SHA-256 `187f15b8f23ab20b478215258dddd478778f387d53552f59e8d5736be686854d`. Recorded shutdown status `forced-stopped`, forced stop `True`.

| Crop | Raw PNG / RGB | Published PNG / RGB |
| --- | --- | --- |
| `1200x850+0+0` | `4dbeaa38076bf256753992db0f291905daa7d4bdb71e53ad89affa4040e8ce0f` / `249f4375c181aeb6196513f8692a9303eff309917180ba8a98e8d9949ae8bef4` | `69b1c10d3055bc57549e7fea68594977008723581000bb53608cf9ef07cce551` / `54cd08ee307140c84f05a3e2271bfdbc1264a8716f82b1e63c839b7c18b8c666` |

### Statice database reopened on XL1200

[statice-xl1200-reopen.png](statice-xl1200-reopen.png) · [Application analysis](../../statice-persistent-object-and-database-environment.md)

On the separate XL1200, the reopened bank example returns Museum with balance 10 alongside the three original sample accounts.

Source `xl-bank/reopen-24`, 1280 × 1024. Independent XL1200 emulator session using the retained overlay, second boot. The Statice dossier records the disk and overlay evidence. This run has no VLM harness sidecar.

| Crop | Raw PNG / RGB | Published PNG / RGB |
| --- | --- | --- |
| `537x59+204+699` | `748b65961a4e7e3834cc6afd051fc1ba9649c8d8f6f8009394ed09c71cd7525d` / `ec75b6096c340dfeb1dd14c8ec6da891ce54c49579969fba1c5dcf5fc80f4608` | `fdb3309c0929788e304d4af4aa7df0445bf185e8219f866a6a14445f153157e1` / `83cb0585a4ef78b008061fb6919331e46f51cefe0a5d5d8fce11678a5e6cdc1e` |

### Joshua and Jericho inference result

[jericho-grandparent-answer.png](jericho-grandparent-answer.png) · [Application analysis](../../joshua-rule-and-inference-environment.md)

The Jericho grandparent example returns GRAMPS:ME through the stock Listener after Joshua and the example rules load.

Source `roadmap-apps/0015-product`, generation 4, 2026-12-06T11:38:39+00:00, 1200 × 900. Action log through record 12, SHA-256 `b7ce5626981a1ea70b25a5f4535d60970e2ad81ace059791ba7e04acadcebfaa`. Recorded shutdown status `forced-stopped`, forced stop `True`.

| Crop | Raw PNG / RGB | Published PNG / RGB |
| --- | --- | --- |
| `552x52+78+713` | `ede0208da46a551ed49147abb405147dd14a48b1faa4cc47b2589e4f9c44a7e1` / `5cfcf7ef707e7e8fba3c5ad139d39bcf3fb46d80840eece2a8e31d318b5b01f3` | `a3aa13cf8155696d9bd83215e9563ffc403288834e98a9735b55ffb029e31c90` / `958ff9f3ba17f43de76c51d3a5dde5551ed1b5a85992352b55730e264dfc2614` |

### Macsyma activation prompt

[macsyma-password-prompt.png](macsyma-password-prompt.png) · [Application analysis](../../macsyma-421-symbolic-mathematics-environment.md)

Macsyma 421.45 reaches its machine-password check. Algebra could not be exercised in this run.

Source `roadmap-apps/0048-step`, generation 14, 2026-12-06T12:02:38+00:00, 1200 × 900. Action log through record 12, SHA-256 `002b0db77cec9e225829ae49120a5e9c4933781061785f4294545222ea1291b9`. Recorded shutdown status `forced-stopped`, forced stop `True`.

| Crop | Raw PNG / RGB | Published PNG / RGB |
| --- | --- | --- |
| `705x126+30+80` | `5cc8d603cc27b67f5d4affbc8b02534a202f2181355afe6988671af439089309` / `d19ab37e5339481f9349a69143ff152f2858b37743c60640213baf9e0974b607` | `0a2f6a9cbf130b308882f2c772824d283be644a3de9c87ed634ccf81552fe52c` / `d79e62e35ed44450458a16bc5f4c2b823299b85f8910e75671c7c19659c6550e` |

### Schematic-NS interaction pane

[schematic-ns-interaction-error.png](schematic-ns-interaction-error.png) · [Application analysis](../../ns-electronic-design-family.md)

On the 8-bit display, Schematic-NS exposes Edit Schematic, but the interaction pane stops at the Chaos-address calculation before a design opens.

Source `roadmap-apps/0056-product`, generation 16, 2026-12-06T12:08:13+00:00, 1200 × 900. Action log through record 12, SHA-256 `c64ebaf11845a4477cb808167bdabffa7cccc86f84eab019c20b2fcb3b6ea2cb`. Recorded shutdown status `forced-stopped`, forced stop `True`.

| Crop | Raw PNG / RGB | Published PNG / RGB |
| --- | --- | --- |
| `1200x189+0+634` | `519bf0ac68d65d63642f0ec9ad8e156e74f5eb5db22fcf51fc9f7ffb1b7d70a1` / `0b39efb5d5d788a555108434edba50a791a1c2177c0505a190b74a7b5f23a73d` | `630129b20a3804ec616b8cdef1da67101b2ce6d1583288e9f3e49dcd6f013a3b` / `a5adf18bc70c5dfa6cbe6fe954f6d7b4a37d1fdca91893f8e518f0b795e4852c` |

### CLIM Demo tile move

[clim-demo-tile-move.png](clim-demo-tile-move.png) · [Application analysis](../../clim-demonstrations-and-tutorial.md)

In CLIM Demo, tile 15 has moved into the lower-right corner. The gap is now between 14 and 15.

Source `roadmap-clim-apps/0012-step`, generation 1, 2026-12-06T11:41:54+00:00, 1200 × 900. Action log through record 30, SHA-256 `9237e0e7b12e71864c87f425b2c47ce588ecc52e3f585c60e0e8d84bf793b241`. Recorded shutdown status `forced-stopped`, forced stop `True`.

| Crop | Raw PNG / RGB | Published PNG / RGB |
| --- | --- | --- |
| `167x147+198+98` | `918ddeaa3b948b5a1c810f35b2dc506013c46464479413467540008626232ed4` / `3986200de3262243a8397b7483e0cbf0e6a75ccb83ff662dbb9fe2f7dd2d2ee8` | `3a331c0d29bf1beff301f4f93e21e9d54a58767464bbb25ef5d0f9a9be59b9b6` / `5846255e6b10d38b697162cb475651f6d8d375f9a33c90fd30a670735ebf7cd3` |

### CLIM Tutorial puzzle move

[clim-tutorial-puzzle-move.png](clim-tutorial-puzzle-move.png) · [Application analysis](../../clim-demonstrations-and-tutorial.md)

In the fifth compiled tutorial stage, a click on 14 moved two tiles. The gap now follows 13.

Source `roadmap-clim-apps/0024-step`, generation 2, 2026-12-06T11:44:47+00:00, 1200 × 900. Action log through record 28, SHA-256 `c9f1bb28a03478e61f49f577963e4f33b6055f7fedfac84524f4ff2bd0147603`. Recorded shutdown status `forced-stopped`, forced stop `True`.

| Crop | Raw PNG / RGB | Published PNG / RGB |
| --- | --- | --- |
| `324x244+148+98` | `7621270dbcd4e02b4a37e3efaf3c5cef0a6d7637fa3569c62b4230bbb199a5a6` / `a550b444c6d354935f62cf34479fb3b087c384f41777282fab716dcf1bcc7310` | `f9076ab84b60621ef8dde726def0765362bb108740b2ad838c4dafd001eee5f1` / `7a017b6f0f1528a4ab07795fc050fde5868aa7f7f07d06e6436d2b9dd6c15aae` |

### CLIM Tutorial least-squares plot

[clim-tutorial-three-points.png](clim-tutorial-three-points.png) · [Application analysis](../../clim-demonstrations-and-tutorial.md)

The second least-squares tutorial displays three researcher-entered points. Fit Curve is available in the menu. The run verified point entry only.

Source `roadmap-clim-apps/0038-lsq-edit-2`, generation 4, 2026-12-06T12:06:34+00:00, 1200 × 900. Action log through record 14, SHA-256 `7ba19183445fb56ced52e0c975d216871da8efb36f0c0c1404fb613a274b82d8`. Recorded shutdown status `forced-stopped`, forced stop `True`.

| Crop | Raw PNG / RGB | Published PNG / RGB |
| --- | --- | --- |
| `754x564+78+68` | `1095e481af82497fd6bb42b1602a935f6b21ec1ac5d6d8cd0f771047960cc2ff` / `4a08f801ff5aff97c8b5b1c9cf424d3d4ed09a55f6ec4828071c652589cc79bd` | `b31174e35a7640b4bcde5c6973fcf152efad287f021fcb766d2ce68f8e216f1a` / `404ce30645ca63fec96425c1ef199b67c730aa25dc318d83bb8dfa72c2bf7f10` |

### Symbolics C function result

[symbolics-c-result.png](symbolics-c-result.png) · [Application analysis](../../symbolics-c-fortran-and-pascal-environments.md)

The Listener calls the compiled C function in C-USER and receives 42.

Source `roadmap-apps/0066-step`, generation 18, 2026-12-06T12:10:48+00:00, 1200 × 900. Action log through record 14, SHA-256 `0ad8c480cc5a0e7a3dbb45eabe09e7b00bec7b2d6c9d254042c92497a776d371`. Recorded shutdown status `forced-stopped`, forced stop `True`.

| Crop | Raw PNG / RGB | Published PNG / RGB |
| --- | --- | --- |
| `433x29+82+735` | `0232d9a30d12d9428f292a15a7a07b1cae8682e258309ac969eee80769fff056` / `231e1bfa4dec4d322cf05dbcf522402ae443132d2f4686ff95646085bfc51637` | `7a0199a80d070f7ad6929f54adb8fac98a536be131c38a8e990f1f56f5659e3e` / `140cfebeadcdf6fc7ffa74d99c802d0ae8ce35145275b6557a8e5948def90dd4` |

### Symbolics FORTRAN function result

[symbolics-fortran-result.png](symbolics-fortran-result.png) · [Application analysis](../../symbolics-c-fortran-and-pascal-environments.md)

The compiled FORTRAN function MUSEUM42 returns 42 through the FTN-USER package.

Source `roadmap-apps/0070-step`, generation 18, 2026-12-06T12:11:34+00:00, 1200 × 900. Action log through record 22, SHA-256 `266e2adc1ef8d3ccce6dcdc2ebad56ccbfcf0bd0f65330420b91b473a32aa1c3`. Recorded shutdown status `forced-stopped`, forced stop `True`.

| Crop | Raw PNG / RGB | Published PNG / RGB |
| --- | --- | --- |
| `468x29+82+735` | `ad3d287ad1984b23d0000acc088c3060f9e7fc5f0b8c24a3d76899efd41032c0` / `2cc0f9f23a6eba416640202f3d005a23be038f32c2f98a8d167dabac563ce49b` | `70eb52ef70994305a5cd03fc45ab777bf8a4169c48bd5c05a400e373970321df` / `9cfadc3c3b7f82372bab2c67332937c5bcc24d2d2c54d4a186403a00b7227fb7` |

### Symbolics Pascal program output

[symbolics-pascal-result.png](symbolics-pascal-result.png) · [Application analysis](../../symbolics-c-fortran-and-pascal-environments.md)

PASCAL:EXECUTE runs MUSEUM42. The program prints 42 and the executor returns NIL.

Source `roadmap-apps/0074-step`, generation 18, 2026-12-06T12:12:06+00:00, 1200 × 900. Action log through record 30, SHA-256 `930f4049ad9d76c4f25b7d5f8fca401c39d5ec442c9b4f36b4758dc26e01ae07`. Recorded shutdown status `forced-stopped`, forced stop `True`.

| Crop | Raw PNG / RGB | Published PNG / RGB |
| --- | --- | --- |
| `495x29+82+735` | `005295f7f6001004dda03bcd9ed641b18d95261c2a0bdb5f979fb34ce1f05287` / `d1a63d2083a51551522865fb836f1287148e513000394d3863f0efc04fce618d` | `7d2e8bce8cc2973b2fe390b3e672a24e29bcad9c85b5c861abffe71205151c3e` / `a68cbae2553171c95129c295e845e8775af5ae69ca0a54aaa2299ccc01563ee5` |

### Who Calls lookup

[who-calls-verified-caller.png](who-calls-verified-caller.png) · [Application analysis](../../genera/application-enablement-roadmap.md)

The Who Calls increment finds SI::WHO-CALLS among callers of the tested lookup function.

Source `roadmap-who-calls/0001-verified-caller`, generation 1, 2026-12-06T11:16:46+00:00, 1200 × 900. Action log through record 2, SHA-256 `429269b7fd03bf7b11d229a06fd3bcce8c2498a4870a04f848f065c0cf72ac61`. Recorded shutdown status `forced-stopped`, forced stop `True`.

| Crop | Raw PNG / RGB | Published PNG / RGB |
| --- | --- | --- |
| `1085x44+82+681` | `8526e34a521162c31e161580c44c20ec0d606eddd2ee9768a055bdd3f3b9637b` / `4db4a4e50b214d868b613e9bce2777ae46b0b7abc013c9f5f0161b71893048e0` | `dec9d8511993375efb90efab00265c434cbad30d9714eb2177033b3b24dc6eb4` / `2df635f75062005330b3b808b94812cf2325eba0a6255cb3e4f8fa0c19669a2b` |

### Namespace Editor save confirmation

[namespace-curator-save.png](namespace-curator-save.png) · [Application analysis](../../genera/namespace-administration-and-editor.md)

The Namespace Editor confirms that the primary saved CURATOR in MUSEUM. The separate cold-boot lookup verifies persistence.

Source `roadmap-apps/0112-step`, generation 24, 2026-12-06T12:24:09+00:00, 1200 × 900. Action log through record 16, SHA-256 `bc971bc7c3a1d15cefc8958c17706bbf66507691888a7147f2e804720c5680fa`. Recorded shutdown status `forced-stopped`, forced stop `True`.

| Crop | Raw PNG / RGB | Published PNG / RGB |
| --- | --- | --- |
| `760x137+272+708` | `358c99fce2cd4adbb8c16058e088c75883fee78cbf66ce6ca66e7dc331a8a394` / `5c02b5c27bbf70cd27a782306723ab72981ff932d31b52702691e21ef9377472` | `3856ba4b32965d90a5495ccae2f5b69d1742d89f6db2c980ffbd27e45ad33fc6` / `3a213856043eafd3c4a7d80a4d794ad304c9e5965a859494dd86fa8581231786` |

### Zmail delivery to CURATOR

[zmail-delivered-message.png](zmail-delivered-message.png) · [Application analysis](../../genera/zmail.md)

Zmail reads one message from CURATOR’s private Unix mailbox. The synthetic subject and body carry the tag sent over SMTP.

Source `roadmap-apps/0129-step`, generation 29, 2026-12-06T12:34:01+00:00, 1200 × 900. Action log through record 12, SHA-256 `da3ea1f2baf262012b60159029067033c638b49a533fa0a1c29abfb16c7e6c3c`. Recorded shutdown status `forced-stopped`, forced stop `True`.

| Crop | Raw PNG / RGB | Published PNG / RGB |
| --- | --- | --- |
| `1200x422+0+393` | `80508a43acaaa86c92668ca56ec676abcce4c5913775f507b5bb0258faf9748c` / `19a0c87756229d8adf12c40354bbb426763293fe5b98637ea6ecec64f2ed05d6` | `af7e734b0decfea7ca224703eb0969185090fd7b32d2e86a99ccd42df920a768` / `8625d8cb8112b976ec5b3d6dacd86deeb830673ad4ee62ccc4a84f8fc7e7402f` |

### S-Record options file

[s-record-options-file-error.png](s-record-options-file-error.png) · [Animation world analysis](../../genera/preservation-media-cross-check.md#booting-the-animation-chain-and-starting-s-record)

Source `xl-animation3/boot-33`, 1280 × 1024. The independent XL1200 emulator ended after capture without an observed guest shutdown. The linked dossier identifies the disk, increment chain, emulator and startup sequence.

| Crop | Raw PNG / RGB | Published PNG / RGB |
| --- | --- | --- |
| `778x205+365+545` | `03d0d538772dd1563b5ea73adc935a473bb669134ed58ddfd7f8ba3f22994470` / `a9bac60eaab4066234aea902260a01aa04306e14a298adfcd35652a09914f12a` | `eb1a0911540d3f59dbc270b145ad0f6d09837d7ecf780e4c8064a15154a55740` / `a1d04ddebbeb19ca23cf09a79af9f007e818a48dd132b3dabb1ebc6c5ee84877` |

### XL1200 File System Maintenance

[xl1200-file-system-maintenance.png](xl1200-file-system-maintenance.png) · [Application analysis](../../genera/fsedit-and-file-system-maintenance.md#runtime-and-screenshot-status) · [World, disk, emulator and shutdown](../../genera/preservation-media-cross-check.md#census-of-the-mounted-xl1200-filesystem)

Private Xvfb root `xl-fs-inventory/boot-157.png`, 1280 × 1024, December 6, 2026 at 16:08:02 UTC. After the filesystem census, F1 then F sent Select F. The crop shows only the eight initial controls. Select L returned to the Listener. The guest acknowledged Halt Machine before host termination.

| Crop | Raw PNG / RGB | Published PNG / RGB |
| --- | --- | --- |
| `1024x38+128+106` | `1e0102991c672ecf7a5b4c5980c07501327bcc4ce24837af3a19eb2727832186` / `97476d5487218f27cd9cac181c3f87987e9efa7e81335eac9c0f165f5ff7e2f6` | `3c9bbf46da51fe013a62e84b41d45ee78376f23be2fb95d5a796aed9893b181a` / `323c71b8a8431293fd26037290190339f88470b39bf4bc94bbf9d449e87535cd` |

Credit Symbolics and the respective rights holders. No endorsement is implied. The image is excluded from the project licenses. [Specific publication review](../../screenshot-publication-rights-review.md#xl1200-maintenance-menu)

### XL1200 FSEdit directory menu

The [directory-menu crop](xl1200-fsedit-directory-menu.png) records the thirteen choices for an open local LMFS directory. [Application analysis](../../genera/fsedit-and-file-system-maintenance.md#tree-entry-and-contextual-menus-on-the-xl1200) · [Image-specific review](../../screenshot-publication-rights-review.md#xl1200-fsedit-directory-menu)

Private Xvfb root `xl-fs-d18-tree/open-dir.png`, 1280 × 1024, 2026-12-06 17:52:17 UTC. One boot of the [8.3 fat-init profile](../../genera/preservation-media-cross-check.md#booting-the-default-world-and-exercising-its-listener) used the read-only disk and PROM, 8 MW, Bubblewrap private namespaces, SDL X11, Xvfb with TCP and MIT-SHM disabled, and a new writable overlay. FEP Hello, Boot, Select F, Tree Edit Root Left, local login, Right on the closed lispm directory, Open, then Right on a file, leave its menu and Right on the expanded lispm row. The unscaled crop retains the menu border and omits the surrounding listing. At session end Select L returned to the Listener. Halt Machine with Yes reached the FEP prompt. Host SIGTERM then ended the emulator with exit status 0.

| Crop | Raw PNG / RGB SHA-256 | Published PNG / RGB SHA-256 |
| --- | --- | --- |
| `235x232+528+146` | `b380c86f7a78b6235574ec81fb43c10089fd800232fa4138cc0deedcce9e4165` / `dd835bf5415e4ec0d618bb181b07c498e3e6cac55fbfde4aa030cfaca393cd14` | `91d886a83f025dbb1d067d4dce46c06cf38ec67e4f1e6272c49d55468314a95c` / `f29fac49b22d4e8d51e5d0fa7bbfaef204e2e5c00876ec15497a98270a8ae157` |

Session SHA-256 identities are `008d794401f6a8638a61753f2643a30648b79c079aff94595223be47e34881a0` for the full action log and `9f1a23899579b285c78f430ee67a91623c6c36391a0bf9aa02ef76ef32591b44` for the final overlay. The emulator executable, core shared library and clean-room PROM have respective hashes `076cfa15b765fd28d8d15e2366897f297f379b105a65804a569510feba9de82f`, `c90e80fac1f9dd271daade2a8040d8e81a31f04d48722e5a435baf7347a24a3a` and `36321788fe8f6c6fbb72807c92ebd4c0c11cd1630725008a9fa690c0556ce197`. Credit Symbolics and the respective rights holders. No endorsement is implied. This image is excluded from the repository licenses.

### Runtime identities for these crops

Each VLM capture used the private Xvfb main window. The per-capture action digests above identify the input history. The run and sidecar retain window selection, toolchain versions, private mount and network configuration, and observed X and time-service checks. Base and private world hashes below are their start-of-run identities.

- Base world (roadmap-apps g10, roadmap-apps g13, roadmap-apps g14, roadmap-apps g16, roadmap-apps g18, roadmap-apps g24, roadmap-apps g29, roadmap-apps g4) `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672`
- Base world (roadmap-clim-apps g1, roadmap-clim-apps g2, roadmap-clim-apps g4) `1aa7f16c3a3573b8dc4c49b16cf70e99f8884740dcc63def1b7d74175fc9f829`
- Base world (roadmap-who-calls g1) `40e86b3029c4d098c7e97e3c16af16c0da5223d0356357312b7c4ca75043262c`
- Private world (roadmap-apps g10, roadmap-apps g13, roadmap-apps g14, roadmap-apps g16, roadmap-apps g18, roadmap-apps g24, roadmap-apps g29, roadmap-apps g4) `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672`
- Private world (roadmap-clim-apps g1, roadmap-clim-apps g2, roadmap-clim-apps g4) `1aa7f16c3a3573b8dc4c49b16cf70e99f8884740dcc63def1b7d74175fc9f829`
- Private world (roadmap-who-calls g1) `40e86b3029c4d098c7e97e3c16af16c0da5223d0356357312b7c4ca75043262c`
- Debugger (all selected VLM runs) `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a`
- vlm_sha256_at_exec (all selected VLM runs) `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`
- ifconfig_preload_sha256_at_exec (all selected VLM runs) `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7`
- x_compatibility_preload_sha256_at_exec (all selected VLM runs) `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1`
- time_server_sha256_at_exec (all selected VLM runs) `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb`
- config_sha256_at_exec (all selected VLM runs) `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086`

## Additional Genera applications

Each still is a native-scale pixel crop of the Genera main window. Session `roadmap-apps` uses stock 8.5, and `roadmap-clim-apps` uses the CLIM increment. Session `roadmap-color-clim` uses the Color CLIM increment. The [capture-specific rights review](../../screenshot-publication-rights-review.md#additional-genera-applications) applies together with the attribution and license exclusion above. Crops use width × height plus x and y offsets. The source and published pixel hashes use uncompressed 8-bit RGB. Each sidecar joins the ordered actions to the private runtime identities.

**Generation 31 runtime.** Private VLM under Bubblewrap, private network with NFSv2, no external route, MIT-SHM disabled. Main window 1200 × 900 at (72, 55). Guix channel `230aa373f315f247852ee07dff34146e9b480aec`, Python 3.11.14. Final status `forced-stopped`, forced stop `True`, confirmed-stall flag `True`.

- Base VLOD `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672`
- Private VLOD `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672`
- Debugger `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a`
- vlm_sha256_at_exec `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`
- config_sha256_at_exec `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086`
- ifconfig_preload_sha256_at_exec `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7`
- x_compatibility_preload_sha256_at_exec `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1`
- time_server_sha256_at_exec `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb`

### Distribute Systems

[Published crop](distribute-systems-specify.png) · [Application overview](../../system-construction-patches-worlds-and-distribution.md#distribute-systems-on-open-genera-85)

The empty specification appears beside Add System Specs, Generate Plan and Write Distribution. The selected medium is Tape. Implementation evidence: `distribution/distribute-frame.lisp.~4040~`.

- Generation 31, `0140-survey-Distribute-Systems`, 2026-12-06T12:42:56+00:00. Action log through record 8, SHA-256 `0cbefc334884e95e476793e05d2f2568e36c5e9a6c3e359e20b41845f31e1a80`.
- Raw PNG `186ac7f12229889a2e038513733cbbdcefdb22473c58d31ba5d2464446aed57d`, RGB `077f484bc45cc747811f3452e10b66f1e7fc158db6330b3c3e0810f3366f7970`.
- Crop `838x258+0+0`, PNG `abc04c367cc15aaf0eec3876071bda082933c1710fef41dfa51ab26061e2ef5b`, RGB `2b5510400e89fb717c838fa5be28a8aadbc4e23260c97adc9c76a619ff78c8a7`.

### Restore Distribution

[Published crop](restore-distribution-initial.png) · [Application overview](../../system-construction-patches-worlds-and-distribution.md#restore-distribution-on-open-genera-85)

Restore Distribution offers separate Initialize Restoration and Perform Restoration commands above the empty system list. Implementation evidence: `distribution/restore-frame.lisp.~4029~`.

- Generation 31, `0141-survey-Restore-Distribution`, 2026-12-06T12:43:02+00:00. Action log through record 12, SHA-256 `2434e065c1751c92264087406ce181fa1909ab8b0bbbe4105d899da9c1373e02`.
- Raw PNG `21bdb1166b573ca60bfd28873dc1db3a64ade0b95bed6c9a35876ba626dd782b`, RGB `3a95b87af4597047239d32653e66cdebbca81775c10702be2e38bcad052acbb4`.
- Crop `615x291+0+0`, PNG `e73c0c15db6510dc03de7c8d082bc1e989e155fd73dc6bb6f9bc6e7ce8af3b07`, RGB `305b492f01f5fb826e442afd979db3d1c4d4537bc43cdc5203cef8b4c1fc4015`.

### Select Key Selector

[Published crop](select-key-selector-assignments.png) · [Application overview](../../genera/activities-and-system-menu.md#select-key-selector-on-open-genera-85)

Twelve bindings appear on the right. File Server and Keyboard Control appear among the activities on the left without assigned keys. Implementation evidence: `window/select-select.lisp.~4011~`.

- Generation 31, `0143-survey-Select-Key-Selector`, 2026-12-06T12:43:16+00:00. Action log through record 20, SHA-256 `6cc02a10e3fe37cf295f3f6cbacf6bb6163c8f65b2432460cfcfcd826b50d32f`.
- Raw PNG `f9e06cf38b7eeca5f4dc3a2176cb5d310c6393bfdb81ad4bb196656e17d2bbcf`, RGB `e402706be1b24f61596284ad3a5badf143859bea563515edb3bc19f6b70904ba`.
- Crop `780x495+0+0`, PNG `9fd5962cbd19e48013e27f2303d8f368d21db85574a75ebbd052b91445c1b755`, RGB `42717f0372948e6d6e128037c29238e9427d523e141d90d5de70fd4b22fa2661`.

### Keyboard Control

[Published crop](keyboard-control-console-check.png) · [Application overview](../../rpc-embedding-ux-and-macintosh-integration.md#keyboard-control-on-open-genera-85)

The Listener reports that Keyboard Control cannot use this unrecognized keyboard. The configuration frame was unreachable on this VLM console. Implementation evidence: `embedding/keyboards/keyboard-control.lisp.~9~`.

- Generation 31, `0142-survey-Keyboard-Control`, 2026-12-06T12:43:09+00:00. Action log through record 16, SHA-256 `b49656199b28e96d8d06539bc05df6a49816683aff13a77025f57c67168dbe12`.
- Raw PNG `b0b209a239d71398f622394038158e4feda564e5e603eb9b3a6e90febbaefe71`, RGB `cc7ce05ebfd25bcd1f630baadf0e628b34faed5996aae8d65ef46ff4cde89730`.
- Crop `700x31+82+749`, PNG `f28a3ad6bca203eea310c976b43aa01f6faa8210dc668cf86b5d9a4c22e438f2`, RGB `9033a5e35ac810056de2c28c5d92013ccb7641ab95f8f70f5a61eabe7f02e9a0`.

### File Server

[Published crop](file-server-idle-status.png) · [Application overview](../../background-services-and-operations-dashboards.md#file-server-on-open-genera-85)

The idle dashboard reports No Shutdown scheduled beside the three shutdown controls. Its log and error panes contain no entries. Implementation evidence: `io/server-util.lisp.~1532~`.

- Generation 31, `0144-survey-File-Server`, 2026-12-06T12:43:23+00:00. Action log through record 24, SHA-256 `ab95a001a8f3e910cfd2ac7c90abb01a3a5fb084881d7c2994684ff351ab7f23`.
- Raw PNG `c9f8e0071b3ad1a977e965cc2181d22cc7f0103f09047938f82ed3d3ca4506d7`, RGB `350d0dcd0df99b7d11ea0f8beb29c1ba01a5654d630a952786ba2159c17538ec`.
- Crop `716x206+0+403`, PNG `a4db7009daa14634d0d4b37e04013ad9bfbb6cf5286c53a045df0d634e9d3c7d`, RGB `637fdab1c608d4853d3fe6ca872dca1d01288235b2f0b9a75b1e52512ba92662`.

**Generation 35 runtime.** Private VLM under Bubblewrap, private network with NFSv2, no external route, MIT-SHM disabled. Main window 1200 × 900 at (72, 55). Guix channel `230aa373f315f247852ee07dff34146e9b480aec`, Python 3.11.14. Final status `forced-stopped`, forced stop `True`, confirmed-stall flag `True`.

- Base VLOD `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672`
- Private VLOD `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672`
- Debugger `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a`
- vlm_sha256_at_exec `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`
- config_sha256_at_exec `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086`
- ifconfig_preload_sha256_at_exec `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7`
- x_compatibility_preload_sha256_at_exec `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1`
- time_server_sha256_at_exec `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb`

### Abacus

[Published crop](abacus-value-42.png) · [Application overview](../../genera/genera-hacks-demonstration-suite.md#abacus-on-open-genera-85)

The Abacus displays the researcher-entered value 42 as four raised lower beads in the tens column and two in the units column. Implementation evidence: `demo/abacus.lisp.~4011~`.

- Generation 35, `0154-abacus-value`, 2026-12-06T12:46:51+00:00. Action log through record 24, SHA-256 `65c0f4f5fbb54d94bbacf610e59158aa7341be4e31c332615d6a58985ecf8b61`.
- Raw PNG `10c11c3f00bc94974f146e96ef3fafd610ce74cd63d6219b097bdb4e1665a445`, RGB `8f888d2a975f4144e81a56895bbfa0d42bac58fa279637c5c54dfa91b7e93d5b`.
- Crop `577x316+64+65`, PNG `962bf21ae911631f93dd19b388161aa3466970b7f498c92201051e61df9a653f`, RGB `bb615e339de01420043edd2ebb94120f1ddf4971e9d26c6c9e2d4bdf65494256`.

### Multiple Hollerith Editor

[Published crop](hollerith-card-input.png) · [Application overview](../../genera/genera-hacks-demonstration-suite.md#multiple-hollerith-editor-on-open-genera-85)

The cut corner orients the simulated card. Punch marks occupy the leading columns after typing MUSEUM. Implementation evidence: `demo/hcedit.lisp.~4011~`.

- Generation 35, `0153-punched-museum`, 2026-12-06T12:46:41+00:00. Action log through record 12, SHA-256 `ea8d39e9e64afb6bde73e4df3e2e896c683b0eed4ab06a8a66670acefe5c6898`.
- Raw PNG `ebe2631f3a7d73bd1192cdf159be73f113a546c8fc1da440f36ae4892a5ec420`, RGB `152579ae11dcc6a76bbc9b132afe14282667c8307fa88a064da997db59bacd71`.
- Crop `779x221+0+284`, PNG `a0a946e283ef0a3a37eb7f245bc0e19c0083b3fd535fe1d6e79c178d1217f4b2`, RGB `f6340969771a0f13a2a8040df96f6db58b37f4545486e8df812879f7831be85f`.

**roadmap-clim-apps, generation 8 runtime.** Private VLM under Bubblewrap, private network with NFSv2, no external route, MIT-SHM disabled. Main window 1200 × 900 at (72, 55). Guix channel `230aa373f315f247852ee07dff34146e9b480aec`, Python 3.11.14. Final status `forced-stopped`, forced stop `True`, confirmed-stall flag `True`.

- Base VLOD `1aa7f16c3a3573b8dc4c49b16cf70e99f8884740dcc63def1b7d74175fc9f829`
- Private VLOD `1aa7f16c3a3573b8dc4c49b16cf70e99f8884740dcc63def1b7d74175fc9f829`
- Debugger `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a`
- vlm_sha256_at_exec `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`
- config_sha256_at_exec `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086`
- ifconfig_preload_sha256_at_exec `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7`
- x_compatibility_preload_sha256_at_exec `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1`
- time_server_sha256_at_exec `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb`

### Address Book

[Published crop](clim-demo-address-book.png) · [Application overview](../../clim-demonstrations-and-tutorial.md#address-book-on-open-genera-85)

The names pane and selection command identify Museum Curator. Implementation evidence: `demo/address-book.lisp.~38~`.

- roadmap-clim-apps, generation 8, `0047-exercise-address-book`, 2026-12-06T12:53:25+00:00. Action log through record 16, SHA-256 `a47f24e10e9b56a016be4d90d729a41239f6475a55f08419e2c93e0d6c7f0a61`.
- Raw PNG `d84e95082e5abc13673b3eaa6a0e967f3a0a0b27901ac7e0f2f391a42026e720`, RGB `a742ab33b74646bcce01ae266acf9d0ebd2cbe4e2240aa08b1d81d09b962bf25`.
- Crop `740x310+100+80`, PNG `5b5990ff064073b1293ad7bdfc977051322092cce64977f6155081150419874c`, RGB `5179bce3b39fb8bbee3cc7e4b107c94510bc875dfec9e28fe596b6d0cbfc8310`.

### CLIM CAD Demo

[Published crop](clim-demo-cad-demo.png) · [Application overview](../../clim-demonstrations-and-tutorial.md#clim-cad-demo-on-open-genera-85)

The Setup circuit displays inputs A through D and their connections. Implementation evidence: `demo/cad-demo.lisp.~175~`.

- roadmap-clim-apps, generation 8, `0048-exercise-cad-demo`, 2026-12-06T12:53:37+00:00. Action log through record 24, SHA-256 `b6e7e87485c726b235342e0c270669b7f1043f97274ba00800cbfd834a6e5329`.
- Raw PNG `4dd1bad9bb75c8e1b205ea1407356e3b33f100cacc99b8aab3eff7deb67071b7`, RGB `33320f0e31894b97d6d15dbc83556578bbc2e7907398ca2afae9e9f23c8d5f90`.
- Crop `740x550+100+80`, PNG `1a5b8486b37d16480a99ebd929665cd341a7e39740eaf0236f6c5c9e28469821`, RGB `76045cb3afceac52748aa8b66112343045bb7caf587a435c5ff8ad244ae8c3b0`.

### Thinkadot

[Published crop](clim-demo-thinkadot.png) · [Application overview](../../clim-demonstrations-and-tutorial.md#thinkadot-on-open-genera-85)

The left chute is outlined above the updated diverters and left exit marker. Implementation evidence: `demo/thinkadot.lisp.~38~`.

- roadmap-clim-apps, generation 8, `0049-exercise-thinkadot`, 2026-12-06T12:53:48+00:00. Action log through record 32, SHA-256 `425ddfac2212cc7a6b0f5518530faad24ed24c3e366cd9f0cb27e6823c95b2a3`.
- Raw PNG `fae4ee1c5c3367c43ede08ce3240bf750817db68b9f48a3f8caf9ad9c61c9be4`, RGB `f1c3144e1d59f04e063762d2d45a6c2548523bede4ed8bcc57bc1889780709f7`.
- Crop `740x550+100+80`, PNG `6df560cc7b03e99fe3c4de04ba8ccb5c9260f426e274d6702e825f6ebe8409d9`, RGB `79b6d20a87abdf1771962cffcbd102ebb8f49a3f9d72eb0920b8fc3ca8bcb364`.

### CLIM Lisp Listener

[Published crop](clim-demo-lisp-listener.png) · [Application overview](../../clim-demonstrations-and-tutorial.md#clim-lisp-listener-on-open-genera-85)

Two return values and the empty-input diagnostic share one CLIM interaction pane. Implementation evidence: `demo/listener.lisp.~137~`.

- roadmap-clim-apps, generation 8, `0050-exercise-lisp-listener`, 2026-12-06T12:54:01+00:00. Action log through record 38, SHA-256 `40728aa631349ed38245096fbf681c618ddccc5ad67da76ae9e3ae43a31464f8`.
- Raw PNG `b0d77e0462a371da400aafc42269f5aab63a21cb2e9d0ef829f664d816fff63b`, RGB `a7a94c47082ac815d5ca2dbd74dbdc7f91cb068e0c1145d18e8e6b8279cdbda4`.
- Crop `400x107+100+80`, PNG `5b90c08fee1eafdea23758a52fd81c45ee09cb82568f00fdf5a3e9938ceae0e2`, RGB `709605ab4768a708028b1ad8e23779d7cfb8cd3cd146a0d601c6311983da4985`.

### CLIM Plot Demo

[Published crop](clim-demo-plot-demo.png) · [Application overview](../../clim-demonstrations-and-tutorial.md#clim-plot-demo-on-open-genera-85)

The city plot appears above the graph options and their source data table. Implementation evidence: `demo/plot.lisp.~26~`.

- roadmap-clim-apps, generation 8, `0051-exercise-plot-demo`, 2026-12-06T12:54:12+00:00. Action log through record 42, SHA-256 `cda4a123efa98d8b2e3f09850e1760fb3cef7d6419635c2e40bfa059c8960f02`.
- Raw PNG `b3042804b8e7f15082ed6a3770af8478e6dacdb775b105242f4c65c339447c75`, RGB `aa6c17eabfb02615811431730bdd81eed483f923f766ff73a0695613d0682e0f`.
- Crop `740x550+100+80`, PNG `d171de4280d2b0b3938423ab10b8503560eb84b9f9a2b4e1d816323867721ecb`, RGB `fdb9586dc5746648ea7b1aa52d145cd57bae3a86d6a6bd77ab3b878197a57b65`.

**roadmap-color-clim, generation 2 runtime.** Private VLM under Bubblewrap, private network with NFSv2, no external route, MIT-SHM disabled. Main window 1200 × 900 at (72, 55). Guix channel `230aa373f315f247852ee07dff34146e9b480aec`, Python 3.11.14. Final status `forced-stopped`, forced stop `True`, confirmed-stall flag `False`.

- Base VLOD `c3c1f6a697be88f6c754957de3fcb6eebc915a1447befa692d4aae0baec016c4`
- Private VLOD `c3c1f6a697be88f6c754957de3fcb6eebc915a1447befa692d4aae0baec016c4`
- Debugger `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a`
- vlm_sha256_at_exec `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`
- config_sha256_at_exec `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086`
- ifconfig_preload_sha256_at_exec `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7`
- x_compatibility_preload_sha256_at_exec `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1`
- time_server_sha256_at_exec `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb`

### Zmacs Dired

[Published crop](genera-dired-directory.png) · [Application overview](../../directory-difference-and-buffer-editors.md#zmacs-dired-on-open-genera-85)

Dired lists catalog.txt and observations.txt in the private example directory. Implementation evidence: `zwei/dired.lisp.~465~`.

- roadmap-color-clim, generation 2, `0001-survey-dired`, 2026-12-06T12:55:21+00:00. Action log through record 8, SHA-256 `8588aec4c51f26c763457a988d474381dc5b4e81c439fd7abbc73c0ce0c6a103`.
- Raw PNG `bbd32fbaad0e830a247c1582dffc174d8476237b360fc0c82052833c7a5d0520`, RGB `dcb0566c244f2e71a953398286ecacff30355c6a82344b9ac5172e929db44c64`.
- Crop `785x81+0+0`, PNG `92b5edead163b2c95cd8b679153c9838a8a1169f571db3ca59b8b15c7d6daa87`, RGB `4e2ada0885247cd2966547c50ee6bce913b1627d4460796df37a78cb17601177`.

### Bitmap Editor

[Published crop](genera-bitmap-drawing-controls.png) · [Application overview](../../bitmap-stipple-and-raster-paint-editors.md#bitmap-editor-on-open-genera-85)

The lower edge of the blank raster sits above drawing, transform and gray-plane controls. Implementation evidence: `bitmap-editor/bitmap-editor.lisp.~284~`.

- roadmap-color-clim, generation 2, `0005-survey-Bitmap-Editor`, 2026-12-06T12:55:53+00:00. Action log through record 18, SHA-256 `6ef1717e6bf9a2b0131647d75513622effe17890e1866ca77450bff1c1d41d6a`.
- Raw PNG `c5cb5081c0aba10d0b10a7199a4a708dd10a4d5d23133b680303efa894566288`, RGB `e3bdaf8b8e7f81d28e41d28679f4471a7306e0c9cbba676bcd37d48c5f6c8bd4`.
- Crop `1200x150+0+660`, PNG `c1ed9a8ecc25b586186f8809a4a36b485d67952c80f941745d3a2173824a9ed6`, RGB `60e190fe4e0f39ec0e71d7927b1c686ac42bebd58c9e7b6760fc5d295afa6266`.

### Stipple Editor

[Published crop](genera-stipple-sample-diagnostic.png) · [Application overview](../../bitmap-stipple-and-raster-paint-editors.md#stipple-editor-on-open-genera-85)

The Stipple editor debugger offers to skip redisplay of pane SAMPLE. Implementation evidence: `bitmap-editor/stipple-editor.lisp.~15~`.

- roadmap-color-clim, generation 2, `0006-survey-Stipple-Editor`, 2026-12-06T12:56:00+00:00. Action log through record 22, SHA-256 `0cccb9932c41c933414d7133ca9be69ad0885b6eb962a989d5ffadcdcf924e0b`.
- Raw PNG `6a4b5743f53a456a885e17fd4d3fd971ba155da95bd4e860157c8f230e3ee0cd`, RGB `143aa1930fbc3a732167878f8b38590ab8421dbf17310c11b5e735c116e8e780`.
- Crop `500x330+0+0`, PNG `a9615f8e5426e091f7bd6d8838da4d1b8c3e84f089d9917675884da664e1183e`, RGB `38d33e1ad3c440f053536752063c91a820f1703b9b626aebffdf10de84853969`.

### Font Editor

[Published crop](genera-font-editor-controls.png) · [Application overview](../../fed-and-font-editor-generations.md#font-editor-on-open-genera-85)

Font Editor displays its raster controls and character operations beside the empty grid. Implementation evidence: `bitmap-editor/font-editor.lisp.~124~`.

- roadmap-color-clim, generation 2, `0007-survey-Font-Editor`, 2026-12-06T12:56:07+00:00. Action log through record 26, SHA-256 `25bdf2374216f8b81ce2768256e45bb1577ff743217c648586782ccd18aeb5e9`.
- Raw PNG `1ce0490b986ae46b556e39b89066391ea3de86619746c9e0db0368003e6dd58a`, RGB `80277eb1147aaf7f52087f2915db1e0a71ed48f96cc33098a08e9992c16d3b23`.
- Crop `840x307+360+0`, PNG `ac1462f38100362f28c6ca0d9bf4e2840738d7beba8ee52f1ec1e6d6e2e531ed`, RGB `45ec241970ecc7275f72b58cbd73a1c807eb2edd2a59841eab19da4a7469e648`.

### Graphic Editor

[Published crop](genera-graphic-editor-controls.png) · [Application overview](../../genera-graphic-editor-and-structured-drawing.md#graphic-editor-on-open-genera-85)

Graphic Editor opens with drawing, selection, transform and view controls beside the canvas. Implementation evidence: `graphic-editor/graphic-editor.lisp.~351~`.

- roadmap-color-clim, generation 2, `0008-survey-Graphic-Editor`, 2026-12-06T12:56:14+00:00. Action log through record 30, SHA-256 `59cb38ac80be2d35b4174ddbe3638a7a646a9052a514ee4257b454b848bffd6c`.
- Raw PNG `54f26e09c30f2d18f605a2574806a5d868249189cb82ad0d97d4d221a394c142`, RGB `489cf5094a38abb311b731183423e3b7a8d600b4474a8a58a39f13b36f4752a6`.
- Crop `906x366+294+0`, PNG `e7a109b32ba76ec4dc809a49e5aee08d502e573032c09a4c961233102a856e5e`, RGB `69bbeaef1fa7a9b67e26ae97af20326d3920c797df55f725d2b9329278e6dcb8`.

**roadmap-color-clim, generation 3 runtime.** Private VLM under Bubblewrap, private network with NFSv2, no external route, MIT-SHM disabled. Main window 1200 × 900 at (72, 55). Guix channel `230aa373f315f247852ee07dff34146e9b480aec`, Python 3.11.14. Final status `forced-stopped`, forced stop `True`, confirmed-stall flag `True`.

- Base VLOD `c3c1f6a697be88f6c754957de3fcb6eebc915a1447befa692d4aae0baec016c4`
- Private VLOD `c3c1f6a697be88f6c754957de3fcb6eebc915a1447befa692d4aae0baec016c4`
- Debugger `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a`
- vlm_sha256_at_exec `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`
- config_sha256_at_exec `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086`
- ifconfig_preload_sha256_at_exec `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7`
- x_compatibility_preload_sha256_at_exec `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1`
- time_server_sha256_at_exec `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb`

### Metering Interface

[Published crop](genera-metering-empty-history.png) · [Application overview](../../metering-and-performance-analysis.md#metering-interface-on-open-genera-85)

The empty run history appears above the six command choices and first-run prompt. Implementation evidence: `metering/interface/mi.lisp.~229~`.

- roadmap-color-clim, generation 3, `0011-survey-metering`, 2026-12-06T12:57:36+00:00. Action log through record 10, SHA-256 `0609ccde9a901e5dec219ebb70a1dbf07dfc2bd341acc2c42d256a08f8a3abb4`.
- Raw PNG `63176618067102eb1ca58aeb7dc9a22e8497e5508723087d78047e695983e9f7`, RGB `e2a5cbd98ace5a3d09a6374ced5960dc0150b6739c37ae580f858aa40d759612`.
- Crop `1200x293+0+0`, PNG `afeba5ba2a0a95e774e7f49dbaf66a2edb517e0a5ea3e20ee92afcfc91c8d8ee`, RGB `f964296db9f60eda1e5aecc5c658c3593f597b4b088559405301b6a3d20e3600`.

## Converse private reply order

[Reviewed crop](converse-private-reply.png) from stock Genera 8.5 System 452.22, session `d09-private-converse-20261206`, generation 1. CURATOR sent a QSend to synthetic FELLOW, received the peer reply, issued QReply, then opened Converse. Capture `0006-conversation` at 2026-12-06T16:07:14Z shows main X window 4194310, `Genera on EXHIBIT`, 1200 × 900 at (72,55). The crop preserves the original pixels at (19,96), measured from the capture's upper left. Its only edit is the rectangular crop.

| Evidence | SHA-256 |
| --- | --- |
| Source PNG | `ecda00fdafc84a876d903765c58fbc4a2c1151a7963a3a52749b1367967cc496` |
| Source RGB | `471da4fc1d505f7d179e927436e0262cfeef852585b96b4a75f9b913186fb5f6` |
| 430 × 125 crop PNG | `a31bf208400cf27d538057d22b718a9abc4277fb45f095f7963cc69c578fc615` |
| Crop RGB | `481eb84155f47bd51434cdd82bd3362216412afe244820d27ccdec8164006b76` |
| Input log through capture (24 intent/outcome records) | `1df4610271a837f0ecf762173b6921ce42275f38c88383d6099e6efe4019ff0a` |

The dossier records the stock world and runtime identities, isolation, inputs and shutdown. Confirmation was accepted and cleanup began before forced termination. Base and private world bytes remained unchanged. The publication basis is image-specific U.S. fair use. Attribution belongs to Symbolics and the respective rights holders. No endorsement is implied. The PNG is excluded from repository-wide software and content licenses. [Runtime evidence](../../converse-direct-messages-and-notifications.md#a-private-conversation-and-reply-on-stock-85) · [Four-factor review](../../screenshot-publication-rights-review.md#genera-converse-private-reply-order)

## Stock Open Genera pause

[Listener pause command](vlm-halt-pause.png) documents the displayed keyword defaults and the direction to use the VLM Debugger in the [implementation-layer dossier](../../ivory-fep-and-open-genera-vlm-implementation-layers.md#vlm-only-top-level-commands). The main window of stock Open Genera 8.5 appeared as `Genera on DIS-LOCAL-HOST`, XID 4194310, at (72,55). Capture `0003-after-pause` in `d52-control-20261206`, generation 2, was taken at 2026-12-06T13:46:07Z after entering `Halt Genera :Logout No :Shutdown No :Query No :Delay None` and pressing Return.

| Evidence | SHA-256 |
| --- | --- |
| 1200 × 900 full PNG | `fb634fd2955c10ce9589bf01550ffb5cb35853acae0b74796e12c689619eae47` |
| Full RGB | `2088539680c8aec89400fee5d9b499f8673aaa765a8ea5d1e1a004b5db245712` |
| 944 × 63 PNG at (80,679) | `93c69b13b7306fab7782f684eafaf457a69a0f0d35fff783ebf56ac64b93195e` |
| Cropped RGB | `27c27c0201bb0916c8f0820ec553559b08b71488979794b73d3b1dc20f7ccd82` |
| Four ledger records at capture | `1dde5b6efa26c3b32c2715b0056577622e20cee0b8305b34d52b4fae2d01a20c` |
| config | `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086` |
| debugger | `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| ifconfig_preload | `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7` |
| sandbox_hosts | `645a9c7cd536cf84abe87ee5a2643fa82ba35e7f2dceaae59b82b9de0f44b36f` |
| sandbox_nsswitch | `bfc6be87fadc435bad993523e78249bc43ed4c84f1ca6cb05b832d43087dc25b` |
| time_server | `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb` |
| vlm | `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7` |
| world | `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` |
| x_compatibility_preload | `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1` |


The isolated VLM received a shutdown confirmation response. The harness observed neither acceptance nor cleanup progress and forced termination. Private and base world hashes matched at shutdown. Guest save and checkpoint outcomes remain unknown. Symbolics and the respective rights holders retain their rights. This use carries no vendor endorsement and is excluded from the repository licenses. [Image-specific rights review](../../screenshot-publication-rights-review.md#listener-pause-command)

## LEXIPHAGE eating MUSEUM

The [LEXIPHAGE still](lexiphage-eating-museum.png) shows the mouth crossing synthetic text on the [Genera HACKS page](../../genera/genera-hacks-demonstration-suite.md#lexiphage). In session `d54-word-eater`, generation 1, the operator logged in without an init file, disabled More processing, set the SYS translation, loaded Hacks from private application media, and called LEXIPHAGE first once and then sixteen times with `MUSEUM`. The six XTEST actions produced twelve intent and outcome records at capture. `0005-repeat-1` recorded the main window at 2026-12-06T13:54:51Z, XID 4194310, at (72,55). The isolated VLM used Guix revision `230aa373f315f247852ee07dff34146e9b480aec` and Python 3.11.14.

| Evidence | SHA-256 |
| --- | --- |
| 1200 × 900 full PNG | `8774960221da56b0185f61d1115c4d707e2b6a395647f7089e9bba75e8ac3eec` |
| Full RGB | `24542e3104a4bab860eb04391368bb58e3b215aa1b668c8ef6e8de2eb1cc80d1` |
| 314 × 68 crop PNG at (438,112) | `9c4f179f41d84cd8fbe43a4cba9f8bc9802e65d1d5cb7a5a0c1d2768e2c8cd0c` |
| Cropped RGB | `4ca35b4fbf92d6ae09d208d72cb95c852810a794e9a0011218fd275455eb5d18` |
| Input ledger at capture | `48d53e281cee0580d28d04e8df1f5c8bb6ca6e8d59188152099d2d0aa307c655` |
| config | `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086` |
| debugger | `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| ifconfig_preload | `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7` |
| sandbox_hosts | `645a9c7cd536cf84abe87ee5a2643fa82ba35e7f2dceaae59b82b9de0f44b36f` |
| sandbox_nsswitch | `bfc6be87fadc435bad993523e78249bc43ed4c84f1ca6cb05b832d43087dc25b` |
| time_server | `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb` |
| vlm | `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7` |
| world | `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` |
| x_compatibility_preload | `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1` |

The harness sent a response to the shutdown prompt and observed cleanup progress. Confirmation acceptance was unverified. The host forced the stop and guest state may be incomplete. The private world hash matched the base at shutdown. Guest save and checkpoint outcomes remain unknown. Credit belongs to Symbolics and the respective rights holders. There is no vendor endorsement or repository license grant for the image. [Image-specific rights review](../../screenshot-publication-rights-review.md#lexiphage-erasure)

## CLIM tutorial stage one direction controls

[Stage one after moving tile 15](clim-tutorial-stage-one-controls.png) accompanies the [tutorial specification](../../genera/clim-demonstrations-and-tutorial-reimplementation-specification.md). The first lesson offers four direction buttons below the board. Right placed tile 15 at the far right, leaving the adjacent cell empty. Left restored the solved board in the following capture. The label on the selected capture reflects the latest X input, while its pixels still show the preceding move.

The session was `d59-tutorial-four-20261206`, generation 1, using the CLIM increment (30,720,000 bytes, SHA-256 `1aa7f16c3a3573b8dc4c49b16cf70e99f8884740dcc63def1b7d74175fc9f829`). Capture `0003-stage-1-left` at 2026-12-06 14:32:22 UTC shows main X window 4194310, 1200 × 900 at (72,55). The raw PNG and RGB SHA-256 are `6070b71db3021af95bef12afa36d9718eeb7ebe4c4c0dd087e1636506e13db35` and `918848f280a9af1fab449cabc9f03548281201569af43f934b8189abf979195d`. The crop is 320 × 240 at (150,100), with PNG and RGB SHA-256 `0ef65d96af3d1a022d5ad1318774524a8b27143142e24b4547705ebb7f58f135` and `1e2f924cec5a5b349c0af1cff972a3407d0aad3c2a30fcc9138a692010a762da`. The twelve intent/outcome records give SHA-256 `b1059cf1bbe2a84355ed364b45583d6abc906197a203d5c84d91a8a34cc258d6`. The host saw a shutdown prompt, sent confirmation and saw cleanup progress. Acceptance was false, termination was forced and the private world was unchanged. Guest save and checkpoint status remain unknown.

Credit Symbolics and the respective tutorial rights holders. The [image-specific fair-use review](../../screenshot-publication-rights-review.md#clim-tutorial-stage-one-direction-controls) covers its use to explain the first lesson's interaction. The image is outside the repository licenses. No endorsement is implied.

## Munching Squares on stock Open Genera

The [reviewed Listener diagnostic](munch-indirect-drawable.png) identifies the first failed raster operation in the [Hacks 440 MUNCH probe](../../genera/genera-hacks-demonstration-suite.md#munching-squares-on-the-stock-x-console). Session `open-audit-munch` used three fresh launches of stock Open Genera 8.5, Guix revision `230aa373f315f247852ee07dff34146e9b480aec`, Python 3.11.14, and the isolated Bubblewrap VLM with private NFSv2 release media. The 1200 × 900 main client was `Genera on DIS-LOCAL-HOST`, XID 4194310 at (72,55), for the published observation.

All three runs logged in without an init file, disabled More processing, set the SYS translation, and loaded Hacks. Generations 1 and 2 called MUNCH and delivered a plus character. The former sent End. The latter selected the notification at (300,40) before returning focus to the Listener. Generation 3 instead evaluated the switch-row and digit fixtures, created the default frame and queried the NUMBER pane's current font. At each stop the harness saw the prompt, sent confirmation and observed cleanup progress. It did not observe confirmation acceptance or orderly exit. All three stops were forced with potentially incomplete guest state. The base and private world hashes matched at shutdown; guest saves and checkpoints remain unknown.

| Input at execution | SHA-256 |
| --- | --- |
| config | `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086` |
| debugger | `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| ifconfig_preload | `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7` |
| sandbox_hosts | `645a9c7cd536cf84abe87ee5a2643fa82ba35e7f2dceaae59b82b9de0f44b36f` |
| sandbox_nsswitch | `bfc6be87fadc435bad993523e78249bc43ed4c84f1ca6cb05b832d43087dc25b` |
| time_server | `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb` |
| vlm | `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7` |
| world | `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` |
| x_compatibility_preload | `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1` |

| Generation and capture | Full PNG SHA-256 | Full RGB SHA-256 | Input ledger SHA-256 at capture |
| --- | --- | --- | --- |
| 1, `0001-default` | `0ec3ef08869d5653a16ee3d9c4ae130023137fdd58164b32cb4b957d4fffd474` | `2d16613a040d4619d34138fc0527faa682c67889f6e01df04cfae8ce8fa3e91e` | `d81b8a0036c701386f7d7b40d76cec44faf19a83a8fce37d4b912658c4e39985` |
| 1, `0003-after-end` | `449c5bdd62faf47c3d62dffc0c9b18fd253929e8352631a0c9667424f08a629b` | `ca5bc11442382fa8d8ea13c6dc5f2c03240c1409be5b14588158ceea377c4944` | `9c63acf870830ad19aa7140ef69670321a35bacd376aed7aee451246a00c3bdf` |
| 2, `0004-default` | `a4c25f365cffbe830b64d5948ab5ed3e53befae3c3b0317557586a917eaa1b45` | `bf778ad6e145cc9d0e96649910a8d0a0c46d064ad588c9a8eb502056c2f45591` | `421b8ddd814c390bd98582499a558884662a7c652b0812f449e7f9ab8419fd8c` |
| 2, `0006-diagnostic` | `8e5191538ba67c3e03734a6dd8b1fa5a6041913c0a1270081090976edc815718` | `f9877f8227057d5af6c2adf7b109f1f0220d68f8aef3b6bd76cf8a37b5f448cc` | `d84aea7851af118970cfb0457a1f4ee87f7cb4d044f3c35e7c7e005fed5a199b` |
| 3, `0008-key-masks` | `813cf58ee5c68d94eb7bc3c65643f62ef9372777d7af7e5a41845b477f391f45` | `45c2cefe8a9898d08e7162fb60437551c641ebf463d0f2d5bdbab34cd7100735` | `fcf7fabc686ab66bfec6e8cff4f1948258f60b4a2d051958b7edde5e0ee8d8ae` |
| 3, `0009-digits-next` | `f33f7e0dafb6e9ab4cf369333da4cf3815250c4cd02798a153dac9ced1ca6fb6` | `ce5e1c8181494c7c4fcf32329c5eb4dec4c1568776b5f3a5cec85fca14a8d8cb` | `3df4e133633e44980262c73ca910728a82730cf749419ca4105ff6fa15794165` |
| 3, `0010-number-font` | `54cc12a257d926ee98e64daa0895c24b570f9e21ba68c9880729a3d16243c09b` | `4416351d93d83e3d0e1c4e836b4822db861bd7cca7eb91c4c33a45c221997685` | `a083ae408a0495c4cd60b5efd2304a71e04dca5c8f38ad03d36358449f7ee5af` |

The published crop is 1095 × 60 pixels at (84,609) from the second-generation capture at 2026-12-06T14:26:10Z. Its PNG SHA-256 is `946628baf8288bd75a39063c8da7667d6eb81c62ea7c2a63a37b9aa47da521da`, RGB SHA-256 `7dd43ead7ad4fb077d46bd110a9ec67f05c6f6c57302175c0cdd8ae4210cd70e`. Attribution belongs to Symbolics and the respective rights holders. No vendor endorsement or repository license grant applies. [Image-specific review](../../screenshot-publication-rights-review.md#munch-indirect-drawable-diagnostic)

## Reimplementation specification uses

- [D11 — Object Inspector and Presentation Inspector reimplementation specification](../../object-inspector-and-presentation-inspector-reimplementation-specification.md) uses [Genera Inspector with the synthetic nested list and vector in history and in the bottom pane, and Return visible in the standalone frame menu.](inspector-list.png) as a runtime witness.

- [D11 — Object Inspector and Presentation Inspector reimplementation specification](../../object-inspector-and-presentation-inspector-reimplementation-specification.md) uses [Presentation Inspector opened on 42 with its title and contexts above the command listener and three columns of menu commands below.](presentation-inspector-integer.png) as a runtime witness.

- [D11 — Object Inspector and Presentation Inspector reimplementation specification](../../object-inspector-and-presentation-inspector-reimplementation-specification.md) uses [First page of the handler report on 42 showing priorities, button assignments, named menu membership and no-gesture entries.](presentation-inspector-handler-report.png) as a runtime witness.

- [D13 — Trace, Stepper, breakpoints, and call analysis on System 46, System 303, and Genera 8.5](../../trace-stepper-breakpoints-and-call-analysis-reimplementation-specification.md) uses [Stock Genera Listener showing empty breakpoints, uninitialized callers mode, a traced result of 42, and entry into the Step reader.](trace-and-step-entry.png) as a runtime witness.

- [D13 — Trace, Stepper, breakpoints, and call analysis on System 46, System 303, and Genera 8.5](../../trace-stepper-breakpoints-and-call-analysis-reimplementation-specification.md) uses [Cropped Genera Listener query on the Who Calls incremental world returning the researcher-defined result FOUND-WHO-CALLS T.](who-calls-verified-caller.png) as a runtime witness.

- [D12 — Error Handler and graphical debugger reimplementation specification](../../error-handler-and-graphical-debuggers-reimplementation-specification.md) uses [Genera ordinary Debugger reports the command-loop evaluation frame and two choices, followed by a Previous Frame display of EVAL.](debugger-dynamic-choices.png) as a runtime witness.

- [D12 — Error Handler and graphical debugger reimplementation specification](../../error-handler-and-graphical-debuggers-reimplementation-specification.md) uses [Genera Display Debugger after skipping history redisplay, with command buttons and backtrace on the left, proceed choices, code and frame variables on the right.](display-debugger-layout.png) as a runtime witness.

- [D15 — Metering and performance analysis reimplementation specification](../../metering-and-performance-analysis-reimplementation-specification.md) uses [Metering Interface with no history entries, six menu commands, and a prompt offering Meter Form or Meter In Process](genera-metering-empty-history.png) as a runtime witness.

- [D16 — Flavors, CLOS, and the Flavor Examiner reimplementation specification](../../flavors-clos-and-flavor-examiner-reimplementation-specification.md) uses [The Flavor Examiner displays Components at top right, Instance Variables in the middle and Functions below.](flavor-examiner-three-result-history.png) as a runtime witness.

- [D16 — Flavors, CLOS, and the Flavor Examiner reimplementation specification](../../flavors-clos-and-flavor-examiner-reimplementation-specification.md) uses [The Dynamic Lisp Listener shows the three-class superclass result for CLOS:STANDARD-OBJECT.](clos-standard-object-superclasses.png) as a runtime witness.

- [D14 — Peek and live system observation](../../peek-and-live-system-observation-reimplementation-specification.md) uses [Genera Processes with priority, idle time and utilization above separate Timers, Old Timers and Clock function list headings](peek-processes.png) as a runtime witness.

- [D17 — File systems, Dired-facing operations, and file service](../../file-systems-dired-facing-operations-and-file-service-reimplementation-specification.md) uses [Genera Dired header followed by catalog.txt and observations.txt rows with file metadata](genera-dired-directory.png) as a runtime witness.

- [D17 — File systems, Dired-facing operations, and file service](../../file-systems-dired-facing-operations-and-file-service-reimplementation-specification.md) uses [File Server command menu beside idle shutdown status and empty error area](file-server-idle-status.png) as a runtime witness.

- [D19 — Tape systems and the Tape Utility Frame reimplementation specification](../../tape-systems-and-tape-utility-frame-reimplementation-specification.md) uses [Distribute Systems in Specify Systems mode with an empty specification, Tape selected, and separate Generate Plan and Write Distribution commands](distribute-systems-specify.png) as a runtime witness.

- [D19 — Tape systems and the Tape Utility Frame reimplementation specification](../../tape-systems-and-tape-utility-frame-reimplementation-specification.md) uses [Restore Distribution showing Tape selected, an empty Files to Restore pane, and separate Initialize Restoration and Perform Restoration controls](restore-distribution-initial.png) as a runtime witness.

- [D21 — Background services and operations dashboards reimplementation specification](../../background-services-and-operations-dashboards-reimplementation-specification.md) uses [Genera File Server command menu beside No Shutdown scheduled and an empty File Server Errors pane](file-server-idle-status.png) as a runtime witness.

- [D22 — Lisp runtime, compiler, and development environment reimplementation specification](../../lisp-runtime-compiler-and-development-environment-reimplementation-specification.md) uses [Genera Listener shows 81, WHEN expanded to IF and an Ivory listing beginning with an argument-entry record.](compiler-macroexpand-disassembly.png) as a runtime witness.

- [D22 — Lisp runtime, compiler, and development environment reimplementation specification](../../lisp-runtime-compiler-and-development-environment-reimplementation-specification.md) uses [Genera reports Common Lisp USER and decimal bases, ephemeral collection on and dynamic collection off in the same Listener.](lisp-context-gc-status.png) as a runtime witness.

- [D20 — Site data and Namespace administration](../../site-data-and-namespace-administration-reimplementation-specification.md) uses [The empty Namespace Editor has a large object pane, a No Object title and thirteen menu labels beside the command prompt.](namespace-editor-empty.png) as a runtime witness.

- [D20 — Site data and Namespace administration](../../site-data-and-namespace-administration-reimplementation-specification.md) uses [The Namespace Editor identifies CURATOR in MUSEUM and reports a primary save after the operator answered Yes.](namespace-curator-save.png) as a runtime witness.

- [D59 — CLIM demonstrations and tutorial reimplementation specification](../../genera/clim-demonstrations-and-tutorial-reimplementation-specification.md) uses [Tutorial Puzzle 5 after selecting tile 14, with the gap between 13 and 14](clim-tutorial-puzzle-move.png) as a runtime witness.

- [D59 — CLIM demonstrations and tutorial reimplementation specification](../../genera/clim-demonstrations-and-tutorial-reimplementation-specification.md) uses [Thinkadot frame with the left chute outlined and the left exit marked](clim-demo-thinkadot.png) as a runtime witness.

- [D60 — Product and programming examples reimplementation specification](../../genera/product-and-programming-examples-reimplementation-specification.md) uses [A stock Genera Listener returns the package-qualified GRAMPS:ME in the wrapped grandparent query result](jericho-grandparent-answer.png) as a runtime witness.

- [D60 — Product and programming examples reimplementation specification](../../genera/product-and-programming-examples-reimplementation-specification.md) uses [The XL1200 bank listing after a second boot includes the Museum account with balance 10](statice-xl1200-reopen.png) as a runtime witness.

- [D58 — Genera HACKS 440.0 demonstration suite](../../genera/genera-hacks-demonstration-suite-reimplementation-specification.md) uses [Cut corner at the upper left of a simulated card with holes beneath the first six input columns](hollerith-card-input.png) as a runtime witness.

- [D58 — Genera HACKS 440.0 demonstration suite](../../genera/genera-hacks-demonstration-suite-reimplementation-specification.md) uses [Two rightmost Abacus columns encode four tens and two units with the lower beads](abacus-value-42.png) as a runtime witness.

- [D24 — System construction, patches, worlds, bands, and distribution](../../system-construction-patches-worlds-bands-and-distribution-reimplementation-specification.md) uses [Distribute Systems in Specify Systems mode showing an empty specification, Tape and separate Generate Plan and Write Distribution controls](distribute-systems-specify.png) as a runtime witness.

- [D24 — System construction, patches, worlds, bands, and distribution](../../system-construction-patches-worlds-bands-and-distribution-reimplementation-specification.md) uses [Restore Distribution with Initialize Restoration and Perform Restoration controls and an empty Files to Restore area](restore-distribution-initial.png) as a runtime witness.

- [D29 — CLIM 2 on Genera reimplementation specification](../../genera/clim-2-on-genera-reimplementation-specification.md) uses [A thin outlined rectangle encloses CLIM 72 in the application pane, above a separate interactor showing command prompts.](clim-native-frame.png) as a runtime witness.

- [D30 — FED and Font Editor generations reimplementation specification](../../fed-and-font-editor-generations-reimplementation-specification.md) uses [Font Editor's blank grid beside Draw points, Edit font, Rename Char and Save Char controls](genera-font-editor-controls.png) as a runtime witness.

- [D26 — Formatting, spelling, and text-production utilities reimplementation specification](../../formatting-spelling-and-text-production-utilities-reimplementation-specification.md) uses [Genera Zmacs shows the character-style question beneath the edited text, with NIL.NIL.NIL as the default.](zmacs-character-style-prompt.png) as a runtime witness.

- [D31 — Bitmap, stipple, and raster paint editors — reimplementation specification](../../bitmap-stipple-and-raster-paint-editors-reimplementation-specification.md) uses [Blank working grid above Bitmap Editor drawing, transform and gray controls](genera-bitmap-drawing-controls.png) as a runtime witness.

- [D31 — Bitmap, stipple, and raster paint editors — reimplementation specification](../../bitmap-stipple-and-raster-paint-editors-reimplementation-specification.md) uses [Stipple Editor debugger offers the restart that skips SAMPLE pane redisplay](genera-stipple-sample-diagnostic.png) as a runtime witness.

- [D25 — Source Comparison, Compare/Merge, and Version Control Reimplementation Specification](../../source-comparison-compare-merge-and-version-control-reimplementation-specification.md) uses [Two stacked Genera Zmacs editing windows with a separate buffer selected below](zmacs-two-window-layout.png) as a runtime witness.

- [D32 — Genera Graphic Editor and structured drawing reimplementation specification](../../genera/genera-graphic-editor-and-structured-drawing-reimplementation-specification.md) uses [Graphic Editor canvas beside Undo, Redo, Skip, drawing and selection commands, with Box if selected and four No settings highlighted](genera-graphic-editor-controls.png) as a runtime witness.

- [D37 — Symbolics C, FORTRAN, and Pascal environments reimplementation specification](../../genera/symbolics-c-fortran-and-pascal-environments-reimplementation-specification.md) uses [Listener evaluates the case-preserving C-USER call and displays the tagged result 42](symbolics-c-result.png) as a runtime witness.

- [D37 — Symbolics C, FORTRAN, and Pascal environments reimplementation specification](../../genera/symbolics-c-fortran-and-pascal-environments-reimplementation-specification.md) uses [Listener calls FTN-USER:MUSEUM42 and displays the tagged FORTRAN result 42](symbolics-fortran-result.png) as a runtime witness.

- [D37 — Symbolics C, FORTRAN, and Pascal environments reimplementation specification](../../genera/symbolics-c-fortran-and-pascal-environments-reimplementation-specification.md) uses [Pascal execution line shows 42 at the right and NIL on the following line](symbolics-pascal-result.png) as a runtime witness.

- [D36 — Concordia 444 structured documentation and book design](../../genera/concordia-reimplementation-specification.md) uses [Concordia with an empty editing buffer, Editor commands and Collected Record Names](concordia-authoring-frame.png) as a runtime witness.

- [D38 — Compiler Tools, grammars, lexers, and the Syntax Editor](../../genera/compiler-tools-grammars-lexers-and-syntax-editor-reimplementation-specification.md) uses [Genera Listener calling the compiled C function museum_answer and returning the tagged list containing 42](symbolics-c-result.png) as a runtime witness.

- [D35 — Hardcopy, Press, printing, and plot output reimplementation specification](../../hardcopy-press-printing-and-plot-output-reimplementation-specification.md) uses [Hardcopy File form with a blank printer field and six explicit format choices](hardcopy-file-options.png) as a runtime witness.

- [D35 — Hardcopy, Press, printing, and plot output reimplementation specification](../../hardcopy-press-printing-and-plot-output-reimplementation-specification.md) uses [Screen hardcopy form with source, cursor inclusion, destination, announcement and shutter choices](screen-hardcopy-options.png) as a runtime witness.

- [D40 — Joshua rule and inference environment reimplementation specification](../../genera/joshua-rule-and-inference-environment-reimplementation-specification.md) uses [Listener evaluation of the Jericho grandparent function, its printed match and the returned list (:ANSWER GRAMPS:ME)](jericho-grandparent-answer.png) as a runtime witness.

- [D41 — Statice persistent object system reimplementation specification](../../genera/statice-persistent-object-system-reimplementation-specification.md) uses [Statice Browser command pane below an empty viewer, Current Candidates and Queries on Open Genera 8.5](statice-browser-unopened.png) as a runtime witness.

- [D41 — Statice persistent object system reimplementation specification](../../genera/statice-persistent-object-system-reimplementation-specification.md) uses [XL1200 second-boot bank query lists Museum with balance 10 alongside the original accounts](statice-xl1200-reopen.png) as a runtime witness.

- [D43 — NS electronic-design family reimplementation specification](../../genera/ns-electronic-design-family-reimplementation-specification.md) uses [The NS command menu offers Edit Schematic above an interaction-pane debugger with a Chaos-address restart.](schematic-ns-interaction-error.png) as a runtime witness.

- [D42 — Macsyma 421 on Open Genera 8.5](../../genera/macsyma-421-reimplementation-specification.md) uses [Version 421.45 banner and notice that this machine needs a Macsyma password](macsyma-password-prompt.png) as a runtime witness.

- [D45 — Network transports and protocol architecture on System 46, System 303 and Genera 8.5](../../network-transports-and-protocol-architecture-reimplementation-specification.md) uses [Genera Listener reporting 47 service registrations and the enablement state of selected services](network-service-registry-disabled.png) as a runtime witness.

- [D47 — RPC, embedding, UX, and Macintosh integration reimplementation specification](../../rpc-embedding-ux-and-macintosh-integration-reimplementation-specification.md) uses [The Open Genera Listener rejects Keyboard Control because the console keyboard is unrecognized](keyboard-control-console-check.png) as a runtime witness.

- [D52 — Ivory, the FEP, and Open Genera VLM implementation layers](../../genera/ivory-fep-and-open-genera-vlm-implementation-layers-reimplementation-specification.md) uses [Listener echoes Logout No, Shutdown No, Query No and Delay None, then directs the operator to the VLM Debugger Start command](vlm-halt-pause.png) as a runtime witness.

- [D54 — LEXIPHAGE word-eater reimplementation specification](../../lexiphage-reimplementation-specification.md) uses [Open triangular jaw crossing the E of MUSEUM, with the first three letters erased and UM still visible](lexiphage-eating-museum.png) as a runtime witness.

## Connected Terminal label on stock Genera 8.5

Stock session `terminal-synthetic-20261206`, generation 1, capture `0005-retry`
at 2026-12-06T17:52:00Z. Main XID 4194310, “Genera on DIS-LOCAL-HOST”, 1200 × 900
at (72,55). Local synthetic login with init disabled, F1 T, enter
`DIS-EMB-HOST :Login Protocol TELNET`, then F5 to retry the timed-out TCP open
after setting the TAP MAC and static neighbor. All four XTEST outcomes succeeded.
The peer at 10.0.0.1:23 accepted 10.0.0.2:1026. No guest file service.
Bubblewrap filesystem, user, process, network, IPC and hostname isolation.
Stock VLOD, debugger, executable, preloads, responder, configuration and Guix
toolchain hashes are in the root specification's Stock Genera connected session
section and the joined generation record.

Crop box uses zero-based origin (14,831), width 564, height 19. ImageMagick
7.1.2-35, one lossless crop with page reset, metadata stripped, no resizing or
retouching. Reproduce with `magick 0005-retry.png -crop 564x19+14+831 +repage
-strip -define png:exclude-chunks=date,time terminal-connected-label.png`.
Decoded pixels use RGB, 8 bits per channel, alpha off, row-major order. The crop
was visually inspected and its decoded bytes compared with the corresponding
pixels of the original.

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| Raw PNG | 2,390 | `f63e9a4e5f6c80aa0cbe03f63af2c8563b721eec09c96c0c668da6829d0083d9` |
| Raw sidecar | 13,842 | `4d351b8b4d104b75de5d5d949dd7380bedd783473b8c3c81d748d734f8367157` |
| Crop PNG | 539 | `8c336aa5e793e5163fc24f4bfe0c27490c1095e4d3222801eb9728c59703cdce` |
| Raw RGB | 3,240,000 | `90360e43c759dc06d7f875e26cc0f77f74eacddec67938e36857d3304c48d1f2` |
| Crop RGB | 32,148 | `86e1b65f900c3c585bdd5bcfe1f67562823026849761eaa6a1470fed6bb3371b` |
| Final generation record | 27,344 | `954b09a0d485d1981146ed2231266042829b4be4b2ac184cf03a6c807b702947` |
| Final action log | 125,686 | `6bddd3b2d13b2b1c2132d8e038b92a79f5ad2163feafc3c7715862498cb7b538` |
| Fixture accept and wire log | 568 | `19f97d8c7196323198c7b107e852261a65ba9824ff5ceaf9b964d7bb8f5d7b15` |

Capture action prefix (8 records) SHA-256 `794d29f61b92fdb7f03cb5fd9d78210e06bc2813d9dd47266618d28451fb1db0`.
Final log has 121 intents and 121 successful deliveries. The 15-second stop
timed out. Prompt observed, confirmation sent, acceptance unconfirmed, cleanup
observed, forced fallback, confirmed-stall flag false, orderly shutdown false,
possibly incomplete. Private VLOD unchanged. Guest save/checkpoint unknown.


The [image-specific rights review](../../screenshot-publication-rights-review.md#connected-terminal-label-on-stock-genera-85) records the fair-use basis. Symbolics and respective rights holders retain copyright. No endorsement is implied. The PNG is excluded from project licenses.

## XL1200 legacy FED control panel

`xl1200-legacy-fed.png` documents the unsupported FED 1.1 implementation selected on Genera 8.3. It accompanies the [editor comparison](../../fed-and-font-editor-generations.md). The crop records the Set Points selection and the separate gray-plane and font operations.

Session xl-fed-83, December 6, 2026, 18:35:17 UTC. Root display 1280 × 1024 × 24, top-left origin. The private image fed.png is already the direct capture, selected by ImageMagick import -window root -crop 320x167+834+163 +repage fed.png. Original capture and proposed unchanged crop have the same PNG SHA-256 a4c378fcd210aa00f4acc209d17f16fa0a93e5503ded3eb32d2decf5ac9f626e, 2,171 bytes, normalized alpha-off 8-bit RGB SHA-256 492a367955f306582fb1c42ab068326b60bedb95576f1b427c5bdeb9cf22a9e1. No uncropped image was retained or hashed. Earlier OCR probes were transient.

Read-only boot0.vhd, 3,072,000,000 bytes, SHA-256 75b2f2daf0a483092b18cfe73c275899c13338006ebea989cd3b0beb81117758. Session-local start.sh and check.sh ran with agent-job under Bubblewrap --unshare-all. Guest and Xvfb shared an isolated network namespace. SDL X11, Xvfb :1 with TCP and MIT-SHM disabled. Emulator e3c4a6209e1345d53ab776460cf6e58cf95ce8f4, options --autostart --core-so /emu/libivory_core.so --rom /boot/prom.dump --disk-overlay /boot/boot0.vhd --overlay-file /session/scratch.ovl --ram-mw 8 --no-debug-sock. SHA-256 emulator 076cfa15b765fd28d8d15e2366897f297f379b105a65804a569510feba9de82f, core c90e80fac1f9dd271daade2a8040d8e81a31f04d48722e5a435baf7347a24a3a, PROM 36321788fe8f6c6fbb72807c92ebd4c0c11cd1630725008a9fa690c0556ce197.

The launcher clicked the console and entered Hello then Boot. The default world is FEP7:>Genera-8-3-fat-init.ilod.1. The ordered live request ledger is actions (SHA-256 f439d7564e9d3788751182f4646fca07e2fb01f8d4187f2e6c23ec62afd75fed, includes an initial OCR request from a discarded startup overlay). On the successful boot load XL1200:>sys>unsupported>fed-sysdcl.lisp.4, issue Load System FED, then evaluate (zl:fed). The ledger records OCR, left and middle pointer clicks, then this direct region capture. The visible highlight is Set Points in the capture. After further tests the guest accepted Halt Machine and yes, and displayed the Continue instruction. Harness requested SIGTERM, wait returned 0. No SIGKILL. Final private overlay a738c7187a872f93f073eafb2526fa8a9c81fad90e59aacd4ad978fe0a57e55e. Modern control overlay was independently halted and stopped (exit 0), with no saved image.

Symbolics and respective rights holders retain copyright. No endorsement is implied. Exclude the PNG from repository licenses. [Image-specific rights decision](../../screenshot-publication-rights-review.md#xl1200-legacy-fed-control-panel)

## XL1200 FEP-Tape menu

The [tape dossier](../../tape-systems-and-tape-utility-frame.md#fep-tape-on-the-xl1200) uses `xl1200-fep-tape-menu.png` to establish the Ivory-specific first command and the ordering of twelve choices. Session `xl-unsupported-research`, December 6, 2026, 18:48:21 UTC. The [XL1200 FED capture record](#xl1200-legacy-fed-control-panel) gives the identical immutable disk, PROM, core, emulator revision, boot sequence, 8 Miword RAM and isolated Xvfb settings. On this fresh overlay the Listener read the module and accepted Select Activity FEP-Tape. A 1280 × 1024 root-window capture recorded the unpopulated list before any menu action. Select L returned to the Listener, Halt Machine and yes reached the Continue instruction, and the emulator exited 0 after SIGTERM. The immutable base digest was rechecked. Final overlay SHA-256 `300b0fc626c9e1a97f1a50af0e85b2a641bce420fc28b90e85925ceb4e146ef8`, ordered request ledger `e50cbdf681f7b2d9039e31062f1912825129709a70eb8c23d041468803e638b7`.

| Asset | PNG SHA-256 | Decoded RGB SHA-256 |
| --- | --- | --- |
| Private root capture | `a12e24c91a7afb5c805df79b2d20cde61cb120b3e5cb934d05ff27dfbceb1425` | `040ede7b3496b64c341de6acea7e56605cbbd89255b337415045e9db80477b52` |
| 175 × 192 crop at (125,117) | `046d0b69c9c224b21527aa01599002c6ca856fda84a11477fd3bfb2c9a990c50` | `74526e9837adc7527aacb025a1dabec4a7ba3ac8e13a4e4938f86f8e16683723` |

Symbolics and the respective rights holders retain copyright. No endorsement is implied. Exclude this image from repository licenses. [Image-specific rights decision](../../screenshot-publication-rights-review.md#xl1200-fep-tape-menu)

## XL1200 Namespace Editor validation

Session `xl-legacy-namespace-83`, December 6, 2026, 19:00:23 UTC. The default Genera 8.3 world ran on a private 8 MW XL1200 overlay. After loading unsupported Namespace Editor generation 8, the Listener exposed the saved-bits frame and requested Create with local updates. Pressing S on a synthetic User with only a Project produced the four-field validation message. The guest later halted at the FEP and the emulator exited 0. [Input, overlay and boot provenance](../../genera/namespace-administration-and-editor.md#two-namespace-editors-on-the-xl1200)

| Capture | PNG SHA-256 | Decoded RGB SHA-256 |
| --- | --- | --- |
| Private 1280 × 1024 root capture | `e16f7aa0f4fa5c7c594a651398f352eec42e29bcca58f12fe5faca4e733e0e94` | `fae04935d2ab4009067ab13f0e11dc6a919c7c9ad01e06357f4701e09a769f6f` |
| `xl1200-namespace-validation.png`, 1024 × 150 at (125,635) | `0cfa483f5fb1f30083d12781cf62eb1515d1db84ec34772aaf1f2659b67814bb` | `63b0c14c2ca91d598c6700b023043831fbf49cba80d1ad7a2aea1c04d2e721e1` |

Symbolics and the respective rights holders retain copyright. No endorsement is implied. The PNG is excluded from repository licenses. [Use review](../../screenshot-publication-rights-review.md#xl1200-namespace-editor-validation)

## Statice Browser selected account

[Selected account crop](statice-browser-selected-account.png) · [D41 comparison and use](../../genera/statice-persistent-object-system-reimplementation-specification.md#runtime-comparison)

At 2026-12-07T18:17:53Z, session `statice-input-populated-20261207` generation 1 captured `0015-cursor-move`, XID 4194310, Genera on DIS-LOCAL-HOST, 1200 × 900 at (72,55). The operator created three synthetic accounts on the private page store, opened it in Browser 466, queried ACCOUNT, moved through the form with Control-N/P, clicked its inline End, then pressed Control-N in the Browser. The 54 intent/outcome records through capture have SHA-256 `b862287b0138f1488be6a635b2f0f7a21017dad24539e8420fee694abe377af1`. Raw PNG/RGB hashes are `2abfcf0755c723f7ae895e0131010d00ba7a9462b763279050411106f0a4aae6` and `7cb2739937f09c131670a3803174da086306edf60a39cfe65c688f90154816bb`. The contiguous 1200 × 92 crop at (0,0) has PNG/RGB hashes `ff7f389ad5dafd90bd8cfd48b3a5a059716c4e7799beeab83eef96d0474fa2fc` and `226d05c3898389b268dcdcbf20342042ed010f1e9394b767c090ea170425f639`. The [fixture and generation record](../../genera/statice-vlm-page-store.md) identifies the adapted setup and stock world. The supervisor saw the shutdown prompt, sent yes and observed cleanup. The enclosing job exited 137 before the final acceptance, force and orderly-shutdown flags were recorded. The private VLOD hash was unchanged.

Symbolics and the respective rights holders retain copyright. Museum capture, no endorsement implied. The image is excluded from repository-wide licenses. [Image-specific fair-use review](../../screenshot-publication-rights-review.md#statice-browser-selected-account)

## Statice Complete Restore form

[Restore form crop](statice-complete-restore-form.png) · [Maintenance input analysis](../../genera/statice-persistent-object-system-reimplementation-specification.md#complete-restore-on-the-maintenance-frame)

Session `statice-input-populated-20261207`, generation 1, captured `0045-maintenance-restore-form-settled` at 2026-12-07T18:22:34Z. Main XID 4194310, 1200 × 900 at (72,55). Left on Complete Restore at maintenance idle opened an unsubmitted form. The 172 linked action records through this capture have SHA-256 `d467380ddb95fab9d2e4ff60d5e8f5d47283098bf537ccd1534e6ae759fda68c`. Raw PNG/RGB SHA-256 values are `44bdd50951053b038ba2539214125ed6e1d77cec1d0d536256141a7d4af47694` and `fb75dcc7ca6a9fdcbd7bb98a5eb8c712a56a7b64ecd5be26d914bc0aad4c5581`. The 380 × 143 crop at (14,220) has PNG/RGB SHA-256 values `8f3c3e2f57ebe6d2ce864f8a2f1f4255c172c1cf3c3cbe58418df5ca8f12dcbf` and `d4d1c7c3688074f5cc103e649855c76297fcade77d1f3745c092861d22a64ce6`. Decoded crop pixels match that rectangle in the raw capture. The [generation record](../../genera/statice-vlm-page-store.md#artifact-identities) gives world, toolchain and process identities. The supervisor observed the shutdown prompt, sent yes and saw cleanup. The job exited 137 before final acceptance, force and orderly-exit flags were available. The private VLOD digest was unchanged.

Symbolics and respective rights holders retain copyright. Museum capture, no endorsement implied. Excluded from the repository-wide licenses. [Image-specific fair-use review](../../screenshot-publication-rights-review.md#statice-complete-restore-form)

## NetHack dragon records in Statice Browser

In session `nethack-statice-cold`, generation 1, a fresh DBFS store received the [native dragon dump](../../genera/nethack-in-statice-and-joshua.md). The operator loaded the template, opened the restored database in Statice Browser, queried NH-ENTITY by item kind, then queried NH-FACT by the armor's subject ID and selected the grants-intrinsic fact. The two 1200 × 132 crops start at (0,0) in the 1200 × 900 guest window at (72,55), XID 4194310, titled Genera on DIS-LOCAL-HOST.

| Crop and capture (UTC) | Input records and digest through capture | Raw PNG / decoded RGB SHA-256 | Crop PNG / decoded RGB SHA-256 |
| --- | --- | --- | --- |
| [statice-nethack-red-dragon-scale-mail.png](statice-nethack-red-dragon-scale-mail.png), `0007-entity-candidates.png`, 2026-12-09T20:10:33+00:00 | 42, `1a225db8fc1de7ee12b663491c1f834154704218b1a8d74ec4bef5ad9730cf41` | `1fbefb336cd28e013b8df30833bc2c643bd9ee6d1b3786912f00a2dd490dc4f4` / `d9a7bb89fec561a7fd9867574bc05aa0094275dd206add86071398d8616bfee8` | `2cc8effc643623b10e6f14c3dafa2c30b7b188305ba4739d34e25e542be34fa4` / `2d58ce2f5c422dfb73c659ca16b52db821ae1e1260f966437dbb6cc849c3b0a8` |
| [statice-nethack-grants-intrinsic.png](statice-nethack-grants-intrinsic.png), `0012-fact-grants.png`, 2026-12-09T20:11:20+00:00 | 56, `c1184bfa36e00620267354f811cecb9d6788ffd50722d9ed43b89824c0f75445` | `8126a431f61c7b75584622bd382cebc8b9adba7a032e96b945c7b6011147430d` / `2c379080594920718cf9113d183cd092329e527efcbb7334857d1da7ecd213b9` | `399edfcf29cc2189b29982e3f5cf5d62d71154e6179644440d64d4bef3a4b90f` / `7b27a8ff45126c4d9453f70b1ee434106534abc48c5441b4b667fe7dbdda0627` |

Base and private VLOD SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672`. World hashes matched after shutdown. The harness observed the prompt, sent yes, recorded acceptance and cleanup, then forced termination after the confirmed stall. Launcher exit 137, Xvfb exit 0. The [page-store fixture](../../genera/statice-vlm-page-store.md) describes the two backing-file metadata calls and isolation.

debugger `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a`, vlm `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`, time server `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb`, ifconfig preload `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7`, x compatibility preload `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1`, config `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086`.

Symbolics and the respective rights holders retain copyright. Museum capture, no endorsement implied. Both images are excluded from the repository licenses. [Entity review](../../screenshot-publication-rights-review.md#nethack-dragon-records-in-statice-browser) · [Relationship review](../../screenshot-publication-rights-review.md#nethack-armor-relationship-in-statice-browser)

## NetHack premises in the Joshua database

[Joshua database output](joshua-nethack-stored-predications.png) shows the seven premises in the [dragon armor experiment](../../genera/nethack-in-statice-and-joshua.md#ask-joshua-why-the-armor-matches). Session `nh-world-live`, generation 1, restored the native dump, told seven triples to Joshua, ran four queries and selected Show Joshua Database. Capture `0010-joshua-stored.png`, 2026-12-09T20:19:30Z, used the 1200 × 900 Genera main window at (72,55), XID 4194310. The first 40 action records hash to `b084af5ed24bb53bc0ad297c1277ae59991d60faa6f45e505b59354611b8072b`. Base world, debugger, VLM, both preloads, time responder and configuration identities match the preceding NetHack Statice entry. Raw PNG / RGB SHA-256: `9564edae6ceacba70a676be53a1037dd9a239fb5c587b50cc1bc7723b2f1f2b3` / `08cb37926782f39922a6b73611645b808b799305d23c34d7f3cc4a4d9e6b2fd7`. Crop 936 × 115 at (81,664), PNG / RGB SHA-256: `af5beeb6a3ae5ada6e4f6b174d0f1a5e5f288dd44421c57bbb28deac8dc629a1` / `feb36cc8d14e595dc0fc2e026ff869fbf3f4d50580d075fedde9120463538778`.

After all exports and readbacks, the harness observed the shutdown prompt, sent yes, recorded its acceptance and observed cleanup. It forced the stalled launcher (exit 137, Xvfb exit 0). The private world matched the base at stop. The final 118 action records have SHA-256 `3b6d205912e240724da252141dc333b03daff502ca24f8fd87f4dbf81c227813`.

Symbolics and the respective rights holders retain copyright. Museum capture, no endorsement implied. The PNG is excluded from the repository licenses. [Image-specific fair-use review](../../screenshot-publication-rights-review.md#nethack-premises-in-the-joshua-database)

## XL1200 Joshua NetHack dragon derivation

[XL1200 Joshua derivation output](xl1200-joshua-nethack-dragon-derivation.png) accompanies the [XL1200 dragon inference study](../../genera/nethack-dragon-inference-on-xl1200.md#command-processor-tools-and-two-stage-ltms-explanation). Session `xl-nethack-joshua-20261209` ran under `agent-job` and Bubblewrap 0.12.0 (`--unshare-all`) on a `1280 × 1024 × 24` Xvfb root screen (`MIT-SHM` and TCP disabled; `xdpyinfo.txt` SHA-256 `4438c9bb530acd74a243c5bcdecf8734c8cde6f2c75bf745074762c4c461581e`). The 8 MW XL1200 emulator (`unya/xl1200-emu` at `e3c4a620`; `ivory-xl1200` `076cfa15b765fd28d8d15e2366897f297f379b105a65804a569510feba9de82f`, `libivory_core.so` `c90e80fac1f9dd271daade2a8040d8e81a31f04d48722e5a435baf7347a24a3a`, `custom-rom.dump` `36321788fe8f6c6fbb72807c92ebd4c0c11cd1630725008a9fa690c0556ce197`) booted `FEP7:>Genera-8-3-fat-init.ilod.1` (`b386b9ab8247ee1eaf2737fef4a562845bc4e9d82be50a1628cdbf6ee0c2b452`, preloaded Joshua 237.3) from read-only `boot0.vhd` (`75b2f2daf0a483092b18cfe73c275899c13338006ebea989cd3b0beb81117758`, verified unchanged post-run). The guest extracted [nethack-dragon-joshua.lisp](../../../scripts/nethack-dragon-joshua.lisp) (`e154b0683fd8294c37bc7edd2f97d2e94817c317c7bcf48435a85960bda49252`) from read-only SCSI target 5 SIMH `.tap` TAR media (`8e031cddee337a6b25d9c9c40d42883e1e116ae6b0be9bbdf2886d80b3f1c6ed`), passed the 36-premise verification oracle (`FEP7:>nh-joshua.text.newest`, raw SHA-256 `04f6b9e9fee82681935d6f119c78deb6879b66a9bc021f52ca6d6d8650899cc8`, LF-normalized SHA-256 `b43a2d39ddc36f690ab59b91f09911cbe54a7f73562680f9b4e6f09be7a191e3`), cleared Listener history, and executed `Show Joshua Rules`, `Show Joshua Database [counters-dragon-breath ?armor ?dragon]`, the silver- versus red-scale discriminating query, and `(explain-silver-dragon-counter 3)`.

Capture `06b-joshua-front-end-no-cursor.png` (`35,637` bytes) was recorded at `2026-12-09T20:31:47Z`; the 162 action-ledger lines through capture hash to `1310014d0d780a0fa4a3520a236342dc0f039bc79081bb8619639e8926bb3767`. Crop `906x507+206+138` (`16,011` bytes) was produced at native scale with ImageMagick `7.1.2-35` (`+repage -alpha off -strip -define png:exclude-chunks=all`, `extra_chunks: []`), and its decoded 8-bit RGB bytes match the corresponding raw rectangle. At session end, `Halt Machine` and `Yes` reached the FEP `Continue` prompt (`forced_stop: false`), `ivory-xl1200` exited `0` on `SIGTERM`, the 198-line final action ledger (`10,836` bytes) hashed to `3ef439e5e0d13376d543a2e4492d6e298fd1e8eb99bba6164f37cbd428398adb`, and `scratch.ovl` (`249,888` bytes) hashed to `21cb2f16e336b4f72081d7a2ca6b62a591eda125ee2a78808872d1c363264636`.

| Asset | Bytes | Dimensions | PNG SHA-256 | Decoded RGB SHA-256 |
| --- | ---: | ---: | --- | --- |
| Raw `06b-joshua-front-end-no-cursor.png` | 35,637 | 1280 × 1024 | `72d4325c892df91fc0e2c98e394a8c71790869cc6d38efd736b40261fa9ad8e4` | `05bb14b8b3fdca9a3151e1221ae0c7f4c1ca8013bfebeb759872d53ccf563e69` |
| `xl1200-joshua-nethack-dragon-derivation.png` | 16,011 | 906 × 507 at (206,138) | `bdc3c9963f6a3c075969e3d346a5ea8ffa2a81fbae405bc713121ce693534223` | `9303143c0353a4edee4c05ce965c320d5164aa99943eb911567a904991a0f928` |

Symbolics and the respective rights holders retain copyright. Museum capture, no endorsement implied. The PNG is excluded from repository-wide licenses. [Image-specific fair-use review](../../screenshot-publication-rights-review.md#xl1200-joshua-nethack-dragon-derivation)

## XL1200 Joshua NetHack RETE and LTMS graphs

[XL1200 RETE and LTMS diagram crop](xl1200-joshua-nethack-rete-and-ltms-graph.png) accompanies the [graphical trigger and support section](../../genera/nethack-dragon-inference-on-xl1200.md#graphical-rete-trigger-and-ltms-support-views) from the same `xl-nethack-joshua-20261209` session and artifact environment above. After clearing Listener history, the operator ran `Graph Forward Rule Triggers ARMOR-INTRINSIC-DEFENSE` and `(graph-tms-support (canonical-belief [armor-blocks-attack silver-dragon-scales attack-cold]))`. Capture `09-joshua-rete-and-tms-graphs.png` (`26,579` bytes) was recorded at `2026-12-09T20:32:38Z`; the 185 action-ledger lines through capture hash to `61e9baf065bf47116f0a7cd6ad676c189b42119a5a21fc06e4b7f97937a1625b`. Native-scale ImageMagick `7.1.2-35` crop `824x396+207+137` (`8,169` bytes, `+repage -alpha off -strip -define png:exclude-chunks=all`, `extra_chunks: []`) matches the decoded 8-bit RGB sub-rectangle of the raw capture.

| Asset | Bytes | Dimensions | PNG SHA-256 | Decoded RGB SHA-256 |
| --- | ---: | ---: | --- | --- |
| Raw `09-joshua-rete-and-tms-graphs.png` | 26,579 | 1280 × 1024 | `4ef534eb02f7f2f03b3d64d7edcaa7dbaf2f2a0228221f1102baff2762ce6fa9` | `7742264bd46494dfcd7d06022141b5c815c730df672eb3e6221be9658943e321` |
| `xl1200-joshua-nethack-rete-and-ltms-graph.png` | 8,169 | 824 × 396 at (207,137) | `ba705c213dbc94cf03f945dcc65ccfda422a38c44eb44b19f77826db93b24679` | `691a84bd44e994af2ac5d7e2ae8c1e7326c2355cb5a1623ea09b5053f88653b8` |

Symbolics and the respective rights holders retain copyright. Museum capture, no endorsement implied. The PNG is excluded from repository-wide licenses. [Image-specific fair-use review](../../screenshot-publication-rights-review.md#xl1200-joshua-nethack-rete-and-ltms-graphs)


## Typed NetHack relationship in Statice Browser

[Selected assertion](statice-bulk-typed-armor-assertion.png) in `nh-world-live` generation 1 used the same runtime, main window and shutdown record as the [Joshua premise capture](#nethack-premises-in-the-joshua-database). After full readback, the operator queried NH-ASSERTION by fact ID. Input records through capture: 114, SHA-256 `a38d23f615e5ce01720d824d14faadc1146ed79bad166e4b688879d3d739226d`. Raw `0043-bulk-browser-typed-assertion.png`, 2026-12-09T20:46:41Z, PNG / RGB SHA-256 `1b6e48180334b07304989d9614dab945ffb92a78a85742f59130f61cdaff1e1c` / `07c3c7d41d1fd9af865c8283f98dfdb5968b616d547d3d93f845859b5600e114`. Crop 1200 × 152 at (0,0), PNG / RGB SHA-256 `b19acb6d88a4a8a59786c242913eed68aa116f51d643538e603748d539e475cd` / `4229418904b8088d3bd045a10b439646bc4aa64be5b4f759bcc42ea6a07c57a2`.

Symbolics and the respective rights holders retain copyright. Museum capture, no endorsement implied. The PNG is excluded from repository licenses. [Image-specific fair-use review](../../screenshot-publication-rights-review.md#typed-nethack-relationship-in-statice-browser)
