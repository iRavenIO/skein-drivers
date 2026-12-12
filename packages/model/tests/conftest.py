"""The providers behind one interface, so that the tests every provider must pass are
written once (test_providers.py). Each adapter builds a driver whose SDK client uses a mocked
transport, builds the response bodies of its API, and reads a request in neutral form."""

from __future__ import annotations

import copy
import json
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import anthropic
import httpx2 as httpx
import openai
import pytest
from skein.testing import driver_for_test

from skein_drivers_model.anthropic import AnthropicModel
from skein_drivers_model.common import ProviderModel
from skein_drivers_model.minimax import MiniMaxModel
from skein_drivers_model.openai import OpenAIModel

RESPONSES = Path(__file__).parent / "responses"
KEY = "sk-test-key-0123456789"
Handler = Callable[[httpx.Request], httpx.Response]


def load(name: str) -> dict[str, Any]:
    loaded: dict[str, Any] = json.loads((RESPONSES / name).read_text(encoding="utf-8"))
    return loaded


@dataclass
class Seen:
    """What a request carried, the same for every provider."""

    system: str
    messages: list[dict[str, Any]]  # user and assistant turns, oldest first
    max_tokens: int
    temperature: float | None
    key: str


def _key(request: httpx.Request) -> str:
    """The API key of a request: current SDKs send `Authorization: Bearer`, older ones
    `x-api-key`."""
    if "x-api-key" in request.headers:
        return request.headers["x-api-key"]
    return request.headers["authorization"].removeprefix("Bearer ")


class Provider:
    name = ""
    key = KEY
    model_class: type[ProviderModel]
    reported_model = ""
    garbage_message = ""
    refusal_message = "refused: I cannot help with that"
    defaults = (1024, 60.0)  # max_tokens and timeout_s when the binding gives none

    def needs(self, feature: str) -> None:
        """Skip a shared test that needs a feature this provider does not offer; the provider's
        own tests check that such a call fails (docs/model.md · Features)."""
        if feature not in self.model_class.features:
            pytest.skip(f"{self.name} does not offer {feature}")

    def make(self, tmp_path: Path, handler: Handler, **settings: Any) -> Any:
        driver = driver_for_test(
            self.model_class,
            root=tmp_path,
            settings={"model": "test-model", **settings},
            environ={"SKEIN_DRIVERS__MODEL__API_KEY": KEY},
        )
        client = self.sdk_client(httpx.Client(transport=httpx.MockTransport(handler)))
        driver._client = lambda: client  # type: ignore[attr-defined]
        return driver

    def sdk_client(self, http: Any) -> Any:
        raise NotImplementedError

    # response bodies (copies of the recorded files, changed where a test needs it)
    def text(self, text: str = "Hello there.", tokens: tuple[int, int] = (12, 4)) -> dict[str, Any]:
        raise NotImplementedError

    def answer(self, value: dict[str, Any], tokens: tuple[int, int] = (30, 9)) -> dict[str, Any]:
        raise NotImplementedError

    def garbage(self) -> dict[str, Any]:
        raise NotImplementedError

    def refusal(self) -> dict[str, Any]:
        raise NotImplementedError

    def cut_answer(self) -> dict[str, Any]:
        raise NotImplementedError

    def cut_text(self) -> dict[str, Any]:
        raise NotImplementedError

    def error(self, status: int, message: str = "Something went wrong.") -> httpx.Response:
        raise NotImplementedError

    def seen(self, request: httpx.Request) -> Seen:
        raise NotImplementedError

    def last_turn(self, request: httpx.Request) -> list[str]:
        """The parts of the new user turn in order: an image as its data URL, a text as it is."""
        raise NotImplementedError

    def tool_calls(self, *calls: tuple[str, Any], text: str = "") -> dict[str, Any]:
        """An answer that calls tools: (name, arguments) pairs; arguments as a dict, or as raw
        text where the provider sends JSON text."""
        raise NotImplementedError

    def sent_tools(self, request: httpx.Request) -> list[tuple[str, str, Any]]:
        """The tools a request offered: (name, description, parameters)."""
        raise NotImplementedError


class OpenAIProvider(Provider):
    name = "openai"
    model_class: type[ProviderModel] = OpenAIModel
    reported_model = "gpt-test-2026-01-01"
    garbage_message = "not JSON"

    def sdk_client(self, http: Any) -> Any:
        return openai.OpenAI(api_key=KEY, max_retries=0, http_client=http)

    def text(self, text: str = "Hello there.", tokens: tuple[int, int] = (12, 4)) -> dict[str, Any]:
        body = load("openai_chat.json")
        body["choices"][0]["message"]["content"] = text
        body["usage"].update(prompt_tokens=tokens[0], completion_tokens=tokens[1])
        return body

    def answer(self, value: dict[str, Any], tokens: tuple[int, int] = (30, 9)) -> dict[str, Any]:
        body = load("openai_structured.json")
        body["choices"][0]["message"]["content"] = json.dumps(value)
        body["usage"].update(prompt_tokens=tokens[0], completion_tokens=tokens[1])
        return body

    def garbage(self) -> dict[str, Any]:
        body = load("openai_structured.json")
        body["choices"][0]["message"]["content"] = "not json at all"
        return body

    def refusal(self) -> dict[str, Any]:
        return load("openai_refusal.json")

    def cut_answer(self) -> dict[str, Any]:
        body = load("openai_structured.json")
        body["choices"][0]["finish_reason"] = "length"
        body["choices"][0]["message"]["content"] = '{"label": "bu'
        return body

    def cut_text(self) -> dict[str, Any]:
        body = self.text("Once upon")
        body["choices"][0]["finish_reason"] = "length"
        return body

    def error(self, status: int, message: str = "Something went wrong.") -> httpx.Response:
        body = load("openai_error.json")
        body["error"]["message"] = message
        return httpx.Response(status, json=body)

    def seen(self, request: httpx.Request) -> Seen:
        sent = json.loads(request.content)
        messages = sent["messages"]
        system = messages[0]["content"] if messages[0]["role"] == "system" else ""
        turns = [m for m in messages if m["role"] != "system"]
        limit = sent.get("max_completion_tokens", sent.get("max_tokens"))
        key = request.headers["authorization"].removeprefix("Bearer ")
        return Seen(system, turns, limit, sent.get("temperature"), key)

    def last_turn(self, request: httpx.Request) -> list[str]:
        content = json.loads(request.content)["messages"][-1]["content"]
        if isinstance(content, str):
            return [content]
        return [p["image_url"]["url"] if p["type"] == "image_url" else p["text"] for p in content]

    def tool_calls(self, *calls: tuple[str, Any], text: str = "") -> dict[str, Any]:
        body = self.text(text)
        choice = body["choices"][0]
        choice["finish_reason"] = "tool_calls"
        choice["message"]["content"] = text or None
        choice["message"]["tool_calls"] = [
            {
                "id": f"call_{n}",
                "type": "function",
                "function": {
                    "name": name,
                    "arguments": arguments if isinstance(arguments, str) else json.dumps(arguments),
                },
            }
            for n, (name, arguments) in enumerate(calls)
        ]
        return body

    def sent_tools(self, request: httpx.Request) -> list[tuple[str, str, Any]]:
        tools = json.loads(request.content).get("tools", [])
        assert all(tool["type"] == "function" for tool in tools)
        return [
            (t["function"]["name"], t["function"]["description"], t["function"]["parameters"])
            for t in tools
        ]


class AnthropicProvider(Provider):
    name = "anthropic"
    model_class = AnthropicModel
    reported_model = "claude-test-2026-01-01"
    garbage_message = "no 'result' tool call"

    def sdk_client(self, http: Any) -> Any:
        return anthropic.Anthropic(api_key=KEY, max_retries=0, http_client=http)

    def text(self, text: str = "Hello there.", tokens: tuple[int, int] = (12, 4)) -> dict[str, Any]:
        body = load("anthropic_message.json")
        body["content"][0]["text"] = text
        body["usage"].update(input_tokens=tokens[0], output_tokens=tokens[1])
        return body

    def answer(self, value: dict[str, Any], tokens: tuple[int, int] = (30, 9)) -> dict[str, Any]:
        body = load("anthropic_tool_use.json")
        body["content"][1]["input"] = copy.deepcopy(value)
        body["usage"].update(input_tokens=tokens[0], output_tokens=tokens[1])
        return body

    def garbage(self) -> dict[str, Any]:
        return self.text("I would say it is a bug.")

    def refusal(self) -> dict[str, Any]:
        return load("anthropic_refusal.json")

    def cut_answer(self) -> dict[str, Any]:
        body = load("anthropic_tool_use.json")
        body["content"][1]["input"] = {}
        body["stop_reason"] = "max_tokens"
        return body

    def cut_text(self) -> dict[str, Any]:
        body = self.text("Once upon")
        body["stop_reason"] = "max_tokens"
        return body

    def error(self, status: int, message: str = "Something went wrong.") -> httpx.Response:
        body = load("anthropic_error.json")
        body["error"]["message"] = message
        return httpx.Response(status, json=body)

    def seen(self, request: httpx.Request) -> Seen:
        sent = json.loads(request.content)
        return Seen(
            sent.get("system", ""),
            sent["messages"],
            sent["max_tokens"],
            sent.get("temperature"),
            _key(request),
        )

    def tool_calls(self, *calls: tuple[str, Any], text: str = "") -> dict[str, Any]:
        body = self.text(text)
        body["content"] = ([{"type": "text", "text": text}] if text else []) + [
            {"type": "tool_use", "id": f"toolu_{n}", "name": name, "input": arguments}
            for n, (name, arguments) in enumerate(calls)
        ]
        body["stop_reason"] = "tool_use"
        return body

    def sent_tools(self, request: httpx.Request) -> list[tuple[str, str, Any]]:
        tools = json.loads(request.content).get("tools", [])
        return [(t["name"], t["description"], t["input_schema"]) for t in tools]

    def last_turn(self, request: httpx.Request) -> list[str]:
        content = json.loads(request.content)["messages"][-1]["content"]
        if isinstance(content, str):
            return [content]
        return [
            f"data:{p['source']['media_type']};base64,{p['source']['data']}"
            if p["type"] == "image"
            else p["text"]
            for p in content
        ]


class MiniMaxProvider(OpenAIProvider):
    name = "minimax"
    model_class = MiniMaxModel
    reported_model = "MiniMax-M4"
    refusal_message = "refused: the answer was blocked"
    defaults = (32768, 120.0)

    def sdk_client(self, http: Any) -> Any:
        return openai.OpenAI(
            api_key=KEY, base_url="https://api.minimax.io/v1", max_retries=0, http_client=http
        )

    def text(self, text: str = "Hello there.", tokens: tuple[int, int] = (12, 4)) -> dict[str, Any]:
        body = load("minimax_chat.json")
        body["choices"][0]["message"]["content"] = text
        body["usage"].update(prompt_tokens=tokens[0], completion_tokens=tokens[1])
        return body

    def refusal(self) -> dict[str, Any]:
        return load("minimax_blocked.json")

    garbage_message = "no 'result' tool call"

    def answer(self, value: dict[str, Any], tokens: tuple[int, int] = (30, 9)) -> dict[str, Any]:
        body = load("minimax_tool_call.json")
        body["choices"][0]["message"]["tool_calls"][0]["function"]["arguments"] = json.dumps(value)
        body["usage"].update(prompt_tokens=tokens[0], completion_tokens=tokens[1])
        return body

    def garbage(self) -> dict[str, Any]:
        return self.text("I would say it is a bug.")

    def cut_answer(self) -> dict[str, Any]:
        body = load("minimax_tool_call.json")
        body["choices"][0]["finish_reason"] = "length"
        body["choices"][0]["message"]["tool_calls"][0]["function"]["arguments"] = '{"label": "bu'
        return body

    def error(self, status: int, message: str = "Something went wrong.") -> httpx.Response:
        body = load("minimax_error.json")
        body["error"]["message"] = message
        body["error"]["http_code"] = str(status)
        return httpx.Response(status, json=body)


PROVIDERS = {
    "openai": OpenAIProvider(),
    "anthropic": AnthropicProvider(),
    "minimax": MiniMaxProvider(),
}


@pytest.fixture(params=list(PROVIDERS))
def provider(request: pytest.FixtureRequest) -> Provider:
    found: Provider = PROVIDERS[request.param]
    return found


@pytest.fixture
def minimax() -> Provider:
    """The MiniMax adapter, for the tests of what only MiniMax does."""
    return PROVIDERS["minimax"]
