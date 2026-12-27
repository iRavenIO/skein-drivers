"""What `DiscordApi` adds to the generated part, against a server on this machine."""

from __future__ import annotations

import contextlib
import hashlib
import json
import re
from pathlib import Path
from typing import Any

import pytest
from pets import Asked, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_discord import Discord, DiscordApi
from skein_drivers_discord.driver import LIMITS

TOKEN = "token-of-the-test"
HOOK = "hook-secret-of-the-test"


def make(root: Path, url: str, token: str = TOKEN, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__DISCORD__TOKEN": token} if token else {}
    return driver_for_test(
        DiscordApi, root=root, settings={"base_url": url, **settings}, environ=environ
    )


def ok(asked: Asked) -> Reply:
    return Reply(200, "{}")


def messages(total: int) -> Any:
    """Newest first; ids run down from `total`."""

    def answer(asked: Asked) -> Reply:
        query = dict(asked.query)
        last = int(query.get("before", total + 1))
        size = int(query.get("limit", 50))
        found = [{"id": str(n)} for n in range(last - 1, max(last - 1 - size, 0), -1)]
        return Reply(200, json.dumps(found))

    return answer


def test_the_bot_token(tmp_path: Path) -> None:
    with service(ok) as web:
        make(tmp_path, web.url).create_message("1", {"content": "hi"})
    (asked,) = web.asked
    assert (asked.method, asked.path) == ("POST", "/channels/1/messages")
    assert asked.headers["authorization"] == f"Bot {TOKEN}"


def test_nobody_is_called_unless_the_step_says_it(tmp_path: Path) -> None:
    with service(ok) as web:
        driver = make(tmp_path, web.url)
        driver.create_message("1", {"content": "@everyone"})
        driver.update_message("1", "2", {"content": "@everyone"})
        driver.api_post("/channels/1/messages", body={"content": "@everyone"})
        driver.create_message("1", {"content": "x", "allowed_mentions": {"parse": ["users"]}})
    sent = [json.loads(asked.body)["allowed_mentions"] for asked in web.asked]
    assert sent == [{"parse": []}] * 3 + [{"parse": ["users"]}]


def test_a_nonce_for_once(tmp_path: Path) -> None:
    with service(ok) as web:
        driver = make(tmp_path, web.url)
        driver.once_key = "run-1:line-3"
        driver.create_message("1", {"content": "a"})
        driver.create_message("1", {"content": "b"})
    first, second = (json.loads(asked.body) for asked in web.asked)
    assert first["nonce"] == hashlib.sha256(b"run-1:line-3").hexdigest()[:25]
    assert second["nonce"] != first["nonce"]
    assert first["enforce_nonce"] is second["enforce_nonce"] is True


def test_no_nonce_without_a_once_key(tmp_path: Path) -> None:
    with service(ok) as web:
        make(tmp_path, web.url).create_message("1", {"content": "a"})
    assert "nonce" not in json.loads(web.asked[0].body)


def test_a_rate_limit_says_how_long_in_the_body(tmp_path: Path) -> None:
    said = json.dumps({"message": "You are being rate limited.", "retry_after": 0.75})
    web_of = service(lambda asked: Reply(429, said, {"Retry-After": "1"}))
    with web_of as web, pytest.raises(DriverError) as found:
        make(tmp_path, web.url).list_guild_channels("1")
    assert (found.value.kind, found.value.retry_after_s) == ("rate_limit", 0.75)


def test_pages_go_back_with_before(tmp_path: Path) -> None:
    with service(messages(250)) as web:
        found = make(tmp_path, web.url).list_messages("1")
    assert [one["id"] for one in found] == [str(n) for n in range(250, 0, -1)]
    assert dict(web.asked[1].query) == {"limit": "100", "before": "151"}


def test_a_limit_is_the_number_of_messages(tmp_path: Path) -> None:
    with service(messages(500)) as web:
        found = make(tmp_path, web.url).list_messages("1", limit=130)
    assert len(found) == 130
    assert [dict(asked.query)["limit"] for asked in web.asked] == ["100", "30"]


def test_a_webhook_needs_no_bot_and_its_token_stays_out(tmp_path: Path) -> None:
    with service(ok) as web:
        make(tmp_path, web.url, token="").execute_webhook("7", HOOK, body={"content": "@here"})
    (asked,) = web.asked
    assert "authorization" not in asked.headers
    assert json.loads(asked.body)["allowed_mentions"] == {"parse": []}

    said = json.dumps({"message": f"Unknown Webhook {HOOK}"})
    web_of = service(lambda asked: Reply(404, said))
    with web_of as web, pytest.raises(DriverError) as found:
        make(tmp_path, web.url).execute_webhook("7", HOOK, body={"content": "x"})
    assert "authorization" not in web.asked[0].headers
    assert HOOK not in str(found.value)


def test_without_a_token_the_rest_stops_before_a_request(tmp_path: Path) -> None:
    with service(ok) as web, pytest.raises(DriverError, match="SKEIN_DRIVERS__DISCORD__TOKEN") as e:
        make(tmp_path, web.url, token="").list_guild_channels("1")
    assert e.value.data["sent"] is False
    assert web.asked == []


@pytest.mark.parametrize("path", ["/channels/1/messages/pins/2", "/channels/1/thread-members/3"])
def test_a_raw_put_that_posts_a_notice_is_refused(tmp_path: Path, path: str) -> None:
    with service(ok) as web, pytest.raises(DriverError, match="not safe to repeat"):
        make(tmp_path, web.url).api_put(path)


def test_a_secret_of_an_answer_is_told_to_the_core(tmp_path: Path) -> None:
    said = json.dumps({"id": "7", "token": "token-of-a-hook"})
    with service(lambda asked: Reply(200, said)) as web:
        driver = make(tmp_path, web.url)
        driver.get_webhook("7")
    assert "token-of-a-hook" in driver._made


def test_the_call_record_and_messages_hide_the_token_of_a_webhook(tmp_path: Path) -> None:
    said = json.dumps({"message": "Unknown Webhook"})
    with service(lambda asked: Reply(404, said)) as web:
        driver = make(tmp_path, web.url)
        with pytest.raises(DriverError) as found:
            driver.execute_webhook("7", HOOK, body={"content": "x"})
    assert "/webhooks/7/***" in str(found.value)


def test_a_redirect_to_another_host_gets_no_token(tmp_path: Path) -> None:
    with service(ok) as other:
        there = other.url.replace("127.0.0.1", "localhost") + "/x"
        web_of = service(lambda asked: Reply(302, "", {"Location": there}))
        with web_of as web, contextlib.suppress(DriverError):
            make(tmp_path, web.url).list_guild_channels("1")
    assert all("authorization" not in asked.headers for asked in other.asked)


def test_a_list_asks_for_the_most_and_says_when_it_may_be_cut(tmp_path: Path) -> None:
    said = json.dumps([{"user": {"id": str(n)}} for n in range(1000)])
    with service(lambda asked: Reply(200, said)) as web:
        driver = make(tmp_path, web.url)
        assert len(driver.list_guild_members("1")) == 1000
    assert dict(web.asked[0].query) == {"limit": "1000"}
    (record,) = [r for r in driver.log.records if r["level"] == "warning"]
    assert "more" in record["message"]


def test_an_answer_that_has_more_says_so(tmp_path: Path) -> None:
    said = json.dumps({"threads": [], "members": [], "has_more": True})
    with service(lambda asked: Reply(200, said)) as web:
        driver = make(tmp_path, web.url)
        driver.list_public_archived_threads("1", limit=2)
    assert [r for r in driver.log.records if r["level"] == "warning"]


def test_every_list_with_a_limit_is_known() -> None:
    found = {
        name
        for name, row in Discord.operations.items()
        if row["method"] == "GET" and "query limit" in row.get("params", {}).values()
    }
    assert found == set(LIMITS) | {"list_messages"}


def test_the_raw_call_of_every_marked_operation_is_refused(tmp_path: Path) -> None:
    marked = [row for row in Discord.operations.values() if row.get("unsafe")]
    with service(lambda asked: Reply(200, "{}")) as web:
        driver = make(tmp_path, web.url)
        for row in marked:
            raw = getattr(driver, f"api_{row['method'].lower()}")
            with pytest.raises(DriverError, match="not safe to repeat"):
                raw(re.sub(r"\{[^}]*\}", "7", row["path"]))
    assert marked and web.asked == []


def test_a_redirect_to_a_login_page_is_auth(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        if asked.path == "/login":
            return Reply(200, "<html></html>", {"Content-Type": "text/html"})
        return Reply(302, "", {"Location": "/login"})

    with service(answer) as web, pytest.raises(DriverError) as found:
        make(tmp_path, web.url).api_get("/x")
    assert found.value.kind == "auth"


def history(total: int) -> Any:
    """Messages 1 to `total`, newest first, with `before`, `after` or `around`."""

    def answer(asked: Asked) -> Reply:
        query = dict(asked.query)
        size = int(query.get("limit", 50))
        ids = range(1, total + 1)
        if "after" in query:
            found = [n for n in ids if n > int(query["after"])][:size]
        else:
            last = int(query.get("before", total + 1))
            found = [n for n in ids if n < last][-size:]
        return Reply(200, json.dumps([{"id": str(n)} for n in reversed(found)]))

    return answer


@pytest.mark.parametrize(
    ("given", "first", "last"),
    [
        ({"before": "301", "limit": 150}, 300, 151),
        ({"after": "10", "limit": 150}, 160, 11),
        ({"after": "300"}, 500, 301),
        ({"before": "251"}, 250, 1),
    ],
)
def test_pages_go_on_in_the_direction_asked(
    tmp_path: Path, given: dict[str, Any], first: int, last: int
) -> None:
    with service(history(500)) as web:
        found = make(tmp_path, web.url).list_messages("1", **given)
    assert [int(one["id"]) for one in found] == list(range(first, last - 1, -1))


def test_around_is_one_request_that_says_when_it_is_cut(tmp_path: Path) -> None:
    with service(history(500)) as web:
        driver = make(tmp_path, web.url)
        assert len(driver.list_messages("1", around="200", limit=150)) == 100
    assert dict(web.asked[0].query) == {"around": "200", "limit": "100"}
    assert [r for r in driver.log.records if r["level"] == "warning"]


def test_max_pages_says_that_there_are_more_messages(tmp_path: Path) -> None:
    with service(history(500)) as web:
        driver = make(tmp_path, web.url, max_pages=2)
        assert len(driver.list_messages("1", after="0")) == 200
    assert [r for r in driver.log.records if r["level"] == "warning"]


SECRET = "secret-of-a-webhook"


@pytest.mark.parametrize("path", [f"/webhooks/7/{SECRET}?wait=true", f"/webhooks/7/{SECRET}\n"])
def test_a_wrong_raw_path_does_not_name_the_token(tmp_path: Path, path: str) -> None:
    with service(ok) as web:
        driver = make(tmp_path, web.url)
        for call in (driver.api_post, driver.api_put):
            with pytest.raises(DriverError) as checked:
                driver.precheck(call.__name__, {"path": path, "params": None, "body": None})
            with pytest.raises(DriverError) as found:
                call(path)
            assert checked.value.data == {"sent": False}
            assert SECRET not in str(checked.value) + str(found.value)
    assert SECRET in driver._made


def test_a_token_that_ends_in_a_line_break_stays_out(tmp_path: Path) -> None:
    with service(ok) as web:
        driver = make(tmp_path, web.url, token=SECRET + "\n")
        with pytest.raises(DriverError) as found:
            driver.list_guild_channels("1")
    assert SECRET not in str(found.value)


BODIES = [
    ("/channels/1/messages", {"components": []}, ()),
    ("/channels/1/messages", {"embeds": [{}], "allowed_mentions": None}, ()),
    ("/channels/1/threads", {"name": "t", "message": {"content": "@everyone"}}, ("message",)),
    ("/webhooks/7/hook-token", {"content": "@everyone"}, ()),
    ("/interactions/7/hook-token/callback", {"type": 4, "data": {"content": "@here"}}, ("data",)),
]


@pytest.mark.parametrize(("path", "body", "inside"), BODIES)
def test_a_raw_message_mentions_nobody(
    tmp_path: Path, path: str, body: dict[str, Any], inside: tuple[str, ...]
) -> None:
    with service(ok) as web:
        make(tmp_path, web.url).api_post(path, body=body)
    sent = json.loads(web.asked[0].body)
    for name in inside:
        sent = sent[name]
    assert sent["allowed_mentions"] == {"parse": []}


def test_the_answer_to_an_interaction_mentions_nobody(tmp_path: Path) -> None:
    with service(ok) as web:
        driver = make(tmp_path, web.url)
        driver.create_interaction_response("7", "hook-token", {"type": 4, "data": {"content": "x"}})
    assert json.loads(web.asked[0].body)["data"]["allowed_mentions"] == {"parse": []}


def test_the_webhook_of_slack_is_left_out(tmp_path: Path) -> None:
    assert "execute_slack_compatible_webhook" not in Discord.operations
    with service(ok) as web, pytest.raises(DriverError, match="mention"):
        make(tmp_path, web.url).api_post("/webhooks/7/hook-token/slack", body={"text": "@here"})
    assert web.asked == []


@pytest.mark.parametrize(
    "path",
    [
        f"webhooks/7/{SECRET}",
        f"/webhooks%2F7%2F{SECRET}?x",
        f"/WebHooks//7//{SECRET}?x",
        f"/webhooks/7%2f{SECRET}#x",
    ],
)
def test_another_spelling_of_a_path_does_not_show_the_token(tmp_path: Path, path: str) -> None:
    with service(lambda asked: Reply(404, json.dumps({"message": f"no {SECRET}"}))) as web:
        driver = make(tmp_path, web.url)
        with pytest.raises(DriverError) as found:
            driver.api_post(path, body={})
    assert SECRET not in str(found.value)
    assert SECRET in driver._made


@pytest.mark.parametrize(
    "path", ["/channels/1//messages", "/channels/1/message%73", "/channels%2F1%2Fmessages"]
)
def test_another_spelling_of_a_path_mentions_nobody_too(tmp_path: Path, path: str) -> None:
    with service(ok) as web:
        make(tmp_path, web.url).api_post(path, body={"content": "@everyone"})
    assert json.loads(web.asked[0].body)["allowed_mentions"] == {"parse": []}


@pytest.mark.parametrize(
    ("name", "path"),
    [
        ("api_get", "users/@me"),
        ("api_get", "/channels/../users"),
        ("api_delete", "/channels/1#x"),
        ("api_post", "/webhooks/7/hook-token/slack"),
        ("api_download", "/users/@me?x=1"),
    ],
)
def test_precheck_refuses_the_paths_that_the_call_refuses(
    tmp_path: Path, name: str, path: str
) -> None:
    with service(ok) as web:
        given = {"path": path, "params": None, "query": None, "body": None}
        with pytest.raises(DriverError) as error:
            make(tmp_path, web.url).precheck(name, given)
    assert error.value.data == {"sent": False} and web.asked == []


def test_a_token_with_a_line_break_in_it_is_not_quoted(tmp_path: Path) -> None:
    driver = make(tmp_path, "http://127.0.0.1:9")
    with pytest.raises(DriverError, match="no address may have") as error:
        driver.api_get("/webhooks/7/hidden-of-the\nhook")
    assert "hidden" not in error.value.message
