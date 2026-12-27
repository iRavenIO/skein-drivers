"""`api_download`: what `api_get` reads, into a file (docs/openapi.md · Files)."""

from __future__ import annotations

import contextlib
import hashlib
import socket
import threading
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

import pytest
from pets import Asked, PetsApi, Reply, service
from skein.sdk.driver import DriverError
from test_runtime import TOKEN, make

from skein_drivers_openapi import RequestConfig, flags

Config: Any = RequestConfig

DATA = bytes(range(256)) * 8192  # 2 MB
SHA = hashlib.sha256(DATA).hexdigest()
KIND = {"Content-Type": "application/octet-stream"}


def good(asked: Asked) -> Reply:
    return Reply(200, DATA, KIND)


def test_it_saves_and_gives_path_size_and_sha256(tmp_path: Path) -> None:
    with service(good) as web:
        api = make(tmp_path, web.url)
        got = api.api_download("/files/a", "out/a", query={"v": 2}, sha256=SHA.upper())
    assert got == {"path": str(tmp_path / "out" / "a"), "size": len(DATA), "sha256": SHA}
    assert (tmp_path / "out" / "a").read_bytes() == DATA
    asked = web.asked[0]
    assert (asked.method, asked.path, asked.query) == ("GET", "/files/a", [("v", "2")])
    assert asked.headers["authorization"] == f"Bearer {TOKEN}"
    assert asked.headers["accept-encoding"] == "identity"


def test_it_is_repeated_but_not_in_a_dry_run() -> None:
    assert flags(PetsApi)["api_download"] == "idempotent"


@pytest.mark.parametrize("sha256", ["0" * 64, "short"])
def test_a_wrong_sha256_leaves_the_old_file(tmp_path: Path, sha256: str) -> None:
    (tmp_path / "a").write_bytes(b"old")
    with service(good) as web, pytest.raises(DriverError, match="SHA-256"):
        make(tmp_path, web.url).api_download("/files/a", "a", sha256=sha256)
    assert (tmp_path / "a").read_bytes() == b"old" and not list(tmp_path.glob(".*.part"))


def test_the_paths_that_api_get_refuses_are_refused(tmp_path: Path) -> None:
    with service(good) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).api_download("/a/../b", "out")
    assert error.value.data["sent"] is False and web.asked == []


def test_a_redirect_to_a_login_page_is_auth_as_for_api_get(tmp_path: Path) -> None:
    with service(lambda asked: Reply(302, "", {"Location": "/login"})) as web:
        api: Any = make(tmp_path, web.url)
        api.login_paths = ("/login",)
        with pytest.raises(DriverError) as error:
            api.api_download("/files/a", "out")
    assert error.value.kind == "auth" and not (tmp_path / "out").exists()


def test_the_token_goes_to_its_own_host_only(tmp_path: Path) -> None:
    with (
        service(good) as store,
        service(lambda asked: Reply(302, "", {"Location": f"{store.url}/s"})) as web,
    ):
        make(tmp_path, web.url).api_download("/files/a", "out")
    assert "authorization" not in store.asked[0].headers
    assert (tmp_path / "out").read_bytes() == DATA


@pytest.mark.parametrize("to", ["../out.zip", "a/../../out.zip", ""])
def test_a_relative_path_that_leads_out_is_refused(tmp_path: Path, to: str) -> None:
    root = tmp_path / "project"
    root.mkdir()
    with service(good) as web, pytest.raises(DriverError) as error:
        make(root, web.url).api_download("/files/a", to)
    assert error.value.kind == "invalid_request" and web.asked == []
    assert not (tmp_path / "out.zip").exists()


def test_a_link_that_leads_out_is_refused(tmp_path: Path) -> None:
    root = tmp_path / "project"
    root.mkdir()
    (root / "out").symlink_to(tmp_path)
    with service(good) as web, pytest.raises(DriverError, match="leads out"):
        make(root, web.url).api_download("/files/a", "out/a")
    assert web.asked == []


def test_an_absolute_path_is_taken_as_it_is(tmp_path: Path) -> None:
    root = tmp_path / "project"
    root.mkdir()
    with service(good) as web:
        make(root, web.url).api_download("/files/a", str(tmp_path / "job" / "a"))
    assert (tmp_path / "job" / "a").read_bytes() == DATA


def test_a_link_stays_and_its_target_is_written(tmp_path: Path) -> None:
    (tmp_path / "real").write_bytes(b"old")
    (tmp_path / "real").chmod(0o640)
    (tmp_path / "link").symlink_to("real")
    with service(good) as web:
        got = make(tmp_path, web.url).api_download("/files/a", "link")
    assert got["path"] == str(tmp_path / "link")
    assert (tmp_path / "link").is_symlink() and (tmp_path / "real").read_bytes() == DATA
    assert (tmp_path / "real").stat().st_mode & 0o777 == 0o640


def test_two_calls_at_once_do_not_mix(tmp_path: Path) -> None:
    there, go = threading.Event(), threading.Event()

    def answer(asked: Asked) -> Reply:
        if asked.path == "/slow":
            there.set()
            go.wait(5)
            return Reply(302, "", {"Location": "/slow-file"})
        if asked.path == "/slow-file":
            return Reply(200, b"slow", KIND)
        if asked.path == "/plain":
            return Reply(200, '{"a": 1}')
        return Reply(200, DATA, KIND)

    with service(answer) as web, ThreadPoolExecutor(1) as other:
        api = make(tmp_path, web.url)
        slow = other.submit(api.api_download, "/slow", "slow")
        assert there.wait(5)
        assert api.api_get("/plain") == {"a": 1}
        assert api.api_download("/fast", "fast")["size"] == len(DATA)
        go.set()
        got = slow.result(10)
    assert got["size"] == 4 and (tmp_path / "slow").read_bytes() == b"slow"
    assert (tmp_path / "fast").read_bytes() == DATA


def test_a_refused_connection_sent_nothing(tmp_path: Path) -> None:
    with socket.socket() as taken:
        taken.bind(("127.0.0.1", 0))
        port = taken.getsockname()[1]
    with pytest.raises(DriverError) as error:
        make(tmp_path, f"http://127.0.0.1:{port}").api_download("/a", "out")
    assert error.value.kind == "unavailable" and error.value.data["sent"] is False


# ---- the limit of what is read into memory ------------------------------------------------


class Unannounced(BaseHTTPRequestHandler):
    """An answer whose end is the end of the connection: it says no length."""

    def do_GET(self) -> None:
        self.send_response(200)
        self.send_header("Content-Type", "application/octet-stream")
        self.end_headers()
        with contextlib.suppress(OSError):  # the client stops reading
            self.wfile.write(DATA)

    def log_message(self, format: str, *args: Any) -> None:
        return


@contextlib.contextmanager
def unannounced() -> Iterator[str]:
    server = ThreadingHTTPServer(("127.0.0.1", 0), Unannounced)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()


@pytest.mark.parametrize("announced", [True, False])
def test_an_answer_above_the_limit_names_api_download(tmp_path: Path, announced: bool) -> None:
    with contextlib.ExitStack() as open_:
        if announced:
            url = open_.enter_context(service(good)).url
        else:
            url = open_.enter_context(unannounced())
        api = make(tmp_path, url, max_answer_mb=1)
        with pytest.raises(DriverError, match="api_download") as error:
            api.api_get("/a")
        assert api.api_download("/a", "out")["size"] == len(DATA)
    assert error.value.kind == "invalid_request" and "max_answer_mb" in str(error.value)


def test_a_post_above_the_limit_names_the_setting_only(tmp_path: Path) -> None:
    with service(good) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url, max_answer_mb=1).api_post("/a")
    assert "max_answer_mb" in str(error.value) and "api_download" not in str(error.value)


def test_the_limit_is_64_mb() -> None:
    assert Config(base_url="https://pets.example", auth="none").max_answer_mb == 64
    with pytest.raises(ValueError, match="max_answer_mb"):
        Config(base_url="https://pets.example", auth="none", max_answer_mb=0)
