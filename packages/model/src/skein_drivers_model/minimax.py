"""MiniMax: `MiniMaxModel` on MiniMax's OpenAI-compatible Chat Completions endpoint
(docs/model.md · Settings · MiniMax), and `MiniMaxSpeech` on its speech-to-text API
(docs/speech.md · Settings · MiniMax).

MiniMax has no Python SDK of its own. Its docs call the chat endpoint with the OpenAI SDK, so
`MiniMaxModel` uses it; speech is plain HTTPS with `httpx2`, the HTTP package the OpenAI SDK
already installs. Install both with `skein-drivers-model[minimax]`."""

from __future__ import annotations

import time
from typing import Any, ClassVar

import httpx2
import openai
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_model import errors, logs
from skein_drivers_model.common import BaseConfig, ProviderSpeech, SpeechConfig
from skein_drivers_model.media import MINIMAX_AUDIO, MINIMAX_IMAGES, ImageLimits, load_audio
from skein_drivers_model.openai import ChatCompletionsModel
from skein_drivers_model.schema import sendable
from skein_drivers_model.speech import Segment, Spoken, Transcript

# The kinds of the `base_resp.status_code` values (docs/providers.md · MiniMax); every other
# code is `invalid_request`.
_KINDS = {
    1000: "unavailable",  # unknown error
    1001: "timeout",
    1002: "rate_limit",
    1004: "auth",
    1013: "unavailable",  # internal error
}
# No money or credit left (docs/model.md · Errors).
_NO_MONEY = frozenset({1008, 2053, 2067})
# Text to speech (docs/providers.md · MiniMax · Text to speech): "less than 10,000 characters"
MAX_SPEAK_CHARACTERS = 9_999
SPEAK_FORMATS = frozenset({"mp3", "pcm", "flac", "wav", "pcmu_raw", "pcmu_wav", "opus"})


class MiniMaxModel(ChatCompletionsModel):
    """MiniMax's chat models (MiniMax-M4 and others) through its OpenAI-compatible endpoint."""

    provider = "minimax"
    features: ClassVar[frozenset[str]] = frozenset({"structured", "images", "tools"})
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
        """The OpenAI SDK pointed at MiniMax. Its own retries are off: the core repeats
        a call (core docs/08 · Retries of a call)."""
        config = self.config
        return openai.OpenAI(
            api_key=config.api_key,
            base_url=config.base_url,
            timeout=config.timeout_s,
            max_retries=0,
        )

    def _extend(self, arguments: dict[str, Any]) -> None:
        body: dict[str, Any] = {"reasoning_split": True}  # thinking apart from `content`
        if self.config.reasoning_effort:
            arguments["reasoning_effort"] = self.config.reasoning_effort
        arguments["extra_body"] = body

    def _ask_for_answer(self, arguments: dict[str, Any], name: str, schema: dict[str, Any]) -> None:
        """MiniMax has no `response_format` and no forced tool choice: offer one function named
        `name` and tell the model to answer by calling it."""
        arguments["tools"] = [
            {
                "type": "function",
                "function": {
                    "name": name,
                    "description": "Give the answer.",
                    "parameters": sendable(schema),
                },
            }
        ]
        rule = f"Answer only by calling the function {name}."
        messages = arguments["messages"]
        if messages and messages[0]["role"] == "system":
            messages[0] = {"role": "system", "content": f"{messages[0]['content']}\n\n{rule}"}
        else:
            messages.insert(0, {"role": "system", "content": rule})

    def _answer_text(self, message: Any, name: str) -> str | None:
        return self._called(message, name)

    def _check(self, response: Any, model: str) -> None:
        """A `base_resp` error or blocked content, although the status is 200."""
        base = errors.field(response, "base_resp") or {}
        code = int(errors.field(base, "status_code") or 0)
        if code:
            message = errors.clean(str(errors.field(base, "status_msg") or ""), self._secrets())
            raise _base_error(self.config.model, code, message)
        for side in ("input", "output"):
            if errors.field(response, f"{side}_sensitive"):
                kind = errors.field(response, f"{side}_sensitive_type")
                raise errors.refused(
                    self.provider,
                    model,
                    f"the {side} was blocked (sensitive type {kind})"
                    if side == "input"
                    else f"the answer was blocked (sensitive type {kind})",
                )


class MiniMaxSpeech(ProviderSpeech):
    """Speech to text with MiniMax's ASR (`asr-1.0`), over plain HTTPS."""

    provider = "minimax"
    features: ClassVar[frozenset[str]] = frozenset({"transcribe", "segments", "speak"})

    class Config(SpeechConfig):
        model: str = setting("asr-1.0", doc="The transcription model; asr-1.0 is the only one.")
        base_url: str = setting("https://api.minimax.io", doc="MiniMax's API endpoint.")
        speak_model: str = setting(
            "", doc="The model of speak, for example speech-2.8-hd. Empty: no speak."
        )
        voice: str = setting("", doc="The voice id of speak when the call gives none.")

    config: Config  # the core sets it before a capability runs

    def _http(self) -> httpx2.Client:
        """The HTTP client of one request."""
        return httpx2.Client(timeout=self.config.timeout_s)

    def transcribe(
        self, audio: str, language: str = "", prompt: str = "", segments: bool = False
    ) -> Transcript:
        if prompt:
            self._require("prompt", "a transcription prompt")
        file = load_audio(audio, MINIMAX_AUDIO, self.provider)
        config = self.config
        headers = {"Authorization": f"Bearer {config.api_key}"}
        if language:
            headers["language"] = language
        started = time.monotonic()
        body = self._post(
            f"{config.base_url.rstrip('/')}/v1/speech_to_text",
            headers,
            {"model": config.model, "response_format": "verbose_json" if segments else "json"},
            {"file": (file.name, file.data)},
        )
        _check_base(body, config.model, self._secrets())
        text = body.get("text") if isinstance(body, dict) else None
        if not isinstance(text, str):
            raise errors.unusable(self.provider, config.model, "the answer has no text")
        try:
            parts = tuple(
                Segment(float(part["start"]), float(part["end"]), str(part["text"]).strip())
                for part in body.get("segments") or []
            )
        except (KeyError, TypeError, ValueError):
            raise errors.unusable(
                self.provider, config.model, "the segments cannot be read"
            ) from None
        if segments and not parts and text.strip():
            raise errors.unusable(self.provider, config.model, "the answer has no segments")
        try:
            seconds = float(body.get("duration") or 0.0)
        except (TypeError, ValueError):
            raise errors.unusable(
                self.provider, config.model, "the duration cannot be read"
            ) from None
        transcript = Transcript(
            text=text,
            language=language,  # MiniMax reports no language
            duration_s=seconds,
            model=config.model,
            segments=parts,
        )
        self._record(started, transcript, len(file.data))
        return transcript

    def speak(self, text: str, target: str, voice: str = "", format: str = "mp3") -> Spoken:
        model, chosen = self._speak_checks(
            text, target, voice, format, MAX_SPEAK_CHARACTERS, SPEAK_FORMATS
        )
        config = self.config
        started = time.monotonic()
        body = self._post(
            f"{config.base_url.rstrip('/')}/v1/t2a_v2",
            {"Authorization": f"Bearer {config.api_key}"},
            json={
                "model": model,
                "text": text,
                "stream": False,
                "output_format": "hex",
                "voice_setting": {"voice_id": chosen},
                "audio_setting": {"format": format},
            },
        )
        _check_base(body, model, self._secrets())
        data = body.get("data") if isinstance(body, dict) else None
        audio = data.get("audio") if isinstance(data, dict) else None
        try:
            sound = bytes.fromhex(audio) if isinstance(audio, str) and audio else b""
        except ValueError:
            sound = b""
        if not sound:
            raise errors.unusable(self.provider, model, "the answer has no audio")
        self._write(target, sound)
        spoken = Spoken(path=target, bytes=len(sound), format=format, model=model)
        self._record_speak(started, spoken, len(text))
        return spoken

    def _post(
        self,
        url: str,
        headers: dict[str, str],
        data: dict[str, str] | None = None,
        files: dict[str, Any] | None = None,
        json: dict[str, Any] | None = None,
    ) -> Any:
        model = str(((json or {}).get("model")) or self.config.model)
        secrets = self._secrets()
        try:
            with self._http() as client, logs.quiet():
                response = client.post(url, headers=headers, data=data, files=files, json=json)
        except httpx2.InvalidURL:  # its words may quote a part of the password
            text = f"{self.provider} {model}: base_url is not an address"
            raise DriverError(text, kind="invalid_request", data={"sent": False}) from None
        except httpx2.TimeoutException:
            raise errors.timeout(self.provider, model) from None
        except httpx2.TransportError as error:
            raise errors.connection(self.provider, model, str(error), secrets) from None
        if response.status_code >= 400:
            raise errors.from_status(
                self.provider,
                model,
                response.status_code,
                _message(response),
                secrets,
                response.headers.get("retry-after"),
            )
        try:
            return response.json()
        except ValueError:
            raise errors.unusable(self.provider, model, "the answer is not JSON") from None


def _base_error(model: str, code: int, message: str) -> DriverError:
    advice = f"; {errors.PAY}" if code in _NO_MONEY else ""
    return DriverError(
        f"minimax {model}: status {code}: {message}{advice}",
        kind=_KINDS.get(code, "invalid_request"),
    )


def _message(response: httpx2.Response) -> str:
    """The message of MiniMax's error body, or the body as text."""
    try:
        body = response.json()
    except ValueError:
        return response.text
    error = body.get("error") if isinstance(body, dict) else None
    if isinstance(error, dict) and error.get("message"):
        return str(error["message"])
    return response.text


def _check_base(body: Any, model: str, secrets: list[str]) -> None:
    """A `base_resp` error in an answer whose status is 200."""
    base = body.get("base_resp") if isinstance(body, dict) else None
    code = int(base.get("status_code") or 0) if isinstance(base, dict) else 0
    if code:
        message = errors.clean(str(base.get("status_msg") or ""), secrets)  # type: ignore[union-attr]
        raise _base_error(model, code, message)
