"""The `telegram` driver: the contract suite over the fake, the flags, and requests and errors
against a server on this machine."""

from __future__ import annotations

import functools
import json
import logging
import tracemalloc
from pathlib import Path
from typing import Any

import pytest
from failures import WAYS, broken, outcome
from pets import Answer, Asked, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test

from skein_drivers_openapi import flags
from skein_drivers_telegram import ScriptedTelegram, Telegram, TelegramApi

TOKEN = "123456:token-of-the-test"
JSON = {"Content-Type": "application/json"}
SAMPLES: dict[str, dict[str, Any]] = {
    "api_get": {"method": "getMe"},
    "api_download": {"path": "getMe", "to": "out"},
    "api_post": {"method": "setMyName"},
    "send_message": {"chat": "@news", "text": "Hello"},
    "edit_message_text": {"chat": "@news", "message": 1, "text": "Hello"},
}

TestTelegram = contract_suite(
    Telegram, functools.cache(lambda: ScriptedTelegram(empty=True)), samples=SAMPLES
)


def make(root: Path, url: str, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__TELEGRAM__TOKEN": TOKEN}
    given = {"base_url": url, **settings}
    return driver_for_test(TelegramApi, root=root, settings=given, environ=environ)


def says(body: Any, status: int = 200, **headers: str) -> Answer:
    found = JSON | {name.replace("_", "-"): value for name, value in headers.items()}
    return lambda asked: Reply(status, json.dumps(body), found)


def ok(result: Any) -> Answer:
    return says({"ok": True, "result": result})


def sent(asked: Asked) -> dict[str, Any]:
    found: dict[str, Any] = json.loads(asked.body)
    return found


def test_the_flag_of_every_capability() -> None:
    assert flags(Telegram) == {
        "send_message": "",
        "send_document": "",
        "edit_message_text": "",
        "get_chat": "read_only",
        "get_updates": "",
        "api_get": "read_only",
        "api_download": "idempotent",
        "api_post": "",
    }


def test_a_message_is_plain_text(tmp_path: Path) -> None:
    with service(ok({"message_id": 7})) as web:
        telegram = make(tmp_path, web.url)
        assert telegram.send_message("@news", "<b>*x*</b>") == {"message_id": 7}
        (asked,) = web.asked
        assert (asked.method, asked.path) == ("POST", f"/bot{TOKEN}/sendMessage")
        assert sent(asked) == {"chat_id": "@news", "text": "<b>*x*</b>"}
        assert "authorization" not in asked.headers


def test_the_other_methods(tmp_path: Path) -> None:
    with service(ok({"id": 1})) as web:
        telegram = make(tmp_path, web.url)
        telegram.edit_message_text(-100, 7, "new")
        telegram.get_chat("@news")
        telegram.get_updates(offset=5, limit=2)
        telegram.api_get("getMe")
        telegram.api_get("getChatMember", {"chat_id": 1, "ids": [1, 2]})
        telegram.api_post("setMyName", {"name": "x"})
        edit, chat, updates, me, member, name = web.asked
        assert sent(edit) == {"chat_id": -100, "message_id": 7, "text": "new"}
        assert (chat.method, dict(chat.query)) == ("GET", {"chat_id": "@news"})
        assert (updates.method, sent(updates)) == ("POST", {"offset": 5, "limit": 2})
        assert (me.method, me.path) == ("GET", f"/bot{TOKEN}/getMe")
        assert dict(member.query) == {"chat_id": "1", "ids": "[1, 2]"}
        assert sent(name) == {"name": "x"}


def test_a_file_is_sent_as_a_form(tmp_path: Path) -> None:
    (tmp_path / "report.txt").write_bytes(b"all good")
    with service(ok({"message_id": 8})) as web:
        make(tmp_path, web.url).send_document("@news", "report.txt", "The report")
        (asked,) = web.asked
        assert asked.path == f"/bot{TOKEN}/sendDocument"
        assert asked.headers["content-type"].startswith("multipart/form-data")
        assert b"all good" in asked.body and b'filename="report.txt"' in asked.body
        assert b"The report" in asked.body and b"@news" in asked.body


@pytest.mark.parametrize("name", ["none.txt", "empty.txt"])
def test_a_file_that_cannot_be_sent(tmp_path: Path, name: str) -> None:
    (tmp_path / "empty.txt").write_bytes(b"")
    with service(ok({})) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).send_document("@news", name)
    assert error.value.data == {"sent": False}
    assert web.asked == []


@pytest.mark.parametrize(
    ("name", "params"),
    [
        ("send_message", {"chat": 1, "text": "x" * 4097}),
        ("send_message", {"chat": 1, "text": ""}),
        ("edit_message_text", {"chat": 1, "message": 2, "text": "x" * 4097}),
        ("send_document", {"chat": 1, "file": "a", "caption": "x" * 1025}),
        ("get_updates", {"offset": None, "limit": 101}),
        ("api_get", {"method": "getUpdates"}),
        ("api_get", {"method": "GETUPDATES"}),
        ("api_get", {"method": "sendMessage"}),
        ("api_get", {"method": "getMe/../sendMessage"}),
        ("api_post", {"method": "x?y"}),
    ],
)
def test_what_is_refused_before_it_is_sent(
    tmp_path: Path, name: str, params: dict[str, Any]
) -> None:
    with service(ok({})) as web:
        for driver in (make(tmp_path, web.url), ScriptedTelegram(empty=True)):
            with pytest.raises(DriverError) as error:
                driver.precheck(name, params)
            assert error.value.data == {"sent": False}
        assert web.asked == []


def test_a_text_of_4096_signs_is_taken(tmp_path: Path) -> None:
    make(tmp_path, "http://x").precheck("send_message", {"chat": 1, "text": "x" * 4096})


def no(code: int, description: str, **parameters: Any) -> Answer:
    body: dict[str, Any] = {"ok": False, "error_code": code, "description": description}
    if parameters:
        body["parameters"] = parameters
    return says(body, code)


@pytest.mark.parametrize(
    ("status", "description", "kind"),
    [
        (400, "Bad Request: chat not found", "not_found"),
        (400, "Bad Request: message text is empty", "invalid_request"),
        (401, "Unauthorized", "auth"),
        (403, "Forbidden: bot was blocked by the user", "auth"),
        (404, "Not Found", "not_found"),
        (409, "Conflict", "invalid_request"),
        (429, "Too Many Requests", "rate_limit"),
        (502, "Bad Gateway", "unavailable"),
    ],
)
def test_an_error(tmp_path: Path, status: int, description: str, kind: str) -> None:
    with service(no(status, description)) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).send_message(1, "x")
    assert error.value.kind == kind
    assert description in str(error.value)
    assert error.value.data == {"status": status, "error_code": status}


def test_the_wait_of_a_rate_limit_and_a_new_id(tmp_path: Path) -> None:
    web_ = service(no(429, "Too Many Requests", retry_after=14))
    with web_ as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).send_message(1, "x")
    assert error.value.retry_after_s == 14
    web_ = service(no(400, "upgraded", migrate_to_chat_id=-100123))
    with web_ as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).send_message(1, "x")
    assert error.value.data["migrate_to_chat_id"] == -100123


@pytest.mark.parametrize("body", [{"ok": False, "description": "no"}, {"result": 1}, "<html>"])
def test_a_200_that_is_no_success(tmp_path: Path, body: Any) -> None:
    with service(says(body)) as web, pytest.raises(DriverError):
        make(tmp_path, web.url).send_message(1, "x")


@pytest.mark.parametrize("way", WAYS)
def test_a_connection_that_fails(tmp_path: Path, way: str, monkeypatch: pytest.MonkeyPatch) -> None:
    with broken(way, monkeypatch) as settings:
        telegram = make(tmp_path, settings.pop("base_url"), **settings)
        assert outcome(lambda: telegram.send_message(1, "x")) == WAYS[way]


def held(telegram: Any, caplog: pytest.LogCaptureFixture, error: Any) -> str:
    found = f"{error} {error.data} {telegram.log.records} {telegram.metrics.__dict__}"
    return f"{found} {caplog.text}"


@pytest.mark.parametrize(
    "answer",
    [
        ok({}),
        no(401, f"bad token {TOKEN}"),
        says({}, 302, Location=f"/bot{TOKEN}/other"),
        says("not json", 500),
    ],
)
def test_the_token_is_in_no_message_record_or_log(
    tmp_path: Path, answer: Answer, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.DEBUG)
    with service(answer) as web:
        telegram = make(tmp_path, web.url)
        error: Any = DriverError("none", kind="unavailable")
        try:
            telegram.send_message(1, "x")
        except DriverError as found:
            error = found
    assert "token-of-the-test" not in held(telegram, caplog, error)


def test_the_token_is_not_in_the_error_of_a_broken_connection(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.DEBUG)
    telegram = make(tmp_path, "http://127.0.0.1:1")
    with pytest.raises(DriverError) as error:
        telegram.get_chat(1)
    assert "token-of-the-test" not in held(telegram, caplog, error.value)


def test_the_call_record_has_no_token(tmp_path: Path) -> None:
    seen: list[dict[str, Any]] = []
    with service(ok({})) as web:
        telegram = make(tmp_path, web.url)
        telegram.usage = lambda **given: seen.append(given)
        telegram.get_chat(1)
    assert seen == [{"method": "GET", "path": "/bot***/getChat", "status": 200}]


def test_a_redirect_to_another_host_is_not_followed(tmp_path: Path) -> None:
    with service(ok({})) as other:
        away = says({}, 302, Location=f"{other.url}/bot{TOKEN}/getChat")
        with service(away) as web, pytest.raises(DriverError) as error:
            make(tmp_path, web.url).get_chat(1)
        assert other.asked == []
    assert "token-of-the-test" not in str(error.value)


@pytest.mark.parametrize("token", ["a/b", "a?b", "a#b", "a\nb", "../x"])
def test_a_token_that_would_change_the_address(tmp_path: Path, token: str) -> None:
    with pytest.raises(ValueError) as error:
        driver_for_test(
            TelegramApi, root=tmp_path, environ={"SKEIN_DRIVERS__TELEGRAM__TOKEN": token}
        )
    assert token not in str(error.value)


@pytest.mark.parametrize(
    "address", ["http://x:abc/", "http://[", "http://a:99999999999/", "//[::1", "http://exa\tmple/"]
)
def test_a_redirect_to_no_address_names_no_token(
    tmp_path: Path, address: str, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.DEBUG)
    with service(says({}, 302, Location=address)) as web:
        telegram = make(tmp_path, web.url)
        with pytest.raises(DriverError) as error:
            telegram.get_chat(1)
    assert "token-of-the-test" not in held(telegram, caplog, error.value)
    assert "sent" not in error.value.data


def test_a_socket_is_the_host_of_base_url(tmp_path: Path) -> None:
    telegram = make(tmp_path, f"unix://{tmp_path}/no.sock")
    with pytest.raises(DriverError) as error:
        telegram.get_chat(1)
    assert error.value.kind == "unavailable", str(error.value)


@pytest.mark.parametrize("method", ["getManagedBotToken", "replaceManagedBotToken"])
@pytest.mark.parametrize("name", ["api_get", "api_post"])
def test_the_token_of_another_bot_is_not_asked_for(tmp_path: Path, name: str, method: str) -> None:
    for driver in (make(tmp_path, "http://x"), ScriptedTelegram(empty=True)):
        for written in (method, method.lower()):
            with pytest.raises(DriverError, match="token") as error:
                driver.precheck(name, {"method": written})
            assert error.value.data == {"sent": False}


def test_a_file_that_is_too_large_is_not_read(tmp_path: Path) -> None:
    with (tmp_path / "big").open("wb") as file:
        file.truncate(50 * 1000 * 1000 + 1)
    with service(ok({})) as web:
        telegram = make(tmp_path, web.url)
        tracemalloc.start()
        try:
            with pytest.raises(DriverError, match="50000001 bytes") as error:
                telegram.send_document("@news", "big")
            peak = tracemalloc.get_traced_memory()[1]
        finally:
            tracemalloc.stop()
    assert error.value.data == {"sent": False} and web.asked == []
    assert peak < 5_000_000


@pytest.mark.parametrize("own", [True, False], ids=["telegram", "other"])
def test_a_long_word_with_a_token_in_an_error(tmp_path: Path, own: bool) -> None:
    """Another bot's token, which only the shape of its path gives away, in Telegram's own error
    and in one that is not."""
    other = "/bot999:token-of-another"
    for said, told in (
        (f"at {other} " + "x" * 4100, "at /bot*** ..."),
        (f"at {other}", "at /bot***"),
        (other + "/" + "x" * 4100, None),
    ):
        body = {"ok": False, "description": said} if own else {"message": said}
        with service(says(body, 400)) as api, pytest.raises(DriverError) as error:
            make(tmp_path, api.url).get_chat("1")
        message = error.value.message
        assert "another" not in message and "status 400: " in message
        assert message.endswith(told or "without a space to cut it at, not shown)")
