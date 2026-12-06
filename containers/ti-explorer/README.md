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
