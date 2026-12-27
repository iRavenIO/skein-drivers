from __future__ import annotations

from pathlib import Path
from typing import cast

import pytest
from memory_queue import MemoryQueue, Server, broker
from skein.sdk.driver import DriverError
from skein.testing import fake

from skein_drivers_queue import Queue
from skein_drivers_queue.testing import queue_contract

FIXTURE = Path(__file__).parent.parent / "fixtures" / "queue.yaml"


TestScripted = queue_contract(scripted=lambda: cast(Queue, fake(Queue, from_yaml=FIXTURE)))
TestMemory = queue_contract(make=broker)


def test_a_send_that_stops_in_the_middle_says_what_is_stored() -> None:
    driver = MemoryQueue(Server(queues={"work": []}, room=2))
    with pytest.raises(DriverError) as error:
        driver.send("work", ["a", "b", "c"])
    assert error.value.data == {
        "stored": [0, 1],
        "ids": ["m-0", "m-1"],
        "not_stored": [2],
        "unknown": [],
    }
