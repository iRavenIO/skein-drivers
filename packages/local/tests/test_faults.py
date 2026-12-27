"""Requests and answers that are no use."""

from __future__ import annotations

import http.client
import threading
from collections.abc import Iterator
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from skein_drivers_local.ollama import _Api
from skein_drivers_local.transformers import _Server


class Model:
    def forecast(self, series: object, horizon: int, *given: object) -> list[float]:
        return [float("nan")] * horizon


@contextmanager
def served(server: ThreadingHTTPServer) -> Iterator[int]:
    threading.Thread(target=server.serve_forever, args=(0.05,), daemon=True).start()
    try:
        yield server.server_address[1]
    finally:
        server.shutdown()
        server.server_close()


def post(port: int, body: bytes, length: str) -> int:
    connection = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    try:
        connection.putrequest("POST", "/v1/forecast")
        connection.putheader("Content-Length", length)
        connection.endheaders(body)
        return connection.getresponse().status
    finally:
        connection.close()


def test_a_length_below_zero_is_refused_at_once() -> None:
    notes: list[str] = []
    with served(_Server(("127.0.0.1", 0), Model(), "m", notes.append)) as port:  # type: ignore[arg-type]
        assert post(port, b"", "-1") == 400


def test_values_that_are_no_numbers_are_a_fault_of_the_server() -> None:
    notes: list[str] = []
    body = b'{"series": [1], "horizon": 1, "covariates": {}, "quantiles": [0.5]}'
    with served(_Server(("127.0.0.1", 0), Model(), "m", notes.append)) as port:  # type: ignore[arg-type]
        assert post(port, body, str(len(body))) == 500
    assert notes


class _Number(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        self.send_response(200)
        self.send_header("Content-Length", "2")
        self.end_headers()
        self.wfile.write(b"42")

    def log_message(self, *found: object) -> None:
        pass


def test_a_server_that_answers_a_number_is_no_ollama() -> None:
    with served(ThreadingHTTPServer(("127.0.0.1", 0), _Number)) as port:
        assert _Api("127.0.0.1", port).answers() is False
