"""What only `GeminiModel` does. The tests every provider passes are in
test_providers.py; nobody has run this class against the real API."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import httpx as httpx1
import httpx2 as httpx
import pytest
from skein import ModelRefusal
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_model.gemini import GeminiModel

SCHEMA = {
    "type": "object",
    "properties": {
        "label": {"type": ["string", "null"], "enum": ["bug", "billing", None]},
        "score": {"type": "number", "minimum": 0, "maximum": 1},
        "tags": {"type": "array", "items": {"type": ["string", "null"], "enum": ["a", None]}},
    },
    "required": ["label", "score", "tags"],
}
GOOD = {"label": None, "score": 0.5, "tags": ["a"]}


class Server:
    """Answers with the given bodies in turn and keeps the requests."""

    def __init__(self, *replies: Any) -> None:
        self.replies = list(replies)
        self.requests: list[httpx.Request] = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        self.requests.append(request)
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return reply if isinstance(reply, httpx.Response) else httpx.Response(200, json=reply)

    def sent(self) -> Any:
        return json.loads(self.requests[-1].content)


def test_structured_sends_the_schema_natively(gemini: Any, tmp_path: Path) -> None:
    server = Server(gemini.answer(GOOD))
    answer = gemini.make(tmp_path, server).structured("Judge.", SCHEMA, system="Be brief.")
    assert answer.data == GOOD
    asked = server.sent()["generationConfig"]
    assert asked["responseMimeType"] == "application/json"
    assert asked["responseJsonSchema"] == {
        "type": "object",
        "properties": {
            "label": {"anyOf": [{"enum": ["bug", "billing"], "type": "string"}, {"type": "null"}]},
            "score": {"type": "number"},  # the limits are checked here, not sent
            "tags": {
                "type": "array",
                "items": {"anyOf": [{"enum": ["a"], "type": "string"}, {"type": "null"}]},
            },
        },
        "required": ["label", "score", "tags"],
    }
    assert SCHEMA["properties"]["label"]["enum"][-1] is None  # type: ignore[index]  # unchanged


def test_thoughts_are_not_text_but_count_as_output(gemini: Any, tmp_path: Path) -> None:
    answer = gemini.make(tmp_path, Server(gemini.text("Hi.", (12, 9)))).complete("x")
    assert answer.text == "Hi." and answer.output_tokens == 9


@pytest.mark.parametrize("reason", ["SAFETY", "PROHIBITED_CONTENT", "RECITATION"])
def test_a_blocked_answer_is_a_refusal(gemini: Any, tmp_path: Path, reason: str) -> None:
    body = gemini.text()
    body["candidates"] = [{"finishReason": reason}]
    model = gemini.make(tmp_path, Server(body, body))
    with pytest.raises(ModelRefusal, match=reason):
        model.complete("x")
    with pytest.raises(ModelRefusal, match=reason):
        model.structured("x", SCHEMA)


def test_a_blocked_request_is_a_refusal(gemini: Any, tmp_path: Path) -> None:
    body = {"promptFeedback": {"blockReason": "SAFETY"}, "modelVersion": "gemini-test-001"}
    with pytest.raises(ModelRefusal, match=r"the request was blocked \(SAFETY\)"):
        gemini.make(tmp_path, Server(body)).complete("x")


def test_no_answer_at_all_can_be_retried(gemini: Any, tmp_path: Path) -> None:
    with pytest.raises(DriverError, match="the answer is empty") as error:
        gemini.make(tmp_path, Server({"candidates": []})).complete("x")
    assert error.value.retryable is True


def test_a_wrong_key_is_auth_although_the_status_is_400(gemini: Any, tmp_path: Path) -> None:
    body = {
        "error": {
            "code": 400,
            "message": "API key not valid.",
            "status": "INVALID_ARGUMENT",
            "details": [{"reason": "API_KEY_INVALID"}],
        }
    }
    with pytest.raises(DriverError, match="not valid") as error:
        gemini.make(tmp_path, Server(httpx.Response(400, json=body))).complete("x")
    assert error.value.kind == "auth"


def test_an_answer_the_sdk_cannot_read_can_be_retried(gemini: Any, tmp_path: Path) -> None:
    body = gemini.text()
    body["candidates"][0]["content"]["parts"] = [{"functionCall": {"name": "w", "args": "{x"}}]
    with pytest.raises(DriverError, match="cannot be read") as error:
        gemini.make(tmp_path, Server(body)).complete("x")
    assert error.value.retryable is True and error.value.kind == "invalid_request"


def test_embed_gives_one_vector_per_text(gemini: Any, tmp_path: Path) -> None:
    server = Server({"embeddings": [{"values": [0.1, 0.2]}, {"values": [0.3, 0.4]}]})
    model = gemini.make(tmp_path, server, embedding_model="gemini-embedding-001")
    answer = model.embed(["one", "two"])
    assert answer.vectors == [[0.1, 0.2], [0.3, 0.4]] and answer.model == "gemini-embedding-001"
    texts = [r["content"]["parts"][0]["text"] for r in server.sent()["requests"]]
    assert texts == ["one", "two"]


def test_embed_with_a_vector_missing_is_an_error(gemini: Any, tmp_path: Path) -> None:
    model = gemini.make(tmp_path, Server({"embeddings": [{"values": [0.1]}]}), embedding_model="e")
    with pytest.raises(DriverError, match="1 vectors for 2 texts"):
        model.embed(["one", "two"])


def test_embed_needs_a_model(gemini: Any, tmp_path: Path) -> None:
    with pytest.raises(DriverError, match="set embedding_model"):
        gemini.make(tmp_path, Server()).embed(["one"])


def test_the_client_has_the_timeout_and_no_retries(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__MODEL__API_KEY": "sk-test-key-0123456789"}
    model = driver_for_test(GeminiModel, tmp_path, {"model": "m", "timeout_s": 7.0}, environ)
    options = model._client()._api_client._http_options
    assert options.timeout == 7000 and options.retry_options.attempts == 1


def test_a_redirect_to_another_host_does_not_get_the_key(tmp_path: Path) -> None:
    environ = {"SKEIN_DRIVERS__MODEL__API_KEY": "k-of-test"}
    settings = {"model": "gemini-test"}
    model = driver_for_test(GeminiModel, root=tmp_path, settings=settings, environ=environ)
    sdk = model._client()  # it closes its client when it goes
    client = sdk._api_client._httpx_client
    seen: list[tuple[str, str | None]] = []

    def answer(request: Any) -> Any:
        seen.append((request.url.host, request.headers.get("x-goog-api-key")))
        place = {"one.invalid": "/b", "two.invalid": ""}[request.url.host]
        if request.url.path == "/b":
            place = "https://two.invalid/c"
        library = httpx if isinstance(client, httpx.Client) else httpx1
        return library.Response(307 if place else 200, headers={"Location": place} if place else {})

    transport = httpx if isinstance(client, httpx.Client) else httpx1
    client._mounts, client._transport = {}, transport.MockTransport(answer)
    client.post("https://one.invalid/a", headers={"x-goog-api-key": "k-of-test"})
    assert seen == [("one.invalid", "k-of-test")] * 2 + [("two.invalid", None)]
