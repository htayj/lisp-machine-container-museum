---
type: Reimplementation Specification
title: Symbolics C, FORTRAN, and Pascal environments reimplementation specification
description: Release-bounded contracts for compiling, loading, and calling three Genera language products, with C execution-cache semantics, editor inventories, and separate runtime oracles.
tags: [genera, symbolics-c, fortran, pascal, compiler, zmacs, reimplementation]
timestamp: 2026-12-06T15:45:30-05:00
---

# Symbolics C, FORTRAN, and Pascal environments reimplementation specification

## Reconstruction claim

On stock Open Genera 8.5 with application media, the same Listener can compile a C function, a FORTRAN integer function, and a Pascal main program into three files, load all three into one world, and run them. The C and FORTRAN calls each deliver an integer to Lisp. The Pascal fixture writes an integer to its output stream and delivers NIL to Lisp. The FORTRAN 434 profile also covers explicit BLOCK DATA selection, per-run COMMON initialization for the authored named main, and independent numeric and character storage at equal offsets.

This specification covers the development systems C 440, FORTRAN 434, and Pascal 433. It also specifies source-visible C execution and invalidation rules, and identifies the documented editing and program-construction surfaces for all three. Historical source compatibility beyond the fixtures, compiled-file interchange, complete language grammars, exact debugger and editor behavior, pixel identity, and timing are out of scope. Normative language uses MUST for requirements of the identified profile. A source requirement can be tested against a reconstruction before it has been measured in the running historical world.

## Profiles and evidence

| Profile | What an implementation can claim | Witness |
| --- | --- | --- |
| Stock 8.5 base | Before enabling product media, the recorded lookup of C-SYSTEM, F77, and PASCAL yields three NILs. This checks package residence only. | R0 |
| Stock 8.5 development | The file, namespace, execution and output contracts of tests C1, F1 and P1 below. Select each product separately. The reference trace loaded them successively into one process. | R18 |
| Stock 8.5, FORTRAN 434 development | The named-main, COMMON, BLOCK DATA, failure, and scoped-address checks F2–F5 below. | RF |
| C runtime 438 source | The link, storage checkout, initialization and exit protocol below. C-PACKAGES is 436. | S-C |
| FORTRAN runtime/package 434 and Pascal runtime/package 434 | The distinct runtime dependencies and registrations below. A development installation adds the compiler and debugger modules. Runtime-only execution is a separate pending oracle. | S-F, S-P |
| Documented interaction | The named inventories below, with alternatives retained where witnesses disagree. Test a manual profile independently of the loaded product. | M |

**S** denotes readable system declarations or implementation source. Under licensed media root `sys.sct`, S-C comprises `c/c.lisp.~125~`, `c/c-runtime.lisp.~68~` and `c/runtime/vc/execute-interfaces.lisp.~4071~`. The last file is 37,353 bytes and hashes to SHA-256 `868ecca2755335e9351717ffe355721d240438d098f8d674bc1a6e1d4d75f4df`. S-F comprises `fortran/fortran.lisp.~67~` and `fortran/fortran-runtime.lisp.~11~`. S-P comprises `pascal/pascal.lisp.~57~` and `pascal/pascal-runtime.lisp.~9~`. The companion inventories their sizes and hashes. [Media identities](../symbolics-c-fortran-and-pascal-environments.md#preservation-inventory)

**B** denotes compiled artifacts. For example, FORTRAN's `language-mode.vbin.~2~` hashes to `a2de9924e644ac8cdbeefe4904c6de658fabce882d5e6e94430f5004d90f9fab` and Pascal's `language-mode.vbin.~1~` to `2440c4f8337d70226b5c6b2441ea45e5c4f980a4bbb7c1e676710f850d8d9fc8`. Module presence establishes a delivery boundary. It leaves key dispatch, return values and restart behavior open. **R0** is the isolated package probe in generation 1 of `d37-language-products-20260718`. **R18** is generation 18 of `roadmap-apps`. The earlier failed ASSQ probe supplies no file-mode evidence. [Base probe and provenance](../symbolics-c-fortran-and-pascal-environments.md#runtime-observation-and-screenshot-blocker)

**RF** identifies the private `fortran-common-20261206` session, generations 1
and 2, booted from stock 8.5 with application media and FORTRAN 434. RF used
only authored programs and a Lisp callback to measure the loaded binaries.
[FORTRAN 434 runtime provenance](#fortran-434-runtime-provenance)

**M** denotes the Genera 8.0 manuals for C 1.2, FORTRAN 6.1, and the Pascal book registered as 5.2. C 1.1 release notes are a separate witness. The Pascal units chapter describes the Release 6.0 facility. Those labels do not establish marketing-release equivalence to the 4xx systems. No contemporary paper is used to settle implementation behavior. **I** denotes a reconstruction choice or test design. The pinned System 46 and maintained LM-3 ZWEI mode files concern other language editing facilities. Their contents establish no product dependency for these three Genera systems. [Manuals and pinned comparison sources](../symbolics-c-fortran-and-pascal-environments.md#sources)

## Architecture, state model and load order

A source file has a language, a package, a pathname and its contents. A compilation request additionally identifies its input extent (definition, buffer, on-disk file or system) and its destination. File compilation reads the named file. A changed-definition command depends on editor/compiler records for the buffer. The file product, the callable definition installed in a package, and the initialized storage needed to run a main program have distinct lifetimes. Keep them observable separately. In R18, each explicit file load follows compilation. The trace does not establish which definitions might already be installed before that load.

The language front end supplies parsing, semantic translation and source information to Genera's compiler. SCT orders component loads. Package identity survives the transition to a Lisp-callable definition. C character case in the tested symbol is significant. FORTRAN's source folds case outside literals and Hollerith data. Pascal's program executor receives a symbol naming the main program. M describes development binaries with source/debug information and RTO binaries with less metadata. A file suffix alone cannot decide which capabilities are available. [Development and RTO configurations](../symbolics-c-fortran-and-pascal-environments.md#development-rto-and-run-time-configurations)

| Product | Required ordering and extension boundary from the declarations |
| --- | --- |
| C | Compiler Tools package/runtime and C packages precede runtime definitions and descriptor support. Runtime load interfaces precede execution interfaces. The runtime includes minimal lexer and syntax-editor runtime. The development system adds compiler machinery, editor, library headers and documentation. Library export definitions carry a minor-release recompilation warning concerning existing user binaries. |
| FORTRAN | Compiler Tools package, Compiler Tools runtime, FORTRAN package, package definitions, then runtime definitions. Load, library, I/O, format parsing and filesystem interfaces form a parallel group before runtime language mode and runtime system-construction support. Development adds Compiler Tools development/debugger support, definitions, language mode, representation and initialization before the parallel translation group. System construction, debugger protocol, command methods, intrinsic initialization and documentation follow that group. |
| Pascal | Reading the runtime declaration adds a Pascal file-type association only when the key is absent. Preserve an existing mapping. Compiler Tools package/runtime precede Pascal package, runtime definitions and the library/I/O group. Syntax-editor runtime precedes runtime language mode and runtime system support. Development brings in the Pascal editor, where lexer precedes grammar and both precede language and grammar-mode code. Types, variables and initialization precede the translation group. |

Treat parallel groups as dependency constraints. A reconstruction may load independent members serially. Exposing a package, recognizing a file type, compiling a file, loading its generated code and running the entry point MUST be distinguishable in tests. A missing package is sufficient to explain a reader failure on a qualified name before system load. An existing package alone says nothing about whether the entry point is defined.

## Execution contracts

### C program construction and storage lifetime

C file compilation takes the source and explicit output path in C1. The direct no-argument call in that test has no static data to initialize. For programs using globals, string literals or runtime I/O, M supplies the program-entry interface and S-C supplies its implementation. A named include search list, current file context, and set of files describe a development environment. Make C Main Program constructs link metadata for an entry point. Here linking collects Genera descriptors and storage initializers for a call tree.

For the source profile, implement the following transitions. Line numbers count records after translating the media's Lisp-machine newline byte to LF. They refer to the preserved execution-interfaces source.

1. **Link (556–581).** Require a defined function spec. Collect contributing descriptors, names to bind, array sizes and initializers. Replace the entry for that spec, assign a fresh tick, and clear its available-array list. An undefined spec signals an error before a replacement entry is installed.
2. **Invalidate (585–600).** Given a non-NIL changed descriptor, clear every entry containing it, including names, sizes, initializers, descriptors and pooled arrays. Set its tick to zero. A NIL descriptor leaves the cache alone.
3. **Check out (618–683).** Require a nonzero tick and membership of the current routine descriptor in the entry. Inspect those facts and remove one pooled set under interrupt exclusion. Snapshot names, sizes, initializers and tick together. Otherwise relink and retry lookup. Allocate zero-filled arrays for missing storage. On size mismatch report reuse failure and allocate a new array. The reused-array path explicitly clears sizes one and two. Its larger-array loop has a positive-count termination test that appears to exit before the copy on positive sizes. Preserve this discrepancy as a probe before promising all reused storage is cleared.
4. **Enter (688–776).** Dynamically bind the names to checked-out arrays and run global initializers before invoking the entry point. Construct C standard streams from explicit input/output/error-output or their Lisp defaults. Reset execution-local library state, including the temporary-name counter and tokenizer state. With NIL arguments call the entry with zero arguments. Otherwise supply the expanded argument sequence. The default temporary pathname is `SYS:C;TMP;`. Source accepts but ignores `:streams`, `:trap-underflow`, `:program-name`, `:stack-size`, `:save-environment` and `:reload` at this entry.
5. **Leave (606–614, 772–780).** On leaving the entry-call protection, visit the registered exit functions in list order. On unwinding the enclosing binding, offer the arrays back only if the current tick still equals the one checked out. Finally close files on the invocation's open-file list. A nonlocal exit before entry has a different set of active cleanup scopes. A cleanup callback that itself transfers control can interrupt the callback traversal. The source establishes nested unwind order, not success of every cleanup action after a secondary failure.

This tick check matters when two invocations overlap an incremental definition change. An old invocation may finish after a newly linked one. Its arrays MUST remain unavailable to the new entry. The source excludes interrupts during checkout and uses hash modification for updates. It supplies no portable host thread or lock ABI.

### FORTRAN routines, programs and data

For F1, compile a fixed-format INTEGER FUNCTION in FTN-USER, load the file
and invoke the exported zero-argument function. Preserve source columns in
the fixture. M documents FORTRAN, FOR and FTN file types, the conventional
unnamed main `.MAIN.`, and program declarations and libraries. The F1
arithmetic call has no COMMON dependency.

For RF, the executor MUST establish the numeric storage context of MMAIN
before its separately compiled MREAD reads COMMON. The two INTEGER
declarations of `/MBOX/` agree on storage positions. For the exercised
input, `F77:EXECUTE` accepts the main symbol and `:blockdata` name list as
unquoted syntax. The selected MSEED initializer supplies 37 to the first
cell at entry, including after a previous invocation wrote 91 to that
cell. Loading its VBIN and specifying the warm MTEST system each leave
initializer selection to the invocation. With `:init-to-zero t`, an
unseeded cell reads as zero and the explicitly seeded cell still reads as
37. The order requirement is observable at main entry. It leaves allocation
and reuse strategy open.

The direct MREAD call on the fresh boot traps on unbound
`F77:*GLOBAL-NUMBER-ARRAY*`. This differs from RF's uninitialized cell
inside an assembled main. In the tested default runs, formatting either
unseeded cell as an INTEGER signals `F77:IO-ERROR` 27 on unit 6. The caught
condition returns control to the calling Lisp form, and a later seeded
`F77:XQT` works in the same Listener. This observes formatted I/O failure
and recovery for these exact forms. M describes an undefined marker and
distinguishes run-time initialization of global storage from the compiler
option for local variables. Its representation and the behavior of an
uninitialized value in other arithmetic or transfer contexts require
separate tests.

Model numeric and character offsets in distinct spaces. In RF, the two
scoped Lisp allocation macros give offset 1024 in both spaces within the
same MSPACE callback and each view reads back the value written to it.
The numeric storage variable is unbound again on normal return to the
Listener. This contract leaves post-scope view use, explicit environment
retention and storage lifetime on abort open. M distinguishes a scalar
passed by value, an indirect array argument, a boxed double scalar crossing
into Lisp, and unboxed double array elements. A character array result
requires caller-supplied output storage. Extra storage, underflow traps,
reload and saved environments belong to the documented execution surface.
[FORTRAN programs and options](../symbolics-c-fortran-and-pascal-environments.md#programs-systems-and-run-commands)

### Pascal programs, units and dialects

For P1, compile a program declaring its output stream, load the resulting file and pass its PASCAL-USER main symbol to `PASCAL:EXECUTE`. Capture the text stream independently of the executor's return value. M also names `PASCAL:XQT` and a first-level routine convention with a NIL display argument. A nested routine needs enclosing context. The first-level example supplies no nested calling convention.

Select ISO-oriented or Pascal/VS parsing at the buffer/language level. M describes units with explicit dependency relationships and an obsolete Set Using facility from the earlier separate-compilation scheme. A mixed-language system must establish prerequisites before its Pascal consumers. Preserve the restrictions on passing Pascal/VS strings into ISO routines and conformant arrays into Pascal/VS routines. A Pascal packed character array may represent a Lisp string, and a REAL crossing into Lisp requires boxing. The executor's documented command options include program stream bindings, path defaults, reload, environment retention, stack size, underflow, abort mode and zero initialization. The book's Lisp arglist omits options found on its Command Processor surface. Do not translate a keyword from one surface to the other without checking it. [Pascal dialect limits](../symbolics-c-fortran-and-pascal-environments.md#dialects-extensions-and-restrictions) · [Program and unit options](../symbolics-c-fortran-and-pascal-environments.md#programs-units-and-run-options)

## Input bindings and interaction

R18 used the Genera Dynamic Lisp Listener with typed Lisp forms. The harness exercised no language-owned keyboard or pointer dispatch there. The editors extend Zmacs, the C listener uses Command Processor interaction, and the suspended-language interfaces extend the Display Debugger. C and Pascal depend on Compiler Tools syntax-editor facilities. FORTRAN installs its fixed-field language mode. The inspected declarations identify no CLIM application frame or CLIM port for these products. The inherited Listener, Zmacs and debugger inventories are normative at their **Genera** profiles. [Listener](../lisp-listeners-reimplementation-specification.md) · [Zmacs](../eine-zwei-and-zmacs-editor-family-reimplementation-specification.md) · [Debugger](../error-handler-and-graphical-debuggers-reimplementation-specification.md)

For M, incorporate the following named sections of *Symbolics C, FORTRAN, and Pascal environments* as normative inventories of the **documented** language overlays. Apply each shared inventory once, then select the language and context. Named commands are invocations through the host command reader unless the inventory gives a direct key. A questioned entry remains questioned.

| Context | Inventory and dispatch details |
| --- | --- |
| C and Pascal syntax editing | [Shared syntax-editor table](../symbolics-c-fortran-and-pascal-environments.md#the-shared-c-and-pascal-syntax-editor) covers construct, token, definition, error and template motion/deletion, modifier variants, End/Control-End, completion and Help. Space removes an item in a template. Space or Rubout at a construct boundary followed by Control-I changes indentation. Numeric arguments on forward/backward error search choose last/first error respectively. |
| C buffers | [C modes and commands](../symbolics-c-fortran-and-pascal-environments.md#zmacs-modes-bindings-and-named-commands) distinguishes Fundamental, normal and Electric contexts, region versus containing definition, changed-buffer confirmation, warnings, includes and exports. Control-Meta-Q has competing descriptions. Preserve both until table resolution is observed. |
| Dynamic C Listener and C menus | [Listener gestures](../symbolics-c-fortran-and-pascal-environments.md#dynamic-c-listener) and [command and option inventory](../symbolics-c-fortran-and-pascal-environments.md#c-command-processor-inventory). On an earlier prompt, left reexecutes, middle edits and reexecutes, right opens the context menu. On a command name, left reads arguments, middle has no documented action, right selects arguments through menus. End accepts an argument, then End activates the completed command. Comma enters an expression in the documented evaluator context. |
| FORTRAN buffers | [Fixed-format table and named commands](../symbolics-c-fortran-and-pascal-environments.md#fixed-format-zmacs-interaction) includes Tab by field, Line, Control-Line, Control-^, compile and navigation variants, sequence fields, and the 1/2/3 read/save/compile arguments to Edit Changed Definitions of Buffer. Keep the documented column-72 limit distinct from the configurable wraparound-column value of 40 and continuation character dollar sign. |
| Pascal buffers | [Pascal keys and commands](../symbolics-c-fortran-and-pascal-environments.md#zmacs-bindings-and-commands) supplements shared syntax editing with dialect, unit-dependency, compile, execution and breakpoint operations. Control-Shift-A is documented with uncertain effectiveness. |
| Suspended program and Command Processor | [FORTRAN debugger and language listener](../symbolics-c-fortran-and-pascal-environments.md#debugger-and-language-listener), [Pascal debugger](../symbolics-c-fortran-and-pascal-environments.md#debugger), and the program option inventories above. Meta-L requests a local. The evaluated statement subset excludes GOTO and RETURN for FORTRAN, and GOTO, LEAVE, EXIT and RETURN for Pascal. C breakpoint support differs between its release notes and debugger chapter. |

For the development profile the effective product keymaps, additional prefix leaves, numeric repetition, fallthrough on unbound gestures, menu accelerators and presentation translators remain unmeasured. The manuals do not establish an empty prefix family or uniform self-insert behavior. Inherited Help and a language-specific Control-Help template query have different contexts. Test them separately.

## Failure, abort and recovery

A reconstruction MUST report the stage that failed when comparing fixture traces. If compilation fails, a file left at the destination by an earlier success cannot establish a new success. Run comparison probes with fresh output names and inspect the package before and after load. This is test isolation (I). Historical compiler rollback, partial writes, retained previous definitions, and the availability of restarts require measurements for each product. For S-C distinguish failure to resolve a main function, failure to construct its environment, failure inside the initialized invocation, and abort after relinking. The function-resolution check precedes entry, and initialization precedes the protected call. Once execution enters the call, the nested unwind rules above govern an abort. R18 observed successful results before session termination. Its forced stop measures host cleanup independently of guest-language abort recovery.

## Conformance and preserved-system comparison

Use the companion's researcher-authored files verbatim for the three baseline tests and its media enablement instructions. In a disposable workspace, establish the SYS translation before SCT load. For each row issue `(sct:load-system system-name :query nil)`, then call the compiler with the two pathnames under `DIS-EMB-HOST:/work/`, explicitly load the output file, and invoke the indicated expression at the next Listener prompt. In R18 the load was paired with APROPOS for C and FORTRAN and with inspection of the executor for Pascal. Capture the resulting value and any text emitted before the prompt. [C fixture](../symbolics-c-fortran-and-pascal-environments.md#running-c-440-on-stock-85) · [FORTRAN fixture](../symbolics-c-fortran-and-pascal-environments.md#running-fortran-434-on-stock-85) · [Pascal fixture](../symbolics-c-fortran-and-pascal-environments.md#running-pascal-433-on-stock-85)

| Test | System and compiler | Source → destination | Invocation and pass condition |
| --- | --- | --- | --- |
| C1 | C, `c-sys::compile-c-file` | museum-arithmetic.c → museum-arithmetic.vbin | Call the C-USER internal symbol with the exact lower-case name shown below. The primary value is integer 42. |
| F1 | FORTRAN, `f77::compile-fortran-file` | museum42.for → museum-ftn.vbin | `(ftn-user:museum42)` delivers integer 42 through an external symbol. |
| P1 | Pascal, `pascal::compile-pascal-file` | museum42.pas → museum-pascal.vbin | `(pascal:execute 'pascal-user::museum42)` writes 42 with WRITELN and returns NIL. |

![Listener evaluates the case-preserving C-USER call and displays the tagged result 42](../assets/genera-screenshots/symbolics-c-result.png)

*Runtime observation C1.* The bars in `(c-user::|museum_answer|)` preserve the identifier read by Lisp. The integer appears inside the result list constructed by the caller. This 433 × 29 crop from capture 0066 supports the C name-resolution and return-value test. [C crop record](../assets/genera-screenshots/index.md#symbolics-c-function-result)

![Listener calls FTN-USER:MUSEUM42 and displays the tagged FORTRAN result 42](../assets/genera-screenshots/symbolics-fortran-result.png)

*Runtime observation F1.* The single package colon in the call distinguishes this fixture's entry point from the internal C symbol. This 468 × 29 crop from capture 0070 identifies the external FORTRAN call and its value. [FORTRAN crop record](../assets/genera-screenshots/index.md#symbolics-fortran-function-result)

![Pascal execution line shows 42 at the right and NIL on the following line](../assets/genera-screenshots/symbolics-pascal-result.png)

*Runtime observation P1.* The Pascal program writes on the executor's command line in this Listener layout. NIL appears on the following line. This 495 × 29 crop from capture 0074 preserves the distinction between program output and Lisp result. [Pascal crop record](../assets/genera-screenshots/index.md#symbolics-pascal-program-output)

**Image-specific reuse.** Each crop serves the scholarly comparison identified in its caption. C needs the escaped spelling, FORTRAN the external package reference, and Pascal both output positions. Each depicts functional text from one researcher-written test. The selected two lines per product are sufficient for that claim. None supplies a compiler, substantial program, manual page or usable substitute for the licensed system. These uses follow the recorded U.S. four-factor fair-use assessment. Symbolics and the respective rightsholders retain their rights. The images are excluded from repository licenses and imply no endorsement. [Per-image review and contractual context](../screenshot-publication-rights-review.md#newly-enabled-applications)

### Artifact and harness checks

| R18 artifact | Bytes | SHA-256, recorded for identification |
| --- | ---: | --- |
| museum-arithmetic.c | 81 | `01d3df983b3d1571444156c9bbd3d2ce85e341d291a447432bbb8e64364f422c` |
| museum-arithmetic.vbin | 1696 | `ef4cc253ad8c23814f9e54d6bebd6b9d8f440edc064c06d8dffded35f25e3efa` |
| museum42.for | 110 | `f450f00414bf0ab8ce1e6cc6f308239099f768be2e72bf4b0aa01e144e98a24f` |
| museum-ftn.vbin | 944 | `23b4434a8d5239a170a5cc8800ea0770642cfc150d9d36728cddbeb4e2c9d599` |
| museum42.pas | 101 | `d5a5753879c78c77c964c69f7a1ad374f840bc2fe9cc0963b1a65a4c32019654` |
| museum-pascal.vbin | 1270 | `6775da0890fd4b8b612d644c5f2861ec48f00aaadb6b689a0882bfd0130fa679` |

The runtime oracle compares behavior. The VBIN hashes identify the retained reference products only. R18's archive and stock world identities are recorded with the base probe. Its private world matched the base. Its media-enabled Bubblewrap filesystem, process and network sandbox provided a private file service without an external route. The selected main window was “Genera on DIS-LOCAL-HOST”, ID 4194310, 1200 × 900 at (72,55). The crop records identify exact action-log prefixes, raw and published PNG and pixel hashes. Generation 18's final 38-record action log hashes to `278ddb6be35fa12efa14ba5ccb4d995dac3b5fa811f43c6eecb1885c19233ef9`, and its run record to `95fa390e1e98757337e3bc23dff1d3738d58363b4619651d57eac592d834b9df`. This record pins the debugger, VLM, both preloads, responder, configuration and Guix toolchain. The shutdown prompt appeared, confirmation was sent and accepted, cleanup began and stalled, and the host forced termination. State may be incomplete. The private world hash remained unchanged. Guest save and guest checkpoint status are unknown. [Harness and asset provenance](../assets/genera-screenshots/index.md)

### FORTRAN 434 named-main conformance

Use the five authored fixed-format files and the Lisp callback in the
companion. Keep list-directed output, Lisp values and conditions as separate
observations. Load each build artifact explicitly. When testing failure paths,
use a fresh output pathname. RF reused the generation 1 `read.vbin` because
attempting to recompile to that existing NFS pathname in generation 2 raised
a write-protection prompt. After returning to top level, the successful
generation 2 sequence loaded that retained artifact and compiled the four
other files to fresh outputs. [Fixtures and invocations](../symbolics-c-fortran-and-pascal-environments.md#named-main-common-and-block-data)

| Test | Action | Required result in the RF fixture |
| --- | --- | --- |
| F2 | In a cold boot, load FORTRAN 434 and only the compiled MREAD fixture. Call `(ftn-user:mread)` at the top level. | The MREAD frame traps on unbound `F77:*GLOBAL-NUMBER-ARRAY*` before any FORTRAN main has run. |
| F3 | On a second cold boot, load the compiled fixtures. Run MMAIN with MSEED twice, then with MSEED and `:init-to-zero t`. Run MMAIN with zero initialization alone, then MBLANK with MSEED and zero initialization. | Output in order is 37, 37, 37, 0, 0. Each invocation returns NIL. The write of 91 leaves the next seeded result at 37. |
| F4 | In that second boot, catch errors from MBLANK with MSEED and default initialization, and from MMAIN with default initialization and no selected seed. Run seeded MMAIN via `F77:XQT` after both errors. Define MTEST and compare `:system mtest :init-to-zero t` with and without `:blockdata (ftn-user:mseed)`. | Both default invocations reach formatted output and signal `F77:IO-ERROR` 27 on unit 6 with an INTEGER type mismatch. XQT prints 37 and returns NIL. The warm MTEST case prints 0 without selection and 37 with selection. Both MTEST calls return NIL. |
| F5 | Run MSPACE. In `CL-USER::MPROBE` allocate 992 padding words, one more numeric word and one character as shown in the companion. Write 73 and Q and read both values back before the callback returns. Query `BOUNDP` for the numeric storage variable after the executor returns. | Both one-element views have offset 1024 and retain 73 and Q independently. MSPACE returns NIL. The numeric storage binding is absent again in the Listener. |

### FORTRAN 434 runtime provenance

RF ran on 2026-12-06 with the private NFSv2 application-media profile.
The read-only release staging came from the previously verified private
`roadmap-apps` media tree. Each fresh boot used the private workspace and
the documented login, SYS translation, and SCT load for FORTRAN.
Bubblewrap isolated user, mount, PID, IPC, hostname and network namespaces.
The guest had private NFSv2 and RFC 868 peers on its sandbox network without
an external route. The harness verified MIT-SHM absence and both exact X
substitutions. The Listener was in the main window “Genera on DIS-LOCAL-HOST”,
ID 4194310, 1200 × 900 at (72,55), with XTEST input. Guix 1.5.0 channel
`230aa373f315f247852ee07dff34146e9b480aec`, GCC 15.2.0, Python 3.11.14
and Xvfb 21.1.21 were recorded in both runs, along with the full
toolchain and media peer identities. [Harness](genera-computer-use-harness.md)

| Input | Bytes | SHA-256 |
| --- | ---: | --- |
| Purchased `opengenera2.tar.bz2` | 206213430 | `89fb3e76b91d612834f565834dea950b603acf8f9dbacacdd0b1c3c284a2d36e` |
| Stock VLOD, base and private at start and stop | 54804480 | `a8ee5e86cc7e322f7385af3e0cd579d7650d4dcfc3ce328acbf8b25515dd0672` |
| Debugger, base and private | 346880 | `2db918cfe8f35f52c7ff4b7695b0ecd3bb85e41a3327ea5a94874edf05edb54a` |
| VLM executable, base and private at start and exec | 1533760 | `9f5e18d5770f973879716182b6856ef5a8ee9d3b2bb907476ea0cf35986aa4c7` |
| X compatibility preload at exec | 21280 | `acd71dbcb948f05b7fd2730b2b4706c08f16f46d792bd9aa6aa64370e855e4b1` |
| ifconfig compatibility preload at exec | 15248 | `f45f45461622975996ab41138f64bb84a4b17c51fba0dbb649208914898c26b7` |
| RFC 868 responder at exec | 10032 | `cc3a2274149c5593b52e6608d732d4048518c766134df5e0f018746ad5cf98bb` |
| VLM configuration at exec | 285 | `5ce6509f5adf2cf2d054d34eb4ba777ce462285b8cd9b01bc071bf819139e086` |

The authored workspace files and generated products have these identities.
The VBIN hashes identify the private artifacts used by the oracle, independent
of the behavioral comparison.

| File pair | Source bytes and SHA-256 | VBIN bytes and SHA-256 |
| --- | --- | --- |
| `read.for` and `read.vbin` | 148, `11cbfa58681e782b70b4543200cfab5f9fec3509b018890f79aa0e4e100e2b8b` | 1122, `5be09d195d504c357e47b0cfccfbd11e8f61181d6200c10b451de0a1f7a36eec` |
| `main.for` and `main.vbin` | 183, `d497f877bce0c9c2c1b333475cb2c11192c9060adc9be6e38500f35771f0ce91` | 1350, `feb895936daaed12eba1acba94578becaa18f47579b15b470025b656fadb2a44` |
| `seed.for` and `seed.vbin` | 141, `778903cbf9484ab8ccdb29f7f1f6be8f40e346f08f4b5df5f45b09166ecfac93` | 1010, `ea3dd13aa3802d97a80807053b76990046609e79a285836763857e56a606e602` |
| `blank.for` and `blank.vbin` | 141, `3bcfb909d3672259d5a8fde5019b53b6f6000e2b037a53c0155dd445e6a5687d` | 1286, `38f4816daa5470d9466dd825cb40caacce2f8c4f3c5a85c140c50b363d7ac9f3` |
| `spaces.for` and `spaces.vbin` | 140, `93733a1b6ef726b3065c75a7ca548fa54d50df63b752bf98d1bb6e61189fe9b5` | 988, `f7938b5e80e45ea45658edda8201c0d6aeba585c25be03a48b0945d5d621e536` |

Capture sidecars identify the action-log prefix through each result. The
ordered inputs were compiler setup, F2's isolated source compile, binary
load and direct call, then a fresh boot for F3's matrix, F5's two successive
allocations, F4's default error and XQT checks, and the MTEST comparison.
Full ordered input and outcome records remain with the private session.

| Capture and generation | Action records | PNG SHA-256 | Pixel SHA-256 |
| --- | ---: | --- | --- |
| `0003-direct-cold`, 1 | 14 | `226717feb4c335aa955c36a2186797b44329426196417e18e6ffdcad6a02aed8` | `40c65e1ce4aace6f5f25dc795e6b32e7b31fccdbd7e0079d68dbb7b13b3958e9` |
| `0017-matrix`, 2 | 62 | `d811cff31ea4e0a89f09b2accbd96a426e59a9175276e8c1109b55a3a4e6b1be` | `6577ffd593eb1f8f25276fcbe8d490be0b85cd1b2e54dbb844754f08a77bf510` |
| `0019-equal-offset`, 2 | 72 | `6bdbcd13e6e132fddc1e6608416260430711430094b2193a616f8c6d73ac0e34` | `339200144001845420c804f2aaf256394ff450ec3fda0afb9a8894f576a5bae7` |
| `0022-default-and-xqt`, 2 | 82 | `e394df12d68315e83374eb74b499e406d3346d1fd712376479d057aa6e50a606` | `652e0658ae929539d558d08e6ad121cd49d6fcde313073c5a2cb9029d3a4464c` |
| `0025-declared-blockdata`, 2 | 88 | `da1637c6355b0c30e0281374d745324f438be3542949a0b36a0a82812c70928b` | `d22952efbb11cf611f39179d726ac02b40def82c0b55e35e8bb776d9c2fe39ed` |

| Generation | Final action record count and SHA-256 | Final run JSON SHA-256 |
| --- | --- | --- |
| 1 | 46, `e9ef9e28f390533e214fbe4e4608c40f3f2ec9dc67ea8d762ddde14502d485d3` | `a3eb2e6494e1c2397036ee5087bb35fe74c2946e304778f48a57d4b4c7e1324c` |
| 2 | 90, `296d3f966c9ffeb9ac330b47a5517c52692e88bc050fe31ed2d91915d0281dbd` | `886a79e11d97b88cb62bd89599f5b8fdde53175ba99e029b18c6ed405e98ef75` |

Both VLMs displayed the shutdown prompt, accepted the sent confirmation,
and began cleanup. Both stalled and required forced termination. The
harness recorded `orderly_vlm_host_shutdown=false`, `forced_stop=true` and
`state_may_be_incomplete=true`. Base and private VLODs kept their original
hashes. Guest save and guest checkpoint status are unknown. The exclusive
VLM lock was available after cleanup.

**Screenshot TODO.** The full Listener frames remain private. Publication
would require selecting a minimal result crop and recording its
capture-specific rights review in the curated catalog.
[Publication policy](../screenshot-publication-rights-review.md)

## Open questions and discriminating tests

| Obligation | Test and comparison rule |
| --- | --- |
| C2, source conformance | For an undefined main, LINK must signal without installing an entry. Link two mains sharing one descriptor and a third with disjoint dependencies. Check out arrays for both shared mains. Invalidate the shared descriptor and relink. Returning either saved array set with its old tick must leave the new pools untouched. The third entry must retain its tick. |
| TODO-RUNTIME-CACHE | In a private C run inspect a checked-out global array at checkout, before explicit initializers. Mark array slots with distinguishable small integers, return the set normally, and check out again at sizes 1, 2, 3 and 51. Record identity and values. Separate fresh allocation, clearing and retained contents. Repeat with one registered exit callback and an intentional language-level abort, observing callback, cache return and file close in order. |
| TODO-RUNTIME-FORTRAN-SCT | Start without the authored binaries loaded. Ask SCT to compile and load MTEST, then compare explicit BLOCK DATA selection with the warm F4 results. Exercise a library declaration and a saved environment separately to measure dependency and initialization order. |
| TODO-RUNTIME-FORTRAN-STORAGE | Pass the equal numeric and character offsets from F5 back into two FORTRAN callees with the proper argument and character-length conventions. Compare in-scope stores, repeated or nested execution, and behavior after a guest-language abort. Test uninitialized arithmetic separately from formatted output. |
| TODO-RUNTIME-PASCAL | Compile one ISO unit and one dependent main. Change the unit interface and record which compilation or load step detects the stale dependency. Redirect the main's output to a private stream, compare command and Lisp entry points for Streams and Use Abort Mode, and record accepted spelling, result, and rejected-keyword condition. |
| TODO-RUNTIME-FAILURE | For each compiler establish a callable returning 42, compile modified source with an error after one valid definition, and inspect fresh destination, installed definitions, warnings and retry after correction. Repeat for development and RTO output in development and runtime-only systems. Record the earliest visible mutation, whether old definitions survive, and source-debugger availability. |
| TODO-RUNTIME-BINDINGS | Dump the effective and shadowed tables per language, mode (including Electric off/on), pane, prompt/command/argument and debugger context. Recursively enumerate prefix maps to every leaf with cycle detection. Include modifier masks, numeric argument absent/zero/one/many, repeat, mouse button/chord, menu accelerator, presentation translator, Help and an unbound event at each node. Replay each path in disposable buffers and compare handler, point/mark/text or prompt outcome, cancellation and fallback against the normative inventories. Record extra leaves and collisions separately. Resolve Control-Meta-Q, case/face defaults, breakpoint exposure and questionable commands from this trace. |
| TODO-RUNTIME-LIBRARIES | Enumerate installed FORTRAN intrinsics and Pascal unit exports. Compile a minimal caller for each reported signature, including output arguments. Record missing definitions separately from call failures. The mislabeled FORTRAN Help record containing Pascal material cannot supply this inventory. |

A conformance report should name the selected release, state whether its oracle was R18, RF, readable source or M, preserve its input trace, and identify each pending test. Runtime coverage includes the three development-file paths and the fixture-specific FORTRAN execution and error cases. Editor dispatch, general source compatibility, cache behavior in the executing C binary, RTO execution, and compiler failure recovery require the additional comparisons above.
