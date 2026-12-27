"""Settings a model refuses, `extra_params`, and the usage in the call record (T12.14)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import httpx2 as httpx
import pytest
from skein import ModelRefusal
from skein.sdk.driver import DriverError

SCHEMA = {"type": "object", "properties": {"label": {"type": "string"}}, "required": ["label"]}
REFUSED = "Unsupported value: 'Temperature' does not support 0.2 with this model."


def recorded(driver: Any) -> list[Any]:
    calls: list[Any] = []
    driver.recorder = lambda call, error: calls.append(call)
    return calls


def picky(provider: Any, seen: list[Any], message: str = REFUSED) -> Any:
    """A model that takes no temperature."""

    def handler(request: httpx.Request) -> httpx.Response:
        temperature = provider.seen(request).temperature
        seen.append(temperature)
        if temperature is not None:
            return provider.error(400, message)  # type: ignore[no-any-return]
        return httpx.Response(200, json=provider.text())

    return handler


def test_a_refused_setting_is_left_out_and_remembered(provider: Any, tmp_path: Path) -> None:
    provider.needs("temperature")
    seen: list[Any] = []
    model = provider.make(tmp_path, picky(provider, seen), temperature=0.2)
    calls = recorded(model)
    assert model.complete("x").text == "Hello there."
    assert seen == [0.2, None]
    [warning] = [r for r in model.log.records if r["level"] == "warning"]
    assert warning["fields"] == {
        "provider": provider.name,
        "model": "test-model",
        "setting": "temperature",
    }
    model.complete("again", temperature=0.7)
    assert seen == [0.2, None, None]
    assert [call.dropped for call in calls] == [["temperature"], ["temperature"]]

    # Another job of the run has another object and the same store.
    other = provider.make(tmp_path, picky(provider, seen), temperature=0.2)
    other.store = model.store
    other.complete("x")
    assert seen[3:] == [None]
    assert not [r for r in other.log.records if r["level"] == "warning"]


def test_another_model_still_gets_the_setting(provider: Any, tmp_path: Path) -> None:
    provider.needs("temperature")
    seen: list[Any] = []
    first = provider.make(tmp_path, picky(provider, seen), temperature=0.2)
    first.complete("x")
    second = provider.make(
        tmp_path / "b", picky(provider, seen), temperature=0.2, model="other-model"
    )
    second.store = first.store
    second.complete("x")
    assert seen == [0.2, None, 0.2, None]


def test_on_unsupported_fail(provider: Any, tmp_path: Path) -> None:
    provider.needs("temperature")
    seen: list[Any] = []
    model = provider.make(tmp_path, picky(provider, seen), temperature=0.2, on_unsupported="fail")
    with pytest.raises(DriverError, match="does not support") as error:
        model.complete("x")
    assert error.value.kind == "invalid_request" and seen == [0.2]


def test_on_unsupported_has_two_values(provider: Any, tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="on_unsupported"):
        provider.make(tmp_path, lambda _: None, on_unsupported="ignore")


@pytest.mark.parametrize("status", [400, 500])
def test_other_errors_are_not_tried_again(provider: Any, tmp_path: Path, status: int) -> None:
    provider.needs("temperature")
    asked: list[int] = []

    def handler(request: httpx.Request) -> httpx.Response:
        asked.append(1)
        text = "the prompt is too long" if status == 400 else "temperature sensor broken"
        return provider.error(status, text)  # type: ignore[no-any-return]

    with pytest.raises(DriverError):
        provider.make(tmp_path, handler, temperature=0.2).complete("x")
    assert len(asked) == 1


def test_extra_params_are_in_the_body_and_never_dropped(provider: Any, tmp_path: Path) -> None:
    bodies: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        bodies.append(json.loads(request.content))
        if len(bodies) == 1:
            return httpx.Response(200, json=provider.text())
        return provider.error(400, "unknown field top_k, see also temperature")  # type: ignore[no-any-return]

    model = provider.make(tmp_path, handler, extra_params={"top_k": 5, "nested": {"a": [1]}})
    model.complete("x")
    assert bodies[0]["top_k"] == 5 and bodies[0]["nested"] == {"a": [1]}
    with pytest.raises(DriverError, match="top_k"):
        model.complete("x")
    assert len(bodies) == 2


def test_extra_params_win(provider: Any, tmp_path: Path) -> None:
    """They are merged last."""
    provider.needs("temperature")
    seen: list[Any] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(json.loads(request.content))
        return httpx.Response(200, json=provider.text())

    model = provider.make(tmp_path, handler, temperature=0.2, extra_params={"temperature": 0.9})
    model.complete("x")
    assert seen[0]["temperature"] == 0.9


def test_the_call_record_has_the_tokens(provider: Any, tmp_path: Path) -> None:
    provider.needs("structured")
    answers = [provider.text(), provider.answer({"label": "bug"}), provider.garbage()]
    model = provider.make(tmp_path, lambda _: httpx.Response(200, json=answers.pop(0)))
    calls = recorded(model)
    model.complete("x")
    model.structured("x", SCHEMA)
    with pytest.raises(DriverError):
        model.structured("x", SCHEMA)
    assert [(c.input_tokens, c.output_tokens) for c in calls[:2]] == [(12, 4), (30, 9)]
    assert calls[2].input_tokens > 0 and calls[2].output_tokens > 0


def test_a_refusal_counts_its_tokens(provider: Any, tmp_path: Path) -> None:
    provider.needs("structured")
    model = provider.make(tmp_path, lambda _: httpx.Response(200, json=provider.refusal()))
    calls = recorded(model)
    with pytest.raises(ModelRefusal):
        model.structured("x", SCHEMA)
    assert calls[0].input_tokens > 0
