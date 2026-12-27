"""The contract: what the `decide` driver can do. No I/O, no dependency."""

from __future__ import annotations

import json
import re
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any, Literal

from skein import Driver, capability
from skein.sdk.driver import DriverError

TYPES = ("choice", "yes_no", "scale")
YES_NO = ("yes", "no")
MAX_OPTIONS = {"choice": 255, "scale": 10}  # what every provider takes (docs/decide.md)
_NAME = re.compile(r"[A-Za-z0-9_-]{1,64}")


@dataclass(frozen=True)
class Question:
    """One typed question about the state."""

    type: Literal["choice", "yes_no", "scale"]
    options: tuple[str, ...] = ()  # `choice`: any order; `scale`: from low to high
    instructions: str = ""  # what to decide; empty: the name of the question says it
    criteria: dict[str, str] | None = None  # option (or yes, no) -> when it is the answer


@dataclass(frozen=True)
class Answer:
    """The answer to one question."""

    answer: str  # one of the options, or yes or no
    probs: dict[str, float]  # every option -> its probability; they sum to 1
    confidence: float  # 0 to 1
    calibrated: bool  # whether the probabilities come from a model trained to give them


Decision = dict[str, Answer]


class Decide(Driver):
    """Ask a decision model typed questions about a state, and get probabilities."""

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        if capability == "decide":
            if not params["questions"]:
                raise _refuse("decide needs at least one question")
            _check_state(params["state"])
            for name, given in params["questions"].items():
                _check(name, question(name, given))

    @capability(idempotent=True)
    def decide(
        self,
        state: str | dict[str, Any],
        questions: Mapping[str, Question | Mapping[str, Any]],
    ) -> Decision:
        """The answer to every question about the state, by the question's name. A mapping with
        the fields of a `Question` is a question too."""
        raise NotImplementedError


def question(name: str, given: Any) -> Question:
    """A question as an object: a mapping with the same fields is one too."""
    if isinstance(given, Question):
        return given
    if not isinstance(given, Mapping):
        raise _refuse(f"question {name}: give a Question, not {type(given).__name__}")
    unknown = sorted(set(given) - {"type", "options", "instructions", "criteria"})
    if unknown or "type" not in given:
        what = f"unknown field {unknown[0]!r}" if unknown else "it has no type"
        raise _refuse(f"question {name}: {what}")
    listed = given.get("options") or ()
    _check_listed(name, listed)
    return Question(**{**given, "options": tuple(listed)})


def _check_listed(name: str, listed: Any) -> None:
    if not isinstance(listed, list | tuple):
        raise _refuse(f"question {name}: options is a list, not {type(listed).__name__}")


def _check_state(state: Any) -> None:
    try:
        json.dumps(state, ensure_ascii=False, allow_nan=False).encode()
    except (TypeError, ValueError) as error:
        raise _refuse(f"the state is not JSON: {error}") from None


def options(asked: Question) -> tuple[str, ...]:
    """The possible answers, in order."""
    return YES_NO if asked.type == "yes_no" else tuple(asked.options)


def _check(name: str, asked: Question) -> None:
    where = f"question {name}"
    if not _NAME.fullmatch(str(name)):
        raise _refuse(f"{where}: a name is 1 to 64 letters, digits, _ and -")
    if asked.type not in TYPES:
        raise _refuse(f"{where}: type is choice, yes_no or scale, not {asked.type!r}")
    _check_listed(name, asked.options)
    if asked.criteria is not None and not isinstance(asked.criteria, Mapping):
        raise _refuse(f"{where}: criteria is an object: option -> when it is the answer")
    if asked.type == "yes_no":
        if asked.options:
            raise _refuse(f"{where}: yes_no takes no options")
    else:
        most = MAX_OPTIONS[asked.type]
        if not all(isinstance(option, str) and option.strip() for option in asked.options):
            raise _refuse(f"{where}: an option is a text that is not empty")
        if not 2 <= len(asked.options) <= most:
            raise _refuse(f"{where}: {asked.type} needs 2 to {most} options")
        if len(set(asked.options)) != len(asked.options):
            raise _refuse(f"{where}: an option appears twice")
    for option in asked.criteria or {}:
        if option not in options(asked):
            raise _refuse(f"{where}: criteria for {option!r}, which is not an option")


def _refuse(message: str) -> DriverError:
    return DriverError(message, kind="invalid_request")
