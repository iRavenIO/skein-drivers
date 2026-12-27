"""`SonarQubeApi` against a server on this machine."""

from __future__ import annotations

import json
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl

import pytest
from pets import Asked, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_openapi import flags
from skein_drivers_openapi.testing import openapi_contract
from skein_drivers_sonarqube import ScriptedSonarQube, SonarQube, SonarQubeApi

TOKEN = "token-of-the-test"

# openapi_contract returns a test class; pytest collects it by its name.
TestSonarQube = openapi_contract(ScriptedSonarQube)


def make(root: Path, url: str, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__SONARQUBE__TOKEN": TOKEN}
    return driver_for_test(
        SonarQubeApi, root=root, settings={"base_url": url, **settings}, environ=environ
    )


def answers(*bodies: Any) -> Any:
    left = list(bodies)
    return lambda asked: Reply(200, json.dumps(left.pop(0)), {"Content-Type": "application/json"})


def issues(total: int, *keys: str) -> dict[str, Any]:
    return {"paging": {"total": total}, "issues": [{"key": k} for k in keys], "components": []}


def test_every_flag() -> None:
    assert flags(SonarQube) == {
        "api_qualitygates_project_status": "read_only",
        "api_issues_search": "read_only",
        "api_measures_component": "read_only",
        "api_hotspots_search": "read_only",
        "api_ce_task": "read_only",
        "api_issues_add_comment": "",
        "api_issues_do_transition": "",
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
        driver_for_test(SonarQubeApi, root=tmp_path, settings={}, environ={})


def test_who_asks_and_what_for(tmp_path: Path) -> None:
    with service(answers({"projectStatus": {"status": "OK"}})) as web:
        found = make(tmp_path, web.url).api_qualitygates_project_status(projectKey="my:app")
    assert found == {"projectStatus": {"status": "OK"}}
    (asked,) = web.asked
    assert (asked.method, asked.path) == ("GET", "/api/qualitygates/project_status")
    assert asked.query == [("projectKey", "my:app")]
    assert asked.headers["authorization"] == f"Bearer {TOKEN}"


def test_names_go_as_one_text_with_commas(tmp_path: Path) -> None:
    with service(answers({"component": {}})) as web:
        make(tmp_path, web.url).api_measures_component("my:app", ["coverage", "bugs"])
    assert ("metricKeys", "coverage,bugs") in web.asked[0].query


def test_a_change_is_sent_as_a_form(tmp_path: Path) -> None:
    with service(answers({"issue": {}})) as web:
        make(tmp_path, web.url).api_issues_do_transition("AX1", "accept")
    (asked,) = web.asked
    assert (asked.method, asked.path, asked.query) == ("POST", "/api/issues/do_transition", [])
    assert asked.headers["content-type"] == "application/x-www-form-urlencoded"
    assert parse_qsl(asked.body.decode()) == [("issue", "AX1"), ("transition", "accept")]


def test_every_page_of_a_search(tmp_path: Path) -> None:
    with service(answers(issues(3, "a", "b"), issues(3, "c"))) as web:
        found = make(tmp_path, web.url, page_size=2).api_issues_search(components="my:app")
    assert [one["key"] for one in found["issues"]] == ["a", "b", "c"]
    first, second = web.asked
    assert ("p", "1") in first.query and ("ps", "2") in first.query
    assert ("p", "2") in second.query


def test_a_search_stops_at_10000_and_says_so(tmp_path: Path) -> None:
    pages = [issues(20000, *(f"{p}-{n}" for n in range(500))) for p in range(20)]
    with service(answers(*pages)) as web:
        driver = make(tmp_path, web.url, page_size=1000)
        found = driver.api_issues_search(components="my:app")
    assert len(found["issues"]) == 10000
    assert len(web.asked) == 20
    (record,) = [r for r in driver.log.records if r["level"] == "warning"]
    assert "10000" in record["message"]


def test_a_page_that_the_caller_names_is_one_request(tmp_path: Path) -> None:
    with service(answers(issues(900, "a"))) as web:
        make(tmp_path, web.url).api_issues_search(p=2, ps=1)
    assert len(web.asked) == 1


def test_a_raw_call_that_reads(tmp_path: Path) -> None:
    with service(answers({})) as web:
        make(tmp_path, web.url).api_get("/api/webservices/list")
    assert web.asked[0].path == "/api/webservices/list"


def test_a_refusal_keeps_the_token_out(tmp_path: Path) -> None:
    said = {"errors": [{"msg": f"no such project, {TOKEN}"}]}
    web_of = service(lambda asked: Reply(404, json.dumps(said)))
    with web_of as web, pytest.raises(DriverError) as found:
        make(tmp_path, web.url).api_ce_task("x")
    assert found.value.kind == "not_found"
    assert TOKEN not in str(found.value)


def test_a_secret_of_an_answer_is_told_to_the_core(tmp_path: Path) -> None:
    said = json.dumps({"name": "ci", "token": "token-of-a-new-user"})
    with service(lambda asked: Reply(200, said)) as web:
        driver = make(tmp_path, web.url)
        driver.api_post("/api/user_tokens/generate", {"name": "ci"})
    assert "token-of-a-new-user" in driver._made


def test_a_total_beside_the_entries_is_read_too(tmp_path: Path) -> None:
    pages = [{"total": 2, "issues": [{"key": "a"}]}, {"total": 2, "issues": [{"key": "b"}]}]
    with service(answers(*pages)) as web:
        found = make(tmp_path, web.url, page_size=1).api_issues_search(components="x")
    assert len(found["issues"]) == 2


def test_a_search_without_a_total_says_that_it_may_be_cut(tmp_path: Path) -> None:
    with service(answers({"issues": [{"key": "a"}]})) as web:
        driver = make(tmp_path, web.url, page_size=1)
        driver.api_issues_search(components="x")
    assert [r for r in driver.log.records if r["level"] == "warning"]


def test_a_redirect_to_a_login_page_is_auth(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        if asked.path == "/sessions/new":
            return Reply(200, "<html></html>", {"Content-Type": "text/html"})
        return Reply(302, "", {"Location": "/sessions/new"})

    with service(answer) as web, pytest.raises(DriverError) as found:
        make(tmp_path, web.url).api_get("/x")
    assert found.value.kind == "auth"


def test_a_search_that_ends_before_its_total_says_so(tmp_path: Path) -> None:
    pages = [issues(10000, *(f"{p}-{n}" for n in range(300))) for p in range(33)]
    with service(answers(*pages)) as web:
        driver = make(tmp_path, web.url, page_size=300)
        assert len(driver.api_issues_search(components="x")["issues"]) == 9900
    assert [r for r in driver.log.records if r["level"] == "warning"]


def test_what_stands_beside_the_issues_is_joined_each_once(tmp_path: Path) -> None:
    first = issues(2, "a") | {
        "components": [{"key": "c1"}, {"key": "c2"}],
        "rules": [{"key": "r1"}],
        "users": [{"login": "mia"}],
    }
    second = issues(2, "b") | {
        "components": [{"key": "c2"}, {"key": "c3"}],
        "rules": [{"key": "r2"}],
        "users": [{"login": "mia"}],
    }
    with service(answers(first, second)) as web:
        found = make(tmp_path, web.url, page_size=1).api_issues_search(components="x")
    assert [one["key"] for one in found["components"]] == ["c1", "c2", "c3"]
    assert [one["key"] for one in found["rules"]] == ["r1", "r2"]
    assert found["users"] == [{"login": "mia"}]


@pytest.mark.parametrize("given", [{}, {"p": 2}])
def test_a_page_of_html_is_an_error_of_the_driver(tmp_path: Path, given: dict[str, int]) -> None:
    page = Reply(200, "<html></html>", {"Content-Type": "text/html"})
    with service(lambda asked: page) as web, pytest.raises(DriverError) as found:
        make(tmp_path, web.url).api_issues_search(components="x", **given)
    assert found.value.kind == "unavailable"


def test_a_call_during_a_search_does_not_drop_what_stands_beside(tmp_path: Path) -> None:
    there, go = threading.Event(), threading.Event()

    def answer(asked: Asked) -> Reply:
        found: dict[str, Any] = {"task": {}}
        if asked.path == "/api/issues/search":
            page = dict(asked.query)["p"]
            found = issues(2, page) | {"components": [{"key": f"c{page}"}]}
            if page == "1":
                there.set()
                go.wait(5)
        return Reply(200, json.dumps(found), {"Content-Type": "application/json"})

    with service(answer) as web, ThreadPoolExecutor(1) as other:
        driver = make(tmp_path, web.url, page_size=1)
        slow = other.submit(driver.api_issues_search, components="x")
        assert there.wait(5)
        driver.api_ce_task("t")
        go.set()
        found = slow.result(10)
    assert [one["key"] for one in found["components"]] == ["c1", "c2"]
