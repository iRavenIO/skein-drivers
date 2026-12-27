"""What `SentryApi` adds to the generated part, against a server on this machine."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import pytest
from pets import Asked, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_sentry import Sentry, SentryApi

TOKEN = "token-of-the-test"


def make(root: Path, url: str, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__SENTRY__TOKEN": TOKEN}
    return driver_for_test(
        SentryApi, root=root, settings={"base_url": url, **settings}, environ=environ
    )


def linked(pages: int) -> Any:
    """As Sentry: a next link on every page, which on the last one says `results="false"`."""

    def answer(asked: Asked) -> Reply:
        page = int(dict(asked.query).get("cursor", "1"))
        more = "true" if page < pages else "false"
        link = f'<{asked.path}?cursor={page + 1}>; rel="next"; results="{more}"; cursor="{page}"'
        found = {"Content-Type": "application/json", "Link": link}
        return Reply(200, json.dumps([{"id": str(page)}]), found)

    return answer


def test_the_server_is_the_region_us(tmp_path: Path) -> None:
    driver = driver_for_test(SentryApi, root=tmp_path, settings={"auth": "none"}, environ={})
    assert driver.config.base_url == "https://us.sentry.io/api/0"


def test_every_page_and_not_one_too_many(tmp_path: Path) -> None:
    with service(linked(2)) as web:
        found = make(tmp_path, web.url).list_organization_issues("my-org")
    assert [one["id"] for one in found] == ["1", "2"]
    first, _ = web.asked
    assert first.path == "/organizations/my-org/issues/"
    assert first.headers["authorization"] == f"Bearer {TOKEN}"


def test_a_cursor_of_the_caller_is_one_request(tmp_path: Path) -> None:
    with service(linked(3)) as web:
        make(tmp_path, web.url).list_organization_issues("my-org", cursor="1")
    assert len(web.asked) == 1


def test_an_issue_is_resolved(tmp_path: Path) -> None:
    with service(lambda asked: Reply(200, "{}")) as web:
        make(tmp_path, web.url).update_organization_issue("my-org", "7", {"status": "resolved"})
    (asked,) = web.asked
    assert (asked.method, asked.path) == ("PUT", "/organizations/my-org/issues/7/")


def test_a_change_of_many_issues_is_not_repeated() -> None:
    unsafe = {name for name, row in Sentry.operations.items() if row.get("unsafe")}
    assert {"update_organization_issues", "delete_organization_issues"} <= unsafe


def test_a_secret_of_an_answer_is_told_to_the_core(tmp_path: Path) -> None:
    said = json.dumps({"secret": "secret-of-a-key", "dsn": {"secret": "https://a:b@example.com/1"}})
    with service(lambda asked: Reply(200, said)) as web:
        driver = make(tmp_path, web.url)
        driver.get_project_key("o", "p", "k")
    assert "secret-of-a-key" in driver._made


def test_a_downloaded_file_is_no_page(tmp_path: Path) -> None:
    content = "[1, 2]"
    with service(lambda asked: Reply(200, content)) as web:
        driver = make(tmp_path, web.url)
        found = driver.get_project_event_attachment("o", "p", "e", "a", download=True)
    assert found == content


def test_a_next_address_that_is_none_keeps_the_token_out(tmp_path: Path) -> None:
    link = {"Content-Type": "application/json", "Link": '<http://x:abc/>; rel="next"'}
    with service(lambda asked: Reply(200, "[1]", link)) as web, pytest.raises(DriverError) as e:
        make(tmp_path, web.url).list_organization_issues("o")
    assert TOKEN not in str(e.value) and "sent" not in e.value.data


def test_the_raw_call_of_every_marked_operation_is_refused(tmp_path: Path) -> None:
    marked = [row for row in Sentry.operations.values() if row.get("unsafe")]
    with service(lambda asked: Reply(200, "{}")) as web:
        driver = make(tmp_path, web.url)
        for row in marked:
            raw = getattr(driver, f"api_{row['method'].lower()}")
            with pytest.raises(DriverError, match="not safe to repeat"):
                raw(re.sub(r"\{[^}]*\}", "7", row["path"]))
    assert marked and web.asked == []


def test_a_redirect_to_a_login_page_is_auth(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        if asked.path == "/auth/login/":
            return Reply(200, "<html></html>", {"Content-Type": "text/html"})
        return Reply(302, "", {"Location": "/auth/login/"})

    with service(answer) as web, pytest.raises(DriverError) as found:
        make(tmp_path, web.url).api_get("/x")
    assert found.value.kind == "auth"


def test_the_words_of_an_event_are_no_secrets(tmp_path: Path) -> None:
    said = json.dumps({"vars": {"token": "None", "password": "a-long-word-of-an-outsider"}})
    with service(lambda asked: Reply(200, said)) as web:
        driver = make(tmp_path, web.url)
        driver.get_project_event("o", "p", "e")
    assert not driver._made
