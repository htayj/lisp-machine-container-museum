#!/bin/sh
set -eu
umask 077
ulimit -c 0
cd /media
sha256sum -c <<'HASHES'
0da305eaa175cc7514eb71d464c2580b5e1418f2d53dd53e947042dd66d74f6b  e3.tar.gz
b596234521b9c1fe76d429922ae791cfd756cdf193274822be35351fba52a269  N928.LOAD.bz2
HASHES
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
# Select the source files only. The tarball also contains historical documents.
for file in app band e3 lispm macroop mainops memmap memobj types word; do
    tar -xzOf /media/e3.tar.gz "e3/$file.cc" > "$file.cc"
done
for file in app band config lispm macroop macros memmap memobj types word; do
    tar -xzOf /media/e3.tar.gz "e3/$file.h" > "$file.h"
done
# GNU C++98 needs standard stream headers and explicit template specializations.
sed -i -E 's@#include <(iostream|fstream|iomanip).h>@#include <\1>\nusing namespace std;@' *.cc *.h
sed -i -e 's/e3MacroOpTemplateClass::e3MacroOpTemplateClass()/e3MacroOpTemplateClass()/' \
    -e 's/^  void opcode_classname::/  template<> void opcode_classname::/' \
    -e 's/^  int opcode_classname::/  template<> int opcode_classname::/' macroop.h
sed -i -E 's/^(void|int) ([A-Z_0-9]+::(execute|disassemble))/template<> \1 \2/' mainops.cc
g++ -std=gnu++98 -DE3_LITTLE_ENDIAN_PLATFORM -DPARANOID -include cstdio \
    -include cstring -include cstdlib -Wno-write-strings *.cc -o e3
bzip2 -dc /media/N928.LOAD.bz2 > N928.LOAD
stdbuf -oL ./e3
