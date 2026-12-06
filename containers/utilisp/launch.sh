#!/bin/sh
set -eu
umask 077
cd /media
sha256sum -c <<'HASH'
02ad952ffac8ad25ba33bb85e96344d7190db39c223a6d256cdcdf1a036c312e  utilispc-1.13.tar.gz
HASH
work=$(mktemp -d)
cd "$work"
tar -xzf /media/utilispc-1.13.tar.gz
cd utilispc-1.13
prefix="$work/runtime"
# Tagged objects require 32-bit addresses and aligned C function entries.
export CC="gcc -m32 -no-pie"
export CFLAGS="-O1 -falign-functions=16 -fcommon -std=gnu89"
if ! (./configure --host=i386-pc-linux-gnu --prefix="$prefix" \
          --disable-compiler --disable-dynamic-load &&
      make -j1 && mkdir -p "$prefix/lib/utilisp" && make install) >"$work/build.log" 2>&1; then
    tail -40 "$work/build.log" >&2
    exit 1
fi
cd /tmp
exec "$prefix/bin/utilisp" "$@"
