"""The ways to ask for a structured answer, and the address of the Anthropic class (T12.7)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import httpx2 as httpx
import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_model.anthropic import AnthropicModel
from skein_drivers_model.openai import OpenAIModel

SCHEMA = {
    "type": "object",
    "properties": {
        "label": {"type": "string", "enum": ["bug", "billing"]},
        "score": {"type": "number", "minimum": 0, "maximum": 1},
    },
    "required": ["label", "score"],
}
GOOD = {"label": "bug", "score": 0.5}
BAD = {"label": "bug", "score": 7}
MODES = ("native", "tool", "json")
KEY = "sk-test-key-0123456789"


def reply(server: Any, mode: str, value: dict[str, Any]) -> Any:
    if mode == "tool":
        return server.tool_calls(("verdict", value))
    if mode == "json":
        return server.text(f"Here it is:\n```json\n{json.dumps(value)}\n```\nAnything {{else}}?")
    return server.answer(value)


def ask(server: Any, folder: Path, mode: str, body: dict[str, Any]) -> tuple[Any, Any]:
    requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return httpx.Response(200, json=body)

    model = server.make(folder, handler, structured_mode=mode)
    try:
        answer = model.structured("Judge this.", SCHEMA, system="Be brief.", name="verdict")
    except DriverError as error:
        answer = error
    return answer, requests


@pytest.mark.parametrize("mode", MODES)
def test_an_answer_in_every_mode(server: Any, tmp_path: Path, mode: str) -> None:
    answer, _ = ask(server, tmp_path, mode, reply(server, mode, GOOD))
    assert answer.data == GOOD and answer.stop_reason == "stop"
    assert json.loads(answer.text) == GOOD


def test_the_request_of_each_mode(server: Any, tmp_path: Path) -> None:
    sent = {}
    for mode in MODES:
        _, [request] = ask(server, tmp_path, mode, reply(server, mode, GOOD))
        sent[mode] = json.loads(request.content)
        assert server.seen(request).key == KEY
        if mode == "json":
            system = server.seen(request).system
            assert system.startswith("Be brief.\n\nAnswer with one JSON object that matches ")
            assert json.loads(system.split("schema:\n", 1)[1]) == SCHEMA
        else:
            assert server.seen(request).system == "Be brief."
        if mode == "tool":
            [(name, _, parameters)] = server.sent_tools(request)
            assert name == "verdict" and parameters["required"] == ["label", "score"]
            assert "maximum" not in json.dumps(parameters)  # checked here, not sent
        else:
            assert "tools" not in sent[mode] and "tool_choice" not in sent[mode]
    native = "response_format" if server.name == "openai" else "output_config"
    assert [native in sent[mode] for mode in MODES] == [True, False, False]
    forced = {
        "openai": {"type": "function", "function": {"name": "verdict"}},
        "anthropic": {"type": "tool", "name": "verdict"},
    }
    assert sent["tool"]["tool_choice"] == forced[server.name]


@pytest.mark.parametrize("mode", MODES)
def test_an_answer_that_breaks_the_schema_is_an_error(
    server: Any, tmp_path: Path, mode: str
) -> None:
    error, _ = ask(server, tmp_path, mode, reply(server, mode, BAD))
    assert isinstance(error, DriverError) and error.kind == "invalid_request"
    assert "score" in error.message and "does not fit the schema" in error.message


@pytest.mark.parametrize("mode", ["tool", "json"])
@pytest.mark.parametrize("text", ["I would say it is a bug.", '{"label": "bug", '])
def test_an_answer_that_is_not_one(server: Any, tmp_path: Path, mode: str, text: str) -> None:
    error, _ = ask(server, tmp_path, mode, server.text(text))
    assert isinstance(error, DriverError) and error.kind == "invalid_request"
    assert ("has no 'verdict' tool call" if mode == "tool" else "not JSON") in error.message


def test_a_cut_answer_says_so_in_json_mode(server: Any, tmp_path: Path) -> None:
    error, _ = ask(server, tmp_path, "json", server.cut_text())
    assert isinstance(error, DriverError) and "max_tokens" in error.message


@pytest.mark.parametrize("cls", [OpenAIModel, AnthropicModel])
def test_a_mode_that_does_not_exist(tmp_path: Path, cls: type[Any]) -> None:
    environ = {"SKEIN_DRIVERS__MODEL__API_KEY": KEY}
    with pytest.raises(ValueError, match="structured_mode is native, tool or json, not 'xml'"):
        driver_for_test(cls, tmp_path, {"model": "m", "structured_mode": "xml"}, environ)


@pytest.mark.parametrize(
    ("settings", "address"),
    [
        ({"base_url": "https://api.example.test/anthropic"}, "https://api.example.test/anthropic"),
        ({}, "https://api.anthropic.com"),
    ],
)
def test_the_address_of_the_anthropic_client(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, settings: dict[str, Any], address: str
) -> None:
    monkeypatch.delenv("ANTHROPIC_BASE_URL", raising=False)
    environ = {"SKEIN_DRIVERS__MODEL__API_KEY": KEY}
    model = driver_for_test(AnthropicModel, tmp_path, {"model": "m", **settings}, environ)
    assert str(model._client().base_url).rstrip("/") == address
