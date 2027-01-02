"""`OpenAIModel`: the `Model` contract on OpenAI's Chat Completions API (docs/model.md).

This is the only module that imports the OpenAI SDK. Install it with
`skein-drivers-model[openai]`."""

from __future__ import annotations

import json
import time
from collections.abc import Callable
from dataclasses import asdict
from typing import Any, ClassVar

import openai
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_model import errors, logs
from skein_drivers_model.common import ProviderModel, ProviderSpeech, SpeechConfig
from skein_drivers_model.compatible import (
    TOKEN_LIMITS,
    CompatibleConfig,
    CompatibleModel,
    json_object,
    json_rule,
)
from skein_drivers_model.contract import Completion, Embeddings, Left, ToolCall
from skein_drivers_model.gateway import Gateway
from skein_drivers_model.media import OPENAI_AUDIO, OPENAI_IMAGES, Image, ImageLimits, load_audio
from skein_drivers_model.schema import sendable, strict
from skein_drivers_model.speech import Segment, Spoken, Transcript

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
# The models that give timed segments (docs/providers.md · Speech to text).
SEGMENT_MODELS = frozenset({"whisper-1"})
# Transcription models OpenAI lists as deprecated: they take `language`, not `languages`
# (docs/providers.md · OpenAI · Speech to text).
SINGULAR_LANGUAGE = frozenset(
    {"whisper-1", "gpt-4o-transcribe", "gpt-4o-mini-transcribe", "gpt-4o-transcribe-diarize"}
)


def sdk_call(
    provider: str,
    model: str,
    excerpt: errors.Excerpt,
    call: Callable[[], Any],
    quota_is_rate: bool = False,
    refused: Callable[[DriverError, Any], None] | None = None,
) -> Any:
    """Run an OpenAI SDK call; its errors become `DriverError` (docs/model.md · Errors).
    `refused` gets the error of a refusal and the headers of the answer."""
    try:
        with logs.quiet():
            answer = call()
        if isinstance(answer, str):
            raise errors.not_api(provider, model)
        return answer
    except json.JSONDecodeError:
        raise errors.not_api(provider, model) from None
    except openai.APITimeoutError:
        raise errors.timeout(provider, model) from None
    except openai.APIConnectionError as error:
        raise errors.connection(provider, model, str(error), excerpt) from None
    except openai.APIStatusError as error:
        refusal = errors.from_status(
            provider,
            model,
            error.status_code,
            str(error.message),
            excerpt,
            error.response.headers.get("retry-after"),
            getattr(error, "param", None),
            error.body,
            quota_is_rate,
        )
        if refused is not None:
            refused(refusal, error.response.headers)
        raise refusal from None
    except openai.OpenAIError as error:
        raise DriverError(
            f"{provider} {model}: {excerpt(str(error))}", kind="invalid_request"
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
        loaded = self._images(images, self.image_limits)
        messages = _messages(prompt, self._answer_system(system, schema), None, loaded)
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
        optional = {}
        if chosen is not None:
            self._require("temperature", "a temperature")
            optional["temperature"] = chosen
        if structured is not None:
            self._ask_for_answer(arguments, *structured)
        if tools:
            arguments["tools"] = [
                {"type": "function", "function": {**t, "parameters": sendable(t["parameters"])}}
                for t in tools
            ]
        self._extend(arguments)
        if config.extra_params:  # the SDK merges `extra_body` into the body last
            arguments["extra_body"] = {**arguments.get("extra_body", {}), **config.extra_params}
        started = time.monotonic()
        response, left = self._with_optional(
            optional, lambda sent: self._request({**arguments, **sent})
        )
        usage = response.usage
        sent_tokens = int(getattr(usage, "prompt_tokens", 0) or 0)
        received_tokens = int(getattr(usage, "completion_tokens", 0) or 0)
        self.usage(input_tokens=sent_tokens, output_tokens=received_tokens)
        model = str(response.model or config.model)
        self._check(response, model)
        errors.check_answer(self.provider, model, response, "choices", self._excerpt)
        choice = response.choices[0]
        message = choice.message
        if getattr(message, "refusal", None):
            raise errors.refused(self.provider, model, str(message.refusal), self._excerpt)
        stop = self._stop(str(choice.finish_reason or "stop"))
        answered = message.content or getattr(message, "tool_calls", None)
        if stop == "content_filter" and (structured is not None or not answered):
            raise errors.refused(
                self.provider, model, "the provider blocked the content", self._excerpt
            )
        data = None
        calls: list[ToolCall] = []
        if structured is None:
            text = message.content or ""
            if tools:
                raw = [
                    (call.function.name, call.function.arguments)
                    for call in getattr(message, "tool_calls", None) or []
                ]
                calls = self._tool_calls(raw, tools, model, stop)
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
            input_tokens=sent_tokens,
            output_tokens=received_tokens,
            stop_reason=stop,
            calls=calls,
            left=left,
        )
        self._record(capability, started, completion, prompt, system, images)
        return completion

    # ---- what a server that speaks this API may do differently --------------------------

    def _limit_key(self) -> str:
        """OpenAI's models take `max_completion_tokens`."""
        return "max_completion_tokens"

    def _extend(self, arguments: dict[str, Any]) -> None:
        """Add what the provider needs beyond the Chat Completions arguments."""

    def _answer_system(self, system: str, schema: dict[str, Any]) -> str:
        """The system text of a structured call."""
        return system

    def _ask_for_answer(self, arguments: dict[str, Any], name: str, schema: dict[str, Any]) -> None:
        """Ask for a structured answer: OpenAI's strict `json_schema` response format."""
        arguments["response_format"] = {
            "type": "json_schema",
            "json_schema": {"name": name, "schema": strict(schema), "strict": True},
        }

    def _answer_text(self, message: Any, name: str) -> str | None:
        """The JSON text of a structured answer, or None when there is none."""
        return str(message.content or "")

    def _called(self, message: Any, name: str) -> str | None:
        """The arguments of the first call to `name`, as JSON text."""
        for call in getattr(message, "tool_calls", None) or []:
            function = getattr(call, "function", None)
            if function is not None and function.name == name:
                return str(function.arguments or "")
        return None

    def _stop(self, reason: str) -> str:
        """The stop reason in the contract's words: `tool_calls` is `stop`; the others pass
        as they are."""
        return "stop" if reason == "tool_calls" else reason

    def _check(self, response: Any, model: str) -> None:
        """Raise on an answer that is an error although its status is 200."""

    def _quota_is_rate(self) -> bool:
        """True for a server whose `insufficient_quota` can pass in a minute."""
        return False

    def _gateway(self) -> Gateway | None:
        """The gateway in front of the provider, when the binding's profile names its headers."""
        return None

    def _request(self, arguments: dict[str, Any]) -> tuple[Any, Left | None]:
        return self._ask(self._client().chat.completions, self.config.model, arguments)

    def _ask(self, resource: Any, model: str, arguments: dict[str, Any]) -> tuple[Any, Left | None]:
        """Call `create` of a resource of the SDK, and hear what a gateway says beside it."""
        gateway = self._gateway()
        if gateway is None:
            return self._send(model, lambda: resource.create(**arguments)), None
        # `trace` came with core 0.12.0.
        headers = gateway.sent(getattr(self, "trace", None))
        heard: list[Left | None] = []

        def hear(answer: Any) -> None:
            left = gateway.left(answer)
            heard.append(left)
            if left is not None:
                self.usage(left=asdict(left))

        def refused(error: DriverError, answer: Any) -> None:
            hear(answer)
            gateway.advise(error, answer, self.call_retry_max_wait_s)

        def create() -> Any:
            raw = resource.with_raw_response.create(**arguments, extra_headers=headers)
            hear(raw.headers)
            return raw.parse()

        return self._send(model, create, refused), heard[-1]

    def _send(
        self,
        model: str,
        call: Callable[[], Any],
        refused: Callable[[DriverError, Any], None] | None = None,
    ) -> Any:
        return sdk_call(self.provider, model, self._excerpt, call, self._quota_is_rate(), refused)


class OpenAIModel(CompatibleModel, ChatCompletionsModel):
    """Chat models of OpenAI, or of any server that speaks its Chat Completions API."""

    OPTIONAL: ClassVar[tuple[str, ...]] = ("temperature",)

    provider = "openai"
    features: ClassVar[frozenset[str]] = frozenset(
        {"structured", "images", "temperature", "tools", "embeddings"}
    )

    class Config(CompatibleConfig):
        api = "openai"
        organization: str = setting("", doc="The OpenAI organization. Empty: none.")
        embedding_model: str = setting(
            "", doc="The model of embed, for example text-embedding-3-small. Empty: no embed."
        )
        token_limit: str = setting(
            "",
            doc="The field of the token limit: max_tokens or max_completion_tokens. Empty: the "
            "profile's, else max_tokens with a base_url and max_completion_tokens without.",
        )

        def __post_init__(self) -> None:
            super().__post_init__()
            if self.token_limit and self.token_limit not in TOKEN_LIMITS:
                raise ValueError(
                    f"token_limit is max_tokens or max_completion_tokens, not {self.token_limit!r}"
                )

    config: Config  # the core sets it before a capability runs

    def _client(self) -> Any:
        """The SDK client. The SDK's own retries are off: the core repeats a call
        (core docs/08 · Retries of a call)."""
        config = self.config
        return openai.OpenAI(
            api_key=self._key(),
            base_url=self._base_url() or None,
            organization=config.organization or None,
            timeout=config.timeout_s,
            max_retries=0,
        )

    def _key(self) -> str:
        return self.config.api_key

    def _limit_key(self) -> str:
        """The setting `token_limit`, else the profile's. Without both, `max_tokens` for
        another server and `max_completion_tokens` for OpenAI."""
        default = "max_tokens" if self._base_url() else super()._limit_key()
        return self._from_profile("token_limit", default)

    def _extend(self, arguments: dict[str, Any]) -> None:
        """A limit under the other name in `extra_params` takes the place of the driver's, so
        that the two are not sent together."""
        chosen = self._from_profile("token_limit", "")
        extra = self.config.extra_params
        if chosen and any(extra.get(name) is not None for name in TOKEN_LIMITS if name != chosen):
            del arguments[chosen]

    # ---- structured answers of other servers (docs/model.md · structured_mode) ------------

    def _answer_system(self, system: str, schema: dict[str, Any]) -> str:
        return json_rule(system, schema) if self._mode() == "json" else system

    def _ask_for_answer(self, arguments: dict[str, Any], name: str, schema: dict[str, Any]) -> None:
        mode = self._mode()
        if mode == "native":
            super()._ask_for_answer(arguments, name, schema)
        elif mode == "tool":
            function = {
                "name": name,
                "description": "Give the answer.",
                "parameters": sendable(schema),
            }
            arguments["tools"] = [{"type": "function", "function": function}]
            arguments["tool_choice"] = {"type": "function", "function": {"name": name}}

    def _answer_text(self, message: Any, name: str) -> str | None:
        mode = self._mode()
        if mode == "tool":
            return self._called(message, name)
        text = super()._answer_text(message, name)
        return json_object(text or "") if mode == "json" else text

    max_texts: ClassVar[int] = MAX_EMBED_TEXTS  # the contract checks it before a call

    def embed(self, texts: list[str]) -> Embeddings:
        model = self.config.embedding_model
        if not model:
            raise DriverError(
                "openai: set embedding_model in the binding's settings to embed",
                kind="invalid_request",
            )
        started = time.monotonic()
        client = self._client()
        # The SDK asks for base64 unless told, which Odin's gateway refuses for some providers.
        encoding: dict[str, Any] = (
            {"encoding_format": "float"} if self.config.profile == "odin" else {}
        )
        try:
            response, left = self._ask(
                client.embeddings, model, {"model": model, "input": list(texts), **encoding}
            )
        except (AttributeError, ValueError):  # how the SDK fails on an answer without vectors
            raise DriverError(
                f"openai {model}: the answer has no vectors", kind="invalid_request"
            ) from None
        ordered = sorted(response.data, key=lambda item: item.index)
        if len(ordered) != len(texts):
            raise DriverError(
                f"openai {model}: {len(ordered)} vectors for {len(texts)} texts",
                kind="invalid_request",
            )
        tokens = int(getattr(response.usage, "prompt_tokens", 0) or 0)
        self.usage(input_tokens=tokens)
        answer = Embeddings(
            vectors=[list(item.embedding) for item in ordered],
            model=str(response.model or model),
            input_tokens=tokens,
            left=left,
        )
        if self.log is not None:
            self.log.info(
                "model call",
                provider=self.provider,
                model=errors.one_line(answer.model),
                capability="embed",
                texts=len(texts),
                input_tokens=tokens,
                duration_ms=round((time.monotonic() - started) * 1000),
            )
        return answer


class LocalModel(OpenAIModel):
    """A server that speaks OpenAI's API and asks for no key, such as a model on your own
    machine (docs/model.md · A server without a key)."""

    class Config(OpenAIModel.Config):
        api_key: str | None = setting(  # type: ignore[assignment]
            None, secret=True, doc="The key, for a server that wants one."
        )

        def __post_init__(self) -> None:
            super().__post_init__()
            if not self.base_url and not self.profile:
                raise ValueError("set base_url, or a profile that has one")

    config: Config  # the core sets it before a capability runs

    def _key(self) -> str:
        # The SDK wants one. Without it, it would send the key in OPENAI_API_KEY.
        return self.config.api_key or "none"


def usage_type(response: Any) -> str:
    """How a transcription is counted: `tokens`, `duration`, or empty when it does not say."""
    return str(getattr(getattr(response, "usage", None), "type", "") or "")


def _messages(
    prompt: str, system: str, history: list[dict[str, str]] | None, images: list[Image]
) -> list[dict[str, Any]]:
    messages: list[dict[str, Any]] = [{"role": "system", "content": system}] if system else []
    for turn in history or []:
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
    features: ClassVar[frozenset[str]] = frozenset({"transcribe", "prompt", "segments", "speak"})

    class Config(SpeechConfig):
        base_url: str = setting("", doc="Another endpoint. Empty: the SDK default.")
        organization: str = setting("", doc="The OpenAI organization. Empty: none.")
        speak_model: str = setting(
            "", doc="The model of speak, for example gpt-4o-mini-tts. Empty: no speak."
        )
        voice: str = setting("", doc="The voice of speak when the call gives none.")

    config: Config  # the core sets it before a capability runs

    def _client(self) -> Any:
        """The SDK client. The SDK's own retries are off: the core repeats a call
        (core docs/08 · Retries of a call)."""
        config = self.config
        return openai.OpenAI(
            api_key=config.api_key,
            base_url=config.base_url or None,
            organization=config.organization or None,
            timeout=config.timeout_s,
            max_retries=0,
        )

    def transcribe(
        self, audio: str, language: str = "", prompt: str = "", segments: bool = False
    ) -> Transcript:
        if prompt:
            self._require("prompt", "a transcription prompt")
        model = self.config.model
        if segments and model not in SEGMENT_MODELS:
            raise DriverError(
                f"openai {model} gives no timed segments; "
                f"use the model {', '.join(sorted(SEGMENT_MODELS))}, or another provider",
                kind="invalid_request",
            )
        file = load_audio(audio, OPENAI_AUDIO, self.provider)
        arguments: dict[str, Any] = {
            "model": model,
            "file": (file.name, file.data),
            "response_format": "verbose_json" if segments else "json",
        }
        if segments:
            arguments["timestamp_granularities"] = ["segment"]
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
            self._excerpt,
            lambda: client.audio.transcriptions.create(**arguments),
        )
        if usage_type(response) == "tokens":
            self.usage(
                input_tokens=int(getattr(response.usage, "input_tokens", 0) or 0),
                output_tokens=int(getattr(response.usage, "output_tokens", 0) or 0),
            )
        found = [str(item.code) for item in (getattr(response, "languages", None) or [])]
        seconds = response.usage.seconds if usage_type(response) == "duration" else 0.0
        if segments:  # this format has the language and the length of its own
            seconds = seconds or getattr(response, "duration", 0.0)
            language = language or str(getattr(response, "language", "") or "")
        transcript = Transcript(
            text=str(response.text),
            language=found[0] if found else language,
            duration_s=float(seconds or 0.0),
            model=model,
            segments=tuple(
                Segment(float(part.start), float(part.end), str(part.text).strip())
                for part in (getattr(response, "segments", None) or [])
            ),
        )
        if segments and not transcript.segments and transcript.text.strip():
            raise errors.unusable(self.provider, model, "the answer has no segments")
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
            self._excerpt,
            lambda: client.audio.speech.create(
                model=model, input=text, voice=chosen, response_format=format
            ),
        )
        data = bytes(response.content)
        self._write(target, data)
        spoken = Spoken(path=target, bytes=len(data), format=format, model=model)
        self._record_speak(started, spoken, len(text))
        return spoken
