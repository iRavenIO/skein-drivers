"""The contract: what a queue of messages can do, and the rules that all products share. No I/O,
no dependency."""

from __future__ import annotations

import math
from collections.abc import Collection, Mapping
from dataclasses import dataclass
from typing import Any

from skein import Driver, capability
from skein.sdk.driver import DriverError


@dataclass(frozen=True)
class Message:
    """A message that was received."""

    id: str
    body: str | bytes  # bytes when it is not UTF-8
    headers: dict[str, str]
    key: str | None
    time: str | None  # ISO 8601, when the product tells it
    redelivered: bool
    receipt: str  # confirms this delivery with `ack`


@dataclass(frozen=True)
class Outgoing:
    """A message to send, as `outgoing` reads it."""

    body: str | bytes
    headers: dict[str, str]
    key: str | None


class Queue(Driver):
    """Send messages to a queue, take those that are there, and confirm them."""

    _keys_sent = 0

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        name = "to" if capability == "send" else "source"
        if not isinstance(params[name], str) or not params[name]:
            raise refuse(f"{name} is the name of a queue, not {params[name]!r}")
        if capability == "send":
            if not isinstance(params["messages"], list):
                raise refuse("messages is a list, also for one message")
            for message in params["messages"]:
                outgoing(message)
        elif capability == "receive":
            limit, wait = params["limit"], params["wait"]
            if isinstance(limit, bool) or not isinstance(limit, int) or limit < 1:
                raise refuse(f"limit is a whole number of 1 or more, not {limit!r}")
            if isinstance(wait, bool) or not isinstance(wait, int | float) or not _seconds(wait):
                raise refuse(f"wait is a number of seconds of 0 or more, not {wait!r}")
        else:
            receipts = params["receipts"]
            if not isinstance(receipts, list) or not all(
                isinstance(item, str) and item for item in receipts
            ):
                raise refuse("receipts is a list of the receipts of the messages")

    @capability()
    def send(self, to: str, messages: list[Any]) -> list[str]:
        """Send the messages to a queue or topic that is there. A message is a text, bytes, or a
        dict with `body` and, if wanted, `headers` and `key`. Gives the ids of the server."""
        raise NotImplementedError

    @capability()
    def receive(self, source: str, limit: int = 10, wait: float = 0) -> list[Message]:
        """Take at most `limit` messages that are there, and wait up to `wait` seconds for one.
        Others do not see them for a time. They come again unless `ack` confirms them."""
        raise NotImplementedError

    @capability(idempotent=True)
    def ack(self, source: str, receipts: list[str]) -> None:
        """Confirm messages by their receipts, so that they do not come again. Do it in the
        same step as `receive`. When some receipts are old, the others are confirmed, and the
        error names the old ones in `data.old`."""
        raise NotImplementedError

    def message_key(self) -> str | None:
        """For an implementation whose product knows a key against a second message: the key of
        the next message of the step, or None without `ONCE`."""
        if not self.once_key:
            return None
        self._keys_sent += 1
        number = f"-{self._keys_sent}" if self._keys_sent > 1 else ""
        return f"{self.once_key}{number}"


def refuse(message: str) -> DriverError:
    """A call that the driver refuses before it sends anything."""
    return DriverError(message, kind="invalid_request", data={"sent": False})


def outgoing(message: Any) -> Outgoing:
    """The parts of a message to send, or why it is none."""
    if isinstance(message, str | bytes):
        return Outgoing(message, {}, None)
    if not isinstance(message, Mapping):
        raise refuse(f"a message is a text, bytes or a dict, not {type(message).__name__}")
    unknown = [str(name) for name in message if name not in ("body", "headers", "key")]
    if unknown:
        raise refuse(f"a message has body, headers and key; unknown: {', '.join(unknown)}")
    if "body" not in message:
        raise refuse("a message as a dict has no body")
    body, headers, key = message["body"], message.get("headers") or {}, message.get("key")
    if not isinstance(body, str | bytes):
        raise refuse(f"a body is a text or bytes, not {type(body).__name__}; make JSON first")
    if not isinstance(headers, Mapping) or not all(
        isinstance(item, str) for pair in headers.items() for item in pair
    ):
        raise refuse("headers is a dict of texts")
    if key is not None and not isinstance(key, str):
        raise refuse(f"a key is a text, not {type(key).__name__}")
    return Outgoing(body, dict(headers), key)


def body(data: bytes) -> str | bytes:
    """The body of a received message: a text, or the bytes when they are not UTF-8."""
    try:
        return data.decode()
    except UnicodeDecodeError:
        return data


def not_found(name: str) -> DriverError:
    """A queue or topic that is not there. The driver makes none."""
    return DriverError(f"there is no queue or topic {name!r}", kind="not_found")


def old_receipt(*receipts: str) -> DriverError:
    """For the old receipts of an `ack`, after the good ones are confirmed."""
    names = ", ".join(repr(item) for item in receipts)
    return DriverError(
        f"not good any more: {names}; these messages will come again",
        kind="invalid_request",
        data={"old": list(receipts)},
    )


def send_failed(
    reason: str,
    stored: Mapping[int, str],
    unknown: Collection[int],
    total: int,
    kind: str = "unavailable",
) -> DriverError:
    """A `send` of `total` messages that failed. `stored` maps the index of each stored message
    to its id, and `unknown` has the indexes of those that nobody knows about."""
    not_stored = [i for i in range(total) if i not in stored and i not in unknown]
    data: dict[str, Any] = {
        "stored": sorted(stored),
        "ids": [stored[i] for i in sorted(stored)],
        "not_stored": not_stored,
        "unknown": sorted(unknown),
    }
    if not stored and not unknown:
        data["sent"] = False
    return DriverError(
        f"{reason}: {len(stored)} of {total} messages are stored, {len(unknown)} perhaps",
        kind=kind,
        data=data,
    )


def _seconds(value: float) -> bool:
    return math.isfinite(value) and value >= 0
