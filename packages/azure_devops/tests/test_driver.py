"""What `AzureDevopsApi` adds to the generated part, against a server on this machine."""

from __future__ import annotations

import base64
import json
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import pytest
from failures import WAYS, broken, outcome
from pets import Answer, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_azure_devops import AzureDevops, AzureDevopsApi
from skein_drivers_azure_devops.driver import PREVIEWS

TOKEN = "token-of-the-test"


def make(root: Path, url: str, token: str = TOKEN, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__AZUREDEVOPS__TOKEN": token} if token else {}
    given = {"base_url": url, **settings}
    return driver_for_test(AzureDevopsApi, root=root, settings=given, environ=environ)


def says(body: Any, status: int = 200, kind: str = "application/json") -> Answer:
    text = body if isinstance(body, str) else json.dumps(body)
    return lambda asked: Reply(status, text, {"Content-Type": kind})


def pages(*found: Any) -> Answer:
    """Each entry: the ids of a page, and the continuation token after it."""
    left = list(found)

    def answer(asked: Any) -> Reply:
        ids, token = left.pop(0)
        headers = {"Content-Type": "application/json"}
        if token:
            headers["x-ms-continuationtoken"] = token
        return Reply(200, json.dumps({"count": len(ids), "value": ids}), headers)

    return answer


def test_the_token_is_the_password_of_an_empty_name(tmp_path: Path) -> None:
    pair = base64.b64encode(f":{TOKEN}".encode()).decode()
    with service(says({"value": []})) as web:
        driver = make(tmp_path, web.url)
        driver.pipelines_list("org", "proj")
        make(tmp_path, web.url, auth="bearer").pipelines_list("org", "proj")
    assert web.asked[0].headers["authorization"] == f"Basic {pair}"
    assert web.asked[1].headers["authorization"] == f"Bearer {TOKEN}"
    assert pair not in driver._clean(f"said {pair}")
    with pytest.raises(ValueError, match="a token"):
        make(tmp_path, "http://127.0.0.1:1", token="")


def test_every_request_has_the_api_version(tmp_path: Path) -> None:
    with service(says({"value": []})) as web:
        driver = make(tmp_path, web.url)
        driver.pipelines_list("org", "proj")
        driver.comments_get_comment("org", "proj", 1, 2)
        driver.comments_reactions_list("org", "proj", 1, 2)
        driver.api_get("/org/_apis/projects", {"api-version": "7.0"})
    versions = [[v for n, v in a.query if n == "api-version"] for a in web.asked]
    assert versions == [["7.1"], ["7.1-preview.4"], ["7.1-preview.1"], ["7.0"]]


def test_the_previews_are_those_of_the_descriptions(tmp_path: Path) -> None:
    vendor = Path(__file__).parents[1] / "vendor"
    wanted = {}
    for name in ("git", "workItemTracking", "pipelines"):
        text = json.loads((vendor / f"{name}.json").read_text(encoding="utf-8-sig"))
        both = [*text["paths"].items(), *text.get("x-ms-paths", {}).items()]
        for path, item in both:
            for method, operation in item.items():
                for given in operation.get("parameters", []):
                    ref = given.get("$ref", "")
                    if "Version" in ref:
                        preview = ref.partition("preview.")[2]
                        wanted[(method.upper(), path.partition("?")[0])] = int(preview or 0)
    for name, row in AzureDevops.operations.items():
        found = next((n for start, n in PREVIEWS.items() if name.startswith(start)), 0)
        assert found == wanted[(row["method"], row["path"])], name


def test_pages_by_the_header(tmp_path: Path) -> None:
    with service(pages((["a"], "t1"), (["b"], ""))) as web:
        found = make(tmp_path, web.url).pipelines_list("org", "proj")
    assert found["value"] == ["a", "b"]
    assert ("continuationToken", "t1") in web.asked[1].query
    assert ("$top", "100") in web.asked[0].query
    with service(pages(([], ""))) as web:
        assert make(tmp_path, web.url).pipelines_list("org", "proj")["value"] == []
    with service(pages((["a"], "t1"))) as web:
        driver = make(tmp_path, web.url, max_pages=1)
        assert driver.pipelines_list("org", "proj")["value"] == ["a"]
    assert "max_pages" in str(driver.log.records)


def test_pages_by_skip_and_a_caller_who_says_how_many(tmp_path: Path) -> None:
    with service(pages((["a"], ""), ([], ""))) as web:
        driver = make(tmp_path, web.url)
        assert driver.pull_requests_get_pull_requests("org", "proj", "repo")["value"] == ["a"]
    assert ("$skip", "1") in web.asked[1].query
    with service(pages((["a"], ""))) as web:
        make(tmp_path, web.url).pull_requests_get_pull_requests("org", "proj", "repo", top=1)
    assert len(web.asked) == 1


def test_one_pull_request_is_not_a_list(tmp_path: Path) -> None:
    with service(says({"pullRequestId": 1, "reviewers": [{"id": "r"}]})) as web:
        make(tmp_path, web.url).pull_requests_get_pull_request("org", "proj", "repo", 1)
    assert len(web.asked) == 1


def test_a_work_item_is_a_list_of_changes(tmp_path: Path) -> None:
    changes = [{"op": "add", "path": "/fields/System.Title", "value": "x"}]
    with service(says({"id": 1})) as web:
        make(tmp_path, web.url).work_items_create("org", "proj", "Task", changes)
    assert web.asked[0].headers["content-type"] == "application/json-patch+json"
    assert web.asked[0].path == "/org/proj/_apis/wit/workitems/$Task"


@pytest.mark.parametrize("status", [203, 200])
def test_a_page_to_sign_in_is_no_success(tmp_path: Path, status: int) -> None:
    web_page = says("<html>sign in</html>", status, "text/html")
    with service(web_page) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).wiql_query_by_wiql("org", {"query": "q"}, "proj", "team")
    assert error.value.kind == "auth" and "sent" not in error.value.data


def test_no_error_shows_the_token(tmp_path: Path) -> None:
    answer = says({"message": f"bad: {TOKEN}."}, 401)
    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).pipelines_list("org", "proj")
    assert error.value.kind == "auth" and TOKEN not in str(error.value)


@pytest.mark.parametrize("way", WAYS)
def test_what_a_failure_says(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, way: str) -> None:
    with broken(way, monkeypatch) as settings:
        given = {"timeout": 1.0, **settings}
        driver = make(tmp_path, given.pop("base_url"), **given)
        assert outcome(lambda: driver.pipelines_list("org", "proj")) == WAYS[way]


@pytest.mark.parametrize("name", ["wiql_query_by_id", "queries_search_queries"])
def test_a_list_without_a_next_page_gets_no_size(tmp_path: Path, name: str) -> None:
    given = ("org", "1", "proj", "team") if "wiql" in name else ("org", "proj", "text")
    with service(says({"workItems": [{"id": 1}]})) as web:
        getattr(make(tmp_path, web.url), name)(*given)
    assert [n for n, _ in web.asked[0].query if "top" in n] == []


def test_the_operations_behind_x_ms_paths(tmp_path: Path) -> None:
    names = {"commits_get_commits", "items_get", "comments_get_comments"}
    assert names <= set(AzureDevops.operations)
    with service(pages((["a"], ""), ([], ""))) as web:
        driver = make(tmp_path, web.url)
        assert driver.commits_get_commits("org", "proj", "repo")["value"] == ["a"]
    assert web.asked[0].path == "/org/proj/_apis/git/repositories/repo/commits"
    assert ("searchCriteria.$top", "100") in web.asked[0].query
    assert ("searchCriteria.$skip", "1") in web.asked[1].query
    with service(pages((["a"], ""))) as web:
        driver = make(tmp_path, web.url)
        driver.commits_get_commits("org", "proj", "repo", search_criteria_top=1)
    assert len(web.asked) == 1


@pytest.mark.parametrize("method", ["work_items_create", "wiql_query_by_wiql"])
def test_a_change_that_is_sent_to_sign_in_is_auth(tmp_path: Path, method: str) -> None:
    given: tuple[Any, ...] = ("org", "proj", "Task", [])
    if method == "wiql_query_by_wiql":
        given = ("org", {"query": "q"}, "proj", "team")
    moved = Reply(302, "", {"Location": "https://login.invalid/_signin?realm=x"})
    with service(lambda asked: moved) as web, pytest.raises(DriverError) as error:
        getattr(make(tmp_path, web.url), method)(*given)
    assert error.value.kind == "auth" and len(web.asked) == 1


def test_the_signed_address_of_an_artifact_is_a_secret(tmp_path: Path) -> None:
    url = "https://store.invalid/a.zip?sig=abcdefgh12345678"
    with service(says({"signedContent": {"url": url}})) as web:
        driver = make(tmp_path, web.url)
        driver.artifacts_get("org", "proj", 1, 2, "drop")
    assert "abcdefgh12345678" not in driver._clean(f"said {url}")


def test_every_signed_address_of_an_answer_is_a_secret(tmp_path: Path) -> None:
    urls = [f"https://store.invalid/{n}?sig=abcdefgh{n}2345678" for n in (1, 2)]
    logs = {"logs": [{"signedContent": {"url": url}} for url in urls]}
    with service(says(logs)) as web:
        driver = make(tmp_path, web.url)
        driver.logs_list("org", "proj", 1, 2, expand="signedContent")
    for url in urls:
        assert url not in driver._clean(f"said {url}")


@pytest.mark.parametrize(
    "answer",
    [
        {"value": [{"id": "q"}], "count": 1, "hasMore": True},
        {"id": 1, "hasMoreCommits": True},
        {"value": [{"id": 1, "hasMoreCommits": True}]},
    ],
)
def test_an_answer_that_says_there_is_more_is_cut(tmp_path: Path, answer: Any) -> None:
    with service(says(answer)) as web:
        driver = make(tmp_path, web.url)
        driver.queries_search_queries("org", "proj", "text")
    assert "there is more" in str(driver.log.records)


def test_a_whole_answer_says_nothing(tmp_path: Path) -> None:
    with service(says({"value": [], "hasMore": False})) as web:
        driver = make(tmp_path, web.url)
        driver.queries_search_queries("org", "proj", "text")
    assert "there is more" not in str(driver.log.records)


def test_a_call_during_a_list_does_not_change_its_api_version(tmp_path: Path) -> None:
    there, go = threading.Event(), threading.Event()

    def answer(asked: Any) -> Reply:
        found: dict[str, Any] = {"value": []}
        if "comments" in asked.path:
            found = {"comments": [1]}
            if "continuationToken" not in dict(asked.query):
                there.set()
                go.wait(5)
                found["continuationToken"] = "t"
        return Reply(200, json.dumps(found), {"Content-Type": "application/json"})

    with service(answer) as web, ThreadPoolExecutor(1) as other:
        driver = make(tmp_path, web.url)
        slow = other.submit(driver.comments_get_comments, "org", "proj", 1)
        assert there.wait(5)
        driver.pipelines_list("org", "proj")
        go.set()
        slow.result(10)
    versions = [dict(a.query)["api-version"] for a in web.asked if "comments" in a.path]
    assert versions == ["7.1-preview.4", "7.1-preview.4"]
