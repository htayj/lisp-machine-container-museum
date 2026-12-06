#!/usr/bin/env python3
"""Bounded private peer for the museum's synthetic FELLOW/CURATOR fixture."""
import argparse
import json
import socket
import subprocess

PEER = "10.0.0.1"
GUEST = "10.0.0.2"
PORT = 262
RETURN = b"\x8d"
FIRST = b"d09-private-first"
ANSWER = b"d09-private-answer"
LAST = b"d09-private-last"


def receive_until(sock, ending, limit=4096):
    data = bytearray()
    while not data.endswith(ending):
        try:
            chunk = sock.recv(1)
        except TimeoutError as exc:
            raise TimeoutError(f"timeout after {bytes(data)!r}") from exc
        if not chunk:
            raise EOFError(f"premature EOF after {bytes(data)!r}")
        data.extend(chunk)
        if len(data) > limit:
            raise ValueError("fixture size exceeded")
    return bytes(data)


def emit(**fields):
    print(json.dumps(fields), flush=True)


def receive_message(listener, expected_body, expected_ident=None):
    conn, remote = listener.accept()
    with conn:
        if remote[0] != GUEST:
            raise ValueError("expected private guest")
        conn.settimeout(12)
        raw = receive_until(conn, RETURN * 2)
        headers = dict(line.split(b" ", 1) for line in raw[:-2].split(RETURN))
        if (headers[b"TO"].upper() != b"FELLOW@[10.0.0.1]"
                or headers[b"FROM"].upper() != b"CURATOR@[10.0.0.2]"):
            raise ValueError(f"unexpected identities {raw!r}")
        ident = headers[b"IDENT"]
        if expected_ident is not None and ident != expected_ident:
            raise ValueError("reply identifier changed")
        conn.sendall(b"+Proceed with message." + RETURN)
        body = bytearray()
        while chunk := conn.recv(256):
            body.extend(chunk)
            if len(body) > 1024:
                raise ValueError("message too large")
        if body != expected_body:
            raise ValueError(f"unexpected body {bytes(body)!r}")
        emit(direction="from_guest", headers_hex=raw.hex(), body_hex=body.hex(), eof=True)
        conn.sendall(b"+Message delivered." + RETURN)
        return ident


def send_reply(ident):
    with socket.create_connection((GUEST, PORT), timeout=10, source_address=(PEER, 0)) as conn:
        raw = RETURN.join([b"FROM FELLOW@DIS-EMB-HOST", b"TO CURATOR@EXHIBIT",
                           b"IDENT " + ident, b"PRIVATE YES", b"", b""])
        conn.sendall(raw)
        first = receive_until(conn, RETURN)
        if not first.startswith(b"+"):
            raise ValueError(f"reply refused {first!r}")
        conn.sendall(ANSWER)
        conn.shutdown(socket.SHUT_WR)
        final = receive_until(conn, RETURN)
        emit(direction="to_guest", headers_hex=raw.hex(), proceed_hex=first.hex(),
             body_hex=ANSWER.hex(), final_hex=final.hex())
        if not final.startswith(b"+"):
            raise ValueError("delivery failed")


def exchange():
    with socket.socket() as listener:
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        listener.settimeout(100)
        listener.bind((PEER, PORT))
        listener.listen(1)
        emit(ready=True)
        ident = receive_message(listener, FIRST)
        send_reply(ident)
        receive_message(listener, LAST, ident)


def check_controls():
    for user, prop, accept in [(b"FELLOW", b"PRIVATE YES", False),
                               (b"CURATOR", b"NOTIFICATION YES", True)]:
        with socket.create_connection((GUEST, PORT), timeout=8, source_address=(PEER, 0)) as conn:
            fields = [b"FROM FELLOW@DIS-EMB-HOST", b"TO " + user + b"@EXHIBIT",
                      b"IDENT d09-controls", prop, b"", b""]
            conn.sendall(RETURN.join(fields))
            first = receive_until(conn, RETURN)
            emit(prop=prop.decode(), recipient=user.decode(), first_hex=first.hex())
            if not accept:
                if not first.startswith(b"-"):
                    raise ValueError("expected private recipient rejection")
                continue
            if not first.startswith(b"+"):
                raise ValueError("notification rejected")
            conn.sendall(b"d09-notification-control")
            conn.shutdown(socket.SHUT_WR)
            final = receive_until(conn, RETURN)
            emit(final_hex=final.hex())
            if not final.startswith(b"+"):
                raise ValueError("notification delivery failed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("exchange", "controls"))
    args = parser.parse_args()
    routes = json.loads(subprocess.check_output(["ip", "-j", "-4", "route", "show"]))
    if any(row.get("dst") == "default" for row in routes):
        parser.error("the harness peer namespace must have no default route")
    route, = json.loads(subprocess.check_output(["ip", "-j", "-4", "route", "get", GUEST]))
    if route.get("dev") != "tun0" or route.get("prefsrc") != PEER:
        parser.error("enter the private harness user and network namespaces first")
    if args.operation == "exchange":
        exchange()
    else:
        check_controls()


if __name__ == "__main__":
    main()
