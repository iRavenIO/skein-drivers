"""What `YouTrackApi` does, against a server on this machine."""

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

from skein_drivers_youtrack import YouTrackApi

TOKEN = "token-of-the-test"


def make(root: Path, url: str, token: str = TOKEN, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__YOUTRACK__TOKEN": token} if token else {}
    given = {"base_url": url, **settings}
    return driver_for_test(YouTrackApi, root=root, settings=given, environ=environ)


def says(body: Any, status: int = 200, **headers: str) -> Answer:
    found = {"Content-Type": "application/json"} | headers
    return lambda asked: Reply(status, json.dumps(body), found)


def test_a_permanent_token(tmp_path: Path) -> None:
    with service(says({"id": "2-1"})) as web:
        make(tmp_path, web.url + "/youtrack").get_issues_by_id("EX-1", fields="idReadable,summary")
    (asked,) = web.asked
    assert asked.path == "/youtrack/api/issues/EX-1"
    assert asked.query == [("fields", "idReadable,summary")]
    assert asked.headers["authorization"] == f"Bearer {TOKEN}"


def test_as_nobody(tmp_path: Path) -> None:
    with service(says([])) as web:
        make(tmp_path, web.url, token="", auth="none").get_issues("#Unresolved")
    assert "authorization" not in web.asked[0].headers


def test_what_is_missing_is_said_before_a_request(tmp_path: Path) -> None:
    with service(says({})) as web:
        with pytest.raises(ValueError, match="base_url"):
            make(tmp_path, "")
        with pytest.raises(ValueError, match="a token"):
            make(tmp_path, web.url, token="")
    assert web.asked == []


def test_no_error_shows_the_token(tmp_path: Path) -> None:
    answer = says({"error": "no", "error_description": f"bad: {TOKEN}."}, 401)
    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).get_issues()
    assert error.value.kind == "auth" and TOKEN not in str(error.value)


def test_no_record_of_a_run_holds_the_token(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("SKEIN_DRIVERS__SERVICE__TOKEN", TOKEN)
    with service(lambda asked: Reply(body=json.dumps(asked.headers["authorization"]))) as web:
        settings = {"base_url": web.url}
        run = ask(tmp_path, "skein_drivers_youtrack:YouTrackApi", settings, "api_get('/api/x')")
    assert run.status == "passed", run.explain()
    assert holding(run, TOKEN) == []


def numbers(total: int) -> Answer:
    def answer(asked: Asked) -> Reply:
        query = dict(asked.query)
        skip = int(query.get("$skip", 0))
        return Reply(200, json.dumps(list(range(total))[skip : skip + int(query.get("$top", 100))]))

    return answer


@pytest.mark.parametrize(("total", "asked"), [(5, ["0", "2", "4"]), (0, ["0"]), (4, [None] * 3)])
def test_pages_by_skip(tmp_path: Path, total: int, asked: list[str | None]) -> None:
    with service(numbers(total)) as web:
        found = make(tmp_path, web.url, page_size=2).get_issues("x")
    assert found == list(range(total))
    assert len(web.asked) == len(asked)
    assert all(dict(a.query)["$top"] == "2" for a in web.asked)
    assert [dict(a.query).get("$skip", "0") for a in web.asked][1:] == ["2", "4"][: len(asked) - 1]


def test_top_and_skip_ask_for_one_page(tmp_path: Path) -> None:
    with service(numbers(9)) as web:
        driver = make(tmp_path, web.url, page_size=2)
        assert driver.get_issues(top=3) == [0, 1, 2]
        assert driver.get_issues(skip=7) == [7, 8]
    assert [a.query for a in web.asked] == [[("$top", "3")], [("$skip", "7")]]


def test_max_pages(tmp_path: Path) -> None:
    with service(numbers(9)) as web:
        assert make(tmp_path, web.url, page_size=2, max_pages=2).get_articles() == [0, 1, 2, 3]


def test_an_issue_is_opened_with_a_post(tmp_path: Path) -> None:
    with service(says({"id": "2-2"})) as web:
        make(tmp_path, web.url).post_issues({"summary": "s"}, fields="id")
    (asked,) = web.asked
    assert (asked.method, asked.path) == ("POST", "/api/issues")
    assert json.loads(asked.body) == {"summary": "s"}


def test_nothing_there(tmp_path: Path) -> None:
    answer = says({"error": "Not Found", "error_description": "No such issue."}, 404)
    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).get_issues_by_id("EX-9")
    assert error.value.kind == "not_found"


@pytest.mark.parametrize("way", sorted(WAYS))
def test_what_a_failure_says_about_the_request(
    tmp_path: Path, way: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    with broken(way, monkeypatch) as settings:
        driver = make(tmp_path, **{"url": settings.pop("base_url"), "timeout": 1, **settings})
        call = lambda: driver.post_issues({})  # noqa: E731
        assert outcome(call) == WAYS[way]
