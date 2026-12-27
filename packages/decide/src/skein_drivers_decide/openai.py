"""`OpenAIDecide`: OpenAI's Decisions API (docs/decide.md · Providers)."""

from __future__ import annotations

from typing import Any

from skein_drivers_decide.contract import YES_NO, Question
from skein_drivers_decide.http import (
    BaseConfig,
    ProviderDecide,
    as_text,
    by_level,
    criterion,
    instructions,
)


class OpenAIDecide(ProviderDecide):
    """OpenAI's decision models, for example `gpt-6-luna`."""

    provider = "openai"
    url = "https://api.openai.com"
    path = "/v1/decisions"

    class Config(BaseConfig):
        """The settings of every provider."""

    config: Config

    def _request(self, state: str | dict[str, Any], asked: dict[str, Question]) -> dict[str, Any]:
        questions = [_question(name, q) for name, q in asked.items()]
        return {"model": self.config.model, "input": as_text(state), "questions": questions}

    def _answers(self, body: dict[str, Any], asked: dict[str, Question]) -> dict[str, Any]:
        """Matched by name; an answer without one, as a refusal may be, by its order."""
        answers = body["answers"]
        if len(answers) != len(asked):
            raise ValueError(f"{len(answers)} answers for {len(asked)} questions")
        named = {given["name"]: given for given in answers if given.get("name")}
        unnamed = iter([given for given in answers if not given.get("name")])
        return {name: named[name] if name in named else next(unnamed, None) for name in asked}

    def _probabilities(self, given: dict[str, Any], asked: Question) -> dict[str, float]:
        if asked.type == "yes_no":
            return {"yes": given["probability"], "no": 1 - given["probability"]}
        found = {item["value"]: item["probability"] for item in given["probabilities"]}
        if asked.type == "scale":  # by the position of the level
            return by_level(found, asked)
        return found


def _question(name: str, asked: Question) -> dict[str, Any]:
    text = instructions(name, asked)
    if asked.type == "yes_no":
        for option in YES_NO:  # a predicate has no place for criteria
            if (asked.criteria or {}).get(option):
                text += f"\nAnswer {option} when: {criterion(asked, option)}"
        return {"type": "predicate", "name": name, "instructions": text}
    many, one = ("choices", "value") if asked.type == "choice" else ("levels", "label")
    listed = [{one: option, "description": criterion(asked, option)} for option in asked.options]
    kind = "choice" if asked.type == "choice" else "score"
    return {"type": kind, "name": name, "instructions": text, many: listed}
