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
#include <sys/stat.h>
#include <unistd.h>

_Alignas(4) static DLword arena[8192];
DLword *Lisp_world = arena;
jmp_buf jmpbuf;
unsigned int TIMEOUT_TIME = 0;  /* The process has an external timeout instead. */
int error(const char *s) { fputs(s, stderr); abort(); }

/* Faults are enabled only by explicit commands, on disposable fixtures. */
static int deny_open, deny_link, stop_at_link, deny_fstat, freeze_mtime;
static int native_fd = -1, link_already_exists;
int __real_open(const char *, int, ...);
int __real_link(const char *, const char *);
int __real_fstat(int, struct stat *);
int __real_stat(const char *, struct stat *);
int __wrap_open(const char *path, int flags, ...) {
  if (deny_open) { errno = EACCES; return -1; }
  if (!(flags & O_CREAT)) return native_fd = __real_open(path, flags);
  va_list args;
  va_start(args, flags);
  int mode = va_arg(args, int);
  va_end(args);
  return native_fd = __real_open(path, flags, mode);
}
int __wrap_link(const char *from, const char *to) {
  /* Never trigger on pre-repair (the source has an uninitialized fd there). */
  if (native_fd >= 0 && stop_at_link) _exit(77);
  if (native_fd >= 0 && deny_link) { errno = EACCES; return -1; }
  int result = __real_link(from, to);
  if (result == -1 && errno == EEXIST) link_already_exists = 1;
  return result;
}
int __wrap_fstat(int fd, struct stat *st) {
  if (deny_fstat && fd == native_fd) { errno = EIO; return -1; }
  return __real_fstat(fd, st);
}
int __wrap_stat(const char *path, struct stat *st) {
  int result = __real_stat(path, st);
  if (!result && freeze_mtime && S_ISDIR(st->st_mode)) {
    const char *leaf = strrchr(path, '/');
    if (leaf && !strcmp(leaf, "/MixedDir")) st->st_mtim = (struct timespec){123, 456};
  }
  return result;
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

static void recognize(const char *device, const char *name, int mode) {
  string_at(INPUT, SRC, name);
  string_at(OUTPUT, DST, "");
  LispPTR a[] = {INPUT, S_POSITIVE | mode, OUTPUT, ERR};
  LispPTR result = !strcmp(device, "dsk") ? DSK_getfilename(a) : UFS_getfilename(a);
  if (!result) { puts("NIL"); return; }
  char *out = (char *)NativeAligned2FromLAddr(DST);
  for (unsigned len = result & 0xffff; len; --len, ++out) putchar(*BYTEPTR(out));
  puts("");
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
    recognize(argv[2], argv[3], mode);
  } else if (!strcmp(argv[1], "recognize-create")) {
    /* One process, same directory and stem: add a numbered entry between calls. */
    int keep_mtime = !strcmp(argv[2], "frozen");
    if (argc != 6) return 2;
    const struct timespec first[2] = {{1700000000, 10}, {1700000000, 10}};
    const struct timespec second[2] = {{1700000000, 20}, {1700000000, 20}};
    if (utimensat(AT_FDCWD, "MixedDir", first, 0)) return 3;
    recognize("dsk", argv[3], mode);
    int fd = __real_open(argv[5], O_CREAT | O_EXCL | O_WRONLY, 0600);
    if (fd < 0 || close(fd) ||
        utimensat(AT_FDCWD, "MixedDir", keep_mtime ? first : second, 0)) return 3;
    recognize("dsk", argv[3], mode);
  } else if (!strncmp(argv[1], "put", 3) || !strcmp(argv[1], "get")) {
    deny_open = !strcmp(argv[1], "put-denied");
    deny_link = !strcmp(argv[1], "put-link-denied");
    stop_at_link = !strcmp(argv[1], "put-link-stop");
    deny_fstat = !strcmp(argv[1], "put-fstat-denied");
    freeze_mtime = !strcmp(argv[1], "put-frozen");
    int output = strcmp(argv[1], "get") != 0;
    string_at(INPUT, SRC, argv[3]);
    LispPTR a[] = {INPUT, S_POSITIVE | mode, output ? ACCESS_OUTPUT : ACCESS_INPUT,
                   DATE, SIZE, ERR};
    LispPTR result = COM_openfile(a);
    if (!result) {
      if (deny_link || deny_fstat || freeze_mtime) {
        int saved = *(int *)NativeAligned4FromLAddr(ERR);
        int closed = native_fd >= 0 && fcntl(native_fd, F_GETFD) == -1 && errno == EBADF;
        printf("NIL errno=%d fd-closed=%d link-existed=%d\n", saved, closed, link_already_exists);
      } else puts("NIL");
      return 0;
    }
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
                        "driver.c", "src/dsk.c", "src/ufs.c",
                        "-Wl,--gc-sections,--wrap=open,--wrap=link,--wrap=fstat,--wrap=stat",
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

    def test_dsk_recognition_matrix(self):
        for stem in ("Number", "Alias", "External"):
            self.host_file(stem + ".~2~", b"two")
            self.host_file(stem + ".~10~", b"ten")
        self.host_file("Bare", b"bare")
        self.host_file("External", b"external")
        os.link(self.directory / "Alias.~2~", self.directory / "Alias")
        for name, expected in [
            ("missing", (None, None, "missing;1", "missing;1", "missing")),
            ("missing;1", (None, None, "missing;1", "missing;1", "missing")),
            ("missing;7", (None, None, "missing;7", "missing;7", "missing")),
            ("bare", ("Bare;1", "Bare;1", "Bare;2", "Bare;1", "bare")),
            ("bare;1", ("bare;1", "bare;1", "bare;1", "bare;1", "bare")),
            ("bare;2", (None, None, "bare;2", "bare;2", "bare")),
            ("number", ("Number;10", "Number;2", "Number;11", "Number;10", "number")),
            ("number;2", ("Number;2", "Number;2", "Number;2", "Number;2", "number")),
            ("number;7", (None, None, "Number;7", "Number;7", "number")),
            ("alias", ("Alias;10", "Alias;2", "Alias;11", "Alias;10", "alias")),
            ("alias;2", ("Alias;2", "Alias;2", "Alias;2", "Alias;2", "alias")),
            ("alias;7", (None, None, "Alias;7", "Alias;7", "alias")),
            ("external", ("External;11", "External;2", "External;12", "External;11", "external")),
            ("external;11", ("External;11", "External;11", "External;11", "External;11", "external")),
            ("external;7", (None, None, "External;7", "External;7", "external")),
            ("absent>leaf", (None, None, "absent>leaf;1", "absent>leaf;1", None)),
        ]:
            for mode, want in zip((0, 1, 2, 3, 5), expected, strict=True):
                with self.subTest(name=name, mode=mode):
                    # The expected table omits the marker for an empty extension.
                    leaf, sep, version = (want or "").partition(";")
                    rendered = leaf + "." + sep + version if want else "NIL"
                    self.assertEqual(self.recognize(name, mode), rendered)
        self.assert_link("Alias", "Alias.~2~")
        self.assertFalse((self.directory / "External.~11~").exists())

    def test_dsk_failed_relink_after_successful_open(self):
        for stem, op in [("Denied", "put-link-denied"), ("Stopped", "put-link-stop")]:
            with self.subTest(op=op):
                self.host_file(stem + ".~2~", b"two")
                self.host_file(stem + ".~4~", b"four")
                os.link(self.directory / (stem + ".~2~"), self.directory / stem)
                # Existing version 2 skips pre-repair. Post-repair unlinks bare,
                # then attempts to link 4. It must not undo the earlier truncate.
                name = "{DSK}" + self.lisp_dir + stem + ";2"
                if op == "put-link-stop":
                    with self.assertRaises(subprocess.CalledProcessError) as stopped:
                        self.run_oracle(op, "dsk", name, 2)
                    self.assertEqual(stopped.exception.returncode, 77)
                else:
                    self.assertEqual(self.run_oracle(op, "dsk", name, 2),
                                     b"NIL errno=0 fd-closed=1 link-existed=0\n")
                self.assertFalse((self.directory / stem).exists())
                self.assertEqual((self.directory / (stem + ".~2~")).read_bytes(), b"")
                self.assertEqual((self.directory / (stem + ".~4~")).read_bytes(), b"four")

    def test_dsk_final_fstat_failure_after_mkdir_open_repair(self):
        name = "{DSK}" + self.lisp_dir + "Created>Child>Fresh;2"
        self.assertEqual(self.run_oracle("put-fstat-denied", "dsk", name, 2),
                         b"NIL errno=0 fd-closed=1 link-existed=0\n")
        child = self.directory / "Created" / "Child"
        bare, numbered = child / "Fresh", child / "Fresh.~2~"
        self.assertEqual(bare.read_bytes(), b"")
        self.assertTrue(bare.samefile(numbered))

    def test_dsk_version_cache_between_calls(self):
        for stem, time_mode, expected_second in [("Advance", "advance", 4), ("Hold", "frozen", 2)]:
            with self.subTest(time_mode=time_mode):
                self.host_file(stem + ".~2~", b"two")
                result = self.run_oracle("recognize-create", time_mode, self.lisp_dir + stem, 0,
                                         "MixedDir/" + stem + ".~4~").decode().splitlines()
                self.assertEqual(result, [self.resolved + f"{stem}.;2",
                                          self.resolved + f"{stem}.;{expected_second}"])
                self.assertTrue((self.directory / (stem + ".~4~")).exists())
                self.assertEqual(self.recognize(stem, 0), stem + ".;4")

    def test_dsk_version_cache_within_create(self):
        self.host_file("Frozen.~2~", b"two")
        self.host_file("Frozen.~4~", b"four")
        self.assertEqual(self.run_oracle("put-frozen", "dsk", "{DSK}" + self.lisp_dir + "Frozen;5", 2),
                         b"NIL errno=0 fd-closed=1 link-existed=1\n")
        # Pre-repair installed bare -> 4; the cached family still says there is
        # no bare member, so post-repair tries the same link and gets EEXIST.
        self.assert_link("Frozen", "Frozen.~4~")
        self.assertEqual((self.directory / "Frozen.~5~").read_bytes(), b"")
        self.assertEqual(self.recognize("Frozen", 0), "Frozen.;5")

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
