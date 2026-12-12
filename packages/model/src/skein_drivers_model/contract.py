"""The contract: what the `model` driver can do. No I/O, no provider SDK."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, ClassVar

from skein import Driver, capability


@dataclass(frozen=True)
class ToolCall:
    """A call of one of the tools offered to `complete`."""

    name: str
    arguments: dict[str, Any]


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


@dataclass(frozen=True)
class Embeddings:
    """The vectors of `embed`, one per text, in order."""

    vectors: list[list[float]]
    model: str
    input_tokens: int


class Model(Driver):
    """Ask a chat model."""

    # The optional features this contract knows (docs/model.md · Features). A fake has them
    # all; each implementation lists the ones its provider offers.
    features: ClassVar[frozenset[str]] = frozenset(
        {"structured", "images", "temperature", "tools", "embeddings"}
    )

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

    @capability(idempotent=True)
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
