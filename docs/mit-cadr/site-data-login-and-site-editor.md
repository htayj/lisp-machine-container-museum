---
type: Artifact Analysis
title: Login, site data, host tables, and the later Site Data Editor
description: A release-bounded study of MIT Lisp Machine login and site configuration from hand-maintained System 46 tables through the maintained LM-3 SITE system and later LMI Site Data Editor.
tags: [mit-cadr, lm-3, login, site-data, host-table, site-editor, preservation]
timestamp: 2026-12-06T16:16:49-05:00
---

# Login, site data, host tables, and the later Site Data Editor

Site administration changed substantially over the span represented by the
public CADR materials. System 46 has a small login layer and Lisp source files
that directly assign the Chaos host, display-name, and location tables. The
maintained LM-3 System 303 tree has a formal `SITE` system: `DEFSITE` options and
`LMLOCS` are compiled, a textual `HOSTS` file is translated into `HSTTBL`, and
site initializations install the resulting data. The graphical Site Data Editor
also carried by that maintained tree is later Lisp Machine, Inc. software, with
patch evidence from 1986 through 1988. It must not be described as the site
editor of MIT System 303.

The corresponding Symbolics design replaces these site-specific Lisp tables
with a distributed object database and is documented in
[Namespace administration and the Namespace Editor in Genera](../genera/namespace-administration-and-editor.md).

## Release and provenance boundary

The System 46 snapshot is public source at Git revision
[`8e978d7`](https://github.com/mietek/mit-cadr-system-software/tree/8e978d7d1704096a63edd4386a3b8326a2e584af).
The later source is the maintained LM-3 System Fossil checkout at
[`4df393c`](https://tumbleweed.nu/r/lm-3/info/4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
tagged `system-303`, plus the separately maintained `usite` checkout at
`8f717978b458b40adf1e238aaf177f5bc54ef46881268e03b787ba57b0d30a0e`.
The latter is operational restoration material, not an untouched historical
site directory.

| Evidence | Bytes | SHA-256 | What it establishes |
| --- | ---: | --- | --- |
| System 46 `lispm2/login.42` | 1,921 | `2839d60436b00b0cefdccbd953f69d8f5b90a0a8e70545deb3bcccbdee63c1a3` | login, logout, init-file loading, reversible login forms |
| System 46 `lmio/chstbl.43` | 3,882 | `0b51ec3bae052c440fa69b100f70c8b19f0ec2cf0106283639881f7d5e4e2ef9` | literal Chaos names, addresses, display names, and locations |
| System 46 `lmio/chsaux.113` | 47,474 | `1990f30c37def0129f7f36faac310f68b303687571d46ff8057b93ac0b6e316d` | consumers of the Chaos tables |
| System 46 `lmio/qfile.31` | 80,121 | `aa28d984d494f679ca3839f8e039f1a4674bf2eab81e8b075b09da601203997d` | file-host lookup and login plumbing |
| LM-3 `sys/sysdcl.lisp` | 25,396 | `2999f1824666171d729dae611a09204ac0bd42373f30d7d22c733f904c27a6dd` | `SITE` system and host-table build rule |
| LM-3 `sys/qmisc.lisp` | 83,123 | `d8c022999c40033b0073c0bec364fbe28ac20c4aa4ecb77afa4c70d1bfc9d840` | `DEFSITE`, option precedence, and site reload machinery |
| LM-3 `sys2/login.lisp` | 13,557 | `189f4e71eb9c6b1291ca8ff6fceaeb755863d08a5d83b48c186b20c137fe3e4f` | later login, `LOG1`, history, and initialization lists |
| LM-3 `network/host.lisp` | 31,860 | `e0b4161041cdc0d0df319df9809e12e73c1cd1886a025829578a457029a50d20` | host objects and `DEFINE-HOST` boundary |
| LM-3 `network/chaos/chsaux.lisp` | 67,218 | `29fb941e5147b5f7ae51331f90dd11ffbf9ed93058c1e0835d6c6900f3803a05` | `HOSTS` to `HSTTBL` generator |
| maintained `usite/site.lisp` | 374 | `f8f3356df6de7d740d3cdc2af55bc08ac9efa3d0f0a788d462ed41cd9f3086f6` | restoration-specific `DEFSITE :LM-3` example |
| maintained `usite/lmlocs.lisp` | 1,323 | `94b9ce8c44cb967abc9c05e4ae3bf01422d73020a47183b2e32e14b96f6d22b9` | restoration machine-location table |
| maintained `usite/-read-.-this-` | 6,575 | `9f2bc320fbc0b71953b2b8732b352d93e42212168b1d881cdd51f0debed268d3` | current emulator/site construction procedure |

All source identities were verified locally on 2026-07-18. The public trees
contain real historical material, but the maintained System checkout also
contains later vendor additions. File location alone is therefore not a date.

## System 46: login and hand-maintained tables

### Login entry points and effects

System 46 exposes Lisp functions rather than a separate account-management
application:

| Entry point | Arguments and effect |
| --- | --- |
| `LOGIN` | `user-name` and optional `machine-or-t`, defaulting to `"AI"`. It first logs out, records the trimmed user name, informs the selected file host, performs file login, asks that host for the user's `LISPM` init pathname, and loads the `USER` init file. Supplying `T` selects the default file host and suppresses init-file work. |
| `LOGOUT` | Evaluates the accumulated undo forms, clears user identity, personal-name, affiliation, host-name, and login-machine state, clears the undo list, and tells the file layer that login has ended. |
| `LOGIN-EVAL` | Adds a caller-supplied undo form to the logout list. |
| `LOGIN-SETQ` | Assigns variables while recording either their old values or an unbind operation for logout. |
| `LOGIN-FDEFINE` | Replaces a function definition while recording the prior definition when one exists. |

There is no login dialog, user database editor, or login-specific keymap in the
inspected System 46 source. The call is made from Lisp. Its `USER` init file can
change a live world, while the three helper operations give cooperating init
code a way to undo those effects at logout.

### What counted as site data

`lmio/chstbl.43` says explicitly that it is not compiled because the Chaos
tables change frequently. Loading the source directly assigns four tables:

| Table | Record shape and use |
| --- | --- |
| `HOST-ALIST` | host-name string to octal Chaos address; aliases share an address and the preferred displayed name comes first |
| `KNOWN-NAME-ALIST` | Chaos address to descriptive machine name |
| `FINGER-ALIST` | Chaos address to human-readable console location |
| `CONSOLE-LOCATION-ALIST` | Chaos address, MIT building identifier, and floor number |

The file-name layer separately maps host names to host implementation closures.
There is no `DEFSITE`, `SITE` system, `LMLOCS`, `HSTTBL` generator, or Site
Editor in the public System 46 snapshot. Administration means editing and
loading Lisp tables. Later terminology must not be projected backward: a
System 46 host alias is not a Genera Namespace `Host` object, and its location
alist is not yet the later site database.

## When the site files appeared

The March 3, 1981 System 65.0 release announcement explicitly replaces CHSTBL with an automatically generated HSTTBL and a separate LMLOCS. On June 22 the System 70.4 release announcement explains that LOGIN gets its default host from the machine association kept alongside each physical location in LMLOCS. [System 65 release](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=doc%2Finfo.lispm1&ln=1473-1482) · [Host-table change](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=doc%2Finfo.lispm1&ln=1539-1545) · [System 70.4 login](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=doc%2Finfo.lispm1&ln=576-601)

System 72 announced a further site-configuration reorganization on July 31, 1981. The announcement describes its scope without naming the declaration. On December 21 Mike McMahon answered a question specifically about 78.20. He said that DEFSITE had become active, each file could declare one site, and the files had moved to SYS:SITE. This dates the transition from an already existing passive declaration. System 88 later documented a single MAKE-SYSTEM operation to recompile site files including the host table. The earliest release containing the earlier passive DEFSITE alongside both host files remains unverified. [System 72 announcement](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=doc%2Finfo.lispm1&ln=477-483) · [78.20 correspondence](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=doc%2Fbug.lispm9&ln=6464-6479) · [System 88 build instructions](https://tumbleweed.nu/r/sys/file?ci=4df393c68d7f083ce42d5c377039d26043cc18a9&name=doc%2Fsys88.msg&ln=491-495)

The Unix source archive distributed as 78.48 retains both implementations. In `tree/lispm/qmisc.lisp`, SET-SITE selects the active site. DEFSITE-1 evaluates a declaration’s options only when its name matches that selection. The patch in `tree/lmpat/system-78-20.lisp` instead makes the declaration select its site, replaces the old feature name, evaluates its options and removes SET-SITE. Its header dates the change to December 17, 1981, written on 78.19 with microcode 836. This agrees with the December 21 correspondence and narrows the upper bound for the passive implementation to the pre-patch System 78 code.

The same archive includes `tree/lmsite/site.lisp`, `lmlocs.lisp` and `hsttbl.lisp`. The last identifies its generated input as the SERVER hosts text file. The generic machine names and Unix-style paths in these particular files reflect the preserved distribution. They do not identify an original MIT site configuration. The compressed TAR has SHA-256 `36aa5846b2c1660f730a97301a6ddaaa311ef7e3bca94059f568dd5f0d93444a`. The QMISC and patch members hash to `cfb653f87c90b8f55542deb4756faf53b7792f05c55c00e87150c0549467931f` and `4c4104318f3b8d43a5c36ddd52ddfc7c444b07e74690814b6ee16140fea463c8`. [78.48 source archive](https://www.unlambda.com/download/cadr/src-tree-78.48.tar.gz)

## Maintained System 303: the `SITE` build pipeline

The System 303 declaration introduces a coherent build unit:

1. the `SITE` module compiles and loads `SYS:SITE;SITE` and
   `SYS:SITE;LMLOCS`;
2. `SITE` normally contains a `DEFSITE` form whose option alist defines the
   installation-wide policy;
3. `LMLOCS` supplies `MACHINE-LOCATION-ALIST` entries for individual Lisp
   machines;
4. the textual `SYS:SITE;HOSTS` file is translated into
   `SYS:SITE;HSTTBL LISP` and compiled; and
5. site initializations load the files, establish local-host variables, and
   make their host and location information active.

`DEFINE-HOST` is documented in source as belonging in the generated
`SYS:SITE;HSTTBL LISP` file. The input host table is thus human-oriented text,
while the generated Lisp expresses host objects. `UPDATE-SITE-CONFIGURATION-INFO`
can reload site files and the host table and rerun site initializations.

`GET-SITE-OPTION` first consults the per-host override alist, then the site-wide
alist. This is a source-visible precedence rule: a machine can override an
installation default without changing the global `DEFSITE` value. `DEFSITE`
itself is constrained to `SYS:SITE;SITE LISP`, and `SET-SYS-HOST` exists to
bootstrap the logical system-file host before ordinary site translations are
available.

### Later login surface

The System 303 login source keeps the System 46 idea but adds initialization
lists, history, and more explicit failure handling:

| Entry point | Complete release-bounded interface |
| --- | --- |
| `LOGIN` | `user-name`, optional `host` defaulting to `ASSOCIATED-MACHINE`, and optional `inhibit-init-file-p`. It logs out first, canonicalizes the pathname host, runs login initializations, resets logout initializations, records login history, establishes the home-directory default, and normally loads the `LISPM` init file. `host = T` is retained as compatibility syntax for no init file. |
| `LOG1` | `user-name`, `:HOST`, `:INIT`, and arbitrary additional keywords. Extra options are dynamically available to the user's init file through `USER-INIT-OPTIONS`. |
| `LOGOUT` | Runs reversible forms and logout initializations, resets the login initialization list, then clears user state. Its own documentation says cold boot is usually preferable. |
| `PRINT-LOGIN-HISTORY` | Prints user, login host, physical Lisp Machine, and date for the accumulated in-world history. |
| `LOGIN-FORMS`, `LOGIN-EVAL`, `LOGIN-SETQ`, `LOGIN-FDEFINE` | Arrange undo work for logout; the generalized undo machinery also knows how to reverse definitions, advice, package changes, and some command definitions. |

An abort before login completes triggers logout. An abort while loading the
user init file deliberately leaves the user logged in. That distinction is in
the implementation, not just the high-level login description.

### What the maintained `usite` tree proves

The pinned restoration site defines an `:LM-3` site, its time zone and service
hosts, a machine-location alist, and logical-pathname translations. Its operator
note explains how to set a bootstrap SYS host, log in to a bridge, load the site
and translations, compile the `SITE` system, and save the result into a chosen
load band. It also describes the alternative of copying the minimum site files
onto LMFILE and rebuilding from there.

These are useful instructions for the maintained emulator environment, not
evidence that an MIT operator in the System 303 period used the same bridge,
directory layout, addresses, credentials, or disk-save sequence. Site-specific
values, including credentials, are not reproduced here.

## The later LMI Site Data Editor

### Provenance: not an MIT System 303 program

`l/sys/network/edit/` declares package `SITE-DATA-EDIT`, with nicknames `SITED`
and `SITE-EDITOR`, and a patchable system named “Site Data Editor.” Its core
source carries Lisp Machine, Inc. 1986 notices. Patch metadata makes the later
lineage unambiguous:

| Evidence | Release context | Finding |
| --- | --- | --- |
| `patch-3-4.lisp` | LMI Cambridge, 1986-09-12; System 110.232, Site Editor 3.3 | fixes belong to an LMI release years after System 303 |
| `patch-8-1.lisp` | Site Editor 8 | keeps network and subnet values internally numeric while writing human-readable site files |
| `patch-8-2.lisp` | Site Editor 8 | clears the current object during database flush, deletion, and initialization |
| `patch-8-3.lisp` | Site Editor 8 | corrects expert-menu comment handling |
| `patch-8-4.lisp` | Site Editor 8 | tightens subnet-mask checking |
| `patch-8-5.lisp` | Gigamos Cambridge, 1988-02-23; System 123.204, Site Editor 8.4 | prevents an unknown host display from falling into cold-load/error behavior |

The System 303 master declaration contains a commented-out `SITE-EDITOR`
optional-system line, while the editor has its own active `network/edit/sysdef.lisp`.
The maintained tree is preserving multiple layers of Lisp Machine history; it
does not make all of them components of the tagged band.

### Entry points and visible frame

`SITED:SITED` takes optional `select-p`, default true, creates a singleton
`SITE-EDITOR-FRAME`, and selects it. A system-key registration calls
`(SITED:SITED NIL)` using raw character code 6. The LMI reader and keyboard tables identify this as **Epsilon**, entered with **Greek–E** on the ordinary Lambda layout. Use System followed by that character. The registration passes NIL so the system-key machinery can handle selection. This is a source-level binding.

The Bitsavers Lambda system tape contains the editor source and its compiled counterpart, `NETWORK;EDIT;MAIN.LISP.41` and `MAIN.QFASL.41`. The source contains the literal byte 06 in the registration. The same tape's `IO;RDDEFS.LISP.65` gives the Epsilon character the value 6. In `WINDOW;COLD.LISP.187`, the ordinary table maps scan 162 octal to lowercase e, uppercase E, the Top character, and byte 06 in the Greek column. The editor's own patch directory names version 9. Its header records that the directory was written on System 123.204 with Site Data Editor 8.4 running. Those are two different version observations. [Tape and curator’s description](https://bitsavers.trailing-edge.com/bits/LMI/lambda/) · [System tape](https://bitsavers.trailing-edge.com/bits/LMI/lambda/02_system.tap)

The Release 5.0 prototype contains byte-identical copies of all three source members. On both tapes the native payload SHA-256 values in the order MAIN, RDDEFS, COLD are `e80ec39a90f38d302cd477c42c4198b34876caa312d030fe2d28187cfb1e5e47`, `2a687150193b88e684cb3b159f41b091b920c238a66c6e4369b65241e9a962c5`, and `34580a6b952743528a8cba70db0fbf2cb30cde519bd075a96f5f6560752bff2a`. To reproduce, decode the paired little-endian record lengths, collect records between tape marks, read the first record as an LMFL header and hash the following payload through its declared byte length. The Bitsavers tape SHA-256 is `d06b4887fc3781ca483dd6d9d0897f6d22d8f41288dd18c523c8a6c96648ca60`. [Prototype release archive](https://s3.us-east-2.amazonaws.com/ds.storage.0000/Lambda-Release5.tar.gz)

Bogodyne System 500's Release 1 distribution carries MAIN 42, RDDEFS 67 and COLD 191. The Epsilon registration persists. COLD's explicit LMI table spells out Epsilon in the Greek column for E. The Dvorak table moves the E row one position, but the mode-setting function documents that System and Terminal keep the QWERTY mappings. The TI-style tables also put code 6 in the Greek column of the E row. The distributed LambdaDelta SDL2 map assigns host E to scan 162 octal and right Control to Left Greek. The System-key selector was exercised through LambdaDelta’s host keyboard mapping. Direct verification on a physical Lambda keyboard remains open. [Selector trace](#runtime-probes) [Bogodyne distribution and terms](https://www.bogodyne.com/download/download-zetalisp/) · [LambdaDelta SDL2 map](https://github.com/dseagrav/ld/blob/9f2c4bcd4e010f0226ff601496acff2f5521233a/src/kernel.c#L541)

The frame has an object editor, a `Site Editor Interaction Pane`, and a command
menu. It chooses `expert` automatically on an 800-pixel-wide main screen and
otherwise starts in `normal`; Configure Window can select either. A third
`longmenu` configuration exists in source but is not offered by that command.
Expert mode removes the nonselectable section headings from the menu.

### Complete command menu

All twelve selectable commands in the pinned source are below. The four
section labels are nonselectable comments.

| Section | Command | Behavior and boundary |
| --- | --- | --- |
| Site Editor Database | Flush Database | Clears the current object and forgets all buffered editor data. The implementation does not ask for confirmation. |
| Site Editor Database | Reload | Reloads only after the database has been flushed/decached; otherwise tells the user that reload is unnecessary and explains the flush-then-reload sequence. |
| External Site Files | Point to Site Files | Selects a local or remote SYS host and site directory, confirms the change, establishes SYS, and loads `SYS.TRANSLATIONS`. |
| External Site Files | Load Site Files | Loads newest QFASLs for `DEFSITE`, `LMLOCS`, and `HSTTBL`, resets the local Chaos address, and runs site initializations. This changes the active running configuration. |
| External Site Files | Save Site Files | Confirms, then writes editor state back as the `DEFSITE`, `LMLOCS`, and textual host-table inputs. |
| External Site Files | Compile Files | Translates the textual host table to Lisp `HSTTBL` and compiles the three site outputs. |
| Editing Objects | Edit | Loads data if needed; if the current object has unsaved line changes, asks whether to annul them; then chooses an object class and object. |
| Editing Objects | Copy | Copies the current object. Hosts receive generated unused addresses; other deletable classes receive generated names. A Site is not a useful copy target. |
| Editing Objects | Delete | Chooses an object, rejects nondeletable objects and objects with referrers, confirms, deletes, and clears the current display when appropriate. |
| Editing Objects | Save Object Changes | Applies changed and deleted editor lines to the in-memory Site Editor database and consolidates them. It does not write external site files. |
| Special Commands | Parameters | Edits the Chaos host-table output, `LMLOCS` output, `DEFSITE` output, keyboard-choice threshold, and Choose-Any character; the derived `HSTTBL` pathname follows the DEFSITE host. |
| Special Commands | Configure Window | Selects `normal` or `expert` layout. |

A `Check Site Configuration` command is present only inside a block comment and
its body says it is not implemented. It is not a thirteenth command.

### Complete direct keyboard and object gestures

| Context | Key or gesture | Effect |
| --- | --- | --- |
| frame | Help or `?` | display the editor's local help in the interaction pane |
| frame | Control-L or Clear Screen | refresh the object editor and clear the interaction pane |
| frame | any other direct character | beep with no command |
| attribute label, repeatable field | Left | add another line of that attribute |
| attribute label | Middle | delete the line when deletion is allowed |
| attribute label | Right | restore the old value |
| ordinary value or empty value position | Left | edit or begin the value |
| choice value | Left | select that choice |
| object reference or restricted keyword | Left | choose from a menu, with a keyboard-input alternative where allowed |
| whole object list | Left | add an object |
| object-list element | Left | move the element to the front |
| object-list element | single Middle | delete the element |
| object-list element | other Middle click count (`M2` in who-line help) | replace the element |
| object-list element | Right | move the element to the rear |
| network address/specification | Left on a displayed subfield | edit that addressing-domain, address, network-number, or subnet-mask component |

The object chooser uses a mouse menu when the candidate count is at or below
the configurable threshold, initially 15, and keyboard input above it. `?`
lists keyboard choices. The configurable Choose-Any character defaults to
Control-Return and widens a restricted keyboard choice to the broader object
class. These are chooser behaviors, not global frame commands.

### Complete object-class and field inventory

Every object has a primary Name and zero or more Nicknames. Unknown site or
host properties are retained as user-property pairs rather than discarded.

| Class | Source-defined fields exposed by the editor |
| --- | --- |
| Site | Name, Nickname; SYS Host Login Name, optional SYS Host Login Password, Standalone, Default Associated Machine, Timezone, Host for Bug Reports, Local Mail Hosts, Long Pretty Name, Short Pretty Name, Site Specific System, Default Mail Mode, Default Printer, Default Bit Array Printer, Verify Dumps Made on LMI Lambdas, Backup Host, Time Server Hosts, Chaos Time Server Hosts, Chaos Mail Server Hosts, Spell Server Hosts, Ispell Server Hosts, ARPA Gateways, SMTP Mail Server Hosts, Chaos Host Table Server Hosts, Front End TCP Chaos Server, and user properties |
| Host | Name, Nickname, optional Short Name, System Type, Machine Type, File System Type, one or more Addresses, Services, Pretty Name, Finger Location, Location, Server Machine, Associated Machine, Printer, Default Bit Array Printer, Backup Host, Verify LM Dumps, and user properties |
| Printer | Name, Nickname, Type, and Parameters |
| Network | Name, Nickname, optional Short Name, and one or more Network Specs containing addressing domain, network number, and optional subnet mask |

Legacy site inputs `SYS-HOST`, `ARPA-CONTACT-NAME`, `DOVER`, `PRINTER-NAMES`,
`HOST-DEFAULT-DEVICE-ALIST`, and `SPECIAL-FILE-HOSTS` are ignored as direct Site
attributes during import. Some are reconstructed through the later object model
when files are emitted; “ignored as an editor line” does not mean “deleted from
the generated configuration.”

### Object workflow and persistence

The editor has two save layers:

1. Edit, Copy, and line gestures change a displayed working copy.
2. Save Object Changes validates and merges those lines into the editor's
   in-memory database.
3. Save Site Files serializes that database to the three external site inputs.
4. Compile Files produces the loadable artifacts.
5. Load Site Files mutates the currently running site and network state.

That separation explains why “Save Object Changes” is not durable site
publication. Flush Database can destroy step 2 changes before step 3, while
Load Site Files can alter a running machine without writing the source files.
Point to Site Files can redirect the entire workflow to another SYS host.

## Source findings beyond the user-facing model

- The editor's `longmenu` geometry is implemented but absent from Configure
  Window's two choices.
- Flush Database has no confirmation in the inspected implementation, despite
  being the command whose documentation says it forgets changes.
- `Check Site Configuration` is commented out and explicitly unimplemented.
- Deletion performs a full interobject-reference scan before removal.
- Host copy allocates new addresses by incrementing until no current object owns
  the candidate; this is collision avoidance inside the editor's loaded model,
  not a network-wide probe.
- The bootstrap module can build site files and invoke a disk save. That is an
  installation path, not an ordinary editor gesture, and it is not safe to run
  against preservation media without a disposable clone.
- The patch series preserves compatibility work for old site-option names and
  host-table representations; it also shows that the code continued changing
  after the core 1986 files.

## Runtime and screenshot status

No runtime screenshot is published for this page. That is an evidence boundary,
not an assumption that the program was text-only:

- System 46 has no Site Editor in the inspected source, so its site-data state
  has no corresponding application frame to capture.
- The available CADR harness boots the exact maintained System 303 band. The
  Site Data Editor source carried in the tree is later LMI/Gigamos software, is
  commented out of the optional-system declaration, and has not been shown to
  be present in that band.
- Running later editor code in the System 303 world would manufacture a mixed
  configuration and would not verify historical LMI System 110/123 behavior.

System 500.0 has runtime captures of selection, layouts, chooser, edit and file
operations. These captures remain private pending image-specific review. The
System 110 and 123 selector, layouts, chooser, gestures and prompts still need
verification on their own load bands. [LambdaDelta runtime observation](#lambdadelta-runtime-observation-on-bogodyne-system-5000)

## Safety notes for preservation work

- Read and hash site inputs before loading them. Loading is executable Lisp in
  both releases.
- Treat `HOSTS` as the maintained input and `HSTTBL` as generated output only
  within the exact build procedure that produced it.
- Do not publish restoration site credentials, private host inventories, or
  local network addresses merely because their containing source tree is
  public.
- Never test Point, Save, Compile, Load, bootstrap, or disk-save operations on
  the only copy of a load band or site directory.
- Keep System 46, maintained System 303, and later LMI Site Editor findings
  labeled separately in any derivative catalog.

## Open questions

- TODO: identify the earliest passive DEFSITE shipped with the generated HSTTBL and LMLOCS. The two host files date to System 65.0 and the active declaration to the 78.20 transition.
- TODO: locate the matching graphical Site Data Editor manuals for LMI System
  110 and Gigamos System 123, then compare their documented menu to this exact
  source. The 1985 Release 2.0 manual documents a command-prompt workflow.
  [The earlier Release 2.0 SITED prompt](../site-data-and-namespace-administration-reimplementation-specification.md#the-earlier-release-20-sited-prompt)
- TODO: determine whether any shipped configuration exposed the defined
  `longmenu` layout. Bogodyne 500.0 offered Normal and Expert at 1024 pixels.
  The source-defined automatic choice at 800 pixels remains untested. [Layout probe](#runtime-probes)
- TODO: trace whether a visible editor field uses the `n-tuple` predicates and
  how their returns affect validation. Direct dispatch is verified for Bogodyne
  500.0. Earlier editor releases still need their own comparison. [Tuple method dispatch](#tuple-method-dispatch)

## Sources

- MIT CADR System 46,
  [`login.42`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lispm2/login.42),
  [`chstbl.43`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio/chstbl.43),
  [`chsaux.113`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio/chsaux.113), and
  [`qfile.31`](https://github.com/mietek/mit-cadr-system-software/blob/8e978d7d1704096a63edd4386a3b8326a2e584af/src/lmio/qfile.31),
  revision `8e978d7`; verified 2026-07-18.
- Maintained LM-3 System tree,
  [`sysdcl.lisp`](https://tumbleweed.nu/r/lm-3/file/l/sys/sys/sysdcl.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  [`qmisc.lisp`](https://tumbleweed.nu/r/lm-3/file/l/sys/sys/qmisc.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91),
  [`login.lisp`](https://tumbleweed.nu/r/lm-3/file/l/sys/sys2/login.lisp?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91), and
  [`network/edit`](https://tumbleweed.nu/r/lm-3/dir?ci=4df393c68d7f083ce42d5c377039d26043cc18a9031ace28258dc97f4137eb91&name=l/sys/network/edit),
  check-in `4df393c`; verified 2026-07-18.
- Maintained LM-3 `usite` checkout, check-in
  `8f717978b458b40adf1e238aaf177f5bc54ef46881268e03b787ba57b0d30a0e`;
  local `site.lisp`, `lmlocs.lisp`, `sys.translations`, and operator note
  inspected 2026-07-18.

## LambdaDelta runtime observation on Bogodyne System 500.0

On 2026-12-06, a fresh LambdaDelta machine booted the official Bogodyne
ZetaLisp System 500.0 Release 1 installation tape. The restored and loaded
editor identified itself as **Lambda Site Data Editor (V. 10.0)**. System
followed by Greek–E opened the frame. **Compile Files** completed.
**Load Site Files** read all three QFASLs and reached site initialization,
then stopped in the Site Editor Data Decache initialization on both attempts.
This experiment covers the Bogodyne profile and leaves a matching historical
System 110 or System 123 runtime as an open question.

### Installation and editor load

The stock SDU Monitor 102 accepted `init`, then `/tar/setup clear eagle sp
shell` (setup 25) and `/tar/load` (loader 307). The loader identified the
blank Eagle disk, created the unit-0 label for one Lambda, and accepted
`install`. It copied SDU5 3.0 revision 14 into `UNX6`, ULAMBDA 1764 into
`LMC1`, and 500.0 into `LOD1`. After `q` and an orderly emulator exit, the
console boot used SDU switch 1. In `config`, the operator answered `y`,
entered `lambda` and `switches`, issued `set use_multiplier`, pressed Return,
and exited both command levels with `x`. `newboot` followed by `boot`
reached the Lisp Listener. The stock band initially reported an invalid
file-system version on the empty `FILE` partition.

The first listener accepted `(si:set-pack-name "LISPM-A")` and
`(si:%halt)`. F11 left the emulator displaying Halted in two attempts. A
clean emulator restart followed by `newboot` and `boot` returned to Lisp
with the new pack name. On that boot `(fs:initialize-file-system)` asked
whether to overwrite unit 0's `FILE` partition. Answering `yes`
initialized the scratch LMFS. Two F12 presses selected the private backup
subset. It retained 30 complete LMFL files from the archive in tape order
with their original SIMH record framing and a terminal double file mark.
The selector was the pathname directory prefix `RELEASE-1.DEFAULT-SITE`
or `RELEASE-1.NETWORK.EDIT`. System–B opened Tape Utility Frame 28.
Retrieve → Restore Files asked for login, accepted `museum t` with the
init file skipped, restored to the local disk, and reached End of Tape.

The first editor-load attempt was interrupted after the guest began loading
`WINDOW.QFASL`. The launcher returned status 143 and the emulator logged a
broken X connection. A subsequent boot mounted the same scratch LMFS and
read the restored files. The successful run loaded
`LM-A: RELEASE-1.DEFAULT-SITE; SYS.TRANSLATIONS`, logged in with init skipped
when prompted, and evaluated `(make-system 'site-editor :noconfirm)`. The
listener reported loading the precompiled WINDOW, ATTRIBUTE, BOOTSTRAP,
DATA-TYPES, and MAIN modules, followed by the experimental Site Data Editor
version 10. The tape's `MAIN.LISP` version 42 is 27,168 bytes (SHA-256
`3e318f216fd5a63958c5019bbea5bee6c3614d757b09ddcaaf35f0344c543c48`).
Its 16-bit `MAIN.QFASL` version 42 payload is 45,824 bytes (SHA-256
`ccb7907eb9807fdac62d8c25e0036f4c79c2a3884ce53f83f397b33d83faacfe`).

### Runtime probes

- **Selector and layout.** A held and released F1, followed by a held right
  Control while pressing and releasing E, selected the Site Editor. An earlier
  combined host key injection had left the listener selected. The
  1024-pixel-wide console opened in Normal with a left-side menu and section
  headings. Configure Window offered Normal and Expert. Expert moved the
  twelve commands into two rows across the top and removed the four headings.
  A subsequent `(sited:sited)` also selected the frame. The hidden
  `longmenu` geometry and 800-pixel automatic choice remain source observations.
- **Chooser.** Edit imported the supplied SITE, LMLOCS, and HOSTS text data,
  then offered Network, Printer, Host, and Site. Selecting Site opened a
  one-entry mouse menu for DEFAULT-SITE. Parameters displayed threshold 15
  and Choose-Any Control-Return. Setting the threshold to 0 through that
  dialog made the same one-entry Site choice a keyboard prompt. Typing
  `?` listed the candidate and typing `default-site` selected it.
  Control-Return widening was untested.
- **Edits and confirmations.** Clicking the Standalone Yes choice changed the
  displayed selection. Edit then asked whether to annul the changes and
  accepted `no`. Right-clicking the Standalone attribute label afterward
  trapped with undefined function `:L` in the compiled
  `ATTRIBUTE :CASE :EDIT ATTRIBUTE` handler. The source routes that gesture
  through `MOUSECASE` toward `:EDIT-REVERT`. The cause of the compiled trap
  remains open. In a fresh frame, Save Site Files opened a mouse confirmation
  labeled `Save out changes`. Abort dismissed the confirmation.
- **Compile Files.** It translated `SYS: CHAOS; HOSTS TEXT >` to
  `SYS: SITE; HSTTBL LISP >`, compiled SITE, LMLOCS, and HSTTBL, and printed
  `Done`. The run used release inputs restored onto the private LMFS.
- **Load Site Files.** With the pane initially Empty, and again after selecting
  DEFAULT-SITE, it reported loading SITE, LMLOCS, and HSTTBL QFASLs and
  printed `Running initializations...`. Both attempts entered the debugger
  before completion. The error was a fill-pointer write of −1 to a
  zero-fill-pointer array in `SI::SET-FILL-POINTER`, called by
  `TV:TEXT-SCROLL-WINDOW :DELETE-ITEM` and the editor's combined
  `:DELETE-ITEM` method. The debugger offered a restart for the Site Editor
  Data Decache initialization. In the distributed source this initialization
  calls `FLUSH-DATABASE`, which clears the pane via `:SET-OBJECT NIL`.
  `WINDOW.LISP.17` starts deletion at the fill pointer and continues through index zero.
  `TSCROL.LISP.77` decrements the fill pointer on each delete. The extra
  deletion accounts for the observed transition from zero to −1.
  Treat the run as a partial site update. The QFASLs had already executed
  before the initialization error, and successful completion was unobserved.

The session leaves Copy, Delete, Point to Site Files, Save Object Changes,
confirmed Save Site Files, and other untested pointer gestures open.

### Tuple method dispatch

In the tape's `ATTRIBUTE.LISP.10`, `N-TUPLE :VOID-P` uses
`(some #'identity value)`, and `:COMPLETE-P` uses
`(every #'identity value)`. In the running guest, each case constructed a
fresh `SITED::N-TUPLE` with `:N 2`, cue strings `("A" "B")`, item types
`(T T)`, and the indicated value. Calling each predicate through `SEND`
returned the same values predicted by those two forms.

| Value | Runtime `:VOID-P` | Runtime `:COMPLETE-P` |
| --- | --- | --- |
| `(NIL NIL)` | `NIL` | `NIL` |
| `(NIL T)` | `T` | `NIL` |
| `(T T)` | `T` | `T` |

The loaded flavor therefore reports a wholly empty two-element tuple as
non-void and a partly or wholly filled tuple as void. This direct dispatch
probe leaves the effect on actual editor lines open.

### Session identity

The local session `lambda-site-editor-20261206` used `agent-job` and a fresh Linux
user and network namespace for each emulator process. Loopback was the sole
addressed host interface. The emulator created an unconfigured private TAP,
and the namespace had no route to an external network. SDU switch 0 listened
on port 3637 inside that namespace, and the serial client connected over its
loopback. Switch 1 used the 1024 × 800 SDL console on a cookie-authenticated
X.Org Xvfb 21.1.24 server with TCP and MIT-SHM disabled. Input was sent by
XTEST using xdotool 4.20260303.1. Captures were taken from the SDL window
with ImageMagick 7.1.2-35. Pixel hashes cover row-major, eight-bit RGB bytes.

LambdaDelta 0.98.3 was built from revision
`9f2c4bcd4e010f0226ff601496acff2f5521233a` with GCC 16.2.0 and
`--without-SDL1 --with-SDL2`. The executable used SDL2-compat 2.32.74 and
glibc 2.44. The build used the legacy `ld.conf` reader. The configuration
specified disk unit 0 on the scratch image, rotary switch 0 for installation
and 1 for console boots, an unconfigured TAP, and SDL window-close handling.
The two external ROMs are from the release archive. This LambdaDelta revision
synthesizes the memory-board ROM in `mem.c`.
[LambdaDelta installation instructions](https://github.com/dseagrav/ld/blob/9f2c4bcd4e010f0226ff601496acff2f5521233a/README.md#installing-a-new-machine) ·
[Memory-board emulation](https://github.com/dseagrav/ld/blob/9f2c4bcd4e010f0226ff601496acff2f5521233a/src/mem.c) ·
[Bogodyne distribution](https://www.bogodyne.com/download/download-zetalisp/)

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| LambdaDelta executable | 642,136 | `fdec63c0e6480a996f4f2f2164e3b1155e753e0827031625d40d258492cc1395` |
| Official `system500` archive | 18,675,223 | `847b76836140923fe3bf962507681d578e4d9861ce53525ad206e83e4e3e75df` |
| `SDU.ROM` | 65,536 | `93647405a71f3c38c71e79270ab15b9deaafa2341f3310d6db9e0439b260013e` |
| `VCMEM.ROM` | 2,048 | `bfdbe32a3b38324121a5e143432d3c0fd27920bb7b254044da848447052d6964` |
| `00-install.tap` | 25,862,964 | `4389a9e2500028bdd96950859b9bcaa8b5ed1a354a8fbc99df049666c20f002d` |
| `01-distribution.tap` | 43,634,672 | `681e82f880996f7c0e1ef3b3f78c2821cfb6edfbd41c31d7b596c4c86b5ce875` |
| Private `02-site-editor-subset.tap` | 644,452 | `84ff914fb6ad12c24e3bd7ae895f7765c67d97711acfb32241ee867bae8e2b68` |
| `bootstrap.lam-uload` | 32,077 | `b38e6bc8e3e122620cb0285b65ec066b880c88cdea64aa1c1c44b6e3d22a805e` |
| `ulambda.lmc-sym` | 114,934 | `3e7a8e2f2c4d7d4fdcb93fdfc9d034e11b53a8ffbaed4a9a7c1d5d268b7e6f2f` |
| Installed `LOD1` partition, including padding | 30,720,000 | `24e7a2f107ed30d64714476935a84995d2285eeb8ccb96c2a2ea153e9da4149a` |
| Installed `LMC1` partition, including padding | 512,000 | `ed1d5005a73b7b4c2f5e6cc7998955bdcdbe69152eb591e4dd15c4da45457710` |

The 536,870,912-byte scratch disk began as all zeroes
(`9acca8e8c22201155389f65abbf6bc9723edc7384ead80503839f49dcc56d767`).
Its SHA-256 after tape installation was
`97d95d5335ce142f680561c7533167b7397393c881ab78ec02ca0550da730d19`.

The restored disk after the interruption hashed to
`78e316cd65d396a79fe752291bb7643e7e6aaffed78addea5b364e4be1d0d7d0`.
The install and boot versions of `ld.conf` hashed to
`f61138358e26916115a5c46a776c7aa3e4ab1ea2b275e8a229faabaa4e9a9662`
and `d61e5cd8f5ad2e5c8c2baf2ba837402a0716e4748861c23e1dac005f7685ad85`.
The final scratch disk hashed to
`1dd71fadad7fbed289f34b10852b4b880bdee586d9db352b3ac95d6c1cc58971`.
The final 2,048-byte `CMOS.RAM` and 50-byte `RTC.RAM` hashed to
`8427f4586e0807b6259c33bfc871857f20c0966a070bea1aa0a972c0406d5184`
and `968bee284314e2cc2405a3349b0b2adeab4a2165cc5d98abab8040b71facb7b7`.
Readback with Lambda Disktool 0.1 confirmed identical LOD1 and LMC1 partition
hashes after shutdown. The private tape copies also retained their listed hashes.

After the second Load error, the operator switched to the Lisp Listener,
dismounted LMFS with `(fs::dismount-file-system)`, and invoked `(si:%halt)`
from the Tape Utility interaction pane. The final window title reported
`Halted`. A window-close request then produced emulator and launcher exit
status 0, with the emulator process and private X server gone. The final
run required no forced stop. The earlier interrupted load is recorded
separately from this shutdown.

### Capture record

The raw captures and ordered host input log are private session evidence.
The editor captures came from window 2097205 in the fourth emulator launch.
The final window reported a 1024 × 800 client at (64, 50) in its private X
screen. The serial transcript SHA-256 is
`158f7db7a216861c5bacea071befacbb0dcf70041d28f48d144cf0c17599ed76`
and the ordered action log SHA-256 is
`c7d27d5df33169fdd892d56ba40d77f41c93017da9a9b65450e547b6dd22e9f0`.
Screenshots remain unpublished pending image-specific review. Populated Site
captures show credential fields, so those images remain private.
[Repository screenshot policy](../screenshot-publication-rights-review.md)

| Capture | Runtime observation | PNG SHA-256 | RGB SHA-256 |
| --- | --- | --- | --- |
| `selector-explicit.png` | Normal frame after System and Greek–E | `4bc9a1617a519a06476e3347b50c4e71fb642442344180a0ef2a959b6cb3e98b` | `b44f3f6ccc43a7974eb5fb8b501163a7a66ed597277fd3fac5bf336107f5bd39` |
| `layout-popup-live.png` | Configure Window choices | `8499e694ecd0622c6f3a6a097da6cc4fca812ec55f6c70479d179690be36155d` | `738b715f6747531b476504ce4a721b2b6e8f357c6d045561ee831b96ee8a4694` |
| `layout-expert-ready.png` | Expert frame after redisplay | `9b31151ebcd223818810c82d28211f8b3b20b2b3a7bdc2c7b56dca52facc9380` | `0cc48486553452e20724461dbbca07e9266f840bb0b391c565a740da88df59d4` |
| `parameters.png` | Initial chooser settings | `22e89635468e9dc78891ee8d92e195018249b1629cc3d49a2b9d0f69567e2bc9` | `968c616561578d503b6eecec8b484136ef5e2c52a08790aa055ac4dedf7fce30` |
| `threshold-keyboard-help.png` | Keyboard chooser help with threshold 0 | `25d0b74c9c961852bb071aef2e2a6b4b44fb5b10cc1b7938908d7d2127646ea5` | `efaeec9812ad383ef4acb42dba04ab301ad1f34dc62b2e84861544b486246ea1` |
| `edit-annul-prompt.png` | Edit prompt after changing Standalone | `1b92416fa9ef042869db45a37c707efdfeb166d3b655bc73f74ae762003083d0` | `b81dbeec73c15c7d69c609d1f72abca73cb6c165f98df4bd06092318bd8fb8b0` |
| `save-confirmation.png` | Right-click revert handler trap | `d8169b033ecb56eb679aabe12d0f876a0834b87550ba4352cc80ff6fcd78958f` | `7be57bf96755256aa5d1caf44c0a674df92afb47370ddbdf2a710c6e6a8e4a4c` |
| `save-files-confirm-live.png` | Save Site Files confirmation | `88383507a8bf579d5ae5779d3c258de99bd2543093f4669dff8577a441aa71cb` | `c75a148bdd9d3390fb9193d8f911f5ce2d94cf4ab24604f98ac030f9501c2c6d` |
| `compile-result.png` | Compile Files completed | `be5efc5fe07cd386d9ba7ceebc2b59930419c1642f44edce91b0fd3bace727f2` | `b0c55106fc6e6462ef4c4947c736d0762ead0efc9f68d284aeab0f7a44b9e362` |
| `load-update.png` | Load error from an Empty pane | `5ac2e2c5cbf5d45bcb28cfa2944de812471f995b743a08d913809ad3ecacb456` | `0da7e1e83bb331279f275219c348c9f48503466d21370fdd1ef996603141c752` |
| `load-populated-watch.png` | Load error from a populated pane | `14d6d81274048c7d142b45eca242a259e7379761928c8dc8800038d2f507df14` | `2723db1eb30373f35c82572064a6cab7e8876756b1c10ccc762476d0956e64ad` |
| `tuple-results-ready.png` | Tuple method results in the Lisp Listener | `9db829fd3948ddea8fea9252ba8065c4750b7bfbc153bbb019f5c156ab2e77b5` | `1789352b09b63932ae18ae6ce2d5c405209262d3805fcc5844f35bccd538ac4b` |
| `final-halted.png` | Final guest halt | `dec07b78fab160f74e242034fd66b544a107fd57deef9e76fbb7218b78d21a19` | `542881328fc0667671bcdb8682e58cb87b59b991af887d9c974fd8a45b2186aa` |
