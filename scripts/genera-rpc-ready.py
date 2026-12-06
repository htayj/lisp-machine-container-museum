"""Wait for private UDP RPC endpoints inside the Genera network namespace."""

import secrets
import socket
import struct
import sys
import time


def call(port, program, version, procedure=0, arguments=()):
    xid = secrets.randbits(32)
    words = (xid, 0, 2, program, version, procedure, 0, 0, 0, 0, *arguments)
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.settimeout(0.25)
        sock.connect(("127.0.0.1", port))
        sock.send(struct.pack(f"!{len(words)}I", *words))
        reply = sock.recv(1024)
    if reply[:24] != struct.pack("!6I", xid, 1, 0, 0, 0, 0):
        raise ValueError("unexpected RPC reply")
    return reply[24:]


def ready(program, version):
    port = 111
    if program != 100000:
        result = call(111, 100000, 2, 3, (program, version, socket.IPPROTO_UDP, 0))
        port, = struct.unpack("!I", result)
        if not 0 < port <= 65535:
            raise ValueError("service is unregistered")
    if call(port, program, version):
        raise ValueError("unexpected NULL procedure result")
    return port


if __name__ == "__main__":
    deadline = time.monotonic() + 5
    while True:
        try:
            print(ready(int(sys.argv[1]), int(sys.argv[2])))
            break
        except (ValueError, OSError, struct.error):
            if time.monotonic() >= deadline:
                raise
            time.sleep(0.1)
