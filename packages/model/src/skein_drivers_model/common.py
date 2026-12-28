"""What the providers share: the settings, the log record and the usage of a call, the settings
a model refuses, and the checks of a structured answer. It imports no provider SDK."""

from __future__ import annotations

import json
import os
import threading
import time
from collections.abc import Callable, Collection, Mapping
from pathlib import Path
from typing import Any, ClassVar

from skein import Settings, setting
from skein.sdk.driver import DriverError

from skein_drivers_model import errors
from skein_drivers_model.contract import Completion, Embeddings, Model, ToolCall
from skein_drivers_model.media import Image, ImageLimits, load_images
from skein_drivers_model.schema import validate
from skein_drivers_model.speech import Speech, Spoken, Transcript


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
    on_unsupported: str = setting(
        "drop", doc="drop: leave out an optional setting the model refuses. fail: raise its error."
    )
    extra_params: dict[str, Any] = setting(
        {}, doc="Sent as given in the body of each question, after everything else."
    )

    def __post_init__(self) -> None:
        if self.on_unsupported not in ("drop", "fail"):
            raise ValueError(f"on_unsupported is {self.on_unsupported!r}; use drop or fail")


class ProviderModel(Model):
    """The part of a provider implementation that does not depend on the provider."""

    provider = ""
    # The settings that are sent only when set and that a model may refuse.
    OPTIONAL: ClassVar[tuple[str, ...]] = ()
    config: Any  # the provider's `Config`; the core sets it before a capability runs

    # ---- checks before the request ----------------------------------------------------

    def _excerpt(self, text: str) -> str:
        """The text of a provider for an error: one short line without a secret."""
        key = self.config.api_key
        if key and key != key.strip():  # an HTTP library sends and quotes it without the blanks
            self.secret(key.strip())
        return self.excerpt(text)

    def _require(self, feature: str, what: str, verb: str = "take") -> None:
        """Fail before any request when the provider does not offer `feature`."""
        if feature not in self.features:
            raise DriverError(f"{self.provider} does not {verb} {what}", kind="invalid_request")

    def embed(self, texts: list[str]) -> Embeddings:
        """For a provider without embeddings: fail before any request."""
        self._require("embeddings", "embeddings", "offer")
        raise NotImplementedError  # a provider with the feature overrides `embed`

    def _images(self, paths: list[str] | None, limits: ImageLimits) -> list[Image]:
        """The checked images of a call (docs/model.md · Images); none without paths."""
        if paths:
            self._require("images", "images")
        return load_images(paths, limits, self.provider)

    def _tools(self, tools: list[dict[str, Any]] | None) -> list[dict[str, Any]]:
        """The tools of a call as {name, description, parameters}; none without tools. The
        contract's `precheck` has checked them."""
        if not tools:
            return []
        self._require("tools", "tools")
        return [
            {
                "name": tool["name"],
                "description": str(tool.get("description", "")),
                "parameters": tool["parameters"],
            }
            for tool in tools
        ]

    def _tool_calls(
        self, raw: list[tuple[str, Any]], tools: list[dict[str, Any]], model: str, stop: str = ""
    ) -> list[ToolCall]:
        """The calls of an answer, each checked against its tool: (name, arguments as JSON text
        or as an object). A call that cannot be used is `kind="unavailable"`."""
        if raw and stop == "length":  # the arguments are cut, whatever they look like
            raise errors.truncated(self.provider, model)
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

    # ---- settings a model refuses (docs/model.md · Settings a model refuses) ---------------

    def _with_optional(
        self, wanted: Mapping[str, Any], request: Callable[[dict[str, Any]], Any]
    ) -> Any:
        """The answer to `request`, which gets the optional settings to send. One that the
        model refuses is left out. Once a request without it succeeds, it is left out in every
        later call of the run too."""
        model = self.config.model
        dropped = self._refused(model)
        sent = {name: value for name, value in wanted.items() if name not in dropped}
        self.usage(dropped=[name for name in wanted if name in dropped])
        refused: list[str] = []
        while True:
            try:
                answer = request(sent)
            except DriverError as error:
                named = [name for name in sent if errors.names(error, name)]
                if not named or self.config.on_unsupported == "fail":
                    raise
                del sent[named[0]]
                refused.append(named[0])
            else:
                for name in refused:
                    self._refuse(model, name)
                return answer

    def _refused(self, model: str) -> list[str]:
        """The store of the run has them: a driver object lives for one job only."""
        found = self.store.get(self._refused_key(model)) if self.store is not None else None
        return list(found or [])

    def _refuse(self, model: str, name: str) -> None:
        self.usage(dropped=[name])
        if self.store is not None:
            self.store.put(self._refused_key(model), [*self._refused(model), name])
        if self.log is not None:
            self.log.warning(
                "the model does not take a setting; it is left out",
                provider=self.provider,
                model=model,
                setting=name,
            )

    def _refused_key(self, model: str) -> str:
        return f"$unsupported:{self.provider}:{model}"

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

    # ---- the log -----------------------------------------------------------------------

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
                "model": errors.one_line(completion.model),
                "capability": capability,
                "input_tokens": completion.input_tokens,
                "output_tokens": completion.output_tokens,
                "duration_ms": round((time.monotonic() - started) * 1000),
                "stop_reason": errors.one_line(completion.stop_reason),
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
            raise DriverError(f"{self.provider} does not take {what}", kind="invalid_request")

    def _excerpt(self, text: str) -> str:
        """The text of a provider for an error: one short line without a secret."""
        key = self.config.api_key
        if key and key != key.strip():  # an HTTP library sends and quotes it without the blanks
            self.secret(key.strip())
        return self.excerpt(text)

    def _record(self, started: float, transcript: Transcript, size: int) -> None:
        if self.log is not None:
            self.log.info(
                "speech call",
                provider=self.provider,
                model=errors.one_line(transcript.model),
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
        return DriverError(f"{self.provider}: {message}", kind="invalid_request")

    def _write(self, target: str, data: bytes) -> None:
        """Write `target` by atomic replacement: a failed write leaves the old file."""
        path = Path(target)
        temporary = path.with_name(f".{path.name}.{os.getpid()}.{threading.get_ident()}.part")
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
                model=errors.one_line(spoken.model),
                capability="speak",
                characters=characters,
                bytes=spoken.bytes,
                duration_ms=round((time.monotonic() - started) * 1000),
            )
        if self.metrics is not None:
            self.metrics.add("speech_calls", 1)
            self.metrics.add("speech_characters", characters)
