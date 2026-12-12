"""`OpenAIModel`: the `Model` contract on OpenAI's Chat Completions API (docs/model.md).

This is the only module that imports the OpenAI SDK. Install it with
`skein-drivers-model[openai]`."""

from __future__ import annotations

import re
import time
from collections.abc import Callable
from typing import Any, ClassVar

import openai
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_model import errors
from skein_drivers_model.common import BaseConfig, ProviderModel, ProviderSpeech, SpeechConfig
from skein_drivers_model.contract import Completion, Embeddings, ToolCall
from skein_drivers_model.media import OPENAI_AUDIO, OPENAI_IMAGES, Image, ImageLimits, load_audio
from skein_drivers_model.schema import strict
from skein_drivers_model.speech import Spoken, Transcript

_NAME = re.compile(r"[A-Za-z0-9_-]{1,64}")
# Transcription models OpenAI lists as deprecated: they take `language`, not `languages`
# (docs/providers.md · OpenAI · Speech to text).
MAX_EMBED_TEXTS = 2048  # docs/providers.md · OpenAI · Embeddings
# Text to speech (docs/providers.md · OpenAI · Text to speech; the endpoint shuts down 2027-01-06)
MAX_SPEAK_CHARACTERS = 4096
SPEAK_FORMATS = frozenset({"mp3", "opus", "aac", "flac", "wav", "pcm"})
VOICES = frozenset(
    {
        "alloy",
        "ash",
        "ballad",
        "coral",
        "echo",
        "fable",
        "nova",
        "onyx",
        "sage",
        "shimmer",
        "verse",
        "marin",
        "cedar",
    }
)
SINGULAR_LANGUAGE = frozenset(
    {"whisper-1", "gpt-4o-transcribe", "gpt-4o-mini-transcribe", "gpt-4o-transcribe-diarize"}
)


def sdk_call(provider: str, model: str, secrets: list[str], call: Callable[[], Any]) -> Any:
    """Run an OpenAI SDK call; its errors become `DriverError` (docs/model.md · Errors)."""
    try:
        return call()
    except openai.APITimeoutError:
        raise errors.timeout(provider, model) from None
    except openai.APIConnectionError as error:
        raise errors.connection(provider, model, str(error), secrets) from None
    except openai.APIStatusError as error:
        raise errors.from_status(
            provider, model, error.status_code, str(error.message), secrets
        ) from None
    except openai.OpenAIError as error:
        raise DriverError(
            f"{provider} {model}: {errors.clean(str(error), secrets)}", retryable=False
        ) from None


class ChatCompletionsModel(ProviderModel):
    """The `Model` contract on the Chat Completions API: OpenAI's, and the servers that speak
    it (MiniMax). A subclass gives the provider, its features, its settings and `_client`."""

    image_limits: ClassVar[ImageLimits] = OPENAI_IMAGES

    def _client(self) -> Any:
        raise NotImplementedError

    # ---- the capabilities --------------------------------------------------------------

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
        offered = self._tools(tools)
        loaded = self._images(images, self.image_limits)
        messages = _messages(prompt, system, history, loaded)
        return self._call(
            "complete",
            prompt,
            system,
            messages,
            max_tokens,
            temperature,
            None,
            len(loaded),
            offered,
        )

    def structured(
        self,
        prompt: str,
        schema: dict[str, Any],
        system: str = "",
        name: str = "result",
        max_tokens: int = 0,
        images: list[str] | None = None,
    ) -> Completion:
        self._require("structured", "structured answers")
        self._check_schema(schema)
        if not _NAME.fullmatch(name):
            raise DriverError(
                f"{self.provider}: the name {name!r} must be 1 to 64 letters, digits, - or _",
                retryable=False,
            )
        loaded = self._images(images, self.image_limits)
        messages = _messages(prompt, system, None, loaded)
        return self._call(
            "structured", prompt, system, messages, max_tokens, None, (name, schema), len(loaded)
        )

    # ---- the request -------------------------------------------------------------------

    def _call(
        self,
        capability: str,
        prompt: str,
        system: str,
        messages: list[dict[str, Any]],
        max_tokens: int,
        temperature: float | None,
        structured: tuple[str, dict[str, Any]] | None,  # the name and the schema
        images: int = 0,
        tools: list[dict[str, Any]] | None = None,
    ) -> Completion:
        config = self.config
        arguments: dict[str, Any] = {"model": config.model, "messages": messages}
        arguments[self._limit_key()] = max_tokens or config.max_tokens
        chosen = temperature if temperature is not None else config.temperature
        if chosen is not None:
            self._require("temperature", "a temperature")
            arguments["temperature"] = chosen
        if structured is not None:
            self._ask_for_answer(arguments, *structured)
        if tools:
            arguments["tools"] = [{"type": "function", "function": tool} for tool in tools]
        self._extend(arguments)
        started = time.monotonic()
        response = self._request(arguments)
        choice = response.choices[0]
        message = choice.message
        model = str(response.model or config.model)
        self._check(response, model)
        if getattr(message, "refusal", None):
            raise errors.refused(self.provider, model, str(message.refusal), self._secrets())
        stop = self._stop(str(choice.finish_reason or "stop"))
        usage = response.usage
        data = None
        calls: list[ToolCall] = []
        if structured is None:
            text = message.content or ""
            if tools:
                raw = [
                    (call.function.name, call.function.arguments)
                    for call in getattr(message, "tool_calls", None) or []
                ]
                calls = self._tool_calls(raw, tools, model)
        else:
            found = self._answer_text(message, structured[0])
            if found is None:
                if stop == "length":
                    raise errors.truncated(self.provider, model)
                raise errors.unusable(
                    self.provider, model, f"the answer has no {structured[0]!r} tool call"
                )
            text = found
            data = self._structured_answer(text, structured[1], model, stop)
        completion = Completion(
            text=text,
            data=data,
            model=model,
            input_tokens=int(getattr(usage, "prompt_tokens", 0) or 0),
            output_tokens=int(getattr(usage, "completion_tokens", 0) or 0),
            stop_reason=stop,
            calls=calls,
        )
        self._record(capability, started, completion, prompt, system, images)
        return completion

    # ---- what a server that speaks this API may do differently --------------------------

    def _limit_key(self) -> str:
        """OpenAI's models take `max_completion_tokens`; other servers still take
        `max_tokens`."""
        return "max_tokens" if self.config.base_url else "max_completion_tokens"

    def _extend(self, arguments: dict[str, Any]) -> None:
        """Add what the provider needs beyond the Chat Completions arguments."""

    def _ask_for_answer(self, arguments: dict[str, Any], name: str, schema: dict[str, Any]) -> None:
        """Ask for a structured answer: OpenAI's strict `json_schema` response format."""
        arguments["response_format"] = {
            "type": "json_schema",
            "json_schema": {"name": name, "schema": strict(schema), "strict": True},
        }

    def _answer_text(self, message: Any, name: str) -> str | None:
        """The JSON text of a structured answer, or None when there is none."""
        return str(message.content or "")

    def _stop(self, reason: str) -> str:
        """The stop reason in the contract's words: `tool_calls` is `stop`; the others pass
        as they are."""
        return "stop" if reason == "tool_calls" else reason

    def _check(self, response: Any, model: str) -> None:
        """Raise on an answer that is an error although its status is 200."""

    def _request(self, arguments: dict[str, Any]) -> Any:
        client = self._client()
        return sdk_call(
            self.provider,
            self.config.model,
            self._secrets(),
            lambda: client.chat.completions.create(**arguments),
        )


class OpenAIModel(ChatCompletionsModel):
    """Chat models of OpenAI, or of any server that speaks its Chat Completions API."""

    provider = "openai"
    features: ClassVar[frozenset[str]] = frozenset(
        {"structured", "images", "temperature", "tools", "embeddings"}
    )

    class Config(BaseConfig):
        base_url: str = setting(
            "", doc="Another endpoint (a proxy, a compatible server). Empty: the SDK default."
        )
        organization: str = setting("", doc="The OpenAI organization. Empty: none.")
        embedding_model: str = setting(
            "", doc="The model of embed, for example text-embedding-3-small. Empty: no embed."
        )

    config: Config  # the core sets it before a capability runs

    def _client(self) -> Any:
        """The SDK client. The SDK's own retries are off: Skein's retry policy decides."""
        config = self.config
        return openai.OpenAI(
            api_key=config.api_key,
            base_url=config.base_url or None,
            organization=config.organization or None,
            timeout=config.timeout_s,
            max_retries=0,
        )

    def embed(self, texts: list[str]) -> Embeddings:
        model = self.config.embedding_model
        if not model:
            raise DriverError(
                "openai: set embedding_model in the binding's settings to embed", retryable=False
            )
        self._check_texts(texts, MAX_EMBED_TEXTS)
        started = time.monotonic()
        client = self._client()
        response = sdk_call(
            self.provider,
            model,
            self._secrets(),
            lambda: client.embeddings.create(model=model, input=list(texts)),
        )
        ordered = sorted(response.data, key=lambda item: item.index)
        tokens = int(getattr(response.usage, "prompt_tokens", 0) or 0)
        answer = Embeddings(
            vectors=[list(item.embedding) for item in ordered],
            model=str(response.model or model),
            input_tokens=tokens,
        )
        if self.log is not None:
            self.log.info(
                "model call",
                provider=self.provider,
                model=answer.model,
                capability="embed",
                texts=len(texts),
                input_tokens=tokens,
                duration_ms=round((time.monotonic() - started) * 1000),
            )
        if self.metrics is not None:
            self.metrics.add("model_calls", 1)
            self.metrics.add("model_input_tokens", tokens)
        return answer


def _messages(
    prompt: str, system: str, history: list[dict[str, str]] | None, images: list[Image]
) -> list[dict[str, Any]]:
    messages: list[dict[str, Any]] = [{"role": "system", "content": system}] if system else []
    for turn in history or []:
        if turn.get("role") not in ("user", "assistant") or not isinstance(
            turn.get("content"), str
        ):
            raise DriverError(
                "history takes turns {role: user | assistant, content: text}", retryable=False
            )
        messages.append({"role": turn["role"], "content": turn["content"]})
    messages.append({"role": "user", "content": user_turn(prompt, images)})
    return messages


def user_turn(prompt: str, images: list[Image]) -> str | list[dict[str, Any]]:
    """The new user turn of Chat Completions: the text, or the images first and then the
    text."""
    if not images:
        return prompt
    parts: list[dict[str, Any]] = [
        {"type": "image_url", "image_url": {"url": image.data_url}} for image in images
    ]
    parts.append({"type": "text", "text": prompt})
    return parts


class OpenAISpeech(ProviderSpeech):
    """Speech to text with OpenAI's transcription models (`gpt-transcribe` and others)."""

    provider = "openai"
    features: ClassVar[frozenset[str]] = frozenset({"transcribe", "prompt", "speak"})

    class Config(SpeechConfig):
        base_url: str = setting("", doc="Another endpoint. Empty: the SDK default.")
        organization: str = setting("", doc="The OpenAI organization. Empty: none.")
        speak_model: str = setting(
            "", doc="The model of speak, for example gpt-4o-mini-tts. Empty: no speak."
        )
        voice: str = setting("", doc="The voice of speak when the call gives none.")

    config: Config  # the core sets it before a capability runs

    def _client(self) -> Any:
        """The SDK client. The SDK's own retries are off: Skein's retry policy decides."""
        config = self.config
        return openai.OpenAI(
            api_key=config.api_key,
            base_url=config.base_url or None,
            organization=config.organization or None,
            timeout=config.timeout_s,
            max_retries=0,
        )

    def transcribe(self, audio: str, language: str = "", prompt: str = "") -> Transcript:
        if prompt:
            self._require("prompt", "a transcription prompt")
        file = load_audio(audio, OPENAI_AUDIO, self.provider)
        model = self.config.model
        arguments: dict[str, Any] = {
            "model": model,
            "file": (file.name, file.data),
            "response_format": "json",
        }
        if language:
            if model in SINGULAR_LANGUAGE:
                arguments["language"] = language
            else:
                arguments["languages"] = [language]
        if prompt:
            arguments["prompt"] = prompt
        started = time.monotonic()
        client = self._client()
        response = sdk_call(
            self.provider,
            model,
            self._secrets(),
            lambda: client.audio.transcriptions.create(**arguments),
        )
        found = [str(item.code) for item in (getattr(response, "languages", None) or [])]
        usage = getattr(response, "usage", None)
        seconds = (
            getattr(usage, "seconds", 0.0) if getattr(usage, "type", "") == "duration" else 0.0
        )
        transcript = Transcript(
            text=str(response.text),
            language=found[0] if found else language,
            duration_s=float(seconds or 0.0),
            model=model,
        )
        self._record(started, transcript, len(file.data))
        return transcript

    def speak(self, text: str, target: str, voice: str = "", format: str = "mp3") -> Spoken:
        model, chosen = self._speak_checks(
            text, target, voice, format, MAX_SPEAK_CHARACTERS, SPEAK_FORMATS, VOICES
        )
        started = time.monotonic()
        client = self._client()
        response = sdk_call(
            self.provider,
            model,
            self._secrets(),
            lambda: client.audio.speech.create(
                model=model, input=text, voice=chosen, response_format=format
            ),
        )
        data = bytes(response.content)
        self._write(target, data)
        spoken = Spoken(path=target, bytes=len(data), format=format, model=model)
        self._record_speak(started, spoken, len(text))
        return spoken
