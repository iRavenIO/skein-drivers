"""The protocol: which version a server speaks, its tools, and a call of one (docs/mcp.md ·
Versions of the protocol)."""

from __future__ import annotations

import contextlib
import itertools
from collections.abc import Callable, Iterator, Mapping
from typing import Any

from skein.sdk.driver import DriverError

from skein_drivers_mcp.errors import (
    HEADER_MISMATCH,
    MISSING_CAPABILITY,
    UNSUPPORTED_VERSION,
    ServerEnded,
    refused,
)
from skein_drivers_mcp.headers import Path, encoded, mirrored, values_at
from skein_drivers_mcp.transport import Message, Transport

NAME, VERSION = "skein-drivers-mcp", "0.1.0"
MODERN = "2026-07-28"
OLDER = ("2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05")  # they begin with a handshake
PROBE_S = 5.0  # how long a process may say nothing before the handshake is tried
CANCEL_S = 2.0
MAX_PAGES = 1000
META = "io.modelcontextprotocol/"


class Client:
    """One conversation with one server. It connects at the first request."""

    def __init__(
        self, transport: Transport, timeout: float, warn: Callable[[str], None] = lambda text: None
    ) -> None:
        self.version = ""  # empty: not connected
        self._transport = transport
        self._timeout = timeout
        self._warn = warn
        self._older = ""  # what an older server speaks; it is not asked a second time
        self._ids = itertools.count(1)
        self._tools: list[dict[str, Any]] | None = None
        self._mirrors: dict[str, dict[Path, str]] = {}
        self._left_out: dict[str, str] = {}

    # ---- the tools ------------------------------------------------------------------------

    def tools(self, fresh: bool = True) -> list[dict[str, Any]]:
        if fresh or self._tools is None:
            self._tools = self._listed()
        return self._tools

    def call(self, tool: str, arguments: dict[str, Any], read_only: bool) -> dict[str, Any]:
        """The result of a tool. With `read_only`, any tool without the mark is refused."""
        try:
            return self._called(tool, arguments, read_only)
        except DriverError as error:
            if error.data.get("code") != HEADER_MISMATCH or not self._mirrors_arguments:
                raise
        # The tool changed since its list was read. The server refused before it did anything.
        with _nothing_sent():
            self.tools()
        return self._called(tool, arguments, read_only)

    def _called(self, tool: str, arguments: dict[str, Any], read_only: bool) -> dict[str, Any]:
        with _nothing_sent():
            if read_only and not self._is_read_only(tool):
                text = f"the server does not mark a tool {tool} as read-only: use call"
                raise DriverError(text, kind="invalid_request")
            headers = self._mirrored(tool, arguments)
        return self._request("tools/call", {"name": tool, "arguments": arguments}, headers)

    def _is_read_only(self, tool: str) -> bool:
        """Whether the server marks the tool as read-only, with exactly `true`."""
        found = [item for item in self.tools(fresh=False) if item["name"] == tool]
        marks = [item.get("annotations") for item in found]
        return bool(found) and all(
            isinstance(mark, dict) and mark.get("readOnlyHint") is True for mark in marks
        )

    @property
    def _mirrors_arguments(self) -> bool:
        return self._transport.http and self.version == MODERN

    def _mirrored(self, tool: str, arguments: dict[str, Any]) -> dict[str, str]:
        """The headers that repeat arguments of this call."""
        self._connect()
        if not self._mirrors_arguments:
            return {}
        self.tools(fresh=False)
        if tool in self._left_out:
            text = f"the tool {tool} cannot be used: {self._left_out[tool]}"
            raise DriverError(text, kind="invalid_request")
        try:
            return values_at(self._mirrors.get(tool, {}), arguments)
        except ValueError as error:
            raise DriverError(f"the tool {tool}: {error}", kind="invalid_request") from None

    def _listed(self) -> list[dict[str, Any]]:
        found: list[dict[str, Any]] = []
        params: dict[str, Any] = {}
        seen: set[str] = set()
        while True:
            page = self._request("tools/list", params)
            tools = page.get("tools")
            if not isinstance(tools, list):
                raise DriverError("the server gave no list of tools", kind="unavailable")
            found += [t for t in tools if isinstance(t, dict) and isinstance(t.get("name"), str)]
            cursor = page.get("nextCursor")
            if cursor is None:
                break
            if not isinstance(cursor, str) or cursor in seen or len(seen) >= MAX_PAGES:
                raise DriverError("the list of tools does not end", kind="unavailable")
            seen.add(cursor)
            params = {"cursor": cursor}
        self._mirrors, self._left_out = {}, {}
        if not self._mirrors_arguments:
            return found
        for tool in found:
            try:
                self._mirrors[tool["name"]] = mirrored(tool.get("inputSchema"))
            except (ValueError, RecursionError) as error:
                self._left_out[tool["name"]] = str(error)
                self._warn(f"the tool {tool['name']} is left out: {error}")
        return [tool for tool in found if tool["name"] not in self._left_out]

    # ---- one request ----------------------------------------------------------------------

    def _request(
        self, method: str, params: dict[str, Any], headers: Mapping[str, str] | None = None
    ) -> dict[str, Any]:
        self._connect()
        try:
            return self._sent(method, params, headers or {})
        except ServerEnded:
            self.version = ""
            raise
        except DriverError as error:
            if error.data.get("status") != 404 or not self._transport.reset():
                raise
        # An older server forgot the session. It refused before it did anything.
        self.version = ""
        self._connect()
        return self._sent(method, params, headers or {})

    def _sent(
        self, method: str, params: dict[str, Any], headers: Mapping[str, str]
    ) -> dict[str, Any]:
        message = self._message(method, params, self.version)
        sent = {**self._headers(method, params), **headers}
        reply = None if self.version == MODERN else _reply
        number = message["id"]
        try:
            answer = self._transport.exchange(
                message, sent, self._timeout, lambda found: _answers(found, number), reply
            )
        except DriverError as error:
            # Over HTTP the new protocol takes the end of the connection for it.
            if error.kind == "timeout" and not (self._transport.http and self.version == MODERN):
                note = _note("notifications/cancelled", {"requestId": number})
                with contextlib.suppress(DriverError):
                    self._transport.notify(note, self._headers(note["method"]), CANCEL_S)
            raise
        return _result(answer)

    def _message(self, method: str, params: dict[str, Any], version: str) -> Message:
        if version == MODERN:
            meta = {
                f"{META}protocolVersion": version,
                f"{META}clientInfo": {"name": NAME, "version": VERSION},
                f"{META}clientCapabilities": {},
            }
            params = {**params, "_meta": meta}
        return {"jsonrpc": "2.0", "id": next(self._ids), "method": method, "params": params}

    def _headers(
        self, method: str, params: Mapping[str, Any] | None = None, version: str = ""
    ) -> dict[str, str]:
        version = version or self.version
        found = {"MCP-Protocol-Version": version}
        if version == MODERN:
            found["Mcp-Method"] = method
            if method == "tools/call" and params:
                found["Mcp-Name"] = encoded(params["name"])
        return found

    # ---- the version ----------------------------------------------------------------------

    def _connect(self) -> None:
        if self.version:
            return
        with _nothing_sent():
            if self._older:
                self._handshake(self._older)
                return
            probe = self._message("server/discover", {}, MODERN)
            number = probe["id"]
            waits = self._timeout if self._transport.http else min(PROBE_S, self._timeout)
            late = None
            try:
                answer = self._transport.exchange(
                    probe,
                    self._headers("server/discover", version=MODERN),
                    waits,
                    lambda found: _answers(found, number),
                    None,
                )
                versions = _versions(answer)
            except DriverError as error:
                if not self._is_older(error):
                    raise
                versions = _supported(error)
                late = number if error.kind == "timeout" else None
            if versions is None:
                self._handshake(OLDER[0], late)
            else:
                self._choose(versions)

    def _is_older(self, error: DriverError) -> bool:
        """Whether an answer to `server/discover` can come from a server that does not know it.
        A process may also say nothing, or end."""
        code, status = error.data.get("code"), error.data.get("status", 0)
        if code in (HEADER_MISMATCH, MISSING_CAPABILITY) or status >= 500:
            return False
        if not self._transport.http:
            return isinstance(error, ServerEnded) or error.kind == "timeout"
        return error.kind not in ("auth", "rate_limit") and status >= 400

    def _choose(self, versions: list[Any]) -> None:
        if MODERN in versions:
            self.version = MODERN
            return
        older = next((version for version in OLDER if version in versions), None)
        if older is None:
            raise _no_common(", ".join(map(str, versions)))
        self._handshake(older)

    def _handshake(self, version: str, late: int | None = None) -> None:
        """`initialize`, for a server of an older version. `late` is the number of the question
        that a slow process has not answered yet: when a new server answers it after all, no
        handshake is needed."""
        self._transport.reset()
        params = {
            "protocolVersion": version,
            "capabilities": {},
            "clientInfo": {"name": NAME, "version": VERSION},
        }
        message = self._message("initialize", params, "")

        def accept(found: Message) -> bool:
            if late is not None and found.get("id") == late:
                return _versions(found) is not None
            return _answers(found, message["id"])

        answer = self._transport.exchange(message, {}, self._timeout, accept, _reply)
        if late is not None and answer.get("id") == late:
            self._choose(_versions(answer) or [])
            return
        chosen = _result(answer).get("protocolVersion")
        if chosen not in OLDER:
            raise _no_common(str(chosen))
        self.version = self._older = chosen
        note = _note("notifications/initialized")
        try:
            self._transport.notify(note, self._headers(note["method"]), self._timeout)
        except DriverError:
            self.version = ""
            raise


@contextlib.contextmanager
def _nothing_sent() -> Iterator[None]:
    """An error in here came before the call of the tool."""
    try:
        yield
    except DriverError as error:
        error.data.setdefault("sent", False)
        raise


def _note(method: str, params: dict[str, Any] | None = None) -> Message:
    return {"jsonrpc": "2.0", "method": method, **({"params": params} if params else {})}


def _reply(message: Message) -> Message:
    """The answer to a request of an older server. This client offers it nothing."""
    base = {"jsonrpc": "2.0", "id": message["id"]}
    if message["method"] == "ping":
        return {**base, "result": {}}
    return {**base, "error": {"code": -32601, "message": "Method not found"}}


def _answers(message: Message, number: int) -> bool:
    """Whether this is the answer to a request. An error may have no number, when the server
    could not read the request."""
    return message.get("id") == number or ("error" in message and message.get("id") is None)


def _result(answer: Message) -> dict[str, Any]:
    if "error" in answer:
        raise refused(answer["error"])
    result = answer.get("result")
    if not isinstance(result, dict):
        raise DriverError("the answer of the server has no result", kind="unavailable")
    kind = result.get("resultType", "complete")
    if kind == "input_required":
        text = "the server wants more input from a person, and a step has nobody to ask"
        raise DriverError(text, kind="invalid_request")
    if kind != "complete":
        text = f"the server gave a result of an unknown type: {kind}"
        raise DriverError(text, kind="unavailable")
    return result


def _versions(answer: Message) -> list[Any] | None:
    """The versions that a new server names in its answer to `server/discover`, or None."""
    if "error" in answer:
        return _supported(refused(answer["error"]))
    result = answer.get("result")
    found = result.get("supportedVersions") if isinstance(result, dict) else None
    return found if isinstance(found, list) else None


def _supported(error: DriverError) -> list[Any] | None:
    data = error.data.get("data")
    if error.data.get("code") != UNSUPPORTED_VERSION or not isinstance(data, dict):
        return None
    found = data.get("supported")
    return found if isinstance(found, list) else []


def _no_common(versions: str) -> DriverError:
    text = f"the server speaks {versions or 'no version it names'}; this driver speaks "
    return DriverError(text + ", ".join((MODERN, *OLDER)), kind="invalid_request")
