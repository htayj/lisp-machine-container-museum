# Explorer II startup diagnostic

Unlambda's E3 can inspect an Explorer II load band and enter its first macroinstruction. In the N928 profile the compiled-call handler deliberately aborts after dumping its target. The terminal trace is the output of this image. For an interactive workstation use the [Explorer I launcher](../ti-explorer/README.md).

On x86-64 Linux, put [e3.tar.gz](https://www.unlambda.com/lispm/e3.tar.gz) and [N928.LOAD.bz2](https://www.unlambda.com/lispm/explorer-bands/N928.LOAD.bz2) in a private directory. Run from the repository root:

```sh
podman build -t localhost/museum/explorer-ii-e3 containers/explorer-ii-e3
podman run --rm --network none -v "$HOME/Downloads/e3-media:/media:ro" \
  localhost/museum/explorer-ii-e3
```

The launcher verifies the two archives, builds E3 in temporary storage and decompresses the band inside the disposable container. With the pinned files, look for a function pointer to word address `66c000` in hexadecimal. The first compiled call resolves another function at `3c2ec8`. Upstream calls C `abort()` after printing that function. Exit status 134 preserves this distinction for automated use. The repository tracks the build instructions. Both input archives and the detailed disassembly stay local. [Release and evidence](../../docs/ti-explorer.md)

## Compare the later RCS source

Add [the E3 RCS archive](https://www.unlambda.com/download/e3/e3.tar.bz2) to the media directory. Keep the same N928 band. Run the image with `--rcs-tip` after the image name. This profile checks out the latest revisions of the emulator sources and uses their Unix band reader. The March 2002 change to instruction ordering makes the first opcode **0155 octal** (SET-NIL), followed in disassembly by the compiled call. E3 reports that executing 0155 is unimplemented and exits with status 134. The two profiles therefore diagnose different stopping points on identical guest bytes. [Revision and execution comparison](../../docs/ti-explorer.md#explorer-ii-and-the-first-compiled-call)
