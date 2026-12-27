"""What `GitLabApi` adds to the generated part, against a server on this machine."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from failures import WAYS, broken, outcome
from pets import Answer, Asked, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_gitlab import GitLab, GitLabApi
from skein_drivers_gitlab.driver import KEYSET

TOKEN = "token-of-the-test"
JSON = {"Content-Type": "application/json"}


def make(root: Path, url: str, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__GITLAB__TOKEN": TOKEN}
    given = {"base_url": url, **settings}
    return driver_for_test(GitLabApi, root=root, settings=given, environ=environ)


def says(body: Any, status: int = 200) -> Answer:
    return lambda asked: Reply(status, json.dumps(body), JSON)


def first(root: Path, name: str, *args: Any, **kwargs: Any) -> dict[str, str]:
    """The query of the first request of an operation."""
    with service(says([])) as web:
        getattr(make(root, web.url), name)(*args, **kwargs)
    return dict(web.asked[0].query)


@pytest.mark.parametrize("base", ["", "/gitlab"])
def test_a_request_to_an_instance(tmp_path: Path, base: str) -> None:
    with service(says({"iid": 7})) as web:
        driver = make(tmp_path, web.url + base)
        found = driver.get_projects_merge_requests_by_merge_request_iid("group/project", 7)
    assert found == {"iid": 7}
    (asked,) = web.asked
    assert (asked.method, asked.path) == (
        "GET",
        f"{base}/api/v4/projects/group%2Fproject/merge_requests/7",
    )
    assert asked.headers["authorization"] == f"Bearer {TOKEN}"


@pytest.mark.parametrize("header", ["PRIVATE-TOKEN", "JOB-TOKEN"])
def test_the_headers_of_gitlab_for_a_token(tmp_path: Path, header: str) -> None:
    with service(says({})) as web:
        make(tmp_path, web.url, auth=f"header:{header}").get_version()
    assert web.asked[0].headers[header.lower()] == TOKEN
    assert "authorization" not in web.asked[0].headers


def test_several_values_are_one_text_with_commas(tmp_path: Path) -> None:
    query = first(tmp_path, "get_projects_merge_requests", 1, iids=[1, 2], labels=["a", "b"])
    assert (query["iids"], query["labels"]) == ("1,2", "a,b")


# ---- pages --------------------------------------------------------------------------------


def test_a_list_follows_the_link_header(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        page = dict(asked.query).get("page", "1")
        more = {"Link": f'<{web.url}{asked.path}?per_page=100&page=2>; rel="next"'}
        found = json.dumps([{"iid": int(page)}])
        return Reply(body=found, headers=JSON | (more if page == "1" else {}))

    with service(answer) as web:
        found = make(tmp_path, web.url).get_projects_merge_requests(1, state="merged")
    assert found == [{"iid": 1}, {"iid": 2}]
    assert web.asked[0].query == [("state", "merged"), ("per_page", "100")]


def test_keyset_pages_where_the_description_has_them(tmp_path: Path) -> None:
    assert first(tmp_path, "get_projects_repository_tree", 1)["pagination"] == "keyset"
    given = first(tmp_path, "get_projects_repository_tree", 1, pagination="legacy")
    assert given["pagination"] == "legacy"


def test_keyset_pages_where_only_the_reference_has_them(tmp_path: Path) -> None:
    keyset = {"pagination": "keyset", "per_page": "100"}
    issues = first(tmp_path, "get_projects_issues", 1)
    assert issues == keyset | {"order_by": "created_at", "sort": "desc"}
    issues = first(tmp_path, "get_projects_issues", 1, order_by="title", sort="asc")
    assert issues == keyset | {"order_by": "title", "sort": "asc"}
    jobs = first(tmp_path, "get_projects_jobs", 1)
    assert jobs == keyset | {"order_by": "id", "sort": "desc"}
    projects = first(tmp_path, "get_projects", order_by="id")
    assert projects == keyset | {"order_by": "id", "sort": "desc"}


def test_an_order_without_keyset_pages_stays_as_it_is(tmp_path: Path) -> None:
    # The usual order of the projects is not one that has keyset pages.
    assert first(tmp_path, "get_projects") == {"per_page": "100"}
    issues = first(tmp_path, "get_projects_issues", 1, order_by="priority")
    assert issues == {"order_by": "priority", "per_page": "100"}


def test_one_page_that_the_caller_names(tmp_path: Path) -> None:
    assert first(tmp_path, "get_projects_issues", 1, page=2) == {"page": "2"}


def test_every_list_with_keyset_pages_is_an_operation() -> None:
    known = {row["path"] for row in GitLab.operations.values() if row["method"] == "GET"}
    assert set(KEYSET) <= known


# ---- errors and GraphQL -------------------------------------------------------------------


@pytest.mark.parametrize(
    ("body", "said"),
    [
        ({"message": "404 Project Not Found"}, "404 Project Not Found"),
        ({"message": {"title": ["can't be blank"]}}, "can't be blank"),
        ({"error": "insufficient_scope", "error_description": "needs api"}, "needs api"),
    ],
)
def test_what_gitlab_says_is_in_the_error(tmp_path: Path, body: Any, said: str) -> None:
    with service(says(body, 400)) as web, pytest.raises(DriverError, match=said):
        make(tmp_path, web.url).post_projects_issues(1, {"title": ""})


def test_graphql(tmp_path: Path) -> None:
    with service(says({"data": {"currentUser": {"username": "root"}}})) as web:
        found = make(tmp_path, web.url).graphql_read("{ currentUser { username } }")
    assert found == {"currentUser": {"username": "root"}}
    assert [(a.method, a.path) for a in web.asked] == [("POST", "/api/graphql")]


# ---- which failures say that nothing was sent --------------------------------------------


@pytest.mark.parametrize("way", WAYS)
def test_a_change_that_fails(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, way: str) -> None:
    with broken(way, monkeypatch) as settings:
        driver = make(tmp_path, settings.pop("base_url"), **settings)
        assert outcome(lambda: driver.post_projects_issues(7, {"title": "x"})) == WAYS[way]


@pytest.mark.parametrize(
    "call",
    [
        lambda api: api.api_post("no-path"),
        lambda api: api.api("TRACE", "/x"),
        lambda api: api.post_projects_issues("", {"title": "x"}),
        lambda api: api.graphql("rename"),
    ],
)
def test_a_call_that_is_refused(tmp_path: Path, call: Any) -> None:
    with service(says({})) as web:
        assert outcome(lambda: call(make(tmp_path, web.url))) == ("invalid_request", True)
    assert web.asked == []
