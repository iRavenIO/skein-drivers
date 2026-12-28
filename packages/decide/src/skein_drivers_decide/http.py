"""What the providers share: the settings, the request with its errors, and the check of the
probabilities (docs/decide.md)."""

from __future__ import annotations

import json
import math
import re
import time
from collections.abc import Mapping
from typing import Any

import httpx2 as httpx
from skein import ModelRefusal, Settings, setting
from skein.sdk.driver import DriverError

from skein_drivers_decide import logs
from skein_drivers_decide.contract import Answer, Decide, Decision, Question, options, question

_KINDS = {401: "auth", 403: "auth", 408: "timeout", 429: "rate_limit"}
MAX_MESSAGE = 300
# Control characters, and the signs that turn the direction of writing. They can change what a
# terminal shows. Joiners stay, so emoji and the letters of every language stay as they are.
CONTROLS = re.compile("[\\x00-\\x1f\\x7f-\\x9f\\u061c\\u200e\\u200f\\u202a-\\u202e\\u2066-\\u2069]")
CLOSE = 1e-6  # how far from 1 the sum of the probabilities may be


class BaseConfig(Settings):
    """The settings of every provider (docs/decide.md · Settings)."""

    api_key: str = setting(secret=True, doc="The API key of the provider.")
    model: str = setting(doc="The model name. There is no default: say which one a run uses.")
    base_url: str = setting("", doc="Another address. Empty: the provider's own.")
    timeout_s: float = setting(30.0, doc="Seconds before a request gives up.")


class ProviderDecide(Decide):
    """The part of an implementation that does not depend on the provider."""

    provider = ""
    url = ""  # the provider's own address, without the path
    path = ""
    config: Any  # the provider's `Config`; the core sets it before a capability runs

    def decide(
        self,
        state: str | dict[str, Any],
        questions: Mapping[str, Question | Mapping[str, Any]],
    ) -> Decision:
        asked = {name: question(name, given) for name, given in questions.items()}
        started = time.monotonic()
        body = self._post(self._request(state, asked))
        sent, received = self._tokens(body)
        self.usage(input_tokens=sent, output_tokens=received)  # also when the answer is no use
        try:
            given = self._answers(body, asked)
            decision = {name: self._answer(name, given[name], q) for name, q in asked.items()}
        except (
            KeyError,
            TypeError,
            AttributeError,
            IndexError,
            ValueError,
            OverflowError,
        ) as error:
            raise self._unusable(f"{type(error).__name__}: {error}") from None
        if self.log is not None:
            self.log.info(
                "decide call",
                provider=self.provider,
                model=self._clean(str(body.get("model") or self.config.model)),
                questions=len(asked),
                duration_ms=round((time.monotonic() - started) * 1000),
                input_tokens=sent,
                output_tokens=received,
            )
        return decision

    def _tokens(self, body: dict[str, Any]) -> tuple[int, int]:
        usage = body.get("usage") or {}
        try:
            sent = int(usage.get("input_tokens") or 0)
            return sent, int(usage.get("output_tokens") or 0)
        except (TypeError, AttributeError, ValueError, OverflowError):
            raise self._unusable("usage is not a count of tokens") from None

    # ---- what each provider says ----------------------------------------------------------

    def _request(self, state: str | dict[str, Any], asked: dict[str, Question]) -> dict[str, Any]:
        """The body of the request."""
        raise NotImplementedError

    def _answers(self, body: dict[str, Any], asked: dict[str, Question]) -> dict[str, Any]:
        """The provider's answer to each question, by name."""
        raise NotImplementedError

    def _probabilities(self, given: dict[str, Any], asked: Question) -> dict[str, float]:
        """The probability of each option, as the provider gives it."""
        raise NotImplementedError

    # ---- the answer -----------------------------------------------------------------------

    def _answer(self, name: str, given: dict[str, Any], asked: Question) -> Answer:
        if given["type"] == "refusal":
            raise ModelRefusal(f"{self._name()}: the model refused question {name}")
        found = self._probabilities(given, asked)
        known = options(asked)
        if set(found) != set(known):
            raise ValueError(f"question {name} does not have exactly the options that were asked")
        probs = {option: float(found[option] or 0.0) for option in known}
        total = sum(probs.values())
        if not all(math.isfinite(p) and p >= 0 for p in probs.values()) or total <= 0:
            raise ValueError(f"question {name} has no usable probabilities")
        if abs(total - 1) > CLOSE:
            probs = {option: p / total for option, p in probs.items()}
        best = max(probs, key=lambda option: probs[option])  # the first of equals
        confidence = given.get("confidence")
        sure = probs[best] if confidence is None else float(confidence)
        if not 0 <= sure <= 1:  # also false for NaN
            raise ValueError(f"question {name} has the confidence {sure}")
        return Answer(best, probs, sure, True)

    # ---- the request ----------------------------------------------------------------------

    def _http(self) -> httpx.Client:
        return httpx.Client(timeout=self.config.timeout_s)

    def _name(self) -> str:
        return f"{self.provider} {self.config.model}"

    def _unusable(self, problem: str) -> DriverError:
        """An answer that does not say what was asked. The step's retry asks again."""
        text = f"{self._name()}: the answer cannot be used ({self._clean(problem)})"
        return DriverError(text, retryable=True, kind="invalid_request")

    def _clean(self, text: str) -> str:
        """The text on one line, without the key, cut to a short length."""
        key = self.config.api_key
        # An HTTP library may quote a header with the line break of a key written out.
        for form in (key, repr(key)[1:-1], key.strip()):
            if form:
                text = text.replace(form, "***")
        line = " ".join(CONTROLS.sub(" ", text).split())
        return line if len(line) <= MAX_MESSAGE else line[:MAX_MESSAGE] + "..."

    def _post(self, body: dict[str, Any]) -> dict[str, Any]:
        address = (self.config.base_url or self.url).rstrip("/") + self.path
        headers = {"Authorization": f"Bearer {self.config.api_key}"}
        try:
            with self._http() as client, logs.quiet():
                response = client.post(address, json=body, headers=headers)
        except httpx.InvalidURL:  # its words may quote a part of the password
            text = f"{self._name()}: base_url is not an address"
            raise DriverError(text, kind="invalid_request", data={"sent": False}) from None
        except httpx.TimeoutException:
            raise DriverError(f"{self._name()}: the request timed out", kind="timeout") from None
        except httpx.HTTPError as error:
            text = f"{self._name()}: cannot connect: {self._clean(str(error))}"
            raise DriverError(text, kind="unavailable") from None
        status = response.status_code
        if status != 200:
            busy = status in (409, 425) or status >= 500
            raise DriverError(
                f"{self._name()}: status {status}: {self._clean(_message(response))}",
                kind="unavailable" if busy else _KINDS.get(status, "invalid_request"),
                retry_after_s=_seconds(response.headers.get("retry-after")),
            )
        try:
            answer = response.json()
        except ValueError:
            raise self._unusable("it is not JSON") from None
        if not isinstance(answer, dict):
            raise self._unusable("it is not an object")
        return answer


def by_level(found: Mapping[Any, float], asked: Question) -> dict[str, float]:
    """The probabilities of a `scale`, given by the position of the level."""
    places = {int(level): probability for level, probability in found.items()}
    if any(place < 0 for place in places):
        raise ValueError("there is no level below 0")
    return {asked.options[place]: probability for place, probability in places.items()}


def instructions(name: str, asked: Question) -> str:
    return asked.instructions or name


def criterion(asked: Question, option: str) -> str:
    """When the option is the answer; without a criterion, the option says it itself."""
    return (asked.criteria or {}).get(option) or option


def as_text(state: str | dict[str, Any]) -> str:
    return state if isinstance(state, str) else json.dumps(state, ensure_ascii=False)


def _message(response: httpx.Response) -> str:
    """What the provider says is wrong: `error.message`, `detail`, or the text itself."""
    try:
        body = response.json()
    except ValueError:
        return response.text
    if not isinstance(body, dict):
        return response.text
    error = body.get("error")
    found = error.get("message") if isinstance(error, dict) else error or body.get("detail")
    return found if isinstance(found, str) else json.dumps(found or body)


def _seconds(retry_after: str | None) -> float | None:
    """The wait of a `Retry-After` header in seconds; the header's date form is not used."""
    try:
        seconds = float(retry_after or "")
    except ValueError:
        return None
    return seconds if math.isfinite(seconds) and seconds >= 0 else None
