"""A small driver in the shape the generator writes, and the server it talks to."""

from __future__ import annotations

import threading
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any, ClassVar
from urllib.parse import parse_qsl, urlsplit

from skein import Driver, capability

from skein_drivers_openapi import OpenApiDriver


class Pets(Driver):
    """Pets, for the tests."""

    server: ClassVar[str] = "https://pets.example"
    operations: ClassVar[dict[str, dict[str, Any]]] = {
        "list_pets": {
            "method": "GET",
            "path": "/pets",
            "params": {
                "tags": "query tags",
                "ids": "query.csv ids",
                "where": "query.deep where",
                "tame": "query tame",
                "page": "query page",
                "cursor": "query cursor",
                "per_page": "query per_page",
            },
        },
        "get_pet": {"method": "GET", "path": "/pets/{petId}", "params": {"pet_id": "path petId"}},
        "add_pet": {
            "method": "POST",
            "path": "/pets",
            "params": {"trace": "header X-Trace"},
            "body": "application/json",
        },
        "replace_pet": {
            "method": "PUT",
            "path": "/pets/{petId}",
            "params": {"pet_id": "path petId"},
            "body": "application/json",
        },
        "add_photo": {"method": "POST", "path": "/photos", "body": "multipart/form-data"},
        "add_form": {
            "method": "POST",
            "path": "/form",
            "body": "application/x-www-form-urlencoded",
        },
        "add_file": {
            "method": "POST",
            "path": "/files",
            "body": "application/octet-stream",
            "server": "https://uploads.example",
        },
    }

    @capability(read_only=True)
    def list_pets(
        self,
        tags: list[str] | None = None,
        ids: list[int] | None = None,
        where: dict[str, Any] | None = None,
        tame: bool | None = None,
        page: int | None = None,
        cursor: str | None = None,
        per_page: int | None = None,
    ) -> Any:
        """The pets."""
        raise NotImplementedError

    @capability(read_only=True)
    def get_pet(self, pet_id: str) -> Any:
        """One pet."""
        raise NotImplementedError

    @capability()
    def add_pet(self, body: dict[str, Any], trace: str | None = None) -> Any:
        """Add a pet."""
        raise NotImplementedError

    @capability(idempotent=True)
    def replace_pet(self, pet_id: str, body: dict[str, Any]) -> Any:
        """Replace a pet."""
        raise NotImplementedError

    @capability()
    def add_photo(self, body: dict[str, Any]) -> Any:
        """Add a photo."""
        raise NotImplementedError

    @capability()
    def add_form(self, body: dict[str, Any]) -> Any:
        """Send a form."""
        raise NotImplementedError

    @capability()
    def add_file(self, body: bytes) -> Any:
        """Send a file."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        """Send one `GET` request."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_download(
        self, path: str, to: str, query: dict[str, Any] | None = None, sha256: str | None = None
    ) -> Any:
        """Save what `api_get` would read into the file `to`."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_head(self, path: str, params: dict[str, Any] | None = None) -> Any:
        """Send one `HEAD` request."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_put(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send one `PUT` request."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_delete(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send one `DELETE` request."""
        raise NotImplementedError

    @capability()
    def api_post(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send one `POST` request."""
        raise NotImplementedError

    @capability()
    def api_patch(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """Send one `PATCH` request."""
        raise NotImplementedError


class PetsApi(Pets, OpenApiDriver):
    """The real driver."""


@dataclass
class Asked:
    """A request the server got."""

    method: str
    path: str
    query: list[tuple[str, str]]
    headers: dict[str, str]
    body: bytes


@dataclass
class Reply:
    status: int = 200
    body: bytes | str = b"{}"
    headers: dict[str, str] = field(default_factory=lambda: {"Content-Type": "application/json"})
    delay: float = 0.0


Answer = Callable[[Asked], Reply]


@dataclass
class Service:
    url: str
    asked: list[Asked]


@contextmanager
def service(answer: Answer) -> Iterator[Service]:
    """A server on this machine that answers with `answer` and keeps what it was asked."""
    asked: list[Asked] = []
    stop = threading.Event()

    class Handler(BaseHTTPRequestHandler):
        def _any(self) -> None:
            length = int(self.headers.get("Content-Length") or 0)
            address = urlsplit(self.path)
            request = Asked(
                self.command,
                address.path,
                parse_qsl(address.query, keep_blank_values=True),
                {name.lower(): value for name, value in self.headers.items()},
                self.rfile.read(length),
            )
            asked.append(request)
            reply = answer(request)
            stop.wait(reply.delay)
            body = reply.body.encode() if isinstance(reply.body, str) else reply.body
            try:
                self.send_response(reply.status)
                for name, value in reply.headers.items():
                    self.send_header(name, value)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                if self.command != "HEAD":
                    self.wfile.write(body)
            except OSError:
                return  # the client gave up

        do_GET = do_HEAD = do_PUT = do_POST = do_PATCH = do_DELETE = _any

        def log_message(self, format: str, *args: Any) -> None:
            return

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.02})
    thread.start()
    try:
        yield Service(f"http://127.0.0.1:{server.server_address[1]}", asked)
    finally:
        stop.set()
        server.shutdown()
        thread.join()
        server.server_close()
