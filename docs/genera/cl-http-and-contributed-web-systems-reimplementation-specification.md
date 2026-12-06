---
type: Reimplementation Specification
title: CL-HTTP and contributed Web systems reimplementation specification
description: Open Genera contribution contracts for static HTTP service, client commands, configuration, cache variants, and the Web presentation, traversal, indexing, and editor libraries.
tags: [genera, cl-http, http, reimplementation, w3p, w4]
timestamp: 2026-12-06T11:06:00-05:00
---

# CL-HTTP and contributed Web systems reimplementation specification

## Reconstruction claim

A reconstruction can serve an authored document, dispatch the Base Client commands, and reproduce selected library operations from the readable Open Genera contribution. The historical user encounters three different interfaces: a Genera command processor, extensions to Zmacs, and HTML consumed by a separate client. Loading the server alone does not install the complete client. The preserved stock-world experiment measured availability before load. No served page, loaded contribution keymap, network exchange, or running proxy was observed in that experiment.

Compatibility here means the semantic behavior below for the identified source revisions and the separately identified stock-world startup observation. The specification reserves historical Lisp API coverage, byte-for-byte HTTP output, complete HTTP standard conformance, Lambda IR dump interchange, VBIN or world ABI, performance, browser rendering, and compatibility with an arbitrary patch overlay.

## Release profiles and evidence

**Normative language.** MUST denotes a required observable result in the named profile. SHOULD denotes a comparison practice. An open oracle supplies no historical pass result until measured.

| Profile or witness | Identity and use |
| --- | --- |
| S · contribution source | Highest numbered readable module revisions identified below, under `sys.sct/contributed/cl-http/`. Recomputed inventory of 531 files and 35,112,284 bytes. Sort relative names bytewise, hash each file, and hash the UTF-8 rows of path, size and lowercase SHA-256 separated by tabs and terminated by LF. Result `7d6ec65adfaf4cd42773bbd7816856633ecd3ed94608f0e836ad8276781790f0`. |
| P · patch history | Server 67.91, HTTP Base Client 48.11, HTTP Client Substrate 1.17, Proxy 3.0, W3P 7.1, W4 39.3, Lambda IR 21.0, Showable Procedures 36.3 and Btree 34.0 are separate series on the medium. A loaded-patch comparison must record each system version and the selected body. The nested 60.57 and 67.87a-pre source distributions are distinct inputs. |
| C · compiled artifact | `server/web-configuration.vbin.~6~`, 20,946 bytes, SHA-256 `10c4eb8bb0fdf4d0091cfc4f8d49d28fe53da77c204dc480f023e420507b5a06`. Presence establishes a deliverable. The relationship of its executable method to readable revision 39 is unverified. |
| R · stock world | Isolated Genera 8.5, `Genera-8-5.vlod`, 54,804,480 bytes, SHA-256 `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672`. Session `d49-cl-http-readonly-20260718` measured startup availability. Session `d49-private-http-20261206` generation 1 subsequently loaded the server through 67.91 from private release media. |
| M · release notes and protocol references | Open Genera Beta II release notes establish shipment. RFC 1945 and RFC 2068 supply contemporary vocabulary for versions and entities. |
| H · paper | Mallery's WWW94 paper explains the dynamic Lisp server design. Its date precedes these individually patched systems. |
| I · inference | The in-process stream, registry spy, fixed clock and authored fixture graph below are comparison devices. They need no historical peer or configured site. |

For reproduction, the dossier's artifact table binds portable source filenames to sizes and hashes. Its operation tables, installed W3P/W4 inventories, browser-control and bundled-example inventories are normative for membership at their stated grain. Requirements on operation order, failure, and dispatch in this specification qualify those inventories. The two public CADR trees have no D49 target. [Contribution artifacts and inventories](../cl-http-and-contributed-web-systems.md) · [Dossier coverage](../software-application-dossiers.md) · [Beta II release notes](https://www.bitsavers.org/pdf/symbolics/software/genera_8/Open_Genera_Beta_II_Release_Notes.pdf) · [WWW94 paper](https://archives.iw3c2.org/www1/PdfWWW94/jcma.pdf) · [RFC 1945](https://www.rfc-editor.org/rfc/rfc1945.txt) · [RFC 2068](https://www.rfc-editor.org/rfc/rfc2068.txt)

## Architecture and ownership

| Module | Owned state and boundary in S |
| --- | --- |
| CL-HTTP | Registered service, exported URL objects and translation methods, reusable server instances, request and log state. Depends on Showable Procedures and W3P. Loading definitions, registering exports, and enabling service are separately observable. |
| HTTP Client Substrate / Base Client | Substrate owns client transactions and persistent connections. Base Client adds Image Substrate, image display, S-expression browsing and three User commands. |
| Proxy | Consumes server and client substrate. Resource owns a list of cached representations, each with request headers, identifier, creation time and backing entity identifier. |
| W3P | Presentation-type registry, views, acceptance and rendering of form values. HTML controls are browser inputs. |
| W4 | Activity owns constraints, action, search method, queue and dynamic traversal context. Consumes the client substrate. A conditional method accepts a CLIM sheet as the report stream. |
| Lambda IR | A universe owns documents and tokenizers. A document context selects the universe, tokenizers and features. LambdaVista adapts index and query results to Web forms. |
| Showable Procedures / Btree | A defining family registers its index, generated commands and optional editor key. Btree owns ordered nodes in memory and their graph presentations. |

The Genera client uses CP commands and a Dynamic Windows accepting-values prompt. The editor integration targets ZWEI's standard command table. The server has no application frame or command loop of its own. W3P implements its own presentation protocol. [UI substrate evidence](../clim-use-across-lisp-machine-software.md) · [System declarations](../cl-http-and-contributed-web-systems.md#version-and-lineage)

## Service state, request order and failure

1. Keep the service-enabled flag independent of the URL table. The later Genera wrappers in `lispm/server/lispm.lisp.~405~`, lines 1627–1636, enable or disable the global HTTP service and return the requested port list, defaulting to the singleton 80. The enable wrapper ignores its listener argument. A second port list MUST address the same service.
2. Distinguish server-wide limits from per-connection state. Ordinary initialization sets a nominal limit of 20 and computes rejection headroom by adding the floor of one fifth of the configured limit, giving 24. A pre-initialization variable contains 25. The client defaults are HTTP/1.1, 999 requests, 60 seconds idle, and two retries with three seconds between retries. The client transaction timeout is 1,800 ticks at 60 Hz, or 30 seconds.
3. Bind the connection's stream and local port, clear leading whitespace on entry, and copy the request line out of the reusable buffer. Record the line and request time before dispatch. For an authored static export with auto-export disabled, soft-lookup the URL, obtain its translation, bind it to the server, and apply access control before invoking the GET document writer or HEAD header writer. An unresolved name with no controlling export raises document-not-found. A single local redirect may re-enter lookup with the new URL.
4. Inside the response, compute eligibility for persistence using completed requests **plus the one in progress**. If closing is forced, or the version is 0.9, decline. Version 1.0 requires explicit keep-alive. Version 1.1 allows persistence unless close was requested. In eligible cases the selected count must be strictly below the maximum (default 100). The parameter query returns two values, idle timeout (default 10 seconds) and remaining count (zero if forced closed).
5. At transaction end, the inspected method queries persistence with the count **before** incrementing it. Force output unless both persistence and immediately available input hold, then increment and return the saved decision. Thus advertised remaining capacity and loop continuation can differ at the boundary. A comparison MUST record both decisions. In the continuing branch log access, wait for data, then reset transaction fields before reading the next request. On idle expiry close with abort conditional on connection liveness and leave. In the terminal branch close before logging.
6. On a reportable condition, store its status, set the close flag if the condition requests closure, emit the status report and leave request dispatch through the server's catch. A URL parsing condition in this handler selects 400. EOF while reading the request line signals request-timeout. This source supplies no general rollback for an already-written response. A request log and bytes already sent are separate observations.

Source spans: `server/server.lisp.~755~`, lines 917–961, 1103–1174 and 1212–1286. Server and client defaults, exports, logging controls and caches are enumerated in the [operator inventory](../cl-http-and-contributed-web-systems.md#cl-http-server-architecture).

## Configuration, validation and recovery

The Genera form has 19 active preferences in seven categories. Generate controls for the selected prototype and applicable platform. Distinguish a browser-local Reset from submitting Configure. On submission, resolve recognized keys in query order, accept each using its W3P type, and accumulate the successful preference/value pairs in that order. Ignore keys outside the recognized prototype. W3P signals a typed input condition for invalid typed input. [Exact fields](../cl-http-and-contributed-web-systems.md#browser-configuration) · [Installed presentation types](../cl-http-and-contributed-web-systems.md#w3p-web-presentation-types)

For ordinary successful inputs the ordered effects are global service disable, server initialization, preference setters in vector order, refresh of bug-report and server mail addresses, current-log setup, dynamic logging off and file logging on, launch initialization, clearing and rebuilding standard URL exports, and service enable. Optional configuration-file output follows enable. The success response follows optional persistence. A persistence failure can therefore occur after the service is live. No rollback handler spans these effects.

Rejected configuration behavior and effective authorization remain unverified in the loaded release. The success sequence derives from the method in `server/web-configuration.lisp.~39~`, lines 292–329.

## Client, cache and library contracts

**Client dispatch.** For Show URL the default format is Standard. Headers selects header display, Raw selects raw display with optional start/end byte positions, Standard selects ordinary display, Options selects options and Trace selects tracing with Max Forwards default 5. Only Headers, Raw and Standard offer the version keyword in this command grammar (1.0 or 1.1, default the client setting). Put URL takes URL and pathname, selects file by default or a ZWEI buffer stream explicitly, and accepts a version. Delete URL defaults to confirmation; declining exits before the client operation. Credentials prompting uses its own DW window and returns username and password as two values. Password input disables history. Witness: `lispm/client/client.lisp.~7~`, lines 31–95.

**Cache variants.** In `proxy/cache.lisp.~6~`, lines 216–282, variant selection uses the resource's Vary specification. With no Vary select the first stored representation. For a field list select the first representation whose saved request values equal the corresponding incoming values for every named field. Wildcard Vary precludes a match. A soft miss returns NIL, a required miss signals an error, and a create miss allocates an identifier and backing entity identity, stores the request headers and creation date, prepends the representation, and returns it with true as a second value. A hit reuses the object. Removal deletes its backing entity then unlinks the object by identity. GET can consult this cache; HEAD has a separate relay path. Exercise this as an in-memory library with authored header records. Concurrent miss arbitration and on-disk recovery remain open.

**W3P.** A form field has a presentation type and view, a query identifier and a current value. Rendering uses type-appropriate HTML inputs. Submission invokes typed string acceptance. Implement the 39-type membership inventory and preserve a signaled `input-not-of-required-type` separately from a successful NIL. The default maximum text input width is 72. Form rendering and conversion can be tested independently.

**W4.** At walk entry bind the activity, retries, delay, timeout and resolution policy, establish depth zero and an empty parent stack, and clear the queue. Require the context and activity predicates before invoking the activity. Queue entries retain URL, depth, ancestry and state. Depth-first pushes on the front, breadth-first appends under the queue lock, and best-first inserts by the activity's comparison predicate. Do not infer tie order from the name. On unwind from the inner walk clear per-activity caches across the URL table and reset the activity property list. Compare with a fixed in-memory graph and an action that records labels. The named inventories contain 29 constraints, 11 actions and one active example activity. Witness: `w4/walker.lisp.~44~`, lines 1787–1830 and 1915–1956. [Constraints and actions](../cl-http-and-contributed-web-systems.md#w4-constraint-guided-web-walking)

**Lambda IR and LambdaVista.** The example creates a universe, registers tokenizer `tok`, and constructs its context. Explicitly added text documents carry name, pathname and URL. Add first, then tokenize and apply lexical features inside the duplicate-document catch. The example's lexical filter accepts tokens longer than two characters. Index-on-export defaults off and stemming is a separate extension. Query parsing builds the conjunction of positive terms and subtracts the union of minus-prefixed terms. It strips only the minus and discards empty terms after splitting. A leading plus survives in the positive token at this stage. Result extraction maps selected vector positions to existing documents and can filter by tags. Witness: `lambda-ir/examples/lambdavista.lisp.~65~`, lines 123–209. Dump format version 4 identifies a format family; its bit layout is reserved. [IR inventory and search form](../cl-http-and-contributed-web-systems.md#lambda-ir-and-lambdavista)

**Definition indexing.** Filing a definition uses Btree's ordering predicate for unequal names. Equal names take a separate collision branch. By default splice the replacement node into the old position, transfer links, depth, counts and heights, repair child backlinks and repair the parent's link when applicable. The collision callback in the inspected method receives existing node, incoming node, predicate, in that order. An invalid collision policy signals an error. Graph-from-parent on the root reports absence of a parent. Showable Procedures builds its Show and Document commands when defining the family. Subsequent defining forms feed the same index. Witnesses: `btree/btree/btree-mixin.lisp.~48~`, lines 228–275 and 1084–1124, and `spt/spt/showable-procedures.lisp.~163~`, lines 651–727.

**Bundled Web examples.** Preserve the source inventory's distinction between definition, conditional inclusion and active export. For example, the slide-show generator exists while its demonstration is inactive. LambdaVista's form has one string input of width 50, submits on Return, and supplies no explicit submit button. Browser-specific plug-in behavior, referenced missing assets and the aggregate configuration are outside the execution profile. [Normative example controls](../cl-http-and-contributed-web-systems.md#bundled-examples) · [Export-group inventory](../cl-http-and-contributed-web-systems.md#the-aggregate-export-file-is-executable-configuration)

## Effective input bindings

The table gives the complete contribution-owned dispatch overlay for S. The normative inherited Zmacs input tree is the Genera profile in the editor-family specification. CP name completion, numeric arguments, repeat, Help, browser keyboard navigation, presentation menus and unbound-input handling otherwise belong to the active substrate. No contribution-defined numeric or repeat policy, mode-specific prefix family, standalone menu accelerator, or alternate pane map appears in the source inventory. An input unclaimed by D49 continues through ordinary host dispatch. Installation in the standard comtab permits more local Zmacs bindings to shadow it. [Editor-family input trees](../eine-zwei-and-zmacs-editor-family-reimplementation-specification.md#complete-effective-input-and-gesture-trees) · [Normative direct command and gesture inventory](../cl-http-and-contributed-web-systems.md#complete-direct-genera-command-menu-and-gesture-inventory)

| Context and complete route | Terminal operation |
| --- | --- |
| CP User → Show URL / Delete URL / Put URL | The corresponding client command and argument branches above. No fixed command key. |
| CP User → Graph Binary Tree / Graph Binary Tree From Parent | Graph root / graph parent, respectively. |
| Zmacs standard → Hyper-Shift-W | Show WWW Procedures. The modifier-sensitive leaf is installed by the Genera conditional in `server/preliminary.lisp.~33~`, lines 89–92. |
| Zmacs → Meta-X → Show WWW Procedures | Same Show command. |
| Zmacs → Meta-X → Document Show WWW Procedures to buffer | Generate documentation into a buffer. No direct chord. |
| Definition presentation → left button | Edit the displayed definition. |
| Btree node presentation → right button | Two eligible translators build the two graph commands. Runtime order and chooser behavior remain open. |
| Browser → form, field, link, button | Dispatch in the browser according to the named field and example inventories. No D49 Genera key prefix participates. |

In the earlier Zmacs session, F12 reached the inherited Help dispatcher. The D49 Listener probe verified package and system absence. A capture of Help after loading Showable Procedures is still needed to establish its effective entries and shadowed bindings. [Zmacs Help observation](zmacs.md)

## Conformance tests and comparison procedure

For S use an in-process stream pair, disposable export table, recording service registry and test clock. The only document body required is the authored ASCII string `museum`. No fixture needs a listening socket. Capture calls, values including secondary values, stream entity bytes, condition and final state independently. Mask clock and generated IDs while preserving order and identity relationships. The rows below are source-derived acceptance tests awaiting execution against a loaded reference.

| Test | Input and distinguishing result |
| --- | --- |
| Service and static export | Register one exact text URL, perform GET and HEAD on it, then remove its export and repeat with no controlling export or auto-export. Expect successful body `museum`, successful headers with no entity, then document-not-found. Enable and disable with two different synthetic port lists; registry spy sees one global service and caller receives the respective lists. |
| Connection boundary | With maximum 2, prime completed count to 1. Compare 1.1 inside/outside decisions before increment: false/true. Repeat with close flag set: both false. At count zero, 0.9 always declines and 1.0 requires keep-alive. Record force-output, count increment, log, wait, reset and close independently. |
| Configuration order | Submit two ordinary typed preferences to recording setters with a mock registry and file sink. Assert the ordered effects above, and persistence after enable. |
| Client command grammar | Enumerate the five Show formats and assert exactly the applicable keywords and operations using recording callees. Decline Delete confirmation and expect zero calls. Inspect both Put source branches with an authored buffer/file and a memory sink. |
| Cache | Seed two representations differing on one Vary field. Equal unrelated headers must not select the wrong variant. Exercise matching, soft miss, create then match by identity, wildcard miss and removal. Record allocation count and secondary values. |
| W3P | Enumerate the 39 named types. Render a simple string and a finite choice in HTML; compare field name, input kind and default, then convert a valid integer and a nonnumeric label. Distinguish a typed error from successful NIL. |
| W4 | Feed a three-node graph from memory with depth and branch labels, record enqueue/pop and action traces for each search method, then force the action to exit early. Check ancestry, predicate gating, cleared property list and cache cleanup on both paths. |
| IR | Index two authored documents containing respectively “amber glass” and “amber stone”. Query `amber -stone` selects only the former. Inspect the intermediate constraint for `+amber` before token lookup. Check that exporting alone with defaults does not index a third document. |
| Definition tree | Insert three ordered keys then replace the middle key. Check lookup, in-order names, parent/child links and retained subtree sizes. Run a tracing collision callback and verify argument identities. Select the root for graph-from-parent and capture its diagnostic. |
| Exhaustive bindings | Snapshot the inherited effective maps and User commands before enabling each contribution. After loading, recursively enumerate all direct keys, modifier variants, every prefix and terminal leaf, Meta-X names, local mode overrides, menu accelerators and presentation translators by context. Diff against the overlay above. Check Help listing and key lookup, invocation with and without numeric argument, fallthrough on unclaimed chords, and candidate sets over a definition, node and blank space. Stub effectful command bodies. Preserve shadows and menu order as observations. |

## Runtime evidence, limitations and open oracles

**Completed R comparison.** The Listener in `d49-cl-http-readonly-20260718`, generation 1, performed non-loading package and system lookups. Ten principal packages and all nine systems were absent. The dossier records the two delivered actions, 1200 × 900 window, after-capture PNG SHA-256 `6f62b07d929313defd33bb76059528ec2e6b504a853710d4d8678b334a967167`, world/debugger/VLM/preload/responder/configuration hashes, toolchain, namespace isolation and shutdown. Confirmation was accepted and cleanup progressed before forced termination after the confirmed stall. World bytes were unchanged. Guest checkpoint and Save World remain unknown. [Execution record](../cl-http-and-contributed-web-systems.md#what-is-loaded-in-the-base-world) · [Capture hashes](../cl-http-and-contributed-web-systems.md#runtime-screenshot-status-and-exact-todo)

**Completed loaded-server comparison.** Two HTTP/1.1 GET requests returned status 200 and the same 34 authored bytes. The first access-log entry persisted. Logging the second request signalled an NFS write error. Disabling the service caused the next connection to be refused. The run ended in forced termination after confirmed cleanup stalled. [Inputs, receipts and final state](../cl-http-and-contributed-web-systems.md#serving-a-text-file-to-a-private-http-client)

- **TODO-RUNTIME-LOAD.** In a disposable world record the actual module and patch vector after loading only the dependencies for a selected benign fixture. Compare the memory-stream GET and HEAD traces with S. The loaded-server comparison below establishes the network GET and disable cases.
- **TODO-RUNTIME-CONFIG.** Compare a successful preference update against the ordered recording callbacks. Test rejection independently on one standalone W3P integer field with its typed acceptance method.
- **TODO-RUNTIME-BINDINGS.** Run the full enumeration above in the loaded world. Identify shadowed keys, Help exposure and the two graph translators' effective chooser order. A real loaded-state screenshot requires a separate image-specific review.
- **TODO-RUNTIME-LIBRARIES.** Compare cache hit/miss values, W4 queue traces, IR query results and Btree callbacks on the authored fixtures. Preserve differences between readable, compiled and patched implementations as separate profiles. Exact browser visuals, historical plug-ins, external CLIM integration and persistent-format interchange remain unverified.
