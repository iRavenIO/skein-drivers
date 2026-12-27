"""A server with an address: streamable HTTP, one POST for each message."""

from __future__ import annotations

import codecs
import contextlib
import io
import json
import logging
import re
import threading
import time
from collections.abc import Callable, Iterator, Mapping
from typing import Any

import httpx2 as httpx
from skein.sdk.driver import DriverError

from skein_drivers_mcp.errors import refused_status
from skein_drivers_mcp.transport import Message, messages

SESSION = "Mcp-Session-Id"
CLOSE_S = 2.0
MAX_REFUSAL = 100_000  # bytes read of an answer that is no success
_quiet = threading.local()  # set while a request to the server is made


class _NoAddress(logging.Filter):
    """The libraries of HTTP log the address of a request and the headers of an answer, and the
    address of a server can hold a key."""

    def filter(self, record: logging.LogRecord) -> bool:
        if getattr(_quiet, "on", False):
            record.msg, record.args = "a request to the MCP server", ()
        return True


for _name in ("httpx2", "connection", "http11", "http2", "proxy", "socks"):
    _full = _name if _name == "httpx2" else f"httpcore2.{_name}"
    logging.getLogger(_full).addFilter(_NoAddress())


@contextlib.contextmanager
def _unlogged() -> Iterator[None]:
    before = getattr(_quiet, "on", False)  # an answer to the server goes out inside a request
    _quiet.on = True
    try:
        yield
    finally:
        _quiet.on = before


class HttpTransport:
    http = True

    def __init__(
        self, url: str, headers: Mapping[str, str], user_agent: str, max_answer_mb: int = 64
    ) -> None:
        self._max_mb = max_answer_mb
        self._url = url
        self._shown = url.partition("?")[0]  # a query may hold a key
        self._own = {**headers, "User-Agent": user_agent}
        self._client = httpx.Client(follow_redirects=False)
        self._session: dict[str, str] = {}  # of an older server
        self._version = ""

    def exchange(
        self,
        message: Message,
        headers: Mapping[str, str],
        timeout: float,
        accept: Callable[[Message], bool],
        reply: Callable[[Message], Message] | None,
    ) -> Message:
        with self._posted(message, headers, timeout) as (response, chunks):
            for found in _received(response, chunks):
                if "method" in found:
                    if reply is not None and "id" in found:
                        # It is no part of the call: when it fails, the server says so there.
                        with contextlib.suppress(DriverError):
                            self.notify(reply(found), headers, timeout)
                elif accept(found):
                    name = response.headers.get(SESSION)
                    if name and message.get("method") == "initialize":
                        self._session = {SESSION: name}
                    return found
        text = f"{self._shown}: the answer ended without a result"
        raise DriverError(text, kind="unavailable", data={"status": response.status_code})

    def notify(self, message: Message, headers: Mapping[str, str], timeout: float) -> None:
        with self._posted(message, headers, timeout):
            pass

    def reset(self) -> bool:
        there, self._session = bool(self._session), {}
        return there

    def close(self) -> None:
        with _unlogged(), contextlib.closing(self._client), contextlib.suppress(httpx.HTTPError):
            if self._session:
                version = {"MCP-Protocol-Version": self._version} if self._version else {}
                headers = {**self._own, **version, **self._session}
                self._client.delete(self._url, headers=headers, timeout=CLOSE_S)

    @contextlib.contextmanager
    def _posted(
        self, message: Message, headers: Mapping[str, str], timeout: float
    ) -> Iterator[tuple[httpx.Response, Iterator[bytes]]]:
        end = time.monotonic() + timeout
        self._version = headers.get("MCP-Protocol-Version", "")
        sent = {
            **self._own,
            **self._session,
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            **headers,
        }
        body = json.dumps(message, allow_nan=False).encode()
        try:
            with (
                _unlogged(),
                self._client.stream(
                    "POST", self._url, content=body, headers=sent, timeout=timeout
                ) as response,
            ):
                chunks = _until(response.iter_bytes(), end)
                if response.status_code >= 300:
                    raise self._refused(response, chunks)
                yield response, self._within(chunks)
        except (httpx.ConnectError, httpx.ConnectTimeout, httpx.ProxyError) as error:
            text = f"{self._shown}: cannot connect: {error}"
            raise DriverError(text, kind="unavailable", data={"sent": False}) from None
        except (httpx.TimeoutException, TimeoutError):
            text = f"{self._shown}: no answer in {timeout:g} s"
            raise DriverError(text, kind="timeout") from None
        except httpx.HTTPError as error:
            text = f"{self._shown}: the connection failed: {error}"
            raise DriverError(text, kind="unavailable") from None

    def _within(self, chunks: Iterator[bytes]) -> Iterator[bytes]:
        """The parts of an answer, as far as `max_answer_mb`."""
        size = 0
        for chunk in chunks:
            size += len(chunk)
            if size > self._max_mb << 20:
                text = f"{self._shown}: the answer is above max_answer_mb ({self._max_mb} MB)"
                raise DriverError(f"{text}: raise that setting", kind="invalid_request")
            yield chunk

    def _refused(self, response: httpx.Response, chunks: Iterator[bytes]) -> DriverError:
        raw = b""
        for chunk in chunks:
            raw += chunk
            if len(raw) > MAX_REFUSAL:
                break
        body: Any = next(iter(messages(raw)), raw.decode(errors="replace"))
        if place := response.headers.get("location"):
            there = re.split(r"[?#]", place, maxsplit=1)[0]
            body = f"it is at {re.sub('(?<=//)[^/]*@', '', there)}"  # no name, no password
        return refused_status(self._shown, response.status_code, response.headers, body)


def _until(chunks: Iterator[bytes], end: float) -> Iterator[bytes]:
    """The parts of an answer. A server that sends a little again and again is stopped too."""
    for chunk in chunks:
        if time.monotonic() > end:
            raise TimeoutError
        yield chunk


def _received(response: httpx.Response, chunks: Iterator[bytes]) -> Iterator[Message]:
    """The messages of an answer: one JSON text, or a stream of events."""
    kind = response.headers.get("content-type", "").partition(";")[0].strip().lower()
    if kind != "text/event-stream":
        yield from messages(b"".join(chunks))
        return
    data: list[str] = []
    for line in _lines(chunks):
        if line.startswith("data:"):
            data.append(line[5:].removeprefix(" "))
        elif not line and data:
            yield from messages("\n".join(data))
            data = []
    yield from messages("\n".join(data))


def _lines(chunks: Iterator[bytes]) -> Iterator[str]:
    """The lines of a stream, whichever of the three line ends it uses."""
    decoder = io.IncrementalNewlineDecoder(
        codecs.getincrementaldecoder("utf-8")("replace"), translate=True
    )
    parts: list[str] = []
    for chunk in chunks:
        first, *others = decoder.decode(chunk).split("\n")
        parts.append(first)
        for other in others:
            yield "".join(parts)
            parts = [other]
    yield "".join(parts)
