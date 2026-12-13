"""Opt-in Linux x86_64 oracle: native Maiko copy loop, stopped before bytecode."""

import hashlib
import io
import os
from pathlib import Path
import platform
import re
import shutil
import struct
import subprocess
import tarfile
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "build/research"
MAIKO = RESEARCH / "med-vm/maiko"
PIN = "9259716e9a797fefcdb59b6418b00f434c48dc40"
RELEASE = "medley-261130-635f9f8f_260319-9259716e"
FULL = RESEARCH / "medley-dist" / RELEASE / "medley/loadups/full.sysout"
FULL_SHA = "895cf07709bed03c6f8c299ea465571ce1025d95ec193deda85aea57e22d2c1b"
PAGE = 512
PROBE_VPS = (0, 583, 768, 0x200, 0x1400)

# Only the disposable build is augmented. The disabled-backend symbol is
# required at link time by bbtsub.c, but must never be called by this probe.
CMAKE_TARGET = """
add_executable(sysout_oracle src/main.c vdate.c ${MAIKO_SRCS})
target_compile_definitions(sysout_oracle PRIVATE ${MAIKO_DEFINITIONS})
target_compile_options(sysout_oracle PRIVATE -Wno-error=implicit-function-declaration)
target_include_directories(sysout_oracle PRIVATE inc)
target_link_libraries(sysout_oracle PRIVATE ${MAIKO_LIBRARIES})
"""
C_PROBE = r"""
#if RELEASE != 351 || !defined(BIGVM) || !defined(BIGBIGVM) || !defined(BYTESWAP) || \
    defined(XWINDOW) || defined(SDL) || defined(INIT) || defined(NOVERSION) || \
    defined(MAIKO_ENABLE_ETHERNET) || defined(MAIKO_ENABLE_NETHUB)
#error Unexpected Maiko oracle build profile
#endif

int in_display_segment(DLword *unused) { (void)unused; _Exit(97); }

static void oracle_exit(void) { _Exit(fflush(stdout) != 0); }

static void oracle_pages(void) {
  const unsigned vps[] = {0, 583, 768, 0x200, 0x1400};
  for (unsigned i = 0; i < sizeof(vps) / sizeof(vps[0]); ++i) {
    unsigned vp = vps[i];
    if (vp >= sysout_size * 2048) _Exit(98);
    const unsigned char *p = (const unsigned char *)Lisp_world + vp * 512;
    printf("ORACLE page %u ", vp);
    for (unsigned j = 0; j < 512; ++j) printf("%02x", (unsigned)p[j]);
    putchar('\n');
  }
}

static void oracle_phase(const char *phase) {
  printf("ORACLE %s %u %u %u\n", phase, sysout_size,
         (unsigned)InterfacePage->process_size, (unsigned)InterfacePage->dllastvmempage);
}

"""


def digest(data):
    return hashlib.sha256(data).hexdigest()


def synthetic():
    """Loader-valid, deliberately not bootable; two differing repeated VPs."""
    data = bytearray(PAGE * 7)
    data[:PAGE] = b"skip" * (PAGE // 4)
    struct.pack_into(">H", data, PAGE + 16, 35010)
    struct.pack_into(">H", data, PAGE + 20, 35010)
    struct.pack_into(">H", data, PAGE + 30, 0x15E3)
    struct.pack_into(">H", data, PAGE + 118, 3)
    struct.pack_into(">IiiI", data, PAGE + 160, 131071, 7, 0, 64)
    struct.pack_into(">8I", data, 2 * PAGE,
                     0xAABBCCDD, 0xFFFF1234, 0x1400, 0x200, 768, 583, 768, 583)
    for fp, payload in zip(range(3, 7), (b"old1", b"old2", bytes(range(1, 9)), b"new2")):
        data[fp * PAGE : (fp + 1) * PAGE] = payload * (PAGE // len(payload))
    return bytes(data)


def overlay_samples(data):
    """Logical expected bytes; independently replay just the sampled destinations."""
    file_pages = len(data) // PAGE
    table = (int.from_bytes(data[630:632], "big") - 1) * PAGE + 4
    selected = {vp: bytes(PAGE) for vp in PROBE_VPS}
    for fp, (vp,) in enumerate(struct.iter_unpack(">I", data[table:table + 4 * file_pages])):
        if vp in selected:
            selected[vp] = data[fp * PAGE : (fp + 1) * PAGE]
    return selected


def reverse_cells(page):
    return b"".join(page[i : i + 4][::-1] for i in range(0, PAGE, 4))


def insert_once(text, original, replacement):
    if text.count(original) != 1:
        raise ValueError(f"unexpected pinned-source anchor: {original!r}")
    return text.replace(original, replacement, 1)


@unittest.skipUnless(os.environ.get("MEDLEY_SYSOUT_ORACLE") == "1", "opt-in native oracle")
class NativeSysoutOracle(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if (platform.system(), platform.machine()) != ("Linux", "x86_64"):
            raise unittest.SkipTest("oracle assembles the Linux x86_64 headless profile")
        for command in ("git", "cmake", "ninja", "cc", "ldd"):
            if shutil.which(command) is None:
                raise RuntimeError(f"opt-in oracle requires {command}")
        data = FULL.read_bytes()
        if len(data) != 11_510_272 or digest(data) != FULL_SHA:
            raise ValueError("the full.sysout release artifact does not match the pinned hash")
        cls.full = data
        scratch = tempfile.TemporaryDirectory(prefix="sysout-oracle-", dir=RESEARCH)
        cls.addClassCleanup(scratch.cleanup)
        cls.scratch = Path(scratch.name)
        src = cls.scratch / "maiko"
        src.mkdir()
        archive = subprocess.check_output(["git", "-C", MAIKO, "archive", PIN], timeout=20)
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            tar.extractall(src, filter="data")
        main = src / "src/main.c"
        text = main.read_text()
        for old, new in (
            ("int main(int argc, char *argv[])", C_PROBE + "int main(int argc, char *argv[])"),
            ("  sysout_size = sysout_loader(sysout_name, sysout_size);",
             "  sysout_size = sysout_loader(sysout_name, sysout_size);\n"
             '  printf("ORACLE loader-return %u\\n", sysout_size);\n'
             "  oracle_pages();\n"
             '  if (!getenv("SYSOUT_ORACLE_HANDOFF")) oracle_exit();'),
            ("  init_ifpage(sysout_size); /* init interface page */",
             '  oracle_phase("before-init-ifpage");\n'
             "  init_ifpage(sysout_size); /* init interface page */\n"
             '  oracle_phase("after-init-ifpage");'),
            ("  dispatch();", '  oracle_phase("before-dispatch");\n  oracle_exit();'),
        ):
            text = insert_once(text, old, new)
        main.write_text(text)
        with (src / "CMakeLists.txt").open("a") as cmake:
            cmake.write(CMAKE_TARGET)
        build = cls.scratch / "build"
        for args in (
            ["cmake", "-S", src, "-B", build, "-G", "Ninja", "-DCMAKE_BUILD_TYPE=Debug",
             "-DMAIKO_RELEASE=351", "-DMAIKO_DISPLAY_X11=OFF", "-DMAIKO_DISPLAY_SDL=OFF",
             "-DMAIKO_NETWORK_TYPE=NONE"],
            ["cmake", "--build", build, "--target", "sysout_oracle", "--parallel", "4"],
        ):
            proc = subprocess.run(args, capture_output=True, text=True, timeout=120)
            if proc.returncode:
                raise RuntimeError(f"oracle build failed:\n{proc.stdout[-8000:]}\n{proc.stderr[-8000:]}")
        cls.exe = build / "sysout_oracle"
        print(f"Maiko headless oracle binary SHA-256: {digest(cls.exe.read_bytes())}", flush=True)
        dependencies = subprocess.check_output([shutil.which("ldd"), cls.exe],
                                               text=True, timeout=5,
                                               env={"PATH": os.defpath, "LC_ALL": "C"})
        for line in dependencies.splitlines():
            match = re.search(r"(?:^|=>)\s*(/[^\s]+)\s+\(", line)
            if match:
                path = Path(match[1])
                print(f"  {path.name} SHA-256: {digest(path.read_bytes())}", flush=True)

    def run_oracle(self, data, *options, handoff=False):
        self.assertTrue(data == self.full or (not handoff and data == synthetic()),
                        "only the two controlled fixtures are admitted")
        with tempfile.TemporaryDirectory(prefix="input-", dir=self.scratch) as directory:
            image = Path(directory) / "fixture.sysout"
            image.write_bytes(data)
            image.chmod(0o400)
            env = {"HOME": directory, "TMPDIR": directory, "LC_ALL": "C"}
            if handoff:
                env["SYSOUT_ORACLE_HANDOFF"] = "1"
            result = subprocess.run([self.exe, image, "-NF", *options], cwd=directory, env=env,
                                    capture_output=True, text=True, timeout=10)
            self.assertEqual(image.read_bytes(), data)
            self.assertEqual(sorted(p.name for p in Path(directory).iterdir()), [image.name])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertEqual(digest(FULL.read_bytes()), FULL_SHA)
        pages = {}
        phases = []
        for line in result.stdout.splitlines():
            if line.startswith("ORACLE page "):
                match = re.fullmatch(r"ORACLE page (\d+) ([0-9a-f]{1024})", line)
                self.assertIsNotNone(match)
                vp = int(match[1])
                self.assertNotIn(vp, pages)
                pages[vp] = bytes.fromhex(match[2])
            elif line.startswith("ORACLE "):
                phases.append(line.removeprefix("ORACLE "))
        logical = {vp: reverse_cells(page) for vp, page in pages.items()}
        expected = overlay_samples(data)
        self.assertEqual(logical.keys(), expected.keys())
        for vp in expected:
            self.assertTrue(logical[vp] == expected[vp],
                            f"VP {vp}: expected SHA-256 {digest(expected[vp])}, "
                            f"got {digest(logical[vp])}")
        print(f"\nfixture={digest(data)}; phases={phases}; canonical page SHA-256: "
              f"{[(vp, digest(logical[vp])) for vp in sorted(logical)]}", flush=True)
        return pages, phases

    def test_shipped_image_load_only(self):
        _, phases = self.run_oracle(self.full)
        self.assertEqual(phases, ["loader-return 64"])

    def test_differing_repeated_destinations_load_only(self):
        data = synthetic()
        pages, phases = self.run_oracle(data)
        self.assertEqual(phases, ["loader-return 64"])
        self.assertEqual(pages[768][:8], b"\x04\x03\x02\x01\x08\x07\x06\x05")
        self.assertEqual(pages[583], b"2wen" * 128)
        self.assertEqual(pages[0], bytes(PAGE))

    def test_shipped_image_handoff(self):
        for options, capacity, last in (((), 64, 131071), (("-m", "256"), 256, 524287)):
            with self.subTest(options=options):
                _, phases = self.run_oracle(self.full, *options, handoff=True)
                self.assertEqual(phases, [f"loader-return {capacity}",
                                          f"before-init-ifpage {capacity} 64 131071",
                                          f"after-init-ifpage {capacity} {capacity} {last}",
                                          f"before-dispatch {capacity} {capacity} {last}"])


if __name__ == "__main__":
    unittest.main()
