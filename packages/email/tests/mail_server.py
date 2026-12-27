"""An SMTP server on this machine, and a certificate made for the test."""

from __future__ import annotations

import base64
import datetime
import socketserver
import ssl
import threading
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import NameOID


@dataclass
class Rules:
    """What the server does. `replies` holds an answer in place of the usual one, by the first
    word of a command, by `RCPT <address>`, or by `.` for the end of a message. The answer
    `drop` closes the connection, and `silence` gives none."""

    replies: dict[str, str] = field(default_factory=dict)
    tls: ssl.SSLContext | None = None
    implicit: bool = False  # TLS from the first byte
    login: tuple[str, str] | None = None


@dataclass
class Mail:
    sender: str
    recipients: list[str]
    data: bytes


@dataclass
class MailServer:
    port: int
    mails: list[Mail]
    commands: list[str]  # every command, without the texts of a login
    logins: list[tuple[str, str]]


@contextmanager
def mail_server(rules: Rules | None = None) -> Iterator[MailServer]:
    given = rules or Rules()
    found = MailServer(0, [], [], [])
    stop = threading.Event()

    class Handler(socketserver.StreamRequestHandler):
        secure = False

        def wrap(self) -> None:
            assert given.tls is not None
            self.connection = given.tls.wrap_socket(self.request, server_side=True)
            self.rfile = self.connection.makefile("rb")
            self.wfile = self.connection.makefile("wb", buffering=0)
            self.secure = True

        def say(self, text: str) -> None:
            self.wfile.write(text.encode() + b"\r\n")

        def handle(self) -> None:
            try:
                if given.implicit:
                    self.wrap()
                self.talk()
            except OSError:
                return  # the client gave up

        def finish(self) -> None:
            try:
                super().finish()
                if self.secure:
                    self.connection.close()
            except OSError:
                return

        def other(self, name: str) -> bool:
            """Whether the rules answer in place of the server."""
            reply = given.replies.get(name)
            if reply is None:
                return False
            if reply == "drop":
                raise ConnectionError
            if reply == "silence":
                stop.wait(20)
                raise ConnectionError
            self.say(reply)
            return True

        def talk(self) -> None:
            if not self.other("CONNECT"):
                self.say("220 test ESMTP")
            sender, recipients = "", list[str]()
            while line := self.rfile.readline():
                text = line.decode().strip()
                word = text.partition(" ")[0].upper()
                found.commands.append(word if word == "AUTH" else word + text[len(word) :])
                address = text.partition("<")[2].partition(">")[0]
                if self.other(word) or (word == "RCPT" and self.other(f"RCPT {address}")):
                    continue
                if word == "EHLO":
                    offers = ["test"]
                    if given.tls and not self.secure:
                        offers.append("STARTTLS")
                    if given.login and (self.secure or given.tls is None):
                        offers.append("AUTH PLAIN")
                    for offer in offers[:-1]:
                        self.say(f"250-{offer}")
                    self.say(f"250 {offers[-1]}")
                elif word == "STARTTLS":
                    self.say("220 go")
                    self.wrap()
                elif word == "AUTH":
                    parts = base64.b64decode(text.split()[2]).decode().split("\0")
                    found.logins.append((parts[1], parts[2]))
                    right = found.logins[-1] == given.login
                    self.say("235 welcome" if right else "535 5.7.8 wrong name or password")
                elif word == "MAIL":
                    sender = address
                    self.say("250 ok")
                elif word == "RCPT":
                    recipients.append(address)
                    self.say("250 ok")
                elif word == "DATA":
                    self.say("354 go on")
                    lines = []
                    while (part := self.rfile.readline()) not in (b".\r\n", b""):
                        lines.append(part[1:] if part.startswith(b".") else part)
                    if not self.other("."):
                        found.mails.append(Mail(sender, recipients, b"".join(lines)))
                        self.say("250 queued")
                    sender, recipients = "", []
                elif word == "QUIT":
                    self.say("221 bye")
                    return
                else:
                    self.say("250 ok")

    class Server(socketserver.ThreadingTCPServer):
        allow_reuse_address = True
        daemon_threads = True

    with Server(("127.0.0.1", 0), Handler) as server:
        found.port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.02})
        thread.start()
        try:
            yield found
        finally:
            stop.set()
            server.shutdown()
            thread.join()


def certificate(folder: Path, name: str = "localhost") -> tuple[ssl.SSLContext, Path]:
    """The context of a server called `name`, and the file that a client must trust."""
    key = ec.generate_private_key(ec.SECP256R1())
    subject = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, name)])
    now = datetime.datetime.now(datetime.UTC)
    made = (
        x509.CertificateBuilder()
        .subject_name(subject)
        .issuer_name(subject)
        .public_key(key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - datetime.timedelta(days=1))
        .not_valid_after(now + datetime.timedelta(days=1))
        .add_extension(x509.SubjectAlternativeName([x509.DNSName(name)]), critical=False)
        .add_extension(x509.BasicConstraints(ca=True, path_length=None), critical=True)
        .sign(key, hashes.SHA256())
    )
    public, private = folder / "server.pem", folder / "server.key"
    public.write_bytes(made.public_bytes(serialization.Encoding.PEM))
    private.write_bytes(
        key.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        )
    )
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(public, private)
    return context, public
