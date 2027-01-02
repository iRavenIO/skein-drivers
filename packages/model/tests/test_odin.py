"""The profile `odin` against a server on this machine that answers as the code of Huginn does,
the model gateway of Odin (docs/model.md · Odin). No running Odin was asked."""

from __future__ import annotations

import json
import threading
from collections.abc import Iterator
from dataclasses import dataclass
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

import pytest
from skein.sdk import retry
from skein.sdk.driver import DriverError, ModelRefusal
from skein.testing import driver_for_test

from skein_drivers_model.compatible import profiles
from skein_drivers_model.contract import Left
from skein_drivers_model.openai import OpenAIModel

KEY = "odk_test-key-0123456789"
SCHEMA = {"type": "object", "properties": {"ok": {"type": "boolean"}}, "required": ["ok"]}


def completion(content: str) -> dict[str, Any]:
    """A whole answer; Huginn puts the name that was asked for in `model`."""
    return {
        "id": "chatcmpl-1",
        "object": "chat.completion",
        "created": 1,
        "model": "fast",
        "choices": [
            {
                "index": 0,
                "message": {"role": "assistant", "content": content},
                "finish_reason": "stop",
            }
        ],
        "usage": {"prompt_tokens": 4, "completion_tokens": 2, "total_tokens": 6},
    }


def refusal_of_a_route(code: str, message: str) -> dict[str, Any]:
    """What the sign-in in front of every route writes."""
    return {"error": {"code": code, "details": {}, "message": message, "request_id": "rqs_1"}}


def refusal_of_a_call(
    status: int, code: str, message: str, details: dict[str, Any] | None = None
) -> dict[str, Any]:
    """What the gateway writes: the form of OpenAI, with `details` when there are some."""
    kind = "rate_limit_error" if status == 429 else "invalid_request_error"
    if status >= 500:
        kind = "service_unavailable_error"
    error: dict[str, Any] = {
        "message": message,
        "type": kind,
        "param": None,
        "code": code,
    }
    if details:
        error["details"] = details
    return {"error": error}


class Server(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self) -> None:
        super().__init__(("127.0.0.1", 0), _Handler)
        self.seen: list[dict[str, Any]] = []
        self.answer: tuple[int, dict[str, Any], dict[str, str]] = (200, completion("Hello"), {})

    @property
    def url(self) -> str:
        return f"http://127.0.0.1:{self.server_address[1]}/huginn/v1"


class _Handler(BaseHTTPRequestHandler):
    server: Server

    def do_POST(self) -> None:
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.seen.append(
            {
                "path": self.path,
                "key": self.headers["Authorization"],
                "body": body,
                "headers": dict(self.headers),
            }
        )
        status, answer, headers = self.server.answer
        data = json.dumps(answer).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        for name, value in headers.items():
            self.send_header(name, value)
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


def make(folder: Path, server: Server, **settings: Any) -> Any:
    return driver_for_test(
        OpenAIModel,
        folder,
        {
            "profile": "odin",
            "base_url": server.url,
            "model": "fast",
            "embedding_model": "embed",
            **settings,
        },
        {"SKEIN_DRIVERS__MODEL__API_KEY": KEY},
    )


def test_an_answer(tmp_path: Path, server: Server) -> None:
    answer = make(tmp_path, server).complete("Say hello.")
    assert (answer.text, answer.model, answer.input_tokens) == ("Hello", "fast", 4)
    [sent] = server.seen
    assert sent["path"] == "/huginn/v1/chat/completions"
    assert sent["key"] == f"Bearer {KEY}"
    assert set(sent["body"]) == {"model", "messages", "max_tokens"}


def test_a_structured_answer_is_asked_for_in_words(tmp_path: Path, server: Server) -> None:
    server.answer = (200, completion('{"ok": true}'), {})
    assert make(tmp_path, server).structured("Set ok.", SCHEMA).data == {"ok": True}
    [sent] = server.seen
    # Huginn refuses these for a provider that it translates for.
    assert not {"response_format", "tools", "tool_choice"} & set(sent["body"])
    assert "JSON schema" in sent["body"]["messages"][0]["content"]


def vectors() -> dict[str, Any]:
    return {
        "object": "list",
        "data": [{"object": "embedding", "index": 0, "embedding": [0.5, -1.0]}],
        "model": "embed",
        "usage": {"prompt_tokens": 3, "total_tokens": 3},
    }


def test_embeddings_are_asked_for_as_numbers(tmp_path: Path, server: Server) -> None:
    server.answer = (200, vectors(), {})
    answer = make(tmp_path, server).embed(["a"])
    assert (answer.vectors, answer.input_tokens) == ([[0.5, -1.0]], 3)
    [sent] = server.seen
    assert sent["path"] == "/huginn/v1/embeddings"
    assert sent["body"] == {"model": "embed", "input": ["a"], "encoding_format": "float"}


def test_another_server_is_asked_as_before(tmp_path: Path, server: Server) -> None:
    server.answer = (200, vectors(), {})
    make(tmp_path, server, profile="").embed(["a"])
    assert server.seen[0]["body"]["encoding_format"] == "base64"  # the SDK's own choice


def failed(tmp_path: Path, server: Server) -> DriverError:
    with pytest.raises(DriverError) as error:
        make(tmp_path, server).complete("Say hello.")
    assert len(server.seen) == 1
    assert KEY not in error.value.message
    return error.value


@pytest.mark.parametrize(
    ("status", "body", "kind", "retryable"),
    [
        (
            401,
            refusal_of_a_route("invalid_key", "The key is unknown, revoked or expired."),
            "auth",
            False,
        ),
        (403, refusal_of_a_route("forbidden", "The caller may not do this."), "auth", False),
        (
            404,
            refusal_of_a_call(
                404, "name_not_found", "There is no such name, or it cannot be used here."
            ),
            "invalid_request",
            False,
        ),
        (
            502,
            refusal_of_a_call(
                502,
                "upstream_error",
                "Every provider that was tried failed.",
                {"tries": [{"model": "m", "status": 500}]},
            ),
            "unavailable",
            True,
        ),
        (
            504,
            refusal_of_a_call(
                504, "upstream_timeout", "The provider did not answer in time.", {"tries": []}
            ),
            "unavailable",
            True,
        ),
        (
            400,
            refusal_of_a_call(
                400,
                "invalid_request",
                "The request is not well formed or holds an unknown field.",
                {"feature": "response_format"},
            ),
            "invalid_request",
            False,
        ),
    ],
)
def test_the_kind_of_an_error(
    tmp_path: Path,
    server: Server,
    status: int,
    body: dict[str, Any],
    kind: str,
    retryable: bool,
) -> None:
    server.answer = (status, body, {})
    error = failed(tmp_path, server)
    assert (error.kind, error.retryable) == (kind, retryable)
    assert body["error"]["message"] in error.message


def test_a_used_up_ceiling_is_not_tried_again(tmp_path: Path, server: Server) -> None:
    details = {"subject_kind": "key", "window": "month", "resets_at": "2027-01-01T00:00:00Z"}
    body = refusal_of_a_call(429, "ceiling_reached", "A spending ceiling is reached.", details)
    server.answer = (429, body, {})
    error = failed(tmp_path, server)
    assert (error.kind, error.retryable, error.retry_after_s) == ("rate_limit", False, None)
    assert "A spending ceiling is reached." in error.message


@pytest.mark.parametrize(
    ("status", "code", "kind", "details"),
    [
        (
            429,
            "rate_limited",
            "rate_limit",
            {"subject_kind": "key", "limit": "rpm", "retry_after": 7},
        ),
        (503, "model_unavailable", "unavailable", {"retry_after": 7}),
    ],
)
def test_a_limit_is_tried_again_after_its_time(
    tmp_path: Path,
    server: Server,
    status: int,
    code: str,
    kind: str,
    details: dict[str, Any],
) -> None:
    body = refusal_of_a_call(status, code, "Try again later.", details)
    server.answer = (status, body, {"Retry-After": "7"})
    error = failed(tmp_path, server)
    assert (error.kind, error.retryable, error.retry_after_s) == (kind, True, 7)


def test_a_guard_that_refuses(tmp_path: Path, server: Server) -> None:
    body = refusal_of_a_call(400, "guard_refused", "A guard refused the call.", {"guard": "grd_1"})
    server.answer = (400, body, {})
    error = failed(tmp_path, server)
    assert isinstance(error, ModelRefusal)
    assert (error.kind, error.retryable) == ("refusal", False)


LEFT = {"Odin-Run-Ceiling-Left": "70", "Odin-Run-Calls-Left": "3"}


def busy(**headers: str) -> tuple[int, dict[str, Any], dict[str, str]]:
    given = {name.replace("_", "-"): value for name, value in headers.items()}
    return 503, refusal_of_a_call(503, "model_unavailable", "Not now."), given


def waits(driver: Any, monkeypatch: pytest.MonkeyPatch) -> list[float]:
    """The waits between the tries, by a clock that stands still."""
    found: list[float] = []
    driver.call_retries = 3
    retried = retry.call_with_retry
    monkeypatch.setattr(
        retry, "call_with_retry", lambda fn, **more: retried(fn, sleep=found.append, **more)
    )
    return found


def test_what_is_left_of_the_run(tmp_path: Path, server: Server) -> None:
    driver, calls = make(tmp_path, server), []
    driver.recorder = lambda call, error: calls.append(call)
    assert driver.complete("Hi").left is None
    server.answer = (200, completion("Hello"), LEFT)
    assert driver.complete("Hi").left == Left(credits=70, calls=3)
    server.answer = (200, completion("Hello"), {"Odin-Run-Ceiling-Left": "70"})
    assert driver.complete("Hi").left == Left(credits=70, calls=None)
    server.answer = (200, completion("Hello"), {"Odin-Run-Ceiling-Left": "much"})
    assert driver.complete("Hi").left is None
    vectors = {"object": "list", "model": "embed", "usage": {"prompt_tokens": 1, "total_tokens": 1}}
    data = [{"object": "embedding", "index": 0, "embedding": [0.5]}]
    server.answer = (200, {**vectors, "data": data}, LEFT)
    assert driver.embed(["Hi"]).left == Left(credits=70, calls=3)
    left = [call.extra.get("left") for call in calls]
    both = {"credits": 70, "calls": 3}
    assert left == [None, both, {"credits": 70, "calls": None}, None, both]


def test_a_refusal_says_what_is_left_too(tmp_path: Path, server: Server) -> None:
    driver, calls = make(tmp_path, server), []
    driver.recorder = lambda call, error: calls.append(call)
    status, body, _ = busy()
    server.answer = (status, body, {**LEFT, "Odin-Retry": "no", "Odin-Tried": "4"})
    with pytest.raises(DriverError) as error:
        driver.complete("Hi")
    assert error.value.data["tried"] == 4
    assert [call.extra["left"] for call in calls] == [{"credits": 70, "calls": 3}]


@pytest.mark.parametrize(
    ("headers", "expected"),
    [
        ({"Odin_Retry": "no"}, []),
        ({"Odin_Retry": "no", "Retry_After": "7"}, []),
        ({"Odin_Retry": "after", "Retry_After": "7"}, [7.0, 7.0]),
        ({"Odin_Retry": "yes"}, [0.0, 0.0]),
        ({"Retry_After": "2"}, [2.0, 2.0]),
        ({"Odin_Retry": "perhaps", "Retry_After": "2"}, [2.0, 2.0]),
    ],
)
def test_the_gateway_decides_about_another_try(
    tmp_path: Path,
    server: Server,
    monkeypatch: pytest.MonkeyPatch,
    headers: dict[str, str],
    expected: list[float],
) -> None:
    driver = make(tmp_path, server)
    found = waits(driver, monkeypatch)
    server.answer = busy(**headers)
    with pytest.raises(DriverError):
        driver.complete("Hi")
    assert found == expected and len(server.seen) == len(expected) + 1


@pytest.mark.parametrize(("seconds", "tries"), [("5", 3), ("3600", 1)])
def test_a_ceiling_that_ends_soon(
    tmp_path: Path, server: Server, monkeypatch: pytest.MonkeyPatch, seconds: str, tries: int
) -> None:
    driver = make(tmp_path, server)
    waits(driver, monkeypatch)
    body = refusal_of_a_call(429, "ceiling_reached", "A spending ceiling is reached.")
    server.answer = (429, body, {"Odin-Retry": "after", "Retry-After": seconds})
    with pytest.raises(DriverError):
        driver.complete("Hi")
    assert len(server.seen) == tries


def test_a_body_that_did_not_arrive_is_sent_again(
    tmp_path: Path, server: Server, monkeypatch: pytest.MonkeyPatch
) -> None:
    driver = make(tmp_path, server)
    waits(driver, monkeypatch)
    server.answer = (400, refusal_of_a_call(400, "invalid_request", "No."), {"Odin-Retry": "yes"})
    with pytest.raises(DriverError) as error:
        driver.complete("Hi")
    assert error.value.kind == "unavailable" and len(server.seen) == 3


@dataclass(frozen=True)
class Trace:
    """As `self.trace` of the core."""

    trace_id: str = "a" * 32
    span_id: str = "b" * 16
    traceparent: str = f"00-{'a' * 32}-{'b' * 16}-01"


def test_the_trace_of_the_call(
    tmp_path: Path, server: Server, monkeypatch: pytest.MonkeyPatch
) -> None:
    names = ("traceparent", "odin-trace-id", "odin-parent-id")
    monkeypatch.setattr(OpenAIModel, "trace", None, raising=False)
    make(tmp_path, server).complete("Hi")
    monkeypatch.setattr(OpenAIModel, "trace", Trace(), raising=False)
    make(tmp_path, server).complete("Hi")
    sent = [{k.lower(): v for k, v in seen["headers"].items()} for seen in server.seen]
    assert [[one.get(name) for name in names] for one in sent] == [
        [None] * 3,
        [Trace.traceparent, Trace.trace_id, Trace.span_id],
    ]


def test_another_profile_hears_and_sends_nothing(
    tmp_path: Path, server: Server, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(OpenAIModel, "trace", Trace(), raising=False)
    driver = make(tmp_path, server, profile="")
    found = waits(driver, monkeypatch)
    server.answer = (200, completion("Hello"), LEFT)
    assert driver.complete("Hi").left is None
    server.answer = busy(Odin_Retry="no", Odin_Tried="4", Retry_After="2")
    with pytest.raises(DriverError) as error:
        driver.complete("Hi")
    assert found == [2.0, 2.0] and "tried" not in error.value.data
    assert not [n for s in server.seen for n in s["headers"] if "trace" in n.lower()]


def test_only_the_gateway_of_odin_is_named() -> None:
    assert [name for name, profile in profiles().items() if "gateway" in profile] == ["odin"]
