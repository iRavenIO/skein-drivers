"""`OpenAIModel`: the `Model` contract on OpenAI's Chat Completions API (docs/model.md).

This is the only module that imports the OpenAI SDK. Install it with
`skein-drivers-model[openai]`."""

from __future__ import annotations

import re
import time
from typing import Any, ClassVar

import openai
from skein import setting
from skein.sdk.driver import DriverError

from skein_drivers_model import errors
from skein_drivers_model.common import BaseConfig, ProviderModel
from skein_drivers_model.contract import Completion
from skein_drivers_model.media import OPENAI_IMAGES, Image
from skein_drivers_model.schema import strict

_NAME = re.compile(r"[A-Za-z0-9_-]{1,64}")


class OpenAIModel(ProviderModel):
    """Chat models of OpenAI, or of any server that speaks its Chat Completions API."""

    provider = "openai"
    features: ClassVar[frozenset[str]] = frozenset({"structured", "images", "temperature"})

    class Config(BaseConfig):
        base_url: str = setting(
            "", doc="Another endpoint (a proxy, a compatible server). Empty: the SDK default."
        )
        organization: str = setting("", doc="The OpenAI organization. Empty: none.")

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

    # ---- the capabilities --------------------------------------------------------------

    def complete(
        self,
        prompt: str,
        system: str = "",
        history: list[dict[str, str]] | None = None,
        max_tokens: int = 0,
        temperature: float | None = None,
        images: list[str] | None = None,
    ) -> Completion:
        loaded = self._images(images, OPENAI_IMAGES)
        messages = _messages(prompt, system, history, loaded)
        return self._call(
            "complete", prompt, system, messages, max_tokens, temperature, None, len(loaded)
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
        self._check_schema(schema)
        if not _NAME.fullmatch(name):
            raise DriverError(
                f"openai: the name {name!r} must be 1 to 64 letters, digits, - or _",
                retryable=False,
            )
        format = {
            "type": "json_schema",
            "json_schema": {"name": name, "schema": strict(schema), "strict": True},
        }
        loaded = self._images(images, OPENAI_IMAGES)
        messages = _messages(prompt, system, None, loaded)
        return self._call(
            "structured", prompt, system, messages, max_tokens, None, (format, schema), len(loaded)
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
        structured: tuple[dict[str, Any], dict[str, Any]] | None,
        images: int = 0,
    ) -> Completion:
        config = self.config
        arguments: dict[str, Any] = {"model": config.model, "messages": messages}
        limit = max_tokens or config.max_tokens
        # OpenAI's models take `max_completion_tokens`; other servers still take `max_tokens`.
        arguments["max_tokens" if config.base_url else "max_completion_tokens"] = limit
        chosen = temperature if temperature is not None else config.temperature
        if chosen is not None:
            arguments["temperature"] = chosen
        if structured is not None:
            arguments["response_format"] = structured[0]
        started = time.monotonic()
        response = self._request(arguments)
        choice = response.choices[0]
        message = choice.message
        model = str(response.model or config.model)
        if getattr(message, "refusal", None):
            raise errors.refused(self.provider, model, str(message.refusal), self._secrets())
        text = message.content or ""
        stop = str(choice.finish_reason or "stop")
        usage = response.usage
        data = None
        if structured is not None:
            data = self._structured_answer(text, structured[1], model, stop)
        completion = Completion(
            text=text,
            data=data,
            model=model,
            input_tokens=int(getattr(usage, "prompt_tokens", 0) or 0),
            output_tokens=int(getattr(usage, "completion_tokens", 0) or 0),
            stop_reason=stop,
        )
        self._record(capability, started, completion, prompt, system, images)
        return completion

    def _request(self, arguments: dict[str, Any]) -> Any:
        model = self.config.model
        secrets = self._secrets()
        try:
            return self._client().chat.completions.create(**arguments)
        except openai.APITimeoutError:
            raise errors.timeout(self.provider, model) from None
        except openai.APIConnectionError as error:
            raise errors.connection(self.provider, model, str(error), secrets) from None
        except openai.APIStatusError as error:
            raise errors.from_status(
                self.provider, model, error.status_code, str(error.message), secrets
            ) from None
        except openai.OpenAIError as error:
            raise DriverError(
                f"openai {model}: {errors.clean(str(error), secrets)}", retryable=False
            ) from None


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
