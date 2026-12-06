"""Fixed-recipient delivery handler for the private Genera SMTP exhibit."""

from contextlib import closing
import mailbox
import os
import socket
import sys
import time
from pathlib import Path


class MuseumMailbox:
    @classmethod
    def from_cli(cls, parser, *args):
        if args:
            parser.error("MuseumMailbox takes no arguments")
        return cls()

    async def handle_RCPT(self, server, session, envelope, address, rcpt_options):
        user, _, host = address.lower().partition("@")
        if user not in {"curator", "lispm", "lisp-machine"} or host not in {
            "[10.0.0.1]", "dis-emb-host"
        }:
            return "550 Unknown museum recipient"
        envelope.rcpt_tos.append(address)
        return "250 OK"

    async def handle_DATA(self, server, session, envelope):
        users = {address.lower().split("@")[0] for address in envelope.rcpt_tos}
        for user in users:
            path = Path("/mail") / (user + ".mbox")
            with closing(mailbox.mbox(path)) as box:
                box.lock()
                message = mailbox.mboxMessage(envelope.original_content)
                box.add(message)
            os.chmod(path, 0o644)
        return "250 Stored"


def check_greeting():
    for _ in range(40):
        try:
            with socket.create_connection(("10.0.0.1", 25), timeout=0.5) as peer:
                with peer.makefile("rb") as stream:
                    if stream.readline(512).startswith(b"220 "):
                        return
                    raise SystemExit("unexpected private SMTP greeting")
        except ConnectionRefusedError:
            time.sleep(0.1)
    raise SystemExit("private SMTP peer did not start")


if __name__ == "__main__" and sys.argv[1:] == ["--check-greeting"]:
    check_greeting()
