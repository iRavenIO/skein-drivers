"""The `slack` driver: the contract suite over the fake, the flags, and requests, pages, errors
and uploads against a server on this machine."""

from __future__ import annotations

import functools
import json
import logging
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl

import pytest
from failures import WAYS, broken, outcome
from pets import Answer, Asked, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test

from skein_drivers_openapi import flags
from skein_drivers_slack import ScriptedSlack, Slack, SlackApi

TOKEN = "token-of-the-test"
JSON = {"Content-Type": "application/json; charset=utf-8"}
SAMPLES: dict[str, dict[str, Any]] = {
    "api_get": {"path": "/pins.list"},
    "api_download": {"path": "/pins.list", "to": "out"},
    "api_post": {"path": "/pins.add", "body": {}},
    "files_upload": {"file": None, "channel": "C123ABC456"},
}

# contract_suite returns a test class; pytest collects it by its name.
TestSlack = contract_suite(
    Slack, functools.cache(lambda: ScriptedSlack(empty=True)), samples=SAMPLES
)


def make(root: Path, url: str, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__SLACK__TOKEN": TOKEN}
    given = {"base_url": f"{url}/api", **settings}
    return driver_for_test(SlackApi, root=root, settings=given, environ=environ)


def says(body: Any, status: int = 200, **headers: str) -> Answer:
    found = JSON | {name.replace("_", "-"): value for name, value in headers.items()}
    return lambda asked: Reply(status, json.dumps(body), found)


def form(asked: Asked) -> dict[str, str]:
    assert asked.headers["content-type"] == "application/x-www-form-urlencoded"
    return dict(parse_qsl(asked.body.decode(), keep_blank_values=True))


# ---- the flags ----------------------------------------------------------------------------


def test_the_flag_of_every_capability() -> None:
    # A wrong flag makes the core repeat a call that must not be repeated.
    assert flags(Slack) == {
        "chat_post_message": "",
        "chat_update": "",
        "files_upload": "",
        "conversations_history": "read_only",
        "conversations_replies": "read_only",
        "conversations_list": "read_only",
        "users_lookup_by_email": "read_only",
        "api_get": "read_only",
        "api_download": "idempotent",
        "api_post": "",
    }


def test_a_message_is_never_sent_twice(tmp_path: Path) -> None:
    for error, status in (("internal_error", 200), ("ratelimited", 429)):
        with service(says({"ok": False, "error": error}, status, Retry_After="0")) as web:
            slack = make(tmp_path, web.url)
            slack.call_retries = 3
            with pytest.raises(DriverError):
                slack.chat_post_message("C1", "Hello")
            assert len(web.asked) == 1
            web.asked.clear()
            with pytest.raises(DriverError):
                slack.conversations_list()
            assert len(web.asked) == 3


# ---- requests -----------------------------------------------------------------------------


def test_a_message(tmp_path: Path) -> None:
    answer = {"ok": True, "channel": "C1", "ts": "1503435956.000247", "message": {}}
    blocks = [{"type": "section", "text": {"type": "mrkdwn", "text": "Grüße"}}]
    with service(says(answer)) as web:
        found = make(tmp_path, web.url).chat_post_message(
            "C1", "Hello & more", blocks=blocks, thread_ts="1.2", unfurl_links=False
        )
    assert found == answer
    (asked,) = web.asked
    assert (asked.method, asked.path, asked.query) == ("POST", "/api/chat.postMessage", [])
    assert asked.headers["authorization"] == f"Bearer {TOKEN}"
    assert asked.headers["user-agent"].startswith("skein-drivers-slack/")
    sent = form(asked)
    assert json.loads(sent.pop("blocks")) == blocks
    assert sent == {
        "channel": "C1",
        "text": "Hello & more",
        "thread_ts": "1.2",
        "unfurl_links": "false",
    }


def test_a_changed_message(tmp_path: Path) -> None:
    with service(says({"ok": True})) as web:
        make(tmp_path, web.url).chat_update("C1", "1.2", text="Done", blocks=[])
    assert web.asked[0].path == "/api/chat.update"
    # An empty list takes the blocks away, so it is sent.
    assert form(web.asked[0]) == {"channel": "C1", "ts": "1.2", "text": "Done", "blocks": "[]"}


def test_a_user(tmp_path: Path) -> None:
    with service(says({"ok": True, "user": {"id": "U1"}})) as web:
        found = make(tmp_path, web.url).users_lookup_by_email("mia+x@example.com")
    assert found["user"] == {"id": "U1"}
    (asked,) = web.asked
    assert (asked.method, asked.path) == ("GET", "/api/users.lookupByEmail")
    assert asked.query == [("email", "mia+x@example.com")]


def test_the_raw_calls(tmp_path: Path) -> None:
    with service(says({"ok": True})) as web:
        slack = make(tmp_path, web.url)
        slack.api_get("/conversations.info", {"channel": "C1", "include_locale": True})
        slack.api_post("/reactions.add", {"channel": "C1"}, {"name": "eyes", "timestamp": "1.2"})
        slack.api("post", "/conversations.invite", body={"channel": "C1", "users": ["U1", "U2"]})
        slack.api_post("/auth.test")
        with pytest.raises(DriverError, match="GET, POST"):
            slack.api("PUT", "/auth.test")
        with pytest.raises(DriverError, match="body"):
            slack.api_post("/pins.add", body=["C1"])
    read, reaction, invite, test = web.asked
    assert read.query == [("channel", "C1"), ("include_locale", "true")]
    assert form(reaction) == {"channel": "C1", "name": "eyes", "timestamp": "1.2"}
    assert form(invite) == {"channel": "C1", "users": "U1,U2"}
    assert (test.method, test.path, test.body) == ("POST", "/api/auth.test", b"")


# Slack takes GET for a method that changes something too, and the core repeats api_get.
@pytest.mark.parametrize(
    "path",
    [
        "/chat.postMessage",
        "/chat.delete",
        "/pins.add",
        "/files.getUploadURLExternal",
        "/conversations.join",
        "/users.setPresence",
        "/admin.users.remove",
        "/pins.add/x.list",
        "pins.list",
        "/pins.add?x=.list",
        "/list",
    ],
)
def test_api_get_only_reads(tmp_path: Path, path: str) -> None:
    with service(says({"ok": True})) as web:
        for slack in (make(tmp_path, web.url), ScriptedSlack(empty=True)):
            with pytest.raises(DriverError, match="api_post") as error:
                slack.api_get(path)
            assert error.value.kind == "invalid_request"
    assert web.asked == []


@pytest.mark.parametrize(
    "path",
    [
        "/pins.list",
        "/users.info",
        "/users.profile.get",
        "/team.billableInfo",
        "/chat.getPermalink",
        "/users.conversations",
        "/search.messages",
        "/auth.test",
        "/canvases.sections.lookup",
    ],
)
def test_the_methods_that_read(path: str) -> None:
    assert ScriptedSlack(empty=True).api_get(path) is None


# ---- pages --------------------------------------------------------------------------------


def history(asked: Asked) -> Reply:
    after = {"": "b=", "b=": "c=", "c=": ""}
    cursor = dict(asked.query).get("cursor", "")
    body = {
        "ok": True,
        "messages": [{"ts": f"{cursor or 'a'}1"}],
        "response_metadata": {"next_cursor": after[cursor]},
    }
    return Reply(200, json.dumps(body), JSON)


def test_a_list_follows_the_cursor(tmp_path: Path) -> None:
    with service(history) as web:
        found = make(tmp_path, web.url).conversations_history("C1", oldest="1.0")
    assert [message["ts"] for message in found["messages"]] == ["a1", "b=1", "c=1"]
    assert web.asked[0].query == [("channel", "C1"), ("oldest", "1.0"), ("limit", "200")]
    assert dict(web.asked[1].query)["cursor"] == "b="


def test_a_limit_gives_the_newest_messages_only(tmp_path: Path) -> None:
    with service(history) as web:
        slack = make(tmp_path, web.url)
        found = slack.conversations_history("C1", limit=20)
        assert found["response_metadata"]["next_cursor"] == "b="
        slack.conversations_history("C1", cursor="b=")
    assert [dict(asked.query) for asked in web.asked] == [
        {"channel": "C1", "limit": "20"},
        {"channel": "C1", "cursor": "b="},
    ]


def test_a_message_on_two_pages_is_there_once(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        last = "cursor" in dict(asked.query)
        body = {
            "ok": True,
            "messages": [{"ts": "1.0"}, {"ts": "3.0" if last else "2.0"}],
            "response_metadata": {"next_cursor": "" if last else "n"},
        }
        return Reply(200, json.dumps(body), JSON)

    with service(answer) as web:
        found = make(tmp_path, web.url).conversations_replies("C1", "1.0")
    assert [message["ts"] for message in found["messages"]] == ["1.0", "2.0", "3.0"]
    assert dict(web.asked[0].query)["ts"] == "1.0"


def test_channels(tmp_path: Path) -> None:
    with service(says({"ok": True, "channels": [{"id": "C1"}]})) as web:
        found = make(tmp_path, web.url, page_size=5000).conversations_list(
            types=["public_channel", "private_channel"], exclude_archived=True
        )
    assert found["channels"] == [{"id": "C1"}]
    assert dict(web.asked[0].query) == {
        "types": "public_channel,private_channel",
        "exclude_archived": "true",
        "limit": "999",
    }


# ---- errors -------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("code", "kind"),
    [
        ("invalid_auth", "auth"),
        ("not_authed", "auth"),
        ("missing_scope", "auth"),
        ("not_in_channel", "auth"),
        ("restricted_action_read_only_channel", "auth"),
        ("channel_not_found", "not_found"),
        ("users_not_found", "not_found"),
        ("ratelimited", "rate_limit"),
        ("rate_limited", "rate_limit"),
        ("internal_error", "unavailable"),
        ("fatal_error", "unavailable"),
        ("service_unavailable", "unavailable"),
        ("request_timeout", "timeout"),
        ("no_text", "invalid_request"),
        ("a_code_nobody_knows", "invalid_request"),
    ],
)
def test_an_error_in_a_good_answer(tmp_path: Path, code: str, kind: str) -> None:
    answer = says({"ok": False, "error": code}, Retry_After="7")
    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).chat_post_message("C1", "Hello")
    assert (error.value.kind, error.value.data) == (kind, {"status": 200, "error": code})
    assert f"chat.postMessage: {code}" in error.value.message
    assert error.value.retry_after_s == 7


def test_what_slack_says_about_an_error(tmp_path: Path) -> None:
    body = {
        "ok": False,
        "error": "missing_scope",
        "needed": "chat:write",
        "provided": "users:read",
        "response_metadata": {"messages": [f"[ERROR] no {TOKEN}"]},
    }
    with service(says(body)) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).chat_post_message("C1", "Hello")
    assert "needed: chat:write" in error.value.message
    assert "[ERROR] no ***" in error.value.message
    assert error.value.data == {"status": 200, "error": "missing_scope", "needed": "chat:write"}


def test_a_status_that_is_an_error(tmp_path: Path) -> None:
    answer = says({"ok": False, "error": "ratelimited"}, 429, Retry_After="30")
    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).conversations_history("C1", limit=1)
    assert (error.value.kind, error.value.retry_after_s) == ("rate_limit", 30)
    assert error.value.data == {"status": 429}


def test_an_answer_that_is_not_from_slack(tmp_path: Path) -> None:
    for body in ("<html>", {"hello": 1}, None):
        with service(says(body)) as web, pytest.raises(DriverError) as error:
            make(tmp_path, web.url).chat_post_message("C1", "Hello")
        assert error.value.kind == "unavailable"
        assert "sent" not in error.value.data  # nobody knows


def test_a_warning_goes_to_the_log(tmp_path: Path) -> None:
    with service(says({"ok": True, "warning": "message_truncated"})) as web:
        slack = make(tmp_path, web.url)
        slack.chat_post_message("C1", "x" * 41000)
    (record,) = [r for r in slack.log.records if r["level"] == "warning"]
    assert "message_truncated" in record["message"]


def test_the_token_is_needed(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="(?i)token"):
        driver_for_test(SlackApi, root=tmp_path, settings={}, environ={})


# ---- files --------------------------------------------------------------------------------


def upload(web: Any, broken: str = "", status: int = 200, address: str = "") -> Answer:
    """Slack's three steps. `broken` is the one that gives an error with `status`."""

    def answer(asked: Asked) -> Reply:
        name = asked.path.rpartition("/")[2]
        if name == broken:
            return Reply(status, json.dumps({"ok": False, "error": "internal_error"}), JSON)
        if name == "ticket":
            return Reply(200, "OK - 10", {"Content-Type": "text/plain"})
        body: dict[str, Any] = {"ok": True, "files": [{"id": "F1", "title": "notes"}]}
        if name == "files.getUploadURLExternal":
            url = address or f"{web['url']}/upload/v1/ticket"
            body = {"ok": True, "upload_url": url, "file_id": "F1"}
        return Reply(200, json.dumps(body), JSON)

    return answer


def test_a_file_of_the_project(tmp_path: Path) -> None:
    (tmp_path / "out").mkdir()
    (tmp_path / "out" / "notes.txt").write_bytes(b"Buy bread.")
    place: dict[str, str] = {}
    with service(upload(place)) as web:
        place["url"] = web.url
        found = make(tmp_path, web.url).files_upload(
            "out/notes.txt", channel="C1", thread_ts="1.2", initial_comment="Here."
        )
    assert found["files"] == [{"id": "F1", "title": "notes"}]
    ticket, sent, done = web.asked
    assert form(ticket) == {"filename": "notes.txt", "length": "10"}
    assert (sent.method, sent.path, sent.body) == ("POST", "/upload/v1/ticket", b"Buy bread.")
    assert sent.headers["content-type"] == "application/octet-stream"
    assert "authorization" not in sent.headers  # the address is the ticket
    given = form(done)
    assert json.loads(given.pop("files")) == [{"id": "F1", "title": "notes.txt"}]
    assert given == {"channel_id": "C1", "thread_ts": "1.2", "initial_comment": "Here."}


def test_a_text_as_a_file(tmp_path: Path) -> None:
    place: dict[str, str] = {}
    with service(upload(place)) as web:
        place["url"] = web.url
        make(tmp_path, web.url).files_upload(
            content="é", filename="a.py", title="A", snippet_type="python", alt_txt="code"
        )
    assert form(web.asked[0]) == {
        "filename": "a.py",
        "length": "2",
        "snippet_type": "python",
        "alt_txt": "code",
    }
    assert web.asked[1].body == "é".encode()
    assert form(web.asked[2]) == {"files": '[{"id": "F1", "title": "A"}]'}


@pytest.mark.parametrize(
    ("broken", "status", "known"),
    [
        ("files.getUploadURLExternal", 200, True),
        ("files.getUploadURLExternal", 500, True),
        ("ticket", 500, True),
        # The last step shows the file, so nobody knows whether it did.
        ("files.completeUploadExternal", 200, False),
        ("files.completeUploadExternal", 500, False),
    ],
)
def test_an_upload_that_breaks(tmp_path: Path, broken: str, status: int, known: bool) -> None:
    place: dict[str, str] = {}
    with service(upload(place, broken, status)) as web:
        place["url"] = web.url
        with pytest.raises(DriverError) as error:
            make(tmp_path, web.url).files_upload(content="x", filename="a.txt", channel="C1")
    assert error.value.kind == "unavailable"
    assert error.value.data.get("sent") is (False if known else None)
    assert "/upload/" not in error.value.message  # who has the address can send a file


@pytest.mark.parametrize("address", ["http://other.example/x", "ftp://slack.com/x", "/x", "a b"])
def test_an_address_for_the_file_that_is_not_safe(tmp_path: Path, address: str) -> None:
    with service(upload({}, address=address)) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).files_upload(content="x", filename="a.txt")
    assert (error.value.kind, error.value.data["sent"]) == ("unavailable", False)
    assert len(web.asked) == 1


@pytest.mark.parametrize("host", ["a" * 100, "x..y"], ids=["long label", "empty label"])
def test_an_address_for_the_file_that_no_host_can_have(tmp_path: Path, host: str) -> None:
    address = f"https://{host}/u"
    with service(upload({}, address=address)) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).files_upload(content="x", filename="a.txt")
    assert error.value.data["sent"] is False
    assert host not in error.value.message and "/u" not in error.value.message
    assert len(web.asked) == 1


@pytest.mark.parametrize(
    "given",
    [
        {},
        {"file": "a.txt", "content": "x"},
        {"content": "x"},
        {"file": "a.txt", "thread_ts": "1.2"},
        {"file": "a.txt", "initial_comment": "Here."},
    ],
)
def test_an_upload_that_makes_no_sense(given: dict[str, Any]) -> None:
    with pytest.raises(DriverError) as error:
        ScriptedSlack().files_upload(**given)
    assert error.value.kind == "invalid_request"


def test_a_file_that_is_not_there_or_empty(tmp_path: Path) -> None:
    (tmp_path / "empty.txt").touch()
    with service(says({"ok": True})) as web:
        for name in ("none.txt", "empty.txt"):
            with pytest.raises(DriverError, match=name) as error:
                make(tmp_path, web.url).files_upload(name)
            assert (error.value.kind, error.value.data) == ("invalid_request", {"sent": False})
    assert web.asked == []


# ---- the fake -----------------------------------------------------------------------------


def test_the_fake_answers_every_capability_but_the_raw_ones() -> None:
    slack: Any = ScriptedSlack()
    assert slack.chat_post_message("C123ABC456", "Hello")["ts"]
    assert slack.chat_update("C123ABC456", "1.2", text="Hello")["ok"]
    assert slack.files_upload(content="x", filename="a.txt")["files"][0]["id"]
    assert slack.conversations_history("C123ABC456")["messages"]
    assert slack.conversations_replies("C123ABC456", "1.2")["messages"]
    assert slack.conversations_list()["channels"]
    assert slack.users_lookup_by_email("mia@example.com")["user"]["id"]
    assert len(slack.calls) == 7


# ---- which failures say that nothing was sent --------------------------------------------


@pytest.mark.parametrize("way", WAYS)
def test_a_change_that_fails(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, way: str) -> None:
    with broken(way, monkeypatch) as settings:
        driver = make(tmp_path, settings.pop("base_url"), **settings)
        assert outcome(lambda: driver.chat_post_message("C1", "Hello")) == WAYS[way]


@pytest.mark.parametrize("way", WAYS)
def test_an_upload_that_fails_at_its_first_step(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, way: str
) -> None:
    """Slack shows a file only after the last step, whatever became of the first."""
    with broken(way, monkeypatch) as settings:
        driver = make(tmp_path, settings.pop("base_url"), **settings)
        found = outcome(lambda: driver.files_upload(content="x", filename="a.txt"))
    assert found == (WAYS[way][0], True)


@pytest.mark.parametrize("code", ["internal_error", "fatal_error", "service_unavailable"])
def test_an_error_inside_slack_says_nothing(tmp_path: Path, code: str) -> None:
    with service(says({"ok": False, "error": code})) as web:
        driver = make(tmp_path, web.url)
        assert outcome(lambda: driver.chat_post_message("C1", "Hello")) == ("unavailable", False)


@pytest.mark.parametrize(
    "call",
    [
        lambda api: api.api_post("no-path"),
        lambda api: api.api("TRACE", "/x"),
        lambda api: api.api_post("/pins.add", body=["a"]),
        lambda api: api.files_upload("none.txt"),
    ],
)
def test_a_call_that_is_refused(tmp_path: Path, call: Any) -> None:
    with service(says({})) as web:
        assert outcome(lambda: call(make(tmp_path, web.url))) == ("invalid_request", True)
    assert web.asked == []


def test_api_download_saves_no_error_of_slack(tmp_path: Path) -> None:
    (tmp_path / "out").write_bytes(b"old")
    with (
        service(says({"ok": False, "error": "not_authed"})) as web,
        pytest.raises(DriverError, match="not_authed") as error,
    ):
        make(tmp_path, web.url).api_download("/pins.list", "out")
    assert error.value.kind == "auth" and (tmp_path / "out").read_bytes() == b"old"


def test_api_download_saves_an_answer_of_slack(tmp_path: Path) -> None:
    with service(says({"ok": True, "items": []})) as web:
        got = make(tmp_path, web.url).api_download("/pins.list", "out")
    assert got["size"] == (tmp_path / "out").stat().st_size > 0


def test_api_download_reads_only(tmp_path: Path) -> None:
    with service(says({"ok": True})) as web, pytest.raises(DriverError, match="only reads"):
        make(tmp_path, web.url).api_download("/chat.postMessage", "out")
    assert web.asked == []


def test_the_libraries_of_http_do_not_log_the_upload_address(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.DEBUG)
    place: dict[str, str] = {}
    with service(upload(place)) as web:
        place["url"] = web.url
        make(tmp_path, web.url).files_upload(content="x", filename="a.txt")
    assert "/upload/" not in caplog.text
    assert "the upload of a file" in caplog.text
    assert "files.completeUploadExternal" in caplog.text  # the other addresses hold no secret


def test_an_error_and_a_warning_of_a_very_long_word(tmp_path: Path) -> None:
    left_out = "(an answer of 4100 characters without a space to cut it at, not shown)"
    refused = service(says({"ok": False, "error": "x" * 4100}))
    with refused as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).api_get("/pins.list")
    assert error.value.message == f"pins.list: {left_out}"
    with service(says({"ok": True, "warning": "x" * 4100})) as web:
        slack = make(tmp_path, web.url)
        slack.api_get("/pins.list")
    (record,) = [r for r in slack.log.records if r["level"] == "warning"]
    assert f"pins.list: Slack warns: {left_out}" in str(record)
