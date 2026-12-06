#!/bin/sh
set -eu
umask 077
ulimit -c 0
cd /media
profile=${1:-working}
case "$profile" in
    working) source_archive=e3.tar.gz
        source_hash=0da305eaa175cc7514eb71d464c2580b5e1418f2d53dd53e947042dd66d74f6b ;;
    --rcs-tip) source_archive=e3.tar.bz2
        source_hash=8d21c6daf82944995fb3d88f51ccf91b1f4e6c688d495b8927e233ea7b2a610d ;;
    *) echo "usage: probe.sh [--rcs-tip]" >&2; exit 2 ;;
esac
printf '%s  %s\n' "$source_hash" "$source_archive" | sha256sum -c -
sha256sum -c <<'HASHES'
b596234521b9c1fe76d429922ae791cfd756cdf193274822be35351fba52a269  N928.LOAD.bz2
HASHES
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
source_files="app.cc band.cc e3.cc lispm.cc macroop.cc mainops.cc memmap.cc memobj.cc types.cc word.cc"
headers="app.h band.h config.h lispm.h macroop.h macros.h memmap.h memobj.h types.h word.h"
if [ "$profile" = --rcs-tip ]; then
    source_files="$source_files dpmtentry.cc"
    headers="$headers dpmtentry.h"
fi
for file in $source_files $headers; do
    if [ "$profile" = --rcs-tip ]; then
        tar -xjOf "/media/$source_archive" "e3/$file,v" > "$file,v"
        co -q -ko -p "./$file,v" > "$file"
    else
        tar -xzOf "/media/$source_archive" "e3/$file" > "$file"
    fi
done
# GNU C++98 needs standard stream headers and explicit template specializations.
sed -i -E 's@#include [<"](iostream|fstream|iomanip).h[>"]@#include <\1>\nusing namespace std;@' *.cc *.h
sed -i -e 's/e3MacroOpTemplateClass::e3MacroOpTemplateClass()/e3MacroOpTemplateClass()/' \
    -e 's/^  void opcode_classname::/  template<> void opcode_classname::/' \
    -e 's/^  int opcode_classname::/  template<> int opcode_classname::/' macroop.h
sed -i -E 's/^(void|int) ([A-Z_0-9]+::(execute|disassemble))/template<> \1 \2/' mainops.cc
if [ "$profile" = --rcs-tip ]; then
    sed -i 's/unsigned long old_fmtflags/std::ios_base::fmtflags old_fmtflags/;s/_IO_wchar_t old_fill/char old_fill/' macros.h
    sed -i 's/load_band->read(where, num_bytes)/load_band->read(static_cast<char *>(where), num_bytes)/' band.cc
    # In stream insertions the historical library accepted format flags as manipulators.
    sed -i -E 's/<< ios::(oct|dec|hex)/<< std::\1/g' *.h *.cc
fi
printf '#include <iostream>\nusing namespace std;\n' > stream-compat.h
g++ -include stream-compat.h -std=gnu++98 -DE3_LITTLE_ENDIAN_PLATFORM -DPARANOID -include cstdio \
    -include cstring -include cstdlib -Wno-write-strings *.cc -o e3
bzip2 -dc /media/N928.LOAD.bz2 > N928.LOAD
stdbuf -oL ./e3
