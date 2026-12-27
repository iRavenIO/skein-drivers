"""The suite must not let these implementations through."""

from __future__ import annotations

import itertools
from pathlib import Path
from typing import Any

from memory_queue import MemoryQueue, broker
from queue_caught import caught
from skein.sdk.driver import DriverError

from skein_drivers_queue.testing import queue_contract


class NotSentAfterSome(MemoryQueue):
    """A `send` that fails after storing some messages says `sent: False`."""

    def send(self, to: str, messages: list[Any]) -> list[str]:
        try:
            return super().send(to, messages)
        except DriverError as error:
            error.data["sent"] = False
            raise


class HidesTheOld(MemoryQueue):
    """An `ack` of good and old receipts confirms the good ones and says nothing."""

    def ack(self, source: str, receipts: list[str]) -> None:
        with self.server.lock:
            held = {f"{one.message.id}/{one.deliveries}" for one in self.server.queue(source)
                    if one.holder is self}  # fmt: skip
        good = [item for item in receipts if item in held or item in self.server.confirmed]
        super().ack(source, good or receipts)


class KeepsTheGood(MemoryQueue):
    """An `ack` with one old receipt confirms nothing."""

    def ack(self, source: str, receipts: list[str]) -> None:
        with self.server.lock:
            held = {f"{one.message.id}/{one.deliveries}" for one in self.server.queue(source)
                    if one.holder is self}  # fmt: skip
        old = [item for item in receipts if item not in held | self.server.confirmed]
        super().ack(source, old or receipts)


def run(cls: type[MemoryQueue], folder: Path) -> set[str]:
    numbers = itertools.count()

    def make(tmp: Path) -> Any:
        return broker(tmp, cls)

    return caught(queue_contract(make=make), lambda: make(folder / str(next(numbers))))


def test_the_right_one_passes(tmp_path: Path) -> None:
    assert run(MemoryQueue, tmp_path) == set()


def test_sent_false_after_some_were_stored(tmp_path: Path) -> None:
    assert "test_a_send_that_breaks_in_the_middle" in run(NotSentAfterSome, tmp_path)


def test_an_old_receipt_that_is_hidden(tmp_path: Path) -> None:
    assert "test_old_and_good_receipts_together" in run(HidesTheOld, tmp_path)


def test_a_good_receipt_that_is_not_confirmed(tmp_path: Path) -> None:
    assert "test_old_and_good_receipts_together" in run(KeepsTheGood, tmp_path)
