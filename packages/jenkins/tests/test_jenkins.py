"""The `jenkins` driver: the contract suite over the fake, the flags, and requests and errors
against a server on this machine."""

from __future__ import annotations

import base64
import functools
import json
import logging
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl

import pytest
from failures import WAYS, broken, outcome
from pets import Answer, Asked, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test

from skein_drivers_jenkins import Jenkins, JenkinsApi, ScriptedJenkins
from skein_drivers_openapi import flags

TOKEN = "11aa22bb-token-of-the-test"
PAIR = base64.b64encode(f"mia:{TOKEN}".encode()).decode()
JSON = {"Content-Type": "application/json; charset=utf-8"}
SAMPLES: dict[str, dict[str, Any]] = {
    "api_get": {"path": "/api/json"},
    "api_head": {"path": "/api/json"},
    "api_download": {"path": "/api/json", "to": "out"},
    "api_post": {"path": "/job/app/disable"},
    "job": {"path": "team/app"},
}

TestJenkins = contract_suite(
    Jenkins, functools.cache(lambda: ScriptedJenkins(empty=True)), samples=SAMPLES
)


def make(root: Path, url: str, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__JENKINS__TOKEN": TOKEN}
    given = {"base_url": url, "user": "mia", **settings}
    return driver_for_test(JenkinsApi, root=root, settings=given, environ=environ)


def says(body: Any = None, status: int = 200, **headers: str) -> Answer:
    text = body if isinstance(body, str) else json.dumps(body)
    kind = {"Content-Type": "text/plain;charset=utf-8"} if isinstance(body, str) else JSON
    found = kind | {name.replace("_", "-"): value for name, value in headers.items()}
    return lambda asked: Reply(status, "" if body is None else text, found)


def test_the_flag_of_every_capability() -> None:
    assert flags(Jenkins) == {
        "job": "read_only",
        "build": "read_only",
        "build_log": "read_only",
        "queue_item": "read_only",
        "start": "",
        "stop": "",
        "api_get": "read_only",
        "api_head": "read_only",
        "api_download": "idempotent",
        "api_post": "",
    }


def test_the_user_and_the_token_log_in(tmp_path: Path) -> None:
    with service(says({"number": 7})) as web:
        assert make(tmp_path, web.url).build("app", 7) == {"number": 7}
        assert web.asked[0].headers["authorization"] == f"Basic {PAIR}"


@pytest.mark.parametrize(
    ("given", "sent"),
    [
        ("app", "/job/app"),
        ("team/app/main", "/job/team/job/app/job/main"),
        ("my app/feature%2Fx", "/job/my%20app/job/feature%252Fx"),
    ],
)
def test_a_job_in_folders(tmp_path: Path, given: str, sent: str) -> None:
    with service(says({})) as web:
        make(tmp_path, web.url).job(given)
        assert web.asked[0].path == f"{sent}/api/json"


@pytest.mark.parametrize("path", ["", "/app", "app/", "a//b", "a/./b", "a/../b", "..", "."])
def test_a_job_path_that_is_none(tmp_path: Path, path: str) -> None:
    with service(says({})) as web:
        for driver in (make(tmp_path, web.url), ScriptedJenkins(empty=True)):
            with pytest.raises(DriverError) as checked:
                driver.precheck("job", {"path": path})
            with pytest.raises(DriverError) as error:
                driver.job(path)
            assert checked.value.data == error.value.data == {"sent": False}
        assert web.asked == []


def test_a_job_has_its_last_builds(tmp_path: Path) -> None:
    with service(says({"name": "app"})) as web:
        make(tmp_path, web.url, builds=3).job("app")
        (tree,) = dict(web.asked[0].query).values()
        assert "builds[" in tree and "{0,3}" in tree


def test_a_queue_item(tmp_path: Path) -> None:
    with service(says({"executable": {"number": 5}})) as web:
        assert make(tmp_path, web.url).queue_item(25)["executable"]["number"] == 5
        assert web.asked[0].path == "/queue/item/25/api/json"


@pytest.mark.parametrize(
    ("parameters", "path", "form"),
    [
        (None, "/job/team/job/app/build", {}),
        (
            {"BRANCH": "main", "DRY": True},
            "/job/team/job/app/buildWithParameters",
            {"BRANCH": "main", "DRY": "true"},
        ),
    ],
)
def test_a_start_gives_the_id_of_the_queue_item(
    tmp_path: Path, parameters: Any, path: str, form: dict[str, str]
) -> None:
    def answer(asked: Asked) -> Reply:
        return Reply(201, "", {"Location": "http://jenkins.example/queue/item/25/"})

    with service(answer) as web:
        found = make(tmp_path, web.url).start("team/app", parameters)
        assert found == {"queue_id": 25, "url": "http://jenkins.example/queue/item/25/"}
        (asked,) = web.asked
        assert (asked.method, asked.path) == ("POST", path)
        assert dict(parse_qsl(asked.body.decode())) == form


def test_a_start_without_a_location(tmp_path: Path) -> None:
    with service(says(None, 201)) as web:
        assert make(tmp_path, web.url).start("app") == {"queue_id": None, "url": None}


def test_a_redirect_after_a_post_is_done(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        return Reply(302, "", {"Location": "/job/app/7/"})

    with service(answer) as web:
        jenkins = make(tmp_path, web.url)
        assert jenkins.stop("app", 7) is None
        assert jenkins.api_post("/job/app/disable") is None
        assert [asked.path for asked in web.asked] == ["/job/app/7/stop", "/job/app/disable"]


def test_a_redirect_to_another_host_is_not_done(tmp_path: Path) -> None:
    with service(says({})) as other:

        def answer(asked: Asked) -> Reply:
            return Reply(302, "", {"Location": f"{other.url}/login"})

        with service(answer) as web, pytest.raises(DriverError):
            make(tmp_path, web.url).stop("app", 7)
        assert other.asked == []


def test_a_redirect_of_a_get_takes_no_token_along(tmp_path: Path) -> None:
    with service(says({"ok": 1})) as other:

        def answer(asked: Asked) -> Reply:
            return Reply(302, "", {"Location": f"{other.url}/x"})

        with service(answer) as web:
            make(tmp_path, web.url).job("app")
        assert "authorization" not in other.asked[0].headers


def test_the_log_is_cut_at_a_setting(tmp_path: Path) -> None:
    with service(says("first\nsecond\nlast\n")) as web:
        jenkins = make(tmp_path, web.url, max_log=5)
        assert jenkins.build_log("app", 7) == {"text": "last\n", "size": 18, "truncated": True}
        assert web.asked[0].path == "/job/app/7/consoleText"
    (record,) = [r for r in jenkins.log.records if r["level"] == "warning"]
    assert "max_log" in record["message"]


def test_a_log_above_the_limit_of_an_answer_gives_its_end(tmp_path: Path) -> None:
    log = "line\n" * 500_000 + "last\n"  # 2.5 MB
    with service(says(log)) as web:
        jenkins = make(tmp_path, web.url, max_log=10, max_answer_mb=1)
        found = jenkins.build_log("app", 7)
    assert found == {"text": "line\nlast\n", "size": len(log), "truncated": True}


def test_api_download_has_the_rules_of_api_get(tmp_path: Path) -> None:
    with service(says("ok")) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).api_download("/job/app/build", "out")
    assert error.value.data["sent"] is False and web.asked == []


def test_a_whole_log(tmp_path: Path) -> None:
    with service(says("ok\n")) as web:
        found = make(tmp_path, web.url).build_log("app", 7)
        assert found == {"text": "ok\n", "size": 3, "truncated": False}


@pytest.mark.parametrize(
    "path",
    [
        "/api/json",
        "/job/app/api/json",
        "/job/build/api/xml",
        "/job/app/7/consoleText",
        "/job/app/7/logText/progressiveText",
        "/job/app/config.xml",
        "/job/app/7/artifact/dist/build.sh",
        "/computer/api/json",
    ],
)
def test_a_path_that_only_reads(tmp_path: Path, path: str) -> None:
    with service(says({})) as web:
        jenkins = make(tmp_path, web.url)
        jenkins.precheck("api_get", {"path": path, "params": None})
        jenkins.api_get(path)
        assert web.asked[0].path == path


@pytest.mark.parametrize(
    ("path", "params"),
    [
        ("/job/app/build", None),
        ("/job/job/build/api/json", None),
        ("/job/view/build/api/json", None),
        ("/job/app/build", {"token": "t"}),
        ("/job/app/buildWithParameters", None),
        ("/job/app/polling", None),
        ("/job/app/%62uild", None),
        ("/job/app/build;x/api/json", None),
        ("/job/app/build/api/json", None),
        ("/git/notifyCommit", {"url": "x"}),
        ("/buildByToken/build", None),
        ("/generic-webhook-trigger/invoke", None),
        ("/logout", None),
        ("/safeRestart", None),
        ("/job/app", None),
        ("/job/app/api/json", {"token": "t"}),
        ("/job/app/api/json", {"TOKEN": "t"}),
        ("/job/a%2Fbuild/api/json", None),
        ("/x/../job/app/api/json", None),
        ("/job/app/api/json?token=t", None),
    ],
)
def test_a_path_that_may_change_something_is_refused(
    tmp_path: Path, path: str, params: Any
) -> None:
    with service(says({})) as web:
        for driver in (make(tmp_path, web.url), ScriptedJenkins(empty=True)):
            for name in ("api_get", "api_head"):
                with pytest.raises(DriverError) as error:
                    driver.precheck(name, {"path": path, "params": params})
                assert error.value.data == {"sent": False}
        assert web.asked == []


def test_the_body_of_a_post(tmp_path: Path) -> None:
    with service(says(None, 200)) as web:
        jenkins = make(tmp_path, web.url)
        jenkins.api_post("/createItem", {"name": "x"}, "<project/>")
        jenkins.api_post("/job/x/submit", None, {"a": "1"})
        first, second = web.asked
        assert first.headers["content-type"] == "application/xml"
        assert (first.body, dict(first.query)) == (b"<project/>", {"name": "x"})
        assert second.body == b"a=1"


@pytest.mark.parametrize(
    ("status", "kind"),
    [
        (401, "auth"),
        (403, "auth"),
        (404, "not_found"),
        (400, "invalid_request"),
        (500, "unavailable"),
    ],
)
def test_an_error(tmp_path: Path, status: int, kind: str) -> None:
    with service(says("<html>no</html>", status)) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).job("app")
    assert (error.value.kind, error.value.data) == (kind, {"status": status})


@pytest.mark.parametrize("way", WAYS)
def test_a_connection_that_fails(tmp_path: Path, way: str, monkeypatch: pytest.MonkeyPatch) -> None:
    with broken(way, monkeypatch) as settings:
        jenkins = make(tmp_path, settings.pop("base_url"), **settings)
        assert outcome(lambda: jenkins.start("app")) == WAYS[way]


def test_the_token_is_in_no_message_and_no_log(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.DEBUG)
    with service(says(f"bad {TOKEN} and {PAIR}", 401)) as web:
        jenkins = make(tmp_path, web.url)
        with pytest.raises(DriverError) as error:
            jenkins.job("app")
    held = f"{error.value} {jenkins.log.records} {caplog.text}"
    assert TOKEN not in held and PAIR not in held


@pytest.mark.parametrize(
    "settings", [{"user": ""}, {"user": "a:b"}, {"base_url": "ftp://x"}, {"builds": 0}]
)
def test_settings_that_are_refused(tmp_path: Path, settings: dict[str, Any]) -> None:
    with pytest.raises(ValueError):
        make(tmp_path, "http://jenkins.example", **settings)


def test_the_token_is_needed(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="(?i)token"):
        driver_for_test(
            JenkinsApi,
            root=tmp_path,
            settings={"base_url": "http://x", "user": "mia"},
            environ={},
        )


def redirects(status: int, place: str) -> Answer:
    return lambda asked: Reply(status, "", {"Location": place})


@pytest.mark.parametrize("status", [302, 303])
@pytest.mark.parametrize("place", [".", "/job/app/", "/job/login/"])
def test_a_start_that_is_redirected_without_a_queue_item_is_an_error(
    tmp_path: Path, status: int, place: str
) -> None:
    with service(redirects(status, place)) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).start("app")
    assert error.value.kind == "invalid_request"
    assert "queue item" in str(error.value)
    assert "sent" not in error.value.data


def test_a_start_that_is_redirected_to_its_queue_item(tmp_path: Path) -> None:
    with service(redirects(302, "/queue/item/9/")) as web:
        assert make(tmp_path, web.url).start("app")["queue_id"] == 9


@pytest.mark.parametrize(
    "place",
    [
        "/login?from=%2Fjob%2Fapp",
        "/jenkins/login",
        "https://sso.example/securityRealm/commenceLogin",
    ],
)
@pytest.mark.parametrize(
    "call",
    [
        lambda jenkins: jenkins.start("app"),
        lambda jenkins: jenkins.stop("app", 1),
        lambda jenkins: jenkins.api_post("/job/app/disable"),
        lambda jenkins: jenkins.job("app"),
    ],
)
def test_a_redirect_to_a_login_page_is_an_auth_error(tmp_path: Path, place: str, call: Any) -> None:
    with service(redirects(302, place)) as web, pytest.raises(DriverError) as error:
        call(make(tmp_path, web.url))
    assert len(web.asked) == 1
    assert error.value.kind == "auth"
    assert "sent" not in error.value.data


def test_a_job_named_login_is_no_login_page(tmp_path: Path) -> None:
    with service(redirects(302, "/job/login/")) as web:
        assert make(tmp_path, web.url).api_post("/job/login/disable") is None


@pytest.mark.parametrize("name", ["stop", "api_post", "start", "job"])
def test_a_redirect_to_no_address(tmp_path: Path, name: str) -> None:
    given = {"stop": ("app", 1), "api_post": ("/x",), "start": ("app",), "job": ("app",)}
    with service(redirects(302, "http://x:abc/")) as web, pytest.raises(DriverError) as error:
        getattr(make(tmp_path, web.url), name)(*given[name])
    assert "sent" not in error.value.data
