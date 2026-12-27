"""Every implementation against recorded answers (docs/decide.md). Nobody has run them against
the real services."""

from __future__ import annotations

import json
import logging
from collections.abc import Callable
from pathlib import Path
from typing import Any

import httpx2 as httpx
import pytest
from skein import ModelRefusal
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_decide import Question
from skein_drivers_decide.openai import OpenAIDecide
from skein_drivers_decide.typesafe import OpenRouterDecide, PerplexityDecide, TypeSafeDecide

KEY = "sk-test-key-0123456789"
NAMED = [TypeSafeDecide, OpenRouterDecide, PerplexityDecide]
ALL = [*NAMED, OpenAIDecide]
ADDRESS = {
    TypeSafeDecide: "https://api.typesafe.ai/v1/systemone",
    OpenRouterDecide: "https://openrouter.ai/api/v1/decisions",
    PerplexityDecide: "https://api.perplexity.ai/v1/decisions",
    OpenAIDecide: "https://api.openai.com/v1/decisions",
}
QUESTIONS = {
    "urgent": Question("yes_no", criteria={"yes": "money is lost"}),
    "kind": Question("choice", ("bug", "billing"), "Which team?", {"bug": "The app fails."}),
    "anger": Question("scale", ("calm", "cross", "furious"), criteria={"furious": "Insults."}),
}


def named(answers: dict[str, Any]) -> dict[str, Any]:
    return {
        "model": "m-1",
        "answers": answers,
        "usage": {"input_tokens": 120, "output_tokens": 3},
    }


NAMED_BODY = named(
    {
        "urgent": {"type": "noul", "noul": 0.75},
        "kind": {
            "type": "choice",
            "choice": "billing",
            "confidence": 0.8,
            "probabilities": {"bug": 0.1, "billing": 0.9},
        },
        "anger": {
            "type": "score",
            "score": 1.5,
            "confidence": 0.6,
            "legend": {"0": "calm", "1": "cross", "2": "furious"},
            "probabilities": {"0": 0.1, "1": 0.2, "2": 0.6},  # does not sum to 1
        },
    }
)
OPENAI_BODY = {
    "model": "m-1",
    "answers": [
        {"type": "predicate", "name": "urgent", "probability": 0.75},
        {
            "type": "choice",
            "name": "kind",
            "choice": "billing",
            "confidence": 0.8,
            "probabilities": [
                {"value": "bug", "probability": 0.1},
                {"value": "billing", "probability": 0.9},
            ],
        },
        {
            "type": "score",
            "name": "anger",
            "score": 1.5,
            "confidence": 0.6,
            "probabilities": [
                {"value": 0, "label": "calm", "probability": 0.1},
                {"value": 1, "label": "cross", "probability": 0.2},
                {"value": 2, "label": "furious", "probability": 0.6},
            ],
        },
    ],
    "usage": {"input_tokens": 120, "output_tokens": 3},
}


def make(
    cls: type[Any], folder: Path, handler: Callable[[httpx.Request], httpx.Response], **more: Any
) -> Any:
    environ = {"SKEIN_DRIVERS__DECIDE__API_KEY": KEY}
    driver = driver_for_test(cls, folder, {"model": "m", **more}, environ)
    driver._http = lambda: httpx.Client(transport=httpx.MockTransport(handler))
    return driver


def body_of(cls: type[Any]) -> dict[str, Any]:
    return OPENAI_BODY if cls is OpenAIDecide else NAMED_BODY


@pytest.mark.parametrize("cls", ALL)
def test_the_answers_of_every_provider(cls: type[Any], tmp_path: Path) -> None:
    driver = make(cls, tmp_path, lambda _: httpx.Response(200, json=body_of(cls)))
    decision = driver.decide("I was charged twice!", QUESTIONS)
    assert list(decision) == ["urgent", "kind", "anger"]
    urgent, kind, anger = decision.values()
    assert (urgent.answer, urgent.probs, urgent.confidence) == (
        "yes",
        {"yes": 0.75, "no": 0.25},
        0.75,
    )
    assert (kind.answer, kind.probs, kind.confidence) == (
        "billing",
        {"bug": 0.1, "billing": 0.9},
        0.8,
    )
    assert anger.answer == "furious" and anger.confidence == 0.6
    assert anger.probs == pytest.approx({"calm": 1 / 9, "cross": 2 / 9, "furious": 6 / 9})
    assert sum(anger.probs.values()) == pytest.approx(1, abs=1e-9)
    assert all(answer.calibrated for answer in decision.values())


@pytest.mark.parametrize("cls", ALL)
def test_the_request(cls: type[Any], tmp_path: Path) -> None:
    requests: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return httpx.Response(200, json=body_of(cls))

    make(cls, tmp_path, handler).decide({"text": "Zahlung ü"}, QUESTIONS)
    make(cls, tmp_path, handler, base_url="https://proxy.test/x/").decide("s", QUESTIONS)
    assert str(requests[0].url) == ADDRESS[cls]
    assert str(requests[1].url) == "https://proxy.test/x" + cls.path
    assert requests[0].headers["authorization"] == f"Bearer {KEY}"
    sent = json.loads(requests[0].content)
    assert sent["model"] == "m"
    if cls is OpenAIDecide:
        assert json.loads(sent["input"]) == {"text": "Zahlung ü"}
        assert sent["questions"] == [
            {
                "type": "predicate",
                "name": "urgent",
                "instructions": "urgent\nAnswer yes when: money is lost",
            },
            {
                "type": "choice",
                "name": "kind",
                "instructions": "Which team?",
                "choices": [
                    {"value": "bug", "description": "The app fails."},
                    {"value": "billing", "description": "billing"},
                ],
            },
            {
                "type": "score",
                "name": "anger",
                "instructions": "anger",
                "levels": [
                    {"label": "calm", "description": "calm"},
                    {"label": "cross", "description": "cross"},
                    {"label": "furious", "description": "Insults."},
                ],
            },
        ]
        return
    assert sent["state"] == {"text": "Zahlung ü"}
    assert sent["questions"] == {
        "urgent": {
            "type": "noul",
            "instructions": "urgent",
            "criteria": {"true": "money is lost"},
        },
        "kind": {
            "type": "choice",
            "instructions": "Which team?",
            "criteria": {"bug": "The app fails.", "billing": "billing"},
        },
        "anger": {
            "type": "score",
            "instructions": "anger",
            "criteria": ["calm", "cross", "furious: Insults."],
        },
    }


@pytest.mark.parametrize("cls", ALL)
@pytest.mark.parametrize(
    ("status", "kind", "retryable"),
    [
        (400, "invalid_request", False),
        (401, "auth", False),
        (402, "invalid_request", False),
        (429, "rate_limit", True),
        (500, "unavailable", True),
        (529, "unavailable", True),
    ],
)
def test_a_status_has_its_kind(
    cls: type[Any], tmp_path: Path, status: int, kind: str, retryable: bool
) -> None:
    reply = httpx.Response(
        status, json={"error": {"message": f"no {KEY}"}}, headers={"retry-after": "7"}
    )
    with pytest.raises(DriverError) as error:
        make(cls, tmp_path, lambda _: reply).decide("s", QUESTIONS)
    found = error.value
    assert (found.kind, found.retryable, found.retry_after_s) == (kind, retryable, 7.0)
    assert found.message == f"{cls.provider} m: status {status}: no ***"


@pytest.mark.parametrize(
    ("reply", "text"),
    [
        (httpx.Response(422, json={"detail": [{"msg": "bad level"}]}), "bad level"),
        (httpx.Response(504, text="<html>gateway</html>"), "gateway"),
    ],
)
def test_other_error_bodies(tmp_path: Path, reply: httpx.Response, text: str) -> None:
    with pytest.raises(DriverError, match=text):
        make(TypeSafeDecide, tmp_path, lambda _: reply).decide("s", QUESTIONS)


@pytest.mark.parametrize(
    ("problem", "kind"),
    [(httpx.ReadTimeout("slow"), "timeout"), (httpx.ConnectError("no route"), "unavailable")],
)
def test_a_connection_that_fails(tmp_path: Path, problem: Exception, kind: str) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        raise problem

    with pytest.raises(DriverError) as error:
        make(TypeSafeDecide, tmp_path, handler).decide("s", QUESTIONS)
    assert error.value.kind == kind and error.value.retryable


ONE = {"kind": QUESTIONS["kind"]}


@pytest.mark.parametrize(
    "answer",
    [
        {},
        {"kind": {"type": "choice"}},
        {"kind": {"type": "choice", "probabilities": {"bug": 0, "billing": 0}}},
        {"kind": {"type": "choice", "probabilities": {"bug": 0.5, "other": 0.5}}},
        {"kind": {"type": "choice", "probabilities": {"bug": -1, "billing": 2}}},
        {"kind": {"type": "choice", "probabilities": {"bug": "many", "billing": 2}}},
    ],
)
def test_an_answer_that_cannot_be_used(tmp_path: Path, answer: dict[str, Any]) -> None:
    driver = make(TypeSafeDecide, tmp_path, lambda _: httpx.Response(200, json=named(answer)))
    with pytest.raises(DriverError, match="the answer cannot be used") as error:
        driver.decide("s", ONE)
    assert error.value.kind == "invalid_request" and error.value.retryable


@pytest.mark.parametrize("cls", [OpenRouterDecide, OpenAIDecide])
def test_a_refused_question(cls: type[Any], tmp_path: Path) -> None:
    refusal = {"type": "refusal"}
    body = named({"kind": refusal})
    if cls is OpenAIDecide:
        body["answers"] = [{**refusal, "name": None}]
    with pytest.raises(ModelRefusal, match="refused question kind"):
        make(cls, tmp_path, lambda _: httpx.Response(200, json=body)).decide("s", ONE)


def test_a_mapping_is_a_question_too(tmp_path: Path) -> None:
    body = named({"kind": NAMED_BODY["answers"]["kind"]})
    driver = make(TypeSafeDecide, tmp_path, lambda _: httpx.Response(200, json=body))
    asked = {"kind": {"type": "choice", "options": ["bug", "billing"]}}
    assert driver.decide("s", asked)["kind"].answer == "billing"


def test_the_log_has_numbers_and_no_text(tmp_path: Path) -> None:
    driver = make(TypeSafeDecide, tmp_path, lambda _: httpx.Response(200, json=NAMED_BODY))
    driver.decide("a private text", QUESTIONS)
    [record] = driver.log.records
    assert record["fields"]["questions"] == 3 and record["fields"]["input_tokens"] == 120
    assert "private" not in json.dumps(record)


@pytest.mark.parametrize("cls", [TypeSafeDecide, OpenAIDecide])
def test_an_option_without_an_answer_is_an_error(cls: type[Any], tmp_path: Path) -> None:
    asked = {"kind": Question("choice", ("spam", "ham", "other"))}
    if cls is OpenAIDecide:
        body: dict[str, Any] = {
            "answers": [
                {
                    "type": "choice",
                    "name": "kind",
                    "probabilities": [{"value": "spam", "probability": 0.2}],
                }
            ]
        }
    else:
        body = named({"kind": {"type": "choice", "probabilities": {"spam": 0.2}}})
    driver = make(cls, tmp_path, lambda _: httpx.Response(200, json=body))
    with pytest.raises(DriverError, match="the answer cannot be used"):
        driver.decide("s", asked)


@pytest.mark.parametrize(
    ("state", "asked"),
    [
        ("s", {"type": "choice", "options": "abc"}),
        ("s", {"type": "choice", "options": 5}),
        ("s", Question("choice", "abc")),  # type: ignore[arg-type]
        ("s", {"type": "yes_no", "criteria": ["yes"]}),
        ({"a": float("nan")}, {"type": "yes_no"}),
        ({"a": object()}, {"type": "yes_no"}),
        ("\ud800", {"type": "yes_no"}),
    ],
)
def test_a_wrong_argument_is_refused(tmp_path: Path, state: Any, asked: Any) -> None:
    driver = make(TypeSafeDecide, tmp_path, lambda _: httpx.Response(500))
    with pytest.raises(DriverError) as error:
        driver.decide(state, {"q": asked})
    assert (error.value.kind, error.value.retryable) == ("invalid_request", False)


@pytest.mark.parametrize(
    "body",
    [
        {**named({"q": {"type": "noul", "noul": 0.5}}), "usage": [1]},
        named({"q": {"type": "noul", "noul": 0.5, "confidence": 7}}),
        named({"q": {"type": "noul", "noul": 0.5, "confidence": "nan"}}),
        named({"q": {"type": "noul", "noul": 10**400}}),
    ],
)
def test_an_answer_of_the_wrong_shape(tmp_path: Path, body: dict[str, Any]) -> None:
    driver = make(TypeSafeDecide, tmp_path, lambda _: httpx.Response(200, json=body))
    with pytest.raises(DriverError, match="the answer cannot be used"):
        driver.decide("s", {"q": Question("yes_no")})


def test_a_level_below_zero_is_no_level(tmp_path: Path) -> None:
    answer = {"type": "score", "probabilities": {"0": 0.5, "-1": 0.5}}
    body = named({"q": answer})
    driver = make(TypeSafeDecide, tmp_path, lambda _: httpx.Response(200, json=body))
    with pytest.raises(DriverError, match="the answer cannot be used"):
        driver.decide("s", {"q": Question("scale", ("low", "high"))})


def test_openai_answers_are_matched_by_name(tmp_path: Path) -> None:
    body = {
        "answers": [
            {"type": "predicate", "name": "b", "probability": 0.1},
            {"type": "predicate", "name": "a", "probability": 0.9},
        ]
    }
    driver = make(OpenAIDecide, tmp_path, lambda _: httpx.Response(200, json=body))
    found = driver.decide("s", {"a": Question("yes_no"), "b": Question("yes_no")})
    assert (found["a"].answer, found["b"].answer) == ("yes", "no")


def test_a_key_with_a_line_break_is_in_no_message(tmp_path: Path) -> None:
    key = "sk-hidden-0123456789\n"

    def handler(request: httpx.Request) -> httpx.Response:
        # What the HTTP library says of such a key: the line break is written as two characters.
        raise httpx.LocalProtocolError(f"Illegal header value {f'Bearer {key}'.encode()!r}")

    environ = {"SKEIN_DRIVERS__DECIDE__API_KEY": key}
    driver: Any = driver_for_test(TypeSafeDecide, tmp_path, {"model": "m"}, environ)
    driver._http = lambda: httpx.Client(transport=httpx.MockTransport(handler))
    with pytest.raises(DriverError, match="cannot connect") as error:
        driver.decide("s", QUESTIONS)
    assert "hidden" not in error.value.message


def test_the_log_of_a_call_has_no_whole_address(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)
    base = "http://decide.invalid/hidden-path"
    driver = make(TypeSafeDecide, tmp_path, lambda request: httpx.Response(401), base_url=base)
    with pytest.raises(DriverError):
        driver.decide("s", QUESTIONS)
    assert "HTTP Request: POST http://decide.invalid" in caplog.text
    assert "hidden" not in caplog.text


def test_a_base_url_that_is_no_address(tmp_path: Path) -> None:
    base = "http://me:hid/den@decide.invalid"
    driver = make(TypeSafeDecide, tmp_path, lambda request: httpx.Response(200), base_url=base)
    with pytest.raises(DriverError, match="base_url is not an address") as error:
        driver.decide("s", QUESTIONS)
    assert "hid" not in error.value.message and error.value.kind == "invalid_request"
