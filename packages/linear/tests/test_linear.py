"""The `linear` driver: the contract suite over the fake, the flags, every document against the
schema of Linear, and requests, pages and errors against a server on this machine."""

from __future__ import annotations

import functools
import hashlib
import json
import logging
import uuid
from pathlib import Path
from typing import Any

import pytest
from failures import WAYS, broken, outcome
from graphql import build_schema, parse, validate
from pets import Answer, Asked, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test

from skein_drivers_linear import Linear, LinearApi, ScriptedLinear, contract
from skein_drivers_openapi import flags

TOKEN = "lin_api_token-of-the-test"
JSON = {"Content-Type": "application/json; charset=utf-8"}
TEAM = "9cfb482a-81e3-4154-b5b9-2c805e70a02d"
SCHEMA = Path(__file__).parent / "data" / "vendor" / "schema.graphql"
SAMPLES: dict[str, dict[str, Any]] = {
    "graphql": {"query": "{ viewer { id } }"},
    "graphql_read": {"query": "{ viewer { id } }"},
}

TestLinear = contract_suite(
    Linear, functools.cache(lambda: ScriptedLinear(empty=True)), samples=SAMPLES
)


def make(root: Path, url: str, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__LINEAR__TOKEN": TOKEN}
    given = {"base_url": url, **settings}
    return driver_for_test(LinearApi, root=root, settings=given, environ=environ)


def says(body: Any, status: int = 200, **headers: str) -> Answer:
    found = JSON | {name.replace("_", "-"): value for name, value in headers.items()}
    return lambda asked: Reply(status, json.dumps(body), found)


def sent(asked: Asked) -> dict[str, Any]:
    found: dict[str, Any] = json.loads(asked.body)
    return found


def page(ids: list[str], following: str | None) -> dict[str, Any]:
    info = {"hasNextPage": following is not None, "endCursor": following}
    return {"data": {"issues": {"nodes": [{"id": i} for i in ids], "pageInfo": info}}}


def pages(*all_: dict[str, Any]) -> Answer:
    order = iter(all_)
    return lambda asked: Reply(200, json.dumps(next(order)), JSON)


def test_the_flag_of_every_capability() -> None:
    assert flags(Linear) == {
        "issue": "read_only",
        "issues": "read_only",
        "create_issue": "",
        "update_issue": "",
        "create_comment": "",
        "graphql_read": "read_only",
        "graphql": "",
    }


def test_the_schema_is_the_one_that_was_fetched() -> None:
    found = hashlib.sha256(SCHEMA.read_bytes()).hexdigest()
    assert found in (SCHEMA.parents[1] / "README.md").read_text(encoding="utf-8")


def test_every_document_of_the_driver_fits_the_schema() -> None:
    schema = build_schema(SCHEMA.read_text(encoding="utf-8"))
    documents = {name: value for name, value in vars(contract).items() if name.endswith("_QUERY")}
    assert set(documents) == {
        "ISSUE_QUERY",
        "ISSUES_QUERY",
        "TEAM_QUERY",
        "CREATE_ISSUE_QUERY",
        "UPDATE_ISSUE_QUERY",
        "CREATE_COMMENT_QUERY",
    }
    for name, document in documents.items():
        assert validate(schema, parse(document)) == [], name


@pytest.mark.parametrize(
    ("auth", "header"), [("header:Authorization", TOKEN), ("bearer", f"Bearer {TOKEN}")]
)
def test_the_two_ways_to_log_in(tmp_path: Path, auth: str, header: str) -> None:
    with service(says({"data": {"issue": {"id": "1"}}})) as web:
        settings = {} if auth.startswith("header") else {"auth": auth}
        assert make(tmp_path, web.url, **settings).issue("ENG-1") == {"id": "1"}
        asked = web.asked[0]
        assert (asked.method, asked.path) == ("POST", "/graphql")
        assert asked.headers["authorization"] == header
        assert sent(asked)["variables"] == {"id": "ENG-1"}


def test_the_issues_follow_the_pages(tmp_path: Path) -> None:
    with service(pages(page(["1", "2"], "a"), page(["3"], None))) as web:
        linear = make(tmp_path, web.url)
        given = {"team": {"key": {"eq": "ENG"}}}
        assert [found["id"] for found in linear.issues(given)] == ["1", "2", "3"]
        first, second = (sent(asked)["variables"] for asked in web.asked)
        assert first == {"filter": given, "first": 50, "after": None}
        assert second == {"filter": given, "first": 50, "after": "a"}


def test_the_limit_of_issues(tmp_path: Path) -> None:
    with service(pages(page(["1", "2"], "a"), page(["3"], "b"))) as web:
        linear = make(tmp_path, web.url, page_size=2)
        assert len(linear.issues(limit=3)) == 3
        assert [sent(asked)["variables"]["first"] for asked in web.asked] == [2, 1]


def test_no_issue(tmp_path: Path) -> None:
    with service(says(page([], None))) as web:
        assert make(tmp_path, web.url).issues() == []


def test_more_than_max_pages(tmp_path: Path) -> None:
    with service(says(page(["1"], "a"))) as web:
        linear = make(tmp_path, web.url, max_pages=2)
        assert len(linear.issues()) == 2
        assert len(web.asked) == 2
    (record,) = [r for r in linear.log.records if r["level"] == "warning"]
    assert "max_pages" in record["message"]


def test_a_next_page_without_a_cursor(tmp_path: Path) -> None:
    answer = page(["1"], "a")
    answer["data"]["issues"]["pageInfo"]["endCursor"] = None
    with service(says(answer)) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).issues()
    assert error.value.kind == "unavailable"


def made(field: str, name: str, success: bool = True) -> Answer:
    return says({"data": {field: {"success": success, name: {"id": "new"}}}})


def test_an_issue_is_opened_in_a_team_by_its_id(tmp_path: Path) -> None:
    with service(made("issueCreate", "issue")) as web:
        linear = make(tmp_path, web.url)
        assert linear.create_issue(TEAM, "Broken", "text", priority=1) == {"id": "new"}
        given = sent(web.asked[0])["variables"]["input"]
        assert given == {"teamId": TEAM, "title": "Broken", "description": "text", "priority": 1}


def test_an_issue_is_opened_in_a_team_by_its_key(tmp_path: Path) -> None:
    teams = {"data": {"teams": {"nodes": [{"id": TEAM}]}}}
    created = {"data": {"issueCreate": {"success": True, "issue": {"id": "new"}}}}
    with service(pages(teams, created)) as web:
        make(tmp_path, web.url).create_issue("ENG", "Broken")
        assert sent(web.asked[0])["variables"] == {"key": "ENG"}
        assert sent(web.asked[1])["variables"]["input"]["teamId"] == TEAM


def test_a_key_that_no_team_has(tmp_path: Path) -> None:
    with service(says({"data": {"teams": {"nodes": []}}})) as web:
        with pytest.raises(DriverError, match="no team") as error:
            make(tmp_path, web.url).create_issue("NOPE", "Broken")
        assert error.value.kind == "not_found"
        assert len(web.asked) == 1


def test_an_issue_is_changed_and_a_comment_posted(tmp_path: Path) -> None:
    with service(made("issueUpdate", "issue")) as web:
        make(tmp_path, web.url).update_issue("ENG-1", {"stateId": "s"})
        assert sent(web.asked[0])["variables"] == {"id": "ENG-1", "input": {"stateId": "s"}}
    with service(made("commentCreate", "comment")) as web:
        assert make(tmp_path, web.url).create_comment("ENG-1", "Hello") == {"id": "new"}
        assert sent(web.asked[0])["variables"] == {"input": {"issueId": "ENG-1", "body": "Hello"}}


def test_a_change_that_did_not_succeed(tmp_path: Path) -> None:
    web_ = service(made("issueUpdate", "issue", success=False))
    with web_ as web, pytest.raises(DriverError, match="success") as error:
        make(tmp_path, web.url).update_issue("ENG-1", {"title": "x"})
    assert "sent" not in error.value.data


def test_graphql_read_refuses_a_mutation_before_the_request(tmp_path: Path) -> None:
    mutation = 'mutation { issueDelete(id: "1") { success } }'
    with service(says({"data": {}})) as web:
        for driver in (make(tmp_path, web.url), ScriptedLinear(empty=True)):
            with pytest.raises(DriverError, match="mutation") as error:
                driver.precheck("graphql_read", {"query": mutation, "variables": None})
            assert error.value.data == {"sent": False}
        assert web.asked == []


def test_any_document(tmp_path: Path) -> None:
    with service(says({"data": {"viewer": {"id": "u"}}})) as web:
        linear = make(tmp_path, web.url)
        assert linear.graphql_read("{ viewer { id } }") == {"viewer": {"id": "u"}}


def error(message: str, code: str = "") -> dict[str, Any]:
    extensions = {"code": code} if code else {}
    return {"errors": [{"message": message, "extensions": extensions}]}


@pytest.mark.parametrize(
    ("status", "body", "kind"),
    [
        (200, error("Entity not found: Issue", "INPUT_ERROR"), "not_found"),
        (200, error("Argument is not valid", "INPUT_ERROR"), "invalid_request"),
        (400, error("Authentication required", "AUTHENTICATION_ERROR"), "auth"),
        (200, error("No access", "FORBIDDEN"), "auth"),
        (400, error("Rate limit exceeded", "RATELIMITED"), "rate_limit"),
        (401, error("Authentication required"), "auth"),
        (500, {"nothing": 1}, "unavailable"),
    ],
)
def test_an_error(tmp_path: Path, status: int, body: Any, kind: str) -> None:
    with service(says(body, status)) as web, pytest.raises(DriverError) as found:
        make(tmp_path, web.url).issue("ENG-1")
    assert found.value.kind == kind
    assert found.value.data["status"] == status
    assert "sent" not in found.value.data


def test_a_rate_limit_says_how_long_to_wait(tmp_path: Path) -> None:
    import time

    reset = str(int((time.time() + 120) * 1000))  # Linear counts in milliseconds
    headers = {"X_RateLimit_Requests_Remaining": "0", "X_RateLimit_Requests_Reset": reset}
    web_ = service(says(error("slow", "RATELIMITED"), 400, **headers))
    with web_ as web, pytest.raises(DriverError) as found:
        make(tmp_path, web.url).issue("ENG-1")
    assert found.value.retry_after_s is not None and 100 < found.value.retry_after_s <= 121


@pytest.mark.parametrize("way", WAYS)
def test_a_connection_that_fails(tmp_path: Path, way: str, monkeypatch: pytest.MonkeyPatch) -> None:
    with broken(way, monkeypatch) as settings:
        linear = make(tmp_path, settings.pop("base_url"), **settings)
        assert outcome(lambda: linear.create_comment("ENG-1", "x")) == WAYS[way]


@pytest.mark.parametrize("status", [200, 401])
def test_the_token_is_in_no_message_and_no_log(
    tmp_path: Path, status: int, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.DEBUG)
    with service(says(error(f"bad key {TOKEN}"), status)) as web:
        linear = make(tmp_path, web.url)
        with pytest.raises(DriverError) as found:
            linear.issue("ENG-1")
    held = f"{found.value} {linear.log.records} {caplog.text}"
    assert TOKEN not in held


def test_a_redirect_takes_no_token_along(tmp_path: Path) -> None:
    with service(says({})) as other:
        away = says({}, 307, Location=f"{other.url}/graphql")
        with service(away) as web, pytest.raises(DriverError):
            make(tmp_path, web.url).issue("ENG-1")
        assert other.asked == []


def test_a_step_that_runs_again_makes_nothing_twice(tmp_path: Path) -> None:
    def payload(field: str, name: str) -> dict[str, Any]:
        return {"data": {field: {"success": True, name: {"id": "new"}}}}

    def run() -> list[str]:
        issue = payload("issueCreate", "issue")
        answers = pages(issue, issue, payload("commentCreate", "comment"))
        with service(answers) as web:
            linear = make(tmp_path, web.url)
            linear.once_key = "run-1/line-3"
            linear.create_issue(TEAM, "a")
            linear.create_issue(TEAM, "b")
            linear.create_comment("ENG-1", "c")
            return [sent(asked)["variables"]["input"]["id"] for asked in web.asked]

    ids = run()
    assert ids == run()
    assert len(set(ids)) == 3
    assert [uuid.UUID(found).version for found in ids] == [4, 4, 4]


def test_without_a_key_linear_chooses_the_id(tmp_path: Path) -> None:
    with service(made("commentCreate", "comment")) as web:
        make(tmp_path, web.url).create_comment("ENG-1", "c")
        assert "id" not in sent(web.asked[0])["variables"]["input"]


@pytest.mark.parametrize("page_size", [0, 500])
def test_a_page_has_at_most_250_issues(tmp_path: Path, page_size: int) -> None:
    with service(says(page(["1"], None))) as web:
        make(tmp_path, web.url, page_size=page_size).issues(limit=1000)
        assert sent(web.asked[0])["variables"]["first"] == 250


def test_an_error_of_a_very_long_word(tmp_path: Path) -> None:
    body = {"errors": [{"message": "x" * 4100}]}
    with service(says(body)) as api, pytest.raises(DriverError) as error:
        make(tmp_path, api.url).issue("ENG-1")
    left_out = "(an answer of 4100 characters without a space to cut it at, not shown)"
    assert error.value.message == f"Linear gave an error: {left_out}"
