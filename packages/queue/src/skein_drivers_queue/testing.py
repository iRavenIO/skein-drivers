"""The test suite of the contract `Queue` (docs/queue.md · Tests of an implementation)."""

from __future__ import annotations

import dataclasses
import datetime as dt
import multiprocessing
import signal
import threading
import time
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import contract_suite

from skein_drivers_queue.contract import Message, Queue

SAMPLES: dict[str, dict[str, Any]] = {
    "send": {"messages": ["hello"]},
    "ack": {"receipts": ["receipt"]},
}

REFUSALS: tuple[tuple[str, dict[str, Any], str], ...] = (
    ("send", {"to": "", "messages": ["a"]}, "to is the name of a queue"),
    ("send", {"to": "q", "messages": "a"}, "messages is a list"),
    ("send", {"to": "q", "messages": [{"body": 1}]}, "a body is a text or bytes"),
    ("receive", {"source": None}, "source is the name of a queue"),
    ("receive", {"source": "q", "limit": 0}, "limit is a whole number"),
    ("receive", {"source": "q", "wait": -1}, "wait is a number of seconds"),
    ("receive", {"source": "q", "wait": float("inf")}, "wait is a number of seconds"),
    ("ack", {"source": "q", "receipts": "r"}, "receipts is a list"),
    ("ack", {"source": "q", "receipts": [None]}, "receipts is a list"),
)


@dataclasses.dataclass(frozen=True)
class Broker:
    """One server for one test, with an empty queue."""

    driver: Callable[[], Queue]  # the driver of a new job on the same server
    source: str  # where the messages are received and confirmed
    to: str  # where they are sent so that `source` gets them
    missing: str  # a name that is no queue and no topic
    end_job: Callable[[Queue], None]  # end a job; what it did not confirm comes again
    # Arms the driver so that its next `send` breaks in the middle, after it stored some of
    # three messages or lost track of them. A text says why it cannot be done.
    break_send: Callable[[Queue], None] | str
    keys: bool = True  # whether a message has a key
    once: bool = False  # whether the server knows a key against a second message

    def __post_init__(self) -> None:
        if self.break_send == "":
            raise ValueError("say why a send cannot be broken")


def queue_contract(
    *,
    scripted: Callable[[], Queue] | None = None,
    make: Callable[[Path], Broker] | None = None,
) -> type:
    """A test class for the contract. `scripted` gives the fake: the core's contract suite runs
    over it. `make` gets an empty folder and gives a `Broker` of a real implementation: the
    rules of the contract run over it.

        TestScripted = queue_contract(scripted=lambda: fake(Queue, from_yaml=FIXTURE))
        TestKafka = queue_contract(make=broker)
    """
    if (scripted is None) == (make is None):
        raise ValueError("give scripted or make")
    if scripted is not None:
        suite: Any = contract_suite(Queue, scripted, samples=SAMPLES)

        @pytest.mark.parametrize(("capability", "params", "message"), REFUSALS)
        def test_what_is_refused(
            self: Any, capability: str, params: dict[str, Any], message: str
        ) -> None:
            _refused(scripted(), capability, params, message)

        suite.test_what_is_refused = test_what_is_refused
        return suite  # type: ignore[no-any-return]
    assert make is not None
    return _rules(make)


def _refused(driver: Queue, capability: str, params: dict[str, Any], message: str) -> None:
    with pytest.raises(DriverError) as error:
        getattr(driver, capability)(**params)
    assert message in error.value.message
    assert (error.value.kind, error.value.data.get("sent")) == ("invalid_request", False)


def _take(driver: Queue, source: str, count: int, limit: int = 100) -> list[Message]:
    """Receive until `count` messages came, for 20 seconds at most."""
    found: list[Message] = []
    deadline = time.monotonic() + 20
    while len(found) < count and time.monotonic() < deadline:
        found += driver.receive(source, limit=limit, wait=1)
    return found


def _rest(driver: Queue, source: str) -> list[str]:
    """The bodies of all that is still there."""
    found: list[str] = []
    while more := driver.receive(source, limit=100, wait=1):
        found += [str(one.body) for one in more]
    return found


def _left() -> tuple[int, int]:
    return threading.active_count(), len(multiprocessing.active_children())


def _rules(make: Callable[[Path], Broker]) -> type:
    class Rules:
        @pytest.fixture
        def broker(self, tmp_path: Path) -> Broker:
            return make(tmp_path)

        def test_implements_the_contract(self, broker: Broker) -> None:
            assert type(broker.driver()).implements(Queue)

        def test_an_empty_queue_gives_nothing_after_the_wait(self, broker: Broker) -> None:
            start = time.monotonic()
            assert broker.driver().receive(broker.source, wait=0.5) == []
            assert 0.4 <= time.monotonic() - start < 10

        def test_what_is_sent_is_received(self, broker: Broker) -> None:
            driver = broker.driver()
            first: dict[str, Any] = {"body": "Grüße\n'a'", "headers": {"h": "1"}}
            if broker.keys:
                first["key"] = "7"
            ids = driver.send(broker.to, [first, b"\xff\x00"])
            assert len(ids) == 2 and all(isinstance(item, str) and item for item in ids)
            found = {one.body: one for one in _take(driver, broker.source, 2)}
            assert set(found) == {"Grüße\n'a'", b"\xff\x00"}
            one = found["Grüße\n'a'"]
            assert (one.headers, one.key) == ({"h": "1"}, first.get("key"))
            assert one.id and one.receipt and one.redelivered is False
            if one.time is not None:
                dt.datetime.fromisoformat(one.time)

        def test_the_limit(self, broker: Broker) -> None:
            driver = broker.driver()
            driver.send(broker.to, ["a", "b", "c"])
            assert 1 <= len(driver.receive(broker.source, limit=2, wait=1)) <= 2

        def test_a_job_that_ends_without_ack(self, broker: Broker) -> None:
            first, second = broker.driver(), broker.driver()
            first.send(broker.to, ["a"])
            assert [one.body for one in _take(first, broker.source, 1)] == ["a"]
            assert second.receive(broker.source) == []  # hidden while the job holds it
            broker.end_job(first)
            again = _take(second, broker.source, 1)
            assert [(one.body, one.redelivered) for one in again] == [("a", True)]

        def test_an_acknowledged_message_does_not_come_again(self, broker: Broker) -> None:
            driver = broker.driver()
            driver.send(broker.to, ["a"])
            receipts = [one.receipt for one in _take(driver, broker.source, 1)]
            driver.ack(broker.source, receipts)
            driver.ack(broker.source, receipts)  # a repeat is the same as once
            broker.end_job(driver)
            assert broker.driver().receive(broker.source, wait=0.5) == []

        def test_an_old_receipt(self, broker: Broker) -> None:
            first, second = broker.driver(), broker.driver()
            first.send(broker.to, ["a"])
            old = [one.receipt for one in _take(first, broker.source, 1)]
            broker.end_job(first)
            assert len(_take(second, broker.source, 1)) == 1
            with pytest.raises(DriverError) as error:
                second.ack(broker.source, old)
            assert error.value.kind == "invalid_request"
            assert error.value.data.get("old") == old
            broker.end_job(second)
            assert len(_take(broker.driver(), broker.source, 1)) == 1

        def test_old_and_good_receipts_together(self, broker: Broker) -> None:
            first, second = broker.driver(), broker.driver()
            first.send(broker.to, ["a", "b", "c"])
            old = {one.body: one.receipt for one in _take(first, broker.source, 3)}
            broker.end_job(first)
            new = {one.body: one.receipt for one in _take(second, broker.source, 3)}
            with pytest.raises(DriverError) as error:
                second.ack(broker.source, [new["a"], old["b"], new["c"]])
            assert error.value.kind == "invalid_request"
            assert error.value.data.get("old") == [old["b"]]
            broker.end_job(second)
            assert _rest(broker.driver(), broker.source) == ["b"]

        def test_one_bad_item_does_nothing(self, broker: Broker) -> None:
            driver = broker.driver()
            with pytest.raises(DriverError):
                driver.send(broker.to, ["a", {"body": 1}])
            assert driver.receive(broker.source, wait=0.5) == []
            driver.send(broker.to, ["b"])
            receipts: list[Any] = [one.receipt for one in _take(driver, broker.source, 1)]
            mixed: Any = [*receipts, None]
            with pytest.raises(DriverError):
                driver.ack(broker.source, mixed)
            broker.end_job(driver)
            assert _rest(broker.driver(), broker.source) == ["b"]

        def test_a_send_that_breaks_in_the_middle(self, broker: Broker) -> None:
            if isinstance(broker.break_send, str):
                pytest.skip(f"a send cannot be broken: {broker.break_send}")
            driver, messages = broker.driver(), ["a", "b", "c"]
            broker.break_send(driver)
            with pytest.raises(DriverError) as error:
                driver.send(broker.to, list(messages))
            data = error.value.data
            stored, unknown = data["stored"], data["unknown"]
            assert sorted(stored + data["not_stored"] + unknown) == [0, 1, 2]
            assert stored or unknown, "nothing went out, so this is not the middle"
            assert data.get("sent") is not False
            assert len(data["ids"]) == len(stored)
            broker.end_job(driver)
            there = set(_rest(broker.driver(), broker.source))
            assert {messages[i] for i in stored} <= there
            assert there <= {messages[i] for i in stored + unknown}

        def test_two_readers_at_once(self, broker: Broker) -> None:
            sent = [str(number) for number in range(100)]
            broker.driver().send(broker.to, list(sent))
            read: list[list[str]] = [[], []]

            def reader(number: int) -> None:
                driver = broker.driver()
                while found := driver.receive(broker.source, limit=7, wait=0.5):
                    read[number] += [str(one.body) for one in found]
                    driver.ack(broker.source, [one.receipt for one in found])

            threads = [threading.Thread(target=reader, args=(n,)) for n in (0, 1)]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join(30)
            assert sorted(read[0] + read[1]) == sorted(sent)

        def test_a_missing_queue(self, broker: Broker) -> None:
            for call in (
                lambda: broker.driver().send(broker.missing, ["a"]),
                lambda: broker.driver().receive(broker.missing),
                lambda: broker.driver().receive(broker.missing),  # it was not made
            ):
                with pytest.raises(DriverError) as error:
                    call()
                assert error.value.kind == "not_found"

        def test_the_key_against_a_second_message(self, broker: Broker) -> None:
            if not broker.once:
                pytest.skip("this product knows no key against a second message")
            for _ in range(2):  # the step, and the same step again
                driver = broker.driver()
                driver.once_key = "0123abc"
                driver.send(broker.to, ["a", "b"])
                driver.send(broker.to, ["c"])
            reader = broker.driver()
            assert sorted(str(one.body) for one in _take(reader, broker.source, 3)) == [
                "a",
                "b",
                "c",
            ]
            assert reader.receive(broker.source, wait=0.5) == []

        @pytest.mark.parametrize(("capability", "params", "message"), REFUSALS)
        def test_what_is_refused(
            self, broker: Broker, capability: str, params: dict[str, Any], message: str
        ) -> None:
            _refused(broker.driver(), capability, params, message)

        def test_nothing_is_left_behind(self, broker: Broker) -> None:
            before = _left()
            driver = broker.driver()
            driver.send(broker.to, ["a"])
            _take(driver, broker.source, 1)
            broker.end_job(driver)
            assert _left() == before

        @pytest.mark.skipif(not hasattr(signal, "setitimer"), reason="needs an alarm")
        def test_nothing_is_left_behind_when_a_wait_is_stopped(self, broker: Broker) -> None:
            def stop(signum: int, frame: Any) -> None:
                raise KeyboardInterrupt

            before = _left()
            driver = broker.driver()
            previous = signal.signal(signal.SIGALRM, stop)
            try:
                signal.setitimer(signal.ITIMER_REAL, 0.3)
                with pytest.raises(KeyboardInterrupt):
                    driver.receive(broker.source, wait=30)
            finally:
                signal.setitimer(signal.ITIMER_REAL, 0)
                signal.signal(signal.SIGALRM, previous)
            broker.end_job(driver)
            assert _left() == before

    return Rules
