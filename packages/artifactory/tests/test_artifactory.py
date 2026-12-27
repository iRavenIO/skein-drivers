"""The `artifactory` driver: the contract suite over the fake, the flags, and requests, files and
errors against a server on this machine."""

from __future__ import annotations

import functools
import hashlib
import json
import os
import socket
import threading
import tracemalloc
from collections.abc import Callable, Iterator
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import pytest
from failures import WAYS, broken, free_port, outcome
from pets import Asked, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test

from skein_drivers_artifactory import Artifactory, ArtifactoryApi, ScriptedArtifactory
from skein_drivers_openapi import flags

TOKEN = "token-of-the-test-123456"
DATA = b"the bytes of a file\n" * 1000
SHA = hashlib.sha256(DATA).hexdigest()
ITEM = {"repo": "libs", "path": "/a/app.jar", "size": str(len(DATA)), "checksums": {"sha256": SHA}}

SAMPLES: dict[str, dict[str, Any]] = {
    "item": {"path": "libs/a/app.jar"},
    "properties": {"path": "libs/a/app.jar"},
    "search": {"aql": 'items.find({"repo": "libs"})'},
    "download": {"path": "libs/a/app.jar", "to": "app.jar"},
    "deploy": {"file": "app.jar", "path": "libs/a/app.jar"},
    "set_properties": {"path": "libs/a/app.jar", "properties": {"released": "yes"}},
    "delete": {"path": "libs/a/app.jar"},
    "api_get": {"path": "/api/repositories"},
    "api_head": {"path": "/libs/a/app.jar"},
    "api_download": {"path": "/libs/a/app.jar", "to": "out"},
    "api_put": {"path": "/api/x"},
    "api_delete": {"path": "/api/x"},
    "api_post": {"path": "/api/x"},
    "api_patch": {"path": "/api/x"},
}

TestArtifactory = contract_suite(
    Artifactory, functools.cache(lambda: ScriptedArtifactory(empty=True)), samples=SAMPLES
)


def make(root: Path, url: str, **settings: Any) -> Any:
    environ = {"SKEIN_DRIVERS__ARTIFACTORY__TOKEN": TOKEN}
    given = {"base_url": url, **settings}
    return driver_for_test(ArtifactoryApi, root=root, settings=given, environ=environ)


def said(body: Any, status: int = 200) -> Reply:
    return Reply(status, json.dumps(body), {"Content-Type": "application/json"})


def test_the_flag_of_every_capability() -> None:
    assert flags(Artifactory) == {
        "item": "read_only",
        "properties": "read_only",
        "search": "read_only",
        "download": "idempotent",
        "deploy": "idempotent",
        "set_properties": "idempotent",
        "delete": "idempotent",
        "api_get": "read_only",
        "api_head": "read_only",
        "api_download": "idempotent",
        "api_put": "idempotent",
        "api_delete": "idempotent",
        "api_post": "",
        "api_patch": "",
    }


def test_an_item_and_its_properties(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        if asked.query == [("properties", "")]:
            return said({"properties": {"a": ["1"]}})
        return said(ITEM)

    with service(answer) as web:
        api = make(tmp_path, web.url + "/artifactory")
        assert api.item("libs/a/app #1.jar") == ITEM
        assert api.properties("libs/a/app.jar") == {"properties": {"a": ["1"]}}
    assert web.asked[0].path == "/artifactory/api/storage/libs/a/app%20%231.jar"
    assert web.asked[0].headers["authorization"] == f"Bearer {TOKEN}"


def test_a_file_without_properties(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        return Reply(404) if asked.query else said(ITEM)

    with service(answer) as web:
        assert make(tmp_path, web.url).properties("libs/a/app.jar") == {"properties": {}}
    with service(lambda asked: Reply(404)) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).properties("libs/a/app.jar")
    assert error.value.kind == "not_found"


def test_search_sends_the_query_as_text(tmp_path: Path) -> None:
    found = {"results": [{"name": "a"}], "range": {"total": 1}}
    with service(lambda asked: said(found)) as web:
        got = make(tmp_path, web.url).search('items.find({"repo": "libs"}).limit(5)')
    assert got == {"results": [{"name": "a"}], "range": {"total": 1}, "truncated": False}
    (asked,) = web.asked
    assert (asked.method, asked.path) == ("POST", "/api/search/aql")
    assert asked.headers["content-type"] == "text/plain"
    assert asked.body == b'items.find({"repo": "libs"}).limit(5)'


def test_a_search_that_is_cut_says_so(tmp_path: Path) -> None:
    note = "AQL query reached the search hard limit, results are trimmed."
    found = {"results": [], "range": {"total": 500000, "notification": note}}
    with service(lambda asked: said(found)) as web:
        assert make(tmp_path, web.url).search("builds.find()")["truncated"] is True
    reply = Reply(200, "<html>log in</html>", {"Content-Type": "text/html"})
    with service(lambda asked: reply) as web, pytest.raises(DriverError):
        make(tmp_path, web.url).search("builds.find()")


@pytest.mark.parametrize(
    "text", ["", "items.delete()", "delete items.find()", "x\nitems.find()", "itemsXfind()"]
)
def test_a_search_that_is_no_query_is_refused(tmp_path: Path, text: str) -> None:
    with pytest.raises(DriverError) as error:
        make(tmp_path, "http://127.0.0.1:1").search(text)
    assert error.value.data == {"sent": False}


def files(asked: Asked) -> Reply:
    if asked.path.startswith("/api/storage/"):
        return said(ITEM)
    return Reply(200, DATA, {"Content-Type": "application/java-archive"})


def test_download_writes_the_file(tmp_path: Path) -> None:
    with service(files) as web:
        api = make(tmp_path, web.url)
        got = api.download("libs/a/app.jar", "out/x.jar")
        folder = api.download("libs/a/app.jar", "out")
    assert (tmp_path / "out/x.jar").read_bytes() == DATA
    assert got == {"path": str(tmp_path / "out/x.jar"), "size": len(DATA), "sha256": SHA}
    assert folder["path"] == str(tmp_path / "out/app.jar")
    assert sorted(p.name for p in (tmp_path / "out").iterdir()) == ["app.jar", "x.jar"]


@pytest.mark.parametrize("reply", [Reply(200, b"other"), Reply(404), Reply(500)])
def test_a_download_that_fails_leaves_the_old_file(tmp_path: Path, reply: Reply) -> None:
    (tmp_path / "x.jar").write_bytes(b"old")

    def answer(asked: Asked) -> Reply:
        return said(ITEM) if asked.path.startswith("/api/") else reply

    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).download("libs/a/app.jar", "x.jar")
    assert "sent" not in error.value.data
    assert [p.name for p in tmp_path.iterdir() if p.is_file()] == ["x.jar"]
    assert (tmp_path / "x.jar").read_bytes() == b"old"


def test_a_download_of_what_has_no_checksum(tmp_path: Path) -> None:
    reply = said({"repo": "libs", "children": []})
    with service(lambda asked: reply) as web, pytest.raises(DriverError, match="no file"):
        make(tmp_path, web.url).download("libs/a", "x")
    assert len(web.asked) == 1


def test_a_redirect_of_a_download_takes_no_token_along(tmp_path: Path) -> None:
    with service(lambda asked: Reply(200, DATA)) as store:

        def answer(asked: Asked) -> Reply:
            if asked.path.startswith("/api/"):
                return said(ITEM)
            return Reply(302, "", {"Location": f"{store.url}/signed"})

        with service(answer) as web:
            make(tmp_path, web.url).download("libs/a/app.jar", "x.jar")
    assert "authorization" not in store.asked[0].headers
    assert (tmp_path / "x.jar").read_bytes() == DATA


def deployed(asked: Asked) -> Reply:
    sha = hashlib.sha256(asked.body).hexdigest()
    return said({"repo": "libs", "path": "/a/app.jar", "checksums": {"sha256": sha}}, 201)


def test_deploy_sends_the_file_and_its_checksums(tmp_path: Path) -> None:
    (tmp_path / "app.jar").write_bytes(DATA)
    with service(deployed) as web:
        properties = {"build": "7", "tags": ["a", "b=c"]}
        got = make(tmp_path, web.url).deploy("app.jar", "libs/a/app.jar", properties)
    assert got["sha256"] == SHA and got["size"] == len(DATA)
    (asked,) = web.asked
    assert asked.method == "PUT"
    assert asked.path == "/libs/a/app.jar;build=7;tags=a;tags=b%5C%3Dc"
    assert asked.body == DATA
    assert asked.headers["content-length"] == str(len(DATA))
    assert asked.headers["x-checksum-sha256"] == SHA
    assert asked.headers["x-checksum-sha1"] == hashlib.sha1(DATA).hexdigest()


@pytest.mark.parametrize(
    "reply",
    [
        said({"errors": [{"message": "Checksum error"}]}, 409),
        said({"checksums": {"sha256": "0" * 64}}, 201),
        Reply(200, "<html>log in</html>", {"Content-Type": "text/html"}),
        Reply(302, "", {"Location": "/ui/login"}),
    ],
)
def test_a_deploy_that_is_not_surely_done(tmp_path: Path, reply: Reply) -> None:
    (tmp_path / "app.jar").write_bytes(DATA)
    with service(lambda asked: reply) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).deploy("app.jar", "libs/a/app.jar")
    assert "sent" not in error.value.data and TOKEN not in str(error.value)


def test_a_file_that_is_not_there(tmp_path: Path) -> None:
    with pytest.raises(DriverError) as error:
        make(tmp_path, "http://127.0.0.1:1").deploy("none.jar", "libs/a/app.jar")
    assert error.value.data == {"sent": False}


def test_set_properties_and_delete(tmp_path: Path) -> None:
    def answer(asked: Asked) -> Reply:
        return said(ITEM) if asked.method == "GET" else Reply(204, "")

    with service(answer) as web:
        api = make(tmp_path, web.url)
        got = api.set_properties("libs/a/app.jar", {"released": "yes", "to": ["x", "y,z"]})
        assert got == {"path": "libs/a/app.jar", "set": True}
        assert api.delete("libs/a/app.jar") == {"path": "libs/a/app.jar", "deleted": True}
    put, _, delete = web.asked
    assert (put.method, put.path) == ("PUT", "/api/storage/libs/a/app.jar")
    assert ("properties", r"released=yes;to=x,y\,z") in put.query
    assert ("recursive", "0") in put.query
    assert (delete.method, delete.path) == ("DELETE", "/libs/a/app.jar")


def test_a_folder_is_not_removed(tmp_path: Path) -> None:
    reply = said({"repo": "libs", "children": []})
    with service(lambda asked: reply) as web, pytest.raises(DriverError, match="folder"):
        make(tmp_path, web.url).delete("libs/a")
    assert [asked.method for asked in web.asked] == ["GET"]


@pytest.mark.parametrize(
    "path",
    ["libs/../x", "libs/a;released=yes", "libs/a?x", "libs//a", "/libs/a", "libs/a/", ".", "a\n"],
)
def test_a_path_that_is_not_taken(tmp_path: Path, path: str) -> None:
    api = make(tmp_path, "http://127.0.0.1:1")
    calls: list[Callable[[], Any]] = [
        lambda: api.item(path),
        lambda: api.properties(path),
        lambda: api.download(path, "x"),
        lambda: api.deploy("x", path),
        lambda: api.set_properties(path, {"a": "1"}),
        lambda: api.delete(path),
    ]
    for call in calls:
        with pytest.raises(DriverError) as error:
            call()
        assert error.value.data == {"sent": False}


def test_a_repository_is_not_removed_and_properties_are_checked(tmp_path: Path) -> None:
    api = make(tmp_path, "http://127.0.0.1:1")
    with pytest.raises(DriverError):
        api.delete("libs")
    wrongs: list[dict[str, Any]] = [{}, {"a;b": "1"}, {"a": "1;b=2"}, {"": "1"}, {"a": []}]
    for wrong in wrongs:
        with pytest.raises(DriverError) as error:
            api.set_properties("libs/a", wrong)
        assert error.value.data == {"sent": False}


@pytest.mark.parametrize(
    "path",
    [
        "/api/plugins/execute/clean",
        "/api/plugins;a/execute/clean",
        "/api/security/encryptedPassword",
        "/api/system/configuration",
        "/api/%73ecurity/encryptedPassword",
    ],
)
def test_a_raw_read_that_is_refused(tmp_path: Path, path: str) -> None:
    with pytest.raises(DriverError, match="/artifactory/api/") as error:
        make(tmp_path, "http://127.0.0.1:1/artifactory").api_get(path)
    assert error.value.data == {"sent": False}


def test_a_secret_in_a_raw_answer_is_told(tmp_path: Path) -> None:
    with service(lambda asked: said({"apiKey": "key-handed-out-123"})) as web:
        api = make(tmp_path, web.url)
        api.api_get("/api/security/apiKey")
    assert "key-handed-out-123" not in api._clean("key-handed-out-123")


@pytest.mark.parametrize("way", list(WAYS))
@pytest.mark.parametrize(
    ("name", "args"),
    [("item", ("libs/a",)), ("set_properties", ("libs/a", {"a": "1"})), ("deploy", ("f", "l/a"))],
)
def test_each_way_to_fail(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    way: str,
    name: str,
    args: tuple[Any, ...],
) -> None:
    (tmp_path / "f").write_bytes(b"x")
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
    body = {"tokens": [{"access_token": "deep-secret-123456"}]}
    with service(lambda asked: said(body)) as web:
        api = make(tmp_path, web.url)
        api.api_get("/api/security/token")
    assert "deep-secret-123456" not in api._clean("deep-secret-123456")


@pytest.mark.parametrize("name", ["login.js", "signin"])
def test_a_file_named_like_a_login_page_is_downloaded(tmp_path: Path, name: str) -> None:
    def answer(asked: Asked) -> Reply:
        if asked.path.startswith("/api/"):
            return said(ITEM)
        if asked.path.startswith("/store/"):
            return Reply(200, DATA, {"Content-Type": "application/octet-stream"})
        return Reply(302, "", {"Location": f"/store/{name}"})

    with service(answer) as web:
        api = make(tmp_path, web.url)
        api.download(f"libs/a/{name}", "out")
        assert api.api_get(f"/libs/a/{name}") is not None
    assert (tmp_path / "out").read_bytes() == DATA


def item_only(path: str) -> bytes | None:
    return json.dumps(ITEM).encode() if path.startswith("/api/") else None


@pytest.mark.parametrize(("wait", "kind"), [(0.0, "unavailable"), (5.0, "timeout")])
def test_a_download_that_stops_halfway(tmp_path: Path, wait: float, kind: str) -> None:
    (tmp_path / "x.jar").write_bytes(b"old")
    with halves(item_only, wait) as url, pytest.raises(DriverError) as error:
        make(tmp_path, url, timeout=0.5).download("libs/a/app.jar", "x.jar")
    assert error.value.kind == kind and "sent" not in error.value.data
    assert [p.name for p in tmp_path.iterdir() if p.is_file()] == ["x.jar"]
    assert (tmp_path / "x.jar").read_bytes() == b"old"


def test_a_download_that_cannot_connect(tmp_path: Path) -> None:
    (tmp_path / "x.jar").write_bytes(b"old")
    gone = f"http://127.0.0.1:{free_port()}/x"

    def answer(asked: Asked) -> Reply:
        return said(ITEM) if asked.path.startswith("/api/") else Reply(302, "", {"Location": gone})

    with service(answer) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).download("libs/a/app.jar", "x.jar")
    assert error.value.kind == "unavailable" and "sent" not in error.value.data
    assert [p.name for p in tmp_path.iterdir() if p.is_file()] == ["x.jar"]
    assert (tmp_path / "x.jar").read_bytes() == b"old"


def test_a_download_is_not_held_in_memory(tmp_path: Path) -> None:
    data = bytes(32 << 20)
    item = {"repo": "libs", "checksums": {"sha256": hashlib.sha256(data).hexdigest()}}

    def answer(asked: Asked) -> Reply:
        return said(item) if asked.path.startswith("/api/") else Reply(200, data)

    with service(answer) as web:
        api = make(tmp_path, web.url)
        tracemalloc.start()
        try:
            api.download("libs/big", "big")
            peak = tracemalloc.get_traced_memory()[1]
        finally:
            tracemalloc.stop()
    assert peak < 12 << 20


@pytest.mark.parametrize("old", [None, 0o644, 0o755])
def test_the_mode_of_a_download(tmp_path: Path, old: int | None) -> None:
    target = tmp_path / "x.jar"
    if old is not None:
        target.write_bytes(b"old")
        target.chmod(old)
    before = os.umask(0o022)
    try:
        with service(files) as web:
            make(tmp_path, web.url).download("libs/a/app.jar", "x.jar")
    finally:
        os.umask(before)
    assert target.stat().st_mode & 0o777 == (old or 0o644)


@pytest.mark.parametrize("old", [None, 0o600])
def test_the_partial_file_of_a_download_is_private(tmp_path: Path, old: int | None) -> None:
    target = tmp_path / "x.jar"
    if old is not None:
        target.write_bytes(b"old")
        target.chmod(old)
    seen: list[int] = []

    def answer(asked: Asked) -> Reply:
        if not asked.path.startswith("/api/"):
            seen.extend(part.stat().st_mode & 0o777 for part in tmp_path.glob(".*.part"))
        return files(asked)

    before = os.umask(0o022)
    try:
        with service(answer) as web:
            make(tmp_path, web.url).download("libs/a/app.jar", "x.jar")
    finally:
        os.umask(before)
    assert seen == [0o600]
    assert target.stat().st_mode & 0o777 == (old or 0o644)
    assert [p.name for p in tmp_path.iterdir() if p.name.startswith(".") and p.is_file()] == []


@pytest.mark.parametrize("to", [".", "./"])
def test_a_download_into_the_project_folder_itself(tmp_path: Path, to: str) -> None:
    with service(files) as web:
        got = make(tmp_path, web.url).download("libs/a/app.jar", to)
    assert got["path"] == str(tmp_path / "app.jar")
    assert (tmp_path / "app.jar").read_bytes() == DATA


def test_a_link_in_the_folder_that_leads_out_is_not_followed(tmp_path: Path) -> None:
    root = tmp_path / "project"
    (root / "out").mkdir(parents=True)
    (tmp_path / "secret").write_bytes(b"old")
    (root / "out" / "app.jar").symlink_to(tmp_path / "secret")
    with service(files) as web, pytest.raises(DriverError, match="leads out"):
        make(root, web.url).download("libs/a/app.jar", "out")
    assert (tmp_path / "secret").read_bytes() == b"old"


def test_a_read_during_a_deploy_does_not_send_its_file(tmp_path: Path) -> None:
    (tmp_path / "app.jar").write_bytes(DATA)
    there, go = threading.Event(), threading.Event()

    def answer(asked: Asked) -> Reply:
        if asked.method != "PUT":
            return said(ITEM)
        there.set()
        go.wait(5)
        return deployed(asked)

    with service(answer) as web, ThreadPoolExecutor(1) as other:
        api = make(tmp_path, web.url)
        slow = other.submit(api.deploy, "app.jar", "libs/a/app.jar")
        assert there.wait(5)
        assert api.item("libs/a/app.jar") == ITEM
        go.set()
        assert slow.result(10)["sha256"] == SHA
    (read,) = [asked for asked in web.asked if asked.method == "GET"]
    assert "transfer-encoding" not in read.headers
