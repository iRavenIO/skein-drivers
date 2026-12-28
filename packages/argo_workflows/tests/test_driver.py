"""What `ArgoWorkflowsApi` adds to the generated part, against a server on this machine."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from failures import WAYS, broken, outcome
from pets import Answer, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_argo_workflows import ArgoWorkflowsApi

TOKEN = "token-of-the-test"


def make(root: Path, url: str, token: str = TOKEN, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__ARGOWORKFLOWS__TOKEN": token} if token else {}
    given = {"base_url": url, **settings}
    return driver_for_test(ArgoWorkflowsApi, root=root, settings=given, environ=environ)


def says(body: Any, status: int = 200, kind: str = "application/json") -> Answer:
    text = body if isinstance(body, str) else json.dumps(body)
    return lambda asked: Reply(status, text, {"Content-Type": kind})


def page(names: list[str] | None, after: str = "") -> str:
    items = None if names is None else [{"name": n} for n in names]
    return json.dumps({"metadata": {"continue": after} if after else {}, "items": items})


def pages(*found: str) -> Answer:
    left = list(found)
    return lambda asked: Reply(200, left.pop(0), {"Content-Type": "application/json"})


def test_the_token(tmp_path: Path) -> None:
    with service(says({})) as web:
        make(tmp_path, web.url).workflow_service_get_workflow("ns", "w")
    assert web.asked[0].headers["authorization"] == f"Bearer {TOKEN}"
    assert web.asked[0].path == "/api/v1/workflows/ns/w"


def test_a_token_is_needed_and_base_url_has_no_default(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="a token"):
        make(tmp_path, "http://127.0.0.1:1", token="")
    with pytest.raises(ValueError, match="base_url"):
        driver_for_test(ArgoWorkflowsApi, root=tmp_path, settings={}, environ={})


def test_all_pages_of_a_list(tmp_path: Path) -> None:
    with service(pages(page(["a", "b"], "next"), page(["c"]))) as web:
        found = make(tmp_path, web.url).workflow_service_list_workflows("ns")
    assert [i["name"] for i in found["items"]] == ["a", "b", "c"]
    assert ("listOptions.limit", "100") in web.asked[0].query
    assert ("listOptions.continue", "next") in web.asked[1].query


def test_an_empty_list_is_a_list(tmp_path: Path) -> None:
    with service(says(page(None))) as web:
        found = make(tmp_path, web.url).workflow_service_list_workflows("ns")
    assert found["items"] == []


def test_max_pages_and_a_cursor_that_stands_still(tmp_path: Path) -> None:
    with service(pages(page(["a"], "one"), page(["b"], "two"))) as web:
        driver = make(tmp_path, web.url, max_pages=2)
        assert len(driver.workflow_service_list_workflows("ns")["items"]) == 2
    with service(says(page(["a"], "same"))) as web, pytest.raises(DriverError, match="already"):
        make(tmp_path, web.url).workflow_service_list_workflows("ns")
    assert len(web.asked) == 2


def test_label_values_are_not_asked_in_pages(tmp_path: Path) -> None:
    """Their answer has no cursor: a size would cut the list without a word."""
    with service(says({"items": ["a"]})) as web:
        make(tmp_path, web.url).archived_workflow_service_list_archived_workflow_label_values()
    assert [name for name, _ in web.asked[0].query if "limit" in name] == []


@pytest.mark.parametrize(
    ("method", "path"),
    [
        ("api_put", "/api/v1/workflows/ns/w/resubmit"),
        ("api_put", "/api/v1/workflows/ns/w/retry"),
        ("api_put", "/api/v1/workflows/ns/w/stop"),
        ("api_put", "/api/v1/archived-workflows/u/%72esubmit"),
        ("api_get", "/api/v1/stream/events/ns"),
        ("api_get", "/api/v1//workflow-events/ns"),
        ("api_get", "/api/v1/%73tream/sensors/ns"),
        ("api_head", "/api/v1/workflow-events/ns"),
    ],
)
def test_a_raw_call_that_is_refused(tmp_path: Path, method: str, path: str) -> None:
    with service(says({})) as web:
        driver = make(tmp_path, web.url)
        with pytest.raises(DriverError) as error:
            driver.precheck(method, {"path": path, "params": None})
        with pytest.raises(DriverError):
            getattr(driver, method)(path)
    assert error.value.data == {"sent": False} and web.asked == []


def test_a_log_is_never_followed(tmp_path: Path) -> None:
    with service(says({})) as web:
        driver = make(tmp_path, web.url)
        with pytest.raises(DriverError, match="follow"):
            driver.workflow_service_workflow_logs("ns", "w", log_options_follow=True)
        with pytest.raises(DriverError, match="follow"):
            driver.api_get("/api/v1/workflows/ns/w/log", {"logOptions.follow": "true"})
    assert web.asked == []


def test_a_log_is_one_object_for_each_line(tmp_path: Path) -> None:
    lines = '{"result":{"content":"one","podName":"p"}}\n{"result":{"content":"two"}}\n'
    with service(says(lines)) as web:
        found = make(tmp_path, web.url).workflow_service_workflow_logs("ns", "w")
    assert [line["content"] for line in found] == ["one", "two"]
    broken_off = '{"result":{"content":"one"}}\n{"error":{"message":"pod is gone"}}\n'
    with service(says(broken_off)) as web, pytest.raises(DriverError, match="pod is gone"):
        make(tmp_path, web.url).workflow_service_workflow_logs("ns", "w")


@pytest.mark.parametrize(
    "name", ["workflow_service_get_workflow", "workflow_service_submit_workflow"]
)
def test_a_page_to_sign_in_is_no_success(tmp_path: Path, name: str) -> None:
    given = ("ns", "w") if "get" in name else ("ns", {})
    web_page = says("<html>sign in</html>", kind="text/html")
    with service(web_page) as web, pytest.raises(DriverError) as error:
        getattr(make(tmp_path, web.url), name)(*given)
    assert error.value.kind == "auth" and "sent" not in error.value.data


def test_no_error_shows_the_token(tmp_path: Path) -> None:
    answer = says({"message": f"bad: {TOKEN}."}, 401)
    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).workflow_service_get_workflow("ns", "w")
    assert error.value.kind == "auth" and TOKEN not in str(error.value)


@pytest.mark.parametrize("way", WAYS)
def test_what_a_failure_says(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, way: str) -> None:
    with broken(way, monkeypatch) as settings:
        given = {"timeout": 1.0, **settings}
        driver = make(tmp_path, given.pop("base_url"), **given)
        assert outcome(lambda: driver.workflow_service_get_workflow("ns", "w")) == WAYS[way]


@pytest.mark.parametrize("name", ["log", "logs"])
def test_a_workflow_with_the_name_log_is_no_log(tmp_path: Path, name: str) -> None:
    with service(says({"metadata": {"name": name}})) as web:
        driver = make(tmp_path, web.url + "/argo")
        assert driver.workflow_service_get_workflow("ns", name) == {"metadata": {"name": name}}


def test_a_line_of_a_log_may_hold_a_separator_of_unicode(tmp_path: Path) -> None:
    line = json.dumps({"result": {"content": "a\u2028b"}}, ensure_ascii=False) + "\n"
    with service(says(line)) as web:
        found = make(tmp_path, web.url).workflow_service_workflow_logs("ns", "w")
    assert found == [{"content": "a\u2028b"}]


def test_an_artifact_behind_a_path_may_be_a_web_page(tmp_path: Path) -> None:
    with service(says("<html>report</html>", kind="text/html")) as web:
        driver = make(tmp_path, web.url + "/argo")
        found = driver.artifact_service_get_output_artifact("ns", "w", "node", "report")
    assert found == "<html>report</html>"


def test_a_log_that_fails_with_a_very_long_word(tmp_path: Path) -> None:
    line = json.dumps({"error": {"message": "x" * 4100}})
    with service(says(line)) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).workflow_service_workflow_logs("ns", "w")
    assert error.value.message.endswith(
        ": (an answer of 4100 characters without a space to cut it at, not shown)"
    )
