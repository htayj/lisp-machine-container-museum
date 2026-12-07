---
type: Artifact Analysis
title: Statice transaction probes on the XL1200
description: Transaction, query, crash recovery, and complete tape backup and restore experiments on a preserved Genera 8.3 XL1200 disk.
tags: [genera, statice, xl1200, preservation]
timestamp: 2026-12-07T14:02:13-05:00
---

# Statice transaction probes on the XL1200

A caught inner abort restored the bank balance, while the separate cache
fixture still exposed the rolled-back value through a retained handle until
a new transaction refreshed it. After a deliberate emulator kill, the
committed bank account survived and the unfinished account was absent.

These probes use the working `XLDB:>finance>bank` database in the preserved
Genera 8.3 XL1200 environment. The Listener herald identifies Statice 460.1,
Statice Runtime 460.4, Statice Browser 460.0, and DBFS Utilities 439.0. The
experiments exercise the Lisp transaction and query APIs through the Dynamic Lisp
Listener. The Browser is a separate Dynamic Windows application. The 466 source
and Open Genera 8.5 runs supply other evidence profiles. [Browser substrate and controls](statice-persistent-object-system-reimplementation-specification.md#browser-state-input-bindings-and-dispatch) · [Statice dossier](../statice-persistent-object-and-database-environment.md)

## Profile and reproduction

The read-only base was `boot0.vhd`, 3,072,000,000 bytes, SHA-256
`75b2f2daf0a483092b18cfe73c275899c13338006ebea989cd3b0beb81117758`. The default
boot selected `FEP7:>Genera-8-3-fat-init.ilod.1`, 206,661,120 bytes, SHA-256
`b386b9ab8247ee1eaf2737fef4a562845bc4e9d82be50a1628cdbf6ee0c2b452`. The
emulator used 8 MW physical memory, the local core and PROM, and
`--autostart --no-debug-sock --disk-overlay --overlay-file`. The first
process in each branch started with an absent writable overlay. The XL1200
driver ran under `agent-job` in Bubblewrap 0.12.0 with separate namespaces,
a read-only media mount, and a private writable session. Xvfb (X.Org 21.1.24) used a
1280 × 1024 × 24 root screen, disabled TCP listening and MIT-SHM, and
`xdpyinfo` confirmed MIT-SHM was absent. This is the SDL XL1200 emulator, with
its own Xvfb evidence record. [Boot and media context](preservation-media-cross-check.md#booting-the-default-world-and-exercising-its-listener)

| Local artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| `ivory-xl1200` | 11,606,320 | `076cfa15b765fd28d8d15e2366897f297f379b105a65804a569510feba9de82f` |
| `libivory_core.so` | 2,120,672 | `c90e80fac1f9dd271daade2a8040d8e81a31f04d48722e5a435baf7347a24a3a` |
| `custom-rom.dump` | 9,860 | `36321788fe8f6c6fbb72807c92ebd4c0c11cd1630725008a9fa690c0556ce197` |

Local verification took place on 2026-12-07. [Emulator source at revision `e3c4a620`](https://github.com/unya/xl1200-emu/tree/e3c4a6209e1345d53ab776460cf6e58cf95ce8f4) · [MiSTer fixture inventory](https://github.com/MiSTer-devel/Symbolics-XL1200_MiSTer/blob/582b2993999f21af16b0eb14fa3104032c4f10ac/docs/applications.md)

Click inside the emulator console and enter `Hello` and `Boot` at the FEP,
each followed by Return. Wait for the Dynamic Lisp Listener prompt. Log in as
`LISP-MACHINE`, switch to package `STATICE-USER`, and enter
`(load "xl1200:>lispm>bank.lisp")`. `(bank-accounts)` opens and queries
the supplied database. The first successful query on untouched bank data
returned `(("Carol" 30) ("Bob" 75) ("Alice" 70))`.

## Nested commit and abort in the supplied bank

Bind the fixture with `with-database` using `*bank-pathname*` and wrap
each probe in `with-transaction`. Retrieve Alice by enumerating
`(for-each ((a account)) ...)` and comparing `(account-name a)` with
`"Alice"`. An exploratory pass in the same session left Alice at 81 by the
start of the recorded comparison. Each comparison explicitly sets the
outer and inner balances. The grouped values below are Listener results.

| Probe | Runtime observation |
| --- | --- |
| Outer writes 81. Inner writes 82 and throws to a catch inside the outer transaction. | The outer read before the inner write was 81. The inner read passed to the catch was 82. Both the retained handle and a new lookup gave 81 after the catch. A later transaction also gave 81. |
| Outer writes 83. Inner writes 84 and returns normally. Outer also returns normally. | The inner write returned 84, the outer read gave 84, and a later transaction gave 84. |
| Outer writes 85. Inner writes 86 and returns normally. Outer then throws to a catch outside both transactions. | The outer read passed to the catch was 86. A later transaction gave the previously committed 84. |
| Outer writes 87 to Alice's balance, then attempts to assign the string `"bad"` to that integer field. Catch the error outside the transaction with `scl:condition-case`. | The condition type was `STATICE-MODEL:WRONG-TYPE-VALUE` and a later transaction gave 84. |
| Outer writes 88 to Alice's balance, then tries to create a second account named `"Alice"` with balance 9. Catch the error outside the transaction. | The condition type was `FUNCTION-UNIQUENESS-VIOLATION` and a later transaction gave 84. |

## Dynamic query filter, ordering and count

In the bank transaction, pass a callback taking an account handle to
`(apply #'for-each* callback 'account options)`. The callback collects
`account-name` in visitation order. With Alice at 84, Bob at 75, and
Carol at 30, `:where '(balance > 50)` with
`:order-by '(balance ascending)` visited Bob and Alice.
`count-entities*` on `'account` with the same filter returned 2.
Without the filter, balance ascending visited Carol, Bob, Alice and balance
descending visited Alice, Bob, Carol.

The first bank job ended with host job status 137 during dispatch of the
first two-key query, with no verified guest halt. A fresh process opened a
byte-verified copy of the overlay, SHA-256
`bfdbc303da7ecd76a714deac5e170d63ae88de8f3a25826b90bf5e8422b413ab`.
The reopened bank still contained Alice at 84 and the two other original
accounts. No write form was issued on the reopened bank. Repeat the filter
and single-key sorts, then use the same three rows where name order and
balance order are opposite:

| `:order-by` | Callback order |
| --- | --- |
| `'(balance ascending name ascending)` | Alice, Bob, Carol |
| `'(balance descending name descending)` | Carol, Bob, Alice |

With these rows the later `name` key determined the order in both queries.
The fixture distinguishes precedence because the keys disagree on every pair
of rows. With balance ascending, each of `:count 0`, `:count -1` and
`:count 1` delivered exactly one callback, for Carol. With no explicit sort,
the three limits also delivered one callback apiece. Tie behavior and the
selected physical query plans remain unobserved. [466 source comparison](statice-persistent-object-system-reimplementation-specification.md#dynamic-query-grammar-and-iteration)

## Cached and uncached reads after a nested unwind

The second fresh overlay used a new database,
`XLDB:>finance>museum-cache-1207`, on the same DBFS volume. Define its
schema and entity type in `STATICE-USER`, then call `make-database` on
that pathname with schema `museum-cache`.

```lisp
(define-schema museum-cache (museum-entry))
(define-entity-type museum-entry ()
  ((probe-name string :inverse museum-entry-named :unique t)
   (reading integer :cached t)
   (plain integer)))
```

In a transaction create one entry named `"Meter"` with both integers set to
10. In a separate transaction obtain its handle with `for-each` and retain
it in a Lisp variable. Both generated accessors and
`(attribute-value handle 'reading :force-refresh t)` gave 10 in a baseline
transaction. Then use that same handle for every read and write below.

| Step | Runtime observation |
| --- | --- |
| Outer writes 11 to both fields. Inner writes 12 to both, reads the two generated accessors, and transfers those results to an outer `catch`. | The inner reads were `(12 12)`. |
| Outer reads both generated accessors after catching the inner `throw`, then reads `reading` with `:force-refresh t`. | The accessors gave `(12 11)`. The dynamic forced read gave 12. |
| Outer exits normally. Read the cached accessor immediately outside any explicit transaction. | It gave 12 on the retained handle. |
| Open a new transaction. Repeat both accessors and the forced dynamic read on the same handle, in that order. | The three results were `(11 11 11)`. |

The uncached field and the later transaction expose the rollback of the
inner writes. The retained handle's cached field still exposed the abandoned
value in the original transaction and immediately after it. In this sequence
`:force-refresh t` was evaluated after the same-transaction accessor had
already returned the abandoned value. [466 source discussion of the cache fast path](statice-persistent-object-system-reimplementation-specification.md#data-model-and-operation-order)

## Abrupt emulator stop with an open bank transaction

On the cache overlay, commit 21 to both fields of `"Meter"` and verify both
values in a separate transaction. Load the supplied bank example on the same
overlay. Run `(make-new-account "Survivor" 21)` and verify the four-account
listing with `(bank-accounts)`. Within one new `with-database` and
`with-transaction` body, call `(make-account :name "Unfinished" :balance 22)`,
read its generated name and balance accessors, print them, and flush the
Listener output. Keep that transaction open with `(loop (sleep 1))`.

The last live capture shows both the committed listing and the marker
`LIVE "Unfinished" 22`. With the transaction still blocked in the loop, the
driver sent SIGKILL to the emulator. The recorded process status was 137.
The guest was still running at this cut. Once the
process had exited, a byte-verified copy of the resulting overlay, SHA-256
`16513287c85cb5d4baca05c6bc2c7da5c4703bb7b9b67668d6f4d221b93c179c`,
was booted by a new emulator process.

After reboot, load the bank fixture again and query it without running
either account creation form. The result was
`(("Survivor" 21) ("Carol" 30) ("Bob" 75) ("Alice" 70))`. Re-declaring the
cache schema and entity type, without creating a database or seeding a row,
also recovered the two values of 21 from the independent `"Meter"` record.
This establishes the logical result of one emulator-process interruption.
Open questions include which pages had reached the overlay at the cut,
what DBFS recovered from its log, and behavior after host power loss.

The post-interruption guest subsequently accepted `Halt Machine` and `Yes`,
and the capture showed the FEP prompt. The driver then sent SIGTERM and
recorded host exit 0. A separate Browser launch attempt with
`Select Activity Statice` stayed at the Listener
until Abort, so populated Browser query, editing and conflict behavior remain
open on this profile.

## Interrupting the local log commit

On XL1200 Statice 460.1 / Runtime 460.4, the example account `Survivor` initially held 21. Two copies of the same starting XLDB overlay isolate a single call boundary. The bank's typed accessor returned the proposed value inside each transaction. Neither caller received a successful return from the transaction.

| Interruption in the account writer | Last two guest markers | Balance after cold boot |
| --- | --- | ---: |
| Immediately before invoking the original `DBFS::LOG-COMMIT` | staged 201, before log commit | 21 |
| Immediately after the original returned, before passing its values to the caller | staged 202, after log commit | 202 |

Carol, Bob and Alice retained 30, 75 and 70 in both reopens. This discriminates two implementations that could both pass the ordinary committed-versus-unfinished process-loss test. A client can lose its local completion result after the database change has become recoverable. The particular disk write, checkpoint order and network-acknowledgement boundary require separate tests.

**Reproduction.** Use the disk, PROM, core and emulator in [Profile and reproduction](#profile-and-reproduction) with a fresh copy of the previous recovery overlay (`775384b2b9375cbbbe296c46430887cf90caf1ce711155274f8e0b2213048e58`) for each branch. Cold-boot, load the bank definitions, and read the four balances. Retain the function cell of `DBFS::LOG-COMMIT`. Install a forwarding function accepting all arguments. When disarmed it invokes the original and returns its multiple values. Bind the cut selector to NIL around the writer. In the transaction, change Survivor's balance, read it through the account accessor, print and flush the staged value, then arm the selector for this process. At the selected side of the original call, print and flush the marker and enter a process wait with an always-false predicate. On the after path use `multiple-value-prog1` so the caller remains suspended inside the wrapper. Kill only this disposable emulator after observing both markers. Copy the interrupted overlay, start a new emulator from that copy, reload the bank definitions and query all accounts with the original system. No hook is installed on reopen.

**Evidence.** Sessions share the prefix `xl-statice-log-boundary-20261207-`. The `before` and `after` processes each exited 137 on the intentional kill. In both `-reopen` sessions the guest accepted Halt Machine, displayed the Continue instruction and the emulator exited 0. An earlier exploratory interception armed the selector before the setter and is excluded. The table gives SHA-256 digests of private evidence. The settled readback frames include the query results.

| Evidence | Before | After |
| --- | --- | --- |
| Interrupt input and actions | `7a460ea125e752ae122583f591f4e1071d0cfeb52530807e041c1dbcab39adc7` | `3933154fcfcafb08c5ddcafab915ca73e4cd844254bd883ef0c1e0053e4a9a91` |
| Staged value and marker PNG | `531b97bb0d0355166957d1dcab626fa7785bf287af1ea4377434a629b260904e` | `eeab8ded7b6852ef14c648f22d7e930ad8a97f068d19f7775ce0e9806a276edb` |
| Interrupted overlay at cold reopen | `9391862fb7d4f2d420cb0bb3682d37039ae51efc780ccfdb095bb183b5a9326e` | `c913e4012920dc2a7c68ec980c2b41e72c77440a9eec8af10bbcbc3f1e0cc197` |
| Cold readback actions | `ebad5b639ad7f1de9b9eb1435c6eef08da4ccd0c8b98b007cb9f15b17fccc94b` | `240674239b3a3ac0236a37348d4828f14e401deabae20fe8cbad0d24e50de683` |
| Settled readback PNG | `74b4560606025a656604f75b0a070ec13d5acdafdbb70de0e63e4afb5f03cd30` | `2848040f3c7008f3dc9cf2dc397fdb798567918be70140ba84ce6d67e83aefc1` |
| Guest halt PNG | `25a235baddde4d2d994e66c563ea84c0862c24c9af6ba509ba189de52863d8a8` | `400c9300694d02e99a836d526486a1ae62fd709231fca4514c4ae8676320659c` |

## Complete Backup, Compare, and Restore on synthetic tape

On the same 460 profile, DARC wrote and reread a complete `XLDB` backup
through the emulator's SIMH tape backend. Complete Restore replaced the
contents of a separately booted, modified `XLDB` target using a read-only
copy of that tape. Both guest runs used local DBFS in their own Bubblewrap
namespace, with read-only base media and private overlays and tape files.

**Device and controls.** Attach the four-byte SIMH end-of-medium image
created by `ivory-fep-convert --create-tape` at SCSI target 5 in read/write
mode. The pinned emulator identifies its sequential target as EXABYTE-8200
and implements record I/O, rewind, spacing and filemarks. The guest's
`darc::*supported-device-types*` listed Industry-Standard-Tape and
Cartridge-Tape. The Operations form offered these two choices and defaulted
to local host `XL1200`, unit `SCSI5`, Cartridge-Tape. Industry-Standard-Tape
offered densities 1600, 3200 and 6250. Describe Backup Volume at 3200 read
the same tape, reporting set `Museum-XL`, sequence 1, generation 1,
and listing `finance>bank`, Directory, log index, and log data in that order.
Open Operations with
`(dw::find-and-select-program-window 'darc::dbfs-operations)` in the
Listener. In the command form, Control-N highlights a field, Space opens
its editor, Return accepts the field value, and End submits the form.
Control-F and Space selected the alternate device in Describe. Select L
returned to the Listener. The attempted Select Shift-D opened Document
Examiner. The 466 `file/darc/mount-request.vbin.~4~` contains a disk mount
mixin name. The 460 operator menu and supported-device list exposed only
the two tape choices.
[Emulator tape implementation](https://github.com/unya/xl1200-emu/blob/e3c4a6209e1345d53ab776460cf6e58cf95ce8f4/emu/src/scsi_wd33c93.c)

**Backup and comparison.** Submit Complete Backup for `XLDB`,
`Museum-XL`, sequence 1. The bootstrap obstacle was the initial media
read. The guest asked to rewind and diagnosed the empty tape as either blank
or written by another application. On this synthetic tape, choosing
Overwrite and answering Yes to both ensuing rewind prompts let backup
proceed. The guest created a volume library directory and database and
reported 28 blocks in two files written. Compare accepted the same defaults
and read 28 blocks in two files. It reported four differing directory pages
before any deliberate bank mutation. After one committed transaction set
Alice to 909 and created `"AfterBackup"` with balance 123, a second Compare
reported two differing bank pages plus the same four directory pages. The
source of those directory differences remains unisolated.

**Restore.** On an independent fresh target overlay, commit Alice at 777 and
create `"TargetOnly"` with balance 321. Verify both values with
`bank-accounts`. Attach the byte-verified backup copy at `SCSI5` in
read-only mode. Supply the target file system, volume set and starting
sequence to Complete Restore. With Cartridge-Tape
and the same host/unit, it asked to rewind, then warned that all files in
`STANDALONE|XLDB` would be destroyed. Confirm only on the disposable
target. The guest updated directory information, created its volume library,
and reported 28 blocks in two files restored. The next Listener query
returned only Carol 30, Bob 75, and Alice 70. Both marker accounts were absent.
After a guest halt, a new process booted a byte copy of the restored
overlay with no tape attached and returned the same three balances. A first
readback job ended with host status 137 at the FEP before dispatching Boot.
The successful readback started from another copy of the halted overlay.

**Media identity.** The empty tape had SHA-256
`ad95131bc0b799c0b1af477fb14fcf26a6a9f76079e48bf090acb7e8367bfd0e`.
After backup, the 369,372-byte tape had SHA-256
`0b15ee3f59641447b7061ca69a3f8cf2835262192174337e10700866b4b2068a`.
The source and restore copies retained that digest after both sessions exited.
The SIMH stream holds 90 records of 4,096 bytes each, with matching four-byte
little-endian lengths at both ends of every record. Two filemarks and an
end-of-medium marker follow. The lead record has SHA-256
`947d10cd4a86e67df13b29bb475b338d1b79f00833c5ef21f2b2f7c7d6b60133`
and contains `Museum-XL`. Zero-based records 6 and 10 contain the bank
pathname, 48 and 52 contain `LOG-INDEX`, and 66 and 70 contain `LOG-DATA`.
The guest file totals belong to the backup format inside the SIMH record
stream. Tape records, the volume label, and the guest's logical restore
result are separate observations.
[466 backup-format comparison](statice-storage-and-recovery.md#complete-backup-and-restore)

## Private evidence record

The independent XL1200 driver recorded UTC input dispatch and captures in
`actions`. The article identifies local session artifacts by
name and digest. Screenshots remain private pending image-specific review.
The [reviewed crop from the earlier controlled reboot](../statice-persistent-object-and-database-environment.md#a-persistent-statice-account-on-the-xl1200-disk)
illustrates that earlier bank experiment.

The shared `start.sh` SHA-256 was
`08849de72dae24f5ba3efea30cd9295e5756f4b5fe054b8f47550bed3add80d8`.
The shared `check.sh` SHA-256 was
`e629830ae34f992c6f07755337cf0f86ad84786ad084986b837d3834744ba8a2`.
Input used xdotool 4.20260303.1. Captures used ImageMagick 7.1.2-35 against
the Xvfb root window. The RGB hashes below use its decoded 8-bit RGB pixels
in row order. The tape-write and tape-restore variants of `check.sh` add
the local SCSI target attachment in read/write and read-only modes.
Their SHA-256 values are respectively
`2825ac3aa6a4dbf1393844ea921e7ae06530f840174dcc727923e7842fef501b`
and `d3e6fa045be8a28b84102c4b7303d2d9c41e8335bb434eeeb652ca7897eb7252`.

Session names use the prefix `xl-statice-transactions-20261207`. The bank
and cache reopens used byte copies of their preceding overlays. The tape
restore used a fresh overlay and a byte copy of the completed tape. Both
tape readback jobs started from copies of the halted restore overlay.

| Session suffix | Final status | Final overlay SHA-256 | `actions` SHA-256 |
| --- | --- | --- | --- |
| None | Host job ended with 137 during form dispatch. Guest halt unconfirmed. | `bfdbc303da7ecd76a714deac5e170d63ae88de8f3a25826b90bf5e8422b413ab` | `a1dd8227a60d7d6b7c80964b79b544e69783f78f062341dec3ae1b53f347a0d2` |
| `-reopen` | Guest reached FEP after Halt Machine and confirmation. Host SIGTERM, exit 0. | `0946abf4e073027981b7e1cbe85a881aa31d108c0419314d36d8e44c6c03aab6` | `65b2cba69bd11c51da215a58f7be02586cd8c43135b1575b0f6c8ecf4168a2f1` |
| `-cache` | Deliberate host SIGKILL with a live transaction. Emulator status 137. | `16513287c85cb5d4baca05c6bc2c7da5c4703bb7b9b67668d6f4d221b93c179c` | `9980ab726740c3fb8894b856838dfd94fa0ab01b8c29aa17935b35e4615d50e2` |
| `-recovery` | Guest reached FEP after Halt Machine and confirmation. Host SIGTERM, exit 0. | `775384b2b9375cbbbe296c46430887cf90caf1ce711155274f8e0b2213048e58` | `280c1455da8e209433e555052019947bca6978febf659ede6ec5f5d8b2d842c6` |
| `-tape` | Guest reached FEP after Halt Machine. Host SIGTERM, exit 0. | `49586fe35ba8e8ca3db5e209d127d170c4ee6f7e0328acceb106ac3b940ecdc8` | `137d926ca6f70e501e5a50b142181907e451296cd2aa7a18830ac63655268f40` |
| `-tape-restore` | Guest reached FEP after Halt Machine. Host SIGTERM, exit 0. | `071ebfc3eaebafa868f92c77a022e25d956db8aaeb5401984316c92a7a7fd2e9` | `848e6bb81f9a833122c921090bf96c79ea80d7218819b4c73d45863760e6663f` |
| `-tape-verify` | First readback job ended with 137 before Boot. Guest halt unconfirmed. | `071ebfc3eaebafa868f92c77a022e25d956db8aaeb5401984316c92a7a7fd2e9` | `9706e1183545811c635deae5faebca704f2c5556e0894665fd5dbd85543e85f3` |
| `-tape-readback` | Guest reached FEP after Halt Machine. Host SIGTERM, exit 0. | `9a780ff634bd19cde27b3a93b175d6fb3220f3f4bd6afaf47b2f12cfbd9f0518` | `fbfb4328278c1354f0ce9602bd5c2131e5c6f479f420b6560f2a3f49b2adaf2a` |

| Session suffix and capture | Pixels | PNG SHA-256 | RGB SHA-256 |
| --- | --- | --- | --- |
| None · `fixture-api.png` | 1280x1024 | `49783136c012c53ee38dacab854732ce90cbc895a1c6e5e499420e205e9d84f7` | `329b6ad57c3b89e503020877217d7c9ef96ef7726506a9c3df34b36d66a1fa70` |
| None · `duplicate-error.png` | 1280x1024 | `e52bbb1e02b9e298fd0999bc884cf63f24b7ceb3162ecc1dbd84efbf09019550` | `4972bfa3b1ce8bd00806fd656cdaa16327db0339e2d993331cc1911c40494e2c` |
| `-reopen` · `halted-fep.png` | 1280x1024 | `6ed360c8603594d1686b119395881ca83852425fd90827b87eb759b50675d1e5` | `a279dbefec3f4295fd89d882add405118f4adaf239fe2b5b37f2a548770a37a6` |
| `-cache` · `cache-fresh.png` | 1280x1024 | `e3d3d0cedb5e6ad0bda4ec07045f5c387dbf270f2f40995d7dd37235152cdea9` | `4eb5c93523caadcf18a3036cc61301885d61d52c0587538fe1fd302f9545b300` |
| `-cache` · `crash-bank-held.png` | 1280x1024 | `e07663b02036b5dd7ece3083dc1f42fb0fff1f84f8d688dce88ec9856a6b4cc6` | `2353a81d02ef4259d1b2ff0f8e97e055b069bf54d8d9e2484bc6c32745ac2d8d` |
| `-recovery` · `cache-crash-read.png` | 1280x1024 | `91e52e683358cac5904366782c5e7b2f12cce9f1998f4a6bf5f164141a5cf380` | `bb316d2c33aab726989db418b7d6f27ee29a7d01278501db891b6bf5813f200a` |
| `-recovery` · `halted-fep.png` | 1280x1024 | `43ebfae6ea87b7c8d6fa4e68ac2df96038e6797edbd832ecba48c34ccf4f98d7` | `02c4447c11a0acc1a3f8c829cf086f7f6e32a886d092f468790c6f8652053fca` |
| `-tape` · `backup-result.png` | 1280x1024 | `f719e7e3bde59be13b4d28cdc91cf84bdaf5b2cd0ef23ee1635e0e3af2d0af92` | `9fe352e0b2293498cc531be5c6a6b1e39bdac378dcc4161ee955eee393726cab` |
| `-tape` · `compare-mutated.png` | 1280x1024 | `49e21b3bded29bf08b38d988a042fb9c83e1cb9c0658e73bbdef4357ee882e86` | `ab8a482a73c555cf661dd0ce7d86ed6e56fbc866fd72164305e58d615a379f61` |
| `-tape` · `describe-inventory.png` | 1280x1024 | `61b0bd46a91534bf3fd7b2ace4347e9669e2bfb77f364fd5bb50cd5ab62ac408` | `8ceeefc9a702b634083f78af793cbdf1016ec88b1d76ede5170d42dfa4859b55` |
| `-tape-restore` · `restore-target-before.png` | 1280x1024 | `2eac0667773ad185a12b0c75fc984c7faed7db99cf040862dd927b57e87ec534` | `3fed913fbd3d25d7cffa4d93161bca9525ccdd8d98d46b61e4479ed55b5964fe` |
| `-tape-restore` · `restore-executed.png` | 1280x1024 | `aa674f153215d20484ca3a8b37620a56b06ed73f2bd336bcec7f8370251ee09c` | `8527887f40191345a693b7bec40e05f15b0601e10459c72ba134ae6e3e86e3aa` |
| `-tape-restore` · `restore-target-after.png` | 1280x1024 | `469474126e438016d73c0e3eac3e1ac7abd92974187939585edf1fb57a055b6f` | `95481f56ece341054b3c90d62c52f33082de1abbaedd46a8223fbc5391090397` |
| `-tape-readback` · `bank-readback.png` | 1280x1024 | `31a8141ba13f74f35a9f2a3241577e1d601e58febd62cef3d26e38a99f8c3dac` | `58801ee66154caf2a3dcfffa07e409f5fdfb2aa6cf211f55bb9b35758ee8a97d` |
