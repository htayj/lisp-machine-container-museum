"""Local differential oracle for the museum's Maiko integer/branch slice."""

import itertools
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRATCH = ROOT / "build/research/med-vm"
PIN = "9259716e9a797fefcdb59b6418b00f434c48dc40"
NIL, T = 0, 0x4C
BOX = 0x200
PC = 256
OPS = (set(range(104, 111)) | set(range(128, 182))
       | {100, 191, 192, 216, 217, 221, 222, 241, 254})

# Fixture and observation adapter only. Dispatch bodies, stack macros, number
# helpers and arithmetic come from the pinned Git object, not this adapter.
ADAPTER = r"""
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "version.h"
#include "arithopsdefs.h"
#include "lispemul.h"
#include "lsptypes.h"
#include "inlineC.h"
#include "tos1defs.h"

#ifndef BYTESWAP
#error This oracle selects the Maiko little-endian BYTESWAP path.
#endif
#ifndef USE_OVERFLOW_BUILTINS
#error This oracle requires compiler overflow builtins.
#endif

struct state MachineState;
_Alignas(4) static unsigned char code[65536];
static LispPTR stack[300];
_Alignas(4) static DLword types[4];
_Alignas(4) static int world[512];
DLword *MDStypetbl = types;
DLword *Lisp_world = (DLword *)world;
static int allocations;

void *createcell68k(unsigned int type) {
    if (type != TYPE_FIXP || allocations != 0) abort();
    ++allocations;
    return &world[0x200 / 2];
}

static void observe(int kind, const ByteCode *pc, LispPTR *sp, LispPTR tos) {
    printf("%d %td %d %d %d", kind, pc - (ByteCode *)code, Error_Exit,
           allocations, world[0x200 / 2]);
    for (LispPTR *cell = stack; cell < sp; ++cell) printf(" %u", *cell);
    printf(" %u\n", tos);
}

/* Provide the lexical execution context expected by the upstream macros. */
#define PCMAC (pccache - 1)
#define PCMACL pccache
#define CSTKPTR cspcache
#define CSTKPTRL cspcache

static void step(ByteCode *pccache, LispPTR *cspcache, LispPTR tscache) {
    goto dispatch;
    UFN_CALLS
op_ufn:
    observe(1, PCMAC, CSTKPTR, TOPOFSTACK);
    return;
check_interrupt:
    observe(2, PCMAC, CSTKPTR, TOPOFSTACK);
    return;
nextopcode:
    observe(0, PCMAC, CSTKPTR, TOPOFSTACK);
    return;
dispatch:
    switch (Get_BYTE_PCMAC0) {
#include "selected-cases.inc"
        default: abort();
    }
}

int main(void) {
    unsigned pc, opcode, a, b, size, irq;
    int got;
    while ((got = scanf("%u %u %u %u %u %u", &pc, &opcode, &a, &b, &size, &irq)) == 6) {
        if (pc < 128 || pc > 512 || opcode > 255 || a > 255 || b > 255 ||
            size == 0 || size > 299 || irq > 2) return 2;
        for (unsigned i = 0; i < size; ++i)
            if (scanf("%u", &stack[i]) != 1) return 2;
        code[pc ^ 3] = opcode;
        code[(pc + 1) ^ 3] = a;
        code[(pc + 2) ^ 3] = b;
        memset(&MachineState, 0, sizeof MachineState);
        /* Only atom-page lookups are exercised; all fixture atoms are nonnumeric. */
        *((DLword *)(2 ^ (UNSIGNED)types)) = TYPE_LITATOM;
        allocations = 0;
        world[0x200 / 2] = 0;
        LispPTR *sp = stack + size - 1;
        Irq_Stk_Check = irq == 1 ? 0 : irq == 2 ? (UNSIGNED)sp : UINTPTR_MAX;
        step((ByteCode *)code + pc + 1, sp, *sp);
    }
    return got == EOF && !ferror(stdin) ? 0 : 2;
}
"""


def selected_cases(source):
    """Select complete switch arms verbatim; do not reinterpret their C bodies."""
    arms = {}
    labels = list(re.finditer(r"^    case (0[0-7]+):", source, re.M))
    for first, second in itertools.pairwise(labels):
        opcode = int(first[1], 8)
        if opcode in OPS:
            if opcode in arms:
                raise ValueError(f"duplicate dispatch case {opcode}")
            arms[opcode] = source[first.start():second.start()]
    if set(arms) != OPS:
        raise ValueError(f"missing dispatch cases {OPS - set(arms)}")
    return "\n".join(arms.values())


def small(n):
    return (0xE0000 if n >= 0 else 0xF0000) + n % 65536


def fixtures():
    """Yield synthetic inputs and independent expected step-boundary traces."""
    s = (T, small(4242))

    def case(op, a=0, b=0, *, stack=s, after=None, advance=1, kind=0,
             boxed=None, irq=0, pc=PC):
        return ((pc, op, a, b, len(stack), irq, *stack),
                (kind, pc + advance, 0, int(boxed is not None),
                 boxed if boxed is not None else 0, *(stack if after is None else after)))

    yield case(254)
    yield case(100, after=(*s, s[-1]))
    yield case(191, after=s[:-1])
    for a in (0, 1, 2, 255):
        stack = tuple(map(small, range(a + 3)))
        yield case(192, a, stack=stack, after=stack[:-(a + 1)], advance=2)
    for op, value in ((104, NIL), (105, T), (106, small(0)), (107, small(1))):
        yield case(op, after=(*s, value))
    # Cover all one-byte immediates and all four alignments of the opcode.
    for a in range(256):
        yield case(108, a, after=(*s, small(a)), advance=2, pc=PC + a % 4)
        yield case(109, a, after=(*s, small(a - 256)), advance=2, pc=PC + a % 4)
    for a, b in ((0, 0), (0x12, 0x34), (0x80, 1), (255, 255)):
        for pc in range(PC, PC + 4):
            yield case(110, a, b, after=(*s, small(256 * a + b)), advance=3, pc=pc)

    for d in range(16):
        for irq in (0, 1, 2):
            yield case(128 + d, advance=0 if irq == 1 else d + 2,
                       kind=2 if irq == 1 else 0, irq=irq)
            for op, truth in ((144 + d, False), (160 + d, True)):
                for cond in (NIL, T, small(0), small(-1)):
                    taken = (cond != NIL) == truth
                    stop = taken and irq == 1
                    stack = (*s, cond)
                    yield case(op, stack=stack, after=stack if stop else s,
                               advance=0 if stop else d + 2 if taken else 1,
                               kind=2 if stop else 0, irq=irq)
    for d, irq in itertools.product((-128, -3, 0, 1, 127), (0, 1, 2)):
        yield case(176, d % 256, advance=0 if irq == 1 else d,
                   kind=2 if irq == 1 else 0, irq=irq)
        for op, cond in itertools.product(range(178, 182), (NIL, T, small(0), small(-1))):
            stack = (*s, cond)
            taken = (cond != NIL) == bool(op % 2)
            stop = taken and irq == 1
            yield case(op, d % 256, stack=stack, after=stack if stop or (taken and op >= 180) else s,
                       advance=0 if stop else d if taken else 2, kind=2 if stop else 0, irq=irq)
    for d, irq in itertools.product((0, 127, 128, 0x1234, 32767), (0, 1, 2)):
        yield case(177, d >> 8, d % 256, advance=0 if irq == 1 else d,
                   kind=2 if irq == 1 else 0, irq=irq)

    bounds = (-65536, -65535, -256, -1, 0, 1, 255, 32768, 65534, 65535)

    def arithmetic(op, args, result, *imm):
        encoded = small(result) if -65536 <= result <= 65535 else BOX
        return case(op, *imm, stack=(*s, *args), after=(*s, encoded),
                    advance=1 + len(imm), boxed=result if encoded == BOX else None)

    for left, right in itertools.product(bounds, repeat=2):
        args = (small(left), small(right))
        yield arithmetic(216, args, left + right)
        yield arithmetic(217, args, left - right)
        yield case(241, stack=(*s, *args), after=(*s, T if left > right else NIL))
    for value, n in itertools.product(bounds, (0, 1, 127, 128, 255)):
        yield arithmetic(221, (small(value),), value + n, n)
        yield arithmetic(222, (small(value),), value - n, n)
    for atom in (NIL, T):
        for op in (216, 217, 241):
            for args in ((small(123), atom), (atom, small(123)), (atom, atom)):
                yield case(op, stack=(*s, *args), kind=1, advance=0)
        for op in (221, 222):
            yield case(op, 255, stack=(*s, atom), kind=1, advance=0)


class MaikoVMOracleTest(unittest.TestCase):
    def test_selected_dispatch_against_contract(self):
        explicit = os.environ.get("MAIKO_SOURCE")
        checkout = Path(explicit).resolve() if explicit else SCRATCH / "maiko"
        if not explicit and not checkout.is_dir():
            self.skipTest("set MAIKO_SOURCE to a local Maiko Git checkout containing the pin")
        cc = os.environ.get("CC", "cc")
        if not explicit and not shutil.which(cc):
            self.skipTest("set CC to a local GCC/Clang executable")
        git_env = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_NO_REPLACE_OBJECTS="1",
                       GIT_TERMINAL_PROMPT="0", GIT_ALLOW_PROTOCOL="")
        SCRATCH.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="oracle-", dir=SCRATCH) as work:
            work = Path(work)
            archive = subprocess.run(
                ["git", "-C", str(checkout), "archive", PIN, "inc", "src/arithops.c", "src/xc.c"],
                env=git_env, capture_output=True, check=True, timeout=15).stdout
            subprocess.run(["tar", "-xf", "-"], input=archive, cwd=work, check=True, timeout=15)
            (work / "selected-cases.inc").write_text(
                selected_cases((work / "src/xc.c").read_text()), encoding="utf-8")
            (work / "oracle.c").write_text(ADAPTER, encoding="utf-8")
            subprocess.run([cc, "-std=gnu11", "-O2", "-DRELEASE=351", "-Iinc",
                            "-ffunction-sections", "-fdata-sections", "-Wl,--gc-sections",
                            "oracle.c", "src/arithops.c", "-o", "oracle"],
                           cwd=work, check=True, timeout=30)
            cases = list(fixtures())
            inputs = "".join(" ".join(map(str, row)) + "\n" for row, _ in cases)
            result = subprocess.run(["./oracle"], input=inputs, text=True, capture_output=True,
                                    cwd=work, check=True, timeout=10)
            self.assertEqual(result.stderr, "")
            outputs = result.stdout.splitlines()
            self.assertEqual(len(outputs), len(cases))
            for (row, expected), output in zip(cases, outputs):
                with self.subTest(input=row):
                    self.assertEqual(tuple(map(int, output.split())), expected)


if __name__ == "__main__":
    unittest.main()
