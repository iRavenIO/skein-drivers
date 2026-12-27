"""The decision models that share the request of TypeSafe's Jev: TypeSafe itself, OpenRouter
and Perplexity (docs/decide.md · Providers)."""

from __future__ import annotations

from typing import Any

from skein_drivers_decide.contract import Question
from skein_drivers_decide.http import BaseConfig, ProviderDecide, by_level, criterion, instructions


class _NamedQuestions(ProviderDecide):
    """Questions and answers are objects by name; a yes-or-no question is a `noul`."""

    def _request(self, state: str | dict[str, Any], asked: dict[str, Question]) -> dict[str, Any]:
        questions = {name: _question(name, q) for name, q in asked.items()}
        return {"model": self.config.model, "state": state, "questions": questions}

    def _answers(self, body: dict[str, Any], asked: dict[str, Question]) -> dict[str, Any]:
        answers: dict[str, Any] = body["answers"]
        return answers

    def _probabilities(self, given: dict[str, Any], asked: Question) -> dict[str, float]:
        if asked.type == "yes_no":
            return {"yes": given["noul"], "no": 1 - given["noul"]}
        found: dict[str, float] = given["probabilities"]
        if asked.type == "scale":  # by the position of the level
            return by_level(found, asked)
        return found


def _question(name: str, asked: Question) -> dict[str, Any]:
    text = instructions(name, asked)
    if asked.type == "yes_no":
        sent: dict[str, Any] = {"type": "noul", "instructions": text}
        if asked.criteria:
            words = {"yes": "true", "no": "false"}
            sent["criteria"] = {words[option]: when for option, when in asked.criteria.items()}
        return sent
    if asked.type == "choice":
        when = {option: criterion(asked, option) for option in asked.options}
        return {"type": "choice", "instructions": text, "criteria": when}
    levels = [_level(asked, option) for option in asked.options]
    return {"type": "score", "instructions": text, "criteria": levels}


def _level(asked: Question, option: str) -> str:
    when = criterion(asked, option)
    return option if when == option else f"{option}: {when}"


class TypeSafeDecide(_NamedQuestions):
    """TypeSafe's Jev models, for example `jev-latest`."""

    provider = "typesafe"
    url = "https://api.typesafe.ai"
    path = "/v1/systemone"

    class Config(BaseConfig):
        """The settings of every provider."""

    config: Config


class OpenRouterDecide(_NamedQuestions):
    """The decision models OpenRouter offers, for example `typesafe/jev-1.14`."""

    provider = "openrouter"
    url = "https://openrouter.ai/api"
    path = "/v1/decisions"

    class Config(BaseConfig):
        """The settings of every provider."""

    config: Config


class PerplexityDecide(_NamedQuestions):
    """Perplexity's decider models, for example `pplx-decider-latest`."""

    provider = "perplexity"
    url = "https://api.perplexity.ai"
    path = "/v1/decisions"

    class Config(BaseConfig):
        """The settings of every provider."""

    config: Config
