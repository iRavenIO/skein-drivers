"""A file that is downloaded goes through a file on disk (docs/openapi.md · Files)."""

from __future__ import annotations

import contextlib
import hashlib
import os
import socket
import threading
import time
from collections.abc import Iterator, Mapping
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

import pytest
from pets import Asked, PetsApi, Reply, service
from skein.sdk.driver import DriverError
from test_runtime import TOKEN, make

DATA = b"PK\x03\x04" + bytes(range(256)) * 100
SHA = hashlib.sha256(DATA).hexdigest()


class Saver(PetsApi):
    """A raw call that writes what it gets into `to`."""

    to: Path
    given: dict[str, Any] = {}

    def _raw(self, method: str, given: Mapping[str, Any]) -> Any:
        with self._client() as client:
            url = self._address("", given["path"])
            return self._save(client, method, url, [], None, self.to, **self.given)


def saver(root: Path, url: str, **settings: Any) -> Saver:
    found = make(root, url, Saver, **settings)
    assert isinstance(found, Saver)
    return found


def fetch(api: Saver, to: Path, **given: Any) -> Any:
    api.to, api.given = to, given
    return api.api_get("/files/a.zip")


def good(asked: Asked) -> Reply:
    return Reply(200, DATA, {"Content-Type": "application/zip"})


def old_file(root: Path) -> None:
    (root / "out").mkdir()
    (root / "out" / "a.zip").write_bytes(b"old")


def names(folder: Path) -> list[str]:
    return sorted(path.name for path in folder.iterdir())


def test_a_download_is_written_with_its_size_and_sha256(tmp_path: Path) -> None:
    with service(good) as web:
        got = fetch(saver(tmp_path, web.url), tmp_path / "out" / "a.zip")
    assert got == {"path": str(tmp_path / "out" / "a.zip"), "size": len(DATA), "sha256": SHA}
    assert (tmp_path / "out" / "a.zip").read_bytes() == DATA
    assert names(tmp_path / "out") == ["a.zip"]
    assert web.asked[0].headers["accept-encoding"] == "identity"


@pytest.mark.parametrize("status", [204, 404, 500])
def test_an_answer_that_is_no_file_leaves_the_old_one(tmp_path: Path, status: int) -> None:
    old_file(tmp_path)
    with service(lambda asked: Reply(status)) as web, pytest.raises(DriverError):
        fetch(saver(tmp_path, web.url), tmp_path / "out" / "a.zip")
    assert (
        names(tmp_path / "out") == ["a.zip"] and (tmp_path / "out" / "a.zip").read_bytes() == b"old"
    )


def test_a_wrong_checksum_leaves_the_old_file(tmp_path: Path) -> None:
    old_file(tmp_path)
    checksum = ("sha1", "0" * 40, "the file does not have the SHA-1 it should")
    with service(good) as web, pytest.raises(DriverError, match="SHA-1 it should"):
        fetch(saver(tmp_path, web.url), tmp_path / "out" / "a.zip", checksum=checksum)
    assert (
        names(tmp_path / "out") == ["a.zip"] and (tmp_path / "out" / "a.zip").read_bytes() == b"old"
    )


class Halfway(BaseHTTPRequestHandler):
    """A part of what Content-Length announces, then nothing: the connection drops at once, or
    stays quiet for `wait` seconds."""

    wait = 0.0

    def do_GET(self) -> None:
        self.send_response(200)
        self.send_header("Content-Length", "100")
        self.end_headers()
        self.wfile.write(b"x" * 10)
        self.wfile.flush()
        time.sleep(self.wait)

    def log_message(self, format: str, *args: Any) -> None:
        return


@contextlib.contextmanager
def halfway(wait: float) -> Iterator[str]:
    handler = type("Waiting", (Halfway,), {"wait": wait})
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()


@pytest.mark.parametrize("wait", [0.0, 2.0])
def test_a_download_that_stops_halfway(tmp_path: Path, wait: float) -> None:
    old_file(tmp_path)
    with halfway(wait) as url, pytest.raises(DriverError) as error:
        fetch(saver(tmp_path, url, timeout=0.5), tmp_path / "out" / "a.zip")
    assert error.value.kind == ("timeout" if wait else "unavailable")
    assert names(tmp_path / "out") == ["a.zip"]
    assert (tmp_path / "out" / "a.zip").read_bytes() == b"old"


def test_a_download_that_cannot_connect(tmp_path: Path) -> None:
    with socket.socket() as taken:
        taken.bind(("127.0.0.1", 0))
        port = taken.getsockname()[1]
    with pytest.raises(DriverError) as error:
        fetch(saver(tmp_path, f"http://127.0.0.1:{port}"), tmp_path / "out" / "a.zip")
    assert error.value.kind == "unavailable" and error.value.data["sent"] is False
    assert names(tmp_path / "out") == []


def test_a_redirect_takes_the_token_to_its_own_host_only(tmp_path: Path) -> None:
    with service(good) as store:

        def answer(asked: Asked) -> Reply:
            if asked.path == "/files/a.zip":
                return Reply(302, "", {"Location": "/login"})
            return Reply(302, "", {"Location": f"{store.url}/signed"})

        with service(answer) as web:
            api: Any = saver(tmp_path, web.url)
            api.login_paths = ("/login",)  # a file is not judged by where it lies
            fetch(api, tmp_path / "out" / "a.zip")
    assert web.asked[1].headers["authorization"] == f"Bearer {TOKEN}"
    assert "authorization" not in store.asked[0].headers
    assert (tmp_path / "out" / "a.zip").read_bytes() == DATA


@pytest.mark.parametrize("old", [None, 0o600, 0o755])
def test_private_while_written_then_the_mode_of_old_or_umask(
    tmp_path: Path, old: int | None
) -> None:
    target = tmp_path / "out" / "a.zip"
    target.parent.mkdir()
    if old is not None:
        target.write_bytes(b"old")
        target.chmod(old)
    seen: list[int] = []

    def answer(asked: Asked) -> Reply:
        seen.extend(part.stat().st_mode & 0o777 for part in target.parent.glob(".*.part"))
        return good(asked)

    before = os.umask(0o022)
    try:
        with service(answer) as web:
            fetch(saver(tmp_path, web.url), target)
    finally:
        os.umask(before)
    assert seen == [0o600]
    assert target.stat().st_mode & 0o777 == (old or 0o644)


def test_a_folder_is_no_file_and_nothing_is_asked(tmp_path: Path) -> None:
    with service(good) as web, pytest.raises(DriverError, match="name a file"):
        fetch(saver(tmp_path, web.url), tmp_path)
    assert web.asked == []


def test_no_secret_in_the_message(tmp_path: Path) -> None:
    reply = Reply(401, f'{{"message": "bad token {TOKEN}"}}')
    with service(lambda asked: reply) as web, pytest.raises(DriverError) as error:
        fetch(saver(tmp_path, web.url), tmp_path / "out" / "a.zip")
    assert TOKEN not in str(error.value)
