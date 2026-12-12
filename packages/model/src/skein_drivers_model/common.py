"""What the providers share: the settings, the log record and the metrics of a call, and the
checks of a structured answer. It imports no provider SDK."""

from __future__ import annotations

import json
import time
from typing import Any

from skein import Settings, setting
from skein.sdk.driver import DriverError

from skein_drivers_model import errors
from skein_drivers_model.contract import Completion, Model
from skein_drivers_model.media import Image, ImageLimits, load_images
from skein_drivers_model.schema import check_schema, require_object, validate
from skein_drivers_model.speech import Speech, Transcript


class BaseConfig(Settings):
    """The settings of every provider (docs/model.md · Settings)."""

    api_key: str = setting(secret=True, doc="The API key of the provider.")
    model: str = setting(doc="The model name. There is no default: say which one a run uses.")
    max_tokens: int = setting(1024, doc="Tokens an answer may have, when the call gives 0.")
    temperature: float | None = setting(
        None, doc="Sampling temperature, when the call gives none. None sends nothing."
    )
    timeout_s: float = setting(60.0, doc="Seconds before a request gives up.")
    log_prompts: bool = setting(False, doc="Log prompt and answer text at debug level.")


class ProviderModel(Model):
    """The part of a provider implementation that does not depend on the provider."""

    provider = ""
    config: Any  # the provider's `Config`; the core sets it before a capability runs

    # ---- checks before the request ----------------------------------------------------

    def _check_schema(self, schema: dict[str, Any]) -> None:
        try:
            check_schema(schema)
            require_object(schema)
        except ValueError as error:
            raise DriverError(f"{self.provider}: {error}", retryable=False) from None

    def _secrets(self) -> list[str]:
        return [self.config.api_key]

    def _require(self, feature: str, what: str) -> None:
        """Fail before any request when the provider does not offer `feature`."""
        if feature not in self.features:
            raise DriverError(f"{self.provider} does not take {what}", retryable=False)

    def _images(self, paths: list[str] | None, limits: ImageLimits) -> list[Image]:
        """The checked images of a call (docs/model.md · Images); none without paths."""
        if paths:
            self._require("images", "images")
        return load_images(paths, limits, self.provider)

    # ---- the answer --------------------------------------------------------------------

    def _structured_answer(
        self, text: str, schema: dict[str, Any], model: str, stop_reason: str
    ) -> Any:
        """The parsed value of a structured answer, checked against the schema."""
        if stop_reason == "length":
            raise errors.truncated(self.provider, model)
        try:
            value = json.loads(text)
        except json.JSONDecodeError as error:
            raise errors.unusable(
                self.provider, model, f"the answer is not JSON ({error.msg})"
            ) from None
        problems = validate(value, schema)
        if problems:
            raise errors.unusable(
                self.provider, model, "the answer does not fit the schema: " + "; ".join(problems)
            )
        return value

    # ---- log and metrics ---------------------------------------------------------------

    def _record(
        self,
        capability: str,
        started: float,
        completion: Completion,
        prompt: str,
        system: str,
        images: int = 0,
    ) -> None:
        if self.log is not None:
            fields: dict[str, Any] = {
                "provider": self.provider,
                "model": completion.model,
                "capability": capability,
                "input_tokens": completion.input_tokens,
                "output_tokens": completion.output_tokens,
                "duration_ms": round((time.monotonic() - started) * 1000),
                "stop_reason": completion.stop_reason,
            }
            if images:
                fields["images"] = images
            self.log.info("model call", **fields)
            if self.config.log_prompts:
                self.log.debug(
                    "model text",
                    provider=self.provider,
                    capability=capability,
                    prompt=prompt,
                    system=system,
                    text=completion.text,
                )
        if self.metrics is not None:
            self.metrics.add("model_calls", 1)
            self.metrics.add("model_input_tokens", completion.input_tokens)
            self.metrics.add("model_output_tokens", completion.output_tokens)


class SpeechConfig(Settings):
    """The settings of every speech provider (docs/speech.md · Settings)."""

    api_key: str = setting(secret=True, doc="The API key of the provider.")
    model: str = setting(doc="The transcription model.")
    timeout_s: float = setting(300.0, doc="Seconds before a request gives up.")


class ProviderSpeech(Speech):
    """The part of a speech implementation that does not depend on the provider."""

    provider = ""
    config: Any  # the provider's `Config`; the core sets it before a capability runs

    def _require(self, feature: str, what: str) -> None:
        """Fail before any request when the provider does not offer `feature`."""
        if feature not in self.features:
            raise DriverError(f"{self.provider} does not take {what}", retryable=False)

    def _secrets(self) -> list[str]:
        return [self.config.api_key]

    def _record(self, started: float, transcript: Transcript, size: int) -> None:
        if self.log is not None:
            self.log.info(
                "speech call",
                provider=self.provider,
                model=transcript.model,
                capability="transcribe",
                bytes=size,
                duration_s=transcript.duration_s,
                duration_ms=round((time.monotonic() - started) * 1000),
            )
        if self.metrics is not None:
            self.metrics.add("speech_calls", 1)
            self.metrics.add("speech_audio_seconds", transcript.duration_s)
