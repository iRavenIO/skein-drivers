"""What `NotionApi` adds to the generated part, against a server on this machine."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from failures import WAYS, broken, outcome
from pets import Answer, Asked, Reply, service
from projects import ask, holding
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_notion import NotionApi

TOKEN = "token-of-the-test"


def make(root: Path, url: str, token: str = TOKEN, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__NOTION__TOKEN": token} if token else {}
    given = {"base_url": url, **settings}
    return driver_for_test(NotionApi, root=root, settings=given, environ=environ)


def says(body: Any, status: int = 200, **headers: str) -> Answer:
    found = {"Content-Type": "application/json"} | headers
    return lambda asked: Reply(status, json.dumps(body), found)


def test_the_token_and_the_version_of_the_api(tmp_path: Path) -> None:
    with service(says({"id": "p1"})) as web:
        driver = make(tmp_path, web.url)
        driver.retrieve_a_page("p1")
        driver.api_get("/v1/users/me")
        make(tmp_path, web.url, api_version="2026-03-11").retrieve_a_page("p1")
    assert [a.path for a in web.asked] == ["/v1/pages/p1", "/v1/users/me", "/v1/pages/p1"]
    assert [a.headers["notion-version"] for a in web.asked] == [
        "2026-12-01",
        "2026-12-01",
        "2026-03-11",
    ]
    assert web.asked[0].headers["authorization"] == f"Bearer {TOKEN}"


def test_as_nobody(tmp_path: Path) -> None:
    with service(says({})) as web:
        make(tmp_path, web.url, token="", auth="none").retrieve_a_page("p1")
    assert "authorization" not in web.asked[0].headers


@pytest.mark.parametrize(
    ("given", "missing"), [({"api_version": ""}, "api_version"), ({"token": ""}, "a token")]
)
def test_what_is_missing_is_said_before_a_request(
    tmp_path: Path, given: dict[str, str], missing: str
) -> None:
    with service(says({})) as web, pytest.raises(ValueError, match=missing):
        make(tmp_path, web.url, **given)
    assert web.asked == []


def test_no_error_shows_the_token(tmp_path: Path) -> None:
    answer = says({"code": "unauthorized", "message": f"bad: {TOKEN}."}, 401)
    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).retrieve_a_page("p1")
    assert error.value.kind == "auth" and TOKEN not in str(error.value)


def test_no_record_of_a_run_holds_the_token(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("SKEIN_DRIVERS__SERVICE__TOKEN", TOKEN)
    with service(lambda asked: Reply(body=json.dumps(asked.headers["authorization"]))) as web:
        settings = {"base_url": web.url}
        run = ask(tmp_path, "skein_drivers_notion:NotionApi", settings, "api_get('/e')")
    assert run.status == "passed", run.explain()
    assert holding(run, TOKEN) == []


def listed(pages: int) -> Answer:
    def answer(asked: Asked) -> Reply:
        number = int(dict(asked.query).get("start_cursor") or 1)
        more = number < pages
        body = {"results": [number], "has_more": more, "next_cursor": str(number + 1)}
        return Reply(200, json.dumps(body))

    return answer


def test_pages_until_no_more(tmp_path: Path) -> None:
    with service(listed(3)) as web:
        found = make(tmp_path, web.url, page_size=500).get_block_children("b1")
    assert found["results"] == [1, 2, 3]
    assert [a.query for a in web.asked] == [
        [("page_size", "100")],
        [("page_size", "100"), ("start_cursor", "2")],
        [("page_size", "100"), ("start_cursor", "3")],
    ]


def test_max_pages_and_a_cursor_of_the_caller(tmp_path: Path) -> None:
    with service(listed(3)) as web:
        driver = make(tmp_path, web.url, max_pages=2)
        assert driver.get_block_children("b1")["results"] == [1, 2]
        assert driver.get_block_children("b1", start_cursor="3")["results"] == [3]
    assert len(web.asked) == 3


def test_an_empty_list(tmp_path: Path) -> None:
    with service(says({"results": [], "has_more": False, "next_cursor": None})) as web:
        assert make(tmp_path, web.url).get_block_children("b1")["results"] == []
    assert len(web.asked) == 1


def test_a_search_is_one_page(tmp_path: Path) -> None:
    with service(says({"results": [1], "has_more": True, "next_cursor": "2"})) as web:
        assert make(tmp_path, web.url).post_search({"query": "x"})["has_more"] is True
    assert len(web.asked) == 1


def test_nothing_there(tmp_path: Path) -> None:
    answer = says({"code": "object_not_found", "message": "Could not find page."}, 404)
    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).retrieve_a_page("p9")
    assert error.value.kind == "not_found" and "Could not find" in str(error.value)


@pytest.mark.parametrize("way", sorted(WAYS))
def test_what_a_failure_says_about_the_request(
    tmp_path: Path, way: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    with broken(way, monkeypatch) as settings:
        driver = make(tmp_path, **{"url": settings.pop("base_url"), "timeout": 1, **settings})
        call = lambda: driver.post_page({})  # noqa: E731
        assert outcome(call) == WAYS[way]


def test_templates_follow_their_pages(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        number = int(dict(asked.query).get("start_cursor") or 1)
        body = {"templates": [number], "has_more": number < 2, "next_cursor": str(number + 1)}
        return Reply(200, json.dumps(body))

    with service(answer) as web:
        assert make(tmp_path, web.url).list_data_source_templates("d")["templates"] == [1, 2]


@pytest.mark.parametrize("given", ["latest", "2026-13-01", "20261201", "2026-12-01\nX: y"])
def test_the_version_of_the_api_is_a_date(tmp_path: Path, given: str) -> None:
    with service(says({})) as web, pytest.raises(ValueError, match="api_version"):
        make(tmp_path, web.url, api_version=given)


@pytest.mark.parametrize("name", ["create_a_token", "revoke_token", "introspect_token"])
def test_the_calls_of_the_client_pair_are_left_out(name: str) -> None:
    assert not hasattr(NotionApi, name)
    path = {"create_a_token": "token", "revoke_token": "revoke", "introspect_token": "introspect"}
    assert f"/v1/oauth/{path[name]}" not in [row["path"] for row in NotionApi.operations.values()]
