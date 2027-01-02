"""The contract: what the `agent` driver can do. No I/O, no provider SDK."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import Any

from skein import Driver, capability
from skein.sdk.driver import DriverError

STATUSES = ("running", "waiting", "done", "failed", "stopped")
ENDED = frozenset({"done", "failed", "stopped"})
KEY_LENGTH = 200
# The parameters of `start` that not every provider has, each a feature of its own.
OPTIONAL = ("form", "tools", "ceiling", "place")


@dataclass(frozen=True)
class AgentRun:
    """A run that was started, or the one that this key has started before."""

    id: str
    provider: str


@dataclass(frozen=True)
class AgentFailure:
    """Why a run has failed."""

    reason: str  # a short word, such as `timeout` or `form_not_met`
    message: str


@dataclass(frozen=True)
class AgentQuestion:
    """What a run waits for."""

    id: str
    text: str
    link: str | None = None  # the page where a person answers it


@dataclass(frozen=True)
class AgentRead:
    """What the agent has read."""

    level: str | None = None  # the lowest level of trust among it, in the provider's words
    places: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class AgentState:
    """How a run stands."""

    status: str  # one of `STATUSES`
    # With a form, once the status is `done`: `form`, or `cannot` if the agent had no result.
    outcome: str | None = None
    # The text of the agent; with the outcome `form` the checked value, and with the outcome
    # `cannot` `{"reason": ..., "missing": [...]}`.
    result: Any = None
    cost: float | None = None
    unit: str | None = None  # of the cost, such as `credits`
    read: AgentRead = AgentRead()
    failure: AgentFailure | None = None
    question: AgentQuestion | None = None

    @property
    def ended(self) -> bool:
        """Whether nothing more happens in this run."""
        return self.status in ENDED


class Agent(Driver):
    """Hand a piece of work to an agent, and come back for the result."""

    features = frozenset({*OPTIONAL, "answer", "wake"})

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        if capability == "start":
            self._check_start(params)
            return
        _text("id", params["id"])
        if capability == "answer":
            self._need("answer")
            _text("text", params["text"])

    def _check_start(self, params: dict[str, Any]) -> None:
        for name in OPTIONAL:
            if params[name] is not None:
                self._need(name)
        _text("task", params["task"])
        _text("key", params["key"])
        if len(params["key"]) > KEY_LENGTH:
            raise refuse(f"key has {len(params['key'])} characters, and {KEY_LENGTH} are allowed")
        if params["profile"] is not None:
            _text("profile", params["profile"])
        form = params["form"]
        if form is not None and not (isinstance(form, Mapping) and form.get("type") == "object"):
            raise refuse('form is a JSON schema of the type "object"')
        if params["tools"] is not None:
            _names("tools", params["tools"])
        ceiling = params["ceiling"]
        if ceiling is not None and (
            isinstance(ceiling, bool) or not isinstance(ceiling, int | float) or not ceiling > 0
        ):
            raise refuse(f"ceiling is a number above 0, not {ceiling!r}")
        place = params["place"]
        if place is None:
            return
        if not isinstance(place, Mapping) or not place or place.keys() - {"read", "write"}:
            raise refuse("place has the lists read and write, or one of them")
        for name, places in place.items():
            _names(f"place.{name}", places)

    def _need(self, feature: str) -> None:
        if feature not in self.features:
            raise refuse(f"{type(self).__name__} has no {feature}")

    @capability(idempotent=True)
    def start(
        self,
        task: str,
        key: str,
        *,
        form: dict[str, Any] | None = None,
        tools: list[str] | None = None,
        profile: str | None = None,
        ceiling: float | None = None,
        place: dict[str, list[str]] | None = None,
    ) -> AgentRun:
        """Start a run and come back at once. The same key gives the run that is there.
        `form`: the JSON schema of the result. `tools`: what the agent may use. `profile`: a
        name that the provider knows. `ceiling`: the most the run may cost, in the provider's
        unit. `place`: what it may read and write, `{"read": [...], "write": [...]}`."""
        raise NotImplementedError

    @capability(read_only=True)
    def state(self, id: str) -> AgentState:
        """How the run stands now. It waits for nothing."""
        raise NotImplementedError

    @capability()
    def answer(self, id: str, text: str) -> None:
        """Answer the open question of a run that waits."""
        raise NotImplementedError

    @capability(idempotent=True)
    def stop(self, id: str) -> None:
        """End the run. A run that has ended stays as it is."""
        raise NotImplementedError


def refuse(message: str) -> DriverError:
    return DriverError(message, kind="invalid_request")


def _text(name: str, value: Any) -> None:
    if not isinstance(value, str) or not value.strip():
        raise refuse(f"{name} is a text that is not empty")


def _names(name: str, value: Any) -> None:
    if (
        isinstance(value, str)
        or not isinstance(value, Sequence)
        or not all(isinstance(one, str) and one for one in value)
    ):
        raise refuse(f"{name} is a list of names")
