"""What is specific to AnthropicModel; the tests every provider passes are in test_providers.py."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import httpx2 as httpx
import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_model.anthropic import AnthropicModel

RESPONSES = Path(__file__).parent / "responses"
KEY = "sk-ant-test-key-0123456789"
SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {"label": {"type": "string", "enum": ["bug", "billing"]}},
    "required": ["label"],
}


def body(name: str) -> dict[str, Any]:
    loaded: dict[str, Any] = json.loads((RESPONSES / name).read_text(encoding="utf-8"))
    return loaded


def make(tmp_path: Path, payload: dict[str, Any], seen: list[httpx.Request] | None = None) -> Any:
    import anthropic

    def handler(request: httpx.Request) -> httpx.Response:
        if seen is not None:
            seen.append(request)
        return httpx.Response(200, json=payload)

    driver = driver_for_test(
        AnthropicModel,
        root=tmp_path,
        settings={"model": "claude-test"},
        environ={"SKEIN_DRIVERS__MODEL__API_KEY": KEY},
    )
    client = anthropic.Anthropic(
        api_key=KEY,
        max_retries=0,
        http_client=httpx.Client(transport=httpx.MockTransport(handler)),
    )
    driver._client = lambda: client  # type: ignore[method-assign]
    return driver


def test_anthropic_the_system_prompt_is_a_parameter_and_the_model_is_named(tmp_path: Path) -> None:
    seen: list[httpx.Request] = []
    make(tmp_path, body("anthropic_message.json"), seen).complete("hi", system="Be brief.")
    sent = json.loads(seen[0].content)
    assert sent["system"] == "Be brief." and sent["model"] == "claude-test"
    assert [m["role"] for m in sent["messages"]] == ["user"]
    assert seen[0].url.path.endswith("/messages")
    assert KEY in (seen[0].headers.get("x-api-key"), seen[0].headers.get("authorization", "")[7:])
    assert "tools" not in sent
    make(tmp_path, body("anthropic_message.json"), seen).complete("hi")
    assert "system" not in json.loads(seen[1].content)  # no empty system prompt is sent


def test_anthropic_the_text_blocks_are_joined(tmp_path: Path) -> None:
    payload = body("anthropic_message.json")
    payload["content"] = [
        {"type": "text", "text": "One. "},
        {"type": "text", "text": "Two."},
    ]
    assert make(tmp_path, payload).complete("x").text == "One. Two."


def test_anthropic_structured_forces_one_tool_with_the_schema(tmp_path: Path) -> None:
    seen: list[httpx.Request] = []
    payload = body("anthropic_tool_use.json")
    payload["content"][1]["name"] = "ticket"
    payload["content"][1]["input"] = {"label": "billing"}
    answer = make(tmp_path, payload, seen).structured("Classify.", SCHEMA, name="ticket")
    assert (answer.data, answer.text) == ({"label": "billing"}, '{"label": "billing"}')
    sent = json.loads(seen[0].content)
    assert sent["tools"] == [
        {"name": "ticket", "description": "Give the answer.", "input_schema": SCHEMA}
    ]
    assert sent["tool_choice"] == {"type": "tool", "name": "ticket"}
    assert "temperature" not in sent


def test_anthropic_a_tool_call_with_another_name_is_not_the_answer(tmp_path: Path) -> None:
    payload = body("anthropic_tool_use.json")  # its tool is called `result`
    with pytest.raises(DriverError, match="no 'ticket' tool call") as error:
        make(tmp_path, payload).structured("x", SCHEMA, name="ticket")
    assert error.value.retryable is True


@pytest.mark.parametrize(
    ("given", "expected"),
    [
        ("end_turn", "stop"),
        ("max_tokens", "length"),
        ("tool_use", "stop"),
        ("stop_sequence", "stop"),
        ("pause_turn", "pause_turn"),
    ],
)
def test_anthropic_stop_reasons_are_given_in_the_contracts_words(
    tmp_path: Path, given: str, expected: str
) -> None:
    payload = body("anthropic_message.json")
    payload["stop_reason"] = given
    assert make(tmp_path, payload).complete("x").stop_reason == expected


def test_anthropic_has_no_base_url_or_organization_setting(tmp_path: Path) -> None:
    names = {d.name for d in AnthropicModel.settings()}
    assert names == {
        "api_key", "model", "max_tokens", "temperature", "timeout_s", "log_prompts",
    }  # fmt: skip
