"""The `http` driver against a server on this machine: requests, hosts, the token, the flags."""

from __future__ import annotations

import base64
import json
from pathlib import Path
from typing import Any

import pytest
from failures import WAYS, Outcome, broken, outcome
from pets import Answer, Reply, service
from skein import Driver
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test, fake

from skein_drivers_http import Http, HttpApi
from skein_drivers_openapi import flags

FIXTURE = Path(__file__).parents[1] / "fixtures" / "http.yaml"
TOKEN = "token-of-the-test"

# contract_suite returns a test class; pytest collects it by its name.
TestFakeHttp = contract_suite(Http, lambda: fake(Http, from_yaml=FIXTURE))


def make(root: Path, url: str, **settings: Any) -> HttpApi:
    environ = {"SKEIN_DRIVERS__HTTP__TOKEN": TOKEN}
    given = {"base_url": url, **settings}
    return driver_for_test(HttpApi, root=root, settings=given, environ=environ)


def always(status: int = 200, body: Any = None, **headers: str) -> Answer:
    found = {"Content-Type": "application/json"} | headers
    return lambda asked: Reply(status, json.dumps(body), found)


def other(url: str) -> str:
    """The same server under another name, so another host for the driver."""
    return url.replace("127.0.0.1", "localhost")


# ---- the flags ----------------------------------------------------------------------------


def test_the_flag_of_every_capability() -> None:
    # A wrong flag makes the core repeat a call that must not be repeated.
    assert flags(Http) == {
        "get": "read_only",
        "head": "read_only",
        "put": "idempotent",
        "delete": "idempotent",
        "post": "",
        "patch": "",
    }


def test_only_a_method_that_is_safe_to_repeat_is_repeated(tmp_path: Path) -> None:
    twice, once = ("get", "head", "put", "delete"), ("post", "patch")
    for method, times in [(name, 2) for name in twice] + [(name, 1) for name in once]:
        with service(always(503, None, **{"Retry-After": "0"})) as web:
            http = make(tmp_path, web.url)
            http.call_retries = 2
            with pytest.raises(DriverError):
                getattr(http, method)("/x")
        assert (method, len(web.asked)) == (method, times)


# ---- the request --------------------------------------------------------------------------


def test_every_method_sends_its_request(tmp_path: Path) -> None:
    with service(always(body={"id": 7})) as web:
        http = make(tmp_path, web.url + "/v1/")
        assert http.get("/notes", {"tag": ["a", "b"], "none": None}) == {"id": 7}
        assert http.head("/notes")["status"] == 200
        assert http.put("/notes/7", body={"text": "x"}) == {"id": 7}
        assert http.delete("/notes/7") == {"id": 7}
        assert http.post("/notes", {"draft": True}, {"text": "x"}) == {"id": 7}
        assert http.patch("/notes/7", body={"text": "y"}) == {"id": 7}
    assert [asked.method for asked in web.asked] == [
        "GET",
        "HEAD",
        "PUT",
        "DELETE",
        "POST",
        "PATCH",
    ]
    assert (web.asked[0].path, web.asked[0].query) == ("/v1/notes", [("tag", "a"), ("tag", "b")])
    assert web.asked[4].query == [("draft", "true")]
    assert json.loads(web.asked[4].body) == {"text": "x"}
    assert web.asked[0].headers["user-agent"].startswith("skein-drivers-http/")


@pytest.mark.parametrize(
    ("auth", "header", "value"),
    [
        ("bearer", "authorization", f"Bearer {TOKEN}"),
        ("basic", "authorization", f"Basic {base64.b64encode(TOKEN.encode()).decode()}"),
        ("header:X-Key", "x-key", TOKEN),
    ],
)
def test_the_token_is_sent(tmp_path: Path, auth: str, header: str, value: str) -> None:
    with service(always()) as web:
        make(tmp_path, web.url, auth=auth).get("/x")
    assert web.asked[0].headers[header] == value


def test_a_status_is_an_error_with_its_kind(tmp_path: Path) -> None:
    answer = always(404, {"message": f"no such note for {TOKEN}"})
    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).get("/notes/9")
    assert (error.value.kind, error.value.data) == ("not_found", {"status": 404})
    assert "no such note for ***" in error.value.message


def test_api_picks_the_capability_of_the_method(tmp_path: Path) -> None:
    with service(always(body=1)) as web:
        http = make(tmp_path, web.url)
        assert http.api("GET", "/x", {"a": 1}) == 1
        assert http.api("post", "/x", body={"a": 1}) == 1
        with pytest.raises(DriverError) as error:
            http.api("TRACE", "/x")
    assert error.value.kind == "invalid_request"
    assert [asked.method for asked in web.asked] == ["GET", "POST"]


# ---- headers for one request, and the whole answer ----------------------------------------

EVERY = ("get", "head", "put", "delete", "post", "patch")


@pytest.mark.parametrize("method", EVERY)
def test_a_step_sends_headers_and_reads_the_whole_answer(tmp_path: Path, method: str) -> None:
    with service(always(201, {"id": 8}, Location="/notes/8")) as web:
        found = getattr(make(tmp_path, web.url), method)(
            "/notes", headers={"Prefer": "return=minimal", "X-None": None}, full=True
        )
    assert (found["status"], found["headers"]["location"]) == (201, "/notes/8")
    assert found["headers"]["content-type"] == "application/json"
    assert found["body"] == (None if method == "head" else {"id": 8})
    assert sorted(found) == ["body", "headers", "status"]
    [asked] = web.asked
    assert asked.headers["prefer"] == "return=minimal"
    assert asked.headers["authorization"] == f"Bearer {TOKEN}"
    assert "x-none" not in asked.headers


def test_a_whole_answer_without_a_body(tmp_path: Path) -> None:
    with service(lambda asked: Reply(204, "", {})) as web:
        http = make(tmp_path, web.url)
        found = http.delete("/notes/7", full=True)
        assert http.head("/notes/7").keys() == {"status", "headers"}  # without full, as before
    assert (found["status"], found["body"]) == (204, None)


def test_a_status_is_an_error_with_full_too(tmp_path: Path) -> None:
    with service(always(404)) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).get("/x", full=True)
    assert error.value.kind == "not_found"


def test_a_header_of_the_step_takes_the_place_of_one_the_driver_sends(tmp_path: Path) -> None:
    given = {"user-agent": "mine", "content-type": "application/merge-patch+json"}
    with service(always()) as web:
        make(tmp_path, web.url).patch("/x", body={"a": 1}, headers=given)
    [asked] = web.asked
    assert {name: asked.headers[name] for name in given} == given
    assert json.loads(asked.body) == {"a": 1}


@pytest.mark.parametrize(
    ("auth", "name"),
    [
        ("bearer", "Authorization"),
        ("bearer", "authorization"),
        ("basic", "AUTHORIZATION"),
        ("header:X-Key", "x-key"),
        # These say where the request goes and where it ends.
        ("bearer", "Host"),
        ("bearer", "content-length"),
        ("bearer", "Transfer-Encoding"),
        ("bearer", "Connection"),
    ],
)
def test_a_header_of_the_driver_cannot_be_replaced(tmp_path: Path, auth: str, name: str) -> None:
    with service(always()) as web:
        http = make(tmp_path, web.url, auth=auth)
        for method in EVERY:
            with pytest.raises(DriverError) as error:
                getattr(http, method)("/x", headers={name: "of-the-step"})
            assert (error.value.kind, error.value.data) == ("invalid_request", {"sent": False})
            assert name in error.value.message and "of-the-step" not in error.value.message
    assert web.asked == []


@pytest.mark.parametrize(
    ("name", "value"),
    [("X-A", "a\r\nX-B: b"), ("X-A: b\r\nX-B", "b"), ("", "a"), ("X A", "a"), ("X-A", "\u00e9")],
)
def test_a_header_that_is_none_is_refused(tmp_path: Path, name: str, value: str) -> None:
    with service(always()) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).post("/x", headers={name: value})
    assert (error.value.kind, error.value.data) == ("invalid_request", {"sent": False})
    assert web.asked == []


def test_the_headers_of_a_step_stay_on_the_host_of_the_request(tmp_path: Path) -> None:
    def answer(asked: Any) -> Reply:
        places = {"/a": "/x", "/x": f"{other(web.url)}/y"}
        if asked.path in places:
            return Reply(302, "", {"Location": places[asked.path]})
        return Reply(200, "1")

    with service(answer) as web:
        allowed = [other(web.url).removeprefix("http://")]
        http = make(tmp_path, web.url, allowed_hosts=allowed)
        assert http.get("/a", headers={"X-Mine": "1"}) == 1
    assert [("x-mine" in asked.headers) for asked in web.asked] == [True, True, False]


def test_api_takes_headers_and_full(tmp_path: Path) -> None:
    with service(always(202, 1)) as web:
        http = make(tmp_path, web.url)
        assert http.api("POST", "/x", body=1, headers={"X-A": "1"}, full=True)["status"] == 202
        assert http.api("GET", "/x", headers={"X-A": "2"}) == 1
    assert [asked.headers["x-a"] for asked in web.asked] == ["1", "2"]


def test_the_fake_takes_headers_and_full() -> None:
    whole = {"status": 201, "headers": {}, "body": {"id": 8}}
    http: Any = fake(Http, answers={"post": whole})
    assert http.post("/notes", body={}, headers={"Prefer": "x"}, full=True) == whole


# ---- the hosts ----------------------------------------------------------------------------


def test_a_request_to_another_host_is_refused_before_it_is_sent(tmp_path: Path) -> None:
    with service(always()) as web:
        http = make(tmp_path, web.url)
        for method in ("get", "head", "put", "delete", "post", "patch"):
            with pytest.raises(DriverError) as error:
                getattr(http, method)(f"{other(web.url)}/x")
            assert error.value.kind == "invalid_request"
            assert error.value.data == {"sent": False}
            assert "localhost" in error.value.message and "allowed_hosts" in error.value.message
    assert web.asked == []


def test_a_whole_address_on_the_host_of_base_url(tmp_path: Path) -> None:
    with service(always(body=1)) as web:
        assert make(tmp_path, web.url + "/v1").get(f"{web.url}/v2/x?page=2", {"size": 5}) == 1
    asked = web.asked[0]
    assert (asked.path, asked.query) == ("/v2/x", [("page", "2"), ("size", "5")])
    assert asked.headers["authorization"] == f"Bearer {TOKEN}"


def test_a_path_with_two_slashes_stays_on_the_host(tmp_path: Path) -> None:
    with service(always(body=1)) as web:
        assert make(tmp_path, web.url).get("//localhost/x") == 1
    assert web.asked[0].path == "/localhost/x"  # the server of the test joins the slashes


def test_an_allowed_host_is_asked_without_the_token(tmp_path: Path) -> None:
    with service(always(body=1)) as web:
        address = other(web.url)
        allowed = [address.removeprefix("http://")]
        http = make(tmp_path, web.url, allowed_hosts=allowed)
        assert http.get(f"{address}/x") == 1
        assert http.get("/y") == 1  # the host of base_url needs no entry
    assert [("authorization" in asked.headers) for asked in web.asked] == [False, True]


@pytest.mark.parametrize("entry", ["localhost", "localhost:1", "ocalhost", "host.localhost"])
def test_a_host_is_compared_whole_with_its_port(tmp_path: Path, entry: str) -> None:
    with service(always()) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url, allowed_hosts=[entry]).get(f"{other(web.url)}/x")
    assert error.value.data == {"sent": False}
    assert web.asked == []


def test_a_redirect_to_another_host_is_refused_before_it_is_followed(tmp_path: Path) -> None:
    def answer(asked: Any) -> Reply:
        target = f"{other(web.url)}/y" if asked.path == "/x" else "/x"
        return Reply(302, "", {"Location": target})

    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).get("/x")
    assert "localhost" in error.value.message
    # The first request did go out, so the error does not say that nothing was sent.
    assert "sent" not in error.value.data
    assert [asked.path for asked in web.asked] == ["/x"]


def test_a_redirect_to_an_allowed_host_goes_without_the_token(tmp_path: Path) -> None:
    def answer(asked: Any) -> Reply:
        if asked.path == "/x":
            return Reply(302, "", {"Location": f"{other(web.url)}/y"})
        return Reply(200, "1")

    with service(answer) as web:
        allowed = [other(web.url).removeprefix("http://")]
        assert make(tmp_path, web.url, allowed_hosts=allowed).get("/x") == 1
    assert "authorization" not in web.asked[1].headers


@pytest.mark.parametrize(
    "path",
    [
        "notes",
        "/a/../b",
        "ftp://127.0.0.1/x",
        "http://user:pw@127.0.0.1/x",
        "http:///x",
        "http://127.0.0.1/x#part",
        "",
    ],
)
def test_an_address_that_is_none_is_refused(tmp_path: Path, path: str) -> None:
    with service(always()) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).get(path)
    assert error.value.kind == "invalid_request"
    assert "pw" not in error.value.message
    assert web.asked == []


@pytest.mark.parametrize("entry", ["*.example.com", "https://a.example", "a.example/x", "", "a b"])
def test_an_entry_of_allowed_hosts_is_a_host(tmp_path: Path, entry: str) -> None:
    with pytest.raises(ValueError, match="allowed_hosts"):
        make(tmp_path, "https://api.example", allowed_hosts=[entry])


def test_the_fake_is_a_driver_of_the_contract() -> None:
    http = fake(Http, answers={"get": {"id": 1}})
    assert isinstance(http, Driver)
    assert http.get("/x") == {"id": 1}  # type: ignore[attr-defined]


def test_a_service_without_a_token(tmp_path: Path) -> None:
    with service(always(body={})) as web:
        given = {"base_url": web.url, "auth": "none"}
        driver = driver_for_test(HttpApi, root=tmp_path, settings=given, environ={})
        driver.get("/x")
        with pytest.raises(ValueError, match="needs a token"):  # forgotten, and not meant
            driver_for_test(HttpApi, root=tmp_path, settings={"base_url": web.url}, environ={})
    [asked] = web.asked
    assert "authorization" not in asked.headers


# ---- which failures say that nothing was sent --------------------------------------------


@pytest.mark.parametrize("way", WAYS)
def test_a_change_that_fails(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, way: str) -> None:
    with broken(way, monkeypatch) as settings:
        driver = make(tmp_path, settings.pop("base_url"), **settings)
        assert outcome(lambda: driver.post("/orders", body={})) == WAYS[way]


@pytest.mark.parametrize(
    ("call", "says"),
    [
        (lambda web: web.post("orders"), ("invalid_request", True)),
        (lambda web: web.post("ftp://example.com/orders"), ("invalid_request", True)),
        (lambda web: web.post("http://example.com/orders"), ("invalid_request", True)),
        (lambda web: web.post("/orders", headers={"Host": "x"}), ("invalid_request", True)),
        (lambda web: web.post("/orders", body={1}), ("invalid_request", True)),
        (lambda web: web.api("TRACE", "/orders"), ("invalid_request", True)),
        # The service got this request, so the error says nothing about it.
        (lambda web: web.post("/orders"), ("unavailable", False)),
    ],
)
def test_a_request_that_is_refused(tmp_path: Path, call: Any, says: Outcome) -> None:
    answer = Reply(body="<html>")  # it says that this is JSON
    with service(lambda asked: answer) as web:
        assert outcome(lambda: call(make(tmp_path, web.url))) == says
        assert bool(web.asked) != says[1]


def test_over_a_unix_socket_no_other_host_is_reached(tmp_path: Path) -> None:
    http = driver_for_test(
        HttpApi,
        root=tmp_path,
        settings={
            "base_url": "unix:///tmp/nothing-here/s",
            "auth": "none",
            "allowed_hosts": ["files.example.com"],
        },
    )
    for address in ("/x", "http://localhost/x"):
        with pytest.raises(DriverError) as error:
            http.get(address)
        assert error.value.kind == "unavailable" and "/tmp/nothing-here/s" in str(error.value)
    with pytest.raises(DriverError) as error:
        http.get("https://files.example.com/x")
    assert error.value.data == {"sent": False} and "socket" in str(error.value)


@pytest.mark.parametrize("method", ["GET", "head"])
def test_api_takes_no_body_for_a_method_that_has_none(tmp_path: Path, method: str) -> None:
    with service(always()) as web, pytest.raises(DriverError, match="body") as error:
        make(tmp_path, web.url).api(method, "/x", body={"a": 1})
    assert (error.value.kind, error.value.data) == ("invalid_request", {"sent": False})
    assert web.asked == []


def test_a_redirect_to_a_refused_host_of_a_very_long_name(tmp_path: Path) -> None:
    moved = always(302, Location=f"http://{'x' * 4100}/y")
    with service(moved) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).get("/x")
    assert error.value.message.startswith("GET /x: redirected, but (an answer of ")
    assert error.value.message.endswith(" characters without a space to cut it at, not shown)")
    assert error.value.kind == "invalid_request"
