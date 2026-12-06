# UtiLisp/C 1.13

Run the historical Unix implementation of the University of Tokyo Lisp dialect. Fujitsu adopted UtiLisp's language specification for FACOM α. This terminal runs the independently preserved C interpreter. It requires x86-64 Linux with support for executing 32-bit x86 programs.

Download [utilispc-1.13.tar.gz](https://softwarepreservation.computerhistory.org/LISP/utilisp/utilispc-1.13.tar.gz) to a private directory. From the repository root:

```sh
podman build -t localhost/museum/utilisp containers/utilisp
podman run -it --rm --network none -v "$HOME/Downloads/utilisp-media:/media:ro" \
  localhost/museum/utilisp
```

The launcher validates the archive and builds a private 32-bit interpreter and Lisp startup library on each invocation. Try these forms:

```lisp
(defun museum-double (x) (plus x x))
(museum-double 29)
(cons 'alpha '(beta))
(quit)
```

The function call returns `58` and the list operation returns `(alpha beta)`. This profile runs interpreted Lisp with dynamic loading and the native-code compiler disabled. The container's temporary filesystem is discarded on exit. [Machine context and observed results](../../docs/japanese-lisp-machines.md)
