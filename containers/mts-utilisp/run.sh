#!/bin/sh
set -eu
if [ "$#" != 1 ] || [ ! -f "$1" ]; then
    echo "Usage: $0 /path/to/d6.0A.zip" >&2
    exit 2
fi
if [ ! -t 0 ] || [ ! -t 1 ]; then
    echo "Open a local terminal for the Hercules panel." >&2
    exit 2
fi
archive=$(realpath -- "$1")
exec podman run --rm -it --pull=never --name museum-mts \
    --network none --read-only --cap-drop=all --security-opt=no-new-privileges \
    --tmpfs /machine:rw,size=256m,mode=0700 \
    -v "$archive:/media/d6.0A.zip:ro" localhost/museum/mts-utilisp:d6.0a
