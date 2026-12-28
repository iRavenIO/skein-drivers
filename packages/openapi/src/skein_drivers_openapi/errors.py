"""The errors of a request, with the core's kinds (docs/openapi.md · Errors)."""

from __future__ import annotations

import json
import os.path
import re
import time
from collections.abc import Callable, Mapping
from datetime import datetime
from email.utils import parsedate_to_datetime
from typing import Any

from skein.sdk.driver import DriverError

KINDS = {401: "auth", 403: "auth", 404: "not_found", 408: "timeout", 429: "rate_limit"}
RESETS = ("x-ratelimit-reset", "ratelimit-reset")
REMAINING = ("x-ratelimit-remaining", "ratelimit-remaining")
EPOCH = 1_000_000_000  # a reset above this is a time, below it a number of seconds
MAX_CLEANED = 4000  # characters of a text that are looked at for a message
# A long text is cut at one of these. None of them stands in an address; `<` and `>` can.
ENDS = " \t\n\"'"
# Control characters, and the signs that turn the direction of writing. They can change what a
# terminal shows. Joiners stay, so emoji and the letters of every language stay as they are.
CONTROLS = re.compile("[\\x00-\\x1f\\x7f-\\x9f\\u061c\\u200e\\u200f\\u202a-\\u202e\\u2066-\\u2069]")


# `Driver.excerpt`: one line of a text without secrets, of at most so many characters.
Excerpt = Callable[[str, int], str]


def unsent(text: str, kind: str = "invalid_request") -> DriverError:
    """An error that came before the request: nothing went out, so nothing can have happened. The
    core needs to know, for a line with `ONCE`."""
    return DriverError(text, kind=kind, data={"sent": False})


def kind_of(status: int, headers: Mapping[str, str]) -> str:
    """The kind of a status. A 403 is a rate limit when its headers say so."""
    if status == 403 and (
        "retry-after" in headers or any(headers.get(name) == "0" for name in REMAINING)
    ):
        return "rate_limit"
    return "unavailable" if status >= 500 else KINDS.get(status, "invalid_request")


def wait_of(kind: str, headers: Mapping[str, str]) -> float | None:
    """The seconds the service asks to wait, or None."""
    found = _seconds(headers.get("retry-after"))
    if found is None and kind == "rate_limit":
        waits = (_seconds(headers.get(name)) for name in RESETS)
        found = next((wait for wait in waits if wait is not None), None)
    return found


def _seconds(text: str | None) -> float | None:
    if not text:
        return None
    if text.strip().isdecimal():
        number = float(text)
        return max(0.0, number - time.time()) if number > EPOCH else number
    for read in (parsedate_to_datetime, datetime.fromisoformat):
        try:
            return max(0.0, read(text).timestamp() - time.time())
        except (ValueError, OverflowError):
            continue
    return None


def message_of(data: Any) -> str:
    """What the service says about an error, from the names that most services use."""
    found = data
    if isinstance(data, dict):
        for name in ("message", "error_description", "errorMessages", "detail", "error", "errors"):
            if data.get(name):
                found = data[name]
                break
    if isinstance(found, dict) and isinstance(found.get("message"), str):
        found = found["message"]
    if isinstance(found, list) and found and all(isinstance(item, str) for item in found):
        found = "; ".join(found) if found is not data else found
    return found if isinstance(found, str) else json.dumps(found, ensure_ascii=False, default=str)


# The name and password of an address, and the query and fragment of an address or a path.
USERINFO = re.compile(r"(?<=//)[^/\s?#'\"]*@")
QUERY = re.compile(
    r"((?://|(?<![\w.])/)[^\s?#'\"<>]*)[?#][^\s'\"<>]*?(?=[:.,;)\]]*(?:[\s'\"<>]|$))"
)


def bare(address: str) -> str:
    """One address without its name, password, query and fragment: any of them may be secret."""
    return USERINFO.sub("", re.split(r"[?#]", address, maxsplit=1)[0])


def without_secrets(text: str, excerpt: Excerpt) -> str:
    """The start of `text` without the secrets that `excerpt` knows, and with every address and
    path in it made `bare`. All of a long answer would take the patterns minutes."""
    return _bared(_start(text, excerpt))


def with_answer(before: str, answer: str, excerpt: Excerpt) -> str:
    """`before`, which says what was asked, and the service's `answer`, without secrets. A long
    one is cut as `without_secrets` cuts, and the text says so: no part of a word that the cut
    would divide is shown."""
    shown = _start(before + answer, excerpt)
    if len(before) + len(answer) <= MAX_CLEANED:
        return _bared(shown)
    asked = excerpt(before, MAX_CLEANED)
    if shown[len(asked) :].strip(ENDS):
        return f"{_bared(shown).rstrip()} ..."
    note = f"(an answer of {len(answer)} characters without a space to cut it at, not shown)"
    return f"{_bared(shown[: len(asked)]).rstrip()} {note}"


def _start(text: str, excerpt: Excerpt) -> str:
    """The first MAX_CLEANED characters of `text` on one line, without a part of a secret. The cut
    may divide a secret or an address, so it is made before a word. A secret of several words
    can still be divided. Then the start alone shows what the whole text hides, and only what
    both show is taken."""
    whole = excerpt(text, MAX_CLEANED)
    if len(text) <= MAX_CLEANED:
        return whole
    end = max(text.rfind(char, 0, MAX_CLEANED) for char in ENDS)
    start = excerpt(text[: end if end > 0 else MAX_CLEANED], MAX_CLEANED)
    return os.path.commonprefix([whole, start])


def _bared(text: str) -> str:
    return QUERY.sub(r"\1", USERINFO.sub("", text))


def one_line(text: str) -> str:
    """The text on one line, without control characters. Mask it first."""
    return " ".join(CONTROLS.sub(" ", text).split())
