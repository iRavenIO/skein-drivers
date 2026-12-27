"""What the log of the HTTP libraries says of a request that a driver sends: the address without
its query, name and password, and with the secrets of its path masked. A request that your own
code sends is logged as before."""

from __future__ import annotations

import contextlib
import logging
from collections.abc import Callable, Iterator
from contextvars import ContextVar

_ADDRESS = ("httpx", "httpx2")  # they log one line of each request, with its address
_PARTS = ("connection", "http11", "http2", "proxy", "socks")  # they log headers, at DEBUG
Shown = Callable[[object], str]  # what the log says of an address
_ours: ContextVar[Shown | None] = ContextVar("skein_drivers_openapi_request", default=None)


def host_of(url: object) -> str:
    """The scheme, host and port: all that is shown of an address nobody knows the secrets of."""
    netloc = url.netloc.decode("ascii")  # type: ignore[attr-defined]
    return f"{url.scheme}://{netloc}"  # type: ignore[attr-defined]


class _Short(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        if (shown := _ours.get()) is None:
            return True
        given = record.args
        if record.name in _ADDRESS and isinstance(given, tuple) and len(given) == 5:
            method, url, *rest = given
            record.args = (method, shown(url), *rest)
        else:
            record.msg, record.args = "a request of a driver", ()
        return True


for _name in (*_ADDRESS, *(f"httpcore{v}.{part}" for v in ("", "2") for part in _PARTS)):
    logging.getLogger(_name).addFilter(_Short())


@contextlib.contextmanager
def quiet(shown: Shown | None = None) -> Iterator[None]:
    """Requests in this block are a driver's. Without `shown`, a block around this one keeps
    its own, and else only the host is shown."""
    token = _ours.set(shown or _ours.get() or host_of)
    try:
        yield
    finally:
        _ours.reset(token)
