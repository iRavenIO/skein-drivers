"""The ways in which a request can fail between a driver and its service, and what the error says
about each. The core keeps the record of a line with `ONCE` after a `timeout` or an `unavailable`,
unless the error has `sent: False`. So a missing one stops a line that could go on, and a wrong
one makes the core do a thing twice."""

from __future__ import annotations

import socket
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from typing import Any

import pytest
from pets import Asked, Reply, service
from skein.sdk.driver import DriverError

Outcome = tuple[str, bool]  # the kind, and whether the error says that nothing was sent

WAYS: dict[str, Outcome] = {
    # The request never left.
    "nobody listens": ("unavailable", True),
    "no secure connection": ("unavailable", True),
    "the proxy refuses": ("unavailable", True),
    # It did, and nobody knows what came of it.
    "no answer in time": ("timeout", False),
    "the connection drops": ("unavailable", False),
    "status 408": ("timeout", False),
    "status 500": ("unavailable", False),
    "status 503": ("unavailable", False),
}


def outcome(call: Callable[[], Any]) -> Outcome:
    """What the error of a call says."""
    with pytest.raises(DriverError) as error:
        call()
    assert error.value.data.get("sent", False) is False
    return error.value.kind, "sent" in error.value.data


@contextmanager
def broken(way: str, monkeypatch: pytest.MonkeyPatch) -> Iterator[dict[str, Any]]:
    """A service that fails in one of the `WAYS`: the settings that lead to it."""
    if way == "nobody listens":
        yield {"base_url": f"http://127.0.0.1:{free_port()}"}
        return

    def answer(asked: Asked) -> Reply:
        if way == "the connection drops":
            raise ConnectionAbortedError
        if way == "no answer in time":
            return Reply(delay=5)
        return Reply(int(way.removeprefix("status ")), '{"message": "no"}')

    with service(answer) as web:
        if way == "no secure connection":  # it speaks no TLS
            yield {"base_url": web.url.replace("http:", "https:")}
        elif way == "the proxy refuses":  # it knows no CONNECT
            for name in ("HTTPS_PROXY", "https_proxy"):
                monkeypatch.setenv(name, web.url)
            for name in ("NO_PROXY", "no_proxy"):
                monkeypatch.delenv(name, raising=False)
            yield {"base_url": "https://service.example"}
        else:
            yield {"base_url": web.url, "timeout": 0.3 if way == "no answer in time" else 10}
        assert bool(web.asked) != WAYS[way][1]


def free_port() -> int:
    with socket.socket() as taken:
        taken.bind(("127.0.0.1", 0))
        port: int = taken.getsockname()[1]
        return port
