"""The `email` driver against an SMTP server on this machine."""

from __future__ import annotations

import base64
import email
import socket
from collections.abc import Callable
from email.message import EmailMessage
from email.policy import default
from pathlib import Path
from typing import Any

import pytest
from mail_server import Mail, Rules, certificate, mail_server
from skein import Driver, Skein
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test, fake

from skein_drivers_email import Email, SmtpEmail

FIXTURE = Path(__file__).parents[1] / "fixtures" / "email.yaml"
PASSWORD = "password-of-the-test"
ANN, BEN, CAT = "ann@example.com", "ben@example.com", "cat@example.com"

# contract_suite returns a test class; pytest collects it by its name.
TestFakeEmail = contract_suite(Email, lambda: fake(Email, from_yaml=FIXTURE), samples=FIXTURE)


def make(root: Path, port: int | None, **settings: Any) -> SmtpEmail:
    given = {
        "host": "localhost",
        "port": port,
        "security": "none",
        "from_address": "Support <support@shop.example>",
        "timeout": 5,
        **settings,
    }
    environ = {"SKEIN_DRIVERS__EMAIL__PASSWORD": PASSWORD}
    return driver_for_test(SmtpEmail, root=root, settings=given, environ=environ)


def read(mail: Mail) -> EmailMessage:
    found = email.message_from_bytes(mail.data.replace(b"\r\n", b"\n"), policy=default)
    assert isinstance(found, EmailMessage)
    return found


def text_of(message: EmailMessage, kind: str) -> str:
    part = message.get_body((kind,))
    assert part is not None
    return str(part.get_content())


def flags(contract: type[Driver]) -> dict[str, str]:
    return {
        c.name: "read_only" if c.read_only else "idempotent" if c.idempotent else ""
        for c in contract.contract().capabilities
    }


def test_the_flag_of_every_capability() -> None:
    # A wrong flag makes the core send a message twice.
    assert flags(Email) == {"send": ""}


# ---- the message --------------------------------------------------------------------------


def test_a_message(tmp_path: Path) -> None:
    with mail_server() as server:
        sent = make(tmp_path, server.port).send(ANN, "Grüße", "Hé\n.\n.. two dots\n")
    [mail] = server.mails
    message = read(mail)
    assert (mail.sender, mail.recipients) == ("support@shop.example", [ANN])
    assert (message["From"], message["To"]) == ("Support <support@shop.example>", ANN)
    assert message["Subject"] == "Grüße"
    assert text_of(message, "plain") == "Hé\n.\n.. two dots\n"
    assert message["Date"].datetime.tzinfo is not None
    assert sent == {"id": message["Message-ID"]}
    assert sent["id"].startswith("<") and sent["id"].endswith("@shop.example>")
    assert server.commands[-1] == "QUIT"


def test_every_recipient_and_none_sees_the_hidden_ones(tmp_path: Path) -> None:
    with mail_server() as server:
        make(tmp_path, server.port).send(
            ["Ann Lee <ann@example.com>", BEN], "s", "b", cc=CAT, bcc=["dan@example.com", BEN]
        )
    [mail] = server.mails
    assert mail.recipients == [ANN, BEN, CAT, "dan@example.com"]
    message = read(mail)
    assert (message["To"], message["Cc"]) == (f"Ann Lee <{ANN}>, {BEN}", CAT)
    assert b"dan@" not in mail.data and message["Bcc"] is None


def test_html_attachments_and_reply_to(tmp_path: Path) -> None:
    (tmp_path / "notes.txt").write_text("hé")
    (tmp_path / "data.bin").write_bytes(bytes(range(256)))
    (tmp_path / "old.eml").write_text("Subject: x\n\ny")
    with mail_server() as server:
        make(tmp_path, server.port).send(
            ANN,
            "s",
            "plain",
            html="<p>rich é</p>",
            attachments=["notes.txt", str(tmp_path / "data.bin"), "old.eml"],
            reply_to="Help <help@shop.example>",
        )
    message = read(server.mails[0])
    assert message["Reply-To"] == "Help <help@shop.example>"
    assert text_of(message, "plain") == "plain\n"
    assert text_of(message, "html") == "<p>rich é</p>\n"
    parts = {part.get_filename(): part for part in message.iter_attachments()}
    assert list(parts) == ["notes.txt", "data.bin", "old.eml"]
    assert parts["notes.txt"].get_content_type() == "text/plain"
    assert parts["data.bin"].get_payload(decode=True) == bytes(range(256))
    assert parts["old.eml"].get_payload(decode=True) == b"Subject: x\n\ny"
    assert all(ord(letter) < 128 for letter in server.mails[0].data.decode())


def test_an_attachment_that_is_not_there(tmp_path: Path) -> None:
    with mail_server() as server, pytest.raises(DriverError) as error:
        make(tmp_path, server.port).send(ANN, "s", "b", attachments=["gone.txt"])
    assert (error.value.kind, error.value.data) == ("invalid_request", {"sent": False})
    assert "gone.txt" in error.value.message
    assert server.commands == []


@pytest.mark.parametrize(
    "wrong",
    [
        {"to": []},
        {"to": ""},
        {"to": "ann"},
        {"to": f"{ANN}, {BEN}"},  # an address from outside must not add a second one
        {"to": f"{ANN};{BEN}"},
        {"to": [ANN, f"{ANN}\nBcc: {BEN}"]},
        {"to": f"team: {ANN}, {BEN};"},
        {"to": "zoé@example.com"},
        {"to": [ANN, None]},
        {"cc": "ben"},
        {"bcc": ["ben@"]},
        {"reply_to": f"{ANN}, {BEN}"},
        {"subject": f"Hello\r\nBcc: {BEN}"},
        {"subject": "Hello\nthere"},
    ],
)
def test_what_is_refused_before_a_connection(tmp_path: Path, wrong: dict[str, Any]) -> None:
    given = {"to": ANN, "subject": "s", "body": "b", **wrong}
    with mail_server() as server:
        for driver in (make(tmp_path, server.port), fake(Email, from_yaml=FIXTURE)):
            with pytest.raises(DriverError) as error:
                driver.send(**given)  # type: ignore[attr-defined]
            assert error.value.kind == "invalid_request"
    assert server.commands == []


# ---- the id -------------------------------------------------------------------------------


def test_every_message_has_an_id_of_its_own(tmp_path: Path) -> None:
    with mail_server() as server:
        driver = make(tmp_path, server.port)
        assert driver.send(ANN, "s", "b") != driver.send(ANN, "s", "b")


def test_the_id_comes_from_the_once_key(tmp_path: Path) -> None:
    key = "0" * 63 + "a"
    with mail_server() as server:
        for _ in range(2):  # the same step, run a second time
            driver = make(tmp_path, server.port)
            driver.once_key = key
            assert driver.send(ANN, "s", "b") == {"id": f"<{key}@shop.example>"}
            assert driver.send(BEN, "s", "b") == {"id": f"<{key}-2@shop.example>"}
    assert read(server.mails[0])["Message-ID"] == f"<{key}@shop.example>"


def test_the_key_is_the_one_of_the_core() -> None:
    assert "once_key" not in SmtpEmail.__dict__


def project(root: Path, monkeypatch: pytest.MonkeyPatch) -> Callable[[int], None]:
    """A flow that greets somebody ONCE. The result sets the port of the mail server."""
    monkeypatch.setenv("SKEIN_DRIVERS__EMAIL__PASSWORD", PASSWORD)
    for folder in ("steps", "flows", "config/drivers"):
        (root / folder).mkdir(parents=True)
    (root / "skein.toml").write_text(
        '[skein]\nflows = "flows/"\n\n[use]\nsteps = ["steps/"]\n\n'
        '[drivers.email]\nuse = "skein_drivers_email:SmtpEmail"\n'
    )
    (root / "steps" / "mail.py").write_text(
        "from skein import Result, then\n\n\n"
        '@then("a greeting is sent to {address}", drivers={"email": ["send"]},\n'
        '      outputs={"id": str, "key": str})\n'
        "def greet(ctx, address):\n"
        '    """Send a greeting."""\n'
        '    sent = ctx.drivers.email.send(address, "Hello", "Hello")\n'
        '    return Result(0, outputs={"id": sent["id"], "key": str(ctx.once_key)})\n'
    )
    (root / "flows" / "greet.skein").write_text(
        "FLOW: Greet\n\n  SCENARIO: Main\n    THEN a greeting is sent to {input.address}\n"
        "      AS [mail]\n      ONCE for the address {input.address}\n"
    )

    def on(port: int) -> None:
        (root / "config" / "drivers" / "email.yaml").write_text(
            f"host: localhost\nport: {port}\nsecurity: none\nfrom_address: a@shop.example\n"
        )

    return on


def test_a_line_with_once_gives_the_id(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    on = project(tmp_path, monkeypatch)
    with mail_server() as server:
        on(server.port)
        flows = Skein(tmp_path)
        runs = [
            flows.run("flows/greet.skein", {"address": ANN}, executor="inline") for _ in range(2)
        ]
    for run in runs:
        assert run.status == "passed", run.explain()
    [mail] = server.mails  # the second run did not send it again
    found = runs[0].outputs("mail")
    assert len(found["key"]) == 64
    assert found["id"] == read(mail)["Message-ID"] == f"<{found['key']}@shop.example>"
    assert runs[1].outputs("mail") == found


# ---- the connection -----------------------------------------------------------------------


@pytest.mark.parametrize("security", ["starttls", "tls"])
def test_the_login_goes_over_tls(
    tmp_path: Path, security: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    context, trusted = certificate(tmp_path)
    monkeypatch.setenv("SSL_CERT_FILE", str(trusted))
    rules = Rules(tls=context, implicit=security == "tls", login=("me", PASSWORD))
    with mail_server(rules) as server:
        make(tmp_path, server.port, security=security, username="me").send(ANN, "s", "b")
    assert server.logins == [("me", PASSWORD)]
    assert len(server.mails) == 1
    names = [command.split()[0] for command in server.commands]
    if security == "starttls":
        assert names.index("STARTTLS") < names.index("AUTH") < names.index("MAIL")


@pytest.mark.parametrize("name", ["localhost", "other.example"])
def test_a_certificate_that_is_not_right(
    tmp_path: Path, name: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    context, trusted = certificate(tmp_path, name)
    if name != "localhost":  # trusted, but for another host
        monkeypatch.setenv("SSL_CERT_FILE", str(trusted))
    rules = Rules(tls=context, login=("me", PASSWORD))
    with mail_server(rules) as server, pytest.raises(DriverError) as error:
        make(tmp_path, server.port, security="starttls", username="me").send(ANN, "s", "b")
    assert (error.value.kind, error.value.data) == ("invalid_request", {"sent": False})
    assert (server.logins, server.mails) == ([], [])


def test_a_server_without_starttls_gets_no_password(tmp_path: Path) -> None:
    with mail_server(Rules(login=("me", PASSWORD))) as server, pytest.raises(DriverError) as error:
        make(tmp_path, server.port, security="starttls", username="me").send(ANN, "s", "b")
    assert (error.value.kind, error.value.data) == ("invalid_request", {"sent": False})
    assert (server.logins, server.mails) == ([], [])


def test_a_wrong_password(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    context, trusted = certificate(tmp_path)
    monkeypatch.setenv("SSL_CERT_FILE", str(trusted))
    rules = Rules(tls=context, login=("me", "another"))
    with mail_server(rules) as server, pytest.raises(DriverError) as error:
        make(tmp_path, server.port, security="starttls", username="me").send(ANN, "s", "b")
    assert error.value.kind == "auth"
    assert error.value.data == {"sent": False, "status": 535}
    assert "wrong name or password" in error.value.message


def test_a_connection_that_was_never_made(tmp_path: Path) -> None:
    with socket.socket() as taken:
        taken.bind(("127.0.0.1", 0))
        port = taken.getsockname()[1]
    with pytest.raises(DriverError) as error:
        make(tmp_path, port).send(ANN, "s", "b")
    assert (error.value.kind, error.value.data) == ("unavailable", {"sent": False})


# ---- what the server refuses --------------------------------------------------------------


@pytest.mark.parametrize("answer", ["550 5.1.1 no such person", "450 4.2.1 try later"])
def test_a_refused_recipient_stops_the_message_for_all(tmp_path: Path, answer: str) -> None:
    rules = Rules(replies={f"RCPT {BEN}": answer})
    with mail_server(rules) as server, pytest.raises(DriverError) as error:
        make(tmp_path, server.port).send([ANN, BEN, CAT], "s", "b")
    code = int(answer[:3])
    assert error.value.kind == ("invalid_request" if code == 550 else "unavailable")
    assert error.value.data == {"sent": False, "status": code, "refused": [BEN]}
    assert BEN in error.value.message and answer[4:] in error.value.message
    assert server.mails == [] and "DATA" not in server.commands


@pytest.mark.parametrize(
    ("place", "answer", "kind"),
    [
        ("CONNECT", "554 no", "invalid_request"),
        ("CONNECT", "421 busy", "unavailable"),
        ("MAIL", "550 not you", "invalid_request"),
        ("MAIL", "530 log in first", "auth"),
        ("DATA", "451 later", "unavailable"),
        (".", "554 this is spam", "invalid_request"),
        (".", "452 full", "unavailable"),
    ],
)
def test_a_refusal_means_that_nothing_was_sent(
    tmp_path: Path, place: str, answer: str, kind: str
) -> None:
    rules = Rules(replies={place: answer})
    with mail_server(rules) as server, pytest.raises(DriverError) as error:
        make(tmp_path, server.port).send(ANN, "s", "b")
    assert error.value.kind == kind
    assert type(error.value) is DriverError
    assert error.value.data == {"sent": False, "status": int(answer[:3])}


@pytest.mark.parametrize("place", ["EHLO", "MAIL", "RCPT", "DATA"])
def test_a_connection_that_drops_before_the_message(tmp_path: Path, place: str) -> None:
    rules = Rules(replies={place: "drop", "HELO": "drop"})
    with mail_server(rules) as server, pytest.raises(DriverError) as error:
        make(tmp_path, server.port).send(ANN, "s", "b")
    assert (error.value.kind, error.value.data) == ("unavailable", {"sent": False})


def test_a_connection_that_drops_after_the_message(tmp_path: Path) -> None:
    with mail_server(Rules(replies={".": "drop"})) as server, pytest.raises(DriverError) as error:
        make(tmp_path, server.port).send(ANN, "s", "b")
    # The server may have taken the message: nobody knows.
    assert (error.value.kind, error.value.data) == ("unavailable", {})
    assert "may have been sent" in error.value.message


@pytest.mark.parametrize(("place", "data"), [("MAIL", {"sent": False}), (".", {})])
def test_a_server_that_does_not_answer(tmp_path: Path, place: str, data: dict[str, Any]) -> None:
    rules = Rules(replies={place: "silence"})
    with mail_server(rules) as server, pytest.raises(DriverError) as error:
        make(tmp_path, server.port, timeout=0.5).send(ANN, "s", "b")
    assert (error.value.kind, error.value.data) == ("timeout", data)


# What the server does at which place, and what the error says: its kind, and whether nothing was
# sent. The core keeps the record of a line with ONCE after `timeout` and `unavailable`, unless the
# error has `sent: False`.
FAILURES: list[tuple[str, str, str, bool]] = [
    ("CONNECT", "drop", "unavailable", True),
    ("CONNECT", "silence", "unavailable", True),
    ("CONNECT", "421 busy", "unavailable", True),
    ("EHLO", "silence", "timeout", True),
    ("MAIL", "drop", "unavailable", True),
    ("MAIL", "451 later", "unavailable", True),
    ("MAIL", "what", "unavailable", True),
    ("RCPT", "silence", "timeout", True),
    ("RCPT", "450 later", "unavailable", True),
    ("DATA", "drop", "unavailable", True),
    ("DATA", "silence", "timeout", True),
    ("DATA", "451 later", "unavailable", True),
    # The server read the whole message and refuses it.
    (".", "452 full", "unavailable", True),
    (".", "421 closing", "unavailable", True),
    (".", "554 this is spam", "invalid_request", True),
    # It read the message, and does not say what it did with it.
    (".", "drop", "unavailable", False),
    (".", "silence", "timeout", False),
    (".", "what", "unavailable", False),
    (".", "250" + "x" * 9000, "unavailable", False),
    (".", "354 go on", "unavailable", False),
]


@pytest.mark.parametrize(("place", "reply", "kind", "nothing_sent"), FAILURES)
def test_which_failures_say_that_nothing_was_sent(
    tmp_path: Path, place: str, reply: str, kind: str, nothing_sent: bool
) -> None:
    rules = Rules(replies={place: reply, **({"HELO": reply} if place == "EHLO" else {})})
    timeout = 0.5 if reply == "silence" else 10
    with mail_server(rules) as server, pytest.raises(DriverError) as error:
        make(tmp_path, server.port, timeout=timeout).send(ANN, "s", "b")
    assert error.value.kind == kind
    assert error.value.data.get("sent") is (False if nothing_sent else None)
    assert ("may have been sent" in error.value.message) != nothing_sent


@pytest.mark.parametrize(
    ("reply", "reasons", "sent"),
    [
        # Nobody knows whether the first message arrived: the second run does not send it again.
        ("drop", ["interrupted", "interrupted"], 1),
        ("what", ["interrupted", "interrupted"], 1),
        # The server did not take it: the second run tries again.
        ("452 full", ["unavailable", "unavailable"], 2),
    ],
)
def test_two_runs_of_a_line_with_once_that_fails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, reply: str, reasons: list[str], sent: int
) -> None:
    on = project(tmp_path, monkeypatch)
    with mail_server(Rules(replies={".": reply})) as server:
        on(server.port)
        flows = Skein(tmp_path)
        for reason in reasons:
            run = flows.run("flows/greet.skein", {"address": ANN})
            assert run.status == "failed" and reason in run.explain(), run.explain()
    assert server.commands.count("DATA") == sent


@pytest.mark.parametrize(
    "given",
    [
        {"to": []},
        {"to": "no address"},
        {"cc": "ann@example.com, ben@example.com"},
        {"reply_to": "x"},
        {"subject": "a\nb"},
        {"attachments": "a.txt"},
        {"attachments": ["none.txt"]},
    ],
)
def test_a_message_that_is_refused_before_it_goes_out(tmp_path: Path, given: Any) -> None:
    with mail_server() as server, pytest.raises(DriverError) as error:
        make(tmp_path, server.port).send(**{"to": ANN, "subject": "s", "body": "b", **given})
    assert (error.value.kind, error.value.data) == ("invalid_request", {"sent": False})
    assert server.commands == []


@pytest.mark.parametrize("end", ["drop", "silence", "500 what"])
def test_a_bad_goodbye_is_no_error(tmp_path: Path, end: str) -> None:
    with mail_server(Rules(replies={"QUIT": end})) as server:
        assert make(tmp_path, server.port, timeout=0.5).send(ANN, "s", "b")["id"]
    assert len(server.mails) == 1


def test_the_password_is_in_no_message(tmp_path: Path) -> None:
    rules = Rules(replies={"MAIL": f"550 I know {PASSWORD}"})
    with mail_server(rules) as server, pytest.raises(DriverError) as error:
        make(tmp_path, server.port).send(ANN, "s", "b")
    assert "I know ***" in error.value.message


# ---- the settings -------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("wrong", "message"),
    [
        ({"security": "ssl"}, "security is starttls, tls or none"),
        ({"username": "me"}, "in the clear"),  # with security none
        ({"from_address": "support"}, "from_address"),
        ({"host": ""}, "host"),
        ({"port": 70000}, "port"),
        ({"timeout": 0}, "timeout"),
    ],
)
def test_settings_that_make_no_sense(tmp_path: Path, wrong: dict[str, Any], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        make(tmp_path, **{"port": 25, **wrong})


@pytest.mark.parametrize(("security", "port"), [("starttls", 587), ("tls", 465), ("none", 25)])
def test_the_port_follows_from_the_security(security: str, port: int) -> None:
    config = SmtpEmail.Config(
        host="h",
        port=None,
        username="",
        password="p",
        from_address="a@example.com",
        security=security,
        timeout=1.0,
    )
    assert config.port_number == port


def test_without_a_login_no_password_is_needed(tmp_path: Path) -> None:
    with mail_server() as server:
        given = {
            "host": "localhost",
            "port": server.port,
            "security": "none",
            "from_address": "support@shop.example",
        }
        driver = driver_for_test(SmtpEmail, root=tmp_path, settings=given, environ={})
        driver.send(ANN, "s", "b")
        login = {**given, "security": "starttls", "username": "me"}
        with pytest.raises(ValueError, match="password"):
            driver_for_test(SmtpEmail, root=tmp_path, settings=login, environ={})
    assert len(server.mails) == 1


@pytest.mark.parametrize("login", [False, True])
def test_the_client_greets_again_after_starttls(
    tmp_path: Path, login: bool, monkeypatch: pytest.MonkeyPatch
) -> None:
    # A server forgets the first EHLO with STARTTLS (RFC 3207), and many refuse MAIL without one.
    context, trusted = certificate(tmp_path)
    monkeypatch.setenv("SSL_CERT_FILE", str(trusted))
    rules = Rules(tls=context, login=("me", PASSWORD) if login else None)
    with mail_server(rules) as server:
        given = {"username": "me"} if login else {}
        make(tmp_path, server.port, security="starttls", **given).send(ANN, "s", "b")
    names = [command.split()[0] for command in server.commands]
    assert "EHLO" in names[names.index("STARTTLS") : names.index("MAIL")]


def test_the_login_that_a_server_repeats_is_masked(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    context, trusted = certificate(tmp_path)
    monkeypatch.setenv("SSL_CERT_FILE", str(trusted))
    sent = base64.b64encode(f"\0me\0{PASSWORD}".encode()).decode()
    rules = Rules(tls=context, login=("me", PASSWORD), replies={"AUTH": f"535 bad {sent}"})
    with mail_server(rules) as server, pytest.raises(DriverError) as error:
        make(tmp_path, server.port, security="starttls", username="me").send(ANN, "s", "b")
    assert "535 bad ***" in error.value.message


@pytest.mark.parametrize("username", ["me", "zoé"])
def test_a_login_that_is_not_ascii(
    tmp_path: Path, username: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    context, trusted = certificate(tmp_path)
    monkeypatch.setenv("SSL_CERT_FILE", str(trusted))
    password = "clé" if username == "me" else PASSWORD
    given = {
        "host": "localhost",
        "security": "starttls",
        "username": username,
        "from_address": "support@shop.example",
    }
    environ = {"SKEIN_DRIVERS__EMAIL__PASSWORD": password}
    with mail_server(Rules(tls=context, login=("x", "y"))) as server:
        driver = driver_for_test(
            SmtpEmail, root=tmp_path, settings={**given, "port": server.port}, environ=environ
        )
        with pytest.raises(DriverError) as error:
            driver.send(ANN, "s", "b")
    assert (error.value.kind, error.value.data) == ("auth", {"sent": False})
    assert "ASCII" in error.value.message and "é" not in error.value.message
    assert server.mails == []
