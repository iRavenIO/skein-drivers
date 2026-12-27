"""A queue in memory, only to run the contract suite. Each driver is one job: what it received
and did not confirm comes back when the job ends."""

from __future__ import annotations

import datetime as dt
import itertools
import threading
import time
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, cast

from skein_drivers_queue import (
    Message,
    Queue,
    body,
    not_found,
    old_receipt,
    outgoing,
    send_failed,
)
from skein_drivers_queue.testing import Broker


@dataclass
class Stored:
    message: Message
    deliveries: int = 0
    holder: MemoryQueue | None = None


@dataclass
class Server:
    """What all the jobs share."""

    queues: dict[str, list[Stored]] = field(default_factory=dict)
    lock: threading.Lock = field(default_factory=threading.Lock)
    numbers: itertools.count[int] = field(default_factory=itertools.count)
    keys: dict[str, str] = field(default_factory=dict)  # a once_key -> the id of its message
    confirmed: set[str] = field(default_factory=set)  # receipts
    room: int = 1_000_000  # how many messages it takes before it fails

    def queue(self, name: str) -> list[Stored]:
        if name not in self.queues:
            raise not_found(name)
        return self.queues[name]


class MemoryQueue(Queue):
    def __init__(self, server: Server) -> None:
        self.server = server

    def send(self, to: str, messages: list[Any]) -> list[str]:
        given = [outgoing(message) for message in messages]
        server, ids = self.server, []
        with server.lock:
            queue = server.queue(to)
            for index, one in enumerate(given):
                key = self.message_key()
                if key in server.keys:
                    ids.append(server.keys[key])
                    continue
                if server.room <= 0:
                    raise send_failed("the server is full", dict(enumerate(ids)), [], len(given))
                server.room -= 1
                number = f"m-{next(server.numbers)}"
                sent = one.body.encode() if isinstance(one.body, str) else one.body
                queue.append(
                    Stored(
                        Message(
                            number,
                            body(sent),
                            dict(one.headers),
                            one.key,
                            dt.datetime.now(dt.UTC).isoformat(),
                            False,
                            "",
                        )
                    )
                )
                ids.append(number)
                if key is not None:
                    server.keys[key] = ids[index]
        return ids

    def receive(self, source: str, limit: int = 10, wait: float = 0) -> list[Message]:
        deadline = time.monotonic() + wait
        while True:
            found = self._take(source, limit)
            if found or time.monotonic() >= deadline:
                return found
            time.sleep(min(0.01, max(deadline - time.monotonic(), 0)))

    def _take(self, source: str, limit: int) -> list[Message]:
        with self.server.lock:
            free = [one for one in self.server.queue(source) if one.holder is None][:limit]
            for one in free:
                one.holder = self
                one.deliveries += 1
            return [
                replace(
                    one.message,
                    redelivered=one.deliveries > 1,
                    receipt=f"{one.message.id}/{one.deliveries}",
                )
                for one in free
            ]

    def ack(self, source: str, receipts: list[str]) -> None:
        with self.server.lock:
            queue = self.server.queue(source)
            held = {
                f"{one.message.id}/{one.deliveries}": one for one in queue if one.holder is self
            }
            old = [
                item for item in receipts if item not in held and item not in self.server.confirmed
            ]
            for receipt in receipts:
                if receipt in held:
                    queue.remove(held.pop(receipt))
                    self.server.confirmed.add(receipt)
        if old:
            raise old_receipt(*old)

    def close(self) -> None:
        """The end of the job."""
        with self.server.lock:
            for queue in self.server.queues.values():
                for one in queue:
                    if one.holder is self:
                        one.holder = None


def broker(folder: Path, cls: type[MemoryQueue] = MemoryQueue) -> Broker:
    server = Server(queues={"work": []})
    return Broker(
        driver=lambda: cls(server),
        source="work",
        to="work",
        missing="nowhere",
        end_job=lambda driver: cast(MemoryQueue, driver).close(),
        break_send=lambda driver: setattr(cast(MemoryQueue, driver).server, "room", 2),
        once=True,
    )
