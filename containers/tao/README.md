# Hosted TAO language workbench

From the repository root, build the image and obtain the pinned source checkout. This profile uses SBCL with Masaomi Chiba's TAO compatibility library. It opens a text REPL. Celis and the original ELIS operating environment are separate preservation targets.

```sh
podman build -t localhost/museum/tao containers/tao
git clone https://github.com/g000001/tao-compat.git tao-compat
git -C tao-compat checkout --detach 5120d131cda703dd02b78491bbbd051b84aaef78
podman run --rm -it --network none -v "$PWD/tao-compat:/source:ro" localhost/museum/tao
```

At the prompt try `(tao:xcons 4 9)` or `(tao:jstringp "NTT電気通信研究所")`. Exit with `(sb-ext:quit)`. The first evaluation returns `(9 . 4)` and the second returns `7`. Compilation messages precede the prompt. To run the reader, unification, two-edge relational query, Japanese text, list and integer checks noninteractively, use:

```sh
podman run --rm --network none -v "$PWD/tao-compat:/source:ro" \
  localhost/museum/tao --disable-debugger --load /opt/tao/check.lisp --quit
```

The mounted source is evaluated at startup. Use the trusted revision above. ASDF builds into temporary storage inside the container. The selected serial component ends at `tao-f`; the following component contains a LispWorks foreign-memory dependency. [Machine history, original manuals and test scope](../../docs/japanese-lisp-machines.md)
