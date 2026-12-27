"""What `GiteaApi` adds to the generated part, against a server on this machine."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import pytest
from pets import Asked, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_gitea import Gitea, GiteaApi

TOKEN = "token-of-the-test"
DATA = Path(__file__).parent / "data" / "forgejo_first_steps.json"


def make(root: Path, url: str, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__GITEA__TOKEN": TOKEN}
    return driver_for_test(
        GiteaApi, root=root, settings={"base_url": url, **settings}, environ=environ
    )


def answers(*bodies: Any) -> Any:
    left = list(bodies)
    return lambda asked: Reply(200, json.dumps(left.pop(0)), {"Content-Type": "application/json"})


def test_a_server_must_be_named(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="base_url"):
        driver_for_test(GiteaApi, root=tmp_path, settings={}, environ={})


def test_who_asks_and_where(tmp_path: Path) -> None:
    with service(answers({"id": 1})) as web:
        make(tmp_path, web.url + "/api/v1").repo_get_pull_request("a", "b", 1)
    (asked,) = web.asked
    assert (asked.method, asked.path) == ("GET", "/api/v1/repos/a/b/pulls/1")
    assert asked.headers["authorization"] == f"Bearer {TOKEN}"


def test_pages_have_numbers_and_the_server_caps_them(tmp_path: Path) -> None:
    with service(answers([{"id": 1}, {"id": 2}], [{"id": 3}])) as web:
        found = make(tmp_path, web.url).repo_list_pull_requests("a", "b")
    assert [entry["id"] for entry in found] == [1, 2, 3]
    first, second = web.asked
    assert ("page", "1") in first.query and ("limit", "50") in first.query
    assert ("page", "2") in second.query


def test_a_page_that_the_caller_names_is_one_request(tmp_path: Path) -> None:
    with service(answers([{"id": 1}])) as web:
        make(tmp_path, web.url).repo_list_pull_requests("a", "b", page=3)
    assert len(web.asked) == 1


@pytest.mark.parametrize(("name", "where"), sorted(json.loads(DATA.read_bytes()).items()))
def test_a_first_step_is_the_same_on_forgejo(name: str, where: list[str]) -> None:
    operation = Gitea.operations[name]
    assert [operation["method"], operation["path"]] == where


def test_a_secret_of_an_answer_is_told_to_the_core(tmp_path: Path) -> None:
    said = json.dumps({"id": 1, "sha1": "sha1-of-a-new-token", "token_last_eight": "w-token1"})
    with service(lambda asked: Reply(200, said)) as web:
        driver = make(tmp_path, web.url)
        driver.user_create_token("mia", {})
    assert "sha1-of-a-new-token" in driver._made


def test_a_hash_of_a_file_is_no_secret(tmp_path: Path) -> None:
    said = json.dumps([{"name": "a", "sha1": "hash-of-a-file"}])
    with service(lambda asked: Reply(200, said)) as web:
        driver = make(tmp_path, web.url)
        driver.list_package_files("o", "generic", "n", "1")
    assert "hash-of-a-file" not in driver._made


@pytest.mark.parametrize("kind", ["application/json", "text/plain"])
def test_the_content_of_a_file_is_no_page(tmp_path: Path, kind: str) -> None:
    content = "[1, 2]"
    with service(lambda asked: Reply(200, content, {"Content-Type": kind})) as web:
        assert make(tmp_path, web.url).repo_get_raw_file("a", "b", "x.json") == content
    assert len(web.asked) == 1 and web.asked[0].query == []


def test_the_raw_call_of_every_marked_operation_is_refused(tmp_path: Path) -> None:
    marked = [row for row in Gitea.operations.values() if row.get("unsafe")]
    with service(lambda asked: Reply(200, "{}")) as web:
        driver = make(tmp_path, web.url)
        for row in marked:
            raw = getattr(driver, f"api_{row['method'].lower()}")
            with pytest.raises(DriverError, match="not safe to repeat"):
                raw(re.sub(r"\{[^}]*\}", "7", row["path"]))
    assert marked and web.asked == []


def test_a_redirect_to_a_login_page_is_auth(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        if asked.path == "/user/login":
            return Reply(200, "<html></html>", {"Content-Type": "text/html"})
        return Reply(302, "", {"Location": "/user/login"})

    with service(answer) as web, pytest.raises(DriverError) as found:
        make(tmp_path, web.url).api_get("/x")
    assert found.value.kind == "auth"


def test_secrets_come_only_from_the_operations_that_give_them(tmp_path: Path) -> None:
    said = json.dumps({"token": "a-long-word-of-an-outsider"})
    with service(lambda asked: Reply(200, said)) as web:
        driver = make(tmp_path, web.url)
        driver.repo_get_contents("a", "b", "x.json")
    assert not driver._made
