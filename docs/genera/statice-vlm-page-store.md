---
type: Preservation Note
title: A disposable Statice 466 page store on Open Genera VLM
description: Native disk channel and file metadata controls, private adapter, and synthetic bank fixture for Statice 466 Browser tests.
tags: [genera, statice, dbfs, vlm, preservation]
timestamp: 2026-12-07T14:02:13-05:00
---

# A disposable Statice 466 page store on Open Genera VLM

Statice Server 466.2 can initialize local DBFS on the stock Open Genera 8.5
VLM when a private, temporary guest adapter forwards two backing-file metadata
calls to NFS. The native VLM disk channel owns page I/O. The adapter was
removed before the database was created. This procedure verifies a local
page store. A TCP DBFS-PAGE service for a second guest is a separate test.

## Native controls

Use the stock world and private application-media mode of the
[Genera harness](genera-computer-use-harness.md). Load Statice Runtime 466.1,
Statice and Statice Browser 466, then Statice Server 466.2. Use only
synthetic backing files in the private session's writable runtime.

In generation 1, `SI::ATTACH-DISK-CHANNEL` accepted
`HOST:/session/runtime/statice-probe.file` with a minimum length of 1,048,576
bytes. It returned unit 0, the file had the exact size, and detach returned
true. Trying the stock Statice partition helper with a native HOST pathname
failed on `:CREATE-DIRECTORY`. Allocating the two backing files by attachment
and registering the local DBFS namespace object succeeded. UFS initialization
then failed on `:CHANGE-PROPERTIES`. The embedded HOST file access path
reported a missing flavor for machine type VLM in both cases.

A hard link into the private NFS export made the same probe inode reachable as
`DIS-EMB-HOST:/work/statice-probe.file`. Ordinary `PROBE-FILE` succeeded
through NFS. The guest's `NETI:NS-EQ` comparison with the native HOST
pathname's host returned NIL. Supplying that NFS pathname to the disk channel
failed its host-pathname check. The test exercised identical bytes with both
access routes.

## Recreate the private fixture

1. Attach and detach `HOST:/session/runtime/statice-directory.ufd5` at
   32,768 bytes and `HOST:/session/runtime/statice-data.file` at 16,777,216
   bytes. Hard-link each file into the same session's private NFS `work`
   directory. Verify the paired inode and size. The VLM process and NFS peer
   see different names for the same files.
2. Use `NETI:PARSE-AND-INTERN-NAME` to intern a fresh file-system object named
   `STATICE-INPUT` in the current namespace. In
   `NETI:UPDATE-OBJECT-PERMANENTLY`, pass true for the final
   `dont-update-files` argument so the object remains guest-local. Set
   `:host` to the current local host, `:type` to `:dbfs`, and
   `:root-directory` to the printed native directory pathname. Set
   `:user-property` entries `:partition0` to the native data pathname
   and `:log-descriptor-file-id` to three decimal words from `UID:UNIQUE-ID`
   joined with hyphens. These are the fields used by the shipped setup patch.
3. Save the original function binding of `FS:CHANGE-FILE-PROPERTIES` and
   install a temporary wrapper. For exactly the two native fixture paths,
   call the original function with the corresponding
   `DIS-EMB-HOST:/work/` pathname, original error policy and original
   property arguments. Forward all other calls unchanged. Use
   `UNWIND-PROTECT` to restore the original function binding on every exit.
   The observed matching calls both requested `(:DONT-DELETE T)`. The
   probe establishes the success path through these calls, without
   establishing that NFS preserves that property as independent metadata.
4. Within the wrapper scope, resolve the namespace object and pass its UFS
   object from `DBFS::GET-UFS-FROM-OBJECT` to `UFS:INITIALIZE` with
   `:n-directory-entries 100`. Call `DBFS:CREATE-LOCAL-DBFS` with the
   file-system name and `:new-log-n-blocks 128`, then
   `DBFS-DIR:INITIALIZE-DIRECTORY-DATABASE` with the name and true.
   Confirm all three calls complete, then restore the original metadata
   function. This closely follows the shipped initialization sequence while
   supplying preallocated files. It does not emulate the whole setup command.
5. To prepare sample data, take the bank example in the licensed release and
   change only its hardcoded pathname to `STATICE-INPUT:>bank` in a private
   fixture copy **before** loading it. Loading the original first encounters
   an undefined LEEK host after some definitions have already loaded. From
   `STATICE-USER`, run `MAKE-BANK-DATABASE` and create Alpha, Beta and Gamma
   with balances 10, 20 and 30. Use a separate `BANK-TOTAL` read as the
   round-trip oracle.

The [Browser input companion](statice-browser-input.md) records dispatch and
captures. Keep the files, wrapper, example, namespace state and raw pictures
in the ignored harness session. A fresh boot should re-register the local
namespace object without running initialization over a filled store if a
future test needs to verify reopening.

## Transaction and Browser observations

In a fresh populated session the Listener created the database and inserted
the three accounts. A separate `BANK-TOTAL` transaction returned 60. With the
adapter already removed, the original Browser opened the same DBFS pathname
and returned three candidates from Query ACCOUNT. It also wrote Alpha's
balance from 10 to 15 through Begin Edits, Modify this structure slot, then End
Edits. A new Listener transaction read 65.

For the conflict test, the Browser proposed 17 while the separate Listener
transaction changed Alpha from 15 to 18. End Edits with Changed/Abort
reported differences, cleared the edit mode and left the displayed value
at 17. The independent read returned 68. The displayed value after Abort
can therefore be stale. The writer used `FOR-EACH` plus the typed
attribute setter. In a second trial the Browser queued 21 from 18 while
the separate transaction changed Alpha to 20. Changed/Ignore committed
21. The independent total changed from 70 after the second writer to 71
after End Edits. The example's shipped `DEPOSIT-TO-ACCOUNT`
helper, tried first, raised a condition whose arguments identified a
string where the accessor expected a schema-bearing object.

## Artifact identities

| Artifact | SHA-256 |
| --- | --- |
| Native probe backing file, 1,048,576 bytes | `30e14955ebf1352266dc2ff8067e68104607e750abb9d3b36582b8af909fcb58` |
| Directory fixture before successful initialization, 32,768 bytes | `c35020473aed1b4642cd726cad727b63fff2824ad68cedd7ffb73c7cbd890479` |
| Data fixture before successful initialization, 16,777,216 bytes | `080acf35a507ac9849cfcba47dc2ad83e01b75663a516279c8b9d243b719643e` |
| Private registration probe | `5fbd7765628ac4449082d4bdf3378bca303c117c5fd3c619f8d61cf2a1412bbf` |
| Private metadata adapter | `8c1f9a3918938b862171af3108fa104d947714e6ad537b190dc1a3eec097cddd` |
| Licensed bank example, `bank-example.lisp.~5~` | `b4d1a96a7b800a3eaaa7cd171208baf74effb3b2a0a2b5097131952fa6d8f103` |
| Private example with fixture pathname | `3608f7338ffb2ad96e3ffeb012a6b2633d1da358e9bce7403b4eb6efab8c0fca` |

Both sessions used the pinned archive and matching base and private stock
`Genera-8-5.vlod` at execution, SHA-256
`a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672`,
debugger
`2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a`,
and VLM
`9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7`.
Execution-time SHA-256 identities are
`5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086`
for configuration,
`acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1`
for the X preload,
`f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7`
for the ifconfig preload, and
`cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb`
for the RFC 868 responder. The Guix commit was
`230aa373f315f247852ee07dff34146e9b480aec`, with Python 3.11.14, GCC
15.2.0, Xvfb 21.1.21, Bubblewrap 0.11.0, ImageMagick 6.9.13-5 and
xdotool 3.20211022.1. The VLM used isolated Bubblewrap filesystem,
process, user and network namespaces with no external route, an exact
X socket with MIT-SHM disabled, and a writable private runtime. The
optional private NFS peer exported the read-only release and scratch
`/work`. The complete tool and mediated process identities are in the
generation record.

In the populated generation the harness observed the shutdown prompt, sent
confirmation and observed cleanup progress. The outer job exited 137 before
the supervisor finalized the run record. The log ended after X disconnected,
and the subsequent process inventory contained no matching VLM. Confirmation
acceptance and the harness's final forced and orderly-stop flags remain
unverified. A host read afterward found the private VLOD still matched the
original digest. The session establishes committed values in independent
transactions in one running image. Reopen and crash recovery remain separate
oracles. The complete surviving ordered action file had SHA-256
`d467380ddb95fab9d2e4ff60d5e8f5d47283098bf537ccd1534e6ae759fda68c`.
The earlier stock generation's shutdown record is also incomplete.

The retained populated backing files had SHA-256
`87e6dfa430df47baef59a378ca6b7e4f887130c921e390ac6723bcde783ffc66`
for the directory fixture and
`2af3184dedc7011a610ae22329d1a8c2b407f8cc3da2342c32f37effd331b7b8`
for the data fixture. These are post-job identities, with no recovery or
restart result inferred from the hashes.

The shipped setup sequence and export logic are in
`statice/patch/statice-server-466/statice-server-466-1.lisp.~1~` and
the corresponding 466.2 patch member
`statice-server-466-2.lisp.~1~`. The channel host check is in
`storage/vlm-disk-utilities.lisp.~1~` lines 133–191 and 249–271.
The HOST metadata access flavor lookup is in
`embedding/macivory/file-system/emb-host.lisp.~15~` lines 143–169.
