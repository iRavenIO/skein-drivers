"""What the log of the HTTP libraries says of a request that a driver sends: the scheme, host and
port of the address. A path, a query and a name can each hold a secret. A request that your own
code sends is logged as before."""

from __future__ import annotations

import contextlib
import logging
from collections.abc import Iterator
from contextvars import ContextVar
from typing import Any

_ADDRESS = ("httpx", "httpx2")  # they log one line of each request, with its address
_PARTS = ("connection", "http11", "http2", "proxy", "socks")  # they log headers, at DEBUG
_ours: ContextVar[bool] = ContextVar("skein_drivers_decide_request", default=False)


class _Short(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        if not _ours.get():
            return True
        given = record.args
        if record.name in _ADDRESS and isinstance(given, tuple) and len(given) == 5:
            url: Any = given[1]
            host = url.netloc.decode("ascii")
            record.args = (given[0], f"{url.scheme}://{host}", *given[2:])
        else:
            record.msg, record.args = "a request of a driver", ()
        return True


for _name in (*_ADDRESS, *(f"httpcore{v}.{part}" for v in ("", "2") for part in _PARTS)):
    logging.getLogger(_name).addFilter(_Short())


@contextlib.contextmanager
def quiet() -> Iterator[None]:
    """Requests in this block are a driver's."""
    token = _ours.set(True)
    try:
        yield
    finally:
        _ours.reset(token)
