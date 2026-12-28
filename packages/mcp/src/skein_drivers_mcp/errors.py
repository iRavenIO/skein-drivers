"""The errors of a server, with the core's kinds (docs/mcp.md · Errors)."""

from __future__ import annotations

import re
import time
from collections.abc import Mapping
from email.utils import parsedate_to_datetime
from typing import Any

from skein.sdk.driver import DriverError

INTERNAL = -32603
HEADER_MISMATCH = -32020
MISSING_CAPABILITY = -32021
UNSUPPORTED_VERSION = -32022
STATUS = {401: "auth", 403: "auth", 404: "not_found", 408: "timeout", 429: "rate_limit"}
MAX_MESSAGE = 300
# Control characters, and the signs that turn the direction of writing. They can change what a
# terminal shows. Joiners stay, so emoji and the letters of every language stay as they are.
CONTROLS = re.compile("[\\x00-\\x1f\\x7f-\\x9f\\u061c\\u200e\\u200f\\u202a-\\u202e\\u2066-\\u2069]")


class ServerEnded(DriverError):
    """The process of the server is gone."""


def refused(error: Any) -> DriverError:
    """What the server says in the `error` of its answer."""
    found = error if isinstance(error, dict) else {"message": str(error)}
    code = found.get("code")
    data = {"code": code} | ({"data": found["data"]} if "data" in found else {})
    kind = "unavailable" if code == INTERNAL else "invalid_request"
    return DriverError(f"the server refused: {found.get('message', code)}", kind=kind, data=data)


def refused_status(shown: str, status: int, headers: Mapping[str, str], body: Any) -> DriverError:
    """An HTTP status that is no success. `body` is the parsed answer, or its text."""
    error = body.get("error") if isinstance(body, dict) else None
    if isinstance(error, dict):
        found = refused(error)
        text, kind, data = found.message, found.kind, found.data
    else:
        text, kind, data = str(body), "invalid_request", {}
    kind = "unavailable" if status >= 500 else STATUS.get(status, kind)
    wait = _seconds(headers.get("retry-after")) if kind in ("rate_limit", "unavailable") else None
    data = {"status": status, **data}
    return DriverError(
        f"{shown}: status {status}: {text}", kind=kind, data=data, retry_after_s=wait
    )


def _seconds(text: str | None) -> float | None:
    if not text:
        return None
    if text.strip().isdecimal():
        return float(text)
    try:
        return max(0.0, parsedate_to_datetime(text).timestamp() - time.time())
    except (ValueError, OverflowError):
        return None


def short(text: str) -> str:
    """The text on one line, cut to a short length. Mask it first: a cut may divide a secret."""
    line = " ".join(CONTROLS.sub(" ", text).split())
    return line if len(line) <= MAX_MESSAGE else line[:MAX_MESSAGE] + "..."
