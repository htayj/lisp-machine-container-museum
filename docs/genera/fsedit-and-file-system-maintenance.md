---
type: Artifact Analysis
title: FSEdit and File System Maintenance in Symbolics Genera
description: A rights-conscious, manual- and artifact-grounded dossier on Genera FSEdit, the four File System Maintenance menu levels, LMFS salvage, partitions, and destructive-operation boundaries.
tags: [genera, fsedit, fsmaint, lmfs, salvage, file-system, preservation]
timestamp: 2026-12-06T15:52:30-05:00
---

# FSEdit and File System Maintenance in Symbolics Genera

Genera's File System Maintenance program is two interfaces in one
frame. FSEdit is the ordinary, mouse-oriented tree editor for viewing and
changing directories, files, links, and properties. Behind it are three
progressively more hazardous maintenance menus for backup media,
free-record management, server shutdown, LMFS salvage, partition changes,
initialization, and finally direct editing of active file-system
structures.

The distinction is a data-safety boundary. Browsing a tree is not
equivalent to running the Salvager; soft deletion is not immediate
expunging; flushing the free buffer is not a hierarchy check; and
initializing or removing an LMFS partition can irretrievably destroy
data. The installed documentation itself grades the four menu levels
from general operations to “extremely dangerous” internal
manipulation.

This page records all 33 menu labels in that four-level framework, all
20 documented FSEdit object commands, every documented direct mouse
gesture and configuration switch, and the complete stated Salvager
option surface. It does not reproduce licensed Symbolics source or
Help prose. The earlier MIT disk-label and LMFILE layers are documented
separately in
[Disk labels, packs, checkout, and file-system repair](../mit-cadr/disk-labels-packs-and-file-system-repair.md).

## Evidence and rights boundary

The installed Help database and the limited source subset came from the
licensed Open Genera release and remain untracked. The decoded Help
stays under the ignored build tree. This article publishes only
portable artifact identities, short interface labels, factual
inventories, and original analysis.

| Licensed artifact | Bytes | SHA-256 | Use in this study |
| --- | ---: | --- | --- |
| doc/installed-440/fsed/fsed1.sab.~27~ | 42,970 | b9efac9a9abb05018fc05ae1c33a75c632019d2e0c02a21364a278bd08b21b32 | FSEdit gestures, commands, variables, and display format |
| doc/installed-440/site/site1.sab.~53~ | 293,406 | 827915f0be3b308e7988af80ed53020b2928afcd6910aaeb1979bf59277a5728 | File System Maintenance framework and 33 menu labels |
| doc/installed-440/file/file2.sab.~27~ | 36,113 | 9d0d59bec39b87e2171b421db0aa706bed800fba446374803b10b2f96f74f6a0 | LMFS directory pathname syntax |
| doc/installed-440/file/file7.sab.~59~ | 97,800 | 68be53ced439bdffe36310ada5bc5152b9bbcbe40a7271f54bf7455827104b18 | free records, LMFS Salvager, properties, and links |
| doc/installed-440/file/file8.sab.~34~ | 20,745 | 79325ecbd99b6271806207dfd08ad96f5fdcfdaecead44bedd0bdb4f02e9f810 | LMFS organization and operations |
| doc/installed-440/file/file9.sab.~35~ | 5,097 | 33b2c4b75b0a44479ece416f84040da24e8b2df56ea37dc8b0190f87d18a5fd6 | local LMFS maintenance entry points |
| lmfs/defstorage.lisp.~3033~ | 61,929 | dee8e9b5dc62948bb8208cc28450d1ca45bbba5322a0901d2658d02e7794ba8a | flat storage-description substrate |
| lmfs/fs-user.lisp.~109~ | 4,927 | e73fc6dcda32fc3fd51aef046f44a5962b9c60a66f0ea027fa3f2403cead877f | local/remote LMFS access-path boundary |
| lmfs/lmfs-pathnames.lisp.~79~ | 18,054 | d32dbc2b91283339ec75ec2cfe586b8080b38da8d4a1b177515f1b1169e6a9dc | LMFS pathname behavior in the distributed subset |
| lmfs/fep-pathnames.lisp.~129~ | 13,629 | 6eb480065501ef795ec78adad5171f33a135f764ec8ecd6ad96fb4761f0ab1c0 | FEP pathname behavior in the distributed subset |

The inspected source subset does not contain the implementation of the
FSEdit frame, its object menus, the File System Maintenance command
levels, or the LMFS Salvager. Consequently, the user interface and
maintenance behavior below are installed-Help and public-manual
findings unless labeled as source evidence or an XL1200 runtime observation. A
future complete licensed-source recovery is required for the same
code-level completeness achieved for the MIT tools.

## Names and boundaries

| Name | Role |
| --- | --- |
| File System Maintenance, or FSMaint | The whole frame: command menu plus a large interaction/editor pane |
| FSEdit, or File System Editor | The tree-oriented state of the large pane |
| LMFS | The Lisp Machine File System being maintained |
| FEPFS | The Front-End Processor file system that holds LMFS partition files, boot files, and suitable emergency logs |
| Salvager | The LMFS record scanner that rebuilds free maps and can inspect hierarchy and repatriate orphans |
| Dired | A separate Zmacs special-purpose directory editor; it is not FSEdit |

The frame starts with a command menu above a Lisp Interaction pane. A
Tree Edit command changes the large pane into FSEdit. Lisp Window
changes it back, where Command Processor commands or Lisp forms can be
entered. The menu has four nested levels; deeper levels expose operations with greater potential for damage.

## Entry points and a version discrepancy

The installed Genera 8 documentation gives three entry routes:

- Select F;
- the Command Processor command Select Activity File System
  Operations; and
- File System in the System menu.

Those are intended documented routes, not all confirmed behavior of the
repository's live 8.5 world. A fresh runtime inventory documented in
[Activities, Select keys, and the System Menu](activities-and-system-menu.md)
found no Select F binding and no File System Maintenance entry in the
live activity table. The 8.5 release excludes LMFS on the VLM.
[Release profile and selector evidence](../disk-labels-packs-salvage-and-file-system-maintenance-reimplementation-specification.md#preserved-runtime-evidence-and-screenshot-limits)

The workbook assigns three gestures to Tree Edit Home Dir:

| Gesture | Workbook behavior |
| --- | --- |
| Left | Use the user's directory on the file-server machine |
| Middle | Use the user's directory on the current machine, or notify if none exists |
| Right | Prompt for a host, then use the user's directory there |

Site Operations Help describes only the home-directory result. The XL1200 8.3 runtime corroborates the three gestures for the tested local host. The stock 8.5 world lacks this activity.

## FSEdit's tree model

The selected base directory opens automatically. Each inferior appears
as an indented row:

- a closed directory initially has a pathname row with no inferiors;
- opening it inserts rows for its contents;
- a file row has name, type, version, lengths, dates, and available
  ownership/flag fields; and
- a link row substitutes an arrow and target pathname for ordinary
  length detail.

Opening successive directories produces a recursive tree, not a new
window for each directory. Closing a directory hides its inferiors.
The ordinary mouse scrolling behavior handles trees larger than the
pane.

FSEdit caches an opened directory. If another user changes it, the
display can be stale until Decache tells FSEdit to discard the cached
model and reread the directory. This is an important operational
distinction: Refresh Display repaints the current view, whereas Decache
refreshes its file-system data.

### Directory-row notation

The documented common row can contain:

| Field or mark | Meaning |
| --- | --- |
| leading D | object is soft-deleted |
| physical volume | storage volume, where the host reports one |
| name, type, version | pathname components |
| blocks and bytes with byte size | two size representations |
| creation date and time | creation timestamp |
| reference date | most recent reference date |
| X= date | last expunge date on a directory, in place of reference date |
| author and last reader | identities where the host records them |
| exclamation mark | not backed up |
| at sign | do not delete |
| dollar sign | do not reap |
| arrow and pathname | link target |
| DIRECTORY | directory object in place of byte length |

Fields depend on the remote file-system protocol. Their absence is not
evidence that a generic concept does not exist on another host.

## Direct FSEdit gestures

With TV:*USE-NEW-FSEDIT-COMMAND-SET* at its default true value:

| Gesture on an object row | Operation |
| --- | --- |
| Left | Toggle an open/closed directory; on a file, show the file |
| Middle | Delete or undelete the selected object |
| Right | Open the object-sensitive operation menu |

Setting that variable false restores the pre-Genera 8.0 mapping:
Left opens and Middle closes. It removes the direct Middle
delete/undelete gesture; deletion remains available from the menu.

TV:*CONFIRM-FSEDIT-QUICK-SOFT-FILE-DELETION* defaults true. Setting it
false removes confirmation only when the target host supports soft
deletion and therefore undeletion. FSEdit always confirms deletion on a
host where deletion is immediate. This prevents a preference intended
for reversible LMFS deletion from weakening the hard-delete boundary
on another file system.

The installed FSEdit Help defines no dedicated keyboard command table.
It refers to ordinary scrolling and to keyboard continuation after
typeout, while the encompassing Lisp Interaction pane accepts commands.
The XL1200 tree also responds to the keyboard Help key. Its behavior depends on the active pane and on whether typeout or an object menu is already visible. [Loaded Help observations](#deleted-files-directory-links-and-help-on-the-xl1200)

## Complete FSEdit object-command inventory

Right-click presents only commands applicable to the selected object's
type and the host's capabilities. These are all 20 commands documented
by the inspected installed Help:

| Menu command | Objects | Behavior and boundary |
| --- | --- | --- |
| Delete | files, directories, links | Mark for soft deletion; shown only for a live object on a host with undeletion |
| Delete (immediate) | files, directories, links | Confirm hard deletion, then remove the row; used where soft deletion is unavailable |
| Wildcard Delete | directories | Prompt with wildcard defaults, list matches, confirm, delete with per-object error reports, and update the display |
| Undelete | files, directories, links | Restore a D-marked object where the host supports soft deletion |
| Rename | files, directories, links | Prompt for a new name; a full pathname can also move a file or link, but not a directory, to another directory |
| Show Properties | files, directories, links | Type out each property and value over the tree until keyboard continuation or Refresh Display |
| Edit Properties | files, directories, links | Use Choose Variable Values for changeable system and user properties |
| New Property | files, directories, links | Uppercase the supplied property name; an empty value removes the user property |
| Show | files, links | Display file contents without updating the reference date; a link must be transparent to read and target a file |
| Create Inferior Directory | directories | Prompt for a simple inferior name and create it |
| Create Link | directories | Prompt for link name and full target pathname |
| Expunge | directories | Permanently remove soft-deleted entries; offered only where the host supports the operation |
| Open | closed directories | Insert all ordinary inferiors; equivalent to the current Left gesture |
| Selective Open | directories | Open only entries matching a prompted wildcard; unspecified components default to a wildcard |
| Close | open directories | Hide the inferior rows |
| Link Transparencies | links, directories | Edit a link's operation transparencies or a directory's defaults, then choose Do It or Abort |
| Decache | directories | Discard the cached directory model and reread it from the host |
| Hardcopy | files | Open the system hardcopy menu for the file |
| Edit File | files | Invoke Zmacs on the file |
| Load | files | Load the file into the running Lisp world |

The Link Transparencies choice exposes five documented operation
keywords:

| Keyword | Operation redirected to the target when transparent |
| --- | --- |
| READ | open for input |
| WRITE | open for append |
| CREATE | open for output |
| RENAME | rename |
| DELETE | delete |

Defaults can be set on a directory for newly created links. This makes
a link's behavior operation-specific rather than a single
follow/do-not-follow switch. Directory links are a special case: the
documentation permits chains up to ten links and says the transparency
list is not interpreted while resolving such a directory chain.

Delete and Expunge must also be kept separate. Soft-deleted LMFS
objects can be undeleted. Expunge makes the corresponding storage
reclaimable and is not undone by FSEdit's Undelete command.

## All four File System Maintenance menus

### Level 1: general file-system operations

| Command | Behavior |
| --- | --- |
| Tree Edit Root | Enter FSEdit with the local root as base |
| Tree Edit Any | Prompt for a base directory, local or remote, then enter FSEdit |
| Tree Edit Home Dir | Enter FSEdit at a home directory; gesture details are version-sensitive as described above |
| Lisp Window | Return the large pane to Lisp Interaction state |
| Refresh Display | Clear overlaid typeout or continue from a More pause, then repaint FSEdit |
| Help | Type general help for the frame and FSEdit |
| Local LMFS Operations | Enter the Level 2 local-control menu |

Level 1 is the ordinary user surface. It can still change or delete
files through FSEdit, but it does not directly expose raw LMFS
structures.

### Level 2: local control and backup

| Command | Behavior and notable options |
| --- | --- |
| Incremental Dump | Dump the changed portion of the local root; Accept Values exposes its parameters |
| Complete Dump | Dump the complete local root; Accept Values exposes its parameters |
| Consolidated Dump | Produce a consolidated local-root dump; Accept Values exposes its parameters |
| Read Backup Tape | Retrieve individual files or reload a tape; its pop-up can instead list or compare |
| Find Backup Copies | Prompt for a file specification and locate matching tape copies |
| Display Tape Map | Prompt for a tape number and display the expected directory; a host and tape-directory pathname can select a remote catalog |
| List Backup Tape | Prompt for a mounted tape specification and list actual contents |
| Compare Backup Tape | Compare a mounted tape to local LMFS; Read Backup Tape is the documented route for remote comparison |
| List FEP FS Root | List the default disk unit's FEPFS root |
| Free Records | Left/default reports free, used, and total; Middle writes a per-directory usage report; Right reports usage by partition |
| Flush Free Buffer | Write the in-core pool of free records to disk; logout normally does this |
| Close All Files | Close every local and remote file open by the machine, including valid program use |
| Expunge Local LMFS | Expunge every local directory and report recovered space |
| Server Shutdown | Left schedules and announces shutdown; Middle cancels; Right reschedules |
| Server Errors | Display accumulated file-server error messages |
| Exit Level 2 | Return to Level 1 |
| LMFS Maintenance Operations | Enter the dangerous Level 3 menu |

Close All Files is not scoped to damaged LMFS files. It calls the
generic close-all operation and can disrupt healthy programs using
either local or remote files.

Server Shutdown is also narrower and broader than its label suggests.
It does not stop local LMFS operation. At the scheduled time it closes
and disables all Chaosnet servers on that machine, not only the file
server. The default delay is five minutes, and users receive periodic
notices containing the operator's message.

### Level 3: potentially destructive LMFS maintenance

| Command | Behavior and boundary |
| --- | --- |
| Salvage | Rebuild free maps and optionally check the hierarchy and repatriate orphans |
| Initialize | Create a new local LMFS or, through its Right menu, add a partition file; wrong use can destroy the existing file system |
| Check Records | Walk the hierarchy top-down and report record inconsistencies without performing the full salvage |
| Grow Partition | Select an LMFS partition and add a prompted number of blocks |
| Remove Partition | Evacuate files and directories, verify capacity, remove the partition, and optionally delete its now-empty FEP file |
| Exit Level 3 | Return to Level 2 |
| LMFS Internal Tools | Enter the extremely dangerous Level 4 menu |

Initialize's Right gesture offers New File System and Auxiliary
Partition paths. Added partitions are initialized by the system as part
of creation and must not be separately initialized. The documented
prompts include the FEP pathname and number of blocks. The initially
offered pathname is suitable for New File System and is explicitly
documented as never correct for Auxiliary Partition, so it must be
replaced rather than accepted by habit. An operation in progress must
not be interrupted; the documented estimate is about one minute per
4,000 records. Using this LMFS tool to create paging space is
specifically outside its contract and can destroy the file system.

Remove Partition first walks LMFS and evacuates objects to other
partitions. It reports insufficient space and can stop if the selected
partition is not empty. Its optional FEP-file deletion is only valid
after evacuation. The documentation explicitly excludes direct
manipulation of the active LMFS partition files and partition table,
including lmfs.file, lmfs1.file, and fspt.fspt.

### Level 4: active internal structures

| Command | Behavior |
| --- | --- |
| Active Structure Edit | Display active LMFS internal structures in an editable scrolling view |
| Exit Level 4 | Return to Level 3 |

Active Structure Edit is a debugger for people who already understand
the implementation. It is not a property editor and has no
source-verified transaction, undo, or validation guarantee in the
available evidence.

## Free records and crash behavior

LMFS keeps a small working pool of free records in memory; the
installed documentation describes roughly 30 records in normal use.
Those records are marked as in use in the on-disk free map while held
in the pool. A crash before the pool is flushed can therefore strand
space, but it should not make the same record available to two files.
Flush Free Buffer makes that state durable, and logout normally invokes
the same protection. The Salvager reconstructs the map and can recover
stranded records.

Free Records reports three different views because they answer
different questions:

- Left/default compares the maps' free and used totals and can expose
  lost records;
- Middle attributes record use by directory into a requested output
  file; and
- Right reports use by physical LMFS partition, which is the necessary
  capacity evidence before growing or removing one.

## LMFS partition files and FSPT

An LMFS installation can use a default FEP file on the boot drive and
additional FEP files as partitions. An optional FEP:>fspt.fspt table
records which FEP files comprise the local LMFS. If that table is
absent, the boot-drive lmfs.file is the default.

The LMFS partition contents do not themselves record their current FEP
pathname. That permits moving a partition file if FSPT is updated to
the new location, but it also means preservation provenance must retain
both the partition bytes and the external table that assembles them.
The table file is metadata for the set, not an interchangeable data
partition.

## The Salvager

### Complete option surface

Salvage opens an Accept Values menu. For a multipartition LMFS it first
lists the partitions, then provides:

| Option | Values and effect |
| --- | --- |
| partitions | select some or all for scanning |
| Top-down treewalk record check | Yes or No; after other work, walk from root and report bad records, missing files, and hierarchy disagreements |
| Check for and repatriate orphans | Yes or No; find unreferenced objects, restore them to the hierarchy, and replace bad directory records |
| Output recording | Tape, File, or Console only |
| File for output | destination used by File recording |

If any partition is deselected, the orphan option disappears. The
reason is architectural: repatriation requires a model of the complete
hierarchy, which cannot be established from only part of the local file
system.

The Genera 8.1 release notes changed the repatriation default to No
because automatically reinserting orphan objects was judged less safe
than making the operator request it. That is a versioned behavior
change; a screen from another release must not be assumed to use the
same default.

### What it repairs

The documented Salvager:

- reads every selected LMFS record;
- always reconstructs free-record maps;
- identifies records in use and free;
- finds objects present in storage but absent from the directory
  hierarchy;
- can repatriate those orphans;
- can perform a separate root-down hierarchy check; and
- can replace bad or misplaced directory records with fresh empty
  records.

When an orphan's intended directory cannot be recovered, it is placed
under a >repatriations>lost-N directory for human inspection. Orphan
storage remains in use even when repatriation is disabled, so the map
rebuild does not silently reuse its records.

The installed documentation characterizes repatriation as not losing
files. Because the actual Salvager source is absent and no destructive
runtime experiment was performed, this page records that as the
vendor's intended guarantee, not an independently verified outcome for
every damaged-record case. Replacing a record with a fresh empty one is
itself a reason to retain the pre-salvage disk clone.

### Logging is part of recovery

Tape output writes each message immediately in its special format;
industry-compatible reel tape is documented as durable for this use,
whereas immediate cartridge persistence is not guaranteed. File output
can use local FEPFS or another host's FEPFS or LMFS, but not the local
LMFS being salvaged. The default is a boot-unit-zero FEP file. Each log
line is followed by a finish operation so a crash should retain output
through the last completed line. Console-only logging is the fallback,
not the preferred evidence record.

Two documented Lisp helpers recover tape logs:

| Function | Arguments | Purpose |
| --- | --- | --- |
| LMFS:PRINT-SALVAGER-OUTPUT-TAPE | optional tape-spec and output stream | print the Salvager tape, prompting for omitted tape specification |
| LMFS:COPY-SALVAGER-OUTPUT-TAPE-TO-FILE | optional tape-spec and pathname | copy the Salvager tape into a file |

There is no documented automatic analyzer for the resulting file log.

## Limited source findings

The distributed source subset establishes two architectural points but
does not implement the visible programs:

1. The storage-description layer constructs explicit flat byte and bit
   fields over ART-8B storage, including bit arrays and character
   strings. It is an on-disk representation substrate rather than a
   graph of ordinary in-memory Lisp pointers.
2. The user-facing file-system access layer distinguishes a local LMFS
   access path from network paths. If local LMFS support is not loaded,
   it signals that condition instead of trying to connect back to the
   same machine through the network protocol.

The second behavior is a fail-closed local/remote boundary. It does not
establish how FSEdit commands are dispatched, how Salvager updates are
ordered, or whether Active Structure Edit has safeguards.

## Manual disagreements and source gaps

The evidence does not form one seamless specification:

- installed manuals prescribe Select F, but the inspected live 8.5
  activity table has no F binding;
- the workbook gives three mouse gestures for Tree Edit Home Dir,
  while Site Operations states only the generic home-directory result;
- the public and installed manuals describe the visible and operator
  surfaces, but the distributed licensed source subset omits their
  implementation; and
- installed Help states the intended no-file-loss property of
  repatriation, but the same description permits replacing bad records
  with fresh empty ones.

These are explicit TODOs for implementation recovery and runtime
observation, not invitations to select whichever version is more
convenient.

## Runtime and screenshot status

The stock 8.5 VLM provides a runtime check of the activity table. Capturing
FSEdit itself requires a world with the LMFS implementation and matching FEP
partition files. A private NFS workspace supplies file access but lacks this
local filesystem implementation.

On the XL1200 fat-init Genera 8.3 world, Select F opened the maintenance frame from the Listener. Its initial pane was labeled Lisp Interaction Window. Tree Edit Root, Any and home dir were already available. Local LMFS Operations was the entry to the next menu. Select L returned to the Listener. The mounted hierarchy and the separate 8.5 selector result explain why the same documented gesture produced different outcomes. [XL1200 disk and session](preservation-media-cross-check.md#census-of-the-mounted-xl1200-filesystem)

![Eight initial File System Maintenance controls in two rows on the XL1200](../assets/genera-screenshots/xl1200-file-system-maintenance.png)

*Runtime observation on Genera 8.3. The first row offers three tree-entry commands and Lisp Window. The second offers Refresh Display, Help, Exit and Local LMFS Operations.* [Capture and rights record](../assets/genera-screenshots/index.md#xl1200-file-system-maintenance)

### Tree entry and contextual menus on the XL1200

On the 8.3 fat-init world, Tree Edit Root advertised Left for the local root, Middle for the home-directory host's root and Right for a host choice. Selecting Left before login prompted for a user in the interaction pane. After a local login as the synthetic Museum user, the pending operation resumed. The pane label changed to File System Editor and the base row read `XL1200:>*.*.*`. Two directories preceded five files. Opening the first directory changed its short name to a host-qualified wildcard pathname and inserted its two children before the next sibling.

Tree Edit Home Dir advertised the user's home on Left, the local home on Middle and a host prompt on Right. With Museum logged in on XL1200 and its directory absent, Left and Middle both reported a failed listing for `XL1200:>Museum>*.*.*`. Right requested a host name and produced the same failure when given XL1200. Space dismissed the typeout and restored the previous expanded tree. After creating the synthetic home and a four-byte text file there, Left opened the home and displayed that file. The two home hosts coincided in this experiment. Lisp Window restored the frame's interaction transcript and command prompt. Select L switched activities to Dynamic Lisp Listener 1.

The following Right menus are the observed top-to-bottom order on local LMFS. The closed and open directory observations concern the same live directory. The file list matched for a Lisp file and a synthetic text file.

| Selected row | Choices in display order |
| --- | --- |
| Closed directory | Delete, Open, Selective open, Expunge, Create Inferior Directory, Show Properties, Edit Properties, New Property, Create link, Rename, Wildcard Delete, Link Transparencies, Dump |
| Open directory | Same order, with Close and Decache replacing Open and Selective open at positions 2 and 3 |
| File | Delete, Show, Rename, Show Properties, Edit Properties, New Property, Edit File, Dump, Load |
| Link to the text file | Same file list with Edit Link Transparencies inserted immediately after Delete |

![Open directory menu showing Close and Decache near the top and Dump last](../assets/genera-screenshots/xl1200-fsedit-directory-menu.png)

*Runtime observation, Genera 8.3. Opening this directory changed two choices in place. Dump appeared in both states and extends the installed Help inventory.* [Capture and rights record](../assets/genera-screenshots/index.md#xl1200-fsedit-directory-menu)

The synthetic file's Left gesture displayed its contents and waited for a character to clear the typeout. Create link accepted a link name followed by a target pathname. A bare name inherited wildcard type and version and failed at creation, after the target prompt. Supplying an explicit type and version created an arrow row. Its transparency dialog presented Abort and Do It above Read, Write, Create, Delete and Rename, with Read and Write initially selected. Turning off Read, choosing Do It and reopening the dialog showed only Write selected. Show still appeared on the link menu. Selecting it reported that the link was opaque to the operation and requested a character to flush the error. On this profile the menu exposed Show in both states and checked read transparency when the operator invoked it.

In Lisp Window, walking from `tv:selected-window` through `:superior` and collecting `type-of` returned `LMFS:FSMAINT-INTERACTION-PANE`, `LMFS:FSMAINT-FRAME` and `TV:MAIN-SCREEN`. The frame's immediate inferiors in this state were `TV:COMMAND-MENU-PANE` and `LMFS:FSMAINT-INTERACTION-PANE`. Show Flavor Components placed the frame under `TV:BORDERED-CONSTRAINT-FRAME-WITH-SHARED-IO-BUFFER`. The interaction pane included `DW:DYNAMIC-WINDOW-PANE`, `DW:DYNAMIC-WINDOW` and `DW::DYNAMIC-MOUSE-MIXIN`. With the editor tree displayed, a query from the separate Listener found the maintenance frame among the inferiors of `tv:main-screen`. Its immediate children were then `TV:COMMAND-MENU-PANE` and `LMFS:FSMAINT-HIERED-PANE`. The latter's components included `TV:MOUSABLE-TREE-SCROLL-MIXIN`, `TV:BASIC-TREE-SCROLL` and `TV:SCROLL-WINDOW-WITH-DYNAMIC-TYPEOUT`. Thus the TV constraint frame hosts either a Dynamic Windows interaction pane or a TV mouse-driven tree pane with dynamic typeout. None of the three displayed flavor trees showed CLIM inheritance. Calls into other libraries require separate evidence.

### Tree Edit Any, cached listings and legacy gestures

On a third private overlay, Tree Edit Any prompted for a pathname and offered the logged-in user's local home wildcard. Return accepted it. Both the modern command-set and quick-soft-delete confirmation variables initially evaluated to T. After setting the command-set variable to NIL, Left on an empty child directory reported that it could not be opened and waited for a character. Once the separate Listener created a file in the child, Left opened it. Middle on that file collapsed its containing directory, hiding both descendants present by the end of the test. The legacy pointer legend identified the containing object as the target of Close. Shift-Right over the closed directory opened the global System Menu, whose Programs column included File System Operations.

With the child open and one file visible, the Listener created a second file there. Returning with Select F and choosing Refresh Display still showed only the first. Choosing Decache on the open child immediately showed both files in name order. The private captures `xl-fs-d18-cache/refresh-stale.png` and `decache.png` have respective PNG SHA-256 hashes `e96040e0743c24ce9da93c0d19a07613d5465f6c69d52fa52746b8bffd18755c` and `7a2168354d5956802e38521740cbfc808fcd8ab7272960c91c0d7bccc7a42a18`.

### Deleted files, directory links and Help on the XL1200

On local LMFS, Middle on the synthetic `XL1200:>Museum>child>one.text.1` opened a confirmation naming that exact version. Left to confirm kept the row in place with a leading D. Right still offered nine choices in the file order above, with Undelete in the first position. Choosing Undelete cleared the D immediately. Reopening the same row's menu showed Delete first and the same eight remaining choices. The adjacent `two.text.1` stayed visible throughout.

Create link on the Museum base accepted `alias.directory.1` with target `XL1200:>Museum>child.directory.1`, the existing directory containing both files. The link appeared as an arrow row after the expanded child and its contents. Right opened **File operations**, with the same ten choices, in order, as the link to a text file above. Show resolved the target and reported that opening a directory was permitted only for a probe. Typing `x` dismissed the error and restored the expanded tree. A replacement that selects the directory menu from the target's type would incorrectly offer Open here.

| Context and input on the loaded 8.3 world | Visible result |
| --- | --- |
| Idle tree, Help (host F8 in the XL keyboard map) | Displays the level-one FSEdit overview as typeout. Left on the panel's Help button shows the same overview. |
| Overview, plain `x` | Dismisses typeout and reveals the tree. On the separate panel-Help trial, pressing Help again left the overview visible. |
| Idle tree, Control-Help | The tree remained visible. No input-editor command listing appeared. |
| Right menu on the restored file, Help | The same object menu and highlighted choice remained visible. No choice was activated in the capture. |
| Lisp Interaction Window at the command prompt, Control-Help | Lists inherited input-editor commands and reaches a More prompt. The listing identifies Control-digit, Control-minus and Control-U as numeric argument inputs. |
| Select followed by Help | Displays system activity bindings, including F for File System Operations and L for Lisp. |
| Function followed by Help | Displays system window and display bindings, including numeric arguments. Both prefix Help screens advertise End to exit. |

The individual editing and system commands advertised in Help were not all invoked. Full modifier, prefix, repeat and scrolling coverage remains open.

The private session `xl-fs-d18-bindings` started from a copy of the cache session's halted overlay, SHA-256 `a17d4f87cb79df67b328605cc403a017a4bf70be4d06f81dfef5bc844e06ac22`, with the same read-only base, PROM, emulator, core, 8 MW and isolated Xvfb configuration. From FEP Hello and Boot, Select F opened the frame, local login selected Museum, and Tree Edit Any accepted the default home wildcard. The private 1280 × 1024 PNGs identify the observations below. Help captures remain private because they include documentation prose. [Base media and emulator provenance](../assets/genera-screenshots/index.md#xl1200-fsedit-directory-menu)

| Capture | PNG SHA-256 |
| --- | --- |
| Deleted file menu | `29c9f451a56157851276abd7f53339649ffb218fea908fd14ffd568af0ca0409` |
| Same menu after Undelete | `be0b19f89d1aaf500886c53bd32f50ed15a9cc2b46dbf6efbe5021002e8e9272` |
| Directory link menu | `3852aa9c2e627f8d627d9a82011cf825453b64fcf79911bb2530215e59f1c62f` |
| Show on the directory link | `48834069678f39efa9f96fe6f8cbafeaaf4ce5a2cd9b3b4b74c3ec60f23a2a0d` |
| Keyboard Help in the tree | `c025d1e36b87f2799d5cdd0b9b8c0099282ec627ade34459d2499c307524da32` |
| Control-Help in Lisp Interaction | `e862b94702ac6bca5bd65c2ab09ae497142eb01702cde40a58cdd65e52121622` |

After those captures the host job exited with status 137 during a separate Listener query. It recorded no guest halt or emulator exit status. The action log hashes to `3bbd3c424d10733064a4dfc5441f08e2c6ce3631e02c71fce4807b98b5c54fac` and the possibly incomplete final overlay to `b79a5fbe5f076bb88a65bb15e1c2287d874a909b3fe3d2609d795cc809205033`. A retry, `xl-fs-d18-keymap`, started from another copy of the same halted overlay and also exited 137 before capturing a query result. Its action log and possibly incomplete overlay hash to `56061cbd1bc9285756102d8b36efa4ced26cd01884b9696cf6113cf16b47eef7` and `8d4aefbbd5bc84d0e5738ae8b6e54ded4eca015c04bcd9679bd6934006896355`. A final scripted replay, `xl-fs-d18-dispatch`, exited 137 before its first application input or capture. Its overlay still matched the starting hash. The termination cause is unknown. Enumerating the loaded tree-pane methods and tracing their dispatch remains open.

### Native LMFS directory deletion, retention and versions

The Genera 8.3 fat-init XL1200 distinguishes a deleted directory row, a
directory that can be traversed, and a file version retired by generation
retention. This run used a fresh overlay and a new subtree
`XL1200:>d17d18probe>`. A Listener probe of the exact base directory entry
returned NIL before creation. The base contained empty directories `empty`
and `retain`, and `full` contained a single new file, `leaf.text.1`.

**Deleted directories.** In Tree Edit Any on the synthetic base, Middle on
`empty` followed by Left at the confirmation soft-deleted
`empty.directory.1`. The row stayed in place with D. Right showed the
closed-directory menu in its usual order, with Undelete replacing Delete.
Open was still offered. Selecting it displayed a deleted-directory error,
inserted no children and waited for a character to dismiss the message.
The same delete gesture on `full.directory.1` reached confirmation and
then failed because the directory was nonempty. A subsequent
`fs:directory-list` of `*.directory.*` excluded `empty` by default and
included its exact version with `:deleted T` when called with `:deleted`.
`full` was live in both listings and an exact probe still resolved its leaf.
Returning with Select F and pressing Middle on the deleted `empty` row
cleared the D immediately. The ordinary Listener listing then returned
the restored `empty.directory.1`.

The nonempty check also counted a soft-deleted child. The Listener deleted
`full>leaf.text.1`. The ordinary child listing then had no rows, while
the deleted-aware listing showed the leaf with `:deleted T`. Deleting
`full.directory.1` still signalled nonempty. After Abort,
`fs:expunge-directory` on `XL1200:>d17d18probe>full>*.*.*` returned
1 and NIL, the deleted-aware child listing had no rows, and a retry
successfully soft-deleted the directory. Physical record reclamation
was outside the scope of the probe.

Create Directory reused the deleted empty directory's name and left
one live version 1 in both listings. A second fresh overlay repeated
this case under `XL1200:>d17d18recreate>marked>`. After setting an
author marker and default retention count 7, the author and creation
date stayed visible through soft deletion. Creating the directory
again yielded a sole live `marked.directory.1` in the deleted-aware
listing, with author Museum, creation date 16 seconds later and
default count NIL. This establishes new-entry metadata at the same
pathname. The allocation identity of the directory record was not
inspected.

**Generation retention.** In `retain`, set
`:default-generation-retention-count` to 2 via
`fs:change-file-properties` on `retain.directory.1`. Write and close
`g.text.1` and `g.text.2`, each containing its own pathname as a line.
Both carried `:generation-retention-count 2`. Set the directory default
to zero, then open explicit version 4 for output and write a line. The
new entry inherited 2. An ordinary listing still showed 2 and 1, and
`newest` still resolved to 2. A deleted-aware listing also showed
version 4 with `:open-for-writing T` and no deleted flag.

Successful close made 4 the newest, kept 2 live and marked 1 deleted.
Clearing 1's `:deleted` property restored its original payload. With
1, 2 and 4 live, writing and closing 7 kept 7 and 4 live and marked 2
and 1 deleted. Opening 10, writing a line and closing with `:abort T`
left the same live and deleted sets, including no entry for 10 in the
deleted-aware listing. As a zero-default control, a new name
`z.text` kept both explicitly written versions 1 and 4 live, with
retention reported as NIL on both.

The installed Help witness `file8.sab.~34~` describes automatic
soft deletion on successful close and inheritance of the highest
existing version's count. It also describes deleting versions at
or below the new version number minus the count. That arithmetic
would delete 2 on close of 4 and 4 on close of 7. The native run
preserved each. The sparse-version results are consistent with
counting existing entries in descending version order. Protection,
preexisting-deleted entries and out-of-order closes still need
independent probes before generalizing that model.

**Directory versions.** Parsing `full.directory.2` preserved numeric
version 2 in the pathname object. An exact probe of that entry returned
NIL. Exact version 1 and `newest` both resolved to
`full.directory.1`, and the wildcard directory entry listing showed
only 1. The `:pathname-as-directory` conversions of both numbered
forms compared equal and yielded `XL1200:>d17d18probe>full>`.
Converting the resulting child pathname's parent back to a file
pathname with `:directory-pathname-as-file` produced
`full.directory.1`.

Renaming a separate new directory `vers.directory.1` to
`vers.directory.2` reported a destination collision naming version 1.
Abort left version 1 present. After adding a marker file, renaming to
the unused stem `moved.directory.2` succeeded. The Listener returned
the requested destination, the old truename and
`moved.directory.1` as the new truename, in that order. A listing
confirmed version 1, an exact probe of version 2 returned NIL, and
the marker resolved under `moved>`. Syntax, entry lookup, and rename
therefore have distinct
observable version handling on this profile. The installed pathname
Help `file2.sab.~27~` describes native directory entries as
`directory.1`. The distributed pathname source shows the conversion
in `:pathname-as-directory` and the constant version in
`:directory-pathname-as-file`. These results are specific to G83-XL.
[D17's separate LMFILE versioned-tree profile](../file-systems-dired-facing-operations-and-file-service-reimplementation-specification.md#hierarchical-lfs-and-lmfile)

**Runtime record.** Session `xl-lmfs-d17-d18-20261206`, generation 1,
booted the read-only 3,072,000,000-byte `boot0.vhd` and
`Genera-8-3-fat-init.ilod.1` with 8 MW and an initially absent
`scratch.ovl`. The base disk hash was
`75b2f2daf0a483092b18cfe73c275899c13338006ebea989cd3b0beb81117758`
before and after the run. The [pinned XL1200 emulator, core, PROM and world
identities](preservation-media-cross-check.md#booting-the-default-world-and-exercising-its-listener)
match the prior XL1200 runs. The standalone emulator used SDL X11 and
Bubblewrap 0.12.0 with private namespaces, a read-only disk mount, and a
private writable session. Xvfb 21.1.24 ran without TCP and its live
extension list showed XTEST and omitted MIT-SHM. The console captured
xdotool 4.20260303.1 input. ImageMagick 7.1.2-35 captured the private
1280 × 1024 Xvfb root containing the XL1200 workbench and console.

Starting with FEP Hello and Boot, the ordered sequence was local login
as Museum on XL1200, fixture creation in the Listener, Select F and
Tree Edit Any, Empty delete and Open, Full delete with live leaf,
Select L for the native listing and retention cases, the directory
conversion and rename cases, Select F for Empty undelete, then Select L
for the deleted-child, scoped expunge and recreate cases. The action
ledger hashes to
`c82c6614742f9e1a2b42d2bd1069b7908212371e2d910fec3cf1fed318675704`.
The host job ended with status 143 after the captures, before guest
halt. No emulator exit status was recorded by the private driver. The
possibly incomplete overlay was 1,792,912 bytes and hashes to
`740fdbe657a772cc552c6cd85b799dba54d68a23e87ef7215e3f86e03b62f46f`.
The observations describe the running system before host termination.
They do not establish persistence across restart.

| Private capture | PNG SHA-256 | Decoded 8-bit sRGB SHA-256 |
| --- | --- | --- |
| `empty-deleted.png` | `b07becd39713f29b462c7a364e47aed099525beee38d3123ce9c1c1a2d342124` | `ab8c3948d8a8162a44f97a7183c46fc114a55d13dddff9e86924c956e52b29c4` |
| `empty-menu.png` | `a98c8d8ef26fb6fec94ce7d93efc1cf683a2cc78f6f62a79336bd365dc7b31e7` | `b253375a472d72de7aaf77af84871f8b73da22cd479a1622c6a541a05d5e5517` |
| `deleted-open.png` | `a552153f40a199952c56a34eb87fc444ed18dae06ff94733de895a834a182643` | `9b9adf8d843150a2c948ca7980d0f3cc2a137f1c5ce13084f2fc5b2a32e5efd6` |
| `full-delete-result.png` | `e49b8aa7924ebf6ad633913e38e56a250bce6140181df7a9f8f46f5d01e7441e` | `6dbcaf6fcb4c38a43e1584b2799885a8883b4a6dc90840af99598c2ede9619f0` |
| `deleted-listing.png` | `dad62d983992443090ce5d7980820833d015500909bac26dd0ed05ad6d2dfa6b` | `e595dc9421b90ab4c87c709f508fb7d11bd7783c981f8226c8da63767a0f4a5d` |
| `empty-undelete.png` | `189510f9f72d4fc435878ac033f49baf7e1b7c4e6390b985614397211d897036` | `a1730c1470745a25ee242fdddbf52b35b47d232e69a222985201cfc79b480c50` |
| `deleted-child-delete.png` | `c3664d3d8fffaeef3e10da755485b43da5b521520df130016ddf88f32d42c2e5` | `764ef9a50cc27ab567af5a7bd943c70f2ee8abfb34c10cca1235a1a78a83ef06` |
| `expunge-child.png` | `7e40b6b4e61017dfcde46eb23124073d184d380e5298955719e42d51e006f54b` | `2aefd28070349dc4408fd34905e8560850424607989cb7aa29ac50f52300b93d` |
| `retention-open.png` | `beeb188af4e2127f0e55b1fd92074f224b51c6f3aa50005acf050654fe0ad78e` | `eb6992a6e298867a25b2420911f4956c327377c734e4812699fb86b8708c0ef1` |
| `retention-closed.png` | `e2a683373faabccd772fbbe26426f51e1e4d2127ba6d9cccb3ecaa08645e6714` | `42cbf60db821dbe7840b11fd3567b978369a4141ab3c0de878fadf5d8ddaf820` |
| `retention-gap-abort.png` | `caf0877144f5ea52b6bdd5070086a70ff97fd9e7c8c9bdcc9e84803b348d12cc` | `7e8bad2599187204455921115bf8003822be264f933cfed98176c0907dff99ae` |
| `directory-rename.png` | `1ff67a6d2a658cde33fcc0a0bc9c7f91c596f62e6cba1f4a6950a20a7b0ead0a` | `1c999ee3709a8417f9f76d038af09d7024df9c79cc7a943f01ff6dc04d3fdcd9` |
| `directory-moved.png` | `b3611a1a14a99f8e8bd5dcb114bdba12175a354742916b5a061e698ae73f795f` | `a497147d570c570411a85a417eef0a6db30b9d30519e271bebddaa54bcc0afb7` |
| `recreate-directory.png` | `3d61dd561f1037991e30a484df7f1b2fb48a5f6a2b6c6edb72d8e6294c5b10c6` | `6f94cd275517b809cb51b3522b645aa9495f29a3fdf7ca2c5ac8084a3ba67d64` |

Session `xl-lmfs-d17-d18-recreate-20261206`, generation 1, used the same
base, world, PROM, core and Xvfb configuration with a second fresh overlay.
Halt Machine and Yes reached the FEP Command prompt before host SIGTERM.
The emulator exited 0. The action ledger SHA-256 is
`76a6829b60e031aa5422e2c1f499aadaf66865b813d8b89f3903ef1e32942481`.
The 186,776-byte overlay SHA-256 is
`bd8c96e7be5fbe048000adc10b09cbcb9d251e90b65e2e0a7226ba50b6eb9d73`.
The base disk and host artifact digests matched again after shutdown.

| Private capture | PNG SHA-256 | Decoded 8-bit sRGB SHA-256 |
| --- | --- | --- |
| `recreate-metadata.png` | `d44832cd7f458bfdfbc0659338c253c1f20868a81086f235b456a2a16812dd8d` | `d0dec4378e920b4705a89ef51dbc8732b259bf975dfb31bb37b7b54fb8a30562` |
| `halt-fep.png` | `0d6ba09c5630980f3c547482436fb68203b754260b1ae6acc66874d6e62b0b19` | `4957cfccecc3021b7d9f6538ae5bf47a26e5519442794d8739555c3e68cfa588` |

Screenshot TODO: any published image of these states needs a
capture-specific review and a minimal crop. The complete private
captures include the emulator chrome and, in the Listener, unrelated
transcript lines and transient debugger values. The existing reviewed
[directory-menu crop](../assets/genera-screenshots/index.md#xl1200-fsedit-directory-menu)
documents the earlier live-directory case.

### Nested maintenance panels on the XL1200

Starting on a second fresh overlay, Left on Local LMFS Operations, LMFS Maintenance Operations and LMFS Internal Tools successively appended panels below the earlier controls and reduced the available interaction area. All four levels were visible together. Entry required no login on this boot. Levels 3 and 4 each printed a warning in the interaction pane after opening. The warning described the risk and left a command prompt. The operator could leave immediately. Each numbered Exit removed its panel on the reverse traversal. Level 1 Exit then returned to the launching Dynamic Lisp Listener 1.

| Added panel | Rows in screen order, left to right |
| --- | --- |
| 1 | Tree Edit Root, Tree Edit Any, Tree Edit home dir, Lisp Window |
| | Refresh Display, Help, Exit, Local LMFS Operations |
| 2 | Incremental Dump, Complete Dump, Consolidated Dump, Read Backup Tape |
| | Find Backup Copies, Display Tape Map, List Backup Tape, Compare Backup Tape |
| | List FEP FS Root, Free Records, Flush Free Buffer, Close All Files |
| | Expunge local LMFS, Server Shutdown, Server Errors, Exit Level 2 |
| | LMFS Maintenance Operations |
| 3 | Salvage, Initialize, Check Records, Grow Partition |
| | Remove Partition, Exit Level 3, LMFS Internal Tools |
| 4 | Active Structure Edit, Exit Level 4 |

At Level 3, Initialize advertised Right for an options menu. Right displayed a partition FEP pathname field initially containing `FEP7:>xyzzy.file.newest`, followed by New File System and Auxiliary Partition, then Do It and Abort. Abort returned to Level 3. The probe ended the dialog there.

At Level 2, Free Records advertised totals, a directory-by-directory report and a partition report on Left, Middle and Right respectively. A pre-login Left followed by Right during the login interaction led to a debugger reporting an LMFS lock already held by the current process during init-file opening. The causal role of the second click is unknown. Abort returned to the frame's Lisp Listener. Right then reported one open partition, `FEP7:>lmfs.file.2`, for the DEFAULT hierarchy. Left reported 128,883 free records and 63,607 used out of 192,490. These are observations of the mounted fixture.

All three sessions used the same read-only disk, PROM, emulator and core. The [capture catalog](../assets/genera-screenshots/index.md#xl1200-fsedit-directory-menu) identifies the tree session and its overlay. For the second session, `xl-fs-d18-levels`, SHA-256 was `88eb140254a310486e9e68fc19101d299036748271f223291d4ca439b7604a08` for the full four-level capture, `d3242e18815de9fe100cc9722a360ae507a49eb233025b1eae1c61c5df5ce9e8` for its action log and `8632d676dd0fcce9591c3703e13ac88a15bdbaf86d3b22a632e5ad00d2ccc496` for its final overlay. For the cache session the action log and final overlay hashes were `6ff7dd4c23dfe5a73d9c310587ab881260d97049fc8681ea7237aaee8e3a753d` and `a17d4f87cb79df67b328605cc403a017a4bf70be4d06f81dfef5bc844e06ac22`. All three guests accepted Halt Machine, displayed the FEP prompt and ended with host SIGTERM and emulator exit 0. The full captures remain private.

Destructive runtime tests of Initialize, Remove Partition, salvage
repair, or Active Structure Edit require a separately hash-identified
throwaway LMFS image and an explicit experiment plan. They are not
prerequisites for safely capturing the menus.

## Preservation implications

- Preserve the FEP partition files and FSPT together; neither alone
  completely identifies a multipartition LMFS.
- Hash an immutable pre-salvage copy. A successful boot or directory
  listing after salvage does not prove that every original record
  survived.
- Write Salvager output outside the local LMFS under repair.
- Use Free Records' partition report before any grow/remove decision.
- Treat Close All Files and Server Shutdown as machine-wide operations,
  not only file-system-local cleanup.
- Distinguish soft deletion, expunging, orphan repatriation, free-map
  rebuilding, record checking, and partition evacuation in research
  logs.
- Never infer an implementation guarantee from Active Structure Edit's
  presence; the available source does not expose its mutation model.

## Sources

- Symbolics, [Site Operations](https://bitsavers.org/pdf/symbolics/software/genera_8/Site_Operations.pdf), Genera 8.
- Symbolics, [Genera User's Guide](https://bitsavers.org/pdf/symbolics/software/genera_8/Genera_User_s_Guide.pdf), Genera 8.
- Symbolics, [Genera Workbook](https://bitsavers.org/pdf/symbolics/software/genera_8/Genera_Workbook.pdf), FSEdit exercise.
- Symbolics, [Genera 8.0 Release Notes](https://bitsavers.org/pdf/symbolics/software/genera_8/Genera_8.0_Release_Notes.pdf), FSEdit mouse-command transition.
- Symbolics, [Genera 8.1 Release Notes](https://bitsavers.org/pdf/symbolics/software/genera_8/Genera_8.1_Release_Notes.pdf), safer orphan-repatriation default.
- The licensed installed-Help and source artifacts identified above,
  inspected locally without reproducing their payloads.

XL1200 runtime fixtures last verified 2026-12-06.
