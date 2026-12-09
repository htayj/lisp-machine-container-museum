---
type: Preservation Note
title: Exploring NetHack in Statice and Joshua
description: A worked NetHack dragon-armor query through a restored Statice database and Joshua inference on Genera.
tags: [genera, statice, joshua, nethack, knowledge-representation]
timestamp: 2026-12-09T15:11:00-05:00
---

# Exploring NetHack in Statice and Joshua

Which property connects red dragon scale mail to fire attacks? In the NetHack 5 graph the mail **grants fire resistance**, and fire resistance **blocks fire attacks**. Those are two separately sourced assertions. A Statice user can inspect either record. A Joshua query can bind the intermediate property and return it as the explanation for a match.

## Open the dragon database in Statice

The [native dragon dump](../assets/nethack-statice/dragon-native-dump.lisp) was written by Statice 466 on Open Genera 8.5. It contains 13 graph entities and 23 active relationships selected from the same snapshot. A fresh guest restored it to newly initialized DBFS backing files. Both guests enumerated all fields of every row, and the two receipts had identical bytes.

With Statice Runtime and Statice loaded, copy the dump and the [functional schema](../assets/nethack-statice/dragon-schema.lisp) to guest-readable files. Supply a fresh DBFS database name as the first argument. This example uses the museum's [private DBFS setup](statice-vlm-page-store.md).

```lisp
(statice-model::restore-database
  #p"STATICE-INPUT:>nethack-reloaded"
  #p"DIS-EMB-HOST:/work/dragon-native-dump.lisp")
(load #p"DIS-EMB-HOST:/work/dragon-schema.lisp")
```

The first form reads the dump as Statice data. The second installs the named template and accessors the Browser uses. The logical dump includes the persistent domain, relation, and tuple definitions. Its 36 entity declarations are followed by 38 relation-data records, which also carry two schema metadata rows. SHA-256 of the 10,407-byte dump is `fddc4203f812f80f9ca4f593fe1f6aa92ced8f23121fbec5ff431c6f7b96d4d8`.

Open the restored database in **Statice Browser**, query **NH-ENTITY**, and enter `item` in **Kind**. The three candidates are red dragon scale mail, red dragon scales and silver dragon scales. The right pane lists database handles. Selecting a candidate exposes its qualified NetHack ID, name, type and description in the left pane. The handle printed beside the name is local to the database. Use the qualified ID to identify the same concept in Cartulary.

![Statice Browser displays the Red Dragon Scale Mail record beside three candidate handles.](../assets/genera-screenshots/statice-nethack-red-dragon-scale-mail.png)

*Runtime observation, restored database on stock Genera 8.5. The selected record shows the imported AC, cost and fire-resistance description. Symbolics and the respective rights holders. Published for research under 17 U.S.C. § 107, without endorsement. The PNG is excluded from repository-wide licenses.* [Image-specific review](../screenshot-publication-rights-review.md#nethack-dragon-records-in-statice-browser)

For the graph itself, query **NH-FACT**. Each row has a subject ID, predicate, object ID, and source reference. For example, `nethack-5#red-dragon-scale-mail` and `grants-intrinsic` lead to `nethack-5#fire-resistance`. Following `blocks-attack` from that subject reaches `nethack-5#attack-fire`. In this small Browser schema the IDs are strings. Query NH-ENTITY by the object’s qualified ID to inspect the referenced record.

![The Statice fact viewer shows Red Dragon Scale Mail, grants-intrinsic, fire resistance, and the objects.h source.](../assets/genera-screenshots/statice-nethack-grants-intrinsic.png)

*Runtime observation. A query by the armor's subject ID returned three assertions. The selected row identifies the source for this particular relationship. Symbolics and the respective rights holders. Published for research under 17 U.S.C. § 107, without endorsement. The PNG is excluded from repository-wide licenses.* [Image-specific review](../screenshot-publication-rights-review.md#nethack-armor-relationship-in-statice-browser)

## Ask Joshua why the armor matches

In the same Open Genera 8.5 world, the [Statice reader](../assets/nethack-statice/nh-read-edges.lisp) opens a read transaction, selects the two relevant predicates and returns seven triples. The [Joshua bridge](../assets/nethack-statice/nh-bridge.lisp) converts each triple into a predication. Its backward rule asks whether the armor grants a property that blocks the specified attack. The shared variable in the two premises requires the same property to satisfy both.

After restoring the sample and loading the functional schema, evaluate these forms in order in the Lisp Listener. The paths assume that both bridge files are on the same guest-readable host as the dump.

```lisp
(load "DIS-EMB-HOST:/work/nh-read-edges.lisp")
(sct:load-system "Joshua" :query nil)
(unless (find-package "NH-PROOF")
  (make-package "NH-PROOF" :use '("JOSHUA" "SCL")))
(load "DIS-EMB-HOST:/work/nh-bridge.lisp")
(nh-proof::install-committed-edges
  (statice-user::dragon-proof-edges #p"STATICE-INPUT:>nethack-reloaded"))
(nh-proof::proofs :red-dragon-scale-mail :fire-resistance :attack-fire t)
```

The last argument enables backward rules. The helper disables interactive questions and counts answer callbacks. A fresh Joshua database gave the following results.

| Equipment | Intermediate property | Attack | Backward rules | Answers |
| --- | --- | --- | --- | ---: |
| Red dragon scale mail | Fire resistance | Fire | On | 1 |
| Red dragon scale mail | Fire resistance | Cold | On | 0 |
| Silver dragon scales | Reflection | Cold | On | 1 |
| Red dragon scale mail | Fire resistance | Fire | Off | 0 |

A zero counts the proofs found by this query. It does not assert a negative belief about the item. After the queries, **Show Joshua Database** still listed the seven stored premises. The rule produced the fire answer on demand. Subsequent edits in Statice would require an explicit refresh of the facts told to this Joshua database.

![Joshua lists seven true grants and blocks predications, including fire resistance blocking fire and reflection blocking cold.](../assets/genera-screenshots/joshua-nethack-stored-predications.png)

*Runtime observation, Joshua 237.3 on Open Genera 8.5. The crop shows the stored inputs of the two-premise rule after the four queries. Symbolics and the respective rights holders. Published for research under 17 U.S.C. § 107, without endorsement. The PNG is excluded from repository-wide licenses.* [Image-specific review](../screenshot-publication-rights-review.md#nethack-premises-in-the-joshua-database)

## Inspect a Joshua explanation on the XL1200

The [XL1200 dragon inference experiment](nethack-dragon-inference-on-xl1200.md) uses all 13 concepts and 23 facts from the dragon example. Two forward rules identify the attacks each suit can counter and store the resulting beliefs. In the guest, **Graph Forward Rule Triggers** drew the joins for one rule. The Lisp function `JOSHUA:GRAPH-TMS-SUPPORT` traced an individual conclusion back to the premises that support it. Removing the premise that reflection blocks cold withdrew the silver-dragon conclusion. Telling Joshua the premise again restored it.

## Which version of NetHack?

The input was revision 532 of the Cartulary cluster `nethack-5`, commit `01a25c64-da82-7235-af7f-2a52e975f3a1`, describing the NetHack 5.0.0 release. Its 32,031,161-byte JSONL export has SHA-256 `0201e1d44f989f3c8bec745a216b0958d1b130750d949a1b81649a37bb3c45df`. A later Cartulary query can legitimately find additional assertions.

The snapshot contains 1,764 entities, 36,201 fact records, 36,201 justifications, 1,572 source anchors, 32 schema cards, 75 predicate definitions and one cluster record. Among the 36,175 active assertions, 10,063 refer to another entity, 13,191 hold a string, 6,555 an integer and 5,398 a Boolean. The remaining 968 explicitly record an absent value. The 26 retracted facts carry history. Neither a retraction nor an explicit absent value is a positive Joshua premise for the armor query.

All 36,201 Cartulary justifications in this snapshot cite source support and have empty antecedent lists. A proof made by running a Joshua rule is new evidence about this query. The rule demonstrates a path in the ontology. NetHack also distinguishes a reflected ray from an attack that deals elemental damage by another mechanism.

## Ask Joshua about the whole ontology

In a separate 32-megaword XL1200 guest, Joshua 237.3 read the full active projection. An enumeration of the knowledge base returned 1,764 entity predications and 36,175 distinct active fact IDs. All 26 IDs marked retracted in the snapshot were absent. Every assertion carries its Cartulary fact ID, so two assertions with identical subject, predicate and value retain their separate identities. The projection uses different predicates for references, strings, integers, Booleans and absent values. There were 2,032 true and 3,366 false Boolean input rows. The full Statice database retains the provenance and retraction history.

The [Joshua data generator](../../scripts/generate-nethack-joshua-full.py) produces an ASCII data file and a SIMH tape containing that file and the [Joshua loader and queries](../../scripts/nethack-full-joshua-loader.lisp). Use the tape extraction procedure in the [XL1200 walkthrough](nethack-dragon-inference-on-xl1200.md#release-profile-and-isolated-xl1200-setup). In a fresh private guest, compile and load the source. The loader defaults to clearing the Joshua database; supply `:clear-database nil` to retain existing beliefs. The exact-count oracle below assumes a fresh run.

```lisp
(compile-file "XL1200:>lispm>nethack-full-joshua-loader.lisp")
(load "XL1200:>lispm>nethack-full-joshua-loader")
(in-package "NETHACK-FULL-JOSHUA")
(load-nethack-full-kb "XL1200:>lispm>nh-full-facts.data")
(getf (verify-nethack-full-kb "FEP7:>nh-full-joshua.text.newest") :status)
(query-armor-blocks 'red-dragon-scale-mail)
```

The native verifier returned `:PASS`. The armor query returned fire attack through fire resistance. Against the silver dragon’s cold attack, the full graph yielded four suits. Silver dragon scales and silver dragon scale mail qualified through reflection. White dragon scales and white dragon scale mail qualified through cold resistance. The smaller dragon fixture contains only the first of those four suits. Red dragon scale mail qualified against the chromatic dragon, gold dragon, Ixoth and the red dragon through fire resistance. These are ontology matches under the two displayed rules.

Session `xl-nethack-joshua-full` wrote the result to `FEP7:>nh-full-joshua.text.newest`. The extracted, LF-normalized report has SHA-256 `2cc8962ef7396adabb664a354e26af1f87a583fa4ea854edfd9230bbb8d736dc`. The host stopped the emulator with exit 0 after recording verification. Two demand-driven rules let the full-corpus run answer this question without materializing every possible armor/monster pairing. Joshua's data file normalizes 102 em dashes to pairs of hyphens. The full Statice export preserves the source strings through JSON Unicode escapes.

## Represent the whole ontology in Statice

A full import needs to distinguish a fact such as “this property blocks that attack” from an integer, a false Boolean, and a statement whose object is explicitly absent. Treating them all as printed strings would lose the distinction. The [bulk schema and importer](../../scripts/bulk-import-cartulary-statice.lisp) gives every assertion an entity-valued subject. An entity-valued object also points to a real NH-NODE. For literals, the value kind selects the text, integer or Boolean field. Status records whether the source fact has been retracted.

The live Browser query by fact ID returned the same red-mail assertion shown earlier. Its SUBJECT and TARGET fields now display NH-NODE handles. The source ordinal, 8125, identifies the assertion in the pinned input. Compare its ID with the first `GRANTS-INTRINSIC` reference returned for the mail by the full Joshua query.

![Statice Browser shows an active grants-intrinsic assertion with separate NH-NODE handles for its subject and target.](../assets/genera-screenshots/statice-bulk-typed-armor-assertion.png)

*Runtime observation, Statice 466 after full guest readback. The same assertion that connects two strings in the small fixture connects two persistent entities in this schema. Symbolics and the respective rights holders. Published for research under 17 U.S.C. § 107, without endorsement. The PNG is excluded from repository-wide licenses.* [Image-specific review](../screenshot-publication-rights-review.md#typed-nethack-relationship-in-statice-browser)

NH-RECORD holds source anchors, schema cards, predicate definitions, justification records and continuation fragments. Every original input record has an ordinal and a canonical JSON representation. Strings longer than 700 characters in the JSON, text, anchor-list and properties fields have numbered continuations. Unicode escapes preserve the original JSON string values. This representation makes it possible to follow entity handles in a Statice query and independently reconstruct the input records in source order.

To prepare a Cartulary JSONL export on the host, run the [shard generator](../../scripts/bulk-export-cartulary-statice.py) and expose its output directory to the guest. The pinned export projects to 1,764 NH-NODE rows, 36,201 NH-ASSERTION rows and 56,216 NH-RECORD rows. The last count includes 18,335 continuation fragments. There is also one import-state record. The loader commits its progress marker in the same transaction as the corresponding data rows.

```sh
python3 scripts/bulk-export-cartulary-statice.py graph.jsonl guest-share/
```

In session `nh-world-live`, generation 1, Statice 466 committed all 94,181 data rows and wrote `nethack-532-native.dump` with DUMP-DATABASE. The additional import-state entity accounts for the 94,182 entity declarations. Its 94,184 relation-data forms also include two schema metadata records. The 66,694,051-byte native dump has SHA-256 `6c052783f81fba976adb57b82295c2e289b7ec7815a41166cb7e7209b13a710c`. The [independent dump reader](../../scripts/verify-nh-bulk-dump.py) reconstructed all 75,846 original JSON records in order, joined all 18,335 continuations, and checked the identity of every subject and each of the 10,065 entity-valued objects, including retracted relationships. A second verification inside the running guest read all 94,181 data rows through the Statice accessors and dereferenced each typed endpoint. Its final snapshot digest matched the source. The external comparison checks JSON values and source ordinals, independent of the original JSON whitespace.

To repeat the guest export, use a fresh database, load the bulk importer and evaluate the forms below. A stopped importer can resume with the same manifest and `:resume t`. The [optional packed transport](../../scripts/bulk-pack-cartulary-statice.py) and [guest decoder](../../scripts/bulk-read-packed-statice.lisp) reduce file-service traffic during large imports.

```lisp
(statice-user::bulk-import #p"STATICE-INPUT:>cartulary"
                          #p"DIS-EMB-HOST:/work/bulk-manifest.lisp")
(statice-model::dump-database #p"STATICE-INPUT:>cartulary"
                              #p"DIS-EMB-HOST:/work/nethack-532-native.dump")
```

The locally delivered gzip copy is 4,647,132 bytes (SHA-256 `dc0267f32d114ea524bc0f35a26ec773382f02a8d6cdcc4ca15eecae487e6643`). Decompress that copy before giving it to Genera. To use the uncompressed dump, call RESTORE-DATABASE with a fresh DBFS pathname and the dump pathname, then load the bulk schema for the functional interface. The focused dragon dump above has the separate cold-restore and byte-identical guest readback witness.

A second [exporter](../../scripts/export-cartulary-statice.py) writes the logical dump syntax directly on the host. Its schema represents predicates, source anchors, entities and facts as distinct Statice types. It retains duplicate display names by keying entities on their qualified IDs. It also groups repeated anchor sets, and inlines the snapshot’s one-to-one source justifications on their facts. The compact projection converts 113 em dashes to pairs of hyphens across 95 records. Its full 17,728,351-byte dump has SHA-256 `eb143fef14bbc302e80c885cb8221404d1e815759b7b5d46566dbdda2d3a024e`.

On 466, the target Lisp world must already contain the package named by a dumped symbol. The compact projection stores its schema name in package NH-GRAPH. A fresh target without that package stopped while reading the schema metadata. After the compact schema created NH-GRAPH, stock RESTORE-DATABASE loaded the 450,833-byte compact sample into a fresh DBFS database. Its census matched all 18 expected counts, including 30 concepts and 308 facts. The full compact export has host-side validation. The full guest-emitted export above has separate in-guest and host checks.
