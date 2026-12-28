"""What `ArgoCdApi` adds to the generated part, against a server on this machine."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from failures import WAYS, broken, outcome
from pets import Answer, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_argo_cd import ArgoCdApi

TOKEN = "token-of-the-test"


def make(root: Path, url: str, token: str = TOKEN, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__ARGOCD__TOKEN": token} if token else {}
    given = {"base_url": url, **settings}
    return driver_for_test(ArgoCdApi, root=root, settings=given, environ=environ)


def says(body: Any, status: int = 200, kind: str = "application/json") -> Answer:
    text = body if isinstance(body, str) else json.dumps(body)
    return lambda asked: Reply(status, text, {"Content-Type": kind})


def test_the_token(tmp_path: Path) -> None:
    with service(says({})) as web:
        make(tmp_path, web.url).application_service_get("shop", refresh="hard")
    assert web.asked[0].headers["authorization"] == f"Bearer {TOKEN}"
    assert ("refresh", "hard") in web.asked[0].query


def test_a_token_is_needed_and_base_url_has_no_default(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="a token"):
        make(tmp_path, "http://127.0.0.1:1", token="")
    with pytest.raises(ValueError, match="base_url"):
        driver_for_test(ArgoCdApi, root=tmp_path, settings={}, environ={})


def test_an_empty_list_is_a_list(tmp_path: Path) -> None:
    with service(says({"metadata": {}, "items": None})) as web:
        assert make(tmp_path, web.url).application_service_list()["items"] == []
    assert len(web.asked) == 1


@pytest.mark.parametrize(
    ("method", "path"),
    [
        ("api_delete", "/api/v1/applications/shop/operation"),
        ("api_delete", "/api/v1/applications/shop/%72esource"),
        ("api_get", "/api/v1/stream/applications"),
        ("api_get", "/api/v1/%73tream/applicationsets"),
        ("api_head", "/api/v1//stream/applications/shop/resource-tree"),
    ],
)
def test_a_raw_call_that_is_refused(tmp_path: Path, method: str, path: str) -> None:
    with service(says({})) as web:
        driver = make(tmp_path, web.url)
        with pytest.raises(DriverError) as error:
            driver.precheck(method, {"path": path, "params": None})
    assert error.value.data == {"sent": False} and web.asked == []


def test_a_log_is_never_followed(tmp_path: Path) -> None:
    with service(says({})) as web:
        driver = make(tmp_path, web.url)
        with pytest.raises(DriverError, match="follow"):
            driver.application_service_pod_logs("shop", "pod", follow=True)
        with pytest.raises(DriverError, match="follow"):
            driver.api_get("/api/v1/applications/shop/logs", {"follow": "true"})
    assert web.asked == []


def test_a_log_is_one_object_for_each_line(tmp_path: Path) -> None:
    lines = '{"result":{"content":"one"}}\n{"result":{"last":true}}\n'
    with service(says(lines)) as web:
        found = make(tmp_path, web.url).application_service_pod_logs("shop", "pod")
    assert found == [{"content": "one"}, {"last": True}]


def test_the_secrets_of_an_answer_are_masked(tmp_path: Path) -> None:
    made = {"token": "made-token-1234"}
    cluster = {
        "items": [
            {
                "config": {
                    "bearerToken": "bearer-9876",
                    "password": "pass-5555",
                    "tlsClientConfig": {"keyData": "a2V5LTQzMjE="},
                }
            }
        ]
    }
    with service(says(made)) as web:
        driver = make(tmp_path, web.url)
        assert driver.account_service_create_token("ci", {}) == made
        assert "made-token-1234" not in driver._clean("said made-token-1234")
    with service(says(cluster)) as web:
        driver = make(tmp_path, web.url)
        driver.cluster_service_list()
    for secret in ("bearer-9876", "pass-5555", "a2V5LTQzMjE="):
        assert secret not in driver._clean(f"said {secret}")


@pytest.mark.parametrize("name", ["application_service_get", "application_service_sync"])
def test_a_page_to_sign_in_is_no_success(tmp_path: Path, name: str) -> None:
    given: tuple[Any, ...] = ("shop",) if "get" in name else ("shop", {})
    web_page = says("<html>sign in</html>", kind="text/html")
    with service(web_page) as web, pytest.raises(DriverError) as error:
        getattr(make(tmp_path, web.url), name)(*given)
    assert error.value.kind == "auth" and "sent" not in error.value.data


def test_no_error_shows_the_token(tmp_path: Path) -> None:
    answer = says({"message": f"bad: {TOKEN}."}, 403)
    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).application_service_get("shop")
    assert error.value.kind == "auth" and TOKEN not in str(error.value)


@pytest.mark.parametrize("way", WAYS)
def test_what_a_failure_says(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, way: str) -> None:
    with broken(way, monkeypatch) as settings:
        given = {"timeout": 1.0, **settings}
        driver = make(tmp_path, given.pop("base_url"), **given)
        assert outcome(lambda: driver.application_service_get("shop")) == WAYS[way]


@pytest.mark.parametrize(
    ("name", "given"),
    [
        ("application_service_delete", ("shop",)),
        ("application_service_sync", ("shop", {})),
        ("application_service_terminate_operation", ("shop",)),
        ("api_delete", ("/api/v1/applications/shop",)),
        ("api_post", ("/api/v1/applications/shop/sync",)),
    ],
)
def test_every_change_says_that_it_is_json(tmp_path: Path, name: str, given: Any) -> None:
    with service(says({})) as web:
        getattr(make(tmp_path, web.url), name)(*given)
    assert web.asked[0].headers["content-type"] == "application/json"


def test_a_short_value_and_what_others_wrote_are_no_secret(tmp_path: Path) -> None:
    app = {"spec": {"source": {"helm": {"valuesObject": {"password": "not-a-secret-of-argo"}}}}}
    events = {"items": [{"token": "word-in-an-event"}]}
    with service(says(app)) as web:
        driver = make(tmp_path, web.url)
        driver.application_service_get("shop")
    assert driver._clean("not-a-secret-of-argo") == "not-a-secret-of-argo"
    with service(says(events)) as web:
        driver = make(tmp_path, web.url)
        driver.api_get("/api/v1/projects/p/events")
    assert driver._clean("word-in-an-event") == "word-in-an-event"
    with service(
        says({"items": [{"password": "error", "gcpServiceAccountKey": "gcp-key-123"}]})
    ) as web:
        driver = make(tmp_path, web.url)
        driver.repository_service_list_repositories()
    assert driver._clean("error") == "error"
    assert "gcp-key-123" not in driver._clean("said gcp-key-123")


def test_an_application_with_the_name_logs_is_no_log(tmp_path: Path) -> None:
    with service(says({"metadata": {"name": "logs"}})) as web:
        found = make(tmp_path, web.url).application_service_get("logs")
    assert found == {"metadata": {"name": "logs"}}


def test_a_line_of_a_log_may_hold_a_separator_of_unicode(tmp_path: Path) -> None:
    line = json.dumps({"result": {"content": "a\u2028b"}}, ensure_ascii=False) + "\n"
    with service(says(line)) as web:
        found = make(tmp_path, web.url).application_service_pod_logs("shop", "pod")
    assert found == [{"content": "a\u2028b"}]


@pytest.mark.parametrize(
    ("name", "given"),
    [
        ("repository_service_get", ("https://github.com/acme/events",)),
        ("cluster_service_get", ("events",)),
    ],
)
def test_a_name_that_is_events_hides_no_secret(tmp_path: Path, name: str, given: Any) -> None:
    with service(says({"password": "pass-of-events"})) as web:
        driver = make(tmp_path, web.url)
        getattr(driver, name)(*given)
    assert "pass-of-events" not in driver._clean("said pass-of-events")


def test_a_log_that_fails_with_a_very_long_word(tmp_path: Path) -> None:
    line = json.dumps({"error": {"message": "x" * 4100}})
    with service(says(line)) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).application_service_pod_logs("shop", "pod")
    assert error.value.message.endswith(
        ": (an answer of 4100 characters without a space to cut it at, not shown)"
    )
