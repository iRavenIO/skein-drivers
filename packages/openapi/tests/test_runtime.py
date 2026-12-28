"""The runtime: requests, auth, errors, paging and flags, against a server in the test."""

from __future__ import annotations

import base64
import json
import socket
import time
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any, cast

import pytest
from failures import WAYS, Outcome, broken, outcome
from pets import Answer, Asked, Pets, PetsApi, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test, run_flow

from skein_drivers_openapi import (
    CursorPaging,
    LinkPaging,
    NextPaging,
    OffsetPaging,
    OpenApiDriver,
    PagePaging,
    Paging,
    flags,
    graphql,
)
from skein_drivers_openapi.errors import without_secrets

TOKEN = "token-of-the-test"


def make(
    root: Path,
    url: str,
    cls: type[PetsApi] = PetsApi,
    token: str | None = TOKEN,
    environ: Mapping[str, str] | None = None,
    **settings: Any,
) -> PetsApi:
    found = {} if token is None else {"SKEIN_DRIVERS__PETS__TOKEN": token}
    environ = found | dict(environ or {})
    return driver_for_test(cls, root=root, settings={"base_url": url, **settings}, environ=environ)


def config(**given: Any) -> PetsApi.Config:
    return PetsApi.Config(**{"base_url": "https://pets.example", "token": "t", **given})


def always(status: int = 200, body: Any = None, **headers: str) -> Answer:
    found = {"Content-Type": "application/json"}
    found |= {name.replace("_", "-"): value for name, value in headers.items()}
    return lambda asked: Reply(status, json.dumps(body), found)


# ---- the request --------------------------------------------------------------------------


def test_an_operation_becomes_a_request(tmp_path: Path) -> None:
    with service(always(body={"id": 7})) as api:
        pets = make(tmp_path, api.url + "/v1/")
        assert pets.get_pet("a b/c?d") == {"id": 7}
        pets.list_pets(tags=["x", "y"], ids=[1, 2], where={"age": 3}, tame=True)
        pets.add_pet({"name": "Rex"}, trace="t1")
    get, listed, added = api.asked
    assert (get.method, get.path) == ("GET", "/v1/pets/a%20b%2Fc%3Fd")
    assert get.headers["user-agent"].startswith("skein-drivers-openapi/")
    assert listed.query == [
        ("tags", "x"),
        ("tags", "y"),
        ("ids", "1,2"),
        ("where[age]", "3"),
        ("tame", "true"),
    ]
    assert json.loads(added.body) == {"name": "Rex"}
    assert added.headers["content-type"] == "application/json"
    assert added.headers["x-trace"] == "t1"


@pytest.mark.parametrize("value", ["", ".", ".."])
def test_a_path_value_that_changes_the_address_is_refused(tmp_path: Path, value: str) -> None:
    with service(always()) as api, pytest.raises(DriverError) as error:
        make(tmp_path, api.url).get_pet(value)
    assert error.value.kind == "invalid_request"
    assert api.asked == []


def test_the_other_kinds_of_body(tmp_path: Path) -> None:
    with service(always()) as api:
        pets = make(tmp_path, api.url)
        pets.add_form({"a": "1", "b": "x y"})
        pets.add_photo({"title": "Rex", "file": ("rex.png", b"\x89PNG")})
        pets.add_file(b"\x00\x01")
    form, photo, data = api.asked
    assert form.body == b"a=1&b=x+y"
    assert photo.headers["content-type"].startswith("multipart/form-data; boundary=")
    assert b'filename="rex.png"' in photo.body and b"\x89PNG" in photo.body
    assert b'name="title"' in photo.body
    assert data.body == b"\x00\x01"
    assert data.headers["content-type"] == "application/octet-stream"


def test_an_operation_with_a_server_of_its_own() -> None:
    # Only when the binding uses the service's own address: the token of a server of one's
    # own never goes to the public service.
    own, public = PetsApi(), PetsApi()
    own.config = config(base_url="https://pets.internal")
    public.config = config(base_url="https://pets.example/")
    assert own._address("add_file", "/files") == "https://pets.internal/files"
    assert public._address("add_file", "/files") == "https://uploads.example/files"
    assert public._address("add_form", "/form") == "https://pets.example/form"


def test_a_body_that_is_not_json(tmp_path: Path) -> None:
    with service(always()) as api, pytest.raises(DriverError) as error:
        make(tmp_path, api.url).add_pet({"x": object()})
    assert error.value.kind == "invalid_request"


@pytest.mark.parametrize(
    ("kind", "body", "data"),
    [
        ("application/json", '{"a": 1}', {"a": 1}),
        ("application/hal+json; charset=utf-8", "[1]", [1]),
        ("text/plain; charset=utf-8", "gr\u00fcn", "gr\u00fcn"),
        ("application/zip", b"PK\x03", b"PK\x03"),
        ("application/json", "", None),
    ],
)
def test_the_answer_is_data(tmp_path: Path, kind: str, body: bytes | str, data: Any) -> None:
    with service(lambda asked: Reply(200, body, {"Content-Type": kind})) as api:
        assert make(tmp_path, api.url).get_pet("1") == data


def test_an_answer_that_is_not_the_json_it_says(tmp_path: Path) -> None:
    with service(lambda asked: Reply(200, "<html>")) as api, pytest.raises(DriverError) as error:
        make(tmp_path, api.url).get_pet("1")
    assert error.value.kind == "unavailable"


# ---- the raw call -------------------------------------------------------------------------


def test_the_raw_call(tmp_path: Path) -> None:
    with service(always(body={"ok": 1}, X_Total="3")) as api:
        pets = make(tmp_path, api.url)
        assert pets.api_get("/odd", {"q": ["a", "b"], "none": None}) == {"ok": 1}
        assert pets.api("post", "/odd", body={"n": 1}) == {"ok": 1}
        pets.api("PUT", "/odd", {"force": True}, [1])
        pets.api_patch("/odd", body={})
        pets.api_delete("/odd")
        head = pets.api_head("/odd")
    assert head["status"] == 200 and head["headers"]["x-total"] == "3"
    assert [a.method for a in api.asked] == ["GET", "POST", "PUT", "PATCH", "DELETE", "HEAD"]
    assert api.asked[0].query == [("q", "a"), ("q", "b")]
    assert api.asked[1].body == b'{"n":1}'
    assert api.asked[2].query == [("force", "true")]
    assert api.asked[3].body == b"{}"
    assert api.asked[4].body == b""


@pytest.mark.parametrize(
    "path", ["https://other.example/x", "x", "/a/../b", "/a?b=1", "/a#b", "/%2e%2E/b"]
)
def test_a_raw_path_that_is_refused(tmp_path: Path, path: str) -> None:
    with service(always()) as api, pytest.raises(DriverError) as error:
        make(tmp_path, api.url).api_get(path)
    assert error.value.kind == "invalid_request"
    assert api.asked == []


def test_a_method_that_api_does_not_know(tmp_path: Path) -> None:
    with pytest.raises(DriverError, match="GET, HEAD, PUT, DELETE, POST, PATCH") as error:
        make(tmp_path, "http://127.0.0.1:1").api("BREW", "/x")
    assert error.value.kind == "invalid_request"


# ---- auth ---------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("auth", "header", "value"),
    [
        ("bearer", "authorization", f"Bearer {TOKEN}"),
        ("basic", "authorization", "Basic " + base64.b64encode(TOKEN.encode()).decode()),
        ("header:PRIVATE-TOKEN", "private-token", TOKEN),
    ],
)
def test_auth(tmp_path: Path, auth: str, header: str, value: str) -> None:
    with service(always()) as api:
        make(tmp_path, api.url, auth=auth).get_pet("1")
    assert api.asked[0].headers[header] == value


def test_no_auth(tmp_path: Path) -> None:
    with service(always()) as api:
        make(tmp_path, api.url, auth="none").get_pet("1")
        make(tmp_path, api.url, token=None, auth="none").get_pet("1")
    for asked in api.asked:
        assert "authorization" not in asked.headers
        assert TOKEN not in str(asked.headers)


@pytest.mark.parametrize("auth", ["bearer", "basic", "header:X-Key"])
@pytest.mark.parametrize("token", [None, ""])
def test_a_token_that_is_missing_is_no_open_request(
    tmp_path: Path, auth: str, token: str | None
) -> None:
    with service(always()) as api, pytest.raises(ValueError, match="needs a token"):
        make(tmp_path, api.url, token=token, auth=auth).get_pet("1")
    assert api.asked == []


@pytest.mark.parametrize(
    "wrong",
    [
        {"auth": "digest"},
        {"auth": "header:"},
        {"auth": "header:a b"},
        {"base_url": "pets.example"},
        {"base_url": "https://pets.example?x=1"},
        {"base_url": "https://me:secret@pets.example"},
        {"timeout": 0},
        {"max_pages": 0},
        {"page_size": -1},
    ],
)
def test_settings_that_are_refused(wrong: dict[str, Any]) -> None:
    with pytest.raises(ValueError):
        config(**wrong)


def test_a_token_that_cannot_be_sent_is_not_shown(tmp_path: Path) -> None:
    with service(always()) as api, pytest.raises(DriverError) as error:
        make(tmp_path, api.url, token="bad\nvalue").get_pet("1")
    assert error.value.kind == "auth"
    assert "bad" not in error.value.message
    assert api.asked == []


# ---- errors -------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("status", "kind"),
    [
        (400, "invalid_request"),
        (401, "auth"),
        (403, "auth"),
        (404, "not_found"),
        (408, "timeout"),
        (409, "invalid_request"),
        (422, "invalid_request"),
        (429, "rate_limit"),
        (500, "unavailable"),
        (503, "unavailable"),
    ],
)
def test_the_kind_of_a_status(tmp_path: Path, status: int, kind: str) -> None:
    body = {"message": f"wrong: {TOKEN}"}
    with service(always(status, body)) as api, pytest.raises(DriverError) as error:
        make(tmp_path, api.url).get_pet("1")
    assert type(error.value) is DriverError
    assert error.value.kind == kind
    assert error.value.data == {"status": status}
    assert f"GET /pets/1: status {status}: wrong: ***" in error.value.message


@pytest.mark.parametrize(
    ("body", "message"),
    [
        ({"error": {"message": "m"}}, "m"),
        ({"error": "e", "error_description": "d"}, "d"),
        ({"errorMessages": ["a", "b"]}, "a; b"),
        ({"message": {"title": ["is missing"]}}, '{"title": ["is missing"]}'),
        (["odd"], '["odd"]'),
    ],
)
def test_the_message_of_an_error(tmp_path: Path, body: Any, message: str) -> None:
    with service(always(400, body)) as api, pytest.raises(DriverError) as error:
        make(tmp_path, api.url).get_pet("1")
    assert error.value.message.endswith(f"status 400: {message}")


@pytest.mark.parametrize(
    ("status", "headers", "kind", "low", "high"),
    [
        (429, {"Retry-After": "7"}, "rate_limit", 7, 7),
        (429, {"Retry-After": "Fri, 31 Dec 1999 23:59:59 GMT"}, "rate_limit", 0, 0),
        (503, {"Retry-After": "2"}, "unavailable", 2, 2),
        (403, {"Retry-After": "60"}, "rate_limit", 60, 60),
        (
            403,
            {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "1000000001"},
            "rate_limit",
            0,
            0,
        ),
        (429, {"RateLimit-Reset": "30"}, "rate_limit", 30, 30),
        (429, {"X-RateLimit-Reset": "2025-10-08T15:00:00Z"}, "rate_limit", 0, 0),
        (429, {"X-RateLimit-Reset": "2999-10-08T15:00:00Z"}, "rate_limit", 1e9, 1e11),
        (429, {"X-RateLimit-Reset": "2025-10-08T15:00"}, "rate_limit", 0, 0),
    ],
)
def test_the_wait_the_service_asks_for(
    tmp_path: Path, status: int, headers: dict[str, str], kind: str, low: float, high: float
) -> None:
    answer = Reply(status, "{}", headers)
    with service(lambda asked: answer) as api, pytest.raises(DriverError) as error:
        make(tmp_path, api.url).get_pet("1")
    assert error.value.kind == kind
    assert error.value.retry_after_s is not None
    assert low <= error.value.retry_after_s <= high


def test_a_wait_that_is_not_a_time_is_ignored(tmp_path: Path) -> None:
    with service(always(429, {}, Retry_After="soon")) as api, pytest.raises(DriverError) as error:
        make(tmp_path, api.url).get_pet("1")
    assert error.value.retry_after_s is None


def test_a_timeout(tmp_path: Path) -> None:
    with service(lambda asked: Reply(delay=5)) as api, pytest.raises(DriverError) as error:
        make(tmp_path, api.url, timeout=0.1).get_pet("1")
    assert error.value.kind == "timeout"
    assert "sent" not in error.value.data


def test_a_connection_that_was_never_made(tmp_path: Path) -> None:
    with socket.socket() as taken:
        taken.bind(("127.0.0.1", 0))
        port = taken.getsockname()[1]
    with pytest.raises(DriverError) as error:  # nobody listens on the port now
        make(tmp_path, f"http://127.0.0.1:{port}").add_pet({})
    assert error.value.kind == "unavailable"
    assert error.value.data == {"sent": False}


def test_a_connection_that_drops_after_the_request(tmp_path: Path) -> None:
    def drop(asked: Asked) -> Reply:
        raise ConnectionAbortedError

    with service(drop) as api, pytest.raises(DriverError) as error:
        make(tmp_path, api.url).add_pet({})
    assert error.value.kind == "unavailable"
    assert "sent" not in error.value.data


# ---- redirects ----------------------------------------------------------------------------


def test_a_redirect_to_another_host_does_not_get_the_token(tmp_path: Path) -> None:
    with service(always(body="file")) as other:
        moved = Reply(302, b"", {"Location": other.url + "/file"})
        with service(lambda asked: moved) as api:
            assert make(tmp_path, api.url, auth="header:X-Key").get_pet("1") == "file"
    assert api.asked[0].headers["x-key"] == TOKEN
    assert TOKEN not in str(other.asked[0].headers)


def test_a_redirect_on_the_same_host_and_one_without_end(tmp_path: Path) -> None:
    moved = Reply(301, b"", {"Location": "/pets/2"})
    with service(lambda asked: moved if asked.path == "/pets/1" else Reply()) as api:
        assert make(tmp_path, api.url).get_pet("1") == {}
    assert api.asked[1].headers["authorization"] == f"Bearer {TOKEN}"
    again = Reply(302, b"", {"Location": "/pets/1"})
    with service(lambda asked: again) as api, pytest.raises(DriverError, match="redirects"):
        make(tmp_path, api.url).get_pet("1")


def test_a_change_is_never_redirected(tmp_path: Path) -> None:
    moved = Reply(307, b"", {"Location": "/elsewhere"})
    with (
        service(lambda asked: moved) as api,
        pytest.raises(DriverError, match="/elsewhere") as error,
    ):
        make(tmp_path, api.url).add_pet({})
    assert error.value.kind == "invalid_request"
    assert len(api.asked) == 1


# ---- paging -------------------------------------------------------------------------------


class Linked(PetsApi):
    paging = LinkPaging()


class Cursors(PetsApi):
    paging = CursorPaging(param="cursor", answer="meta.next")


class Numbered(PetsApi):
    paging = PagePaging()


class Following(PetsApi):
    paging = NextPaging(answer="meta.next", size_param="per_page")


def number(asked: Asked, name: str = "page") -> int:
    return int(dict(asked.query).get(name) or 1)


def links(pages: int) -> Answer:
    def answer(asked: Asked) -> Reply:
        page = number(asked)
        found = {"Content-Type": "application/json"}
        if page < pages:
            found["Link"] = f'</pets?page={page + 1}>; rel="next", </pets?page=1>; rel="first"'
        return Reply(200, json.dumps([page * 10, page * 10 + 1]), found)

    return answer


def addresses(pages: int, start: str = "") -> Answer:
    def answer(asked: Asked) -> Reply:
        page = number(asked)
        following = f"{start}/pets?page={page + 1}" if page < pages else None
        return Reply(200, json.dumps({"data": [page], "meta": {"next": following}}))

    return answer


def test_pages_by_an_address_in_the_answer(tmp_path: Path) -> None:
    with service(addresses(3)) as api:
        pets = make(tmp_path, api.url, Following, page_size=2)
        assert pets.list_pets()["data"] == [1, 2, 3]
    assert [dict(a.query) for a in api.asked] == [{"per_page": "2"}, {"page": "2"}, {"page": "3"}]


def test_an_address_in_the_answer_on_another_host_is_refused(tmp_path: Path) -> None:
    with service(addresses(3, "https://elsewhere.example")) as api:
        pets = make(tmp_path, api.url, Following)
        with pytest.raises(DriverError) as error:
            pets.list_pets()
    assert error.value.kind == "invalid_request"
    assert len(api.asked) == 1


def test_pages_by_link(tmp_path: Path) -> None:
    with service(links(3)) as api:
        pets = make(tmp_path, api.url, Linked, page_size=2)
        assert pets.list_pets() == [10, 11, 20, 21, 30, 31]
        assert api.asked[0].query == [("per_page", "2")]
        assert pets.list_pets(page=2) == [20, 21]  # the caller chose one page
    assert len(api.asked) == 4


def test_a_raw_call_is_one_request(tmp_path: Path) -> None:
    with service(links(3)) as api:
        assert make(tmp_path, api.url, Linked).api_get("/pets") == [10, 11]
    assert len(api.asked) == 1


def test_a_next_link_that_says_it_has_no_results_is_not_followed(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        page = number(asked)
        more = "true" if page < 2 else "false"
        link = f'</pets?page={page + 1}>; rel="next"; results="{more}"'
        found = {"Content-Type": "application/json", "Link": link}
        return Reply(200, json.dumps([page]), found)

    with service(answer) as api:
        assert make(tmp_path, api.url, Linked).list_pets() == [1, 2]
    assert len(api.asked) == 2


def test_secrets_are_read_only_from_the_operations_that_give_them(tmp_path: Path) -> None:
    class Secretive(Linked):
        fresh_secrets = {"list_pets": ("token",), "GET /keys/{id}": ("token",)}

    def answer(asked: Asked) -> Reply:
        name = asked.path.strip("/").replace("/", "-")
        said = [{"hook": {"token": f"secret-of-{name}"}}, {"token": "None"}]
        return Reply(200, json.dumps(said))

    with service(answer) as api:
        pets = make(tmp_path, api.url, Secretive)
        pets.list_pets()
        pets.api_get("/keys/7")
        pets.api_get("/events")
    assert set(pets._made) == {"secret-of-pets", "secret-of-keys-7"}


@pytest.mark.parametrize(
    ("target", "kind"),
    [("/user/login", "auth"), ("/user/login?next=x", "auth"), ("/bucket/abc/login", "")],
)
def test_a_redirect_to_a_login_path_of_the_driver(tmp_path: Path, target: str, kind: str) -> None:
    class Guarded(Linked):
        login_paths = ("/user/login",)

    def answer(asked: Asked) -> Reply:
        if asked.path != "/pets":
            return Reply(200, "[]")
        return Reply(302, "", {"Location": target})

    with service(answer) as api:
        pets = make(tmp_path, api.url, Guarded)
        if not kind:
            assert pets.api_get("/pets") == []
            return
        with pytest.raises(DriverError) as found:
            pets.api_get("/pets")
    assert found.value.kind == kind


def test_a_driver_that_names_no_login_path_follows_every_redirect(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        if asked.path != "/pets":
            return Reply(200, "[]")
        return Reply(302, "", {"Location": "/user/login"})

    with service(answer) as api:
        assert make(tmp_path, api.url, Linked).api_get("/pets") == []


class Renewed:
    """A login whose token is renewed once."""

    def __init__(self) -> None:
        self.number = 0

    def token(self, driver: Any) -> str:
        return f"token-{self.number}"

    def forget(self) -> None:
        self.number += 1


class Uploads(Linked):
    operations = {
        **Linked.operations,
        "replace_pet": {
            **Linked.operations["replace_pet"],
            "body": "application/octet-stream",
        },
    }


def refuses_once(asked: Asked) -> Reply:
    return Reply(401 if asked.headers["authorization"].endswith("-0") else 200, "{}")


def test_a_file_is_sent_from_its_start_after_a_new_token(tmp_path: Path) -> None:
    (tmp_path / "f").write_bytes(b"content")
    with service(refuses_once) as api:
        pets = make(tmp_path, api.url, Uploads)
        pets._signed_in = cast(Any, Renewed())
        with (tmp_path / "f").open("rb") as handle:
            pets.replace_pet("1", cast(Any, handle))
    assert [asked.body for asked in api.asked] == [b"content", b"content"]


def test_what_cannot_be_read_again_is_not_sent_again(tmp_path: Path) -> None:
    (tmp_path / "f").write_bytes(b"content")

    class Once:
        def __init__(self, handle: Any) -> None:
            self.read = handle.read
            self.fileno = handle.fileno

        def __iter__(self) -> Any:
            yield self.read()

    with service(refuses_once) as api:
        pets = make(tmp_path, api.url, Uploads)
        pets._signed_in = cast(Any, Renewed())
        with (tmp_path / "f").open("rb") as handle, pytest.raises(DriverError) as found:
            pets.replace_pet("1", cast(Any, Once(handle)))
    assert found.value.kind == "auth"
    assert len(api.asked) == 1


def test_a_file_opened_as_text_is_refused(tmp_path: Path) -> None:
    (tmp_path / "f").write_text("content")
    with service(refuses_once) as api:
        pets = make(tmp_path, api.url, Uploads)
        with (tmp_path / "f").open() as handle, pytest.raises(DriverError) as found:
            pets.replace_pet("1", cast(Any, handle))
    assert found.value.data["sent"] is False and api.asked == []


def test_max_pages_says_that_there_is_more(tmp_path: Path) -> None:
    with service(links(5)) as api:
        pets = make(tmp_path, api.url, Linked, max_pages=2)
        assert pets.list_pets() == [10, 11, 20, 21]
    (record,) = [r for r in pets.log.records if r["level"] == "warning"]  # type: ignore[union-attr]
    assert "max_pages" in record["message"]


def test_a_next_link_to_another_host_is_refused(tmp_path: Path) -> None:
    link = {"Content-Type": "application/json", "Link": '<http://127.0.0.2:9/x>; rel="next"'}
    answer = Reply(200, "[1]", link)
    with service(lambda asked: answer) as api, pytest.raises(DriverError, match="another host"):
        make(tmp_path, api.url, Linked).list_pets()
    assert len(api.asked) == 1


def test_pages_by_cursor(tmp_path: Path) -> None:
    after = {"": "b", "b": "c", "c": ""}

    def answer(asked: Asked) -> Reply:
        cursor = dict(asked.query).get("cursor", "")
        body = {"pets": [cursor or "a"], "meta": {"next": after[cursor]}}
        return Reply(200, json.dumps(body))

    with service(answer) as api:
        pets = make(tmp_path, api.url, Cursors)
        assert pets.list_pets(tags=["x"]) == {"pets": ["a", "b", "c"], "meta": {"next": ""}}
    assert [("tags", "x") in asked.query for asked in api.asked] == [True] * 3


def test_an_object_with_two_lists_is_not_joined(tmp_path: Path) -> None:
    body = {"pets": [1], "owners": [2], "meta": {"next": "n"}}
    with service(always(body=body)) as api:
        pets = make(tmp_path, api.url, Cursors)
        assert pets.list_pets() == body
    assert len(api.asked) == 1
    assert [r["level"] for r in pets.log.records] == ["warning"]  # type: ignore[union-attr]


def test_the_name_of_the_list_can_be_given(tmp_path: Path) -> None:
    class Named(PetsApi):
        paging = CursorPaging(param="cursor", answer="next", items="data.pets")

    def answer(asked: Asked) -> Reply:
        last = bool(dict(asked.query).get("cursor"))
        body = {"data": {"pets": [int(last)], "tags": []}, "next": None if last else "n"}
        return Reply(200, json.dumps(body))

    with service(answer) as api:
        found = make(tmp_path, api.url, Named).list_pets()
    assert found["data"]["pets"] == [0, 1]


@pytest.mark.parametrize(
    ("sizes", "requests"),
    # The service may give fewer than page_size on every page, so only a page that is
    # shorter than the first one, or empty, is the last.
    [([2, 2, 1], 3), ([2, 2, 0], 3), ([0], 1)],
)
def test_pages_by_number(tmp_path: Path, sizes: list[int], requests: int) -> None:
    with service(
        lambda asked: Reply(200, json.dumps([number(asked)] * sizes[number(asked) - 1]))
    ) as api:
        found = make(tmp_path, api.url, Numbered).list_pets()
    assert len(found) == sum(sizes)
    assert len(api.asked) == requests
    assert dict(api.asked[0].query) == {"per_page": "100", "page": "1"}


def offsets(pages: list[Any]) -> Answer:
    """Pages by the number of entries before them, which is the parameter `page` here."""
    starts = [sum(map(count, pages[:number])) for number in range(len(pages))]

    def answer(asked: Asked) -> Reply:
        start = int(dict(asked.query).get("page") or 0)
        return Reply(200, json.dumps(pages[starts.index(start)]))

    return answer


def count(page: Any) -> int:
    return len(page if isinstance(page, list) else page["pets"])


@pytest.mark.parametrize(
    ("pages", "requests"),
    [
        ([[1, 2], [3], []], 3),  # nothing says how many there are: until a page is empty
        ([{"pets": [1, 2], "total": 3}, {"pets": [3], "total": 3}], 2),
        ([{"pets": [1, 2], "end": False}, {"pets": [3], "end": True}], 2),
        # What the service says about the end counts more than a total.
        ([{"pets": [1, 2], "end": False, "total": 2}, {"pets": [3], "end": True, "total": 2}], 2),
        ([{"pets": [], "end": False, "total": 9}], 1),
    ],
)
def test_pages_by_offset(tmp_path: Path, pages: list[Any], requests: int) -> None:
    class Offset(PetsApi):
        paging = OffsetPaging(param="page", size_param="per_page", last="end")

    with service(offsets(pages)) as api:
        found = make(tmp_path, api.url, Offset).list_pets()
    assert count(found) == sum(map(count, pages))
    assert len(api.asked) == requests
    assert api.asked[0].query == [("per_page", "100")]


def test_a_cursor_of_the_last_page_is_not_followed(tmp_path: Path) -> None:
    class Ends(PetsApi):
        paging = CursorPaging(param="cursor", answer="next", last="end")

    with service(always(body={"pets": [1], "next": "n", "end": True})) as api:
        make(tmp_path, api.url, Ends).list_pets()
    assert len(api.asked) == 1


def test_the_largest_page_a_service_takes(tmp_path: Path) -> None:
    class Small(PetsApi):
        paging = LinkPaging(max_size=50)

    with service(always(body=[])) as api:
        make(tmp_path, api.url, Small).list_pets()
        make(tmp_path, api.url, Small, page_size=20).list_pets()
        make(tmp_path, api.url, Small, page_size=0).list_pets()
    assert [asked.query for asked in api.asked] == [[("per_page", "50")], [("per_page", "20")], []]


def test_a_driver_chooses_the_pages_of_each_operation(tmp_path: Path) -> None:
    class Chooses(PetsApi):
        def _paging_of(self, name: str, given: Mapping[str, Any]) -> Paging | None:
            return LinkPaging() if name == "list_pets" and given["tame"] else None

    with service(links(2)) as api:
        pets = make(tmp_path, api.url, Chooses)
        assert pets.list_pets() == [10, 11]
        assert pets.list_pets(tame=True) == [10, 11, 20, 21]


# ---- flags, the once key, the record ------------------------------------------------------


def test_the_flags() -> None:
    assert flags(Pets) == {
        "list_pets": "read_only",
        "get_pet": "read_only",
        "add_pet": "",
        "replace_pet": "idempotent",
        "add_photo": "",
        "add_form": "",
        "add_file": "",
        "api_get": "read_only",
        "api_head": "read_only",
        "api_download": "idempotent",
        "api_put": "idempotent",
        "api_delete": "idempotent",
        "api_post": "",
        "api_patch": "",
    }
    assert PetsApi.implements(Pets)


def test_only_a_call_that_is_safe_to_repeat_is_repeated(tmp_path: Path) -> None:
    with service(always(503, {}, Retry_After="0")) as api:
        pets = make(tmp_path, api.url)
        pets.call_retries = 3
        calls: list[tuple[Callable[[], Any], int]] = [
            (lambda: pets.get_pet("1"), 3),
            (lambda: pets.replace_pet("1", {}), 3),
            (lambda: pets.add_pet({}), 1),
            (lambda: pets.api_post("/x"), 1),
        ]
        for call, tries in calls:
            api.asked.clear()
            with pytest.raises(DriverError):
                call()
            assert len(api.asked) == tries


def test_the_once_key_is_sent_where_the_driver_names_a_header(tmp_path: Path) -> None:
    class Keyed(PetsApi):
        idempotency_header = "Idempotency-Key"

    with service(always()) as api:
        pets = make(tmp_path, api.url, Keyed)
        pets.add_pet({})  # the step has no key
        pets.once_key = "abc"
        pets.get_pet("1")
        pets.replace_pet("1", {})
        pets.add_pet({})
        pets.api_post("/x")
        plain = make(tmp_path, api.url)
        plain.once_key = "abc"
        plain.add_pet({})
    found = [asked.headers.get("idempotency-key") for asked in api.asked]
    # a second change of the same step is another change: it has a key of its own
    assert found == [None, None, None, "abc", "abc-2", None]


def test_the_key_is_the_one_of_the_core() -> None:
    assert "once_key" not in OpenApiDriver.__dict__


def test_a_line_with_once_sends_its_key(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SKEIN_DRIVERS__PETS__TOKEN", TOKEN)
    for folder in ("steps", "flows", "drivers", "config/drivers"):
        (tmp_path / folder).mkdir(parents=True)
    (tmp_path / "skein.toml").write_text(
        '[skein]\nflows = "flows/"\n\n[use]\nsteps = ["steps/"]\n\n'
        '[drivers.pets]\nuse = "drivers.keyed:Keyed"\n'
    )
    (tmp_path / "drivers" / "keyed.py").write_text(
        "from pets import PetsApi\n\n\n"
        'class Keyed(PetsApi):\n    idempotency_header = "Idempotency-Key"\n'
    )
    (tmp_path / "steps" / "pets_steps.py").write_text(
        "from skein import Result, then\n\n\n"
        '@then("the pet {name} is added", drivers={"pets": ["add_pet"]}, outputs={"key": str})\n'
        "def add(ctx, name):\n"
        '    """Add a pet."""\n'
        '    ctx.drivers.pets.add_pet({"name": name})\n'
        '    return Result(0, outputs={"key": str(ctx.once_key)})\n'
    )
    flow = tmp_path / "flows" / "add.skein"
    flow.write_text(
        "FLOW: Add\n\n  SCENARIO: Main\n    THEN the pet {input.name} is added\n"
        "      AS [added]\n      ONCE for the pet {input.name}\n"
    )
    with service(always(body={"id": 7})) as api:
        (tmp_path / "config" / "drivers" / "pets.yaml").write_text(f"base_url: {api.url}\n")
        run = run_flow(flow, {"name": "Rex"}, root=tmp_path)
    assert run.status == "passed", run.explain()
    key = run.outputs("added")["key"]
    assert len(key) == 64
    assert [asked.headers.get("idempotency-key") for asked in api.asked] == [key]


@pytest.mark.parametrize(
    ("required", "status", "said"),
    [(True, "invalid", "C003 drivers.pets.token"), (False, "failed", "needs a token")],
)
def test_when_a_run_finds_that_the_token_is_missing(
    tmp_path: Path, required: bool, status: str, said: str
) -> None:
    for folder in ("steps", "flows", "drivers"):
        (tmp_path / folder).mkdir()
    (tmp_path / "skein.toml").write_text(
        '[skein]\nflows = "flows/"\n\n[use]\nsteps = ["steps/"]\n\n'
        '[drivers.pets]\nuse = "drivers.own:Own"\n'
    )
    token = '        token: str = setting(secret=True, doc="The token.")\n' if required else ""
    (tmp_path / "drivers" / "own.py").write_text(
        "from pets import PetsApi\nfrom skein import setting\n\n"
        "from skein_drivers_openapi import OpenApiConfig\n\n\n"
        "class Own(PetsApi):\n    class Config(OpenApiConfig):\n"
        '        base_url: str = setting("http://127.0.0.1:1", doc="The address.")\n' + token
    )
    (tmp_path / "steps" / "pets_steps.py").write_text(
        "from skein import Result, given\n\n\n"
        '@given("the pet {number}", drivers={"pets": ["get_pet"]})\n'
        "def pet(ctx, number):\n"
        '    """Read a pet."""\n'
        "    ctx.drivers.pets.get_pet(number)\n"
        "    return Result(0)\n"
    )
    flow = tmp_path / "flows" / "pet.skein"
    flow.write_text("FLOW: Pet\n\n  SCENARIO: Main\n    GIVEN the pet {input.number}\n")
    run = run_flow(flow, {"number": "1"}, root=tmp_path)
    assert run.status == status
    assert said in run.explain()


def test_what_the_record_of_a_call_holds(tmp_path: Path) -> None:
    records: list[dict[str, Any]] = []
    with service(always(404, {})) as api:
        pets = make(tmp_path, api.url)
        pets.recorder = lambda call, error: records.append(call.extra)
        with pytest.raises(DriverError):
            pets.list_pets(tags=["private"])
    assert records == [{"method": "GET", "path": "/pets", "status": 404}]


def test_a_method_written_by_hand_is_kept(tmp_path: Path) -> None:
    class Own(Pets, OpenApiDriver):
        def get_pet(self, pet_id: str) -> Any:
            return "mine"

    class Changed(PetsApi):
        def get_pet(self, pet_id: str) -> Any:
            return {"pet": super().get_pet(pet_id)}

    with service(always(body=1)) as api:
        assert make(tmp_path, api.url, Own).get_pet("1") == "mine"  # type: ignore[arg-type]
        assert make(tmp_path, api.url, Changed).get_pet("1") == {"pet": 1}


# ---- which failures say that nothing was sent --------------------------------------------


@pytest.mark.parametrize("way", WAYS)
def test_a_change_that_fails(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, way: str) -> None:
    with broken(way, monkeypatch) as settings:
        driver = make(tmp_path, settings.pop("base_url"), **settings)
        assert outcome(lambda: driver.add_pet({})) == WAYS[way]


@pytest.mark.parametrize(
    ("call", "says"),
    [
        (lambda pets: pets.get_pet(".."), ("invalid_request", True)),
        (lambda pets: pets.add_pet({}, trace="a\nb"), ("invalid_request", True)),
        (lambda pets: pets.add_pet({"n": {1}}), ("invalid_request", True)),  # it is no JSON
        (lambda pets: pets.api("TRACE", "/pets"), ("invalid_request", True)),
        (lambda pets: pets.api("POST", "/../pets"), ("invalid_request", True)),
        # The service got these requests, so the error says nothing about them.
        (lambda pets: pets.api("POST", "/moved"), ("invalid_request", False)),
        (lambda pets: pets.api("POST", "/no-json"), ("unavailable", False)),
    ],
)
def test_a_request_that_is_refused(
    tmp_path: Path, call: Callable[[PetsApi], Any], says: Outcome
) -> None:
    def answer(asked: Asked) -> Reply:
        if asked.path == "/moved":
            return Reply(302, b"", {"Location": "/pets"})
        return Reply(body="<html>")

    with service(answer) as api:
        assert outcome(lambda: call(make(tmp_path, api.url))) == says
        assert bool(api.asked) != says[1]


def test_a_token_that_no_header_may_have(tmp_path: Path) -> None:
    with service(always()) as api:
        driver = make(tmp_path, api.url, token="a\nb")
        assert outcome(lambda: driver.add_pet({})) == ("auth", True)
    assert api.asked == []


class Slashed(PetsApi):
    slashed = frozenset({"pet_id"})


def test_a_path_parameter_that_holds_more_than_one_part(tmp_path: Path) -> None:
    with service(lambda asked: Reply()) as api:
        make(tmp_path, api.url, Slashed).get_pet("a b/c?d/")
    assert api.asked[0].path == "/pets/a%20b/c%3Fd/"


@pytest.mark.parametrize("given", ["a/../b", "a//b", "/a", "..", ""])
def test_no_part_of_a_path_can_leave_it(tmp_path: Path, given: str) -> None:
    with service(lambda asked: Reply()) as api, pytest.raises(DriverError) as error:
        make(tmp_path, api.url, Slashed).get_pet(given)
    assert error.value.data["sent"] is False
    assert api.asked == []


@pytest.mark.parametrize("style", [Following, Cursors])
def test_a_next_page_that_was_read_already_stops_at_once(
    tmp_path: Path, style: type[PetsApi]
) -> None:
    body = {"data": [1], "meta": {"next": "/pets?page=2"}}
    with (
        service(lambda asked: Reply(200, json.dumps(body))) as api,
        pytest.raises(DriverError) as error,
    ):
        make(tmp_path, api.url, style).list_pets()
    assert error.value.kind == "unavailable"
    assert len(api.asked) == 2


def test_a_token_that_ends_in_a_line_break_stays_out_of_the_error(tmp_path: Path) -> None:
    with service(refuses_once) as api:
        pets = make(tmp_path, api.url, Linked, token="a-long-secret-token\n", auth="bearer")
        with pytest.raises(DriverError) as found:
            pets.list_pets()
    assert "a-long-secret-token" not in str(found.value)


def test_a_next_page_behind_a_redirect_gets_no_token(tmp_path: Path) -> None:
    link = {"Content-Type": "application/json", "Link": '</more>; rel="next"'}

    def stored(asked: Asked) -> Reply:
        return Reply(200, "[1]", link) if asked.path == "/pets" else Reply(200, "[2]")

    with service(stored) as other:
        moved = Reply(302, b"", {"Location": other.url + "/pets"})
        with service(lambda asked: moved) as api, pytest.raises(DriverError, match="another host"):
            make(tmp_path, api.url, Linked, auth="header:X-Key").list_pets()
    assert [asked.path for asked in other.asked] == ["/pets"]
    assert TOKEN not in str(other.asked[0].headers)


@pytest.mark.parametrize(
    "place",
    ["https://u:pw-hidden@files.example/a?token=sig-hidden#f", "/elsewhere?token=sig-hidden"]
    + ["elsewhere?token=sig-hidden", "//u:pw-hidden@files.example/a?token=sig-hidden"],
)
def test_the_address_of_a_redirect_is_named_without_its_secrets(tmp_path: Path, place: str) -> None:
    moved = Reply(302, b"", {"Location": place})
    with service(lambda asked: moved) as api, pytest.raises(DriverError, match="it is at") as error:
        make(tmp_path, api.url).api_post("/pets", {})
    assert "hidden" not in error.value.message


def test_an_address_the_service_quotes_loses_its_query(tmp_path: Path) -> None:
    said = {"message": "see https://u:pw-hidden@files.example/a?token=sig-hidden: gone."}
    with (
        service(lambda asked: Reply(404, json.dumps(said))) as api,
        pytest.raises(DriverError) as error,
    ):
        make(tmp_path, api.url).api_get("/pets")
    assert error.value.message.endswith("see https://files.example/a: gone.")


@pytest.mark.parametrize("address", ["/graphql?key=sig-hidden", "/graphql"])
def test_a_graphql_answer_that_is_none_names_no_query(tmp_path: Path, address: str) -> None:
    with service(lambda asked: Reply(200, "{}")) as api:
        driver = make(tmp_path, api.url)
        # `ask` runs here outside a capability call
        driver.usage = lambda **told: None  # type: ignore[method-assign]
        with pytest.raises(DriverError, match="not a GraphQL answer") as error:
            graphql.ask(driver, "http://u:pw-hidden@" + api.url[7:] + address, "{ a }", None)
    assert "hidden" not in error.value.message and "/graphql:" in error.value.message


def test_the_mark_of_a_file_call_ends_with_the_call(tmp_path: Path) -> None:
    """A driver's own method sends without setting it, and would skip the check for a login."""
    with service(lambda asked: Reply(200, "[]")) as api:
        driver = make(tmp_path, api.url)
        driver._as_it_is = lambda name, given: True  # type: ignore[method-assign]
        driver.list_pets()
    assert driver._a_file is False


def left_out(length: int) -> str:
    return f"(an answer of {length} characters without a space to cut it at, not shown)"


LONG_ANSWERS = ["/" * 40_000, "+/" * 40_000, "/a?" + ":" * 80_000]


@pytest.mark.parametrize("text", LONG_ANSWERS)
def test_a_long_answer_is_cleaned(tmp_path: Path, text: str) -> None:
    before = time.monotonic()
    with service(always(500, text)) as api, pytest.raises(DriverError) as error:
        make(tmp_path, api.url).api_get("/x")
    # the message leaves out a long word, so the expressions also get the text itself
    assert error.value.message == f"GET /x: status 500: {left_out(len(text))}"
    assert without_secrets(text, make(tmp_path, "http://pets.invalid").excerpt) == text[
        :4000
    ].replace("?", "")
    # only an expression that runs away takes this long
    assert time.monotonic() - before < 60


@pytest.mark.speed
@pytest.mark.parametrize("text", LONG_ANSWERS)
def test_how_long_a_long_answer_takes(tmp_path: Path, text: str) -> None:
    """A missed limit is reported, and fails nothing."""
    for body in (text, text * 2):
        before = time.monotonic()
        with service(always(500, body)) as api, pytest.raises(DriverError):
            make(tmp_path, api.url).api_get("/x")
        took = time.monotonic() - before
        missed = ", MISSED the limit of 5 s" if took >= 5 else ""
        print(f"speed: {len(body)} characters of {body[:3]!r} in {took:.3f} s{missed}")


@pytest.mark.parametrize("password", ["hidden", "hid<den", "hid>den"])
def test_the_cut_of_a_long_text_leaves_no_half_of_a_password(tmp_path: Path, password: str) -> None:
    excerpt = make(tmp_path, "http://pets.invalid").excerpt
    long = f"https://a.invalid/?{'x' * 3966} https://me:"
    assert (
        without_secrets(f"{long}{password}@b.invalid/{'y' * 100}", excerpt) == "https://a.invalid/"
    )


@pytest.mark.parametrize(
    "said, told",
    [
        ("x" * 4100, left_out(4100)),
        ("\n " + "x" * 4100, left_out(4102)),
        ("no such pet " + "x" * 4100, "no such pet ..."),
        ("x" * 3900, "x" * 280 + "..."),
        ("no such pet", "no such pet"),
    ],
)
def test_a_long_word_in_an_answer(tmp_path: Path, said: str, told: str) -> None:
    with (
        service(always(500, {"message": said})) as api,
        pytest.raises(DriverError) as error,
    ):
        make(tmp_path, api.url).api_get("/x")
    assert error.value.message == f"GET /x: status 500: {told}"


def test_a_secret_at_the_limit_is_never_shown_in_part(tmp_path: Path) -> None:
    """A secret that the driver does not know, at every place around the limit. The spaces before
    it are one in the message, so whatever the cut leaves of it could be seen."""
    secret = "QJZWVKQJZWVKQJZW"
    driver = make(tmp_path, "http://pets.invalid")
    before = "GET /x: status 500: "
    first = 4000 - len(before) - len("bad ") - len(secret) - 2
    for spaces in range(first, first + len(secret) + 5):
        for gap, rest in ((" ", ""), (" ", " tail"), ("y", "")):
            answer = "bad" + " " * spaces + gap + secret + "z" * 500 + rest
            message = driver._clean(before, answer)
            assert not any(part in message for part in ("QJ", "JZ", "ZW", "WV", "VK", "KQ"))
            assert message == f"{before}bad ..."


def test_a_redirect_of_a_change_to_a_very_long_address(tmp_path: Path) -> None:
    moved = always(302, {}, location="/" + "x" * 4099)
    with service(moved) as api, pytest.raises(DriverError) as error:
        make(tmp_path, api.url).api_post("/x", {})
    assert error.value.message == f"POST /x: status 302: it is at {left_out(4100)}"


@pytest.mark.parametrize("download", [False, True], ids=["get", "download"])
@pytest.mark.parametrize("host", ["x" * 4100, "x" * 100, f"{'x' * 100}..y"])
def test_a_redirect_to_a_host_that_is_no_name(tmp_path: Path, host: str, download: bool) -> None:
    moved = Reply(302, b"", {"Location": f"http://{host}/y"})
    with service(lambda asked: moved) as api, pytest.raises(DriverError) as error:
        driver = make(tmp_path, api.url)
        driver.api_download("/x", "out") if download else driver.api_get("/x")
    assert error.value.message == "GET /x: the service gave an address that is none"
    assert error.value.kind == "unavailable"


@pytest.mark.parametrize("download", [False, True], ids=["get", "download"])
def test_no_connection_to_a_host_of_a_very_long_name(tmp_path: Path, download: bool) -> None:
    moved = Reply(302, b"", {"Location": f"http://{'x.' * 2100}y/y"})
    with service(lambda asked: moved) as api, pytest.raises(DriverError) as error:
        driver = make(tmp_path, api.url)
        driver.api_download("/x", "out") if download else driver.api_get("/x")
    assert error.value.message.startswith("GET /y: cannot connect to (an answer of ")
    assert error.value.message.endswith(" without a space to cut it at, not shown)")
