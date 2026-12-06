# TI Explorer I on Linux

Run these commands from the repository root with rootless Podman on x86-64 Linux. The image supplies GCC, SDL and TigerVNC. Meroko and the three TI disks are assembled privately on first boot. Prepare approximately 400 MiB of free space for the writable machine, in addition to the archives and container image.

```sh
podman build -t localhost/museum/ti-explorer containers/ti-explorer
state="$HOME/.local/share/museum-explorer"
media="$HOME/Downloads/explorer-media"
mkdir -p -m 700 "$state" "$media"
```

Place the two archives in the media directory under their original names. The launcher verifies both SHA-256 digests before using their contents. [Source and disk links, release identities and rights](../../docs/ti-explorer.md)

```sh
podman run --rm --name museum-explorer --network none \
  -v "$media:/media:ro" -v "$state:/state" localhost/museum/ti-explorer
```

In a second terminal on the same Linux host, open the private Unix socket with TigerVNC Viewer. It appears before the guest finishes booting.

```sh
vncviewer "$HOME/.local/share/museum-explorer/display.sock"
```

Wait for **Lisp Listener 1** and the prompt. Enter `(+ 21 36)` and press Return for `57`. On this disk a time-service failure and DECnet notification can appear during startup. The local Listener still works. The display socket accepts users with access to the private state directory. The container exposes no TCP port.

Close open guest files before running `podman stop museum-explorer`. This terminates the emulator process. Start it again with the same state mount to cold-boot from the existing disks. The second boot needs only the state mount. Use a new state directory for a fresh machine, including after a change to the Meroko build or patch. Make backups while the emulator is stopped. A second launcher targeting an active state directory exits immediately.

The Linux adjustments in `meroko.patch` apply to Daniel Seagraves' Meroko source in the June 2006 archive, which includes its GNU GPL COPYING file. The build context contains the launcher and patch. The executable built at first use contains ROM data and belongs with the private state. The guest ROM and disk files have separate provenance.

## Boot the 1988 Release 4.1 cartridge world

Put the [bootable 4.1 ZIP](https://bitsavers.trailing-edge.com/bits/TI/Explorer/cartridge_tapes/2537110-0001E_bootable_4.1_1988.zip) beside the two Meroko archives in the media directory. Use a separate state directory. On first boot the launcher restores the cartridge’s LOD1 into the freshly unpacked private disk. Meroko supplies the matching Explorer I microcode 534, disk geometry, file system and paging disk.

```sh
state41="$HOME/.local/share/museum-explorer-release41"
mkdir -p -m 700 "$state41"
podman run --rm --name museum-explorer-41 --network none \
  -v "$media:/media:ro" -v "$state41:/state" localhost/museum/ti-explorer --release-4.1
```

Open `"$state41/display.sock"` with vncviewer. The herald shows **Explorer System Release 4.1**. At Lisp Listener 1, `(+ 19 23)` returns `42`. Later boots can use the prepared state alone. [Cartridge and disk evidence](../../docs/ti-explorer.md#the-release-41-bootable-cartridge)

## Boot the 1989 Release 6.0 cartridge world

Add the [bootable Release 6.0 ZIP](https://bitsavers.trailing-edge.com/bits/TI/Explorer/cartridge_tapes/2537110-0001F_bootable_6.0_1989.zip) to the same read-only media directory as the two Meroko archives. Rebuild the container image from this checkout. Use a new state directory. This profile compiles Meroko with the 6.0 CPU changes and installs microcode 602 and the 6.0 load band from the tape.

```sh
state60="$HOME/.local/share/museum-explorer-release60"
mkdir -p -m 700 "$state60"
podman run --rm --name museum-explorer-60 --network none \
  -v "$media:/media:ro" -v "$state60:/state" localhost/museum/ti-explorer --release-6.0
```

Connect vncviewer to `"$state60/display.sock"`. Wait for the stand-alone startup question. Dismiss a background notification with Space if it covers the question. Answer **No** when asked whether to make the choice the default for a disk-saved version of the band. Wait for Lisp Listener 1. These three forms produced `(T 81)` on the verified image.

```lisp
(defun museum-square (n) (* n n))
(compile 'museum-square)
(list (compiled-function-p (symbol-function 'museum-square)) (museum-square 9))
```

Stop the emulator with `podman stop museum-explorer-60`. Later cold boots can use just the state directory. [Processor evidence, original emulator stops and successful 6.0 run](../../docs/ti-explorer.md#the-release-60-bootable-cartridge)

## Restore the Parts-and-Suppliers example

The recovered world's default NLMenu installation points to a historical remote host. For the chooser alone, use the translation in the [Explorer study](../../docs/ti-explorer.md#what-to-investigate-on-the-recovered-machine). To load the example's actual grammar and lexicon, obtain TI's [NLMenu 3.0 distribution ZIP](https://bitsavers.trailing-edge.com/bits/TI/Explorer/cartridge_tapes/2537113-0001B_NLMenu_3.0_1987.zip). This procedure was tested with Python 3.11 or later and the 4.1+ Explorer state above.

1. Boot a disposable Explorer state and log in as `museum`. At a login prompt enter `museum t` to skip the init file.
2. Enter the following three forms in the Lisp Listener. They allocate two closed, identifiable files in the guest file system. If the guest reports a missing MUSEUM directory, its **Super-B** restart creates the directory and retries. Wait for the two numbers `8447` and `7353` before stopping the emulator.
3. With the prepared machine stopped, run the host command below. The destination must be new. The helper makes a private copy, verifies the distribution, decodes the two LMFL files and matches the complete contents of each guest-created placeholder before restoring the corresponding bytes. It exits if either sequence is fragmented or ambiguous. The original disks stay available for another attempt.

```lisp
(defun stamp (p n k)
  (with-open-file (s p :direction :output)
    (dotimes (i n)
      (setq k (mod (* k 17) 32749))
      (write-char (code-char (+ 65 (mod k 26))) s)))
  n)
(stamp "fawlty-towers:museum;parts-and-suppliers.grammar" 8447 7)
(stamp "fawlty-towers:museum;parts-and-suppliers.lexicon" 7353 11)
```

```sh
sample="$HOME/.local/share/museum-explorer-sample"
python3 containers/ti-explorer/restore-nlmenu-example.py \
  "$HOME/Downloads/2537113-0001B_NLMenu_3.0_1987.zip" "$state" "$sample"
podman run --rm --name museum-explorer --network none \
  -v "$sample:/state" localhost/museum/ti-explorer
```

Connect the viewer to `"$sample/display.sock"`. At the Listener set the physical directory to **MUSEUM**:

```lisp
(fs:set-logical-pathname-host "NLMENU"
  :physical-host (fs:get-pathname-host "FAWLTY-TOWERS")
  :translations '(("NLMENU" "MUSEUM;")))
```

The stock sample startup read both restored files and compiled the lexicon, then stopped advancing during compiled-grammar output. For an in-memory test, the original grammar loader accepts a fourth argument controlling the optional disk-cache write. At a fresh Listener, after the mapping and before starting NLMenu, enter these forms once. At the redefinition prompt answer Y.

```lisp
(setf (symbol-function 'museum-load) (symbol-function 'nlm::load-cfg))
(defun nlm::load-cfg (a b c &optional w) (museum-load a b c nil))
(nlm::sessioner)
```

Supply `museum t` if prompted. Choose **Parts-and-Suppliers**. The temporary definition still calls the original parser and compiler. The application took several seconds to compile and construct its panes. The study records the observed run limit. To restore the original definition in a responsive Listener, evaluate `(setf (symbol-function 'nlm::load-cfg) (symbol-function 'museum-load))`, or cold-boot the disk again.

### Repeat the native translation test

For the recorded **Find parts** test, enter the following additional forms before `(nlm::sessioner)` in the in-memory profile. They install a session-local test hook at entry to the actual application menu loop. Then launch Sessioner and select the sample normally. The hook calls the original selection method twice and asks the application to display its translation.

```lisp
(defun museum-pick (n p word)
  (send n :select-item word (send (send n :window) :get-pane p)))
(defmethod (nlm::nlmenu :before :nlmenu-loop) ()
  (museum-pick nlm::nlm 'nlm::actions "Find")
  (museum-pick nlm::nlm 'nlm::nouns "parts")
  (send nlm::nlm :display-translation nil nil))
```

The output pane displayed one parse and `Select * from PART;`. This test requests translation only. The normal interactive profile omits these two forms. In the tested session Meroko later reported a microinstruction halt and master-clock stop, while TigerVNC continued to display the last screen.

To exercise Execute, start a fresh private boot and replace the last send in the before-method with `(send nlm::nlm :handle-execute nil nil)`. Launch Sessioner and select Parts-and-Suppliers. In the SDL/Xvfb run the output pane displayed the query and its completion message without rows. The example produces a SQL string. Lisp evaluates that string to itself, and Execute discards the value. A [one-word test grammar](../../docs/ti-explorer.md#running-an-rtms-query-from-nlmenu) instead calls RTMS and displays one matching row. [Guest type and evaluation check](../../docs/ti-explorer.md#what-to-investigate-on-the-recovered-machine)

## Try the native RTMS database

On a disposable 4.1+ machine follow the [six Listener forms](../../docs/ti-explorer.md#a-working-rtms-database-on-the-explorer) to log in, create MUSEUM, insert two rows and retrieve them. RTMS 7.0 and its system-relation definitions are already in this load band. The grammar kit is unnecessary for this database test.

For a cold readback, use a private machine with an existing writable MUSEUM directory, such as the sample state prepared above. Run the following after insertion and wait for confirmation that the database was saved.

```lisp
(save-database 'museum 'directory "fawlty-towers:museum;")
```

Stop and restart the emulator on that state. Enter these forms separately. The result has one column and contains quartz.

```lisp
(login 'museum "FAWLTY-TOWERS" nil)
(pkg-goto 'rtms)
(load-database 'museum 'directory "fawlty-towers:museum;")
(retrieve 'rocks 'project '(tag) 'where '(> qty 20))
```

## Restore Grasper 3.0 and try a graph

Obtain TI's [Grasper 3.0 distribution ZIP](https://bitsavers.trailing-edge.com/bits/TI/Explorer/cartridge_tapes/2537115-0001B_grasper_3.0_1987.zip). Use Python 3.11 or later on Linux and a disposable 4.1+ Explorer state prepared by the launcher above. Log in as `museum`. If the guest reports a missing MUSEUM directory on the first stamp, use its **Super-B** restart to create the directory and retry.

At the Lisp Listener, define and compile the stamp function. It writes a closed file of unsigned 16-bit words and returns the word count.

```lisp
(defun museum-stamp (p n k)
  (with-open-file (s p :direction :output :element-type '(unsigned-byte 16))
    (dotimes (i n)
      (setq k (mod (* k 17) 32749))
      (write-byte k s)))
  n)
(compile 'museum-stamp)
```

Enter each form separately, in this order, and wait for its count before entering the next. The last two arguments are the word count and seed. The comments show the measured on-disk mask and can be omitted when typing. Each mask position covers 20 KiB or the remaining bytes of the file. A dot means the original seeded words. An `R` means the observed four-byte prefix `00 38 00 00` followed by copies of the chunk's first two seeded words. The cause of that alternate representation is unknown.

```lisp
(museum-stamp "fawlty-towers:museum;access-macros.xld" 3072 7)   ; .
(museum-stamp "fawlty-towers:museum;binding.xld" 8192 8)         ; R
(museum-stamp "fawlty-towers:museum;creation.xld" 8704 9)        ; R
(museum-stamp "fawlty-towers:museum;destruct.xld" 29952 11)       ; RRR
(museum-stamp "fawlty-towers:museum;edge.xld" 7936 12)           ; R
(museum-stamp "fawlty-towers:museum;exist.xld" 43008 13)         ; RRRR.
(museum-stamp "fawlty-towers:museum;fasd-mixin.xld" 3072 14)     ; .
(museum-stamp "fawlty-towers:museum;global.xld" 768 15)          ; .
(museum-stamp "fawlty-towers:museum;grasper-macros.xld" 4096 16) ; .
(museum-stamp "fawlty-towers:museum;node.xld" 7936 17)           ; R
(museum-stamp "fawlty-towers:museum;print.xld" 3328 18)          ; .
(museum-stamp "fawlty-towers:museum;sets.xld" 20736 19)          ; RR.
(museum-stamp "fawlty-towers:museum;space.xld" 4608 20)          ; .
(museum-stamp "fawlty-towers:museum;top-level.xld" 11520 21)     ; R.
(museum-stamp "fawlty-towers:museum;universe.xld" 7936 22)       ; R
(museum-stamp "fawlty-towers:museum;utilities.xld" 1792 23)      ; .
(museum-stamp "fawlty-towers:museum;values.xld" 8448 24)         ; R
```

Stop the emulator after the last count. With `state` set to the stopped, stamped state, choose an unused destination under an existing directory. The helper takes the launcher's state lock, verifies the ZIP and all 17 LMFL members, and works on a private copy of the machine. For each file it accepts the complete seeded word stream or the exact whole-file pattern described by its measured mask. Each marker must have one matching 1 KiB-aligned location on `c0-d1.dsk` across both representations. A partial marker, an unmeasured chunk combination, a duplicate, or an overlap stops restoration before the destination is published. The prepared state can be mounted read-only for this step.

```sh
grasper="$HOME/.local/share/museum-explorer-grasper"
python3 containers/ti-explorer/restore-grasper.py \
  "$HOME/Downloads/2537115-0001B_grasper_3.0_1987.zip" "$state" "$grasper"
podman run --rm --name museum-explorer --network none \
  -v "$grasper:/state" localhost/museum/ti-explorer
```

Connect the viewer to `"$grasper/display.sock"` and log in as `museum`. In a fresh Listener, create the packages and load the compiled files in this order.

```lisp
(defpackage "GSP" (:use "LISP" "TICL") (:size 1000) (:shadow "SIN"))
(defpackage "FASD" (:size 200))
(load "fawlty-towers:museum;grasper-macros.xld")
(load "fawlty-towers:museum;access-macros.xld")
(load "fawlty-towers:museum;fasd-mixin.xld")
(load "fawlty-towers:museum;utilities.xld")
(load "fawlty-towers:museum;universe.xld")
(load "fawlty-towers:museum;space.xld")
(load "fawlty-towers:museum;edge.xld")
(load "fawlty-towers:museum;node.xld")
(load "fawlty-towers:museum;binding.xld")
(load "fawlty-towers:museum;creation.xld")
(load "fawlty-towers:museum;destruct.xld")
(load "fawlty-towers:museum;sets.xld")
(load "fawlty-towers:museum;values.xld")
(load "fawlty-towers:museum;exist.xld")
(load "fawlty-towers:museum;print.xld")
(load "fawlty-towers:museum;top-level.xld")
(load "fawlty-towers:museum;global.xld")
```

Create a universe, add a space named `Collection`, and create the `Explorer` node in that space. The last form returns a one-element list containing the same printed node returned by `:cun`.

```lisp
(setq museum-graph (make-instance 'gsp::universe :name "Museum"))
(send museum-graph :cus "Collection")
(send museum-graph :cun "Explorer" "Collection")
(send museum-graph :sun "Collection")
```
