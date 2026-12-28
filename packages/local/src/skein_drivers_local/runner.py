"""`Runner`: what loads a model and answers for it (docs/local.md · A runner)."""

from __future__ import annotations

import re
import socket
from abc import ABC, abstractmethod
from typing import Any

# Control characters, and the signs that turn the direction of writing. They can change what a
# terminal shows. Joiners stay, so emoji and the letters of every language stay as they are.
CONTROLS = re.compile("[\\x00-\\x1f\\x7f-\\x9f\\u061c\\u200e\\u200f\\u202a-\\u202e\\u2066-\\u2069]")


def printable(text: str) -> str:
    """The text without control characters. The lines and tabs of a traceback stay."""
    return CONTROLS.sub(lambda found: found[0] if found[0] in "\n\t" else " ", text)


class Runner(ABC):
    """One way to run a model. `ModelServer` makes it with its settings.

    Its module imports nothing heavy at the top: the settings are also checked on a machine that
    only plans a run."""

    def __init__(self, config: Any) -> None:
        self.config = config  # a `ModelServer.Config`

    @classmethod
    @abstractmethod
    def check(cls, config: Any) -> None:
        """Raise `ValueError` for settings that this runner cannot use. No I/O."""

    @property
    @abstractmethod
    def contract(self) -> str:
        """The driver contract that the model serves. It follows from the settings alone."""

    @abstractmethod
    def serve(self) -> None:
        """Load the model and answer on `config.bind` and `config.port` until the job stops."""

    @abstractmethod
    def ready(self) -> bool:
        """Whether the model answers. Asked again and again, from another thread than `serve`."""

    @abstractmethod
    def binding(self, address: str) -> dict[str, Any]:
        """The driver that talks to the model at `<host>:<port>`, with its settings."""

    def refuse_a_taken_port(self) -> None:
        """Raise when another server has the port: it would answer in place of this one."""
        try:
            socket.create_connection((self.config.reach, self.config.port), timeout=2).close()
        except OSError:
            return
        raise RuntimeError(f"port {self.config.port} is in use; set another port")

    def note(self, text: str) -> None:
        """A line in the log of the service: the output of its job goes there."""
        print(printable(text), flush=True)
