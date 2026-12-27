"""What is specific to OpenAIModel; the tests every provider passes are in test_providers.py."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import httpx2 as httpx
import openai
import pytest
from skein.sdk.driver import ModelRefusal
from skein.testing import driver_for_test

from skein_drivers_model import Completion
from skein_drivers_model.openai import OpenAIModel

RESPONSES = Path(__file__).parent / "responses"
KEY = "sk-test-key-0123456789"
SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "label": {"type": "string", "enum": ["bug", "billing"]},
        "score": {"type": "number"},
    },
    "required": ["label"],
}
Handler = Callable[[httpx.Request], httpx.Response]


def body(name: str) -> dict[str, Any]:
    loaded: dict[str, Any] = json.loads((RESPONSES / name).read_text(encoding="utf-8"))
    return loaded


def reply(name: str, status: int = 200) -> Handler:
    return lambda request: httpx.Response(status, json=body(name))


def fixed(payload: dict[str, Any], status: int = 200) -> Handler:
    return lambda request: httpx.Response(status, json=payload)


def make(tmp_path: Path, handler: Handler, **settings: Any) -> OpenAIModel:
    driver = driver_for_test(
        OpenAIModel,
        root=tmp_path,
        settings={"model": "gpt-test", **settings},
        environ={"SKEIN_DRIVERS__MODEL__API_KEY": KEY},
    )
    client = openai.OpenAI(
        api_key=KEY,
        max_retries=0,
        http_client=httpx.Client(transport=httpx.MockTransport(handler)),
    )
    driver._client = lambda: client  # type: ignore[method-assign]
    return driver


# ---- what only OpenAI does -----------------------------------------------------------------


def test_openai_messages_start_with_the_system_turn_and_name_the_model(tmp_path: Path) -> None:
    seen: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(json.loads(request.content))
        return httpx.Response(200, json=body("openai_chat.json"))

    make(tmp_path, handler).complete("How are you?", system="Be brief.", max_tokens=50)
    assert seen[0]["model"] == "gpt-test"
    assert seen[0]["messages"][0] == {"role": "system", "content": "Be brief."}
    assert seen[0]["max_completion_tokens"] == 50
    assert "max_tokens" not in seen[0] and "response_format" not in seen[0]


def test_openai_a_compatible_server_gets_max_tokens(tmp_path: Path) -> None:
    seen: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(json.loads(request.content))
        return httpx.Response(200, json=body("openai_chat.json"))

    make(tmp_path, handler, base_url="http://localhost:8000/v1").complete("hi", max_tokens=9)
    assert seen[0]["max_tokens"] == 9 and "max_completion_tokens" not in seen[0]


def test_openai_structured_sends_a_strict_schema(tmp_path: Path) -> None:
    seen: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(json.loads(request.content))
        return httpx.Response(200, json=body("openai_structured.json"))

    answer = make(tmp_path, handler).structured("Classify this.", SCHEMA, name="ticket")
    assert answer.data == {"label": "bug", "score": 0.9}
    sent = seen[0]["response_format"]
    assert sent["type"] == "json_schema" and sent["json_schema"]["name"] == "ticket"
    assert sent["json_schema"]["strict"] is True
    assert sent["json_schema"]["schema"]["additionalProperties"] is False
    assert sent["json_schema"]["schema"]["required"] == ["label", "score"]


def test_openai_the_real_client_gets_the_endpoint_and_the_organization(tmp_path: Path) -> None:
    real = driver_for_test(
        OpenAIModel,
        root=tmp_path,
        settings={"model": "m", "base_url": "http://x/v1", "organization": "o"},
        environ={"SKEIN_DRIVERS__MODEL__API_KEY": KEY},
    )._client()
    assert str(real.base_url) == "http://x/v1/" and real.organization == "o"
    default = driver_for_test(
        OpenAIModel,
        root=tmp_path,
        settings={"model": "m"},
        environ={"SKEIN_DRIVERS__MODEL__API_KEY": KEY},
    )
    assert (default.config.base_url, default.config.organization) == ("", "")


def test_openai_other_finish_reasons_pass_through(tmp_path: Path) -> None:
    payload = body("openai_chat.json")
    payload["choices"][0]["finish_reason"] = "content_filter"
    assert make(tmp_path, fixed(payload)).complete("x").stop_reason == "content_filter"


def test_openai_a_refusal_is_a_model_refusal(tmp_path: Path) -> None:
    model = make(tmp_path, reply("openai_refusal.json"))
    calls: list[Callable[[], Completion]] = [
        lambda: model.complete("x"),
        lambda: model.structured("x", SCHEMA),
    ]
    for call in calls:
        with pytest.raises(ModelRefusal, match="refused: I cannot help") as error:
            call()
        assert error.value.kind == "refusal"
