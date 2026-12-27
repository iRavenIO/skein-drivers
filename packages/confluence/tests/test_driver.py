"""What `ConfluenceApi` adds to the generated part, against a server on this machine."""

from __future__ import annotations

import base64
import json
from pathlib import Path
from typing import Any

import pytest
from failures import WAYS, broken, outcome
from pets import Answer, Asked, Reply, service
from projects import ask, holding
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_confluence import ConfluenceApi, ScriptedConfluence

TOKEN = "token-of-the-test"
EMAIL = "mia@example.com"
PAIR = base64.b64encode(f"{EMAIL}:{TOKEN}".encode()).decode()


def make(root: Path, url: str, token: str = TOKEN, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__CONFLUENCE__TOKEN": token} if token else {}
    given = {"base_url": url, "email": EMAIL, **settings}
    return driver_for_test(ConfluenceApi, root=root, settings=given, environ=environ)


def says(body: Any, status: int = 200, **headers: str) -> Answer:
    found = {"Content-Type": "application/json"} | headers
    return lambda asked: Reply(status, json.dumps(body), found)


def test_a_generated_call_and_a_raw_call_reach_their_paths(tmp_path: Path) -> None:
    with service(says({"id": "1"})) as web:
        driver = make(tmp_path, web.url)
        driver.get_page_by_id(1, body_format="storage")
        driver.api_get("/wiki/rest/api/search", {"cql": "type=page"})
    assert [a.path for a in web.asked] == ["/wiki/api/v2/pages/1", "/wiki/rest/api/search"]
    assert web.asked[0].headers["authorization"] == f"Basic {PAIR}"
    assert web.asked[1].query == [("cql", "type=page")]


def test_a_bearer_token_and_nobody(tmp_path: Path) -> None:
    with service(says({})) as web:
        make(tmp_path, web.url, auth="bearer", email="").get_page_by_id(1)
        make(tmp_path, web.url, token="", email="", auth="none").get_page_by_id(1)
    assert web.asked[0].headers["authorization"] == f"Bearer {TOKEN}"
    assert "authorization" not in web.asked[1].headers


@pytest.mark.parametrize(
    ("given", "missing"),
    [({"email": ""}, "an email"), ({"token": ""}, "a token"), ({"base_url": ""}, "base_url")],
)
def test_what_is_missing_is_said_before_a_request(
    tmp_path: Path, given: dict[str, str], missing: str
) -> None:
    with service(says({})) as web, pytest.raises(ValueError, match=missing):
        make(tmp_path, given.pop("base_url", web.url), **given)
    assert web.asked == []


@pytest.mark.parametrize("secret", [TOKEN, PAIR, f"{EMAIL}:{TOKEN}"])
def test_no_error_shows_the_token(tmp_path: Path, secret: str) -> None:
    answer = says({"errors": [{"title": f"bad: {secret}."}]}, 401)
    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).get_page_by_id(1)
    assert error.value.kind == "auth"
    assert TOKEN not in str(error.value) and PAIR not in str(error.value)


def test_no_record_of_a_run_holds_the_token(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("SKEIN_DRIVERS__SERVICE__TOKEN", TOKEN)
    with service(lambda asked: Reply(body=json.dumps(asked.headers["authorization"]))) as web:
        settings = {"base_url": web.url, "email": EMAIL}
        run = ask(tmp_path, "skein_drivers_confluence:ConfluenceApi", settings, "api_get('/e')")
    assert run.status == "passed", run.explain()
    assert holding(run, f"{EMAIL}:{TOKEN}") == [] and holding(run, TOKEN) == []


def listed(pages: int, host: str = "") -> Answer:
    """Pages as Confluence gives them: the next one is in `_links.next`, from the site."""

    def answer(asked: Asked) -> Reply:
        number = int(dict(asked.query).get("cursor") or 1)
        body: dict[str, Any] = {"results": [number], "_links": {}}
        if number < pages:
            body["_links"]["next"] = f"{host}/wiki/api/v2/pages?cursor={number + 1}"
        return Reply(200, json.dumps(body))

    return answer


@pytest.mark.parametrize("prefix", ["", "/ex/confluence/cloud-1"])
def test_the_next_page_is_followed(tmp_path: Path, prefix: str) -> None:
    with service(listed(3)) as web:
        found = make(tmp_path, web.url + prefix, page_size=500).get_pages()
    assert found["results"] == [1, 2, 3]
    assert [a.path for a in web.asked] == [f"{prefix}/wiki/api/v2/pages"] * 3
    assert web.asked[0].query == [("limit", "250")]


def test_max_pages_and_a_cursor_of_the_caller(tmp_path: Path) -> None:
    with service(listed(3)) as web:
        driver = make(tmp_path, web.url, max_pages=2)
        assert driver.get_pages()["results"] == [1, 2]
        assert driver.get_pages(cursor="3")["results"] == [3]
    assert len(web.asked) == 3


def test_an_empty_list(tmp_path: Path) -> None:
    with service(says({"results": [], "_links": {}})) as web:
        assert make(tmp_path, web.url).get_spaces()["results"] == []
    assert len(web.asked) == 1


def test_a_next_page_on_another_host_is_refused(tmp_path: Path) -> None:
    with (
        service(listed(2, "https://elsewhere.example")) as web,
        pytest.raises(DriverError) as error,
    ):
        make(tmp_path, web.url).get_pages()
    assert error.value.kind == "invalid_request" and len(web.asked) == 1


def test_a_version_that_is_taken(tmp_path: Path) -> None:
    answer = says({"errors": [{"title": "Version must be incremented"}]}, 409)
    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).update_page(1, {"version": {"number": 2}})
    assert error.value.kind == "invalid_request" and error.value.data["status"] == 409


def test_nothing_there(tmp_path: Path) -> None:
    with service(says({"errors": []}, 404)) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).get_page_by_id(9)
    assert error.value.kind == "not_found"


@pytest.mark.parametrize("way", sorted(WAYS))
def test_what_a_failure_says_about_the_request(
    tmp_path: Path, way: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    with broken(way, monkeypatch) as settings:
        driver = make(tmp_path, **{"url": settings.pop("base_url"), "timeout": 1, **settings})
        call = lambda: driver.create_page({})  # noqa: E731
        assert outcome(call) == WAYS[way]


@pytest.mark.parametrize(
    "path", ["/wiki/api/v2/pages/1/title", "/wiki/api/v2/space-roles/7"], ids=["title", "role"]
)
def test_a_raw_call_cannot_reach_a_marked_operation(tmp_path: Path, path: str) -> None:
    with service(says({})) as web:
        with pytest.raises(DriverError) as error:
            make(tmp_path, web.url).api_put(path, body={})
        assert web.asked == []
    assert error.value.data == {"sent": False}
    with pytest.raises(DriverError):
        ScriptedConfluence(empty=True).precheck("api_put", {"path": path})


def test_the_cursor_at_the_top_of_an_answer(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        number = int(dict(asked.query).get("cursor") or 1)
        body: dict[str, Any] = {"results": [number]}
        if number < 3:
            body["cursor"] = str(number + 1)
        return Reply(200, json.dumps(body))

    with service(answer) as web:
        found = make(tmp_path, web.url).list_space_permission_combinations()
    assert found["results"] == [1, 2, 3]


@pytest.mark.parametrize(("count", "cut"), [(2, True), (1, False)])
def test_ancestors_that_may_be_cut_short_say_so(tmp_path: Path, count: int, cut: bool) -> None:
    said: list[str] = []
    with service(says({"results": [{"id": "1"}] * count})) as web:
        driver = make(tmp_path, web.url, page_size=2)
        driver._more = said.append
        driver.get_page_ancestors(1)
    assert bool(said) is cut and len(web.asked) == 1


def test_a_thumbnail_is_one_request(tmp_path: Path) -> None:
    body = '{"results": [], "_links": {"next": "/wiki/api/v2/pages"}}'
    with service(lambda asked: Reply(200, body)) as web:
        assert make(tmp_path, web.url).get_attachment_thumbnail_by_id("a1") == body
    assert len(web.asked) == 1
