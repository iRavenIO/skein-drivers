"""`McpClient`: a server that is started as a process, or one with an address (docs/mcp.md)."""

from __future__ import annotations

import os
import re
import threading
import weakref
from collections.abc import Callable
from pathlib import Path
from typing import Any, TypeVar
from urllib.parse import urlsplit

from skein import Settings, setting
from skein.sdk.driver import Driver, DriverError

from skein_drivers_mcp.client import NAME, VERSION, Client
from skein_drivers_mcp.contract import Mcp
from skein_drivers_mcp.headers import parsed
from skein_drivers_mcp.http import HttpTransport
from skein_drivers_mcp.masking import masker
from skein_drivers_mcp.stdio import StdioTransport
from skein_drivers_mcp.transport import Transport

COMMAND = re.compile(r"(?!\.{1,2}$)[\w.+-]+|/[^\0]+")
VARIABLE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*(:secret)?")

T = TypeVar("T")


class McpClient(Mcp):
    """Talks to a server over stdio or over streamable HTTP."""

    class Config(Settings):
        command: str = setting(
            "", doc="The command that starts the server: a name or an absolute path."
        )
        args: list[str] = setting([], doc="The arguments of the command.")
        url: str = setting("", doc="The address of a server over HTTP, in place of `command`.")
        env: list[str] = setting(
            [],
            variables=True,
            doc="The variables the command gets, by name; NAME:secret is masked in the answers.",
        )
        headers: str | None = setting(
            None,
            secret=True,
            doc="Headers for a server with a `url`, one on each line: Authorization: Bearer "
            "<token>.",
        )
        timeout: float = setting(60.0, doc="Seconds to wait for one answer of the server.")
        max_answer_mb: int = setting(
            64,
            doc="An answer over HTTP above this many MB is refused, so that it does not fill "
            "the memory.",
        )

        def __post_init__(self) -> None:
            if bool(self.command) == bool(self.url):
                raise ValueError("a binding has either command or url")
            if self.url:
                if self.args or self.env:
                    raise ValueError("args and env are for a server with a command")
                _check_url(self.url)
            elif not COMMAND.fullmatch(self.command):
                raise ValueError(
                    "command is the name of a command or an absolute path; its arguments are "
                    "in args"
                )
            if self.headers is not None:
                if not self.url:
                    raise ValueError("headers are for a server with a url")
                parsed(self.headers)
            for entry in self.env:
                if not VARIABLE.fullmatch(entry):
                    raise ValueError(f"env holds {entry!r}: an entry is NAME or NAME:secret")
            if self.timeout <= 0:
                raise ValueError("timeout is above 0")
            if self.max_answer_mb < 1:
                raise ValueError("max_answer_mb is 1 or more")

    config: Config
    _client: Client | None = None
    _mask: Callable[[Any], Any] = staticmethod(lambda value: value)

    def __init__(self) -> None:
        self._lock = threading.RLock()  # one conversation, one question at a time

    def tools(self) -> list[dict[str, Any]]:
        return self._ask(lambda client: client.tools())

    def call_read(self, tool: str, arguments: dict[str, Any] | None = None) -> dict[str, Any]:
        return self._called(tool, arguments, read_only=True)

    def call(self, tool: str, arguments: dict[str, Any] | None = None) -> dict[str, Any]:
        return self._called(tool, arguments, read_only=False)

    def _called(
        self, tool: str, arguments: dict[str, Any] | None, read_only: bool
    ) -> dict[str, Any]:
        """The result of a tool as data. A failure of the tool itself is an error."""
        self.usage(tool=tool)
        result = self._ask(lambda client: client.call(tool, arguments or {}, read_only))
        content = result.get("content")
        blocks = content if isinstance(content, list) else []
        texts = [block.get("text") for block in blocks if isinstance(block, dict)]
        text = "\n".join(item for item in texts if isinstance(item, str))
        found = {"text": text, "data": result.get("structuredContent"), "content": blocks}
        if result.get("isError"):
            said = text or "it does not say why"
            raise DriverError(
                self.excerpt(f"the tool {tool} failed: {said}"), kind="invalid_request", data=found
            )
        return found

    def _ask(self, question: Callable[[Client], T]) -> T:
        """An answer without the secrets of the binding, or an error without them."""
        with self._lock:
            try:
                if self._client is None:
                    self._client = self._connected()
                found = question(self._client)
                self.usage(protocol=self._client.version)
            except DriverError as error:
                raise DriverError(
                    self.excerpt(error.message),
                    kind=error.kind,
                    data=self._mask(error.data),
                    retry_after_s=error.retry_after_s,
                ) from None
            clean: T = self._mask(found)
            return clean

    def _connected(self) -> Client:
        transport = self._transport()
        # The process lives as long as this object, which the core makes for one job.
        weakref.finalize(self, transport.close)
        log = self.log
        return Client(
            transport,
            self.config.timeout,
            lambda text: None if log is None else log.warning(self._warning(text)),
        )

    def _warning(self, text: str) -> str:
        """A warning that repeats the server: masked, on one line, and no `%` format."""
        return self.excerpt(text).replace("%", "%%")

    def _hide(self, secrets: list[str]) -> None:
        """Take `secrets` out of the answers, and tell the core, for the errors."""
        self._mask = masker(secrets)
        for value in filter(None, secrets):
            self.secret(value)

    def _transport(self) -> Transport:
        config = self.config
        if config.url:
            headers = {} if config.headers is None else parsed(config.headers)
            values = list(headers.values())
            # `Bearer <token>`: the token alone is a secret too.
            self._hide([*values, *(value.partition(" ")[2] for value in values)])
            agent = f"{NAME}/{VERSION}"
            return HttpTransport(config.url, headers, agent, config.max_answer_mb)
        environment: dict[str, str] = {}
        secrets = []
        for entry in config.env:
            name, _, secret = entry.partition(":")
            if name not in os.environ:
                # A run never gets here: the core looks before it starts.
                text = f"env lists {name}, which is not set in this process"
                raise DriverError(text, kind="invalid_request", data={"sent": False})
            environment[name] = os.environ[name]
            if secret:
                secrets.append(environment[name])
        self._hide(secrets)
        folder = self.project_root or Path.cwd()
        return StdioTransport(config.command, config.args, folder, environment, _tail_of(self))


def _tail_of(driver: Driver) -> Callable[[str], str]:
    """Makes one line of a text without its secrets, and does not shorten it. The transport keeps
    this function, and must not keep the driver: the process ends when the driver goes."""
    kept = weakref.ref(driver)

    def tail(text: str) -> str:
        alive = kept()
        return "" if alive is None else alive.excerpt(text, len(text))

    return tail


def _check_url(url: str) -> None:
    try:
        parts = urlsplit(url)
        good = parts.scheme in ("http", "https") and parts.hostname and parts.port != 0
    except ValueError:
        good = False
    if not good or "@" in parts.netloc or parts.fragment or not url.isprintable() or " " in url:
        raise ValueError("url is an http or https address, without a name, a password or #")
