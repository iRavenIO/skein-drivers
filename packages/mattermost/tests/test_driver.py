"""`MattermostApi` against a server on this machine."""

from __future__ import annotations

import functools
import json
from pathlib import Path
from typing import Any

import httpx2 as httpx
import pytest
from pets import Asked, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test

from skein_drivers_mattermost import Mattermost, MattermostApi, ScriptedMattermost
from skein_drivers_openapi import flags

TOKEN = "token-of-the-test"

SAMPLES = {"upload_file": {"file": None, "content": "all good", "filename": "report.txt"}}
# contract_suite returns a test class; pytest collects it by its name.
TestMattermost = contract_suite(
    Mattermost, functools.cache(lambda: ScriptedMattermost(empty=True)), samples=SAMPLES
)


def make(root: Path, url: str, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__MATTERMOST__TOKEN": TOKEN}
    return driver_for_test(
        MattermostApi, root=root, settings={"base_url": url, **settings}, environ=environ
    )


def ok(asked: Asked) -> Reply:
    return Reply(200, "{}")


def posts(total: int) -> Any:
    """Newest first, by `page` from 0 and `per_page`."""

    def answer(asked: Asked) -> Reply:
        query = dict(asked.query)
        page, size = int(query.get("page", 0)), int(query.get("per_page", 60))
        ids = [str(total - n) for n in range(total)][page * size : (page + 1) * size]
        found = {"order": ids, "posts": {one: {"id": one} for one in ids}, "prev_post_id": ""}
        return Reply(200, json.dumps(found))

    return answer


def test_every_flag() -> None:
    assert flags(Mattermost) == {
        "create_post": "",
        "get_posts_for_channel": "read_only",
        "get_post_thread": "read_only",
        "get_channel_by_name": "read_only",
        "get_user_by_email": "read_only",
        "upload_file": "",
        "api_get": "read_only",
        "api_head": "read_only",
        "api_download": "idempotent",
        "api_put": "idempotent",
        "api_delete": "idempotent",
        "api_post": "",
        "api_patch": "",
    }


def test_a_server_must_be_named(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="base_url"):
        driver_for_test(MattermostApi, root=tmp_path, settings={}, environ={})


def test_a_post(tmp_path: Path) -> None:
    with service(ok) as web:
        make(tmp_path, web.url).create_post("c1", "hi", root_id="p1")
    (asked,) = web.asked
    assert (asked.method, asked.path) == ("POST", "/api/v4/posts")
    assert json.loads(asked.body) == {"channel_id": "c1", "message": "hi", "root_id": "p1"}
    assert asked.headers["authorization"] == f"Bearer {TOKEN}"


def test_pages_start_at_0_and_keep_the_list_and_the_object(tmp_path: Path) -> None:
    with service(posts(5)) as web:
        found = make(tmp_path, web.url, page_size=2).get_posts_for_channel("c1")
    assert found["order"] == ["5", "4", "3", "2", "1"]
    assert sorted(found["posts"]) == ["1", "2", "3", "4", "5"]
    assert [dict(asked.query)["page"] for asked in web.asked] == ["0", "1", "2"]


def test_max_pages_says_that_there_is_more(tmp_path: Path) -> None:
    with service(posts(9)) as web:
        driver = make(tmp_path, web.url, page_size=2, max_pages=2)
        assert len(driver.get_posts_for_channel("c1")["order"]) == 4
    (record,) = [r for r in driver.log.records if r["level"] == "warning"]
    assert "max_pages" in record["message"]


@pytest.mark.parametrize("given", [{"page": 1}, {"since": 1700000000000}])
def test_a_page_or_a_time_is_one_request(tmp_path: Path, given: dict[str, int]) -> None:
    with service(posts(9)) as web:
        make(tmp_path, web.url, page_size=2).get_posts_for_channel("c1", **given)
    assert len(web.asked) == 1


def test_names_in_the_path(tmp_path: Path) -> None:
    with service(ok) as web:
        driver = make(tmp_path, web.url)
        driver.get_channel_by_name("t1", "town-square")
        driver.get_user_by_email("mia@example.com")
        driver.get_post_thread("p1")
    assert [asked.path for asked in web.asked] == [
        "/api/v4/teams/t1/channels/name/town-square",
        "/api/v4/users/email/mia%40example.com",
        "/api/v4/posts/p1/thread",
    ]


def test_a_file_from_a_path(tmp_path: Path) -> None:
    (tmp_path / "report.txt").write_bytes(b"all good")
    with service(ok) as web:
        make(tmp_path, web.url).upload_file("c1", file=str(tmp_path / "report.txt"))
    (asked,) = web.asked
    assert (asked.method, asked.path) == ("POST", "/api/v4/files")
    assert asked.query == [("channel_id", "c1"), ("filename", "report.txt")]
    assert asked.body == b"all good"
    assert asked.headers["content-type"] == "application/octet-stream"


def test_a_text_as_a_file(tmp_path: Path) -> None:
    with service(ok) as web:
        make(tmp_path, web.url).upload_file("c1", content="a,b\n", filename="t.csv")
    assert web.asked[0].body == b"a,b\n"


@pytest.mark.parametrize(
    "given",
    [{}, {"file": "a", "content": "b"}, {"content": "b"}, {"file": "no-such-file"}],
)
def test_a_wrong_upload_stops_before_a_request(tmp_path: Path, given: dict[str, str]) -> None:
    with service(ok) as web, pytest.raises(DriverError) as found:
        make(tmp_path, web.url).upload_file("c1", **given)
    assert found.value.data["sent"] is False
    assert web.asked == []


def test_a_secret_of_an_answer_is_told_to_the_core(tmp_path: Path) -> None:
    said = json.dumps({"id": "1", "token": "token-of-a-user"})
    with service(lambda asked: Reply(200, said)) as web:
        driver = make(tmp_path, web.url)
        driver.api_post("/api/v4/users/u/tokens", body={})
    assert "token-of-a-user" in driver._made


def test_an_answer_that_is_no_list_of_posts_is_an_error(tmp_path: Path) -> None:
    html = {"Content-Type": "text/html"}
    web_of = service(lambda asked: Reply(200, "<html></html>", html))
    with web_of as web, pytest.raises(DriverError):
        make(tmp_path, web.url).get_posts_for_channel("c1")


@pytest.mark.parametrize(
    ("call", "said"),
    [
        (("get_post_thread", {"post_id": "p"}), {"order": [], "has_next": True}),
        (("get_posts_for_channel", {"channel_id": "c", "since": 1}), {"order": ["x"] * 1000}),
    ],
)
def test_posts_that_may_be_cut_are_said_so(tmp_path: Path, call: Any, said: Any) -> None:
    with service(lambda asked: Reply(200, json.dumps(said))) as web:
        driver = make(tmp_path, web.url)
        getattr(driver, call[0])(**call[1])
    assert [r for r in driver.log.records if r["level"] == "warning"]


def test_an_upload_is_read_from_the_file_as_it_goes(tmp_path: Path, monkeypatch: Any) -> None:
    (tmp_path / "big.bin").write_bytes(b"x" * 100_000)
    monkeypatch.setattr(Path, "read_bytes", lambda self: pytest.fail("read at once"))
    with service(ok) as web:
        make(tmp_path, web.url).upload_file("c1", file=str(tmp_path / "big.bin"))
    assert web.asked[0].body == b"x" * 100_000


def test_a_redirect_to_a_login_page_is_auth(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        if asked.path == "/login":
            return Reply(200, "<html></html>", {"Content-Type": "text/html"})
        return Reply(302, "", {"Location": "/login"})

    with service(answer) as web, pytest.raises(DriverError) as found:
        make(tmp_path, web.url).api_get("/x")
    assert found.value.kind == "auth"


HOOK = "id-of-an-incoming-hook"


def test_an_incoming_hook_gets_no_token_and_is_not_named(tmp_path: Path) -> None:
    with service(lambda asked: Reply(400, json.dumps({"message": f"bad {HOOK}"}))) as web:
        driver = make(tmp_path, web.url)
        with pytest.raises(DriverError) as found:
            driver.api_post(f"/hooks/{HOOK}", body={"text": "hi"})
    assert "authorization" not in web.asked[0].headers
    assert HOOK not in str(found.value) and "/hooks/***" in str(found.value)
    assert HOOK in driver._made


def test_the_id_of_an_incoming_hook_is_a_secret(tmp_path: Path) -> None:
    said = json.dumps([{"id": HOOK, "channel_id": "channel-1"}])
    with service(lambda asked: Reply(200, said)) as web:
        driver = make(tmp_path, web.url)
        driver.api_get("/api/v4/hooks/incoming")
    assert set(driver._made) == {HOOK}


def test_calls_of_everybody_are_broken(tmp_path: Path) -> None:
    text = "@all @channel, @Here. @allan mia@all.example.com"
    broken = "@\u200ball @\u200bchannel, @\u200bHere. @allan mia@all.example.com"
    with service(ok) as web:
        driver = make(tmp_path, web.url)
        driver.create_post("c1", text)
        driver.api_post("/api/v4/posts", body={"channel_id": "c1", "message": text})
        driver.api_post(f"/hooks/{HOOK}", body={"attachments": [{"text": text}]})
    first, second, third = (json.loads(asked.body) for asked in web.asked)
    assert first["message"] == second["message"] == broken
    assert third["attachments"][0]["text"] == broken


def test_mentions_can_be_allowed(tmp_path: Path) -> None:
    with service(ok) as web:
        make(tmp_path, web.url, mentions=True).create_post("c1", "@all")
    assert json.loads(web.asked[0].body)["message"] == "@all"


@pytest.mark.parametrize(
    "path",
    [
        f"hooks/{HOOK}",
        f"/hooks%2F{HOOK}?x",
        f"//Hooks//{HOOK}?x",
        f"/hooks/commands/{HOOK}?x",
        f"/api/v4/hooks%2Fincoming%2F{HOOK}?x",
    ],
)
def test_another_spelling_of_a_hook_does_not_show_its_id(tmp_path: Path, path: str) -> None:
    with service(lambda asked: Reply(404, json.dumps({"message": f"no {HOOK}"}))) as web:
        driver = make(tmp_path, web.url)
        with pytest.raises(DriverError) as found:
            driver.api_post(path, body={})
    assert HOOK not in str(found.value)
    assert HOOK in driver._made and "commands" not in driver._made


def test_the_hook_of_a_command_gets_no_token(tmp_path: Path) -> None:
    with service(ok) as web:
        driver = make(tmp_path, web.url)
        driver.api_post(f"/hooks/commands/{HOOK}", body={})
    assert "authorization" not in web.asked[0].headers
    assert set(driver._made) == {HOOK}


def paged(ids: list[str], arriving: int = 0) -> Any:
    """Posts by page and per_page; `arriving` new ones come after the first page."""

    def answer(asked: Asked) -> Reply:
        query = dict(asked.query)
        number, size = int(query["page"]), int(query["per_page"])
        if number == 1:
            ids[:0] = [f"new-{n}" for n in range(arriving)]
        return Reply(200, json.dumps({"order": ids[number * size : (number + 1) * size]}))

    return answer


def test_a_full_page_of_known_posts_does_not_end_the_reading(tmp_path: Path) -> None:
    old = [f"old-{n}" for n in range(30)]
    with service(paged(list(old), arriving=10)) as web:
        found = make(tmp_path, web.url, page_size=10).get_posts_for_channel("c1")
    assert found["order"] == old


def test_pages_that_never_end_are_cut_with_a_warning(tmp_path: Path) -> None:
    said = json.dumps({"order": ["a", "b"], "posts": {}})
    with service(lambda asked: Reply(200, said)) as web:
        driver = make(tmp_path, web.url, page_size=2, max_pages=3)
        assert driver.get_posts_for_channel("c1")["order"] == ["a", "b"]
    assert len(web.asked) == 3
    assert [r for r in driver.log.records if r["level"] == "warning"]


def test_a_relative_file_is_below_the_project(tmp_path: Path, monkeypatch: Any) -> None:
    project, elsewhere = tmp_path / "project", tmp_path / "elsewhere"
    project.mkdir()
    elsewhere.mkdir()
    (project / "report.txt").write_bytes(b"all good")
    monkeypatch.chdir(elsewhere)
    with service(ok) as web:
        make(project, web.url).upload_file("c1", file="report.txt")
    assert web.asked[0].body == b"all good"


@pytest.mark.parametrize("base", ["", "/api/chat", "/hooks/chat", "/api"])
def test_no_base_url_sends_the_token_to_a_webhook(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, base: str
) -> None:
    seen: list[httpx.Request] = []

    def answer(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json={})

    monkeypatch.setattr(
        MattermostApi, "_client", lambda self: httpx.Client(transport=httpx.MockTransport(answer))
    )
    api = driver_for_test(
        MattermostApi,
        root=tmp_path,
        settings={"base_url": f"https://chat.example{base}"},
        environ={"SKEIN_DRIVERS__MATTERMOST__TOKEN": "token-of-the-test"},
    )
    api.api_post("/hooks/abcdefgh12345678", body={"text": "x"})
    api.api_get("/api/v4/hooks/incoming/abcdefgh12345678")
    hook, listed = seen
    assert "authorization" not in hook.headers
    assert listed.headers["authorization"] == "Bearer token-of-the-test"
