"""Answers that are errors in disguise, refused settings, and other edge cases."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path
from typing import Any

import httpx2 as httpx
import openai
import pytest
from skein.sdk.driver import DriverError, ModelRefusal
from skein.testing import driver_for_test

from skein_drivers_model.compatible import json_object
from skein_drivers_model.minimax import MiniMaxSpeech
from skein_drivers_model.openai import OpenAIModel, OpenAISpeech

SCHEMA = {"type": "object", "properties": {"label": {"type": "string"}}, "required": ["label"]}
SCORE = {
    "type": "object",
    "properties": {"score": {"type": "number", "minimum": 0, "maximum": 1}},
    "required": ["score"],
}
TOOL = {"name": "tag", "description": "Tag it.", "parameters": SCHEMA}
NO_TEMPERATURE = "Unsupported value: 'temperature' does not support 0.2 with this model."


def always(response: Callable[[], httpx.Response]) -> Callable[[httpx.Request], httpx.Response]:
    return lambda _: response()


def replying(body: Any) -> Callable[[httpx.Request], httpx.Response]:
    return always(lambda: httpx.Response(200, json=body))


def failure(model: Any, capability: str = "complete") -> DriverError:
    with pytest.raises(DriverError) as error:
        if capability == "structured":
            model.structured("x", SCHEMA)
        else:
            model.complete("x")
    return error.value


def emptied(provider: Any, content: Any, **more: Any) -> dict[str, Any]:
    """An answer of the provider with `content` in place of its choices or content."""
    body: dict[str, Any] = provider.text()
    body["content" if provider.name == "anthropic" else "choices"] = content
    return {**body, **more}


# ---- a status-200 answer without an answer ----------------------------------------------


@pytest.mark.parametrize("content", [None, []])
def test_no_choices_is_a_driver_error(server: Any, tmp_path: Path, content: Any) -> None:
    error = failure(server.make(tmp_path, replying(emptied(server, content))))
    assert error.kind == "invalid_request" and not error.retryable


@pytest.mark.parametrize(
    ("code", "kind"),
    [
        (429, "rate_limit"),
        (1002, "rate_limit"),
        (401, "auth"),
        (403, "auth"),
        (1004, "auth"),
        (502, "unavailable"),
        ("rate_limit_error", "rate_limit"),
        ("overloaded_error", "unavailable"),
        ("bad_thing", "invalid_request"),
    ],
)
def test_an_error_object_gives_the_kind(
    server: Any, tmp_path: Path, code: int | str, kind: str
) -> None:
    key = "code" if isinstance(code, int) else "type"
    body = {"error": {key: code, "message": f"no luck with {server.key}"}}
    error = failure(server.make(tmp_path, replying(body)))
    assert error.kind == kind and "no luck" in error.message and server.key not in error.message
    assert error.retryable is (kind in ("rate_limit", "unavailable"))


@pytest.mark.parametrize(("code", "kind"), [(1002, "rate_limit"), (1004, "auth")])
def test_minimax_base_resp_without_choices(
    minimax: Any, tmp_path: Path, code: int, kind: str
) -> None:
    body = {"choices": None, "base_resp": {"status_code": code, "status_msg": "no"}}
    assert failure(minimax.make(tmp_path, replying(body))).kind == kind


@pytest.mark.parametrize("content_type", ["text/html", "application/json"])
def test_a_page_points_at_base_url(server: Any, tmp_path: Path, content_type: str) -> None:
    def page() -> httpx.Response:
        headers = {"content-type": content_type}
        return httpx.Response(200, content=b"<html>Sign in</html>", headers=headers)

    model = server.make(tmp_path, always(page))
    error = failure(model)
    assert error.kind == "invalid_request" and not error.retryable
    assert "base_url" in error.message
    rows = model.probe()
    assert rows and not any(row.works for row in rows)


# ---- refused settings ----------------------------------------------------------------------


@pytest.mark.parametrize(
    "message",
    [
        "temperature: must be between 0 and 2",
        "temperature is above the maximum",
        "temperature: at most 2",
        "temperature <= 2 required",
        "temperature out of range",
        "Invalid schema: property 'temperature' has no type",
        "unknown field temperature_scale",
    ],
)
def test_a_message_about_something_else_is_no_refusal(
    server: Any, tmp_path: Path, message: str
) -> None:
    asked: list[int] = []

    def handler(request: httpx.Request) -> httpx.Response:
        asked.append(1)
        return server.error(400, message)  # type: ignore[no-any-return]

    failure(server.make(tmp_path, handler, temperature=0.2))
    assert len(asked) == 1


def test_a_refusal_late_in_a_long_message_counts(server: Any, tmp_path: Path) -> None:
    seen: list[Any] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(server.seen(request).temperature)
        if seen[-1] is not None:
            return server.error(400, "x " * 300 + NO_TEMPERATURE)  # type: ignore[no-any-return]
        return httpx.Response(200, json=server.text())

    server.make(tmp_path, handler, temperature=0.2).complete("x")
    assert seen == [0.2, None]


def test_the_param_of_the_error_names_the_setting(tmp_path: Path, server: Any) -> None:
    if server.name != "openai":
        pytest.skip("only OpenAI's errors have `param`")
    seen: list[Any] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(server.seen(request).temperature)
        if seen[-1] is None:
            return httpx.Response(200, json=server.text())
        error = {"message": "Unsupported value for this model.", "param": "temperature"}
        return httpx.Response(400, json={"error": error})

    server.make(tmp_path, handler, temperature=0.2).complete("x")
    assert seen == [0.2, None]


def test_a_setting_is_remembered_only_after_success(server: Any, tmp_path: Path) -> None:
    seen: list[Any] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(server.seen(request).temperature)
        return server.error(400, NO_TEMPERATURE if seen[-1] is not None else "too long")  # type: ignore[no-any-return]

    model = server.make(tmp_path, handler, temperature=0.2)
    failure(model)
    failure(model)
    assert seen == [0.2, None, 0.2, None]
    assert not [r for r in model.log.records if r["level"] == "warning"]


# ---- other edge cases ----------------------------------------------------------------------


@pytest.mark.parametrize(
    "text",
    [
        'The set {bug, billing} has it: {"label": "bug"}',
        '<think>I need {label}</think>{"label": "bug"} {"label": "no"}',
    ],
)
def test_json_mode_takes_the_first_complete_object(text: str) -> None:
    assert json_object(text) == '{"label": "bug"}'


def test_json_without_an_object_is_as_it_was() -> None:
    assert json_object("none") == "none" and json_object('a {"b') == '{"b'


@pytest.mark.parametrize("count", [0, 1])
def test_a_vector_is_missing(tmp_path: Path, count: int) -> None:
    provider_body = {
        "object": "list",
        "data": [{"object": "embedding", "index": n, "embedding": [1.0]} for n in range(count)],
        "model": "e",
        "usage": {"prompt_tokens": 3, "total_tokens": 3},
    }
    model = openai_model(tmp_path, replying(provider_body), embedding_model="e")
    with pytest.raises(DriverError) as error:
        model.embed(["a", "b", "c"])
    assert error.value.kind == "invalid_request"


def openai_model(tmp_path: Path, handler: Any, **settings: Any) -> Any:
    driver = driver_for_test(
        OpenAIModel,
        root=tmp_path,
        settings={"model": "m", **settings},
        environ={"SKEIN_DRIVERS__MODEL__API_KEY": "sk-test-key-0123456789"},
    )
    http = httpx.Client(transport=httpx.MockTransport(handler))
    client = openai.OpenAI(api_key="sk-test-key-0123456789", max_retries=0, http_client=http)
    driver._client = lambda: client  # type: ignore[method-assign]
    return driver


def speech(tmp_path: Path, name: str, handler: Any) -> Any:
    driver = driver_for_test(
        OpenAISpeech if name == "openai" else MiniMaxSpeech,
        root=tmp_path,
        settings={"model": "whisper-1"} if name == "openai" else {},
        environ={"SKEIN_DRIVERS__SPEECH__API_KEY": "sk-test-key-0123456789"},
    )
    http = httpx.Client(transport=httpx.MockTransport(handler))
    if name == "openai":
        client = openai.OpenAI(api_key="sk-test-key-0123456789", max_retries=0, http_client=http)
        driver._client = lambda: client  # type: ignore[attr-defined]
    else:
        driver._http = lambda: http  # type: ignore[attr-defined]
    return driver


def audio(tmp_path: Path) -> str:
    path = tmp_path / "call.mp3"
    path.write_bytes(b"ID3" + bytes(32))
    return str(path)


def test_embed_takes_a_list_not_a_text(tmp_path: Path) -> None:
    model = openai_model(tmp_path, always(lambda: httpx.Response(500)), embedding_model="e")
    with pytest.raises(DriverError, match="list of texts"):
        model.precheck("embed", {"texts": "abc"})


@pytest.mark.parametrize("number", ["NaN", "Infinity", "1e999"])
def test_a_number_that_is_not_finite_does_not_fit(server: Any, tmp_path: Path, number: str) -> None:
    body = server.text(f'{{"score": {number}}}')
    model = server.make(tmp_path, replying(body), structured_mode="json")
    with pytest.raises(DriverError, match="score"):
        model.structured("x", SCORE)


@pytest.mark.parametrize("arguments", ['{"label": "b', {"label": "bug"}])
def test_tool_arguments_cut_at_max_tokens(server: Any, tmp_path: Path, arguments: Any) -> None:
    if server.name == "anthropic" and isinstance(arguments, str):
        arguments = {}
    body = server.tool_calls(("tag", arguments))
    if server.name == "openai":
        body["choices"][0]["finish_reason"] = "length"
    else:
        body["stop_reason"] = "max_tokens"
    model = server.make(tmp_path, replying(body))
    with pytest.raises(DriverError, match="max_tokens") as error:
        model.complete("x", tools=[TOOL])
    assert error.value.kind == "invalid_request" and not error.value.retryable


def test_anthropic_input_tokens_include_the_cache(server: Any, tmp_path: Path) -> None:
    if server.name != "anthropic":
        pytest.skip("OpenAI's prompt_tokens has them")
    body = server.text(tokens=(5, 4))
    body["usage"].update(cache_read_input_tokens=9000, cache_creation_input_tokens=100)
    assert server.make(tmp_path, replying(body)).complete("x").input_tokens == 9105


def test_gemini_takes_no_gif(gemini: Any, tmp_path: Path) -> None:
    (tmp_path / "a.gif").write_bytes(b"GIF89a" + b"\x00" * 10)

    def never(request: httpx.Request) -> httpx.Response:
        raise AssertionError("no request expected")

    with pytest.raises(DriverError, match="GIF|gif"):
        gemini.make(tmp_path, never).complete("x", images=[str(tmp_path / "a.gif")])


@pytest.mark.parametrize("name", ["openai", "minimax"])
def test_segments_asked_and_none_given(tmp_path: Path, name: str) -> None:
    body = {"text": "Hello.", "duration": 1.0, "language": "en"}
    model = speech(tmp_path, name, replying(body))
    with pytest.raises(DriverError, match="segments"):
        model.transcribe(audio(tmp_path), segments=True)


@pytest.mark.parametrize(("code", "kind"), [(1002, "rate_limit"), (1004, "auth")])
def test_minimax_transcribe_reads_base_resp(tmp_path: Path, code: int, kind: str) -> None:
    body = {"base_resp": {"status_code": code, "status_msg": "no"}}
    model = speech(tmp_path, "minimax", replying(body))
    with pytest.raises(DriverError) as error:
        model.transcribe(audio(tmp_path))
    assert error.value.kind == kind


def test_minimax_duration_that_is_no_number(tmp_path: Path) -> None:
    model = speech(tmp_path, "minimax", replying({"text": "Hi.", "duration": "long"}))
    with pytest.raises(DriverError, match="duration"):
        model.transcribe(audio(tmp_path))


@pytest.mark.parametrize("capability", ["complete", "structured"])
def test_content_that_openai_blocks_is_a_refusal(tmp_path: Path, capability: str) -> None:
    choice = {
        "index": 0,
        "finish_reason": "content_filter",
        "message": {"role": "assistant", "content": None},
    }
    body = {
        "id": "x",
        "object": "chat.completion",
        "created": 0,
        "model": "m",
        "choices": [choice],
        "usage": {"prompt_tokens": 1, "completion_tokens": 0, "total_tokens": 1},
    }
    model = driver_for_test(
        OpenAIModel,
        root=tmp_path,
        settings={"model": "m"},
        environ={"SKEIN_DRIVERS__MODEL__API_KEY": "key-for-a-test"},
    )
    http = httpx.Client(transport=httpx.MockTransport(replying(body)))
    client = openai.OpenAI(api_key="key-for-a-test", max_retries=0, http_client=http)
    model._client = lambda: client  # type: ignore[method-assign]
    error = failure(model, capability)
    assert isinstance(error, ModelRefusal) and not error.retryable


# ---- Model Studio (Qwen) -----------------------------------------------------------------


def test_the_quota_a_minute_at_an_address_of_qwen_is_tried_again(
    server: Any, tmp_path: Path
) -> None:
    requests: list[int] = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(1)
        error = {"type": "insufficient_quota", "code": "insufficient_quota", "message": "No."}
        body = {"type": "error", "error": error}
        return httpx.Response(429, json=body, headers={"retry-after": "0"})

    # The handler answers: nothing leaves the machine.
    address = "https://dashscope-intl.aliyuncs.com/apps/anthropic"
    model = server.make(tmp_path, handler, base_url=address)
    model.call_retries = 3
    with pytest.raises(DriverError) as raised:
        model.complete("x")
    assert len(requests) == 3
    assert raised.value.retryable
