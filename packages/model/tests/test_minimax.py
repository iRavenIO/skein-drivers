"""What only MiniMaxModel does (docs/model.md · Settings · MiniMax). The tests every
provider passes are in test_providers.py."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import httpx2 as httpx
import pytest
from skein.sdk.driver import DriverError, ModelRefusal

from skein_drivers_model import errors
from skein_drivers_model.minimax import MiniMaxModel

RESPONSES = Path(__file__).parent / "responses"
SCHEMA = {"type": "object", "properties": {"label": {"type": "string"}}, "required": ["label"]}


def load(name: str) -> dict[str, Any]:
    loaded: dict[str, Any] = json.loads((RESPONSES / name).read_text(encoding="utf-8"))
    return loaded


def never(request: httpx.Request) -> httpx.Response:
    raise AssertionError("no request expected")


def test_the_features_of_the_docs() -> None:
    assert MiniMaxModel.features == frozenset({"structured", "images", "tools"})


def test_a_temperature_fails_before_any_request(minimax: Any, tmp_path: Path) -> None:
    with pytest.raises(DriverError, match="minimax does not take a temperature") as error:
        minimax.make(tmp_path, never).complete("x", temperature=0.3)
    assert error.value.retryable is False
    with pytest.raises(DriverError, match="minimax does not take a temperature"):
        minimax.make(tmp_path, never, temperature=0.3).complete("x")


def test_structured_offers_one_tool_and_reads_its_arguments(minimax: Any, tmp_path: Path) -> None:
    sent: list[dict[str, Any]] = []
    body = load("minimax_tool_call.json")
    body["choices"][0]["message"]["tool_calls"][0]["function"]["name"] = "classification"

    def handler(request: httpx.Request) -> httpx.Response:
        sent.append(json.loads(request.content))
        return httpx.Response(200, json=body)

    model = minimax.make(tmp_path, handler)
    answer = model.structured(
        "Classify this.", SCHEMA, system="You label tickets.", name="classification"
    )
    assert answer.data == {"label": "bug"} and answer.text == '{"label": "bug"}'
    assert answer.stop_reason == "stop"  # MiniMax's `tool_calls`
    [request] = sent
    tool = {"name": "classification", "description": "Give the answer.", "parameters": SCHEMA}
    assert request["tools"] == [{"type": "function", "function": tool}]
    assert "tool_choice" not in request and "response_format" not in request
    system = request["messages"][0]
    assert system["role"] == "system" and system["content"].startswith("You label tickets.")
    assert "calling the function classification" in system["content"]


def test_structured_without_a_system_prompt_still_asks_for_the_tool(
    minimax: Any, tmp_path: Path
) -> None:
    sent: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        sent.append(json.loads(request.content))
        return httpx.Response(200, json=minimax.answer({"label": "bug"}))

    minimax.make(tmp_path, handler).structured("Classify this.", SCHEMA)
    assert sent[0]["messages"][0] == {
        "role": "system",
        "content": "Answer only by calling the function result.",
    }


def test_a_call_to_another_tool_cannot_be_used(minimax: Any, tmp_path: Path) -> None:
    body = load("minimax_tool_call.json")
    body["choices"][0]["message"]["tool_calls"][0]["function"]["name"] = "other"
    model = minimax.make(tmp_path, lambda r: httpx.Response(200, json=body))
    with pytest.raises(DriverError, match="no 'result' tool call") as error:
        model.structured("x", SCHEMA)
    assert error.value.retryable is True


def test_arguments_that_are_not_json_can_be_retried(minimax: Any, tmp_path: Path) -> None:
    body = load("minimax_tool_call.json")
    body["choices"][0]["message"]["tool_calls"][0]["function"]["arguments"] = "{label: bug"
    model = minimax.make(tmp_path, lambda r: httpx.Response(200, json=body))
    with pytest.raises(DriverError, match="not JSON") as error:
        model.structured("x", SCHEMA)
    assert error.value.retryable is True


def test_the_body_it_sends(minimax: Any, tmp_path: Path) -> None:
    sent: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        sent.append(json.loads(request.content))
        assert str(request.url) == "https://api.minimax.io/v1/chat/completions"
        return httpx.Response(200, json=minimax.text())

    minimax.make(tmp_path, handler).complete("hi")
    minimax.make(tmp_path, handler, reasoning_effort="low").complete("hi")
    first, second = sent
    assert first["max_completion_tokens"] == 32768 and "max_tokens" not in first
    assert first["reasoning_split"] is True and "reasoning_effort" not in first
    assert "temperature" not in first
    assert second["reasoning_effort"] == "low"


def test_the_thinking_is_left_out(minimax: Any, tmp_path: Path) -> None:
    answer = minimax.make(tmp_path, lambda r: httpx.Response(200, json=minimax.text())).complete(
        "hi"
    )
    assert answer.text == "Hello there."
    assert "greets" not in json.dumps(answer.__dict__)


@pytest.mark.parametrize(
    ("code", "retryable", "kind"),
    [(1000, True, "unavailable"), (1001, True, "timeout"), (1002, True, "rate_limit"),
     (1013, True, "unavailable"), (1004, False, "auth"), (1008, False, "invalid_request"),
     (1027, False, "invalid_request"), (1039, False, "invalid_request"),
     (2013, False, "invalid_request")],
)  # fmt: skip
def test_a_base_resp_error_with_status_200(
    minimax: Any, tmp_path: Path, code: int, retryable: bool, kind: str
) -> None:
    body = load("minimax_chat.json")
    body["base_resp"] = {"status_code": code, "status_msg": "something failed"}
    model = minimax.make(tmp_path, lambda r: httpx.Response(200, json=body))
    with pytest.raises(DriverError, match=f"minimax test-model: status {code}: something") as e:
        model.complete("x")
    assert (e.value.retryable, e.value.kind) == (retryable, kind)


def test_a_blocked_input_is_a_refusal(minimax: Any, tmp_path: Path) -> None:
    body = load("minimax_blocked.json")
    body.update(output_sensitive=False, input_sensitive=True, input_sensitive_type=1)
    model = minimax.make(tmp_path, lambda r: httpx.Response(200, json=body))
    with pytest.raises(ModelRefusal, match="refused: the input was blocked") as error:
        model.complete("x")
    assert error.value.retryable is False


def test_the_settings_of_the_docs() -> None:
    defs = {d.name: d for d in MiniMaxModel.settings()}
    assert defs["base_url"].default == "https://api.minimax.io/v1"
    assert defs["reasoning_effort"].default == ""
    assert "organization" not in defs


def test_a_blocked_answer_is_a_model_refusal(minimax: Any, tmp_path: Path) -> None:
    body = load("minimax_blocked.json")
    model = minimax.make(tmp_path, lambda r: httpx.Response(200, json=body))
    with pytest.raises(ModelRefusal, match="refused: the answer was blocked"):
        model.complete("x")


@pytest.mark.parametrize("code", [1008, 2053, 2067])
def test_no_money_at_minimax_says_to_pay(minimax: Any, tmp_path: Path, code: int) -> None:
    body = {"choices": None, "base_resp": {"status_code": code, "status_msg": "no"}}
    model = minimax.make(tmp_path, lambda _: httpx.Response(200, json=body))
    with pytest.raises(DriverError) as error:
        model.complete("x")
    assert (error.value.kind, error.value.retryable) == ("invalid_request", False)
    assert errors.PAY in error.value.message
