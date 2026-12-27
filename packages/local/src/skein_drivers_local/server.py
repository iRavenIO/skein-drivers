"""`ModelServer`: a service of a run that serves one model (docs/local.md). A runner does the
work; the server has the settings and picks the runner."""

from __future__ import annotations

from functools import cached_property
from importlib import import_module
from ipaddress import IPv4Address
from pathlib import Path
from typing import Any

from skein import Settings, setting
from skein.sdk.settings import settings_defs

from skein_drivers_local.runner import Runner

# name -> where its models come from, and its class
RUNNERS = {
    "ollama": ("ollama", "skein_drivers_local.ollama:OllamaRunner"),
    "transformers": ("huggingface", "skein_drivers_local.transformers:TransformersRunner"),
}
FIXED = ("api_key", "base_url", "model")  # of a driver: the service gives them, or none


class ModelServer:
    """Serves one model beside a run. Named by `[services.<name>] use`."""

    class Config(Settings):
        RUNNERS = RUNNERS  # no setting: a test, or a package with one more runner, has its own

        runner: str = setting("", doc="What runs the model. Empty: the one that fits source.")
        model: str = setting(doc="The name of the model, as its source writes it.")
        revision: str = setting(
            "", doc="Which version of the model. Empty: the newest, which can change between runs."
        )
        source: str = setting("", doc="Where the model comes from. Empty: the runner's own source.")
        cache_dir: str = setting(
            "", doc="Where models are kept, a whole path. Empty: the usual folder of the runner."
        )
        port: int = setting(18080, doc="Where the server listens.")
        bind: str = setting(
            "127.0.0.1",
            doc="The address it listens on. In a container: 0.0.0.0. Nobody is asked for a key.",
        )
        device: str = setting("", doc="Where the model runs, for example cuda. Empty: the default.")
        driver: dict[str, Any] = setting(
            {}, doc="More settings of the driver that talks to the model, such as max_tokens."
        )
        ollama_host: str = setting(
            "", doc="Where an Ollama may run already. Empty: OLLAMA_HOST, else 127.0.0.1:11434."
        )
        env: list[str] = setting(
            [],
            variables=True,
            doc="The variables the service gets, by name, such as OLLAMA_HOST; NAME:secret is "
            "masked in its log.",
        )

        def __post_init__(self) -> None:
            source, _ = self.RUNNERS[self.chosen]
            if self.source and self.source != source:
                raise ValueError(
                    f"the runner {self.chosen} takes models from {source}, not {self.source}"
                )
            if not self.model:
                raise ValueError("model is empty")
            if not 0 < self.port < 65536:
                raise ValueError(f"port is {self.port}; use 1 to 65535")
            try:
                IPv4Address(self.bind)
            except ValueError:
                raise ValueError(f"bind is {self.bind!r}; give an address like 0.0.0.0") from None
            if self.cache is not None and not self.cache.is_absolute():
                raise ValueError(f"cache_dir is {self.cache_dir!r}; give a whole path, or ~/…")
            self.runner_class().check(self)

        @property
        def chosen(self) -> str:
            """The name of the runner."""
            if self.runner:
                if self.runner not in self.RUNNERS:
                    known = ", ".join(self.RUNNERS)
                    raise ValueError(f"unknown runner {self.runner!r}; known: {known}")
                return self.runner
            if not self.source:
                raise ValueError(f"set runner: {' or '.join(self.RUNNERS)}")
            for name, (source, _) in self.RUNNERS.items():
                if source == self.source:
                    return name
            known = ", ".join(source for source, _ in self.RUNNERS.values())
            raise ValueError(f"no runner takes models from {self.source!r}; known: {known}")

        @property
        def cache(self) -> Path | None:
            return Path(self.cache_dir).expanduser() if self.cache_dir else None

        @property
        def reach(self) -> str:
            """Where the server finds itself."""
            return "127.0.0.1" if self.bind == "0.0.0.0" else self.bind

        def runner_class(self) -> type[Runner]:
            module, _, name = self.RUNNERS[self.chosen][1].partition(":")
            found: type[Runner] = getattr(import_module(module), name)
            return found

    config: Config  # the core sets it before it asks for anything

    @cached_property
    def runner(self) -> Runner:
        return self.config.runner_class()(self.config)

    @property
    def contract(self) -> str:
        return self.runner.contract

    @property
    def port(self) -> int:
        return self.config.port

    def serve(self) -> None:
        self._check_driver()  # before a long download, and not after it
        self.runner.serve()

    def ready(self) -> bool:
        return self.runner.ready()

    def binding(self, address: str) -> dict[str, Any]:
        found = self.runner.binding(address)
        return {**found, "settings": {**found["settings"], **self.config.driver}}

    def _check_driver(self) -> None:
        """The core takes no notice of a setting that the driver does not have."""
        if not self.config.driver:
            return
        found = self.runner.binding("127.0.0.1:1")
        module, _, name = found["use"].partition(":")
        known = {item.name for item in settings_defs(getattr(import_module(module), name).Config)}
        for setting_name in self.config.driver:
            if setting_name not in known or setting_name in FIXED:
                raise ValueError(f"driver: {name} takes no {setting_name} here")
