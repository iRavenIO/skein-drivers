"""What the providers share: the settings, the log record and the metrics of a call, and the
checks of a structured answer. It imports no provider SDK."""

from __future__ import annotations

import json
import os
import re
import time
from collections.abc import Collection
from pathlib import Path
from typing import Any

from skein import Settings, setting
from skein.sdk.driver import DriverError

from skein_drivers_model import errors
from skein_drivers_model.contract import Completion, Embeddings, Model, ToolCall
from skein_drivers_model.media import Image, ImageLimits, load_images
from skein_drivers_model.schema import check_schema, require_object, validate
from skein_drivers_model.speech import Speech, Spoken, Transcript

_TOOL_NAME = re.compile(r"[A-Za-z0-9_-]{1,64}")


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

    def _require(self, feature: str, what: str, verb: str = "take") -> None:
        """Fail before any request when the provider does not offer `feature`."""
        if feature not in self.features:
            raise DriverError(f"{self.provider} does not {verb} {what}", retryable=False)

    def embed(self, texts: list[str]) -> Embeddings:
        """For a provider without embeddings: fail before any request."""
        self._require("embeddings", "embeddings", "offer")
        raise NotImplementedError  # a provider with the feature overrides `embed`

    def _check_texts(self, texts: list[str], limit: int) -> None:
        """The texts of `embed`: at least one, at most `limit`, none empty."""
        if not texts:
            raise DriverError(f"{self.provider}: embed needs at least one text", retryable=False)
        if len(texts) > limit:
            raise DriverError(
                f"{self.provider}: {len(texts)} texts; at most {limit} per call", retryable=False
            )
        for number, text in enumerate(texts, 1):
            if not isinstance(text, str) or not text:
                raise DriverError(f"{self.provider}: text {number} is empty", retryable=False)

    def _images(self, paths: list[str] | None, limits: ImageLimits) -> list[Image]:
        """The checked images of a call (docs/model.md · Images); none without paths."""
        if paths:
            self._require("images", "images")
        return load_images(paths, limits, self.provider)

    def _tools(self, tools: list[dict[str, Any]] | None) -> list[dict[str, Any]]:
        """The checked tools of a call (docs/model.md · Tools); none without tools."""
        if not tools:
            return []
        self._require("tools", "tools")
        names: set[str] = set()
        checked: list[dict[str, Any]] = []
        for tool in tools:
            if not isinstance(tool, dict) or not isinstance(tool.get("name"), str):
                raise self._bad_tool("a tool is {name, description, parameters}")
            name = tool["name"]
            if not _TOOL_NAME.fullmatch(name):
                raise self._bad_tool(
                    f"the tool name {name!r} must be 1 to 64 letters, digits, - or _"
                )
            if name in names:
                raise self._bad_tool(f"the tool name {name!r} is given twice")
            names.add(name)
            parameters = tool.get("parameters")
            if not isinstance(parameters, dict):
                raise self._bad_tool(f"the tool {name!r} has no parameters schema")
            try:
                check_schema(parameters)
                require_object(parameters)
            except ValueError as error:
                raise self._bad_tool(f"the tool {name!r}: {error}") from None
            checked.append(
                {
                    "name": name,
                    "description": str(tool.get("description", "")),
                    "parameters": parameters,
                }
            )
        return checked

    def _bad_tool(self, message: str) -> DriverError:
        return DriverError(f"{self.provider}: {message}", retryable=False)

    def _tool_calls(
        self, raw: list[tuple[str, Any]], tools: list[dict[str, Any]], model: str
    ) -> list[ToolCall]:
        """The calls of an answer, each checked against its tool: (name, arguments as JSON text
        or as an object). A call that cannot be used is `retryable=True`."""
        offered = {tool["name"]: tool["parameters"] for tool in tools}
        calls: list[ToolCall] = []
        for name, arguments in raw:
            if name not in offered:
                raise errors.unusable(self.provider, model, f"a tool that was not offered: {name}")
            if isinstance(arguments, str):
                try:
                    arguments = json.loads(arguments or "{}")
                except json.JSONDecodeError as error:
                    raise errors.unusable(
                        self.provider, model, f"the arguments of {name} are not JSON ({error.msg})"
                    ) from None
            problems = validate(arguments, offered[name])
            if problems:
                raise errors.unusable(
                    self.provider,
                    model,
                    f"the arguments of {name} do not fit: " + "; ".join(problems),
                )
            calls.append(ToolCall(name, arguments))
        return calls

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

    # ---- text to speech (docs/speech.md · Text to speech) -------------------------------

    def _speak_checks(
        self,
        text: str,
        target: str,
        voice: str,
        format: str,
        limit: int,
        formats: Collection[str],
        voices: Collection[str] = (),
    ) -> tuple[str, str]:
        """The model and the voice of a `speak` call, after every check before a request."""
        model = str(getattr(self.config, "speak_model", "") or "")
        if not model:
            raise self._bad("set speak_model in the binding's settings to speak")
        chosen = voice or str(getattr(self.config, "voice", "") or "")
        if not chosen:
            raise self._bad("speak needs a voice: give one, or set voice in the settings")
        if voices and chosen not in voices:
            raise self._bad(
                f"the voice {chosen}: {self.provider} takes {', '.join(sorted(voices))}"
            )
        if format not in formats:
            raise self._bad(
                f"the format {format}: {self.provider} takes {', '.join(sorted(formats))}"
            )
        if not text:
            raise self._bad("speak was given no text")
        if len(text) > limit:
            raise self._bad(
                f"the text is {len(text)} characters; {self.provider} takes at most {limit}"
            )
        if not Path(target).parent.is_dir():
            raise self._bad(f"the folder of {target} does not exist")
        return model, chosen

    def _bad(self, message: str) -> DriverError:
        return DriverError(f"{self.provider}: {message}", retryable=False)

    def _write(self, target: str, data: bytes) -> None:
        """Write `target` by atomic replacement: a failed write leaves the old file."""
        path = Path(target)
        temporary = path.with_name(f".{path.name}.{os.getpid()}.part")
        try:
            temporary.write_bytes(data)
            os.replace(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)

    def _record_speak(self, started: float, spoken: Spoken, characters: int) -> None:
        if self.log is not None:
            self.log.info(
                "speech call",
                provider=self.provider,
                model=spoken.model,
                capability="speak",
                characters=characters,
                bytes=spoken.bytes,
                duration_ms=round((time.monotonic() - started) * 1000),
            )
        if self.metrics is not None:
            self.metrics.add("speech_calls", 1)
            self.metrics.add("speech_characters", characters)
