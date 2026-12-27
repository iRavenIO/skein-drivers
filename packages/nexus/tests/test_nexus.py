"""The `nexus` driver: the contract suite over the fake, the flags, and requests, pages, files
and errors against a server on this machine."""

from __future__ import annotations

import base64
import functools
import hashlib
import json
import os
import socket
import threading
import tracemalloc
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import pytest
from failures import WAYS, broken, free_port, outcome
from pets import Asked, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test

from skein_drivers_nexus import Nexus, NexusApi, ScriptedNexus
from skein_drivers_openapi import flags

PASSWORD = "pw-of-the-test-123456"
PAIR = base64.b64encode(f"mia:{PASSWORD}".encode()).decode()
DATA = b"the bytes of a file\n" * 500
SHA = hashlib.sha256(DATA).hexdigest()

SAMPLES: dict[str, dict[str, Any]] = {
    "list_components": {"repository": "raw-hosted"},
    "create_components": {"repository": "raw-hosted", "files": {"raw.asset1": "a.txt"}},
    "delete_components": {"id": "abc"},
    "list_search_assets_download": {"to": "a.txt", "repository": "raw-hosted"},
    "api_get": {"path": "/service/rest/v1/tasks"},
    "api_head": {"path": "/service/rest/v1/status"},
    "api_download": {"path": "/service/rest/v1/status", "to": "out"},
    "api_put": {"path": "/x"},
    "api_delete": {"path": "/x"},
    "api_post": {"path": "/x"},
    "api_patch": {"path": "/x"},
}

TestNexus = contract_suite(
    Nexus, functools.cache(lambda: ScriptedNexus(empty=True)), samples=SAMPLES
)


def make(root: Path, url: str, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__NEXUS__TOKEN": PASSWORD}
    given = {"base_url": url, "user": "mia", **settings}
    return driver_for_test(NexusApi, root=root, settings=given, environ=environ)


def said(body: Any, status: int = 200) -> Reply:
    return Reply(status, json.dumps(body), {"Content-Type": "application/json"})


def test_the_flag_of_every_capability() -> None:
    assert flags(Nexus) == {
        "list_repositories": "read_only",
        "list_search": "read_only",
        "list_components": "read_only",
        "list_search_assets": "read_only",
        "list_search_assets_download": "idempotent",
        "create_components": "",
        "delete_components": "idempotent",
        "list_status": "read_only",
        "api_get": "read_only",
        "api_head": "read_only",
        "api_download": "idempotent",
        "api_put": "idempotent",
        "api_delete": "idempotent",
        "api_post": "",
        "api_patch": "",
    }


def test_repositories_status_and_removal(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        if asked.path.endswith("/status"):
            return Reply(200, "")
        if asked.method == "DELETE":
            return Reply(204, "")
        return said([{"name": "raw-hosted"}])

    with service(answer) as web:
        api = make(tmp_path, web.url)
        assert api.list_repositories() == [{"name": "raw-hosted"}]
        assert api.list_status() == {"available": True}
        assert api.delete_components("a/b c") == {"id": "a/b c", "deleted": True}
    assert [a.path for a in web.asked] == [
        "/service/rest/v1/repositories",
        "/service/rest/v1/status",
        "/service/rest/v1/components/a%2Fb%20c",
    ]
    assert web.asked[0].headers["authorization"] == f"Basic {PAIR}"


def pages(asked: Asked) -> Reply:
    query = dict(asked.query)
    if query.get("continuationToken") == "t2":
        return said({"items": [{"id": "c"}], "continuationToken": None})
    return said({"items": [{"id": "a"}, {"id": "b"}], "continuationToken": "t2"})


def test_the_continuation_token_goes_back(tmp_path: Path) -> None:
    with service(pages) as web:
        got = make(tmp_path, web.url).list_search(q="log4j", params={"format": "maven2"})
        cut = make(tmp_path, web.url, max_pages=1).list_components("raw-hosted")
    assert got == {"items": [{"id": "a"}, {"id": "b"}, {"id": "c"}], "truncated": False}
    assert cut == {"items": [{"id": "a"}, {"id": "b"}], "truncated": True}
    assert web.asked[0].path == "/service/rest/v1/search"
    assert web.asked[1].query == [("q", "log4j"), ("format", "maven2"), ("continuationToken", "t2")]
    assert web.asked[2].query == [("repository", "raw-hosted")]


@pytest.mark.parametrize("token", ["", None])
def test_an_empty_token_ends_the_list(tmp_path: Path, token: str | None) -> None:
    reply = said({"items": [], "continuationToken": token})
    with service(lambda asked: reply) as web:
        assert make(tmp_path, web.url).list_search_assets() == {"items": [], "truncated": False}
    assert len(web.asked) == 1


def test_a_token_that_was_used_stops(tmp_path: Path) -> None:
    reply = said({"items": [1], "continuationToken": "same"})
    with service(lambda asked: reply) as web, pytest.raises(DriverError, match="next page"):
        make(tmp_path, web.url).list_search()
    assert len(web.asked) == 2


@pytest.mark.parametrize("reply", [said([1]), said({"items": None}), Reply(200, "<html/>")])
def test_an_answer_that_is_no_page(tmp_path: Path, reply: Reply) -> None:
    with service(lambda asked: reply) as web, pytest.raises(DriverError):
        make(tmp_path, web.url).list_search()


@pytest.mark.parametrize(
    ("fields", "files", "names"),
    [
        (
            {"raw.directory": "docs", "raw.asset1.filename": "a.txt"},
            {"raw.asset1": "a.txt"},
            [b'name="raw.directory"', b'name="raw.asset1.filename"', b'name="raw.asset1"'],
        ),
        (
            {
                "maven2.groupId": "com.acme",
                "maven2.artifactId": "app",
                "maven2.version": "1.0",
                "maven2.asset1.extension": "jar",
            },
            {"maven2.asset1": "a.txt"},
            [b'name="maven2.groupId"', b'name="maven2.asset1.extension"', b'name="maven2.asset1"'],
        ),
    ],
)
def test_a_file_is_stored(
    tmp_path: Path, fields: dict[str, str], files: dict[str, str], names: list[bytes]
) -> None:
    (tmp_path / "a.txt").write_bytes(DATA)
    with service(lambda asked: Reply(204, "")) as web:
        got = make(tmp_path, web.url).create_components("hosted", files, fields)
    assert got == {"repository": "hosted", "stored": True}
    (asked,) = web.asked
    assert (asked.method, asked.path) == ("POST", "/service/rest/v1/components")
    assert asked.query == [("repository", "hosted")]
    assert asked.headers["content-type"].startswith("multipart/form-data")
    assert all(name in asked.body for name in names)
    assert DATA in asked.body and b'filename="a.txt"' in asked.body


@pytest.mark.parametrize(
    "reply", [said({}, 200), Reply(302, "", {"Location": "/login"}), said({"m": "no"}, 400)]
)
def test_a_store_that_is_not_surely_done(tmp_path: Path, reply: Reply) -> None:
    (tmp_path / "a.txt").write_bytes(DATA)
    with service(lambda asked: reply) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).create_components("hosted", {"raw.asset1": "a.txt"})
    assert "sent" not in error.value.data


def test_what_is_refused_before_a_request(tmp_path: Path) -> None:
    api = make(tmp_path, "http://127.0.0.1:1")
    calls: list[Callable[[], Any]] = [
        lambda: api.create_components("r", {"raw.asset1": "none.txt"}),
        lambda: api.create_components("r", {}),
        lambda: api.create_components("r", {"asset": "a"}),
        lambda: api.list_search(params={"continuationToken": "x"}),
        lambda: api.delete_components(""),
        lambda: api.delete_components(".."),
    ]
    for call in calls:
        with pytest.raises(DriverError) as error:
            call()
        assert error.value.data == {"sent": False}


def asset(url: str, **checks: str) -> dict[str, Any]:
    return {"items": [{"downloadUrl": url, "checksum": checks or {"sha256": SHA}}]}


def test_download_writes_the_file_and_keeps_the_token(tmp_path: Path) -> None:
    with service(lambda asked: Reply(200, DATA)) as store:

        def answer(asked: Asked) -> Reply:
            if asked.path.endswith("/search/assets"):
                return said(asset(f"{web.url}/repository/raw/a.txt"))
            return Reply(302, "", {"Location": f"{store.url}/blob"})

        with service(answer) as web:
            got = make(tmp_path, web.url).list_search_assets_download(
                "out/a.txt", repository="raw", params={"name": "a.txt"}
            )
    assert got == {"path": str(tmp_path / "out/a.txt"), "size": len(DATA), "sha256": SHA}
    assert (tmp_path / "out/a.txt").read_bytes() == DATA
    assert web.asked[1].headers["authorization"] == f"Basic {PAIR}"
    assert "authorization" not in store.asked[0].headers
    assert [p.name for p in (tmp_path / "out").iterdir()] == ["a.txt"]


@pytest.mark.parametrize(
    "found",
    [
        lambda url: asset(url, sha256="0" * 64),
        lambda url: asset(url, md5="1"),
        lambda url: asset("http://other.example/a"),
        lambda url: asset("http://x:abc/a"),
        lambda url: {"items": []},
        lambda url: {"items": asset(url)["items"] * 2},
    ],
)
def test_a_download_that_is_not_taken(
    tmp_path: Path, found: Callable[[str], dict[str, Any]]
) -> None:
    (tmp_path / "a.txt").write_bytes(b"old")

    def answer(asked: Asked) -> Reply:
        if asked.path.endswith("/search/assets"):
            return said(found(f"{web.url}/repository/raw/a.txt"))
        return Reply(200, DATA)

    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).list_search_assets_download("a.txt", repository="raw")
    assert "sent" not in error.value.data and PASSWORD not in str(error.value)
    assert [p.name for p in tmp_path.iterdir() if p.is_file()] == ["a.txt"]
    assert (tmp_path / "a.txt").read_bytes() == b"old"


def test_a_secret_in_a_raw_answer_is_told(tmp_path: Path) -> None:
    with service(lambda asked: said({"apiKey": "key-handed-out-123"})) as web:
        api = make(tmp_path, web.url)
        api.api_get("/service/rest/internal/nuget-api-key")
    assert "key-handed-out-123" not in api._clean("key-handed-out-123")


def test_a_refusal_holds_no_secret(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        return said({"message": f"{asked.headers['authorization']} {PASSWORD}"}, 401)

    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).list_repositories()
    assert error.value.kind == "auth"
    assert PASSWORD not in str(error.value) and PAIR not in str(error.value)


@pytest.mark.parametrize("settings", [{"auth": "bearer"}, {"user": "a:b"}, {"user": None}])
def test_a_setting_that_is_wrong(tmp_path: Path, settings: dict[str, Any]) -> None:
    with pytest.raises(Exception, match="auth|user"):
        make(tmp_path, "https://n.example", **settings)


@pytest.mark.parametrize("way", list(WAYS))
@pytest.mark.parametrize(("name", "args"), [("list_search", ()), ("delete_components", ("a",))])
def test_each_way_to_fail(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    way: str,
    name: str,
    args: tuple[Any, ...],
) -> None:
    with broken(way, monkeypatch) as settings:
        api = make(tmp_path, settings.pop("base_url"), **settings)
        assert outcome(lambda: getattr(api, name)(*args)) == WAYS[way]


@contextmanager
def halves(answer: Callable[[str], bytes | None], wait: float = 0.0) -> Iterator[str]:
    """A server that answers a path with what `answer` gives, and every other with the first
    bytes of a body that never ends: it drops the connection after `wait` seconds."""
    listening = socket.create_server(("127.0.0.1", 0))
    url = f"http://127.0.0.1:{listening.getsockname()[1]}"
    done = threading.Event()

    def one(taken: socket.socket) -> None:
        with taken:
            path = taken.recv(65536).split()[1].decode()
            body = answer(path.replace("{url}", url))
            if body is None:
                head = b"HTTP/1.1 200 OK\r\nContent-Length: 1000\r\nConnection: close\r\n\r\n"
                taken.sendall(head + b"the first bytes")
                done.wait(wait)
                return
            text = (
                f"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nContent-Length: {len(body)}"
            )
            taken.sendall(f"{text}\r\nConnection: close\r\n\r\n".encode() + body)

    def serve() -> None:
        while True:
            try:
                taken, _ = listening.accept()
            except OSError:
                return
            threading.Thread(target=one, args=(taken,), daemon=True).start()

    threading.Thread(target=serve, daemon=True).start()
    try:
        yield url
    finally:
        done.set()
        listening.close()


def test_a_secret_deep_in_a_raw_answer_is_told(tmp_path: Path) -> None:
    body = {"items": [{"password": "deep-secret-123456"}]}
    with service(lambda asked: said(body)) as web:
        api = make(tmp_path, web.url)
        api.api_get("/service/rest/v1/security/users")
    assert "deep-secret-123456" not in api._clean("deep-secret-123456")


@pytest.mark.parametrize("name", ["login.js", "signin"])
def test_a_file_named_like_a_login_page_is_downloaded(tmp_path: Path, name: str) -> None:
    def answer(asked: Asked) -> Reply:
        if asked.path.endswith("/search/assets"):
            return said(asset(f"{web.url}/repository/raw/{name}"))
        if asked.path.startswith("/store/"):
            return Reply(200, DATA, {"Content-Type": "application/octet-stream"})
        return Reply(302, "", {"Location": f"/store/{name}"})

    with service(answer) as web:
        api = make(tmp_path, web.url)
        api.list_search_assets_download("out", repository="raw")
        assert api.api_get(f"/repository/raw/{name}") is not None
    assert (tmp_path / "out").read_bytes() == DATA


@pytest.mark.parametrize(("wait", "kind"), [(0.0, "unavailable"), (5.0, "timeout")])
def test_a_download_that_stops_halfway(tmp_path: Path, wait: float, kind: str) -> None:
    (tmp_path / "a").write_bytes(b"old")
    found: list[str] = []

    def answer(path: str) -> bytes | None:
        if "/search/assets" not in path:
            return None
        return json.dumps(asset(f"{found[0]}/repository/raw/a")).encode()

    with halves(answer, wait) as url, pytest.raises(DriverError) as error:
        found.append(url)
        api = make(tmp_path, url, timeout=0.5)
        api.list_search_assets_download("a", repository="raw")
    assert error.value.kind == kind and "sent" not in error.value.data
    assert [p.name for p in tmp_path.iterdir() if p.is_file()] == ["a"]
    assert (tmp_path / "a").read_bytes() == b"old"


def test_a_download_that_cannot_connect(tmp_path: Path) -> None:
    (tmp_path / "a").write_bytes(b"old")
    gone = f"http://127.0.0.1:{free_port()}/x"

    def answer(asked: Asked) -> Reply:
        if asked.path.endswith("/search/assets"):
            return said(asset(f"{web.url}/repository/raw/a"))
        return Reply(302, "", {"Location": gone})

    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).list_search_assets_download("a", repository="raw")
    assert error.value.kind == "unavailable" and "sent" not in error.value.data
    assert [p.name for p in tmp_path.iterdir() if p.is_file()] == ["a"]
    assert (tmp_path / "a").read_bytes() == b"old"


def test_a_download_is_not_held_in_memory(tmp_path: Path) -> None:
    data = bytes(32 << 20)
    sha = hashlib.sha256(data).hexdigest()

    def answer(asked: Asked) -> Reply:
        if asked.path.endswith("/search/assets"):
            return said(asset(f"{web.url}/repository/raw/big", sha256=sha))
        return Reply(200, data)

    with service(answer) as web:
        api = make(tmp_path, web.url)
        tracemalloc.start()
        try:
            api.list_search_assets_download("big", repository="raw")
            peak = tracemalloc.get_traced_memory()[1]
        finally:
            tracemalloc.stop()
    assert peak < 12 << 20


@pytest.mark.parametrize("old", [None, 0o644, 0o755])
def test_the_mode_of_a_download(tmp_path: Path, old: int | None) -> None:
    target = tmp_path / "a"
    if old is not None:
        target.write_bytes(b"old")
        target.chmod(old)

    def answer(asked: Asked) -> Reply:
        if asked.path.endswith("/search/assets"):
            return said(asset(f"{web.url}/repository/raw/a"))
        return Reply(200, DATA)

    before = os.umask(0o022)
    try:
        with service(answer) as web:
            make(tmp_path, web.url).list_search_assets_download("a", repository="raw")
    finally:
        os.umask(before)
    assert target.stat().st_mode & 0o777 == (old or 0o644)


@pytest.mark.parametrize("old", [None, 0o600])
def test_the_partial_file_of_a_download_is_private(tmp_path: Path, old: int | None) -> None:
    target = tmp_path / "a"
    if old is not None:
        target.write_bytes(b"old")
        target.chmod(old)
    seen: list[int] = []

    def answer(asked: Asked) -> Reply:
        if asked.path.endswith("/search/assets"):
            return said(asset(f"{web.url}/repository/raw/a"))
        seen.extend(part.stat().st_mode & 0o777 for part in tmp_path.glob(".*.part"))
        return Reply(200, DATA)

    before = os.umask(0o022)
    try:
        with service(answer) as web:
            make(tmp_path, web.url).list_search_assets_download("a", repository="raw")
    finally:
        os.umask(before)
    assert seen == [0o600]
    assert target.stat().st_mode & 0o777 == (old or 0o644)
    assert [p.name for p in tmp_path.iterdir() if p.name.startswith(".") and p.is_file()] == []


@pytest.mark.parametrize("key", ["q", "repository"])
@pytest.mark.parametrize(
    "name", ["list_search", "list_search_assets", "list_search_assets_download"]
)
def test_params_do_not_override_an_argument(tmp_path: Path, name: str, key: str) -> None:
    given = {"to": "out", "q": "a", "repository": "r", "params": {key: "other"}}
    if name != "list_search_assets_download":
        del given["to"]
    with service(lambda asked: said({"items": []})) as web:
        for driver in (make(tmp_path, web.url), ScriptedNexus(empty=True)):
            with pytest.raises(DriverError, match=f"params holds {key}") as error:
                driver.precheck(name, given)
            assert error.value.data == {"sent": False}
    assert web.asked == []
