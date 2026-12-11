"""OpenAIModel against a mocked HTTP API (T4.3)."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import httpx2 as httpx
import openai
import pytest
from skein.sdk.driver import DriverError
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


# ---- answers --------------------------------------------------------------------------------


def test_openai_complete_gives_the_text_and_the_counts(tmp_path: Path) -> None:
    seen: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(json.loads(request.content))
        assert request.headers["authorization"] == f"Bearer {KEY}"
        return httpx.Response(200, json=body("openai_chat.json"))

    model = make(tmp_path, handler)
    answer = model.complete(
        "How are you?",
        system="Be brief.",
        history=[{"role": "user", "content": "Hi"}, {"role": "assistant", "content": "Hello"}],
        max_tokens=50,
        temperature=0.2,
    )
    assert answer == Completion("Hello there.", None, "gpt-test-2026-01-01", 12, 4, "stop")
    [sent] = seen
    assert sent["model"] == "gpt-test"
    assert sent["messages"] == [
        {"role": "system", "content": "Be brief."},
        {"role": "user", "content": "Hi"},
        {"role": "assistant", "content": "Hello"},
        {"role": "user", "content": "How are you?"},
    ]
    assert sent["max_completion_tokens"] == 50 and sent["temperature"] == 0.2
    assert "max_tokens" not in sent and "response_format" not in sent


def test_openai_settings_fill_what_the_call_leaves_out(tmp_path: Path) -> None:
    seen: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(json.loads(request.content))
        return httpx.Response(200, json=body("openai_chat.json"))

    make(tmp_path, handler, max_tokens=77, temperature=0.5).complete("hi")
    assert seen[0]["max_completion_tokens"] == 77 and seen[0]["temperature"] == 0.5
    make(tmp_path, handler).complete("hi")
    assert seen[1]["max_completion_tokens"] == 1024 and "temperature" not in seen[1]


def test_openai_a_compatible_server_gets_max_tokens(tmp_path: Path) -> None:
    seen: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(json.loads(request.content))
        return httpx.Response(200, json=body("openai_chat.json"))

    make(tmp_path, handler, base_url="http://localhost:8000/v1").complete("hi", max_tokens=9)
    assert seen[0]["max_tokens"] == 9 and "max_completion_tokens" not in seen[0]


def test_openai_structured_sends_a_strict_schema_and_checks_the_answer(tmp_path: Path) -> None:
    seen: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(json.loads(request.content))
        return httpx.Response(200, json=body("openai_structured.json"))

    answer = make(tmp_path, handler).structured("Classify this.", SCHEMA, name="ticket")
    assert answer.data == {"label": "bug", "score": 0.9}
    assert json.loads(answer.text) == answer.data
    assert (answer.input_tokens, answer.output_tokens, answer.stop_reason) == (30, 9, "stop")
    sent = seen[0]["response_format"]
    assert sent["type"] == "json_schema" and sent["json_schema"]["name"] == "ticket"
    assert sent["json_schema"]["strict"] is True
    assert sent["json_schema"]["schema"]["additionalProperties"] is False
    assert sent["json_schema"]["schema"]["required"] == ["label", "score"]
    assert "additionalProperties" not in SCHEMA  # the caller's schema is not changed


def test_openai_an_answer_that_is_not_json_or_does_not_fit_can_be_retried(
    tmp_path: Path,
) -> None:
    for content, message in (
        ("not json at all", "not JSON"),
        ('{"label": "spam"}', r"\$\.label: expected one of"),
        ('{"score": 1}', r"\$\.label: required property is missing"),
    ):
        payload = body("openai_structured.json")
        payload["choices"][0]["message"]["content"] = content
        model = make(tmp_path, fixed(payload))
        with pytest.raises(DriverError, match=message) as error:
            model.structured("x", SCHEMA)
        assert error.value.retryable is True


def test_openai_a_refusal_cannot_be_retried(tmp_path: Path) -> None:
    model = make(tmp_path, reply("openai_refusal.json"))
    calls: list[Callable[[], Completion]] = [
        lambda: model.complete("x"),
        lambda: model.structured("x", SCHEMA),
    ]
    for call in calls:
        with pytest.raises(DriverError, match="refused: I cannot help with that") as error:
            call()
        assert error.value.retryable is False


def test_openai_a_cut_structured_answer_cannot_be_retried(tmp_path: Path) -> None:
    payload = body("openai_structured.json")
    payload["choices"][0]["finish_reason"] = "length"
    payload["choices"][0]["message"]["content"] = '{"label": "bu'
    model = make(tmp_path, lambda request: httpx.Response(200, json=payload))
    with pytest.raises(DriverError, match="raise max_tokens") as error:
        model.structured("x", SCHEMA)
    assert error.value.retryable is False
    cut = model.complete("x")  # a cut text answer is returned, with the reason
    assert cut.stop_reason == "length"


def test_openai_a_bad_schema_fails_before_any_request(tmp_path: Path) -> None:
    def never(request: httpx.Request) -> httpx.Response:
        raise AssertionError("no request expected")

    model = make(tmp_path, never)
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
    with pytest.raises(DriverError, match="history") as bad_history:
        model.complete("x", history=[{"role": "system", "content": "no"}])
    assert bad_history.value.retryable is False


# ---- errors ---------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("status", "retryable"),
    [(429, True), (500, True), (503, True), (400, False), (401, False), (403, False),
     (404, False), (422, False)],
)  # fmt: skip
def test_openai_each_status_says_whether_to_retry(
    tmp_path: Path, status: int, retryable: bool
) -> None:
    model = make(tmp_path, reply("openai_error.json", status))
    with pytest.raises(DriverError) as error:
        model.complete("secret prompt text")
    assert error.value.retryable is retryable
    message = str(error.value)
    assert message.startswith(f"openai gpt-test: status {status}:")
    assert "secret prompt text" not in message


def test_openai_the_key_is_never_in_an_error_message(tmp_path: Path) -> None:
    payload = body("openai_error.json")
    payload["error"]["message"] = payload["error"]["message"].replace("KEY_PLACEHOLDER", KEY)
    model = make(tmp_path, lambda request: httpx.Response(401, json=payload))
    with pytest.raises(DriverError) as error:
        model.complete("x")
    assert KEY not in str(error.value) and "Incorrect API key" in str(error.value)


def test_openai_a_timeout_and_a_connection_error_can_be_retried(tmp_path: Path) -> None:
    def timeout(request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("slow", request=request)

    def refused(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("no route", request=request)

    with pytest.raises(DriverError, match="timed out") as slow:
        make(tmp_path, timeout).complete("x")
    assert slow.value.retryable is True
    with pytest.raises(DriverError, match="connection error") as down:
        make(tmp_path, refused).complete("x")
    assert down.value.retryable is True


def test_openai_the_sdk_does_not_retry_by_itself(tmp_path: Path) -> None:
    calls: list[int] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(1)
        return httpx.Response(429, json=body("openai_error.json"))

    with pytest.raises(DriverError):
        make(tmp_path, handler).complete("x")
    assert len(calls) == 1
    real = driver_for_test(
        OpenAIModel,
        root=tmp_path,
        settings={"model": "m", "timeout_s": 7.0, "base_url": "http://x/v1", "organization": "o"},
        environ={"SKEIN_DRIVERS__MODEL__API_KEY": KEY},
    )._client()  # the real builder
    assert real.max_retries == 0 and real.timeout == 7.0
    assert str(real.base_url) == "http://x/v1/" and real.organization == "o"


# ---- settings -------------------------------------------------------------------------------


def test_openai_settings_come_from_the_binding_and_the_environment(tmp_path: Path) -> None:
    driver = driver_for_test(
        OpenAIModel,
        root=tmp_path,
        settings={"model": "from-yaml"},
        environ={"SKEIN_DRIVERS__MODEL__API_KEY": KEY, "SKEIN_DRIVERS__MODEL__MODEL": "from-env"},
    )
    assert driver.config.model == "from-yaml"  # a given setting wins over the environment
    only_env = driver_for_test(
        OpenAIModel,
        root=tmp_path,
        environ={"SKEIN_DRIVERS__MODEL__API_KEY": KEY, "SKEIN_DRIVERS__MODEL__MODEL": "from-env"},
    )
    assert only_env.config.model == "from-env"
    assert driver.config.api_key == KEY
    assert (driver.config.max_tokens, driver.config.timeout_s, driver.config.log_prompts) == (
        1024,
        60.0,
        False,
    )
    assert (driver.config.base_url, driver.config.organization) == ("", "")
    assert driver.config.temperature is None


def test_openai_a_missing_model_or_key_is_a_settings_problem(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="model"):
        driver_for_test(OpenAIModel, root=tmp_path, environ={"SKEIN_DRIVERS__MODEL__API_KEY": KEY})
    with pytest.raises(ValueError, match="api_key|API_KEY"):
        driver_for_test(OpenAIModel, root=tmp_path, settings={"model": "m"})
    names = {d.name: (d.secret, d.required) for d in OpenAIModel.settings()}
    assert names["api_key"] == (True, True) and names["model"] == (False, True)


# ---- log and metrics ------------------------------------------------------------------------


def test_openai_log_records_and_metrics_per_call(tmp_path: Path) -> None:
    model = make(tmp_path, reply("openai_chat.json"))
    model.complete("a secret prompt", system="a secret system")
    model.complete("again")
    records = model.log.records  # type: ignore[union-attr]
    assert [r["level"] for r in records] == ["info", "info"]
    fields = records[0]["fields"]
    assert set(fields) == {
        "provider", "model", "capability", "input_tokens", "output_tokens",
        "duration_ms", "stop_reason",
    }  # fmt: skip
    assert (fields["provider"], fields["model"], fields["capability"]) == (
        "openai",
        "gpt-test-2026-01-01",
        "complete",
    )
    assert (fields["input_tokens"], fields["output_tokens"], fields["stop_reason"]) == (
        12,
        4,
        "stop",
    )
    assert isinstance(fields["duration_ms"], int)
    assert model.metrics.values == {  # type: ignore[union-attr]
        "model_calls": 2,
        "model_input_tokens": 24,
        "model_output_tokens": 8,
    }
    text = json.dumps(records)
    assert "a secret prompt" not in text and "a secret system" not in text and KEY not in text


def test_openai_log_prompts_adds_a_debug_record(tmp_path: Path) -> None:
    model = make(tmp_path, reply("openai_chat.json"), log_prompts=True)
    model.complete("the prompt", system="the system")
    info, debug = model.log.records  # type: ignore[union-attr]
    assert (info["level"], debug["level"]) == ("info", "debug")
    assert debug["fields"] == {
        "provider": "openai",
        "capability": "complete",
        "prompt": "the prompt",
        "system": "the system",
        "text": "Hello there.",
    }
    assert KEY not in json.dumps(model.log.records)  # type: ignore[union-attr]
