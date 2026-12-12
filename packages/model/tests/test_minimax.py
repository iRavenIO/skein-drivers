"""T8.4: what only MiniMaxModel does (docs/model.md · Settings · MiniMax). The tests every
provider passes are in test_providers.py."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import httpx2 as httpx
import pytest
from skein.sdk.driver import DriverError

from skein_drivers_model.minimax import MiniMaxModel

RESPONSES = Path(__file__).parent / "responses"
SCHEMA = {"type": "object", "properties": {"label": {"type": "string"}}, "required": ["label"]}


def load(name: str) -> dict[str, Any]:
    loaded: dict[str, Any] = json.loads((RESPONSES / name).read_text(encoding="utf-8"))
    return loaded


def never(request: httpx.Request) -> httpx.Response:
    raise AssertionError("no request expected")


def test_the_features_of_the_docs() -> None:
    assert MiniMaxModel.features == frozenset({"images"})


def test_a_temperature_fails_before_any_request(minimax: Any, tmp_path: Path) -> None:
    with pytest.raises(DriverError, match="minimax does not take a temperature") as error:
        minimax.make(tmp_path, never).complete("x", temperature=0.3)
    assert error.value.retryable is False
    with pytest.raises(DriverError, match="minimax does not take a temperature"):
        minimax.make(tmp_path, never, temperature=0.3).complete("x")


def test_structured_fails_before_any_request_until_stage_9(minimax: Any, tmp_path: Path) -> None:
    with pytest.raises(DriverError, match="minimax does not take structured answers") as error:
        minimax.make(tmp_path, never).structured("x", SCHEMA)
    assert error.value.retryable is False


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
    ("code", "retryable"),
    [(1000, True), (1001, True), (1002, True), (1013, True), (1004, False), (1008, False),
     (1027, False), (1039, False), (2013, False)],
)  # fmt: skip
def test_a_base_resp_error_with_status_200(
    minimax: Any, tmp_path: Path, code: int, retryable: bool
) -> None:
    body = load("minimax_chat.json")
    body["base_resp"] = {"status_code": code, "status_msg": "something failed"}
    model = minimax.make(tmp_path, lambda r: httpx.Response(200, json=body))
    with pytest.raises(DriverError, match=f"minimax test-model: status {code}: something") as e:
        model.complete("x")
    assert e.value.retryable is retryable


def test_a_blocked_input_is_a_refusal(minimax: Any, tmp_path: Path) -> None:
    body = load("minimax_blocked.json")
    body.update(output_sensitive=False, input_sensitive=True, input_sensitive_type=1)
    model = minimax.make(tmp_path, lambda r: httpx.Response(200, json=body))
    with pytest.raises(DriverError, match="refused: the input was blocked") as error:
        model.complete("x")
    assert error.value.retryable is False


def test_the_settings_of_the_docs() -> None:
    defs = {d.name: d for d in MiniMaxModel.settings()}
    assert defs["base_url"].default == "https://api.minimax.io/v1"
    assert defs["reasoning_effort"].default == ""
    assert "organization" not in defs
