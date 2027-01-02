"""Servers that speak the API of OpenAI or Anthropic: their settings, their profiles, the ways
to ask them for a structured answer, and the probe that tries those ways (docs/model.md ·
structured_mode, Profiles, Probe). It imports no provider SDK."""

from __future__ import annotations

import copy
import dataclasses
import functools
import json
import time
from collections.abc import Callable
from importlib import resources
from typing import Any
from urllib.parse import urlsplit

import yaml
from skein import setting
from skein.sdk.driver import DriverError, ProbeRow

from skein_drivers_model.common import BaseConfig, ProviderModel
from skein_drivers_model.contract import Completion
from skein_drivers_model.gateway import Gateway

STRUCTURED_MODES = ("native", "tool", "json")
# The two names of the token limit in Chat Completions.
TOKEN_LIMITS = ("max_tokens", "max_completion_tokens")
# What the probe sends for an optional setting that the binding does not set.
PROBE_VALUES = {"temperature": 0.2}
CLASSES = {
    "openai": "skein_drivers_model.openai:OpenAIModel",
    "anthropic": "skein_drivers_model.anthropic:AnthropicModel",
}
PROBE_SCHEMA = {
    "type": "object",
    "properties": {"ok": {"type": "boolean", "description": "Always true."}},
    "required": ["ok"],
}


@functools.cache
def profiles() -> dict[str, dict[str, Any]]:
    """The profiles of `profiles.yaml`, by name."""
    text = resources.files("skein_drivers_model").joinpath("profiles.yaml").read_text("utf-8")
    loaded: dict[str, dict[str, Any]] = yaml.safe_load(text)
    return loaded


class CompatibleConfig(BaseConfig):
    """The settings of a class that other servers speak the API of."""

    api = ""  # the name of that API in a profile
    base_url: str = setting(
        "",
        doc="Another endpoint (a proxy, a compatible server). Empty: the profile's, else the "
        "SDK default.",
    )
    profile: str = setting(
        "", doc="A known server: its base_url and structured_mode, for those not set here."
    )
    structured_mode: str = setting(
        "",
        doc="How structured asks: native, tool (one forced tool) or json (the schema as text). "
        "Empty: the profile's, else native.",
    )

    def __post_init__(self) -> None:
        super().__post_init__()
        if self.structured_mode and self.structured_mode not in STRUCTURED_MODES:
            raise ValueError(
                f"structured_mode is native, tool or json, not {self.structured_mode!r}"
            )
        if not self.profile:
            return
        profile = profiles().get(self.profile)
        if profile is None:
            known = ", ".join(profiles())
            raise ValueError(f"unknown profile {self.profile!r}; known: {known}")
        if profile["api"] != self.api:
            raise ValueError(
                f"profile {self.profile} speaks the API of {profile['api']}: "
                f"use {CLASSES[profile['api']]}"
            )
        if not self.base_url and "base_url" not in profile:
            raise ValueError(f"profile {self.profile} needs base_url: {profile['notes']}")


def json_rule(system: str, schema: dict[str, Any]) -> str:
    """The system text that asks for JSON in words, for `structured_mode: json`."""
    rule = "Answer with one JSON object that matches this JSON schema:\n" + json.dumps(
        schema, ensure_ascii=False
    )
    return f"{system}\n\n{rule}" if system else rule


def json_object(text: str) -> str:
    """The first complete JSON object in a text that may have words around it. Without one,
    the text from its first `{`, or all of it."""
    decoder = json.JSONDecoder()
    first = start = text.find("{")
    while start >= 0:
        try:
            _, end = decoder.raw_decode(text, start)
        except json.JSONDecodeError:
            start = text.find("{", start + 1)
        else:
            return text[start:end]
    return text if first < 0 else text[first:]


class CompatibleModel(ProviderModel):
    """A provider class that other servers speak the API of."""

    def _from_profile(self, setting: str, default: str) -> str:
        """The value of the setting, else the profile's, else the default."""
        config = self.config
        profile = profiles()[config.profile] if config.profile else {}
        return str(getattr(config, setting) or profile.get(setting, default))

    def _gateway(self) -> Gateway | None:
        names = profiles()[self.config.profile].get("gateway") if self.config.profile else None
        return Gateway(names) if names else None

    def _base_url(self) -> str:
        return self._from_profile("base_url", "")

    def _quota_is_rate(self) -> bool:
        """Model Studio (Qwen) sends `insufficient_quota` for tokens a minute
        (docs/model.md · Errors)."""
        host = urlsplit(self._base_url()).hostname or ""
        return self.config.profile == "qwen" or host.endswith(".aliyuncs.com")

    def _mode(self) -> str:
        return self._from_profile("structured_mode", "native")

    def probe(self) -> list[ProbeRow]:
        """Ask for one small structured answer in each mode, and for a text with each optional
        setting, with real calls. The detail is the model that answered, or what went wrong."""
        rows = [
            self._try(
                mode,
                {"structured_mode": mode},
                lambda model: model.structured("Set ok to true.", PROBE_SCHEMA, name="probe"),
            )
            for mode in STRUCTURED_MODES
        ]
        for name in self.OPTIONAL:
            value = getattr(self.config, name)
            given = PROBE_VALUES[name] if value is None else value
            settings = {name: given, "on_unsupported": "fail"}
            rows.append(self._try(name, settings, lambda model: model.complete("Say ok.")))
        return rows

    def _try(
        self, name: str, settings: dict[str, Any], ask: Callable[[ProviderModel], Completion]
    ) -> ProbeRow:
        tried = copy.copy(self)
        tried.config = dataclasses.replace(self.config, **settings)
        tried.store = None  # what an earlier call left out must not hide the answer
        started = time.monotonic()
        try:
            found = (True, "", ask(tried).model)
        except DriverError as error:
            found = (False, error.kind, error.message)
        works, kind, detail = found
        return ProbeRow(name, works, time.monotonic() - started, kind, detail)
