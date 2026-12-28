"""`AnthropicModel`: the `Model` contract on Anthropic's Messages API (docs/model.md).

This is the only module that imports the Anthropic SDK. Install it with
`skein-drivers-model[anthropic]`."""

from __future__ import annotations

import json
import time
from typing import Any, ClassVar

import anthropic
from skein.sdk.driver import DriverError

from skein_drivers_model import errors, logs
from skein_drivers_model.compatible import (
    CompatibleConfig,
    CompatibleModel,
    json_object,
    json_rule,
)
from skein_drivers_model.contract import Completion, ToolCall
from skein_drivers_model.media import ANTHROPIC_IMAGES, Image
from skein_drivers_model.schema import closed, nullable_count, sendable

# Parameters with a type list (or `anyOf`) in one request (docs/providers.md · Anthropic).
MAX_NULLABLE = 16
# `input_tokens` leaves out what was read from or written to the cache.
_INPUT_TOKENS = ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")
# Anthropic's stop reasons in the contract's words; any other value passes through.
_STOP = {"end_turn": "stop", "stop_sequence": "stop", "tool_use": "stop", "max_tokens": "length"}


class AnthropicModel(CompatibleModel):
    """Claude models through Anthropic's Messages API."""

    provider = "anthropic"
    OPTIONAL: ClassVar[tuple[str, ...]] = ("temperature",)
    features: ClassVar[frozenset[str]] = frozenset({"structured", "images", "temperature", "tools"})

    class Config(CompatibleConfig):
        """The settings of every provider, and those of compatible servers."""

        api = "anthropic"

    config: Config  # the core sets it before a capability runs

    def _client(self) -> Any:
        """The SDK client. The SDK's own retries are off: the core repeats a call
        (core docs/08 · Retries of a call)."""
        config = self.config
        return anthropic.Anthropic(
            api_key=config.api_key,
            base_url=self._base_url() or None,
            timeout=config.timeout_s,
            max_retries=0,
        )

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        super().precheck(capability, params)
        configured = getattr(self, "config", None) is not None
        native = not configured or self._mode() == "native"  # the others send no grammar
        if (
            capability == "structured"
            and native
            and nullable_count(params["schema"]) > MAX_NULLABLE
        ):
            raise DriverError(
                f"the schema has {nullable_count(params['schema'])} places that take null; "
                f"Anthropic takes at most {MAX_NULLABLE}",
                kind="invalid_request",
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
        loaded = self._images(images, ANTHROPIC_IMAGES)
        arguments = self._arguments(prompt, system, history, max_tokens, loaded)
        if offered:
            arguments["tools"] = [
                {
                    "name": t["name"],
                    "description": t["description"],
                    "input_schema": sendable(t["parameters"]),
                }
                for t in offered
            ]
        started = time.monotonic()
        response, tokens = self._ask(arguments, temperature)
        model = str(response.model or self.config.model)
        stop = _stop(response)
        if stop == "refusal":
            raise errors.refused(self.provider, model, _text(response), self._secrets())
        calls: list[ToolCall] = []
        if offered:
            raw = [(b.name, b.input) for b in response.content if b.type == "tool_use"]
            calls = self._tool_calls(raw, offered, model, stop)
        completion = Completion(
            text=_text(response),
            data=None,
            model=model,
            input_tokens=tokens[0],
            output_tokens=tokens[1],
            stop_reason=stop,
            calls=calls,
        )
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
        loaded = self._images(images, ANTHROPIC_IMAGES)
        mode = self._mode()
        asked = json_rule(system, schema) if mode == "json" else system
        arguments = self._arguments(prompt, asked, None, max_tokens, loaded)
        if mode == "native":
            # JSON outputs, not a forced tool: current models refuse `tool_choice` `tool` and
            # `any`. In the body, like `temperature`, so every SDK the extra allows can send it.
            output = {"format": {"type": "json_schema", "schema": closed(schema)}}
            arguments["extra_body"] = {"output_config": output}
        elif mode == "tool":
            arguments["tools"] = [
                {
                    "name": name,
                    "description": "Give the answer.",
                    "input_schema": sendable(schema),
                }
            ]
            arguments["tool_choice"] = {"type": "tool", "name": name}
        started = time.monotonic()
        response, tokens = self._ask(arguments, None)
        model = str(response.model or self.config.model)
        stop = _stop(response)
        if stop == "refusal":
            raise errors.refused(self.provider, model, _text(response), self._secrets())
        blocks = response.content
        missing = "the answer has no text"
        text: str | None
        if mode == "tool":
            missing = f"the answer has no {name!r} tool call"
            given = [b.input for b in blocks if b.type == "tool_use" and b.name == name]
            text = json.dumps(given[0], ensure_ascii=False) if given else None
        elif mode == "json":
            text = json_object(_text(response))
        else:  # the JSON is the first text block; thinking blocks may come before it
            text = next((b.text for b in blocks if b.type == "text"), None)
        if stop == "length":
            raise errors.truncated(self.provider, model)
        if text is None:
            raise errors.unusable(self.provider, model, missing)
        data = self._structured_answer(text, schema, model, stop)
        completion = Completion(
            text=text,
            data=data,
            model=model,
            input_tokens=tokens[0],
            output_tokens=tokens[1],
            stop_reason=stop,
        )
        self._record("structured", started, completion, prompt, system, len(loaded))
        return completion

    # ---- the request -------------------------------------------------------------------

    def _arguments(
        self,
        prompt: str,
        system: str,
        history: list[dict[str, str]] | None,
        max_tokens: int,
        images: list[Image],
    ) -> dict[str, Any]:
        config = self.config
        messages: list[dict[str, Any]] = []
        for turn in history or []:
            messages.append({"role": turn["role"], "content": turn["content"]})
        messages.append({"role": "user", "content": _user_turn(prompt, images)})
        arguments: dict[str, Any] = {
            "model": config.model,
            "messages": messages,
            "max_tokens": max_tokens or config.max_tokens,
        }
        if system:
            arguments["system"] = system
        return arguments

    def _ask(
        self, arguments: dict[str, Any], temperature: float | None
    ) -> tuple[Any, tuple[int, int]]:
        """The response, and its input and output tokens, which are in the call record then."""
        config = self.config
        chosen = temperature if temperature is not None else config.temperature
        optional = {} if chosen is None else {"temperature": chosen}

        def request(sent: dict[str, Any]) -> Any:
            # In the body, not as a parameter: the typed `create()` of current SDKs has no
            # `temperature` (some models no longer take one), and `extra_body` works on all.
            body = {**arguments.get("extra_body", {}), **sent, **config.extra_params}
            return self._request({**arguments, "extra_body": body} if body else arguments)

        response = self._with_optional(optional, request)
        usage = response.usage
        tokens = (
            sum(int(getattr(usage, name, 0) or 0) for name in _INPUT_TOKENS),
            int(getattr(usage, "output_tokens", 0) or 0),
        )
        self.usage(input_tokens=tokens[0], output_tokens=tokens[1])
        # A refusal or a cut answer may have no content.
        empty = errors.field(response, "stop_reason") in ("refusal", "max_tokens")
        errors.check_answer(
            self.provider, config.model, response, "content", self._secrets(), empty
        )
        return response, tokens

    def _request(self, arguments: dict[str, Any]) -> Any:
        model = self.config.model
        secrets = self._secrets()
        try:
            with logs.quiet():
                answer = self._client().messages.create(**arguments)
            if isinstance(answer, str):
                raise errors.not_api(self.provider, model)
            return answer
        except json.JSONDecodeError:
            raise errors.not_api(self.provider, model) from None
        except anthropic.APITimeoutError:
            raise errors.timeout(self.provider, model) from None
        except anthropic.APIConnectionError as error:
            raise errors.connection(self.provider, model, str(error), secrets) from None
        except anthropic.APIStatusError as error:
            body = error.body
            raise errors.from_status(
                self.provider,
                model,
                error.status_code,
                str(error.message),
                secrets,
                error.response.headers.get("retry-after"),
                body=body.get("error") if isinstance(body, dict) else None,
                quota_is_rate=self._quota_is_rate(),
            ) from None
        except anthropic.AnthropicError as error:
            raise DriverError(
                f"anthropic {model}: {errors.clean(str(error), secrets)}", kind="invalid_request"
            ) from None


def _stop(response: Any) -> str:
    reason = str(response.stop_reason or "end_turn")
    return _STOP.get(reason, reason)


def _text(response: Any) -> str:
    return "".join(block.text for block in response.content if block.type == "text")


def _user_turn(prompt: str, images: list[Image]) -> str | list[dict[str, Any]]:
    """The new user turn: the text, or the images first and then the text."""
    if not images:
        return prompt
    parts: list[dict[str, Any]] = [
        {
            "type": "image",
            "source": {"type": "base64", "media_type": image.media_type, "data": image.data},
        }
        for image in images
    ]
    parts.append({"type": "text", "text": prompt})
    return parts
