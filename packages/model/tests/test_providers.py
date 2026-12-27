"""The tests every provider implementation must pass: one module, run for every provider (the
`provider` fixture of conftest.py). A test that needs an optional feature runs only for the
providers that offer it (`provider.needs`)."""

from __future__ import annotations

import base64
import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import httpx2 as httpx
import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_model import Completion, ToolCall

SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "label": {"type": "string", "enum": ["bug", "billing"]},
        "score": {"type": "number"},
    },
    "required": ["label"],
}
Handler = Callable[[httpx.Request], httpx.Response]


def returns(body: dict[str, Any], status: int = 200) -> Handler:
    return lambda request: httpx.Response(status, json=body)


# ---- answers --------------------------------------------------------------------------------


def test_complete_gives_the_text_and_the_counts(provider: Any, tmp_path: Path) -> None:
    seen: list[Any] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(provider.seen(request))
        return httpx.Response(200, json=provider.text())

    model = provider.make(tmp_path, handler)
    temperature = 0.2 if "temperature" in provider.model_class.features else None
    answer = model.complete(
        "How are you?",
        system="Be brief.",
        history=[{"role": "user", "content": "Hi"}, {"role": "assistant", "content": "Hello"}],
        max_tokens=50,
        temperature=temperature,
    )
    assert answer == Completion("Hello there.", None, provider.reported_model, 12, 4, "stop")
    [sent] = seen
    assert sent.system == "Be brief."
    assert sent.messages == [
        {"role": "user", "content": "Hi"},
        {"role": "assistant", "content": "Hello"},
        {"role": "user", "content": "How are you?"},
    ]
    assert (sent.max_tokens, sent.temperature, sent.key) == (50, temperature, provider.key)


def test_settings_fill_what_the_call_leaves_out(provider: Any, tmp_path: Path) -> None:
    seen: list[Any] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(provider.seen(request))
        return httpx.Response(200, json=provider.text())

    temperature = 0.5 if "temperature" in provider.model_class.features else None
    provider.make(tmp_path, handler, max_tokens=77, temperature=temperature).complete("hi")
    provider.make(tmp_path, handler).complete("hi")
    assert (seen[0].max_tokens, seen[0].temperature, seen[0].system) == (77, temperature, "")
    assert (seen[1].max_tokens, seen[1].temperature) == (provider.defaults[0], None)


def test_structured_gives_the_checked_value(provider: Any, tmp_path: Path) -> None:
    provider.needs("structured")
    value = {"label": "bug", "score": 0.9}
    model = provider.make(tmp_path, returns(provider.answer(value)))
    answer = model.structured("Classify this.", SCHEMA)
    assert answer.data == value and json.loads(answer.text) == value
    assert (answer.input_tokens, answer.output_tokens) == (30, 9)
    assert answer.model == provider.reported_model and answer.stop_reason == "stop"
    assert "additionalProperties" not in SCHEMA  # the caller's schema is not changed


def test_an_answer_that_is_not_there_or_does_not_fit_can_be_retried(
    provider: Any, tmp_path: Path
) -> None:
    provider.needs("structured")
    cases = [
        (provider.garbage(), provider.garbage_message),
        (provider.answer({"label": "spam"}), r"\$\.label: expected one of"),
        (provider.answer({"score": 1}), r"\$\.label: required property is missing"),
        (provider.answer({"label": "bug", "extra": 1}), r"\$\.extra: unexpected property"),
    ]
    for body, message in cases:
        model = provider.make(tmp_path, returns(body))
        with pytest.raises(DriverError, match=message) as error:
            model.structured("x", SCHEMA)
        assert error.value.retryable is True


def test_a_refusal_cannot_be_retried(provider: Any, tmp_path: Path) -> None:
    model = provider.make(tmp_path, returns(provider.refusal()))
    calls: list[Callable[[], Completion]] = [lambda: model.complete("x")]
    if "structured" in provider.model_class.features:
        calls.append(lambda: model.structured("x", SCHEMA))
    for call in calls:
        with pytest.raises(DriverError, match=provider.refusal_message) as error:
            call()
        assert error.value.retryable is False


def test_a_cut_structured_answer_cannot_be_retried_a_cut_text_is_returned(
    provider: Any, tmp_path: Path
) -> None:
    if "structured" in provider.model_class.features:
        model = provider.make(tmp_path, returns(provider.cut_answer()))
        with pytest.raises(DriverError, match="raise max_tokens") as error:
            model.structured("x", SCHEMA)
        assert error.value.retryable is False
    cut = provider.make(tmp_path, returns(provider.cut_text())).complete("x")
    assert (cut.text, cut.stop_reason) == ("Once upon", "length")


def test_a_bad_schema_name_or_history_fails_before_any_request(
    provider: Any, tmp_path: Path
) -> None:
    def never(request: httpx.Request) -> httpx.Response:
        raise AssertionError("no request expected")

    model = provider.make(tmp_path, never)
    with pytest.raises(DriverError, match="history") as bad_history:
        model.complete("x", history=[{"role": "system", "content": "no"}])
    assert bad_history.value.retryable is False
    provider.needs("structured")
    for schema in (
        {"type": "object", "properties": {"a": {"type": "string", "pattern": "x"}}},
        {"type": "array", "items": {"type": "string"}},
        {"$ref": "#/x"},
    ):
        with pytest.raises(DriverError, match="schema at") as error:
            model.structured("x", schema)
        assert error.value.retryable is False
    with pytest.raises(DriverError, match="name") as bad_name:
        model.structured("x", SCHEMA, name="has space")
    assert bad_name.value.retryable is False


LIMITED: dict[str, Any] = {
    "type": "object",
    "properties": {
        "score": {"type": "integer", "minimum": 0, "maximum": 10},
        "note": {"type": ["string", "null"], "maxLength": 5},
    },
    "required": ["score", "note"],
}


def test_the_limits_are_not_sent_and_are_checked_on_the_answer(
    provider: Any, tmp_path: Path
) -> None:
    provider.needs("structured")
    seen: list[str] = []
    answers = [
        {"score": 10, "note": None},
        {"score": 11, "note": "short"},
        {"score": 1, "note": "too long"},
    ]

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request.content.decode())
        return httpx.Response(200, json=provider.answer(answers[len(seen) - 1]))

    model = provider.make(tmp_path, handler)
    assert model.structured("x", LIMITED).data == answers[0]
    for place in (r"\$\.score: expected at most 10", r"\$\.note: expected at most 5 characters"):
        with pytest.raises(DriverError, match=place) as error:
            model.structured("x", LIMITED)
        assert error.value.kind == "invalid_request"
    assert len(seen) == 3
    for sent in seen:
        assert "maximum" not in sent and "maxLength" not in sent and '"null"' in sent


# ---- errors ---------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("status", "retryable"),
    [(429, True), (500, True), (503, True), (529, True), (400, False), (401, False),
     (403, False), (404, False), (422, False)],
)  # fmt: skip
def test_each_status_says_whether_to_retry(
    provider: Any, tmp_path: Path, status: int, retryable: bool
) -> None:
    model = provider.make(tmp_path, lambda request: provider.error(status))
    with pytest.raises(DriverError) as error:
        model.complete("secret prompt text")
    assert error.value.retryable is retryable
    message = str(error.value)
    assert message.startswith(f"{provider.name} test-model: status {status}:")
    assert "secret prompt text" not in message


def test_the_key_is_never_in_an_error_message(provider: Any, tmp_path: Path) -> None:
    model = provider.make(
        tmp_path, lambda request: provider.error(401, f"Incorrect API key: {provider.key}")
    )
    with pytest.raises(DriverError) as error:
        model.complete("x")
    assert provider.key not in str(error.value) and "Incorrect API key" in str(error.value)


def test_a_timeout_and_a_connection_error_can_be_retried(provider: Any, tmp_path: Path) -> None:
    def timeout(request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("slow", request=request)

    def refused(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("no route", request=request)

    with pytest.raises(DriverError, match="timed out") as slow:
        provider.make(tmp_path, timeout).complete("x")
    assert slow.value.retryable is True
    with pytest.raises(DriverError, match="connection error") as down:
        provider.make(tmp_path, refused).complete("x")
    assert down.value.retryable is True


def test_the_sdk_does_not_retry_by_itself(provider: Any, tmp_path: Path) -> None:
    calls: list[int] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(1)
        response: httpx.Response = provider.error(429)
        return response

    with pytest.raises(DriverError):
        provider.make(tmp_path, handler).complete("x")
    assert len(calls) == 1
    real = driver_for_test(
        provider.model_class,
        root=tmp_path,
        settings={"model": "m", "timeout_s": 7.0},
        environ={"SKEIN_DRIVERS__MODEL__API_KEY": provider.key},
    )._client()  # the real builder
    assert provider.timeout_and_retries(real) == (7.0, 0)


def busy_then(provider: Any, answer: dict[str, Any], calls: list[int]) -> Handler:
    """A provider that answers 429 once, then `answer`."""

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(1)
        if len(calls) > 1:
            return httpx.Response(200, json=answer)
        busy: httpx.Response = provider.error(429)
        busy.headers["retry-after"] = "0"
        return busy

    return handler


def test_the_core_repeats_a_call_that_was_refused_for_a_moment(
    provider: Any, tmp_path: Path
) -> None:
    provider.needs("structured")
    calls: list[int] = []
    model = provider.make(tmp_path, busy_then(provider, provider.answer({"label": "bug"}), calls))
    model.call_retries = 3  # what a binding has in a run
    assert model.structured("x", SCHEMA).data == {"label": "bug"}
    assert len(calls) == 2
    assert model.metrics.values["driver_retries"] == 1


def test_one_try_gives_the_error_of_the_provider(provider: Any, tmp_path: Path) -> None:
    provider.needs("structured")
    calls: list[int] = []
    model = provider.make(tmp_path, busy_then(provider, provider.answer({"label": "bug"}), calls))
    model.call_retries = 1
    with pytest.raises(DriverError) as error:
        model.structured("x", SCHEMA)
    assert error.value.kind == "rate_limit" and len(calls) == 1
    assert "driver_retries" not in model.metrics.values


def test_an_answer_that_does_not_fit_is_not_asked_for_again_by_the_core(
    provider: Any, tmp_path: Path
) -> None:
    provider.needs("structured")
    calls: list[int] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(1)
        return httpx.Response(200, json=provider.garbage())

    model = provider.make(tmp_path, handler)
    model.call_retries = 3
    with pytest.raises(DriverError, match=provider.garbage_message):
        model.structured("x", SCHEMA)
    assert len(calls) == 1  # the retry of the step asks again


# ---- settings -------------------------------------------------------------------------------


def test_settings_come_from_the_binding_and_the_environment(provider: Any, tmp_path: Path) -> None:
    env = {"SKEIN_DRIVERS__MODEL__API_KEY": provider.key, "SKEIN_DRIVERS__MODEL__MODEL": "from-env"}
    driver = driver_for_test(
        provider.model_class, root=tmp_path, settings={"model": "from-yaml"}, environ=env
    )
    assert driver.config.model == "from-yaml"  # a given setting wins over the environment
    only_env = driver_for_test(provider.model_class, root=tmp_path, environ=env)
    assert only_env.config.model == "from-env" and only_env.config.api_key == provider.key
    config = only_env.config
    assert (config.max_tokens, config.timeout_s, config.log_prompts) == (*provider.defaults, False)
    assert config.temperature is None


def test_a_missing_model_or_key_is_a_settings_problem(provider: Any, tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="model"):
        driver_for_test(
            provider.model_class,
            root=tmp_path,
            environ={"SKEIN_DRIVERS__MODEL__API_KEY": provider.key},
        )
    with pytest.raises(ValueError, match="api_key|API_KEY"):
        driver_for_test(provider.model_class, root=tmp_path, settings={"model": "m"})
    defs = {d.name: (d.secret, d.required) for d in provider.model_class.settings()}
    assert defs["api_key"] == (True, True) and defs["model"] == (False, True)


# ---- the log ----------------------------------------------------------------------------


def test_log_records_per_call(provider: Any, tmp_path: Path) -> None:
    model = provider.make(tmp_path, returns(provider.text()))
    model.complete("a secret prompt", system="a secret system")
    model.complete("again")
    records = model.log.records
    assert [r["level"] for r in records] == ["info", "info"]
    fields = records[0]["fields"]
    assert set(fields) == {
        "provider", "model", "capability", "input_tokens", "output_tokens",
        "duration_ms", "stop_reason",
    }  # fmt: skip
    assert (fields["provider"], fields["model"], fields["capability"]) == (
        provider.name,
        provider.reported_model,
        "complete",
    )
    assert (fields["input_tokens"], fields["output_tokens"], fields["stop_reason"]) == (
        12,
        4,
        "stop",
    )
    assert isinstance(fields["duration_ms"], int)
    assert model.metrics.values == {}  # the core counts calls and tokens (docs/model.md · Usage)
    text = json.dumps(records)
    assert "a secret prompt" not in text and "a secret system" not in text
    assert provider.key not in text


def test_a_structured_call_is_logged_as_structured(provider: Any, tmp_path: Path) -> None:
    provider.needs("structured")
    model = provider.make(tmp_path, returns(provider.answer({"label": "bug"})))
    model.structured("x", SCHEMA)
    assert model.log.records[0]["fields"]["capability"] == "structured"


def test_log_prompts_adds_a_debug_record(provider: Any, tmp_path: Path) -> None:
    model = provider.make(tmp_path, returns(provider.text()), log_prompts=True)
    model.complete("the prompt", system="the system")
    info, debug = model.log.records
    assert (info["level"], debug["level"]) == ("info", "debug")
    assert debug["fields"] == {
        "provider": provider.name,
        "capability": "complete",
        "prompt": "the prompt",
        "system": "the system",
        "text": "Hello there.",
    }
    assert provider.key not in json.dumps(model.log.records)


# ---- images (T8.3) ------------------------------------------------------------------------

PNG = b"\x89PNG\r\n\x1a\n" + b"\x00" * 8
JPEG = b"\xff\xd8\xff\xe0" + b"\x00" * 8


def _images(tmp_path: Path) -> list[str]:
    first, second = tmp_path / "first.png", tmp_path / "second.jpg"
    first.write_bytes(PNG)
    second.write_bytes(JPEG)
    return [str(first), str(second)]


def _url(media_type: str, data: bytes) -> str:
    return f"data:{media_type};base64,{base64.b64encode(data).decode()}"


def test_images_go_in_order_before_the_text(provider: Any, tmp_path: Path) -> None:
    if "images" not in provider.model_class.features:
        pytest.skip(f"{provider.name} does not take images")
    turns: list[list[str]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        turns.append(provider.last_turn(request))
        body = provider.answer({"label": "bug"}) if len(turns) == 2 else provider.text()
        return httpx.Response(200, json=body)

    model = provider.make(tmp_path, handler)
    images = _images(tmp_path)
    expected = [_url("image/png", PNG), _url("image/jpeg", JPEG)]
    model.complete("What is this?", images=images)
    assert turns == [[*expected, "What is this?"]]
    if "structured" in provider.model_class.features:
        model.structured("Classify this.", SCHEMA, images=images)
        assert turns[1] == [*expected, "Classify this."]


def test_no_images_send_the_turn_as_before(provider: Any, tmp_path: Path) -> None:
    turns: list[list[str]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        turns.append(provider.last_turn(request))
        return httpx.Response(200, json=provider.text())

    model = provider.make(tmp_path, handler)
    model.complete("hi", images=[])
    model.complete("hi", images=None)
    assert turns == [["hi"], ["hi"]]


def test_an_image_that_breaks_a_check_sends_no_request(provider: Any, tmp_path: Path) -> None:
    if "images" not in provider.model_class.features:
        pytest.skip(f"{provider.name} does not take images")

    def never(request: httpx.Request) -> httpx.Response:
        raise AssertionError("no request expected")

    model = provider.make(tmp_path, never)
    text = tmp_path / "notes.png"
    text.write_text("not an image")
    calls: list[Callable[[], Completion]] = [
        lambda: model.complete("x", images=[str(text)]),
        lambda: model.complete("x", images=[str(tmp_path / "missing.png")]),
    ]
    if "structured" in provider.model_class.features:
        calls.append(lambda: model.structured("x", SCHEMA, images=[str(text)]))
    for call in calls:
        with pytest.raises(DriverError, match=provider.name) as error:
            call()
        assert error.value.retryable is False


def test_the_number_of_images_is_logged(provider: Any, tmp_path: Path) -> None:
    if "images" not in provider.model_class.features:
        pytest.skip(f"{provider.name} does not take images")
    model = provider.make(tmp_path, returns(provider.text()))
    model.complete("x", images=_images(tmp_path))
    assert model.log.records[0]["fields"]["images"] == 2


# ---- tools (T10.1) ------------------------------------------------------------------------

WEATHER = {
    "name": "weather",
    "description": "The weather in a city.",
    "parameters": {
        "type": "object",
        "properties": {"city": {"type": "string"}},
        "required": ["city"],
    },
}
TIME = {
    "name": "time",
    "description": "The time in a city.",
    "parameters": {"type": "object", "properties": {"city": {"type": "string"}}},
}


def test_tools_are_offered_and_the_calls_come_back(provider: Any, tmp_path: Path) -> None:
    provider.needs("tools")
    seen: list[Any] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(provider.sent_tools(request))
        body = provider.tool_calls(("weather", {"city": "Paris"}), ("time", {"city": "Rome"}))
        return httpx.Response(200, json=body)

    answer = provider.make(tmp_path, handler).complete("Weather in Paris?", tools=[WEATHER, TIME])
    assert answer.calls == [
        ToolCall("weather", {"city": "Paris"}),
        ToolCall("time", {"city": "Rome"}),
    ]
    assert answer.stop_reason == "stop" and answer.data is None
    assert seen == [
        [
            ("weather", "The weather in a city.", WEATHER["parameters"]),
            ("time", "The time in a city.", TIME["parameters"]),
        ]
    ]


def test_without_tools_there_are_no_calls(provider: Any, tmp_path: Path) -> None:
    seen: list[Any] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(provider.sent_tools(request))
        return httpx.Response(200, json=provider.text())

    answer = provider.make(tmp_path, handler).complete("hi")
    assert answer.calls == [] and seen == [[]]


def test_a_text_answer_to_tools_has_no_calls(provider: Any, tmp_path: Path) -> None:
    provider.needs("tools")
    model = provider.make(tmp_path, returns(provider.text("It is sunny.")))
    answer = model.complete("Weather?", tools=[WEATHER])
    assert (answer.text, answer.calls) == ("It is sunny.", [])


def test_bad_tools_fail_before_any_request(provider: Any, tmp_path: Path) -> None:
    provider.needs("tools")

    def never(request: httpx.Request) -> httpx.Response:
        raise AssertionError("no request expected")

    model = provider.make(tmp_path, never)
    bad = [
        [WEATHER, WEATHER],
        [{**WEATHER, "name": "has space"}],
        [{**WEATHER, "parameters": {"type": "string"}}],
        [{**WEATHER, "parameters": {"type": "object", "properties": {"a": {"pattern": "x"}}}}],
        [{"name": "weather"}],
    ]
    for tools in bad:
        with pytest.raises(DriverError, match="tool") as error:
            model.complete("x", tools=tools)
        assert error.value.retryable is False, tools


def test_a_call_that_does_not_fit_can_be_retried(provider: Any, tmp_path: Path) -> None:
    provider.needs("tools")
    cases = [
        (provider.tool_calls(("weather", {"town": "Paris"})), r"\$\.city: required"),
        (provider.tool_calls(("news", {"city": "Paris"})), "a tool that was not offered: news"),
    ]
    for body, message in cases:
        model = provider.make(tmp_path, returns(body))
        with pytest.raises(DriverError, match=message) as error:
            model.complete("x", tools=[WEATHER])
        assert error.value.retryable is True


def test_arguments_that_are_not_json_can_be_retried(provider: Any, tmp_path: Path) -> None:
    provider.needs("tools")
    if provider.name in ("anthropic", "gemini"):
        pytest.skip(f"{provider.name} sends the arguments as an object, never as text")
    model = provider.make(tmp_path, returns(provider.tool_calls(("weather", "{city: Paris"))))
    with pytest.raises(DriverError, match="not JSON") as error:
        model.complete("x", tools=[WEATHER])
    assert error.value.retryable is True
