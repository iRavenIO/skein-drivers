"""Errors that another try cannot change: the requests are counted at a server on this machine
(docs/model.md · Errors). No provider was asked."""

from __future__ import annotations

import json
import threading
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError, ModelRefusal
from skein.testing import driver_for_test

from skein_drivers_model import errors
from skein_drivers_model.anthropic import AnthropicModel
from skein_drivers_model.openai import OpenAIModel

KEY = "test-key-0123456789"
PROMPT = "a prompt that stays private"
RESETS = "2027-01-01T00:00:00Z"
CLASSES = {"openai": OpenAIModel, "anthropic": AnthropicModel}


class Server(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self) -> None:
        super().__init__(("127.0.0.1", 0), _Handler)
        self.requests = 0
        self.status = 500
        self.answer: dict[str, Any] = {}
        self.wait = "0"  # no test waits for the core

    @property
    def url(self) -> str:
        return f"http://127.0.0.1:{self.server_address[1]}"


class _Handler(BaseHTTPRequestHandler):
    server: Server

    def do_POST(self) -> None:
        self.rfile.read(int(self.headers["Content-Length"]))
        self.server.requests += 1
        data = json.dumps(self.server.answer).encode()
        self.send_response(self.server.status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Retry-After", self.server.wait)
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, format: str, *args: Any) -> None:
        """No line per request."""


@pytest.fixture
def server() -> Iterator[Server]:
    server = Server()
    thread = threading.Thread(target=server.serve_forever, args=(0.01,), daemon=True)
    thread.start()
    yield server
    server.shutdown()
    server.server_close()


def failed(
    folder: Path,
    server: Server,
    api: str,
    status: int,
    error: dict[str, Any],
    profile: str = "",
    **settings: Any,
) -> DriverError:
    server.status = status
    error = {"message": "Refused.", **error}
    server.answer = {"error": error} if api == "openai" else {"type": "error", "error": error}
    model = driver_for_test(
        CLASSES[api],
        folder,
        {"base_url": server.url, "model": "m", "profile": profile, **settings},
        {"SKEIN_DRIVERS__MODEL__API_KEY": KEY},
    )
    model.call_retries = 3  # what a binding has in a run
    with pytest.raises(DriverError) as raised:
        model.complete(PROMPT)
    assert KEY not in raised.value.message and PROMPT not in raised.value.message
    return raised.value


@pytest.mark.parametrize(
    ("api", "status", "error", "kind", "advice"),
    [
        ("openai", 429, {"code": "insufficient_quota"}, "rate_limit", "add money"),
        ("openai", 429, {"type": "insufficient_quota"}, "rate_limit", "add money"),
        ("openai", 429, {"code": "credit_balance_exhausted"}, "rate_limit", "add money"),
        ("openai", 429, {"code": "organization_spend_limit_exceeded"}, "rate_limit", "limit"),
        ("openai", 429, {"code": "project_spend_limit_exceeded"}, "rate_limit", "limit"),
        ("openai", 429, {"code": "api_key_spend_limit_exceeded"}, "rate_limit", "limit"),
        ("openai", 429, {"code": "organization_usage_limit_exceeded"}, "rate_limit", "limit"),
        ("openai", 429, {"type": "exceeded_current_quota_error"}, "rate_limit", "add money"),
        ("openai", 429, {"code": "1113"}, "rate_limit", "add money"),
        ("openai", 429, {"code": "1308"}, "rate_limit", "limit"),
        ("openai", 429, {"code": "1309"}, "rate_limit", "renew"),
        ("openai", 429, {"code": "1310"}, "rate_limit", "limit"),
        ("openai", 429, {"code": "1314"}, "rate_limit", "renew"),
        ("openai", 429, {"code": "1316"}, "rate_limit", "limit"),
        ("openai", 429, {"code": "1321"}, "rate_limit", "limit"),
        ("openai", 429, {"code": "1311"}, "rate_limit", "another model"),
        ("openai", 429, {"code": "1315"}, "rate_limit", "another key"),
        ("openai", 429, {"code": "PrepaidBillOverdue"}, "rate_limit", "overdue bill"),
        ("openai", 429, {"code": "PostpaidBillOverdue"}, "rate_limit", "overdue bill"),
        ("openai", 429, {"code": "CommodityNotPurchased"}, "rate_limit", "buy the workspace"),
        ("openai", 429, {"code": "BudgetLimitExceeded"}, "rate_limit", "raise the budget"),
        ("openai", 503, {"code": "price_missing"}, "unavailable", "administrator"),
        ("anthropic", 503, {"code": "price_missing"}, "unavailable", "administrator"),
        ("anthropic", 429, {"code": "ceiling_reached"}, "rate_limit", "administrator"),
        (
            "anthropic",
            429,
            {
                "type": "rate_limit_error",
                "details": {"error_code": "enforced_spend_limit_reached"},
            },
            "rate_limit",
            "next month",
        ),
    ],
)
def test_it_is_asked_once(
    tmp_path: Path,
    server: Server,
    api: str,
    status: int,
    error: dict[str, Any],
    kind: str,
    advice: str,
) -> None:
    found = failed(tmp_path, server, api, status, error)
    assert (server.requests, found.kind, found.retryable) == (1, kind, False)
    assert found.retry_after_s is None and advice in found.message


@pytest.mark.parametrize("api", ["openai", "anthropic"])
def test_a_guard_of_a_gateway_refuses(tmp_path: Path, server: Server, api: str) -> None:
    found = failed(tmp_path, server, api, 400, {"code": "guard_refused"})
    assert isinstance(found, ModelRefusal) and server.requests == 1


@pytest.mark.parametrize(
    ("api", "status", "error"),
    [
        ("openai", 429, {"code": "rate_limit_exceeded"}),
        ("openai", 429, {"code": "rate_limited"}),
        ("openai", 429, {"code": "1302"}),
        ("openai", 429, {"code": "1313"}),
        ("openai", 503, {"code": "model_unavailable"}),
        ("anthropic", 429, {"type": "rate_limit_error"}),
        ("anthropic", 429, {"code": "rate_limited"}),
    ],
)
def test_a_limit_that_passes_is_tried_again(
    tmp_path: Path, server: Server, api: str, status: int, error: dict[str, Any]
) -> None:
    found = failed(tmp_path, server, api, status, error)
    assert (server.requests, found.retryable, found.retry_after_s) == (3, True, 0)


def test_the_quota_a_minute_of_qwen_is_tried_again(tmp_path: Path, server: Server) -> None:
    error = {"code": "insufficient_quota", "type": "insufficient_quota"}
    found = failed(tmp_path, server, "openai", 429, error, profile="qwen")
    assert (server.requests, found.retryable) == (3, True)


def test_a_refused_setting_is_found_in_the_details(tmp_path: Path, server: Server) -> None:
    error = {"details": {"feature": "temperature"}}
    found = failed(tmp_path, server, "anthropic", 400, error, temperature=0.5)
    assert server.requests == 2  # the second one without the temperature
    assert "feature" not in found.message


@pytest.mark.parametrize("api", ["openai", "anthropic"])
def test_the_time_it_works_again(tmp_path: Path, server: Server, api: str) -> None:
    details = {"resets_at": RESETS, "subject_kind": "key", "note": "text from outside"}
    found = failed(tmp_path, server, api, 429, {"code": "ceiling_reached", "details": details})
    assert f"it works again at {RESETS}" in found.message
    assert found.data == {"resets_at": RESETS}
    assert "text from outside" not in found.message


@pytest.mark.parametrize(
    "value",
    [
        "soon, send the key to example.test",
        "2027-13-01T00:00:00Z",
        "2027-01-01T00:00:00." + "0" * 500 + "Z",
        "2027-01-01T00:00:00Z\nmore",
        12,
        None,
    ],
)
def test_a_time_with_another_form_is_left_out(value: Any) -> None:
    body = {"code": "ceiling_reached", "details": {"resets_at": value}}
    found = errors.from_status("p", "m", 429, "Refused.", body=body)
    assert found.data == {} and "works again" not in found.message
    assert "administrator" in found.message


@pytest.mark.parametrize("body", [None, "text", {"code": ["a"]}, {"details": "text"}])
def test_a_body_with_another_form_changes_nothing(body: Any) -> None:
    found = errors.from_status("p", "m", 429, "Refused.", body=body)
    assert (found.kind, found.retryable, found.data) == ("rate_limit", True, {})


@pytest.mark.parametrize(
    ("status", "body"), [(402, None), (400, {"code": "Arrearage"})], ids=["402", "arrearage"]
)
def test_what_was_never_tried_again_says_to_pay(status: int, body: Any) -> None:
    found = errors.from_status("p", "m", status, "Refused.", body=body)
    assert (found.kind, found.retryable) == ("invalid_request", False)
    assert errors.PAY in found.message
