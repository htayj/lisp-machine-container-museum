---
type: Artifact Analysis
title: Statice 2.0 dictionary and release 466 programming interface
description: A source-anchored concordance of all 83 Statice dictionary names, including package identity, call grammar, values, conditions, and extension hooks.
tags: [genera, statice, lisp, compatibility]
timestamp: 2026-12-07T13:26:20-05:00
---

# Statice 2.0 dictionary and release 466 programming interface

All 83 names in the selected Statice 2.0 programming census have corresponding definitions in the readable release 466 media. Two are a special variable and a Dynamic Windows presentation type. The remaining 81 are functions, generics, or macros. A source-compatible caller needs to account for the default change on five index calls, the source return value of `make-database`, and several keywords omitted by documentation or displayed arglists.

## Compatibility status

The concordance covers source-level call compatibility for the selected dictionary census. We reserve claims about live dispatch, compiled-body equivalence, and unexercised DBFS paths for the runtime checks below.

[Statice dossier](../statice-persistent-object-and-database-environment.md) · [System reconstruction contract](statice-persistent-object-system-reimplementation-specification.md)

## Profile and notation

**D** is the Statice 2.0 documentation distributed as Sage files. Record references are one-based positions in each decoded SAB index. **S** is the readable source distributed with Statice 466, Runtime 466.1, and Browser 466. **C** is compiled media checked for exact printable names. It corroborates symbol presence in the relevant module and leaves compiled lambda lists, method bodies, dispatch and loaded bindings open. Runtime patch 466.1 changes record opening and its diagnostics, leaving the table signatures in the base sources (patch source lines 82–107 onward). This study used static inspection. The callable interface tables describe S, with D positions and material differences for comparison. The [evidence ledger](#evidence-ledger) expands the abbreviations and pins file generations and bytes.

A table signature omits the operator name and outer parentheses. A bare parameter after `&optional` or `&key` defaults to `nil`. Defaults for macros describe the forms supplied by expansion. The `&environment` parameters on two macros belong to the expander. **F** is an ordinary function (including the listed inline function), **M** a macro, **G** a generic, **V** a special variable, and **P** a presentation type. D's “special form” entries here are macros in S. Schema inspection uses Symbolics Flavors generics and the public type-handler hooks use CLOS generics.

## Packages and load surfaces

- The default prefix in the tables is `statice:`. Pkg lines 350–432 declare these exports. `statice-model:` and `statice:` name the same symbols for `delete-entity`, `terminate-database`, `with-current-database`, `with-transaction`, and `*restart-testing*` via import and export at Pkg 459–473. `statice-model::*current-database*` is the special read by `statice:current-database`. The other names in the tables have the displayed public package.
- The shadow list at Pkg 350–355 gives `with-database`, `open-database`, `make-index`, `delete-index`, `make-entity` and `do-text-lines` distinct symbols from their model-layer counterparts. For example, the model open accepts `&key create-p flavor (if-exists :error)`, the model constructor accepts `domain-handle &key cluster`, and the model index constructor accepts attribute handles and `:unique-p` and `:case-sensitive`. The function-level interfaces below accept different arguments. Model handler generics such as `statice-model::read-value` also have distinct symbols and different arguments from the public `statice-type:` hooks (Def 956–1182).
- D uses `dbfs::set-buffer-replacement-parameters`. Pkg 87–133 exports that same symbol, allowing `dbfs:set-buffer-replacement-parameters` in 466. `s-u` is a nickname for `statice-user`, a convenience package that uses Statice. Pkg 494–506 gives the presentation type its own export through `statice-utilities`. Pkg 309–345 imports and re-exports record word access and the null sentinel through `statice-type`; these aliases support the handler methods.
- Runtime declares the DBFS kernel/client, storage, model, function layer and presentation utility (RT 72–155). The full Statice system requires Runtime and adds the development macros and Browser (Sys 55–81). The Browser declaration contributes `view-entity` (BrSys 55–62). Compilation or source evaluation of an application using the development macros requires those expanders. Package export declarations alone establish reader visibility.

## Definitions, database lifetime, and transaction failures

| Name | Kind | Release 466 call | Primary value, effects, or conditions | D · S |
| --- | --- | --- | --- | --- |
| `define-schema` | M | `schema-name entity-types` | Registers the literal name and list of type symbols at compile, load, and evaluation time. The registration helper ends with `nil`, increments schema-table version, and records reverse dependencies. Quoted input is accepted with a warning. Invalid names or list elements fail expansion. | A3 · Defn 57–77, FL 451–461 |
| `define-entity-type` | M | `type-name parent-types function-clauses &rest options` | Generates the type, application-specific constructor/accessors and metadata. The expansion registers the template entity-type descriptor as its final form. Bad parent syntax, reserved names and unknown options fail expansion. Use the definition for its registration effects. | A4 · Defn 82–616 |
| `make-database` | F | `pathname schema-name &key databases (if-exists :error)` | S returns `t` after success and `nil` if an existing file is declined with `nil`; D's opening description promises a database object. `:databases` is accepted and ignored. `:create` replaces an existing file; missing schema or a DBFS condition can fail the operation, including `dbfs:file-already-exists` for the default existing-file policy. The file is opened for creation before all template validation. | A5 · FL 1108–1119, 1214–1286, EP 2952–2992 |
| `open-database` | F | `pathname &optional ok-if-not-found` | Returns a functional database object, reusing the model opening where available and refreshing the schema mapping if needed. `ok-if-not-found` permits missing mapped domains, relations and attributes. A missing file still fails. A missing template produces `schema-not-loaded` on initialization. Model open exposes a retry restart. | A22 · FL 1028–1101, EP 2874–2948 |
| `with-database` | M | `(variable pathname) &body body` | Evaluates the pathname, binds the lexical variable to the opened database and dynamically makes it current. Preserves body values and restores the previous binding on exit. The expansion has no termination step. | A7 · AM 55–58 |
| `with-current-database` | M | `(database) &body body` | Dynamically binds the current database to the evaluated expression, preserves body values and restores the old binding on exit. | A23 · EP 2994–2996 |
| `current-database` | F | `()` | Inline reader returning the current object or `nil`. | B12 · FL 422–423 |
| `terminate-database` | F | `pathname` | Resolves the DBFS file ID. Returns `t` when it removes the active opening from both registries, marks it terminated, and clears known handles. Returns `nil` when no active opening matches. Later operations on the invalidated database can signal `database-terminated`. | B10 · EP 3009–3030, U 200–478 |
| `with-transaction` | M | `option-list &body body`, where options are `&key (automatic-retry 'dbfs:restartable-transaction-abort)` | Evaluates under the DBFS transaction and preserves all body values on successful commit. The outer transaction retries matching condition types, signals a nonmatching abort, and can signal `dbfs:transaction-retry-limit-exceeded`. Use `nil` to disable automatic retry. The model wrapper accepts only its own keyword grammar. | A8 · AM 60–64, EP 2807–2821, CL 585–639 |
| `with-cluster` | M | `(cluster-spec) &environment env &body body` | Evaluates the spec once. `:new` requests fresh clustering, `:none` disables it, and a model handle selects its cluster. Other specs signal an error. Preserves body values. | A6 · FL 600–609 |
| `*restart-testing*` | V | Initial value `nil`; dynamic binding | Enables synthetic restartable aborts at successively later model entry checks. The query walker distinguishes `:all` (allow testing in every callback) from `:some` (first callback); other non-nil values enter testing checks but do not propagate into those callbacks. The retry context can rerun application code. | B11 · Def 63, U 478–490, Q 254–280 |

The function-level transaction guard checks for an active transaction and translates model uniqueness failures into function-level conditions. Calls that ask the guard for a database first check for a non-nil current or supplied database and can signal `no-current-database`. Cached reads have separate paths and may use a cached value or open a transaction themselves. Use transaction scope for the unconditionally guarded paths. See FL 425–449 and the guard call sites in the tables.

## Entity access, mutation, and queries

| Name | Kind | Release 466 call | Primary value, effects, or conditions | D · S |
| --- | --- | --- | --- | --- |
| `make-entity` | F | `type-name &rest keywords-and-values` | Returns the entity handle. Type-specific keywords feed persistent attributes and instance initialization; omitted persistent values can use attribute init functions. Invalid type, unrecognized/non-keyword initarg, non-list set initializer and uniqueness violations can fail construction. | B5 · FL 1424–1612 |
| `delete-entity` | F | `entity-handle &optional (database statice-model::*current-database*)` | Returns `t`, including when there is no corresponding record. Checks reference integrity before deleting; a reference protected by `:no-nulls` can prevent deletion. Database defaults to the dynamic current database. | A10 · EP 128–231 |
| `attribute-value` | F | `entity-handle attribute &key into force-refresh` | Single value and a non-null flag, or a list for a set-valued relation path. The flag distinguishes stored Lisp `nil` from database null. `:into` accepts a string and is rejected on the uncached set path. `:force-refresh` bypasses validation-based reuse on the refresh branch; already bound read-only and same-transaction caches have earlier branches. Can signal `wrong-type-entity` or `no-function-named`. D omits `:force-refresh`. | B1 · FL 633–718 |
| `attribute-value-null-p` | F | `entity-handle attribute &key force-refresh` | One null-test result. Uncached set-valued relation path yields `nil`; the scalar path tests the stored flag. Can signal `wrong-type-entity`. Both the dictionary and source display declaration omit `:force-refresh`. | B4 · FL 724–779 |
| `set-attribute-value-to-null` | F | `entity-handle attribute` | Returns `t` after nulling and notifying the attribute-change hook. Requires a registered forward accessor symbol; rejects inverse, set-valued, read-only and no-nulls attributes. | B2 · FL 2371–2400 |
| `inverse-attribute-value` | F | `entity-type attribute value &key (exact t)` | On a unique attribute returns the first match or `nil`; otherwise returns a list of matches accumulated in reverse callback order. Uses `equal` when exact and `string-equal` otherwise. Inherits dynamic query validation. | B3 · FL 1933–1951 |
| `add-to-set` | M | `set-valued-function-call value` | Expands a literal accessor form `(accessor entity-form)`; validates accessor/set/writability at expansion. Inserts a tuple or updates the inverse relation link, then invalidates affected caches. Uniqueness can fail. Final cache-dependent expression supplies the result. | A11 · FL 2122–2182, 2098–2120 |
| `delete-from-set` | M | `set-valued-function-call value` | Same expansion checks. Deletes the matching tuple or clears the inverse-relation link. The missing binary tuple signals `entity-not-found-in-set`. Final cache-dependent expression supplies the result. | A12 · FL 2253–2313, 2098–2120 |
| `add-to-set*` | F | `entity-handle attribute value` | Resolves the attribute dynamically, checks the entity type, inserts or links, and calls `attribute-changed`. Source dispatch selects the relation implementation directly. It lacks the literal macro's expansion-time set/read-only checks. | B6 · FL 2185–2239 |
| `delete-from-set*` | F | `entity-handle attribute value` | Dynamic companion with `wrong-type-entity` and the same missing-binary-tuple condition. Can clear the inverse relation link. Calls `attribute-changed`; the final refresh is conditional. | B7 · FL 2315–2368 |
| `for-each` | M | `clauses &body body &environment env` | Compiles a binding/query form; the body runs per matching binding. Unknown or duplicate bindings and malformed clauses fail expansion. See grammar below. Iteration results are driven by the generated traversal, with explicit nonlocal exit available from the body. | A9 · FE 121 onward |
| `for-each*` | F | `function entity-type &key where order-by count (database (current-database))` | Calls the one-argument function for each matching handle; callback values are discarded by iteration. Returns the underlying traversal result. The source default reads the same special named directly by D. | B8 · FL 1961–1973, 1983–2096, Q 239–327 |
| `count-entities*` | F | `entity-type &key where (database (current-database))` | Returns the integer number of matches. Uses an appropriate set, index, or scan. Unknown types or incompatible criteria can signal errors. | B9 · FL 1975–2073, Q 2168 onward |

The dynamic set-mutation functions return `nil` or the final inverse-cache refresh result. The literal macros return the final generated refresh result if present, otherwise the result of `attribute-changed` (default method returns `nil`). Refresh can carry a secondary value on scalar paths. A caller should use the mutation and conditions as the contract. The dynamic attribute readers can accept a slot/accessor name or a forward attribute descriptor. `set-attribute-value-to-null` resolves the exact registered accessor property. FL 605–632, 633–779, 2098–2400.

`for-each` takes one or more leading `(var type-name)` or `(var (set-accessor entity-form))` bindings followed by query clauses. The old flattened first binding warns and is normalized. `(:where predicate)` takes a criterion or a conjunction headed by `and` or legacy `:and`; `(:order-by accessor-call direction ...)` takes alternating accessor calls and directions; `(:database form)` supplies a database and `(:count form)` a limit. Omission uses the current database and leaves the result count uncapped. A predicate may use a binary comparison, unary `null`, or `typep`. The compiler normalizes recognized reversed operators, resolves accessor calls against declared variables, and requires `(:any (accessor var))` for an ordinary criterion on a set-valued accessor. Directions are the symbols `statice:ascending` and `statice:descending`. A variable bound by a set accessor can itself appear in the ordering clause. The dynamic interface accepts a criterion triple `(attribute operator value)`, a list of triples, or a conjunction in analogous list syntax. Dynamic sort specs are pairs of attribute and direction. The dynamic wrapper rejects criteria or ordering that require incompatible relations. For scan, RID-array and sorted single-relation iteration, the count check follows a matching callback. Consequently a supplied zero can still visit one match on those paths. FE 121–687, FL 1983–2096 and Q 337–389, 549–599, 1789–1813.

## Index operations

These functions use registered forward accessor names and a current database in a transaction. Group indexes and B-tree indexes have different model operations. Group creation rejects duplicate group indexes and deletion rejects a missing group index (O 2155–2251). B-tree creation checks type indexability, duplicate keys under a unique index, and an existing definition (`statice-model:index-already-exists`). Deletion can signal `statice-model:index-not-found` (EP 2263–2420). Matching the dictionary's documented `:exact t` on release 466 requires supplying the keyword explicitly on the five affected calls below.

| Name | Kind | Release 466 call | Primary value, effects, or conditions | D · S |
| --- | --- | --- | --- | --- |
| `make-index` | F | `function-name &key index-average-size` | Creates forward group index, returns `t`. Omitted/nil average uses model default 5. Accepts set-valued functions and scalar binary-relation functions. | A13 · FL 2401–2426 |
| `delete-index` | F | `function-name` | Deletes forward group index, returns `t`. | A16 · FL 2427–2434 |
| `index-exists` | F | `function-name` | Group-index flag plus the field's non-null flag on a metadata match. | A19 · FL 2435–2446 |
| `make-inverse-index` | F | `function-name &key inverse-index-average-size (unique nil unique-arg-supplied-p) exact silent` | Returns `t`. Omitted `:unique` inherits the attribute's uniqueness. An explicit disagreement warns unless `:silent`; D omits `:silent`. Non-entity attributes take the B-tree path; supported entity-valued attributes take the group path (average defaults to 5). Explicit exact is checked against string-, symbol-, or character-like types. | A14 · FL 2447–2479, 2771–2785 |
| `delete-inverse-index` | F | `function-name &key exact` | Returns `t`; deletes the case-matched B-tree or the applicable group index. Explicit exact is type-checked as above. D also has a bare `:exact` in this entry. | A17 · FL 2480–2499 |
| `inverse-index-exists` | F | `function-name &key exact` | Non-entity branch returns `t`/ `nil` for a matching index. Entity group branch can return the stored flag and the non-null flag. | A20 · FL 2500–2534 |
| `make-multiple-index` | F | `list-of-function-names &key unique exact` | Returns `t`; creates a B-tree on the ordered attribute handles. Rejects incompatible relation layouts and invalid or duplicate attribute specifications. | A15 · FL 2553–2561, 2535–2552, EP 2263–2288 |
| `delete-multiple-index` | F | `list-of-function-names &key exact` | Returns `t`; deletion matches ordered handles and case flag. | A18 · FL 2562–2569, EP 2394–2419 |
| `multiple-index-exists` | F | `list-of-function-names &key exact` | Returns `t`/ `nil`; source checks length and membership plus the case flag. The predicate can match a permutation that deletion would reject. | A21 · FL 2570–2598, EP 2402–2405 |

## Array and text access

| Name | Kind | Release 466 call | Primary value, effects, or conditions | D · S |
| --- | --- | --- | --- | --- |
| `attribute-value-length` | F | `entity-handle attribute` | Returns length and a non-null flag on a matching scalar array/string tuple. Can yield `nil` on no tuple; rejects set attributes and incompatible storage types. | E8 · FL 1914–1931, EP 852–871 |
| `attribute-value-array-portion` | F | `entity-handle attribute from-start from-end into-array into-start &key force-refresh` | Uncached path reads the half-open source range and returns the destination and non-null flag, or two nils for null. Rejects reversed ranges and insufficient destination space. Cached branch returns the cached value and flag or calls the ordinary attribute reader with `:into into-array`; it does not use the slice offsets. The dictionary and display arglist omit `:force-refresh`. | E9 · FL 787–866, EP 813–850 |
| `set-attribute-value-array-portion` | F | `entity-handle attribute start end from from-start` | Writes the half-open destination range from the given source position. Rejects read-only, wrong entity type, set or incompatible storage paths. On an existing cache array it copies the same segment and finishes with the true cache flag. Otherwise the final conditional yields `nil`. | E10 · FL 869–887, 833–866, EP 874–894 |
| `do-text-lines` | M | `(var string-valued-function-call &key (delimiter #\Return) (create-function #'default-string-create-function)) &body body` | Expands a literal scalar accessor form and binds `var` for each substring. Null storage has no visits. The string handler can emit empty strings for delimiters. Wrong attribute shape fails expansion; wrong storage type fails the model call. | E6 · FL 1867–1890, 1863–1865, EP 751–789, DT 755–851 |
| `do-text-lines*` | F | `function entity-handle attribute &key (delimiter #\Return) (create-function #'default-string-create-function)` | Calls the one-argument function for each substring. Creator takes length and a thin-string flag; default allocates a string with the corresponding element type. Rejects sets, wrong entity type and non-string storage. Callback results are ignored. | E7 · FL 1891–1912, 1863–1865, EP 768–789 |

## Schema inspection data model

Template objects describe definitions in the Lisp environment. Real objects describe the database metadata read in a transaction. The same Flavors generic names accept the corresponding inspected descriptors. The attribute generics are defined on forward attribute descriptors. Except where specified, these readers return one datum, with `nil` possible for absent slot values. Their slot-level behavior is in FL 116–278, 357–380, 2803–2854 and the real metadata population is in US 92 onward.

| Name | Kind | Release 466 call | Primary value or condition | D · S |
| --- | --- | --- | --- | --- |
| `get-real-schema` | F | `pathname` | Reconstructs and returns a real-schema descriptor from the database, using a model opening and transaction. Opening and metadata access can fail. | T17 · US 65–80 |
| `get-real-schema-name` | F | `pathname` | Stored schema-name symbol from the metadata relation; traversal without a matching row yields `nil`. | T16 · US 82–94 |
| `get-template-schema` | F | `schema-name` | Template-schema descriptor registered on a symbol; undefined name signals an error. | T18 · FL 2856–2861 |
| `get-template-entity-type` | F | `entity-type-name` | Template entity-type descriptor registered on a symbol; undefined name signals an error. | T19 · FL 2863–2867 |
| `schema-name` | G | `schema` | Schema name symbol. | T20 · FL 62, 116–121 |
| `schema-types` | G | `schema` | List of types. Template resolves its name list through current symbol properties; real returns its stored descriptors. | T21 · FL 60, 137–145, 2803 |
| `type-name` | G | `entity-type` | Type name symbol. | T22 · FL 68, 153–166 |
| `type-parent-names` | G | `entity-type &optional (just-entities nil)` | Parent symbols. A true optional argument filters to names bearing the Statice entity-type property; D only lists the required argument. | T23 · FL 66, 168–173 |
| `type-attributes` | G | `entity-type` | Forward descriptors from the type's function list. | T24 · FL 64, 2807 |
| `type-area-name` | G | `entity-type` | Storage area name. | T25 · FL 70, 153–166 |
| `type-set-exists` | G | `entity-type` | Domain set flag. | T26 · FL 72, 153–166 |
| `type-multiple-indexes` | G | `entity-type` | List of multiple-index descriptors. | T27 · FL 74, 153–166 |
| `attribute-name` | G | `attribute` | Short slot name. | T28 · FL 76, 2812 |
| `attribute-function-name` | G | `attribute` | Full accessor symbol. | T29 · FL 78, 2814 |
| `attribute-type` | G | `attribute` | Defining argument type resolved through its entity-type property. | T30 · FL 80, 2816 |
| `attribute-value-type` | G | `attribute` | Entity type descriptor for a functional-entity subtype, otherwise the stored value type specifier. | T31 · FL 82, 2819–2822 |
| `attribute-value-is-set` | G | `attribute` | Set-valued flag. | T32 · FL 84, 2824 |
| `attribute-unique` | G | `attribute` | Uniqueness flag. | T33 · FL 88, 2828 |
| `attribute-read-only` | G | `attribute` | Read-only flag. | T34 · FL 90, 2830 |
| `attribute-area-name` | G | `attribute` | Tuple storage area name. | T35 · FL 92, 2832 |
| `attribute-set-exists` | G | `attribute` | Relation set flag. | T36 · FL 94, 2834 |
| `attribute-index-exists` | G | `attribute` | Forward index flag in descriptor. | T37 · FL 96, 2836 |
| `attribute-index-average-size` | G | `attribute` | Forward index sizing hint. | T38 · FL 98, 2838 |
| `attribute-inverse-index-exists` | G | `attribute` | Inverse index flag in descriptor. | T39 · FL 100, 2840 |
| `attribute-inverse-index-exact-exists` | G | `attribute` | Exact inverse index flag in descriptor. | T40 · FL 102, 2842 |
| `attribute-inverse-index-average-size` | G | `attribute` | Inverse index sizing hint. | T41 · FL 104, 2844 |
| `attribute-no-nulls` | G | `attribute` | Null prohibition flag. | T42 · FL 106, 2846 |
| `attribute-inverse-function-name` | G | `attribute` | Full inverse name found by scanning the argument type's functions for an inverse sharing the slot name; otherwise `nil`. | T43 · FL 108, 2848–2852 |
| `multiple-index-attribute-names` | G | `multiple-index` | Slot-name list from the descriptor. | T44 · FL 110, 2854 |
| `multiple-index-unique` | G | `multiple-index` | Uniqueness flag. | T45 · FL 114, 357–366 |
| `multiple-index-case-sensitive` | G | `multiple-index` | Case-sensitivity flag. | T46 · FL 112, 357–366 |

## Type-handler extension hooks

Names in this table are exported by `statice-type`. An addressor identifies the record in the caller's storage context. The fourth argument of a physical single-record hook, `n-words-or-bit-offset`, is the payload word count for a variable-format handler or the starting bit offset for a fixed-format handler. Each record triple in a two-record call follows the same rule. Result obligations in the table come from D's method contract and are qualified by the S dispatch paths described below. Application methods are responsible for their declared specialization and storage representation.

| Name | Kind | Release 466 call | Result or effect | D · S |
| --- | --- | --- | --- | --- |
| `statice-type:define-value-type` | M | `type-name &body clauses` | Registers a generated handler class or a named handler-finder function. A `:handler-finder` clause must stand alone. Non-symbol names and malformed handler clauses fail expansion. | X18 · DM 55–69 |
| `statice-type:define-handler-flavor` | M | `handler-name &body clauses` | Compatibility expander warns and delegates to `define-handler-class`. The resulting handler is a CLOS class. | X8 · DM 73–87 |
| `statice-type:encode-value` | G | `handler value` | External Lisp value to underlying storage type's Lisp value. Logical comparison uses that representation. Wrapper bypasses null and defaults to identity with the unspecialized logical handler. | X20 · Def 1150, DT 3266–3296 |
| `statice-type:decode-value` | G | `handler value` | Underlying Lisp representation to external value. Wrapper bypasses null and the default logical method is identity. | X21 · Def 1154, DT 3269–3284, 3298–3305 |
| `statice-type:read-value` | G | `handler addressor word-offset n-words-or-bit-offset` | Produces the represented Lisp value, with the null sentinel where the physical representation requires it. D requires treating the addressor as read-only for this hook. | X22 · Def 1163, DT 3036–3052, 3183–3189 |
| `statice-type:value-equal` | G | `handler value addressor word-offset n-words-or-bit-offset` | Boolean equality between Lisp and recorded value. The null sentinel compares equal only to stored null. | X23 · Def 1165, DT 3070–3088, 3198–3205 |
| `statice-type:size-of-value` | G | `handler value` | Payload size in record words. S's variable-format wrapper calls this hook and accounts for descriptor layout itself. Fixed-format allocation instead uses `fixed-space`. | X24 · Def 1161, DT 3013–3034, DM 130–137 |
| `statice-type:write-value` | G | `handler value addressor word-offset n-words-or-bit-offset` | Writes the prescribed record region or represents null where the handler owns that encoding. The generic declaration supplies no uniform return value; wrapper uses the storage effect. | X25 · Def 1174, DT 3053–3069, 3190–3197 |
| `statice-type:record-equal` | G | `handler addressor-1 word-offset-1 n-words-or-bit-offset-1 addressor-2 word-offset-2 n-words-or-bit-offset-2` | Boolean equality of two non-null records. D requires false when either is null. In S the fixed wrapper dispatches this hook; the variable wrapper checks descriptor/length/payload words itself. | X26 · Def 1168, DT 3089–3114, 3206–3213 |
| `statice-type:record-compare` | G | `handler addressor-1 word-offset-1 n-words-or-bit-offset-1 addressor-2 word-offset-2 n-words-or-bit-offset-2` | Comparable handler returns `:lessp`, `:equal` or `:greaterp` for record 1 versus record 2. Null follows all non-null values and equals another null for ordering. | X27 · Def 1180, DT 3138–3165, 3229–3238 |
| `statice-type:value-compare` | G | `handler value addressor word-offset n-words-or-bit-offset` | Same direction tags, comparing recorded value against the supplied Lisp value in that order. A null record yields `statice-type:*null-value*`. | X28 · Def 1177, DT 3119–3137, 3221–3228 |

Handler clauses select `(:format :logical)`, `(:format :fixed)` or `(:format :variable)`. Logical handlers require exactly one of `(:based-on type)` and `(:based-on-function function-name)`. Fixed handlers require `(:fixed-space bits alignment)`, where bits is a nonnegative integer and alignment is an integer from 0 through 31. The generated `fixed-space` method returns both values. Physical handlers reject underlying-type clauses. A `(:comparable-p boolean)` clause enables the comparison protocol when true. The alternative finder clause carries a function lambda list and body. No methods means the usual generic dispatch failure when a required path reaches a hook without an applicable method. Model wrappers handle some null cases themselves, including variable record comparison and equality. DM 55–151, Def 1146–1182, DT 3010–3355.

## Presentation and tuning

| Name | Kind | Release 466 call | Primary value, effects, or conditions | D · S |
| --- | --- | --- | --- | --- |
| `view-entity` | F | `stream pathname entity-handle &optional (setf-function #'statice::make-browser-attribute-value-setf) values` | Writes a presentation and its attributes, returning the final `fresh-line` result. Calls the two-argument edit-form producer for writable attributes. The optional values table may be supplied by the caller; otherwise the function allocates and releases one around rendering. D includes that operand, while the S display declaration elides it. | E4 · Br 916–968 |
| `statice-utilities:entity-named-by-string-attribute` | P | `(() &key pathname type attribute restrictions)` | No positional type parameters. Supply the database pathname, type symbol and scalar string attribute; restrictions default to nil and narrow completion. Its parser returns the primary result of Dynamic Windows completion as one value. Printer reads the naming attribute in database and transaction scope. The arguments are syntactically optional keys; the first three are needed by the completion path. | X2 · PT 57–177 |
| `dbfs:set-buffer-replacement-parameters` | F | `&key (page-pool-factor #-VLM 4 #+VLM 1/4) (page-pool-limit (* 1024 1024))` | Changes and returns the word allowance. Computes the ceiling of factor times the nonnegative difference between the machine-specific memory quantity and the supplied limit. D lists factor 0.25 and the same 1,048,576-word limit. | R2 · FC 304–336 |

## Other release 466 extension surfaces

- `define-entity-type` attribute specifications have the shape `(name type keyword value ...)`. The source accepts `:unique`, `:initform`, `:inverse`, `:inverse-exact`, `:index`, `:index-average-size`, `:cached`, `:suppress-attribute-changed`, `:inverse-index`, `:inverse-index-average-size`, `:inverse-index-exact`, `:inverse-cached`, `:cluster`, `:area`, `:attribute-set` (also `:function-set`), `:read-only`, `:foreign`, `:no-nulls`, `:accessor`, `:reader` and `:writer`. The type options are clauses headed by `:conc-name`, `:multiple-index`, `:multiple-index-exact`, `:area`, `:own-cluster`, `:type-set`, `:documentation`, `:constructor`, `:instance-variables`, `:default-initargs` and `:init-keywords`. The accessor prefix defaults to the type name followed by a hyphen. Both the type set and the attribute set default on, and `(statice:set-of value-type)` declares a set-valued attribute. D describes the old Flavor `:default-init-plist` option. The 466 macro accepts `:default-initargs` and `:init-keywords` and emits a CLOS class. The macro installs a constructor optimizer as well as the named constructor. Defn 89–300, 314–616.
- `statice:set-attribute-value` is exported and backs `setf` of `attribute-value`. The exported `attribute-changed` generic uses `progn` method combination, while `validate-cache` returns true when a method already made the cached value usable. `load-entity` and `update-transaction-tags` use `progn` combination. `change-version-number` and `versioned-entity-mixin` support tracking versions through the same hooks. These extension points affect calls in the census without adding dictionary rows. FL 497–537, 889–958 and VE 58–107.
- `statice-type:define-handler-class` is the direct successor to the obsolete Flavor spelling. Other exported protocol names include `fixed-space`, `value-null-p`, `size-of-key-from-record`, `size-of-key-from-value`, `write-key-from-record`, `write-key-from-value`, `next-value`, and handler metadata names. Declare the applicable methods for the operations the type must support. Record word primitives are shared with the storage layer through package imports. Pkg 309–345, DM 73–151, Def 956–1182.
- An application can abbreviate the string-named-entity presentation type, or install a `browser-presentation-type` property on an accessor symbol to choose the presentation used by `view-entity`. The view function's edit-form producer is another extension point. The utility and Browser call the Genera presentation substrate. PT 57–106, Br 916–968.

## Verification and open questions

The census selects A3–A23, B1–B12, T16–T46, E4/E6–E10, X2/X8/X18/X20–X28 and R2. Four word-access primitives described alongside the X entries support extensions and are outside the selected 83-name census. Starting with these record positions in the inert SAB decoder, read each index topic and its ARGLIST field. Normalize case and the DBFS colon spelling. Independently compare the resulting unique qualified names with the dossier's inventory and the table rows. For signatures, read the source defining form through its balanced lambda list, resolve package shadows and imports, and verify wrapper defaults against the callees. For compiled corroboration, compare length-prefixed printable symbol names in the paired VBIN files and retain their associations as observational evidence.

The static comparison found 83 matching dictionary identities and positions, 82 checked source lambda lists and one checked variable initialization. The 12 pinned compiled files together supply length-prefixed name witnesses for all 83. This test accepts a compiled reference as a name witness and does not establish an installed definition.

Normative language for the conformance checks uses MUST for evidence required to close a named runtime question. Each run MUST capture its result and condition paths.

- **TODO-RUNTIME-BINDINGS.** Compare public and model symbol identity and loaded function cells with just Runtime, then after loading the development macros and Browser. Inspect macro expansions and effective arglists, including the hidden `:force-refresh` keywords, `:silent`, and the optional values table.
- **TODO-RUNTIME-INDEX.** On a disposable DBFS database, compare omitted and explicit `:exact` on all six keyword-bearing index operations, including a reordered compound key. Capture multiple-value lists for existence predicates and the primary creation/opening values. Exercise both cached and uncached array ranges and the typed-null versus Lisp-`nil` case.
- **TODO-RUNTIME-ITERATION.** Use a non-persistent counter in a disposable transaction to distinguish outer retry, nested abort, and ordinary completion, including body multiple values. Exercise the text splitter with leading, consecutive, final and absent delimiters in both string representations, and verify count bounds for scan, sorted and index-backed iteration.
- **TODO-RUNTIME-HANDLERS.** Register a logical codec and fixed and variable physical handlers using synthetic values. Count hook calls for null, equality, ordering and variable record equality. This distinguishes an advertised hook from a path the model wrapper handles internally.

## Evidence ledger

Paths are relative to the Statice directory on the licensed media. Line numbers count physical source lines from 1, including page-break lines and leading formatting controls. SHA-256 values are over the original on-media bytes. The SAB reader is the repository's [inert Genera Help extractor](../../scripts/extract-genera-help.py), SHA-256 `e59440906a0092afe28ca514be9e7afdf6c21ca1009b765a710f0a4121f13a74`. Verified 2026-12-07.

| ID | File generation | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| A | `documentation/operators-a.sab.~51~` | 105,587 | `8f8c3a696eb6404ae0e59b75b854d07a78c4004427b37bc3e1e6ac073f5fd99a` |
| B | `documentation/operators-b.sab.~18~` | 23,443 | `7abdf20b33db135feb5e70211a11378fb7550f61541102771fc537aaf24b7310` |
| T | `documentation/topics-b.sab.~32~` | 71,487 | `03cc169e86830f39c2534b606379de07a8162fe55bdf09747e033746e9c6838f` |
| E | `documentation/topics-e.sab.~16~` | 38,043 | `f40e61c022e05cfb33b1292e87a6f7b5a51f7bf13ef36398d17be795ae26c8dc` |
| X | `documentation/extensible-types.sab.~30~` | 86,977 | `201b752b991a506ffa9c2adcabc7d580499365ad87c04a97157bf162565ba17c` |
| R | `documentation/buffer-rpl.sab.~2~` | 4,583 | `352d4392b8a8dee7207fadc9d0400faa3e6ae5ff4264ffc8efd3062ccce3dda6` |
| Pkg | `statice-packages.lisp.~45~` | 21,790 | `759540c96712ac516c465e25b6485cd687f11d1d406ed957ba2c5d4450d4f036` |
| RT | `runtime-sysdcl.lisp.~17~` | 5,895 | `140412218e60d99d3a47bbd1b0c6757e13cbc3f9197c1e2dadf33542eaae6f7c` |
| Sys | `sysdcl.lisp.~111~` | 3,874 | `65f969bf20786e1c97bcedc2f275f61d5c49252d2dfab9b92573dbfe37c5a679` |
| BrSys | `browser-sysdcl.lisp.~5~` | 3,196 | `5146f0a9f93a2deb6718c74144d59e05b57daae1fd4255a35695d0836a81e512` |
| AM | `development/accessing-macros.lisp.~4~` | 8,531 | `45fe4b996cd616858d685d93949604010c2a3120588d8432b0dc470942b6397d` |
| Defn | `development/defining-forms.lisp.~15~` | 43,378 | `0fc0c26894a3c4d0ce1593d32db6a4d30498dc2699acb95a7b964b9e43513f58` |
| FE | `development/for-each.lisp.~4~` | 29,742 | `791153ebb1600fcbde56b21331899dad5f7dfe90286285bf609db3f6866d4306` |
| DM | `development/datatype-macros.lisp.~8~` | 6,982 | `5e26ab848cc899806001ac046cbc01f9ff9555f32b727f5fb378bd8f41d9d1ee` |
| Br | `development/browser.lisp.~41~` | 46,117 | `7fa700d6a1bbc212e7a7dd1dc2715c49482daca6d781fcf08475421f71fbbb7d` |
| Def | `model/defs.lisp.~145~` | 70,165 | `ae034e0e37fb29918ce655f0075f7c0ae5f3a29a1283d17e9d2f4c55dd6e8729` |
| EP | `model/entrypoints.lisp.~146~` | 136,771 | `99bf405f956fc616ebc3d32d024b1dbb44e58685940c303556ba0b98f39955ea` |
| FL | `model/function-level.lisp.~249~` | 124,535 | `ed3c03b729b3891651077b3c23a15fbe89c549924e6774c55d21b38c2ae06014` |
| US | `model/update-schema.lisp.~29~` | 53,046 | `8055eb4de60abddd3f15d324c444ccfe76eecbd9ccd17551ffcefa8c854599fe` |
| DT | `model/datatypes.lisp.~172~` | 200,858 | `43c15f32c80497fd2b31f282298c8380929b35c1c2014a1b36124a026baa23f0` |
| U | `model/utils.lisp.~61~` | 42,594 | `65a14b81d4cc40ff55139e780085eaedb9c16be666b812194a0e41b7d4fea0a0` |
| Q | `model/query.lisp.~47~` | 101,238 | `68744428c395aa2ae754dc46954d92dd989a63499ec204b0e9abeeea0fafdfda` |
| O | `model/other.lisp.~112~` | 105,256 | `670e41fa8365aa893da8fb550bc968ad89483a2c150f8d341803bd604663c702` |
| VE | `model/versioned-entity.lisp.~15~` | 13,215 | `33baee3f696e24bacbae4ff64a93ff670c77f25a5374ca1903d1cdb61e3a0f45` |
| PT | `utilities/presentation-types.lisp.~8~` | 10,013 | `e0876b74ac30c24fa3b85e24b5ab6968160f0638566a05d7b3f6ffe58619e4c7` |
| CL | `file/client.lisp.~543~` | 55,043 | `e5befd3d51071cf0f1c6f0c7e242bb2d67df2ce8f77f7039270d572577d3a827` |
| FC | `file/common.lisp.~432~` | 103,253 | `cf130015f843c4c41cb9a25d9e05e79c7841f55a0d9e821ef1429fd313ea434f` |
| S | `patch/statice-runtime-466/statice-runtime-466.patch-dir.~4~` | 4,870 | `fc9523eea87fe294bb80dc4409ae35ef6c962619735b7f3a19483eb344fe8ef1` |
| S | `patch/statice-runtime-466/statice-runtime-466-1.lisp.~1~` | 7,012 | `6ffb3a4622ffbe00230f261b2ca9603b4e76e3e08289534667b0940015b7af80` |
| C | `statice-packages.vbin.~6~` | 12,332 | `2e300b8c3a0f8eacc721e6a19bce0dee63302126cf387688ef3668e9fc4cee64` |
| C | `development/accessing-macros.vbin.~3~` | 5,710 | `084e84155425556fa86843250808fde89e96469cac09b8a433bc08da44f8a946` |
| C | `development/defining-forms.vbin.~3~` | 31,160 | `0c8e3f12d87fd27df23fa96ad4852760ad1a96bb03b2d5437e72f2516e061545` |
| C | `development/for-each.vbin.~3~` | 26,902 | `c5f38b55ea2dcbadaddb3fea1c6e5b10ba2f544bf691be7bb8a9efe67a59a8ca` |
| C | `development/datatype-macros.vbin.~3~` | 4,402 | `1b2792461ada8bc14341b0ce185612a911889c441b32d53b3aa3658b36ad4853` |
| C | `development/browser.vbin.~4~` | 67,788 | `193f9bed45e9d6b82c7feea9c51080601b788ba739ad5ead3c71537599cdf1c6` |
| C | `model/defs.vbin.~5~` | 87,628 | `300f92bf343001f630960bf9521aaa741ea2ece6d3849a87bb11d69151d947b9` |
| C | `model/entrypoints.vbin.~5~` | 89,710 | `9428388e033adcdc127faed196b7af1ea43b54285ef76e485b4543c02c2f07fe` |
| C | `model/function-level.vbin.~5~` | 84,772 | `ee32b0acf31c12b84206a7fab5912cfe0d21d24e27ecd53cbbd12542cf674f1d` |
| C | `model/update-schema.vbin.~5~` | 43,122 | `d1a5765b94f178283a9f69f0f374fc36424be021c8fd77b893a1293472da8931` |
| C | `utilities/presentation-types.vbin.~5~` | 10,250 | `29ba5e55aa9fc8607abc5bee9b48decba36e18f24989e47a9d5cc90f6eec1658` |
| C | `file/common.vbin.~5~` | 82,556 | `6a858015842ac4d9b36d39a305f56f67b59816e065ee3c8c38617af78970ef7f` |
