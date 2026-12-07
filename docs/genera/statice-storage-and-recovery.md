---
type: Reimplementation Specification
title: Statice 466 DBFS storage and recovery
description: Release-pinned DBFS transaction, page, and wire contracts, with partial UFS, recovery log, and backup format reconstruction from licensed Open Genera media.
tags: [genera, statice, dbfs, storage, recovery, backup, protocol]
timestamp: 2026-12-07T14:05:49-05:00
---

# Statice 466 DBFS storage and recovery

Statice 466 advertises DBFS page protocol **10**. Its remote client treats a server boot, a stale page and a failed connection as distinct events. The client can re-execute a transaction body up to 100 total attempts and commits separately through each participating atomic commit unit. The shipped recovery and backup VBINs expose several record layouts even though the corresponding server source bodies are absent from this media.

## Reconstruction claim

This is a companion to the [D41 Statice specification](statice-persistent-object-system-reimplementation-specification.md). The compatibility target is the page and transaction behavior in the selected Open Genera Statice-Runtime 466 source and the source-defined client wire representation. The storage contracts cover an in-memory state word, selected Statice record words, and verified or provisionally decoded subsets of the UFS, recovery and backup representations. This profile does not claim full disk, tape or server interoperability. Normative language uses MUST for a required behavior within the stated subset.

### Profile and evidence

- **S** identifies readable licensed source. Runtime 466.1 reinstalls the record opener and changes RID error reporting. Server 466.1 and 466.2 change filesystem setup. None of these patch source files changes the network framing definitions.
- **B** identifies independently inspected compiled VBIN metadata and literal operands. Reported numeric offsets are zero-based file byte offsets unless explicitly described as record offsets. VBIN internal generations are independent of source generations and patch versions.
- **M** identifies the earlier public Genera 8.0 Statice 2.0 guide or Statice 2.1 release notes. These describe supported workflows and operator intent. The shipped system number 466 has no established marketed-version mapping.
- **G** identifies an original synthetic vector derived from S or B. These vectors were checked with a host-side calculation. This pass opened no guest and inspected no 466 packet capture, crashed DBFS store, or backup volume set. The [earlier XL1200 reopen](../statice-persistent-object-and-database-environment.md#a-persistent-statice-account-on-the-xl1200-disk) is a separate 8.3 graceful-persistence observation. No new visible workflow is claimed here.

The inspected input was the licensed Open Genera distribution's `og2/sys.sct` tree, checked on 2026-12-07. Source line numbers count original LF-delimited lines. Reproduce artifact identities with `wc -c` and `sha256sum` from the indicated distribution subtree. All source bodies, VBINs and guest payloads stay local.

The earlier XL1200 Statice 460 system wrote, compared and restored a complete single-volume backup on synthetic SCSI tape. The restored bank contained its three backup-time balances. The 466 record descriptions below derive from separate artifacts. [XL1200 tape experiment](statice-xl1200-transaction-probes.md#complete-backup-compare-and-restore-on-synthetic-tape)

## Storage data model

A filesystem name selects a namespace object of type DBFS. The server setup patch builds the directory partition, numbered data partitions and a namespace entry carrying a three-word log descriptor ID. UFS initialization precedes local DBFS creation, which precedes initialization of the directory database. The directory database is itself a Statice database. Its root-file ID is parsed from a separate namespace property, `:dbfs-dir-root-file-id`. A failed setup can leave earlier effects visible. The patch deletes an existing namespace object after confirmation and creates partition files before it initializes UFS, the recovery log or the DBFS directory. S setup 466.1 lines 226–306 and S directory lines 100–151, 195–222.

| Identity or unit | Contract |
| --- | --- |
| Stable DBFS file ID | Three words, interned by the tuple. A pathname resolves to a file ID, while the client file cache has its own initialization epoch. File replacement and reuse are different operations. `:supersede` or `:create` on the extant-file branch destroys the old file and generates a new ID. `:overwrite` preserves an existing ID. `:error` signals and NIL returns NIL. S common 680–756 and S client 261–349. |
| Remote file ID | A four-byte short ID assigned by the server and cached by the client against the server incarnation. It is usable only in the context of that server and its current incarnation. Open File carries the stable three-word ID and filesystem name. S remote 248–260, 495–530. |
| DBFS page | Indexed by DBFS file and page number. Open File Reply gives page size in **words**. The remote client uses four octets per word, via an octet array displaced onto the data array. The 8192 limit in the client is an octet scratch buffer capacity. The media’s generic disk definitions select 288 words on 3600, 320 on non-VLM Ivory, and 2048 on VLM. The corresponding 1152 and 1280 byte figures appear in M for physical machines. Physical disk-block geometry, wire payload size and record-format page constraints belong to different layers. The 2048-word low-level constant does not establish that DBFS logs one 2048-word payload in a single redo record. S defs 60–75, S remote 338–345, 513–516, 542–572, and S disk definitions 55–57. |
| Logical Statice RID | A 31-bit word with page number in bits 10–30 and descriptor offset in bits 0–9. The descriptor lives at word index `page_words - offset`. A direct descriptor packs size in bits 0–11, start in 12–23, depth in 24–25 and external flag at 26. Bit 31 selects an indirect descriptor whose low 31 bits hold another RID. The released opener and the 466.1 replacement both request a write lock on an indirect target in write mode and signal a bad RID for a direct non-external descriptor. The 466.1 reporter distinguishes a captured RID from an unbound RID slot. S record definitions 57–110, S record 1431–1453 and S runtime patch 466.1 lines 82–129. |
| Record page word 0 | Type in bits 28–31, page number in bits 0–27. Type codes 1–8 identify data, region header, B-set, cluster data, tree header, branch, leaf and overflow. Data header is four words and cluster header five. Word 1 is segment ID, word 2 has free count at bits 12–23 and first-free at bits 0–11, word 3 has first descriptor index at bits 0–11. The extra cluster word is its B-set. A region header substitutes version at word 2 bits 16–23 and page size at bits 0–15. S record definitions 57–201. |

G storage examples use word notation. RID `0x08d15803` selects page `0x23456` and offset 3, hence word 317 on a 320-word page. For this RID an indirect descriptor word is `0x88d15803`. A cluster page numbered 17 begins with `0x40000011`.

### UFS block subset

B UFS definitions and entry points agree on block type 14 for a file header, 15 for a UFS header, and encoded byte specifiers `0x0704` and `0x001c` for block type and number respectively. The decoded operand uses the low six bits for width and the remaining bits for position. The separately readable datatype constants calibrate this decode: S datatypes 2095–2097 declares width/position pairs (1, 31) and (31, 0), which B datatypes encodes as `0x07c1` at `0xf392` and `0x001f` at `0xf3ae`. It gives type at bits 28–31 and block number at bits 0–27 of word 0. G word `0xe0000012` represents file-header block number 18. This is a logical header word, prior to any physical sector encoding.

B UFS definitions expose a volume header with partition count, initialization-in-progress state, directory occupancy/capacity and entries per block. File headers carry a three-word UID and a next-header reference. The entry points use logical start block and extent length. The main VBIN distinguishes unreadable members of a paired header/directory block, disagreement in check words, and UID mismatch. A diagnostic explicitly describes repairing one unreadable copy from its readable partner. This does not resolve precedence when both copies read successfully but disagree, or the order in which a writer makes the two copies durable. B UFS definitions offsets `0x1400–0x1540`, `0x1ce0–0x22f7`, `0x29d9–0x2d6d`, entry points `0xf40–0x1070`, main `0x08cd–0x18dd`, `0x4c07–0x529f`.

R The retained files from the [populated Browser session](statice-vlm-page-store.md) let a reader check the on-disk encoding on VLM. In 8192-byte blocks, the directory's block pairs 0/1 and 2/3 have types 15 and 0. In the data file, pairs 254/255 and 510/511 both have type 14. Each copy carries its own physical block number in the low 28 bits of its first little-endian word. Within each pair the following 8188 bytes agree exactly. Words 8 and 9 in the two file headers give extent starts and lengths of (256, 5) and (512, 128) blocks.

Run the [paired-block verifier](../../scripts/verify-statice-recovery-media.py) with the private runtime directory of `statice-input-populated-20261207` as its argument. It checks the sizes and SHA-256 digests of both files before comparing the copies. This snapshot establishes agreement after the run. Repair precedence needs a damaged pair, and durability requires observations across interruption. The [XL1200 log-commit experiment](statice-xl1200-transaction-probes.md#interrupting-the-local-log-commit) measures that boundary on release 460.

## Transaction and page state

S defs 64–85 and 299–323, common 813–833, 963–1003, 1481–1748, 1914–1995, 2027–2054, and client 585–639, 641–741, 789–805, 878–1040 provide the following contracts.

The page state word uses permanent bit 7, data state at bits 5–6, lock strength at bits 3–4, and write state at bits 0–2. Data values 0/1/2 mean uninitialized, invalid and valid. Lock values 0/1/2/3 mean unlocked, read, probable-write and write. Write values 0/1/2/3 mean not applicable, mutable, modified and written. These fields track cache state and lock ownership. G `0xda` expresses permanent, valid, write-locked and modified. A page latch guards internal state changes and can be released during a wait while the logical ownership protocol remains in effect.

- For a new lock holder, the holder/request compatibility predicate is `current_strength < 4 - requested_strength`. A read can coexist with probable-write, two probable-writes conflict, and write requires an unlocked page. An existing holder may reuse equal or stronger ownership. A sole holder may promote before queued requests. Otherwise an existing queue gates acquisition through its head. The tracked strength can remain elevated until the last holder leaves. A compatible acquisition updates ownership and records the page on the transaction element. New write ownership starts mutable. Marking a modification sets the page and element dirty. Last unlock clears the lock and write fields and wakes pending transactions.
- The local two-way check and longer wait-graph cycle detector select the youngest transaction in the detected cycle by its creation sequence. That sequence is bound outside the outer retry loop and persists across retry attempts, even when attempt identity changes. The detector can defer action if it cannot acquire the victim transaction’s lock. S common 789–805, 1481–1546, 1821–1894 and S client 624–639.
- The process owns the transaction, nesting depth and cached transaction elements. A normal inner close reduces depth only. A nonlocal exit from an inner body that is caught by the outer body reduces depth and restores page arrays saved at the enclosing depth. A valid modified or written page with no saved array for that depth becomes invalid. This path does not run the whole-transaction page-abort or element-abort routine. A signalled DBFS transaction abort goes to the **outer** runner. Nested rollback of every structural operation, database handle and external effect remains outside the proven behavior.
- At outer close, validate outstanding optimistic locking before entering the protected commit section. Acquire the ordered global commit lock and all relevant page latches, with unwind cleanup if the latch phase fails. For each element, write modified pages, finish that element's commit, unlatch, remove and deallocate it. The remote element's commit unit is the remote server. The loop uses hash iteration and has no prepare-and-vote stage or stable cross-element order. A failure after one server confirms can leave that server's work committed. A caller MUST NOT treat a client-side abort as proof of atomic rollback across servers.
- Full abort invokes page-specific cleanup for write states other than 0, invalidates valid modified or written data, unlocks pages and finishes the element abort. An existing pending error overrides a newly supplied one. An abort from another process can mark the transaction and wake its owner even when it cannot obtain the transaction lock. Signalling and cleanup then depend on ownership and lock acquisition. A same-process signalled abort deinitializes before throwing to the outer runner.
- Only the outer `with-transaction` catches the transaction-abort tag and restarts the body. The default retry filter is the restartable-abort condition class. NIL disables the retry, and another supplied type restricts it by `typep`. A matched abort allows preemption, then another attempt if the loop has budget. The default limit of 100 counts **attempts**, including the first. On exhaustion signal `transaction-retry-limit-exceeded`. An ordinary nonlocal error unwinds the current level and does not itself become a retryable abort. With optimistic locking enabled, an error outside DBFS can first trigger validation, which can discover a deferred abort.
- On success return the body's multiple values after DBFS close and the finish continuation. The Statice model reallocates or resets its transaction bookkeeping on attempts, calls its finish continuation after level close, removes deleted handles before installing new handles, and can invoke a restart-testing checkpoint at entry to model finish. Effects in that continuation occur after DBFS close. Treat a failure in the finish continuation as distinct from a failure before storage commit. `mark-transaction` reaches an explicit unimplemented error. S model entry points 2807–2872, model utils 478–488 and client 681–688.

## Wire contract

The synchronous service is DBFS-PAGE on TCP 569 and the reverse service is ASYNCH-DBFS-PAGE on TCP 568. The same source registers Chaos contact names. Later setup commands create TCP entries, a different claim from saying the protocol was TCP-only. On a raw byte stream the Genera marked-stream wrapper sends big-endian 16-bit record lengths followed by that many bytes. A zero length is a stream mark, not a DBFS command or TCP urgent byte. Concatenate positive record payloads before decoding DBFS frames. Outer record cuts can occur inside a DBFS header or inside the page that follows it. Where the underlying medium implements marks itself, use that medium's marks. S common 2459–2509 and S marked stream 59–81, 208–306.

Inside the marked stream, each DBFS frame starts with a **10-byte** header. The lengths at offsets 0 and 2 are identical little-endian unsigned 16-bit values that include the header and arguments. Offset 4 is a reserved checksum octet. The inspected sender leaves it alone and the receiver does not verify it. A receiver compares both counts before reading the remainder, increments the synchronization error meter on mismatch, and signals a synchronization error. The source provides no validated response for every out-of-range or truncated count. Offset 5 is a 4-byte little-endian sequence number and offset 9 is the opcode. Four-byte numeric fields have a source writer upper-bound check of `0x7fffffff`. Source writer booleans are 0/1 and the reader treats any nonzero octet as true. Strings carry a one-octet count followed by character-code octets, with no terminator. The length-octet capacity and the reusable buffer's extra 100 octets are different bounds. S defs 399–455 and S common 2080–2262.

The table gives decimal opcodes and the fixed frame length before a string body or separate page payload. Arguments are contiguous in table order starting at byte 10. `u8`, `u16` and `u32` are little-endian integer widths in bits. `F` is a `u32` remote file ID and `P` a `u32` page number. `str` includes the one-octet length prefix in the fixed count. S defs 342–538 and S compiler enumeration macro 108–120. B defs retains version 10 at `0x3cb8` and the command list beginning at `0x3cbf`.

| Opcode | Name | Fixed bytes | Arguments |
| --- | --- | ---: | --- |
| 0 | Open Connection | 23 | version u8, client UID × 3 u32 |
| 1 | Open Connection Reply | 27 | version u8, server UID × 3 u32, remote transaction ID u32 |
| 2 | Close Connection | 10 | — |
| 3 | Open File | 24 | file UID × 3 u32, create boolean, filesystem str |
| 4 | Open File Reply | 16 | F, page words u16 |
| 5, 6 | Lock Page, Optimistic Lock Page | 20 | F, P, strength u8, invalid-data-ok boolean |
| 7 | Unlock Page | — | Assigned enum slot. No active frame definition or client sender found in these witnesses. |
| 8, 10 | Create Page, Optimistic Create Page | 19 | F, P, extant-ok boolean |
| 9 | Created Page Reply | 18 | F, P |
| 11 | Destroy Page | 18 | F, P |
| 12 | Page Extant P | 18 | F, P |
| 13 | Read Page | 20 | F, P, strength u8, create boolean |
| 14 | Read Page Reply | 21 | F, P, payload bytes u16, cache-valid boolean. Page bytes follow the frame. |
| 15 | Write Page | 20 | F, P, payload bytes u16. Page bytes follow the frame. |
| 16 | File Page Length | 14 | F |
| 17 | File Page Length Reply | 26 | F, extant count u32, first nonextant page u32, free page after the last extant page u32 |
| 18 | Commit | 10 | — |
| 19 | NOP | — | Assigned enum slot. Server disposition remains to be verified. |
| 20 | Cache Invalid Reply | 22 | F, P, additional invalidate count u32. That many opcode 30 frames follow. |
| 21 | Page Lock Wait Reply | 18 | F, P |
| 22 | Validate Transaction | 10 | — |
| 23–25 | Done, Nonextant Page, Extant Page | 10 | — |
| 26 | Nonextant File Reply | 14 | F |
| 27–29 | File Already Exists, Nonextant File System, Invalid File System | 10 | — |
| 30 | Invalidate Page | 18 | F, P |
| 31 | File System Disabled Reply | 11 | reason str |
| 32 | Destroy File | 14 | F |
| 33 | File Extant P | — | Assigned enum slot. No active frame definition or client sender found in these witnesses. |
| 34 | Transaction Abort Reply | 12 | type u8, reason str. Inspected client uses the opcode to select remote-deadlock handling. |
| 35 | DBFS Disabled Reply | 11 | reason str |
| 36 | Note Pending | 18 | F, P |

The version 11 line in the source history is incompatible with substituting 11 for the emitted and required byte. The version-10 structures already include the remote transaction ID and the **read reply** cache-valid byte. This distinction follows the declarations and readers, even though the history comment refers to the read command. The client checks for exact version equality and identifies an older or newer peer in the mismatch condition. S defs 327–343 and 461–498, S remote 168–206.

### Remote operation order and failures

A new connection sends the client incarnation's three-word UID, checks the returned protocol version and records the server UID and remote transaction ID. The connection object starts with sequence zero and pre-increments for each command. A pool can reuse a connected object, so a transaction does not imply restarting at sequence one. The client looks for the expected sequence and dispatches nonmatching replies as asynchronous with respect to the request, even on the synchronous connection. An unmatched reply without a transaction element is an error. In optimistic mode the client can also drain already buffered replies before sending another command. S remote 168–215, 389–420 and S common 2221–2229, 2290–2349.

| Event | Client observation and action |
| --- | --- |
| Ordinary open | Return true on Open File Reply and register remote ID and word size. A Nonextant File Reply to this request is returned as false. Disabled, missing, or invalid filesystem replies signal separate conditions. On unrelated operations Nonextant File Reply instead shuts down the file cache and enters cache-skew abort. S remote 495–530, 875–879. |
| Lock and validate | Lock local state before the remote lock request for the cached-page lock path. Send on a stronger lock request or for a transaction not tracked against the remote lock. Optimistic lock sends without awaiting Done and records outstanding validation. Validate sends opcode 22 and expects Done before commit. The optimistic create path uses the create layout and initializes a local zero page without the synchronous reply. S remote 639–675, 723–773. |
| Page read or write | Read Reply compares the count to the expected fixed page byte length, drains the full payload into temporary storage, acquires the local lock and then copies data. Created Page Reply gives a zero-filled local page with write ownership and modified state. Nonextant Page Reply gives false with read ownership and uninitialized state. Normal writes send header and payload without waiting for a per-page Done. The debug path waits for Done. A final Commit sends opcode 18 and expects Done before unlocking locally and returning the connection. S remote 462–472, 542–617. |
| Server-side page wait | Page Lock Wait leaves the initial operation and frees the page latch before waiting. The next lock response must refer to the same file and page. The operation is then eligible to run again. A local wait can send Note Pending so the server has the dependency. A transaction-abort reply selects the two-transaction deadlock condition. S client 131–178, S remote 422–459, 797–854. |
| Stale page | Cache Invalid reads all counted invalidate frames and rejects any other opcode in that sequence. Invalidate the listed additional pages before the primary page, then signal a restartable cache-skew abort. The reverse daemon has separate cache invalidation support. The common invalidation operation marks a page invalid and can mark transactions holding or awaiting it for a restartable page-invalid abort. S remote 432–448, 856–879 and S common 1966–1995. |
| Server restart | A changed three-word server UID triggers cache flush across that server's remote-ID table, clears the mappings, installs the new UID and raises a restartable server-restart abort. Initial contact just records it. S remote 194–206, 248–260 and S client 174–178, 827–831. |
| Connection failure | Initial-open network failure becomes a hard-error abort. An established-connection error attempts abortive close and reopen. Successful reopening still throws a restartable network abort, so the body may execute again rather than replaying one command. Failure to reopen becomes a hard-error abort. A connection being deliberately zapped maps to system-shutdown abort. S common 2290–2297, 2390–2405, 2474–2486. |
| Abort cleanup | Asynchronous abort or outstanding optimistic lock closes the transport abortively. Otherwise the client clears pending input and output, exchanges marks on an open connection and closes on mark timeout. A server-side common response clears its pending data and sends a mark back. The remote commit acknowledgement is not an exactly-once outcome oracle if the connection fails after the server commits. S common 2351–2384, 2435–2449 and S remote 462–481. |

### Synthetic wire golden vectors

These vectors start at the marked-stream layer and use one outer record per example. Other positive-length segmentations of the same byte stream have the same inner meaning. Byte 4 of each inner frame is zero by fixture choice. The Write Page vector exercises framing only and uses an artificial four-byte payload. Hexadecimal octets are separated by spaces.

| Operation | One possible marked-stream byte sequence |
| --- | --- |
| Open version 10, sequence 1, UID `(0x01020304, 5, 6)` | `00 17 17 00 17 00 00 01 00 00 00 00 0a 04 03 02 01 05 00 00 00 06 00 00 00` |
| Open File, sequence 2, UID `(1, 2, 3)`, create, name DB | `00 1a 1a 00 1a 00 00 02 00 00 00 03 01 00 00 00 02 00 00 00 03 00 00 00 01 02 44 42` |
| Write Page, sequence 3, F=17, P=2, four trailing bytes | `00 18 14 00 14 00 00 03 00 00 00 0f 11 00 00 00 02 00 00 00 04 00 de ad be ef` |
| Commit and Done, sequence 4, opposite stream directions | `00 0a 0a 00 0a 00 00 04 00 00 00 12` and `00 0a 0a 00 0a 00 00 04 00 00 00 17` |
| Mark | `00 00` |

## Recovery log and restart

The per-filesystem log is a separate UFS object. B recovery includes a descriptor for the current log, insertion and output block state, and separate backup data and index UIDs. It names in-memory and disk reads of pages, an uncommitted log address and sequence, transaction ID allocation, page modification, commit and abort paths, checkpoint propagation, and log growth. B local includes the element's local `finish-commit` method and log-transaction ID references. These agree with the common interface's modified-page write followed by finish-commit. They do not pin the durability boundary of a local or remote acknowledgement.

B recovery's literal definitions give 500 blocks as the default initial log size, 80 blocks for log growth, two buffers of 20 blocks, one overhead word per log block, and a fixed two-word record header. The packed first header word has the following interpretation, using the same encoded byte specifiers as the UFS definitions. The redo-data offset is six words from the record start. The second header word and redo identity accessor bodies need a decode or a raw log oracle before assigning every word a role.

| Field | Value or layout | B recovery offset |
| --- | --- | --- |
| Default initial size / growth | 500 / 80 blocks | `0x034a` / `0x0326` |
| Log record word 0 | Type at bits 29–31, word count at bits 20–28, transaction ID at bits 0–19 | `0x15bc`, `0x15dc`, `0x15fc` |
| Record type | 0 no-op, 1 redo page, 2 commit | type list `0x1600` and numeric definitions `0x1650–0x1688` |
| Commit record size | Two words | `0x16e4` |
| Redo page data offset | Six words | `0x1a74` |

G log word `0x34612345` gives type 1, 326 words and transaction ID `0x12345`. Word `0x40212345` gives type 2, two words and the same ID. These are header-word fixtures. The count in the first fixture deliberately exercises all relevant count bits and does not assert the historical count convention for every partial record.

B recovery includes a diagnostic for a zero-length record, counters for committed redo pages propagated to disk and uncommitted redo pages reinserted into the log, stale-page propagation suppression, and a restart diagnostic for duplicate commits on a transaction ID. It distinguishes a shrunken or partially grown log from ordinary processing. These witness distinct recovery branches and representations. They do not settle which records become visible at each interrupted write, what state is repaired before enabling a restarted filesystem, or whether every diagnostic unconditionally stops the operation. B recovery `0xa663–0xc6c3`, `0xcc36–0xd4ae`, `0xd838–0xdaf0`. S common 110–116 enables checkpoint waiting and write verification by default and supplies a write-check limit of 10. That setting alone does not say whether 10 counts retries or writes in every compiled disk loop.

## Complete backup and restore

The complete backup format has a base copy and a separate backup log/index. That distinction is supported by the backup-interface functions and by Complete Restore and Compare's expected `:LOG-INDEX` and `:LOG-DATA` sections, sequence checks and separate log replay paths. B fuzzy-backup has literal DARC backup-format version 2 in both distributed VBIN generations. This is the variable `*backup-format-version*`, distinct from the volume-label format field referenced later in the same module.

| Recoverable evidence | Contract or remaining boundary |
| --- | --- |
| Backup-log record type | B recovery defines 0 undefined, 1 write page, 2 create page, 3 delete page, 4 delete file, 5 end of log. The inspected full restore vocabulary names write page, delete file and end of log and has an unimplemented-type diagnostic. Assigned type codes alone do not establish which paths can write or replay each type. |
| Backup log record offsets | B fuzzy-backup references file UID components at words 1–3 and page number at word 4. These offsets do not imply the same header encoding as the ordinary DBFS redo log. B recovery defines two separate index byte specifiers, `0x0704` for the code and `0x001c` for a data-file page number. G index word `0x20000012` decodes to code 2 and data-file page 18 under those bit ranges. This does not assert that code 2 is valid for a particular index operation. |
| Backup lifetime | Backup takes a log-manager fuzzy-backup lock and has start, abort, checkpoint-and-close and page-record writer paths. The complete operation has a restartable request loop and volume selection handlers. M describes backup while the filesystem is enabled. Exact copy-versus-checkpoint order and the adjacent writer's cutover require code or a disposable guest/tape oracle. |
| Restore and compare | B distinguishes wrong volume sequence, premature source change, wrong section, invalid record length and out-of-sequence log data. Restore checks target versus volume block size for exact equality. The compiled command has a separate path for assigning new IDs. A selective-restore diagnostic warns that missing log files may leave incorrectly restored data. These failures warrant inspecting target state even if restore aborted. No rollback of the whole restore has been established. |
| Scope | M documents complete backup, compare, complete restore and selective restore. Continuous archive documentation does not establish a separately runnable incremental-backup implementation on 466. DARC's module name also does not answer that question. |

B recovery `0x03c2–0x05f8`, B backup interface `0x08e8–0x1534`, B fuzzy-backup `~3~` `0x01c8`, `0x2733–0x2f89`, `0x430f–0x59e5`, `0xa661–0xbe03`, `0xc5d1–0xd0be`, `0xf068–0xfd06`, `0x1019c–0x10620`, and `0x119ad–0x13c93`. The earlier [maintenance dossier](../statice-persistent-object-and-database-environment.md#recovery-backup-and-interchange) supplies the operator workflow and policy choices.

## Conformance tests and open questions

Use fresh stores, synthetic IDs and two independent clients where relevant. Record attempt number, DBFS depth, current error condition, pending and held page ownership, server incarnation, last accepted sequence and data read by an independent client. A crash or backup comparison should keep pre- and post-event artifacts separately. The expected results in the first six rows are source-derived. The remaining tests specify what a future historical oracle must distinguish.

| Test | Setup and action | Expected result or decision |
| --- | --- | --- |
| R1 Retry budget and filter | Lower the limit to 2. In one case abort both attempts with a matching restartable condition. In another disable automatic retry. In a third return two values after exactly one restartable abort. | Two body executions then limit condition, one execution then the original condition, and two executions with both success values, respectively. Count external effects to expose repeat execution. |
| R2 Nested state | Outer writes A on page X. Inner writes B to X and modifies a previously clean page Y, then exits nonlocally to a catcher in the outer body. Repeat with an explicit restartable DBFS abort. | The caught unwind restores X to A and invalidates Y's cached data if there was no saved image. The explicit DBFS abort restarts the outer body. Record separately whether structural changes survive each path. |
| R3 Lock compatibility | Hold probable-write on a page, then exercise a read, another probable-write and a write. In a fresh trial queue another process and promote from sole existing read ownership. | Read is compatible without an earlier queue entry. The second probable-write and write wait. Promotion by the sole holder can precede an already pending request. |
| R4 Stream segmentation | Send the G Open and Write vectors split at every inner offset across positive outer records. Use the same valid header and payload for every segmentation. | Every cut yields the same decoded operation and payload. Compare a marked recovery with an abortive close while optimistic locks are outstanding. |
| R5 Epoch and cache | Return the same UID on reconnect, then separately change its last word. In another case return Cache Invalid with two well-formed following frames. | Same UID alone does not clear mappings. Changed UID clears the cache and raises the server-restart abort. The two additional invalidations precede the primary invalidation and cache-skew abort. |
| R6 Local or remote waits | Trigger a read-vs-write conflict at the server, then an equivalent conflict at the client. Repeat with a remote abort reply. | A local wait can send Note Pending. Remote wait verifies the resumed file/page pair. Remote abort reply causes a restartable deadlock abort. |
| TODO-RUNTIME O1 Crash and acknowledgement | Interrupt a single element before page write, after redo write but before Commit, after commit write but before acknowledgement, after Done, and during propagation or log growth. Restart the same store each time. | Determine the first durable cut, whether response loss permits a repeated application effect, and whether propagation or log growth is restart-idempotent. Pin both log copies and reopen results. Repeat with two commit units and an error after the first acknowledges. |
| TODO-RUNTIME O2 UFS and log media | Produce a known-page store and capture directory halves, file headers, extents and log before and after a logged write. Separately damage one paired header copy in a disposable clone. | Establish physical sector bytes, reserved/check fields, pair repair precedence, second log-header word, redo UID/page slots, continuation rules and log wrap or growth ordering. Compare against the word-level vectors above. |
| TODO-RUNTIME O3 Backup cutover | Start Complete Backup across two volumes. Commit a change, abort another, create a file and delete a different file while the copy runs. Preserve volume labels, base data, index and log. Run Compare and restore into separate empty filesystems with matching and mismatched block sizes. | Identify the backup snapshot boundary and media record semantics, observe which file lifecycle record types replay, and record any target changes after wrong sequence, missing log or cancellation. Compare full restore and selected-file restore with and without new IDs. |
| TODO-RUNTIME O4 Deployed wire | Capture a 466 client and server on an isolated test network, including packet splits, restart, reverse invalidation and mark exchange. | Record actual checksum octets, per-connection sequencing on reuse, reverse handshake and notification response, unsupported opcode disposition, and native page byte order. Compare both layers with the G framing vectors. |

## Artifact identities

Paths are relative to `og2/sys.sct/statice/` unless prefixed with `../`. The distribution archive `opengenera2.tar.bz2` is 206,213,430 bytes, SHA-256 `89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e`.

| Evidence | Relative path | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| S defs | `file/defs.lisp.~187~` | 19,684 | `4976c525924d2c9346f8becaf79b20a00c1819c2005545d43146d26aad42f4c4` |
| S common | `file/common.lisp.~432~` | 103,253 | `cf130015f843c4c41cb9a25d9e05e79c7841f55a0d9e821ef1429fd313ea434f` |
| S client | `file/client.lisp.~543~` | 55,043 | `e5befd3d51071cf0f1c6f0c7e242bb2d67df2ce8f77f7039270d572577d3a827` |
| S remote | `file/remote.lisp.~263~` | 40,640 | `4adcd6d519d07e6435968015e872cf11fc3043322a5219d5c3a5f7d18fb6c4c6` |
| S directory | `file/directory.lisp.~78~` | 40,750 | `ad322ccfe4061df924ba9bb87507f33a1f519705e5b73b579e32f430e868b362` |
| S disk definitions | `../storage/disk-definitions.lisp.~90~` | 32,142 | `1fc0f7e7f5d33621c33259e4d40ab421c2e246d469b4d9273dc1b81a54448e84` |
| S record | `storage/record.lisp.~226~` | 126,206 | `0aa3f0c609ce0b00878c5ad0324d7ef3333af177506e647566a84a665ec8e884` |
| S record definitions | `storage/record-defs.lisp.~39~` | 13,245 | `e5b02cdd75d85d40306b0fd35783c4716de104b9c07502994d9f9e80f2877793` |
| S datatypes | `model/datatypes.lisp.~172~` | 200,858 | `43c15f32c80497fd2b31f282298c8380929b35c1c2014a1b36124a026baa23f0` |
| B datatypes | `model/datatypes.vbin.~5~` | 172,766 | `9e91361b1c4b484e518e09fff22bde81f48b76a7c1508dbd1598e4213f1ec6ae` |
| S model entry points | `model/entrypoints.lisp.~146~` | 136,771 | `99bf405f956fc616ebc3d32d024b1dbb44e58685940c303556ba0b98f39955ea` |
| S model utils | `model/utils.lisp.~61~` | 42,594 | `65a14b81d4cc40ff55139e780085eaedb9c16be666b812194a0e41b7d4fea0a0` |
| S runtime patch 466.1 | `patch/statice-runtime-466/statice-runtime-466-1.lisp.~1~` | 7,012 | `6ffb3a4622ffbe00230f261b2ca9603b4e76e3e08289534667b0940015b7af80` |
| S setup 466.1 | `patch/statice-server-466/statice-server-466-1.lisp.~1~` | 13,887 | `86f22e519eaea06b555b9dd4ecd51c4fd061ad968026eca582e8256f60a66cc4` |
| S setup 466.2 | `patch/statice-server-466/statice-server-466-2.lisp.~1~` | 5,588 | `97d86740213e48c7aa5c6265e6d076dc332332e831549c540852df55021b5c76` |
| S server system definition | `server-sysdcl.lisp.~5~` | 4,964 | `c471dbe1f586fbfc1e64ecf0dbae20a1b790117951ad7e9b3f78ec65a49e87a7` |
| S marked stream | `../network/token-stream.lisp.~41~` | 31,736 | `3ed9485f348c26859b6f7c3ea6c0b320ea15e51d09ba0959c650a06a3ab7e273` |
| S compiler enumeration | `../i-compiler/i-sysdef-support.lisp.~31~` | 17,534 | `71497a87540ec456a48438926a9575142aeeb3d7e6bcf4eec8ef82c9a6781d40` |
| B defs | `file/defs.vbin.~5~` | 26,846 | `9e2c1ca3050855734a6ed971e963278dd9b6233268c05563e986ec1b4b1f4d09` |
| B local, source 145 | `file/local.vbin.~5~` | 17,900 | `0da7ed299f42f0abd5401f30d62c78537a66fa1131e501b9e70063bd92f78dce` |
| B server, source 375 | `file/server.vbin.~6~` | 50,800 | `2a4ea0f4e0da798c3f966deed3f2b03e8e10fc1c21366455ee1fafc134b8bf6e` |
| B UFS defs | `file/ufs/defs.vbin.~5~` | 33,034 | `0576b66f90ba3f7d3c149b7d3d6bcb0412e4a0502a4aa53e99919555ca6013f0` |
| B UFS entry points | `file/ufs/entrypoints.vbin.~5~` | 26,380 | `434b98ea56047d47b9c604f1dca102a37c178f44952c849dfa89863b0bcb9e52` |
| B UFS main | `file/ufs/main.vbin.~6~` | 53,162 | `fbb96875693d901bf7cd0cca6685665ee9824ef34b386206bb878ae40b3e4149` |
| B recovery, source 257 | `file/recovery.vbin.~2~` | 62,172 | `7a727acb1581717fd3d88e5659f1d78e8c173ebd665b3600b556bc06d157e9d6` |
| B backup interface, source 8 | `file/backup-interface.vbin.~6~` | 7,294 | `f2d44989608380c85c1db93fb71571eff3ba0dfb591c3e771d96c1133b174af3` |
| B fuzzy-backup, source 282 | `file/darc/fuzzy-backup.vbin.~2~` | 81,970 | `591a3dcf7ca91d33b793487c76548666d11ca839aa5bb4f6e236beba85374d53` |
| B fuzzy-backup, source 282 | `file/darc/fuzzy-backup.vbin.~3~` | 81,562 | `8c3dea8d780be19113c13e6ec7ff27246aa00657703cf882b80066547f6ec60c` |

B literal observations can be reproduced by reading the pinned files as bytes, locating the named symbol and reading the following aligned little-endian operand (round the end of the symbol up to an even file offset). For example, the B defs protocol constant is 10 at `0x3cb8`, B recovery's fixed header size is 2 at `0x159e`, and B fuzzy-backup `~3~` has version 2 at `0x01c8`. The two hardware block-type code literals recur in UFS call sites. This method applies to the listed literal operands, with the readable defs used as a cross-check. A nearby printable name alone fails to establish that a following operand is its value.

- Symbolics [Statice User's Guide](https://www.chai.uni-hamburg.de/~moeller/symbolics-info/documentation/Statice.pdf), document 999979, SHA-256 `8c6f10e9801f01bc95c789d2234b7e7068144290dc72bcc5c965b0987220cb8f`.
- Symbolics [Release Notes for Statice 2.1](https://www.chai.uni-hamburg.de/~moeller/symbolics-info/documentation/Release-Notes-for-Statice-2.1.pdf), SHA-256 `b7dad36e1dd993c49fbc9b97f9e1cf07dc6fa290085fc9d69a809aa816ccdce3`.
- Cartulary evidence cluster `statice-466-dbfs`.
