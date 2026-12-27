"""What `JiraApi` adds to the generated part, against a server on this machine."""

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

from skein_drivers_jira import Jira, JiraApi
from skein_drivers_jira.driver import PAGES, RANGES

FILE = Path(__file__).parents[1] / "vendor" / "swagger-v3.v3.json"
TOKEN = "token-of-the-test"
EMAIL = "mia@example.com"
PAIR = base64.b64encode(f"{EMAIL}:{TOKEN}".encode()).decode()


def make(root: Path, url: str, token: str = TOKEN, **settings: Any) -> Any:
    given = {"base_url": url, "email": EMAIL, **settings}
    environ = {"SKEIN_DRIVERS__JIRA__TOKEN": token} if token else {}
    return driver_for_test(JiraApi, root=root, settings=given, environ=environ)


def says(body: Any, status: int = 200, **headers: str) -> Answer:
    found = {"Content-Type": "application/json"}
    found |= {name.replace("_", "-"): value for name, value in headers.items()}
    return lambda asked: Reply(status, json.dumps(body), found)


def pages(*bodies: Any) -> Answer:
    """One body after the other."""
    left = list(bodies)
    return lambda asked: Reply(200, json.dumps(left.pop(0)))


def described() -> dict[str, Any]:
    found: dict[str, Any] = json.loads(FILE.read_bytes())["paths"]
    return found


# ---- who asks -----------------------------------------------------------------------------


def test_an_email_and_an_api_token(tmp_path: Path) -> None:
    with service(says({"key": "EX-1"})) as web:
        assert make(tmp_path, web.url).get_issue("EX-1", fields=["summary", "status"]) == {
            "key": "EX-1"
        }
    (asked,) = web.asked
    assert (asked.method, asked.path) == ("GET", "/rest/api/3/issue/EX-1")
    assert asked.query == [("fields", "summary"), ("fields", "status")]
    assert asked.headers["authorization"] == f"Basic {PAIR}"


def test_a_bearer_token_behind_the_gateway(tmp_path: Path) -> None:
    with service(says({})) as web:
        driver = make(tmp_path, web.url + "/ex/jira/cloud-1", auth="bearer", email="")
        driver.get_current_user()
    (asked,) = web.asked
    assert asked.path == "/ex/jira/cloud-1/rest/api/3/myself"
    assert asked.headers["authorization"] == f"Bearer {TOKEN}"


def test_no_token(tmp_path: Path) -> None:
    with service(says({})) as web:
        make(tmp_path, web.url, token="", email="", auth="none").get_issue("EX-1")
    assert "authorization" not in web.asked[0].headers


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
    answer = says({"errorMessages": [f"bad: {secret}."]}, 401)
    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).get_current_user()
    assert error.value.kind == "auth"
    assert TOKEN not in str(error.value) and PAIR not in str(error.value)


def test_a_run_never_shows_the_email_with_the_token(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The service repeats the header it was sent. In it the token stands behind the email, in
    base64, so looking for the token alone does not find it."""
    monkeypatch.setenv("SKEIN_DRIVERS__SERVICE__TOKEN", TOKEN)
    with service(lambda asked: Reply(body=json.dumps(asked.headers["authorization"]))) as web:
        settings = {"base_url": web.url, "email": EMAIL}
        run = ask(tmp_path, "skein_drivers_jira:JiraApi", settings, "api_get('/echo')")
    assert run.status == "passed", run.explain()
    assert run.outputs("answer") == {"said": "Basic ***"}
    assert holding(run, f"{EMAIL}:{TOKEN}") == []


# ---- pages --------------------------------------------------------------------------------


def test_a_search_follows_the_token_of_the_next_page(tmp_path: Path) -> None:
    answer = pages(
        {"issues": [{"id": "1"}], "nextPageToken": "t2", "isLast": False, "warnings": []},
        {"issues": [{"id": "2"}], "isLast": True, "warnings": []},
    )
    with service(answer) as web:
        found = make(tmp_path, web.url).search_and_reconsile_issues_using_jql("project = EX")
    assert found["issues"] == [{"id": "1"}, {"id": "2"}]
    assert [asked.query for asked in web.asked] == [
        [("jql", "project = EX"), ("maxResults", "100")],
        [("jql", "project = EX"), ("maxResults", "100"), ("nextPageToken", "t2")],
    ]


def test_a_list_follows_start_at(tmp_path: Path) -> None:
    # Jira gives fewer entries than asked for, and says so only in the answer.
    answer = pages(
        {"values": [1, 2], "startAt": 0, "maxResults": 2, "total": 3, "isLast": False},
        {"values": [3], "startAt": 2, "maxResults": 2, "total": 3, "isLast": True},
    )
    with service(answer) as web:
        assert make(tmp_path, web.url).search_projects()["values"] == [1, 2, 3]
    assert [dict(asked.query).get("startAt") for asked in web.asked] == [None, "2"]


def test_a_list_that_only_has_a_total(tmp_path: Path) -> None:
    answer = pages(
        {"comments": [1, 2], "startAt": 0, "maxResults": 2, "total": 3},
        {"comments": [3], "startAt": 2, "maxResults": 2, "total": 3},
    )
    with service(answer) as web:
        assert make(tmp_path, web.url).get_comments("EX-1")["comments"] == [1, 2, 3]


def test_users_until_a_page_is_empty(tmp_path: Path) -> None:
    with service(pages([{"accountId": "a"}], [{"accountId": "b"}], [])) as web:
        assert len(make(tmp_path, web.url).get_all_users()) == 2
    assert [dict(asked.query).get("startAt") for asked in web.asked] == [None, "1", "2"]


def test_a_search_for_users_goes_on_after_an_empty_range(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        start = int(dict(asked.query).get("startAt", 0))
        return Reply(200, json.dumps([{"accountId": "z"}] if start == 800 else []))

    with service(answer) as web:
        found = make(tmp_path, web.url).find_assignable_users(project="EX", max_results=400)
        assert found == [{"accountId": "z"}]
        assert [dict(asked.query).get("startAt") for asked in web.asked] == [None, "400", "800"]
        web.asked.clear()
        assert make(tmp_path, web.url).find_assignable_users(project="EX") == found
    assert len(web.asked) == 10  # the first thousand users, 100 at a time


def test_a_range_that_says_its_size_and_its_end(tmp_path: Path) -> None:
    answer = pages(
        {"values": [], "maxResults": 50, "isLast": False},
        {"values": [{"key": "mia"}], "maxResults": 50, "isLast": True},
    )
    with service(answer) as web:
        found = make(tmp_path, web.url).find_user_keys_by_query("is assignee of EX")
    assert found["values"] == [{"key": "mia"}]
    assert [dict(asked.query).get("startAt") for asked in web.asked] == [None, "50"]
    assert dict(web.asked[0].query)["maxResult"] == "100"


def test_a_list_inside_an_object(tmp_path: Path) -> None:
    answer = pages(
        {"projects": {"values": [{"id": "1"}], "nextPageToken": "t"}, "statusId": "5"},
        {"projects": {"values": [{"id": "2"}]}, "statusId": "5"},
    )
    with service(answer) as web:
        found = make(tmp_path, web.url).get_project_usages_for_status("5")
    assert found["projects"]["values"] == [{"id": "1"}, {"id": "2"}]


def test_plans_take_fifty(tmp_path: Path) -> None:
    answer = says({"values": [], "nextPageCursor": "c", "last": True})
    with service(answer) as web:
        make(tmp_path, web.url).get_plans()
    assert [asked.query for asked in web.asked] == [[("maxResults", "50")]]


def test_the_records_of_the_audit_log(tmp_path: Path) -> None:
    answer = pages(
        {"records": [1], "offset": 0, "limit": 1, "total": 2},
        {"records": [2], "offset": 1, "limit": 1, "total": 2},
    )
    with service(answer) as web:
        assert make(tmp_path, web.url).get_audit_records()["records"] == [1, 2]
    assert dict(web.asked[1].query) == {"limit": "100", "offset": "1"}


def test_one_page_that_the_caller_names(tmp_path: Path) -> None:
    with service(says({"values": [1], "isLast": False})) as web:
        make(tmp_path, web.url).search_projects(start_at=0, max_results=1)
    assert [asked.query for asked in web.asked] == [[("startAt", "0"), ("maxResults", "1")]]


def test_an_operation_without_pages_is_one_request(tmp_path: Path) -> None:
    with service(says({"transitions": [{"id": "2"}]})) as web:
        make(tmp_path, web.url).get_transitions("EX-1")
        make(tmp_path, web.url).search_workflows()
    assert [asked.query for asked in web.asked] == [[], []]


def test_the_tables_of_pages_fit_the_description() -> None:
    paths = described()
    reads = {row["path"] for row in Jira.operations.values() if row["method"] == "GET"}
    assert PAGES.keys() <= reads
    # Jira says so itself where it takes a range of users first.
    ranged = {
        path
        for path, item in paths.items()
        if "takes the users in the range" in item.get("get", {}).get("description", "")
        and any(p["name"] == "startAt" for p in item["get"]["parameters"])
    }
    assert ranged == RANGES
    for path, paging in PAGES.items():
        known = {parameter["name"] for parameter in paths[path]["get"]["parameters"]}
        assert paging is None or {paging.param, paging.size_param} <= known, path


# ---- the rest -----------------------------------------------------------------------------


def test_an_attachment(tmp_path: Path) -> None:
    with service(says([{"id": "10000"}])) as web:
        make(tmp_path, web.url).add_attachment("EX-1", {"file": ("notes.txt", b"Buy bread.")})
    (asked,) = web.asked
    assert asked.headers["x-atlassian-token"] == "no-check"
    assert asked.headers["content-type"].startswith("multipart/form-data; boundary=")
    assert b'name="file"; filename="notes.txt"' in asked.body and b"Buy bread." in asked.body


@pytest.mark.parametrize(
    ("body", "said"),
    [
        ({"errorMessages": ["Issue does not exist."], "errors": {}}, "Issue does not exist."),
        ({"errorMessages": [], "errors": {"summary": "You must give one."}}, "You must give one."),
    ],
)
def test_what_jira_says_is_in_the_error(tmp_path: Path, body: Any, said: str) -> None:
    with service(says(body, 400)) as web, pytest.raises(DriverError, match=said):
        make(tmp_path, web.url).create_issue({"fields": {}})


def test_a_limit(tmp_path: Path) -> None:
    with service(says({}, 429, Retry_After="7")) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).create_issue({"fields": {}})
    assert (error.value.kind, error.value.retry_after_s) == ("rate_limit", 7)
    assert len(web.asked) == 1  # a change is never sent twice


# ---- which failures say that nothing was sent --------------------------------------------


@pytest.mark.parametrize("way", WAYS)
def test_a_change_that_fails(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, way: str) -> None:
    with broken(way, monkeypatch) as settings:
        driver = make(tmp_path, settings.pop("base_url"), **settings)
        assert outcome(lambda: driver.add_comment("EX-1", {})) == WAYS[way]


@pytest.mark.parametrize(
    "call",
    [
        lambda api: api.api_post("no-path"),
        lambda api: api.api("TRACE", "/x"),
        lambda api: api.add_comment("", {}),
    ],
)
def test_a_call_that_is_refused(tmp_path: Path, call: Any) -> None:
    with service(says({})) as web:
        assert outcome(lambda: call(make(tmp_path, web.url))) == ("invalid_request", True)
    assert web.asked == []
