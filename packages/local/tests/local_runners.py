"""A model server with a runner made for the tests. The job of a service runs in a process of its
own, so this is a module that the process can import (`pythonpath` in the root pyproject.toml)."""

from __future__ import annotations

import os
from typing import Any

from skein.testing.services import EchoService

from skein_drivers_local import ModelServer, Runner


class EchoRunner(Runner):
    """Serves the driver contract of the core's own test service."""

    def __init__(self, config: Any) -> None:
        super().__init__(config)
        self.service = EchoService()
        settings: Any = EchoService.Config
        self.service.config = settings(port=config.port)

    @classmethod
    def check(cls, config: Any) -> None:
        if config.model == "unknown":
            raise ValueError("the runner echo has no model unknown")

    @property
    def contract(self) -> str:
        return self.service.contract

    def serve(self) -> None:
        self.note(f"process {os.getpid()} serves {self.config.model}")
        self.service.serve()

    def ready(self) -> bool:
        return self.service.ready()

    def binding(self, address: str) -> dict[str, Any]:
        return self.service.binding(address)


class EchoServer(ModelServer):
    class Config(ModelServer.Config):
        RUNNERS = {"echo": ("nowhere", "local_runners:EchoRunner")}

    config: Config
