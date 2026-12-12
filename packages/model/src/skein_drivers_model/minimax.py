"""MiniMax: `MiniMaxModel` on MiniMax's OpenAI-compatible Chat Completions endpoint
(docs/model.md · Settings · MiniMax).

MiniMax has no Python SDK of its own; its docs call this endpoint with the OpenAI SDK, so this
module uses it. Install it with `skein-drivers-model[minimax]`."""

from __future__ import annotations

from typing import Any, ClassVar

import openai
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_model import errors
from skein_drivers_model.common import BaseConfig
from skein_drivers_model.media import MINIMAX_IMAGES, ImageLimits
from skein_drivers_model.openai import ChatCompletionsModel

# `base_resp.status_code` values a later try can fix: unknown, timeout, rate limit, internal.
RETRYABLE_CODES = frozenset({1000, 1001, 1002, 1013})


class MiniMaxModel(ChatCompletionsModel):
    """MiniMax's chat models (MiniMax-M4 and others) through its OpenAI-compatible endpoint."""

    provider = "minimax"
    features: ClassVar[frozenset[str]] = frozenset({"images"})
    image_limits: ClassVar[ImageLimits] = MINIMAX_IMAGES

    class Config(BaseConfig):
        base_url: str = setting("https://api.minimax.io/v1", doc="MiniMax's API endpoint.")
        max_tokens: int = setting(
            32768,
            doc="Tokens an answer may have, thinking included, when the call gives 0.",
        )
        reasoning_effort: str = setting(
            "",
            doc="low, medium, high, xhigh or max. Empty sends nothing: the provider's default.",
        )
        timeout_s: float = setting(120.0, doc="Seconds before a request gives up.")

    config: Config  # the core sets it before a capability runs

    def _client(self) -> Any:
        """The OpenAI SDK pointed at MiniMax. Its own retries are off: Skein's policy decides."""
        config = self.config
        return openai.OpenAI(
            api_key=config.api_key,
            base_url=config.base_url,
            timeout=config.timeout_s,
            max_retries=0,
        )

    def _limit_key(self) -> str:
        return "max_completion_tokens"  # `max_tokens` is deprecated at MiniMax

    def _extend(self, arguments: dict[str, Any]) -> None:
        body: dict[str, Any] = {"reasoning_split": True}  # thinking apart from `content`
        if self.config.reasoning_effort:
            arguments["reasoning_effort"] = self.config.reasoning_effort
        arguments["extra_body"] = body

    def _check(self, response: Any, model: str) -> None:
        """A `base_resp` error or blocked content, although the status is 200."""
        base = _field(response, "base_resp") or {}
        code = int(_field(base, "status_code") or 0)
        if code:
            message = errors.clean(str(_field(base, "status_msg") or ""), self._secrets())
            raise DriverError(
                f"minimax {self.config.model}: status {code}: {message}",
                retryable=code in RETRYABLE_CODES,
            )
        for side in ("input", "output"):
            if _field(response, f"{side}_sensitive"):
                kind = _field(response, f"{side}_sensitive_type")
                raise errors.refused(
                    self.provider,
                    model,
                    f"the {side} was blocked (sensitive type {kind})"
                    if side == "input"
                    else f"the answer was blocked (sensitive type {kind})",
                )


def _field(value: Any, name: str) -> Any:
    """A field of an SDK object or of a mapping; extra fields of the SDK's objects included."""
    if isinstance(value, dict):
        return value.get(name)
    found = getattr(value, name, None)
    if found is None:
        extra = getattr(value, "model_extra", None) or {}
        found = extra.get(name)
    return found
