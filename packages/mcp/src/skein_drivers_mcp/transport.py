"""What the client needs of a connection, whatever carries the messages."""

from __future__ import annotations

import json
from collections.abc import Callable, Mapping
from typing import Any, Protocol

Message = dict[str, Any]


class Transport(Protocol):
    http: bool

    def exchange(
        self,
        message: Message,
        headers: Mapping[str, str],
        timeout: float,
        accept: Callable[[Message], bool],
        reply: Callable[[Message], Message] | None,
    ) -> Message:
        """Send a request and give the first message that `accept` takes. `reply` answers a
        request of the server; without it such a request is left out."""
        ...

    def notify(self, message: Message, headers: Mapping[str, str], timeout: float) -> None:
        """Send a message that has no answer."""
        ...

    def reset(self) -> bool:
        """Forget the session. Gives whether there was one."""
        ...

    def close(self) -> None: ...


def messages(text: str | bytes) -> list[Message]:
    """The messages in a text: one, or a list, which one older version may send. Anything else
    is left out; a server may print a line that is no message."""
    try:
        found = json.loads(text)
    except (ValueError, RecursionError):
        return []
    return [item for item in (found if isinstance(found, list) else [found]) if _is_message(item)]


def _is_message(item: Any) -> bool:
    return isinstance(item, dict) and bool({"method", "result", "error"} & item.keys())
