# MTS D6.0A UtiLisp and Prolog/KR

Boot the restored Michigan Terminal System on Hercules 4.9.1 and run its installed UtiLisp/360 interpreter, compiler and Prolog/KR. Use rootless Podman and Nix on x86-64 Linux. The image build pins Nixpkgs by revision and hash and takes no guest media as input.

## Build and launch

From the repository root, build the image and import it into local Podman storage. On this repository's development host, prefix build and run commands with `agent-job --`.

```sh
image=$(nix-build containers/mts-utilisp --no-out-link)
podman load -i "$image"
```

Supply the original `d6.0A.zip` from the archive in a private directory. SHA-256 must be `db75114f6af755d4b6a012b7ba9b64ef500262d970ef61e0cce39ac7d268b4c2`. The source extraction `utilisp-mts.zip` is optional reading. All executable guest software for this session is on the disk. [D6.0A boot ZIP](https://archive.org/download/michigan-terminal-system-distribution-documentation-and-files/versioned%20distributions/d6.0A.zip) · [Tape source inventory](https://softwarepreservation.computerhistory.org/LISP/utilisp.html)

Open three local terminals. In the first, start the Hercules panel and leave it open.

```sh
containers/mts-utilisp/run.sh "$HOME/Downloads/d6.0A.zip"
```

The launcher mounts that single file read-only, checks its digest, and restores the 3380 base disk and supplied shadow in a 256 MiB private tmpfs. Hercules writes to a new shadow there. Each launch starts from the supplied media and exiting discards the session. Both terminal connections use container loopback with Podman networking disabled.

## Boot the guest

1. In the second terminal, run `podman exec -it museum-mts console`. Wait for the Hercules greeting. This first 3270 display becomes the operator console, DS01.
2. At the Hercules panel in the first terminal, enter `ipl 260`. On DS01 answer `yes` to run the current system. If MTS asks about the clock, enter `ok`. Wait for the initials and reload-reason prompt, then enter `TM MUSEUM`.
3. When DS01 reports offline devices D600–D603 and requests cancellation, press **Ctrl+A**, release it, then press **2** (PA2). Wait for `PEEK initialization complete`.
4. In the third terminal, run `podman exec -it museum-mts console`. Once this second display connects, enter `MTS DS02` in the request area on DS01. The third terminal now shows the MTS user session.
5. On DS02 enter `$signon st01`. At the password prompt enter `st01`, the distribution's initial password for this test account. At the MTS prompt enter `$run *utilisp par=fix=100`.

## Check the interpreter, compiler and Prolog

Enter one form at a time on DS02 and wait for the next prompt.

| Guest input | Expected result |
| --- | --- |
| `(defun museum (x) (cons x (cons (plus x 1) nil)))` | `MUSEUM` |
| `(museum 40)` | `(40 41)` |
| `(compile museum)` | Compiler version `82-11-09`, then `(MUSEUM)` |
| `(museum 80)` | `(80 81)` |
| `(prolog)` | Prolog/KR version `C-16.4` and a colon prompt |
| `(assert (station elis hydrogen))` | Echo of the assertion |
| `(station elis *x)` | `(STATION ELIS HYDROGEN)` |
| `(station elis xenon)` | `NIL` |
| `(quit)` | `EPILOG`, then MTS reports execution terminated |

Enter `$signoff` on DS02. On DS01 enter `SHUTDOWN ALL`, wait for `Shutdown All complete`, then enter `/T M` to check for remaining MTS jobs. After the jobs have stopped, enter `stopall` and then `quit` at the Hercules panel. Podman removes the container. [Historical profile and runtime observations](../../docs/japanese-lisp-machines.md#from-the-hitachi-m-200h-to-a-running-prologkr)
