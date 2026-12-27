"""The `teams` driver: the contract suite over the fake, the flags, and the webhook, requests,
pages and errors against a server on this machine."""

from __future__ import annotations

import functools
import json
import logging
from collections.abc import Callable
from datetime import date
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl

import httpx2 as httpx
import pytest
from failures import WAYS, broken, outcome
from pets import Asked, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test

from skein_drivers_openapi import flags
from skein_drivers_teams import ScriptedTeams, Teams, TeamsApi

TOKEN = "person-token-of-the-test-123"
SECRET = "client-secret-of-the-test-123"
SIG = "sig-of-the-test-123456789"
TEAM, CHANNEL = "0f9a-team", "19:abc@thread.tacv2"

SAMPLES: dict[str, dict[str, Any]] = {
    "post_webhook": {"card": "hello"},
    "post_message": {"team": TEAM, "channel": CHANNEL, "text": "hello"},
    "reply": {"team": TEAM, "channel": CHANNEL, "message": "17", "text": "hello"},
    "messages": {"team": TEAM, "channel": CHANNEL},
    "channels": {"team": TEAM},
    "api_get": {"path": "/me"},
    "api_post": {"path": "/me/sendMail"},
}

TestTeams = contract_suite(
    Teams, functools.cache(lambda: ScriptedTeams(empty=True)), samples=SAMPLES
)


def make(root: Path, url: str, hook: str = "", token: str = TOKEN, **settings: Any) -> Any:
    environ = {}
    if token:
        environ["SKEIN_DRIVERS__TEAMS__TOKEN"] = token
    if hook:
        environ["SKEIN_DRIVERS__TEAMS__WEBHOOK_URL"] = hook
    if "client_id" in settings:
        environ["SKEIN_DRIVERS__TEAMS__CLIENT_SECRET"] = SECRET
    given = {"base_url": url, **settings}
    return driver_for_test(TeamsApi, root=root, settings=given, environ=environ)


def said(body: Any, status: int = 200) -> Reply:
    return Reply(status, json.dumps(body), {"Content-Type": "application/json"})


def hook_of(url: str) -> str:
    return f"{url}/workflows/abc/triggers/manual?api-version=1&sig={SIG}"


def test_the_flag_of_every_capability() -> None:
    assert flags(Teams) == {
        "post_webhook": "",
        "post_message": "",
        "reply": "",
        "messages": "read_only",
        "channels": "read_only",
        "api_get": "read_only",
        "api_download": "idempotent",
        "api_post": "",
    }


def test_a_text_goes_to_the_webhook_as_a_card(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.DEBUG)
    with service(lambda asked: Reply(202, "")) as web:
        api = make(tmp_path, "http://127.0.0.1:1", hook_of(web.url), token="")
        got = api.post_webhook("**not bold** [x](http://evil)")
    assert got == {"accepted": True, "status": 202}
    (asked,) = web.asked
    assert asked.query == [("api-version", "1"), ("sig", SIG)]
    assert "authorization" not in asked.headers
    sent = json.loads(asked.body)
    card = sent["attachments"][0]["content"]
    assert sent["type"] == "message" and card["type"] == "AdaptiveCard"
    run = card["body"][0]["inlines"][0]
    assert run == {"type": "TextRun", "text": "**not bold** [x](http://evil)"}
    assert SIG not in caplog.text and "workflows/abc" not in caplog.text


@pytest.mark.parametrize(
    "card",
    [
        {"type": "AdaptiveCard", "body": []},
        {"type": "message", "attachments": []},
    ],
)
def test_a_card_is_sent_as_it_is(tmp_path: Path, card: dict[str, Any]) -> None:
    with service(lambda asked: Reply(200, "1")) as web:
        make(tmp_path, "http://127.0.0.1:1", hook_of(web.url)).post_webhook(card)
    sent = json.loads(web.asked[0].body)
    assert sent == card or sent["attachments"][0]["content"] == card


@pytest.mark.parametrize(
    ("reply", "kind"),
    [
        (Reply(401, f"no {SIG}"), "auth"),
        (Reply(404), "not_found"),
        (Reply(429), "rate_limit"),
        (Reply(500), "unavailable"),
        (Reply(302, "", {"Location": "https://login.example/"}), "auth"),
    ],
)
def test_the_address_of_the_webhook_is_in_no_message(
    tmp_path: Path, caplog: pytest.LogCaptureFixture, reply: Reply, kind: str
) -> None:
    caplog.set_level(logging.DEBUG)
    with service(lambda asked: reply) as web:
        api = make(tmp_path, "http://127.0.0.1:1", hook_of(web.url))
        with pytest.raises(DriverError) as error:
            api.post_webhook("x")
    assert error.value.kind == kind and "sent" not in error.value.data
    for text in (str(error.value), repr(error.value.data), caplog.text):
        assert SIG not in text and "workflows/abc" not in text


@pytest.mark.parametrize("way", list(WAYS))
def test_each_way_to_fail_of_the_webhook(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, way: str
) -> None:
    with broken(way, monkeypatch) as settings:
        url = settings.pop("base_url")
        api = make(tmp_path, "http://127.0.0.1:1", hook_of(url), **settings)
        assert outcome(lambda: api.post_webhook("x")) == WAYS[way]


@pytest.mark.parametrize("way", list(WAYS))
@pytest.mark.parametrize(
    ("name", "args"), [("channels", (TEAM,)), ("post_message", (TEAM, CHANNEL, "x"))]
)
def test_each_way_to_fail_of_graph(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, way: str, name: str, args: tuple[str, ...]
) -> None:
    with broken(way, monkeypatch) as settings:
        api = make(tmp_path, settings.pop("base_url"), **settings)
        assert outcome(lambda: getattr(api, name)(*args)) == WAYS[way]


def test_a_message_and_a_reply_are_plain_text(tmp_path: Path) -> None:
    with service(lambda asked: said({"id": "17"}, 201)) as web:
        api = make(tmp_path, web.url)
        assert api.post_message(TEAM, CHANNEL, "<b>x</b>") == {"id": "17"}
        assert api.reply(TEAM, CHANNEL, "17", "<at>y</at>") == {"id": "17"}
    first, second = web.asked
    base = f"/teams/{TEAM}/channels/19%3Aabc%40thread.tacv2/messages"
    assert (first.path, second.path) == (base, base + "/17/replies")
    assert json.loads(first.body) == {"body": {"contentType": "text", "content": "<b>x</b>"}}
    assert first.headers["authorization"] == f"Bearer {TOKEN}"


@pytest.mark.parametrize("reply", [said({}, 201), said({"id": "1"}, 200), Reply(201, "<p/>")])
def test_a_message_that_is_not_surely_posted(tmp_path: Path, reply: Reply) -> None:
    with service(lambda asked: reply) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).post_message(TEAM, CHANNEL, "x")
    assert "sent" not in error.value.data


def test_a_program_cannot_post(tmp_path: Path) -> None:
    api = make(tmp_path, "http://127.0.0.1:1", token="", tenant="t", client_id="c")
    calls: list[Callable[[], Any]] = [
        lambda: api.post_message(TEAM, CHANNEL, "x"),
        lambda: api.reply(TEAM, CHANNEL, "1", "x"),
    ]
    for call in calls:
        with pytest.raises(DriverError, match="post_webhook") as error:
            call()
        assert error.value.kind == "auth" and error.value.data == {"sent": False}


def test_a_program_reads_with_a_token_of_its_own(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    seen: list[httpx.Request] = []

    def login(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json={"access_token": "app-token-123456", "expires_in": 3600})

    monkeypatch.setattr(
        TeamsApi,
        "_login_client",
        lambda self, address: httpx.Client(transport=httpx.MockTransport(login)),
    )
    with service(lambda asked: said({"value": [{"id": "c"}]})) as web:
        api = make(tmp_path, web.url, token="", tenant="acme.example", client_id="c")
        assert api.channels(TEAM) == {"channels": [{"id": "c"}], "truncated": False}
    assert web.asked[0].headers["authorization"] == "Bearer app-token-123456"
    assert str(seen[0].url) == ("https://login.microsoftonline.com/acme.example/oauth2/v2.0/token")
    form = dict(parse_qsl(seen[0].content.decode()))
    assert form["client_secret"] == SECRET
    assert form["scope"] == "https://graph.microsoft.com/.default"


@pytest.mark.parametrize(
    ("name", "args", "setting"),
    [
        ("post_webhook", ("x",), "webhook_url"),
        ("channels", (TEAM,), "client_secret"),
        ("api_get", ("/me",), "client_secret"),
        ("post_message", (TEAM, CHANNEL, "x"), "token"),
    ],
)
def test_a_call_without_its_secret_names_the_setting(
    tmp_path: Path, name: str, args: tuple[str, ...], setting: str
) -> None:
    api = make(tmp_path, "http://127.0.0.1:1", token="")
    with pytest.raises(DriverError, match=setting) as error:
        getattr(api, name)(*args)
    assert error.value.data == {"sent": False}


def test_the_messages_of_pages_up_to_a_limit(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        if ("$skiptoken", "2") in asked.query:
            return said({"value": [{"id": "3"}, {"id": "4"}]})
        following = f"{web.url}/teams/x/messages?$skiptoken=2"
        return said({"value": [{"id": "1"}, {"id": "2"}], "@odata.nextLink": following})

    with service(answer) as web:
        api = make(tmp_path, web.url)
        all_of = api.messages(TEAM, CHANNEL)
        three = api.messages(TEAM, CHANNEL, limit=3)
        two = api.messages(TEAM, CHANNEL, limit=2)
    assert [m["id"] for m in all_of["messages"]] == ["1", "2", "3", "4"]
    assert all_of["truncated"] is False
    assert len(three["messages"]) == 3 and three["truncated"] is True
    assert len(two["messages"]) == 2 and two["truncated"] is True
    assert web.asked[0].query == [("$top", "50")]
    assert len(web.asked) == 5


@pytest.mark.parametrize(
    "link",
    ["https://other.example/x", "http://x:abc/y", "{url}/teams/0f9a-team/channels"],
)
def test_a_next_page_that_is_not_taken(tmp_path: Path, link: str) -> None:
    def answer(asked: Asked) -> Reply:
        return said({"value": [], "@odata.nextLink": link.format(url=web.url)})

    with service(answer) as web:
        with pytest.raises(DriverError) as error:
            make(tmp_path, web.url).channels(TEAM)
        assert len(web.asked) == 1
    assert "sent" not in error.value.data and TOKEN not in str(error.value)


@pytest.mark.parametrize("body", [{"value": None}, [1], {}])
def test_an_answer_that_is_no_list(tmp_path: Path, body: Any) -> None:
    with service(lambda asked: said(body)) as web, pytest.raises(DriverError):
        make(tmp_path, web.url).channels(TEAM)


def test_a_delta_is_one_page(tmp_path: Path) -> None:
    page = {"value": [], "@odata.nextLink": "https://other.example/x"}
    with service(lambda asked: said(page)) as web:
        assert make(tmp_path, web.url).api_get("/teams/x/channels/y/messages/delta") == page
    assert len(web.asked) == 1


@pytest.mark.parametrize(
    "path",
    [
        "/informationProtection/bitlocker/recoveryKeys/1",
        "/directory/deviceLocalCredentials/1",
        "/directory/%64eviceLocalCredentials/1",
    ],
)
def test_a_raw_read_of_a_password_is_refused(tmp_path: Path, path: str) -> None:
    with pytest.raises(DriverError, match="/v1.0/") as error:
        make(tmp_path, "http://127.0.0.1:1/v1.0").api_get(path)
    assert error.value.data == {"sent": False}


def test_a_secret_in_a_raw_answer_is_told(tmp_path: Path) -> None:
    body = {"value": [{"secretText": "made-by-graph-123"}]}
    with service(lambda asked: said(body)) as web:
        api = make(tmp_path, web.url)
        api.api_post("/applications/1/addPassword", body={})
    assert "made-by-graph-123" not in api._clean("made-by-graph-123")


@pytest.mark.parametrize(
    ("name", "args"),
    [
        ("channels", ("",)),
        ("channels", ("..",)),
        ("reply", (TEAM, CHANNEL, ".", "x")),
        ("messages", (TEAM, CHANNEL, 0)),
        ("post_message", (TEAM, CHANNEL, "")),
        ("post_webhook", ({"type": "other"},)),
    ],
)
def test_what_is_refused_before_a_request(tmp_path: Path, name: str, args: tuple[Any, ...]) -> None:
    api = make(tmp_path, "http://127.0.0.1:1", hook_of("http://127.0.0.1:1"))
    with pytest.raises(DriverError) as error:
        getattr(api, name)(*args)
    assert error.value.data == {"sent": False}


@pytest.mark.parametrize(
    "hook",
    [f"http://host.example/?sig={SIG}", f"https://x:abc/?sig={SIG}", f"ftp://h/{SIG}"],
)
def test_a_webhook_that_is_no_https_address(tmp_path: Path, hook: str) -> None:
    with pytest.raises(Exception, match="webhook_url") as error:
        make(tmp_path, "https://graph.example", hook)
    assert SIG not in str(error.value)


def test_a_client_secret_needs_the_app(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__TEAMS__CLIENT_SECRET": SECRET}
    with pytest.raises(Exception, match="tenant"):
        driver_for_test(TeamsApi, root=tmp_path, settings={}, environ=environ)


@pytest.mark.parametrize(
    "name",
    [
        "temporaryAccessPass",
        "newPassword",
        "secretText",
        "clientSecret",
        "clientState",
        "secretKey",
        "inviteRedeemUrl",
        "passcode",
    ],
)
def test_a_fresh_secret_of_graph_is_told(tmp_path: Path, name: str) -> None:
    body = {"value": [{"passwordCredentials": [{name: "made-by-graph-123"}]}]}
    with service(lambda asked: said(body)) as web:
        api = make(tmp_path, web.url)
        api.api_post("/x", body={})
    assert "made-by-graph-123" not in api._clean("made-by-graph-123")


@pytest.mark.parametrize("value", [date(2026, 1, 1), float("nan"), b"x"])
def test_a_card_that_is_no_json(tmp_path: Path, value: Any) -> None:
    with service(lambda asked: Reply(202, "")) as web:
        api = make(tmp_path, web.url, hook_of(web.url))
        with pytest.raises(DriverError) as error:
            api.post_webhook({"type": "AdaptiveCard", "body": [value]})
        assert not web.asked
    assert error.value.kind == "invalid_request" and error.value.data == {"sent": False}


def test_messages_says_what_it_leaves_out() -> None:
    said_of = " ".join((Teams.messages.__doc__ or "").split())
    assert "no replies" in said_of and "last change" in said_of
