"""Opt-in Maiko host-files oracle (upstream C, not a booted Medley image).

Set MAIKO_SOURCE to a Git checkout containing the pinned commit and CC to a
C compiler if needed. Requires Linux/x86-64, hard links, and libc strlcpy/strlcat
(glibc >= 2.38), or set MAIKO_ORACLE_LIBBSD=1 for libbsd development headers.
No download, emulator launch, or source-tree writes. The original Git blobs
are exported into ignored, temporary build/research/med-io/ storage.
"""

import os
from pathlib import Path
import platform
import shlex
import shutil
import subprocess
import tempfile
import unittest


MAIKO = "9259716e9a797fefcdb59b6418b00f434c48dc40"
ROOT = Path(__file__).resolve().parents[1]
SCRATCH = ROOT / "build/research/med-io"

# Adapter only: a synthetic thin-string heap and native cells, plus a simple
# line protocol. All conversion, recognition, open, and close bodies are Maiko's.
DRIVER = r"""
#include "version.h"
#include "adr68k.h"
#include "dskdefs.h"
#include "lsptypes.h"
#include "locfile.h"
#include "ufsdefs.h"
#include <fcntl.h>
#include <setjmp.h>
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

_Alignas(4) static DLword arena[8192];
DLword *Lisp_world = arena;
jmp_buf jmpbuf;
unsigned int TIMEOUT_TIME = 0;  /* The process has an external timeout instead. */
int error(const char *s) { fputs(s, stderr); abort(); }

/* Optional fault at the native open boundary, after version maintenance. */
static int deny_open;
int __real_open(const char *, int, ...);
int __wrap_open(const char *path, int flags, ...) {
  if (deny_open) { errno = EACCES; return -1; }
  if (!(flags & O_CREAT)) return __real_open(path, flags);
  va_list args;
  va_start(args, flags);
  int mode = va_arg(args, int);
  va_end(args);
  return __real_open(path, flags, mode);
}

enum { INPUT = 16, OUTPUT = 32, SRC = 256, DST = 4096,
       DATE = 64, SIZE = 66, ERR = 68 };

static void string_at(LispPTR cell, LispPTR base, const char *text) {
  OneDArray *a = (void *)NativeAligned4FromLAddr(cell);
  a->base = base;
  a->typenumber = THIN_CHAR_TYPENUMBER;
  a->offset = 0;
  a->fillpointer = strlen(text);
  char *out = (char *)NativeAligned2FromLAddr(base);
  for (; *text; ++text, ++out) *BYTEPTR(out) = *text;
}

int main(int argc, char **argv) {
  if (argc != 5 && argc != 6) return 2;
  if (!strcmp(argv[1], "encode")) {
    char out[4096];
    if (unixpathname(argv[3], out, sizeof(out), !strcmp(argv[2], "dsk"), 0))
      puts(out);
    else
      puts("NIL");
    return 0;
  }
  if (!strcmp(argv[1], "decode")) {
    char out[4096];
    if (strlen(argv[4]) >= sizeof(out)) return 2;
    strcpy(out, argv[4]);
    if (lisppathname(argv[3], out, sizeof(out), 0, !strcmp(argv[2], "dsk")))
      puts(out);
    else
      puts("NIL");
    return 0;
  }
  int mode = atoi(argv[4]);
  if (mode < 0 || mode > 5 || mode == 4) return 2;
  if (!strcmp(argv[1], "recognize")) {
    string_at(INPUT, SRC, argv[3]);
    string_at(OUTPUT, DST, "");
    LispPTR a[] = {INPUT, S_POSITIVE | mode, OUTPUT, ERR};
    LispPTR result = !strcmp(argv[2], "dsk") ? DSK_getfilename(a) : UFS_getfilename(a);
    if (!result) { puts("NIL"); return 0; }
    char *out = (char *)NativeAligned2FromLAddr(DST);
    for (unsigned len = result & 0xffff; len; --len, ++out) putchar(*BYTEPTR(out));
    puts("");
  } else if (!strcmp(argv[1], "put") || !strcmp(argv[1], "put-denied") ||
             !strcmp(argv[1], "get")) {
    deny_open = !strcmp(argv[1], "put-denied");
    int output = deny_open || !strcmp(argv[1], "put");
    string_at(INPUT, SRC, argv[3]);
    LispPTR a[] = {INPUT, S_POSITIVE | mode, output ? ACCESS_OUTPUT : ACCESS_INPUT,
                   DATE, SIZE, ERR};
    LispPTR result = COM_openfile(a);
    if (!result) { puts("NIL"); return 0; }
    int fd = result & 0xffff;
    if (output) {
      const char *payload = argc == 6 ? argv[5] : "new\n";
      size_t len = strlen(payload);
      if (write(fd, payload, len) != (ssize_t)len) return 3;
    } else {
      char buf[256];
      ssize_t n;
      while ((n = read(fd, buf, sizeof(buf))) > 0) {
        if (fwrite(buf, 1, n, stdout) != (size_t)n) return 3;
      }
      if (n < 0) return 3;
    }
    LispPTR close_args[] = {INPUT, result, S_POSITIVE, ERR};
    if (!COM_closefile(close_args)) return 3;
    if (output) puts("OK");
  } else return 2;
  return 0;
}
"""


@unittest.skipUnless(os.environ.get("MAIKO_SOURCE"), "set MAIKO_SOURCE for the upstream oracle")
@unittest.skipUnless(platform.system() == "Linux" and platform.machine() == "x86_64",
                     "oracle profile is Linux/x86-64")
class MedleyHostFilesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        src = Path(os.environ["MAIKO_SOURCE"]).resolve(strict=True)
        cc = shlex.split(os.environ.get("CC", "cc"))
        if not cc or not shutil.which(cc[0]):
            raise RuntimeError("MAIKO_SOURCE was set but no C compiler was found (set CC)")
        SCRATCH.mkdir(parents=True, exist_ok=True)
        work = tempfile.TemporaryDirectory(prefix="oracle-", dir=SCRATCH)
        cls.addClassCleanup(work.cleanup)
        work = Path(work.name)
        # Use Git objects, not the possibly edited worktree; no archive overlay.
        files = subprocess.check_output(
            ["git", "-C", str(src), "ls-tree", "-r", "--name-only", MAIKO,
             "inc", "src/dsk.c", "src/ufs.c"], text=True, timeout=30).splitlines()
        with subprocess.Popen(["git", "-C", str(src), "archive", MAIKO, "inc",
                               "src/dsk.c", "src/ufs.c"], stdout=subprocess.PIPE) as archive:
            subprocess.run(["tar", "-x", "-C", str(work), "--", *files],
                           stdin=archive.stdout, check=True, timeout=30)
            if archive.wait(timeout=30):
                raise RuntimeError("could not export pinned Maiko Git objects")
        (work / "driver.c").write_text(DRIVER)
        cls.oracle = work / "oracle"
        cls.work = work
        use_bsd = os.environ.get("MAIKO_ORACLE_LIBBSD") == "1"
        bsd_include = ["-include", "bsd/string.h"] if use_bsd else []
        bsd_lib = ["-lbsd"] if use_bsd else []
        subprocess.run([*cc, "-std=gnu11", "-O0", "-DRELEASE=351", "-Iinc",
                        "-ffunction-sections", "-fdata-sections", *bsd_include,
                        "driver.c", "src/dsk.c", "src/ufs.c", "-Wl,--gc-sections,--wrap=open",
                        *bsd_lib, "-o", str(cls.oracle)], cwd=work, check=True, timeout=60)

    def setUp(self):
        fixture = tempfile.TemporaryDirectory(prefix="fixture-", dir=self.work)
        self.addCleanup(fixture.cleanup)
        self.directory = Path(fixture.name) / "MixedDir"
        self.directory.mkdir()
        self.lisp_dir = ".>MixedDir>"
        self.resolved = "<" + str(self.directory).lstrip("/").replace("/", ">") + ">"

    def run_oracle(self, op, device, name, value=0, *args):
        return subprocess.check_output([self.oracle, op, device, name, str(value), *args],
                                       cwd=self.directory.parent, timeout=5,
                                       env={**os.environ, "LC_ALL": "C"})

    def recognize(self, name, mode, device="dsk"):
        result = self.run_oracle("recognize", device, self.lisp_dir + name, mode)
        return result.decode().removesuffix("\n").removeprefix(self.resolved)

    def put(self, name, mode, device="DSK", *, payload="new\n"):
        name = "{" + device + "}" + self.lisp_dir + name
        self.assertEqual(self.run_oracle("put", device.lower(), name, mode, payload), b"OK\n")

    def get(self, name, mode=0, device="DSK"):
        name = "{" + device + "}" + self.lisp_dir + name
        return self.run_oracle("get", device.lower(), name, mode)

    def host_file(self, name, content=b"old\x00\r\n"):
        (self.directory / name).write_bytes(content)

    def assert_link(self, first, second):
        self.assertTrue((self.directory / first).samefile(self.directory / second))

    def test_name_codec(self):
        for device, inp, host, lisp in [
            ("dsk", "Folder>foo.;0003", "/Folder/foo.~3~", "<Folder>foo.;3"),
            ("dsk", "Folder>foo.;0", "/Folder/foo", "<Folder>foo.;1"),
            ("dsk", "Folder>foo'..;2", "/Folder/foo..~2~", "<Folder>foo'..;2"),
            ("dsk", "Folder>a';b'>c''d.txt;2", "/Folder/a;b>c'd.txt.~2~", "<Folder>a';b'>c''d.txt;2"),
            ("unix", "Folder>foo.;2", "/Folder/foo.;2", "<Folder>foo.';2"),
            ("unix", "Folder>foo.~3~", "/Folder/foo.~3~", "<Folder>foo.~3~"),
            ("unix", "Folder>foo.~0003~", "/Folder/foo.~3~", "<Folder>foo.~3~"),
            ("unix", "Folder>..hidden.txt", "/Folder/.hidden.txt", "<Folder>.hidden.txt"),
            ("dsk", "Folder>foo.~12x~", "/Folder/foo.~12x~", "<Folder>foo.~12x~;1"),
            ("unix", "<", "/", "<"),
        ]:
            with self.subTest(device=device, inp=inp):
                self.assertEqual(self.run_oracle("encode", device, inp), (host + "\n").encode())
                self.assertEqual(self.run_oracle("decode", device, host, inp), (lisp + "\n").encode())
        self.assertEqual(self.run_oracle("decode", "unix", "/Folder/a.b.c", "Folder>a'.b.c"),
                         b"<Folder>a'.b.c\n")
        self.assertEqual(self.run_oracle("decode", "unix", "/Folder/a.b.c", "Folder>a.b.c"),
                         b"<Folder>a.b.c\n")
        self.assertEqual(self.run_oracle("decode", "unix", "/Folder/foo.~003~", "Folder>foo.~003~"),
                         b"<Folder>foo.~003~\n")

    def test_unix_literal_and_case(self):
        self.host_file("Camel.txt.~3~")
        self.assertEqual(self.recognize("Camel.txt.~3~", 0, "unix"), "Camel.txt.~3~")
        self.assertEqual(self.recognize("camel.txt.~3~", 0, "unix"), "NIL")
        self.assertEqual(self.recognize("DoesNotExist", 2, "unix"), "DoesNotExist.")
        self.assertEqual(self.recognize("DoesNotExist", 3, "unix"), "DoesNotExist.")
        self.assertEqual(self.get("Camel.txt.~3~", device="UNIX"), b"old\x00\r\n")
        self.put("Camel.txt", 2, "UNIX")
        self.assertEqual((self.directory / "Camel.txt").read_bytes(), b"new\n")
        self.assertFalse((self.directory / "Camel.txt").samefile(self.directory / "Camel.txt.~3~"))
        self.host_file("Padded.txt.~003~")
        self.assertEqual(self.recognize("Padded.txt.~003~", 0, "unix"), "NIL")
        self.assertEqual(self.recognize("Padded.txt;3", 0), "Padded.txt;3")
        self.assertEqual(self.get("Padded.txt;3"), b"old\x00\r\n")

    def test_dsk_recognition_and_external_file(self):
        self.lisp_dir = ".>mixeddir>"
        self.host_file("Camel.txt.~10~", b"ten")
        self.host_file("Camel.txt.~2~", b"two")
        self.assertEqual(self.recognize("camel.txt", 0), "Camel.txt;10")
        self.assertEqual(self.recognize("camel.txt", 1), "Camel.txt;2")
        self.assertEqual(self.recognize("camel.txt", 2), "Camel.txt;11")
        self.assertEqual(self.recognize("camel.txt", 3), "Camel.txt;10")
        self.assertEqual(self.recognize("camel.txt;10", 2), "Camel.txt;10")
        self.assertEqual(self.recognize("camel.txt;7", 0), "NIL")
        self.assertEqual(self.recognize("camel.txt;7", 3), "Camel.txt;7")
        self.host_file("Camel.txt", b"external")
        self.assertEqual(self.recognize("camel.txt", 0), "Camel.txt;11")
        self.assertEqual(self.recognize("camel.txt", 1), "Camel.txt;2")
        self.assertEqual(self.recognize("camel.txt;11", 1), "Camel.txt;11")
        self.assertEqual(self.recognize("camel.txt", 2), "Camel.txt;12")
        self.assertEqual(self.get("Camel.txt;11"), b"external")
        self.assertFalse((self.directory / "Camel.txt.~11~").exists())
        self.put(self.recognize("Camel.txt", 2), 2)
        self.assertEqual((self.directory / "Camel.txt.~11~").read_bytes(), b"external")
        self.assert_link("Camel.txt", "Camel.txt.~12~")
        self.assertEqual(self.get("Camel.txt"), b"new\n")

    def test_dsk_create_roundtrip_and_overwrite(self):
        self.assertEqual(self.recognize("Fresh", 0), "NIL")
        self.assertEqual(self.recognize("Fresh", 2), "Fresh.;1")
        self.put("Fresh.;1", 2)
        self.assertEqual({p.name for p in self.directory.iterdir()}, {"Fresh"})
        self.assertEqual(self.get("Fresh.;1"), b"new\n")
        self.host_file("Fresh", b"first\x00\r\n")
        self.assertEqual(self.recognize("fresh;01", 0), "fresh.;1")
        self.assertEqual(self.recognize("fresh", 2), "Fresh.;2")
        bare = self.directory / "Fresh"
        first = self.directory / "Fresh.~1~"
        second = self.directory / "Fresh.~2~"
        original_inode = bare.stat().st_ino
        self.put("Fresh.;2", 2)
        second_inode = second.stat().st_ino
        self.assertNotEqual(original_inode, second_inode)
        self.assertEqual(first.read_bytes(), b"first\x00\r\n")
        self.assertEqual(self.get("fresh"), b"new\n")
        self.put("Fresh.;1", 2, payload="rewrite old\n")  # NEW does not protect existing versions.
        self.assertEqual(first.read_bytes(), b"rewrite old\n")
        self.assertEqual(second.read_bytes(), b"new\n")
        self.assertEqual(bare.read_bytes(), b"new\n")
        self.assertEqual((first.stat().st_ino, first.stat().st_nlink), (original_inode, 1))
        self.assertEqual((second.stat().st_ino, second.stat().st_nlink), (second_inode, 2))
        self.assertEqual(bare.stat().st_nlink, 2)
        self.assert_link("Fresh", "Fresh.~2~")

    def test_dsk_stale_latest_alias_and_non(self):
        self.host_file("Test.~2~", b"two")
        self.host_file("Test.~4~", b"four")
        os.link(self.directory / "Test.~2~", self.directory / "Test")
        self.assertEqual(self.recognize("Test", 0), "Test.;4")
        self.assertEqual(self.recognize("Test", 5), "Test.")
        self.assertEqual(self.get("Test.;4"), b"four")
        self.assert_link("Test", "Test.~2~")  # Reads do not repair aliases.
        self.put("Test.;5", 2)
        self.assert_link("Test", "Test.~5~")
        self.assertEqual((self.directory / "Test.~2~").read_bytes(), b"two")
        self.assertEqual(self.recognize("missing>newfile", 0), "NIL")
        self.assertEqual(self.recognize("missing>newfile", 5), "NIL")
        self.assertEqual(self.recognize("missing>newfile", 2), "missing>newfile.;1")

    def test_dsk_pre_repair_remains_if_native_open_fails(self):
        for stem, bare in [("Missing", False), ("Stale", True)]:
            with self.subTest(stem=stem):
                self.host_file(stem + ".~2~", b"two")
                self.host_file(stem + ".~4~", b"four")
                if bare:
                    os.link(self.directory / (stem + ".~2~"), self.directory / stem)
                result = self.run_oracle("put-denied", "dsk", "{DSK}" + self.lisp_dir + stem + ";5", 2)
                self.assertEqual(result, b"NIL\n")
                self.assertFalse((self.directory / (stem + ".~5~")).exists())
                self.assert_link(stem, stem + ".~4~")
                self.assertEqual((self.directory / (stem + ".~2~")).read_bytes(), b"two")


if __name__ == "__main__":
    unittest.main()
