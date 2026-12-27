"""The flags, written by a person."""

from __future__ import annotations

from skein.sdk.driver import capability_flags

from skein_drivers_queue import Queue

FLAGS = {  # (read_only, idempotent)
    "send": (False, False),
    "receive": (False, False),
    "ack": (False, True),
}


def test_the_flag_of_every_capability() -> None:
    names = [item.name for item in Queue.contract().capabilities]
    assert sorted(names) == sorted(FLAGS)
    assert {name: capability_flags(Queue, name) for name in names} == FLAGS
