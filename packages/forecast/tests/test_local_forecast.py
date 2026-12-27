"""`LocalForecast`: the contract over HTTP, against a server of the test (docs/forecast.md · The API
of a local model)."""

from __future__ import annotations

import json
import threading
import time
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test
from skein.testing.services import free_port

from skein_drivers_forecast import Forecast
from skein_drivers_forecast.local import LocalForecast

SAMPLES = Path(__file__).parent.parent / "fixtures" / "forecast.yaml"


class Server(ThreadingHTTPServer):
    """Answers with the last value, a little more for a higher quantile."""

    daemon_threads = True

    def __init__(self) -> None:
        super().__init__(("127.0.0.1", 0), _Handler)
        self.seen: list[dict[str, Any]] = []
        self.answer: tuple[int, bytes] | None = None  # in place of the forecast
        self.slow_s = 0.0

    @property
    def url(self) -> str:
        return f"http://127.0.0.1:{self.server_address[1]}"


class _Handler(BaseHTTPRequestHandler):
    server: Server

    def do_POST(self) -> None:
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.seen.append({"path": self.path, **body})
        time.sleep(self.server.slow_s)
        series = body["series"]
        last = (series if isinstance(series, list) else next(iter(series.values())))[-1]
        values = [[last + q] * body["horizon"] for q in body["quantiles"]]
        good = {"quantiles": body["quantiles"], "values": values, "model": "tiny@1"}
        status, data = self.server.answer or (200, json.dumps(good).encode())
        self.send_response(status)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format: str, *args: Any) -> None:
        """No line per request."""


@pytest.fixture
def server() -> Iterator[Server]:
    made = Server()
    threading.Thread(target=made.serve_forever, args=(0.05,), daemon=True).start()
    yield made
    made.shutdown()
    made.server_close()


def driver(url: str, folder: Path, **settings: Any) -> LocalForecast:
    return driver_for_test(LocalForecast, root=folder, settings={"base_url": url, **settings})


class TestLocalForecast(
    contract_suite(  # type: ignore[misc]
        Forecast,
        lambda: driver(TestLocalForecast.url, TestLocalForecast.folder),
        samples=SAMPLES,
    )
):
    url = ""
    folder = Path()

    @pytest.fixture(autouse=True)
    def _served(self, server: Server, tmp_path: Path) -> None:
        type(self).url, type(self).folder = server.url, tmp_path


def test_a_forecast(server: Server, tmp_path: Path) -> None:
    result = driver(server.url, tmp_path).forecast([1, 2.5], 3, quantiles=(0.1, 0.9))
    assert result.quantiles == {0.1: [2.6] * 3, 0.9: [3.4] * 3}
    assert (result.horizon, result.model) == (3, "tiny@1")
    assert server.seen == [
        {
            "path": "/v1/forecast",
            "series": [1, 2.5],
            "horizon": 3,
            "covariates": {},
            "quantiles": [0.1, 0.9],
        }
    ]


def test_several_series_and_covariates(server: Server, tmp_path: Path) -> None:
    driver(server.url, tmp_path).forecast(
        {"sales": (1, 2), "visits": (3, 4)}, 1, covariates={"holiday": (0, 0, 1)}
    )
    assert server.seen[0]["series"] == {"sales": [1, 2], "visits": [3, 4]}
    assert server.seen[0]["covariates"] == {"holiday": [0, 0, 1]}


def test_the_log_has_no_values(server: Server, tmp_path: Path) -> None:
    made: Any = driver(server.url, tmp_path)
    made.forecast([12345.5], 2)
    (record,) = made.log.records
    assert record["fields"]["model"] == "tiny@1" and record["fields"]["horizon"] == 2
    assert "12345.5" not in json.dumps(record)


@pytest.mark.parametrize(
    ("status", "body", "kind", "message"),
    [
        (400, {"error": "quantile 0.001 is outside"}, "invalid_request", "0.001 is outside"),
        (413, {"error": "too large"}, "invalid_request", "too large"),
        (404, {"error": "no such path"}, "not_found", "no such path"),
        (401, {}, "auth", "status 401"),
        (429, {}, "rate_limit", "status 429"),
        (500, {"error": "the model failed"}, "unavailable", "the model failed"),
        (503, "<html>", "unavailable", "status 503"),
    ],
)
def test_an_error_of_the_server(
    server: Server, tmp_path: Path, status: int, body: Any, kind: str, message: str
) -> None:
    server.answer = (status, json.dumps(body).encode())
    with pytest.raises(DriverError) as error:
        driver(server.url, tmp_path).forecast([1.0], 1)
    assert error.value.kind == kind and message in error.value.message
    assert error.value.data == {"status": status}


GOOD = {"quantiles": [0.5], "values": [[1.0, 2.0]], "model": "m"}


@pytest.mark.parametrize(
    "answer",
    [
        b"<html>",
        b"[]",
        b"{}",
        json.dumps({**GOOD, "values": [[1.0]]}).encode(),
        json.dumps({**GOOD, "values": []}).encode(),
        json.dumps({**GOOD, "values": [[1.0, None]]}).encode(),
        json.dumps({**GOOD, "values": [[1.0, float("nan")]]}).encode(),
        json.dumps({**GOOD, "quantiles": [0.4]}).encode(),
    ],
)
def test_an_answer_that_is_no_forecast(server: Server, tmp_path: Path, answer: bytes) -> None:
    server.answer = (200, answer)
    with pytest.raises(DriverError, match="is no forecast") as error:
        driver(server.url, tmp_path).forecast([1.0], 2, quantiles=(0.5,))
    assert error.value.kind == "invalid_request"


def test_nobody_answers(tmp_path: Path) -> None:
    with pytest.raises(DriverError) as error:
        driver(f"http://127.0.0.1:{free_port()}", tmp_path).forecast([1.0], 1)
    assert (error.value.kind, error.value.data) == ("unavailable", {"sent": False})


def test_an_answer_that_takes_too_long(server: Server, tmp_path: Path) -> None:
    server.slow_s = 1.0
    with pytest.raises(DriverError, match=r"no answer in 0\.1 s") as error:
        driver(server.url, tmp_path, timeout_s=0.1).forecast([1.0], 1)
    assert error.value.kind == "timeout" and "sent" not in error.value.data


def test_a_proxy_is_not_asked(
    server: Server, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("http_proxy", "http://127.0.0.1:1")
    assert driver(server.url, tmp_path).forecast([1.0], 1).model == "tiny@1"


@pytest.mark.parametrize("url", ["127.0.0.1:80", "ftp://host", "http://", "http://host:many"])
def test_a_wrong_address(tmp_path: Path, url: str) -> None:
    with pytest.raises(ValueError, match="base_url"):
        driver(url, tmp_path)


@pytest.mark.parametrize(
    "address",
    [
        "http://me:hidden@127.0.0.1:{port}/a?key=hidden",
        "http://me:hid/den@127.0.0.1:{port}",
        "http://me:hid//den@127.0.0.1:{port}",
        "http://127.0.0.1:{port}/?to=http://a&key=hidden",
    ],
)
def test_no_text_has_the_name_password_or_query_of_base_url(tmp_path: Path, address: str) -> None:
    address = address.format(port=free_port())
    with pytest.raises(Exception, match="127.0.0.1") as error:
        driver(address, tmp_path).forecast([1, 2], 1)
    assert "hid" not in str(error.value) and "me:" not in str(error.value)
