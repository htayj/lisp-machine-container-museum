#!/usr/bin/env python3
"""Replay Maiko's generic-X startup map against an X server, without sending input."""

import argparse
import ctypes as C
import ctypes.util
import hashlib
import json
import re
from pathlib import Path

OFFSET = 7
UNASSIGNED = 255


def rules_for(header, keysym):
    """Read the simple triple array, with Scroll_Lock enabled (modern X11)."""
    text = re.sub(r"/\*.*?\*/", "", header, flags=re.S)
    match = re.search(r"\bgeneric_X_keymap\[\]\s*=\s*\{(.*?)\};", text, re.S)
    if match is None:
        raise ValueError("Missing generic_X_keymap array")
    body = match[1]
    body = re.sub(r"^\s*(?:#ifdef XK_Scroll_Lock|#endif)\s*$", "", body, flags=re.M)
    fields = [s.strip() for s in body.split(",")]
    if fields[-1] == "":
        fields.pop()
    if fields[-3:] != ["-1"] * 3 or len(fields) % 3:
        raise ValueError("Invalid generic_X_keymap triple array")
    fields = fields[:-3]
    for reusable, code, token in zip(fields[::3], fields[1::3], fields[2::3]):
        if reusable not in ("0", "1") or not 0 <= int(code) < UNASSIGNED:
            raise ValueError(f"Invalid mapping flags or code: {reusable}, {code}")
        sym = keysym(token[3:]) if token.startswith("XK_") else int(token, 0)
        if not sym:
            raise ValueError(f"Unknown keysym: {token}")
        yield reusable == "1", int(code), sym, token


def effective_map(rules, min_code, rows):
    # Preserve C's row-major search and adjacent-alternative behavior. Do not
    # collapse duplicate symbols, or assume that column zero is authoritative.
    if min_code < OFFSET or min_code + len(rows) > OFFSET + 256:
        raise ValueError("X keycode range is outside Maiko's 256-entry table")
    assigned = {}
    seen_guest_codes = set()
    last_symbol = None
    symbol_used = False
    for reusable, guest, symbol, token in rules:
        if symbol_used and symbol == last_symbol:
            continue
        last_symbol, symbol_used = symbol, False
        for xcode, row in enumerate(rows, min_code):
            if xcode not in assigned and symbol in row:
                if reusable or guest not in seen_guest_codes:
                    assigned[xcode] = {"matched": token, "medley_key": guest}
                    seen_guest_codes.add(guest)
                    symbol_used = True
                break
    return assigned


def read_display(lib, display_name):
    from ctypes import c_char_p, c_int, c_ulong, c_void_p, POINTER

    def bind(name, result, *args):
        fn = getattr(lib, name)
        fn.restype, fn.argtypes = result, args
        return fn

    open_display = bind("XOpenDisplay", c_void_p, c_char_p)
    close_display = bind("XCloseDisplay", c_int, c_void_p)
    key_range = bind("XDisplayKeycodes", c_int, c_void_p, POINTER(c_int), POINTER(c_int))
    get_keys = bind("XGetKeyboardMapping", POINTER(c_ulong), c_void_p, C.c_ubyte,
                    c_int, POINTER(c_int))
    free = bind("XFree", c_int, c_void_p)
    dpy = open_display(display_name.encode() if display_name is not None else None)
    if not dpy:
        raise ValueError("Cannot open X display (check DISPLAY and XAUTHORITY)")
    try:
        lo, hi, stride = c_int(), c_int(), c_int()
        key_range(dpy, C.byref(lo), C.byref(hi))
        n = hi.value + 1 - lo.value
        mapping = get_keys(dpy, lo.value, n, C.byref(stride))
        if not mapping:
            raise ValueError("XGetKeyboardMapping did not return a mapping")
        try:
            flat = mapping[:n * stride.value]
            return lo.value, [flat[i:i + stride.value] for i in range(0, len(flat), stride.value)]
        finally:
            free(mapping)
    finally:
        close_display(dpy)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("header", type=Path, help="Maiko's inc/XKeymap.h")
    parser.add_argument("--display", help="read this X server instead of DISPLAY")
    parser.add_argument("--lib-x11", help="override libX11 discovery")
    args = parser.parse_args()
    try:
        header = args.header.read_bytes()
        lib = C.CDLL(args.lib_x11 or ctypes.util.find_library("X11") or "libX11.so.6")
        lib.XStringToKeysym.argtypes, lib.XStringToKeysym.restype = [C.c_char_p], C.c_ulong
        rules = list(rules_for(header.decode("ascii"), lambda s: lib.XStringToKeysym(s.encode())))
        lo, rows = read_display(lib, args.display)
        result = effective_map(rules, lo, rows)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps({"header_sha256": hashlib.sha256(header).hexdigest(),
                      "entries": [{"x_keycode": x, "x_keysyms": row,
                                   **result.get(x, {"matched": None, "medley_key": None})}
                                  for x, row in enumerate(rows, lo)]}, indent=2))


if __name__ == "__main__":
    main()
