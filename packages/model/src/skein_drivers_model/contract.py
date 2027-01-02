"""The contract: what the `model` driver can do. No I/O, no provider SDK."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any, ClassVar

from skein import Driver, capability
from skein.sdk.driver import DriverError

from skein_drivers_model.schema import check_schema, require_object

_NAME = re.compile(r"[A-Za-z0-9_-]{1,64}")


@dataclass(frozen=True)
class ToolCall:
    """A call of one of the tools offered to `complete`."""

    name: str
    arguments: dict[str, Any]


@dataclass(frozen=True)
class Left:
    """What is left of the ceiling that a gateway holds a run to."""

    credits: int | None  # in the gateway's own unit
    calls: int | None


@dataclass(frozen=True)
class Completion:
    """One answer of a model."""

    text: str  # the answer as text; for `structured`, the JSON text
    data: Any  # `structured`: the parsed, checked value; `complete`: None
    model: str  # the model that answered, as the provider reports it
    input_tokens: int
    output_tokens: int
    stop_reason: str  # "stop", "length", or the provider's own value
    calls: list[ToolCall] = field(default_factory=list)  # the tools the model called
    left: Left | None = None  # None unless a gateway says it


@dataclass(frozen=True)
class Embeddings:
    """The vectors of `embed`, one per text, in order."""

    vectors: list[list[float]]
    model: str
    input_tokens: int
    left: Left | None = None


class Model(Driver):
    """Ask a chat model."""

    # The optional features this contract knows (docs/model.md · Features). A fake has them
    # all; each implementation lists the ones its provider offers.
    features: ClassVar[frozenset[str]] = frozenset(
        {"structured", "images", "temperature", "tools", "embeddings"}
    )

    # The most texts of one `embed` call; 0: this contract knows no limit, a provider may.
    max_texts: ClassVar[int] = 0

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        """The checks that do not need the provider: the core runs them before every call, of
        a provider and of a fake (docs/model.md · Checks before a call)."""
        if capability == "structured":
            _check_object_schema(params.get("schema"))
            _check_name(params.get("name", "result"), "the name")
        elif capability == "complete":
            _check_history(params.get("history"))
            _check_tools(params.get("tools"))
        elif capability == "embed":
            _check_texts(params.get("texts"), self.max_texts)

    @capability(idempotent=True)
    def complete(
        self,
        prompt: str,
        system: str = "",
        history: list[dict[str, str]] | None = None,
        max_tokens: int = 0,
        temperature: float | None = None,
        images: list[str] | None = None,
        tools: list[dict[str, Any]] | None = None,
    ) -> Completion:
        """Answer a prompt in text. `images`: paths of image files that go with the prompt.
        `tools`: functions the model may call, `{name, description, parameters}`; the calls it
        chose are in `calls`."""
        raise NotImplementedError

    @capability(idempotent=True, answer_schema="schema")
    def structured(
        self,
        prompt: str,
        schema: dict[str, Any],
        system: str = "",
        name: str = "result",
        max_tokens: int = 0,
        images: list[str] | None = None,
    ) -> Completion:
        """Answer a prompt with JSON that matches a schema. `images`: paths of image files."""
        raise NotImplementedError

    @capability(idempotent=True)
    def embed(self, texts: list[str]) -> Embeddings:
        """One vector per text, in order. Only some providers offer it (feature `embeddings`)."""
        raise NotImplementedError


def _bad(message: str) -> DriverError:
    return DriverError(message, kind="invalid_request")


def _check_object_schema(schema: Any, of: str = "") -> None:
    try:
        check_schema(schema)
        require_object(schema)
    except ValueError as error:
        raise _bad(f"{of}{error}") from None


def _check_name(name: Any, what: str) -> None:
    if not isinstance(name, str) or not _NAME.fullmatch(name):
        raise _bad(f"{what} {name!r} must be 1 to 64 letters, digits, - or _")


def _check_history(history: Any) -> None:
    for turn in history or []:
        if (
            not isinstance(turn, dict)
            or turn.get("role") not in ("user", "assistant")
            or not isinstance(turn.get("content"), str)
        ):
            raise _bad("history takes turns {role: user | assistant, content: text}")


def _check_tools(tools: Any) -> None:
    names: set[str] = set()
    for tool in tools or []:
        if not isinstance(tool, dict) or not isinstance(tool.get("name"), str):
            raise _bad("a tool is {name, description, parameters}")
        name = tool["name"]
        _check_name(name, "the tool name")
        if name in names:
            raise _bad(f"the tool name {name!r} is given twice")
        names.add(name)
        if not isinstance(tool.get("parameters"), dict):
            raise _bad(f"the tool {name!r} has no parameters schema")
        _check_object_schema(tool["parameters"], f"the tool {name!r}: ")


def _check_texts(texts: Any, limit: int) -> None:
    if isinstance(texts, str):
        raise _bad("embed takes a list of texts, not one text")
    if not texts:
        raise _bad("embed needs at least one text")
    if limit and len(texts) > limit:
        raise _bad(f"{len(texts)} texts; at most {limit} per call")
    for number, text in enumerate(texts, 1):
        if not isinstance(text, str) or not text:
            raise _bad(f"text {number} is empty")
