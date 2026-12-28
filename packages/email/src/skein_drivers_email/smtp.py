"""`SmtpEmail`: sends over SMTP with the standard library (docs/email.md)."""

from __future__ import annotations

import base64
import mimetypes
import re
import smtplib
import ssl
from collections.abc import Iterator
from contextlib import contextmanager, suppress
from dataclasses import dataclass
from email.message import EmailMessage
from email.policy import SMTP
from email.utils import localtime, make_msgid
from pathlib import Path
from typing import Any

from skein import Settings, setting
from skein.sdk.driver import DriverError

from skein_drivers_email import addresses
from skein_drivers_email.contract import Email

PORTS = {"starttls": 587, "tls": 465, "none": 25}
AUTH = (530, 534, 535, 538)
MAX_MESSAGE = 300
# Control characters, and the signs that turn the direction of writing. They can change what a
# terminal shows. Joiners stay, so emoji and the letters of every language stay as they are.
CONTROLS = re.compile("[\\x00-\\x1f\\x7f-\\x9f\\u061c\\u200e\\u200f\\u202a-\\u202e\\u2066-\\u2069]")
POLICY = SMTP.clone(cte_type="7bit")  # every server takes it, whatever the text holds


class Refused(Exception):
    """The server answered a command with something else than yes."""

    def __init__(self, status: int, said: bytes | str, about: str, **data: Any) -> None:
        self.status, self.about, self.data = status, about, data
        self.said = said.decode(errors="replace") if isinstance(said, bytes) else said


class Unclear(Exception):
    """The server read the message, and its answer is neither a yes nor a no."""


@dataclass
class Progress:
    """How far the conversation with the server came."""

    connected: bool = False
    message: bool = False  # the message is on its way, so it may have been taken


class SmtpEmail(Email):
    """Sends over SMTP."""

    class Config(Settings):
        host: str = setting(doc="The mail server, for example smtp.example.com.")
        port: int | None = setting(
            None, doc="Its port. Without it: 587 for starttls, 465 for tls, 25 for none."
        )
        username: str = setting("", doc="The name for the login. Empty: no login.")
        password: str | None = setting(
            None, secret=True, doc="The password for the login. Without a login: not needed."
        )
        from_address: str = setting(
            doc="The sender: support@example.com, or Support <support@example.com>."
        )
        security: str = setting(
            "starttls", doc="starttls, tls (from the first byte) or none (no login then)."
        )
        timeout: float = setting(30.0, doc="Seconds without an answer before the driver gives up.")

        def __post_init__(self) -> None:
            if not self.host:
                raise ValueError("host is the name of the mail server")
            if self.security not in PORTS:
                raise ValueError("security is starttls, tls or none")
            if self.security == "none" and self.username:
                raise ValueError(
                    "with security none the password would be sent in the clear: "
                    "use starttls or tls, or leave username empty"
                )
            if self.username and not self.password:
                raise ValueError(
                    "a login needs a password: set its variable in the environment, "
                    "or leave username empty"
                )
            if not 0 < self.port_number < 65536 or self.timeout <= 0:
                raise ValueError("port is 1 to 65535, and timeout is above 0")
            try:
                addresses.one("from_address", self.from_address)
            except DriverError as error:
                raise ValueError(error.message) from None

        @property
        def port_number(self) -> int:
            return PORTS[self.security] if self.port is None else self.port

    config: Config
    _keys_used = 0

    def send(
        self,
        to: str | list[str],
        subject: str,
        body: str,
        cc: str | list[str] | None = None,
        bcc: str | list[str] | None = None,
        html: str | None = None,
        attachments: list[str] | None = None,
        reply_to: str | None = None,
    ) -> dict[str, str]:
        sender = addresses.one("from_address", self.config.from_address)
        shown = {"To": addresses.many("to", to), "Cc": addresses.many("cc", cc)}
        everyone = [*shown["To"], *shown["Cc"], *addresses.many("bcc", bcc)]
        recipients = list(dict.fromkeys(address.addr_spec for address in everyone))
        message = EmailMessage(policy=POLICY)
        try:
            message["From"] = sender
            for name, found in shown.items():
                if found:
                    message[name] = found
            if reply_to is not None:
                message["Reply-To"] = addresses.one("reply_to", reply_to)
            message["Subject"] = subject
            message["Date"] = localtime()
            message["Message-ID"] = self._id(sender.domain)
            message.set_content(body)
            if html is not None:
                message.add_alternative(html, subtype="html")
            for path in attachments or []:
                self._attach(message, path)
            data = message.as_bytes()
        except ValueError as error:  # such as a letter that no encoding knows
            text = f"the message cannot be written: {error}"
            raise DriverError(text, kind="invalid_request", data={"sent": False}) from None
        self.usage(message_id=str(message["Message-ID"]), recipients=len(recipients))
        self._deliver(sender.addr_spec, recipients, data)
        return {"id": str(message["Message-ID"])}

    def _id(self, domain: str) -> str:
        """The id of the message. With the key of a line with ONCE it is made from the key, so
        a receiver can tell a second delivery of the same message. A second message of the same
        step gets a second id, the same one when the step runs again."""
        if not self.once_key:
            return make_msgid(domain=domain)
        self._keys_used += 1
        number = f"-{self._keys_used}" if self._keys_used > 1 else ""
        return f"<{self.once_key}{number}@{domain}>"

    def _attach(self, message: EmailMessage, path: str) -> None:
        file = Path(self.project_root or Path.cwd(), path)
        try:
            content = file.read_bytes()
        except OSError as error:
            text = f"the attachment {path} cannot be read: {error.strerror}"
            raise DriverError(text, kind="invalid_request", data={"sent": False}) from None
        guess, encoding = mimetypes.guess_type(file.name)
        main, _, sub = (guess or "").partition("/")
        if not sub or encoding or main in ("message", "multipart"):
            main, sub = "application", "octet-stream"
        message.add_attachment(content, maintype=main, subtype=sub, filename=file.name)

    # ---- the conversation with the server ---------------------------------------------------

    def _deliver(self, sender: str, recipients: list[str], data: bytes) -> None:
        """To everybody or to nobody: when the server refuses one recipient, the message is
        not sent to the others."""
        progress = Progress()
        with self._errors(progress):
            smtp = self._connect()
            try:
                progress.connected = True
                smtp.ehlo_or_helo_if_needed()
                if self.config.security == "starttls":
                    smtp.starttls(context=ssl.create_default_context())
                    smtp.ehlo_or_helo_if_needed()  # the server forgot the first one
                if self.config.username:
                    smtp.login(self.config.username, self.config.password or "")
                status, said = smtp.mail(sender)
                if status != 250:
                    raise Refused(status, said, f"the sender {sender}")
                self._recipients(smtp, recipients)
                self._message(smtp, data, progress)
                with suppress(OSError):  # the message is sent, whatever comes now
                    smtp.quit()
            finally:
                smtp.close()

    def _connect(self) -> smtplib.SMTP:
        host, port, limit = self.config.host, self.config.port_number, self.config.timeout
        if self.config.security == "tls":
            context = ssl.create_default_context()
            return smtplib.SMTP_SSL(host, port, timeout=limit, context=context)
        return smtplib.SMTP(host, port, timeout=limit)

    def _recipients(self, smtp: smtplib.SMTP, recipients: list[str]) -> None:
        refused: dict[str, tuple[int, bytes]] = {}
        for recipient in recipients:
            status, said = smtp.rcpt(recipient)
            if status not in (250, 251):
                refused[recipient] = (status, said)
            if status == 421:  # the server ends the conversation
                break
        if refused:
            status, said = next(iter(refused.values()))
            raise Refused(status, said, ", ".join(refused), refused=list(refused))

    def _message(self, smtp: smtplib.SMTP, data: bytes, progress: Progress) -> None:
        # `SMTP.data` is this and the text in one call. Apart, a connection that drops before
        # the server asks for the text is known to have sent nothing.
        status, said = smtp.docmd("data")
        if status != 354:
            raise Refused(status, said, "the message")
        progress.message = True
        smtp.send(_dotted(data))
        try:
            status, said = smtp.getreply()
        except smtplib.SMTPResponseException:  # a line without an end
            status, said = -1, b""
        if 400 <= status < 600:
            progress.message = False  # the server says that it did not take it
            raise Refused(status, said, "the message")
        if status != 250:
            raise Unclear

    @contextmanager
    def _errors(self, progress: Progress) -> Iterator[None]:
        """Every way to fail, as a `DriverError`."""
        server = f"{self.config.host}:{self.config.port_number}"
        nothing = {"sent": False}
        try:
            yield
        except Refused as error:
            text = f"{server} refused {error.about}: {error.status} {error.said}"
            data = {**nothing, "status": error.status, **error.data}
            raise DriverError(self._clean(text), kind=_kind(error.status), data=data) from None
        except Unclear:
            text = f"{server} gave no clear answer; the message may have been sent"
            raise DriverError(text, kind="unavailable") from None
        except smtplib.SMTPResponseException as error:
            answer = error.smtp_error
            said = answer.decode(errors="replace") if isinstance(answer, bytes) else answer
            text = f"{server} answered {error.smtp_code} {said}"
            data = {**nothing, "status": error.smtp_code}
            raise DriverError(self._clean(text), kind=_kind(error.smtp_code), data=data) from None
        except UnicodeEncodeError:  # its text would show a letter of the password
            text = f"{server}: the login takes ASCII only: see username and password"
            raise DriverError(text, kind="auth", data=nothing) from None
        except (smtplib.SMTPNotSupportedError, ssl.SSLCertVerificationError) as error:
            text = self._clean(f"{server}: {error}")
            raise DriverError(text, kind="invalid_request", data=nothing) from None
        except OSError as error:  # the other errors of smtplib are of this kind too
            late = isinstance(error, TimeoutError) or isinstance(error.__context__, TimeoutError)
            if not progress.connected:
                kind, what = "unavailable", f"cannot connect: {error}"
            else:
                kind = "timeout" if late else "unavailable"
                what = "no answer in time" if late else f"the connection failed: {error}"
            if progress.message:
                what += "; the message may have been sent"
            text = self._clean(f"{server}: {what}")
            raise DriverError(text, kind=kind, data={} if progress.message else nothing) from None

    def _clean(self, text: str) -> str:
        """The text on one line, short and without the password."""
        password = self.config.password or ""
        plain = f"\0{self.config.username}\0{password}"  # what AUTH PLAIN sends
        encoded = [base64.b64encode(one.encode()).decode() for one in (plain, password)]
        for secret in (encoded[0], password, encoded[1]) if password else ():
            text = text.replace(secret, "***")
        line = " ".join(CONTROLS.sub(" ", text).split())
        return line if len(line) <= MAX_MESSAGE else line[:MAX_MESSAGE] + "..."


def _kind(status: int) -> str:
    if status in AUTH:
        return "auth"
    return "invalid_request" if status >= 500 else "unavailable"


def _dotted(data: bytes) -> bytes:
    """The message as SMTP sends it: a line that begins with a dot gets a second one, and a
    dot alone ends it."""
    text = data if data.endswith(b"\r\n") else data + b"\r\n"
    text = text.replace(b"\r\n.", b"\r\n..")
    return (b"." + text if text.startswith(b".") else text) + b".\r\n"
