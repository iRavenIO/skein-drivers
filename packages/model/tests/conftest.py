"""The providers behind one interface, so that the tests every provider must pass are
written once (test_providers.py). Each adapter builds a driver whose SDK client uses a mocked
transport, builds the response bodies of its API, and reads a request in neutral form."""

from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import anthropic
import httpx2 as httpx
import openai
import pytest
from google import genai
from google.genai import types
from skein.testing import driver_for_test

from skein_drivers_model.anthropic import AnthropicModel
from skein_drivers_model.common import ProviderModel
from skein_drivers_model.gemini import GeminiModel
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

    def timeout_and_retries(self, client: Any) -> tuple[float, int]:
        """How long the SDK client waits, in seconds, and how often it repeats a request."""
        return client.timeout, client.max_retries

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
    garbage_message = "not JSON"

    def sdk_client(self, http: Any) -> Any:
        return anthropic.Anthropic(api_key=KEY, max_retries=0, http_client=http)

    def text(self, text: str = "Hello there.", tokens: tuple[int, int] = (12, 4)) -> dict[str, Any]:
        body = load("anthropic_message.json")
        body["content"][0]["text"] = text
        body["usage"].update(input_tokens=tokens[0], output_tokens=tokens[1])
        return body

    def answer(self, value: dict[str, Any], tokens: tuple[int, int] = (30, 9)) -> dict[str, Any]:
        body = load("anthropic_structured.json")
        body["content"][1]["text"] = json.dumps(value)
        body["usage"].update(input_tokens=tokens[0], output_tokens=tokens[1])
        return body

    def garbage(self) -> dict[str, Any]:
        return self.text("I would say it is a bug.")

    def refusal(self) -> dict[str, Any]:
        return load("anthropic_refusal.json")

    def cut_answer(self) -> dict[str, Any]:
        body = load("anthropic_structured.json")
        body["content"][1]["text"] = '{"label": "b'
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


class GeminiProvider(Provider):
    name = "gemini"
    model_class = GeminiModel
    reported_model = "gemini-test-001"
    garbage_message = "not JSON"
    refusal_message = "refused: the answer was blocked"

    def sdk_client(self, http: Any) -> Any:
        return genai.Client(
            api_key=KEY,
            vertexai=False,
            http_options=types.HttpOptions(
                httpx_client=http, retry_options=types.HttpRetryOptions(attempts=1)
            ),
        )

    def timeout_and_retries(self, client: Any) -> tuple[float, int]:
        options = client._api_client._http_options
        return options.timeout / 1000, options.retry_options.attempts - 1

    def text(self, text: str = "Hello there.", tokens: tuple[int, int] = (12, 4)) -> dict[str, Any]:
        body = load("gemini_answer.json")
        body["candidates"][0]["content"]["parts"][-1]["text"] = text
        usage = body["usageMetadata"]
        usage["promptTokenCount"] = tokens[0]
        usage["candidatesTokenCount"] = tokens[1] - usage["thoughtsTokenCount"]
        return body

    def answer(self, value: dict[str, Any], tokens: tuple[int, int] = (30, 9)) -> dict[str, Any]:
        return self.text(json.dumps(value), tokens)

    def garbage(self) -> dict[str, Any]:
        return self.text("I would say it is a bug.")

    def refusal(self) -> dict[str, Any]:
        body = self.text()
        body["candidates"][0] = {"finishReason": "SAFETY", "index": 0}
        return body

    def cut_answer(self) -> dict[str, Any]:
        body = self.text('{"label": "b')
        body["candidates"][0]["finishReason"] = "MAX_TOKENS"
        return body

    def cut_text(self) -> dict[str, Any]:
        body = self.text("Once upon")
        body["candidates"][0]["finishReason"] = "MAX_TOKENS"
        return body

    def error(self, status: int, message: str = "Something went wrong.") -> httpx.Response:
        body = {"error": {"code": status, "message": message, "status": "TEST"}}
        return httpx.Response(status, json=body)

    def seen(self, request: httpx.Request) -> Seen:
        sent = json.loads(request.content)
        system = "".join(p["text"] for p in sent.get("systemInstruction", {}).get("parts", []))
        turns = [
            {
                "role": "assistant" if turn["role"] == "model" else "user",
                "content": "".join(part.get("text", "") for part in turn["parts"]),
            }
            for turn in sent["contents"]
        ]
        asked = sent["generationConfig"]
        key = request.headers["x-goog-api-key"]
        return Seen(system, turns, asked["maxOutputTokens"], asked.get("temperature"), key)

    def last_turn(self, request: httpx.Request) -> list[str]:
        parts = json.loads(request.content)["contents"][-1]["parts"]
        return [
            f"data:{p['inlineData']['mime_type']};base64,{_plain(p['inlineData']['data'])}"
            if "inlineData" in p
            else p["text"]
            for p in parts
        ]

    def tool_calls(self, *calls: tuple[str, Any], text: str = "") -> dict[str, Any]:
        body = self.text(text)
        content = body["candidates"][0]["content"]
        content["parts"] = ([{"text": text}] if text else []) + [
            {"functionCall": {"name": name, "args": arguments}} for name, arguments in calls
        ]
        return body

    def sent_tools(self, request: httpx.Request) -> list[tuple[str, str, Any]]:
        return [
            (f["name"], f["description"], f["parameters_json_schema"])
            for tool in json.loads(request.content).get("tools", [])
            for f in tool["functionDeclarations"]
        ]


def _plain(data: str) -> str:
    """Base64 as the other providers write it: this SDK uses the URL-safe letters."""
    return data.replace("-", "+").replace("_", "/")


PROVIDERS = {
    "openai": OpenAIProvider(),
    "anthropic": AnthropicProvider(),
    "minimax": MiniMaxProvider(),
    "gemini": GeminiProvider(),
}


@pytest.fixture(params=list(PROVIDERS))
def provider(request: pytest.FixtureRequest) -> Provider:
    found: Provider = PROVIDERS[request.param]
    return found


@pytest.fixture(params=["openai", "anthropic"])
def server(request: pytest.FixtureRequest) -> Provider:
    """The providers with the setting `structured_mode`."""
    return PROVIDERS[request.param]


@pytest.fixture
def gemini() -> Provider:
    """The Gemini adapter, for the tests of what only Gemini does."""
    return PROVIDERS["gemini"]


@pytest.fixture
def minimax() -> Provider:
    """The MiniMax adapter, for the tests of what only MiniMax does."""
    return PROVIDERS["minimax"]
