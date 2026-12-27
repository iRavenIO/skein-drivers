"""T8.1: each implementation says which optional features it offers (docs/model.md · Features),
and a call that needs a missing one fails before any request."""

from __future__ import annotations

import inspect
from pathlib import Path
from typing import Any, ClassVar

import pytest
from skein.sdk.driver import DriverError
from skein.sdk.fakes import fake
from skein.testing import driver_for_test

from skein_drivers_model import Model, ToolCall
from skein_drivers_model.anthropic import AnthropicModel
from skein_drivers_model.minimax import MiniMaxModel
from skein_drivers_model.openai import OpenAIModel

ALL = frozenset({"structured", "images", "temperature", "tools", "embeddings"})


def test_the_contract_knows_the_features_of_the_docs() -> None:
    assert Model.features == ALL


@pytest.mark.parametrize(
    ("implementation", "features"),
    [
        (OpenAIModel, ALL),
        (AnthropicModel, ALL - {"embeddings"}),
        (MiniMaxModel, frozenset({"structured", "images", "tools"})),
    ],
)
def test_each_implementation_offers_what_the_docs_say(
    implementation: type[Model], features: frozenset[str]
) -> None:
    assert implementation.features == features


class _NoImages(OpenAIModel):
    features: ClassVar[frozenset[str]] = frozenset({"structured", "temperature"})


def test_a_missing_feature_fails_before_any_request(tmp_path: Path) -> None:
    model = driver_for_test(
        _NoImages,
        root=tmp_path,
        settings={"model": "m"},
        environ={"SKEIN_DRIVERS__MODEL__API_KEY": "k"},
    )
    model._client = lambda: pytest.fail("no request may be sent")  # type: ignore[method-assign]
    with pytest.raises(DriverError, match="openai does not take images") as caught:
        model._require("images", "images")
    assert caught.value.retryable is False
    model._require("structured", "structured answers")


@pytest.mark.parametrize("implementation", [Model, OpenAIModel, AnthropicModel, MiniMaxModel])
@pytest.mark.parametrize(
    ("capability", "last"), [("complete", ["images", "tools"]), ("structured", ["images"])]
)
def test_the_new_parameters_come_last_and_are_optional(
    implementation: type[Model], capability: str, last: list[str]
) -> None:
    """New inputs are optional parameters at the end (T8.2 images, T10.1 tools), so every call
    of 0.1.0 still works."""
    parameters = list(inspect.signature(getattr(implementation, capability)).parameters.values())
    tail = parameters[-len(last) :]
    assert [(p.name, p.default) for p in tail] == [(name, None) for name in last]


def test_a_fake_takes_images(tmp_path: Path) -> None:
    model: Any = fake(
        Model,
        answers={
            "complete": {
                "text": "a cat",
                "data": None,
                "model": "fake",
                "input_tokens": 1,
                "output_tokens": 1,
                "stop_reason": "stop",
            }
        },
    )
    assert model.complete("What is this?", images=["cat.png"]).text == "a cat"
    assert model.calls[-1][1]["images"] == ["cat.png"]


def test_a_fake_answers_tool_calls_and_old_scripts_still_build() -> None:
    answer = {
        "text": "",
        "data": None,
        "model": "fake",
        "input_tokens": 1,
        "output_tokens": 1,
        "stop_reason": "stop",
    }
    calls = [{"name": "weather", "arguments": {"city": "Paris"}}]
    model: Any = fake(
        Model, answers={"complete": {"$sequence": [{**answer, "calls": calls}, answer]}}
    )
    assert model.complete("x", tools=[]).calls == [ToolCall("weather", {"city": "Paris"})]
    assert model.complete("x").calls == []  # a mapping without calls, as in 0.1.0 scripts
