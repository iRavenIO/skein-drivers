"""What is specific to AnthropicModel; the tests every provider passes are in test_providers.py."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import httpx2 as httpx
import pytest
from skein.sdk.driver import DriverError, ModelRefusal
from skein.testing import driver_for_test

from skein_drivers_model import Completion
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


def test_anthropic_structured_sends_output_config_format_and_forces_no_tool(
    tmp_path: Path,
) -> None:
    seen: list[httpx.Request] = []
    payload = body("anthropic_structured.json")
    payload["content"][1]["text"] = '{"label": "billing"}'
    answer = make(tmp_path, payload, seen).structured("Classify.", SCHEMA, name="ticket")
    assert (answer.data, answer.text) == ({"label": "billing"}, '{"label": "billing"}')
    sent = json.loads(seen[0].content)
    # Claude Sonnet 5.5 and later refuse a forced tool: "tool_choice: type "tool" and "any"
    # are not supported for this model."
    assert sent.get("tool_choice", {}).get("type") not in ("tool", "any")
    assert "tools" not in sent
    assert sent["output_config"]["format"] == {
        "type": "json_schema",
        "schema": {**SCHEMA, "additionalProperties": False},
    }
    assert "anthropic-beta" not in seen[0].headers  # generally available: no beta header
    assert "temperature" not in sent
    assert SCHEMA == {
        "type": "object",
        "properties": {"label": {"type": "string", "enum": ["bug", "billing"]}},
        "required": ["label"],
    }  # the caller's schema is not changed


def test_anthropic_structured_closes_every_object_and_keeps_optional_properties(
    tmp_path: Path,
) -> None:
    seen: list[httpx.Request] = []
    schema = {
        "type": "object",
        "properties": {
            "items": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {"name": {"type": "string"}, "note": {"type": "string"}},
                    "required": ["name"],
                },
            },
        },
        "required": [],
    }
    payload = body("anthropic_structured.json")
    payload["content"][1]["text"] = '{"items": [{"name": "a"}]}'
    answer = make(tmp_path, payload, seen).structured("List.", schema)
    assert answer.data == {"items": [{"name": "a"}]}
    sent = json.loads(seen[0].content)["output_config"]["format"]["schema"]
    item = sent["properties"]["items"]["items"]
    assert sent["additionalProperties"] is False and sent["required"] == []
    assert item["additionalProperties"] is False and item["required"] == ["name"]


def test_anthropic_structured_reads_the_first_text_block_after_thinking(tmp_path: Path) -> None:
    payload = body("anthropic_structured.json")  # a thinking block comes first
    payload["content"].append({"type": "text", "text": "not part of the answer"})
    answer = make(tmp_path, payload).structured(
        "x",
        SCHEMA
        | {
            "properties": {"label": {"type": "string"}, "score": {"type": "number"}},
            "required": ["label"],
        },
    )
    assert answer.data == {"label": "bug", "score": 0.9}


def test_anthropic_a_structured_answer_with_no_text_can_be_retried(tmp_path: Path) -> None:
    payload = body("anthropic_structured.json")
    payload["content"] = payload["content"][:1]  # thinking only
    with pytest.raises(DriverError, match="no text") as error:
        make(tmp_path, payload).structured("x", SCHEMA)
    assert error.value.retryable is True


def test_anthropic_complete_with_tools_never_forces_a_tool(tmp_path: Path) -> None:
    seen: list[httpx.Request] = []
    tool = {
        "name": "weather",
        "description": "The weather.",
        "parameters": {
            "type": "object",
            "properties": {"city": {"type": "string"}},
            "required": ["city"],
        },
    }
    make(tmp_path, body("anthropic_message.json"), seen).complete("x", tools=[tool])
    sent = json.loads(seen[0].content)
    assert [t["name"] for t in sent["tools"]] == ["weather"]
    assert sent.get("tool_choice", {"type": "auto"}) == {"type": "auto"}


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


def test_anthropic_settings_have_no_organization(tmp_path: Path) -> None:
    names = {d.name for d in AnthropicModel.settings()}
    assert names == {
        "api_key", "base_url", "profile", "structured_mode", "model",
        "max_tokens", "temperature", "timeout_s", "log_prompts", "on_unsupported",
        "extra_params",
    }  # fmt: skip


def test_anthropic_a_refusal_is_a_model_refusal(tmp_path: Path) -> None:
    model = make(tmp_path, body("anthropic_refusal.json"))
    calls: list[Callable[[], Completion]] = [
        lambda: model.complete("x"),
        lambda: model.structured("x", SCHEMA),
    ]
    for call in calls:
        with pytest.raises(ModelRefusal, match="refused: I cannot help") as error:
            call()
        assert error.value.kind == "refusal"


def nullable(count: int) -> dict[str, Any]:
    fields = {f"f{n}": {"type": ["string", "null"]} for n in range(count)}
    return {"type": "object", "properties": fields}


def test_anthropic_takes_at_most_16_places_that_take_null(tmp_path: Path) -> None:
    seen: list[httpx.Request] = []
    payload = body("anthropic_structured.json")
    payload["content"][1]["text"] = "{}"
    model = make(tmp_path, payload, seen)
    assert model.structured("x", nullable(16)).data == {}
    with pytest.raises(DriverError, match="17 places that take null; Anthropic takes at most 16"):
        model.structured("x", nullable(17))
    assert len(seen) == 1  # the second call sent nothing
