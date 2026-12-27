"""The contract: a command that may change something, and one that only reads. No I/O."""

import os
from typing import Any

from skein import Driver, capability
from skein.sdk.driver import DriverError


class Shell(Driver):
    """Run a command that the binding allows."""

    @capability()
    def run(
        self,
        command: str,
        args: list[str],
        cwd: str | None = None,
        stdin: str | None = None,
        timeout: float | None = None,
    ) -> dict[str, Any]:
        """Run a command of `allow_run` and give `code`, `stdout` and `stderr`. It may change
        something, so it is never repeated."""
        raise NotImplementedError

    @capability(read_only=True)
    def read(
        self,
        command: str,
        args: list[str],
        cwd: str | None = None,
        stdin: str | None = None,
        timeout: float | None = None,
    ) -> dict[str, Any]:
        """Run a command of `allow_read` and give `code`, `stdout` and `stderr`. It only reads,
        so it may be repeated."""
        raise NotImplementedError

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        """The arguments are a list of texts: one text would become one argument per letter."""
        args = params["args"]
        if not isinstance(args, list) or not all(isinstance(arg, str) for arg in args):
            text = 'args is a list of texts, for example ["log", "-1"]'
            raise DriverError(text, kind="invalid_request")
        if any("\0" in text for text in [params["command"], *args]):
            raise DriverError("a zero character cannot be in a command", kind="invalid_request")
        try:
            for text in [params["command"], *args]:
                os.fsencode(text)
            (params["stdin"] or "").encode()
        except UnicodeEncodeError:  # its text would show a part of the argument
            text = "the command, args or stdin hold a character that cannot be written as UTF-8"
            raise DriverError(text, kind="invalid_request") from None
        if params["timeout"] is not None and params["timeout"] <= 0:
            raise DriverError("timeout is above 0", kind="invalid_request")
