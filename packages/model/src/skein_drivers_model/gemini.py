"""`GeminiModel`: the `Model` contract on Google's Gemini API (docs/model.md · Gemini).

This is the only module that imports the Google Gen AI SDK. Install it with
`skein-drivers-model[gemini]`."""

from __future__ import annotations

import base64
import copy
import time
from collections.abc import Callable
from typing import Any, ClassVar

import httpx
import httpx2
import pydantic
from google import genai
from google.genai import errors as sdk_errors
from google.genai import types
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_model import errors, logs
from skein_drivers_model.common import BaseConfig, ProviderModel
from skein_drivers_model.contract import Completion, Embeddings, ToolCall
from skein_drivers_model.media import GEMINI_IMAGES, Image
from skein_drivers_model.schema import sendable

# Finish reasons that mean the answer was blocked; the answer is empty or cut.
_BLOCKED = frozenset(
    {
        "SAFETY",
        "RECITATION",
        "BLOCKLIST",
        "PROHIBITED_CONTENT",
        "SPII",
        "IMAGE_SAFETY",
        "IMAGE_PROHIBITED_CONTENT",
        "MODEL_ARMOR",
    }
)
_STOP = {"STOP": "stop", "MAX_TOKENS": "length"}


class _KeyStays:
    """The HTTP library takes only `Authorization` out of a request that follows a redirect to
    another host. Google's key is in a header of its own."""

    _first: tuple[str, str, int | None] | None = None

    def __call__(self, request: Any) -> None:
        url = request.url
        origin = (url.scheme, url.host, url.port)
        self._first = self._first or origin
        if origin != self._first:
            request.headers.pop("x-goog-api-key", None)


class GeminiModel(ProviderModel):
    """Gemini models through Google's Gemini API."""

    provider = "gemini"
    features: ClassVar[frozenset[str]] = frozenset(
        {"structured", "images", "temperature", "tools", "embeddings"}
    )

    OPTIONAL: ClassVar[tuple[str, ...]] = ("temperature",)

    class Config(BaseConfig):
        embedding_model: str = setting(
            "", doc="The model of embed, for example gemini-embedding-001. Empty: no embed."
        )

    config: Config  # the core sets it before a capability runs

    def _client(self) -> Any:
        """The SDK client. The SDK's own retries are off: the core repeats a call
        (core docs/08 · Retries of a call)."""
        return genai.Client(
            api_key=self.config.api_key,
            vertexai=False,
            http_options=types.HttpOptions(
                timeout=round(self.config.timeout_s * 1000),  # milliseconds
                retry_options=types.HttpRetryOptions(attempts=1),
                client_args={"event_hooks": {"request": [_KeyStays()]}},
            ),
        )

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
        loaded = self._images(images, GEMINI_IMAGES)
        more: dict[str, Any] = {}
        if offered:
            more["tools"] = [
                {
                    "function_declarations": [
                        {
                            "name": t["name"],
                            "description": t["description"],
                            "parameters_json_schema": _schema(t["parameters"]),
                        }
                        for t in offered
                    ]
                }
            ]
        started = time.monotonic()
        response, model, stop = self._generate(
            prompt, system, history, max_tokens, temperature, loaded, more
        )
        calls: list[ToolCall] = []
        if offered:
            raw = [
                (part.function_call.name, part.function_call.args or {})
                for part in _parts(response)
                if part.function_call is not None
            ]
            calls = self._tool_calls(raw, offered, model, stop)
        completion = _completion(response, _text(response), None, model, stop, calls)
        self._record("complete", started, completion, prompt, system, len(loaded))
        return completion

    def structured(
        self,
        prompt: str,
        schema: dict[str, Any],
        system: str = "",
        name: str = "result",
        max_tokens: int = 0,
        images: list[str] | None = None,
    ) -> Completion:
        loaded = self._images(images, GEMINI_IMAGES)
        more = {"response_mime_type": "application/json", "response_json_schema": _schema(schema)}
        started = time.monotonic()
        response, model, stop = self._generate(prompt, system, None, max_tokens, None, loaded, more)
        text = _text(response)
        data = self._structured_answer(text, schema, model, stop)
        completion = _completion(response, text, data, model, stop, [])
        self._record("structured", started, completion, prompt, system, len(loaded))
        return completion

    def embed(self, texts: list[str]) -> Embeddings:
        model = self.config.embedding_model
        if not model:
            raise DriverError(
                "gemini: set embedding_model in the binding's settings to embed",
                kind="invalid_request",
            )
        started = time.monotonic()
        # One content per text: some models join the texts of one content into one vector.
        contents = [{"role": "user", "parts": [{"text": text}]} for text in texts]
        client = self._client()
        response = self._sdk(
            model, lambda: client.models.embed_content(model=model, contents=contents)
        )
        vectors = [list(item.values or []) for item in response.embeddings or []]
        if len(vectors) != len(texts):
            raise DriverError(
                f"gemini {model}: {len(vectors)} vectors for {len(texts)} texts",
                kind="invalid_request",
            )
        answer = Embeddings(vectors=vectors, model=model, input_tokens=0)
        if self.log is not None:
            self.log.info(
                "model call",
                provider=self.provider,
                model=model,
                capability="embed",
                texts=len(texts),
                input_tokens=0,
                duration_ms=round((time.monotonic() - started) * 1000),
            )
        return answer

    # ---- the request -------------------------------------------------------------------

    def _generate(
        self,
        prompt: str,
        system: str,
        history: list[dict[str, str]] | None,
        max_tokens: int,
        temperature: float | None,
        images: list[Image],
        more: dict[str, Any],
    ) -> tuple[Any, str, str]:
        """The response, the model that answered and the stop reason. A blocked request or
        answer is a `ModelRefusal`."""
        config = self.config
        contents: list[dict[str, Any]] = [
            {
                "role": "model" if turn["role"] == "assistant" else "user",
                "parts": [{"text": turn["content"]}],
            }
            for turn in history or []
        ]
        parts: list[dict[str, Any]] = [
            {"inline_data": {"mime_type": i.media_type, "data": base64.b64decode(i.data)}}
            for i in images
        ]
        contents.append({"role": "user", "parts": [*parts, {"text": prompt}]})
        asked: dict[str, Any] = {"max_output_tokens": max_tokens or config.max_tokens, **more}
        if system:
            asked["system_instruction"] = system
        if config.extra_params:  # the SDK merges it into the body last
            asked["http_options"] = {"extra_body": config.extra_params}
        chosen = temperature if temperature is not None else config.temperature
        optional = {} if chosen is None else {"temperature": chosen}
        client = self._client()
        response = self._with_optional(
            optional,
            lambda sent: self._sdk(
                config.model,
                lambda: client.models.generate_content(
                    model=config.model, contents=contents, config={**asked, **sent}
                ),
            ),
        )
        received, answered = _tokens(response)
        self.usage(input_tokens=received, output_tokens=answered)
        model = str(response.model_version or config.model)
        feedback = response.prompt_feedback
        if feedback is not None and feedback.block_reason:
            reason = _word(feedback.block_reason)
            raise errors.refused(
                self.provider, model, f"the request was blocked ({reason})", self._excerpt
            )
        if not response.candidates:
            raise errors.unusable(self.provider, model, "the answer is empty")
        reason = _word(response.candidates[0].finish_reason or "STOP")
        if reason in _BLOCKED:
            raise errors.refused(
                self.provider, model, f"the answer was blocked ({reason})", self._excerpt
            )
        return response, model, _STOP.get(reason, reason.lower())

    def _sdk(self, model: str, call: Callable[[], Any]) -> Any:
        """Run an SDK call; its errors become `DriverError` (docs/model.md · Errors)."""
        excerpt = self._excerpt
        try:
            with logs.quiet():
                return call()
        except (httpx.TimeoutException, httpx2.TimeoutException):
            raise errors.timeout(self.provider, model) from None
        except (httpx.TransportError, httpx2.TransportError) as error:
            raise errors.connection(self.provider, model, str(error), excerpt) from None
        except sdk_errors.APIError as error:
            headers = getattr(error.response, "headers", None) or {}
            # A wrong key is a 400 here; the reason in the details tells it from a bad request.
            status = 401 if "API_KEY_INVALID" in str(error.details) else int(error.code)
            raise errors.from_status(
                self.provider,
                model,
                status,
                str(error.message or error.status),
                excerpt,
                headers.get("retry-after"),
            ) from None
        except ValueError as error:
            if isinstance(error, pydantic.ValidationError) and error.title.endswith("Response"):
                raise errors.unusable(
                    self.provider,
                    model,
                    f"the answer cannot be read ({error.error_count()} errors)",
                ) from None
            # Otherwise the SDK refused the arguments before it sent them.
            raise DriverError(
                f"gemini {model}: {excerpt(str(error))}", kind="invalid_request"
            ) from None


def _word(value: Any) -> str:
    """The name of an SDK enum value, or the text of one the SDK does not know."""
    return str(getattr(value, "value", value))


def _parts(response: Any) -> list[Any]:
    content = response.candidates[0].content
    return list(content.parts or []) if content is not None else []


def _text(response: Any) -> str:
    """The text of the answer, without the model's thoughts."""
    return "".join(part.text for part in _parts(response) if part.text and not part.thought)


def _tokens(response: Any) -> tuple[int, int]:
    """The input tokens, and the output tokens with the model's thoughts."""
    usage = response.usage_metadata
    answered = int(getattr(usage, "candidates_token_count", 0) or 0)
    thoughts = int(getattr(usage, "thoughts_token_count", 0) or 0)
    return int(getattr(usage, "prompt_token_count", 0) or 0), answered + thoughts


def _completion(
    response: Any, text: str, data: Any, model: str, stop: str, calls: list[ToolCall]
) -> Completion:
    received, answered = _tokens(response)
    return Completion(
        text=text,
        data=data,
        model=model,
        input_tokens=received,
        output_tokens=answered,
        stop_reason=stop,
        calls=calls,
    )


def _schema(schema: dict[str, Any]) -> dict[str, Any]:
    """The schema as Gemini takes it: without the limits, and with `null` in an `enum` as a
    choice of its own, because an `enum` holds only texts and numbers."""
    result = copy.deepcopy(sendable(schema))
    _split_null(result)
    return result


def _split_null(node: dict[str, Any]) -> None:
    for child in node.get("properties", {}).values():
        _split_null(child)
    if "items" in node:
        _split_null(node["items"])
    if None in node.get("enum", ()):
        [kind] = [kind for kind in node.pop("type") if kind != "null"]
        values = [value for value in node.pop("enum") if value is not None]
        node["anyOf"] = [{"type": kind, "enum": values}, {"type": "null"}]
