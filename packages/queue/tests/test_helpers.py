from __future__ import annotations

from typing import Any

import pytest
from skein.sdk.driver import DriverError

from skein_drivers_queue import Outgoing, body, not_found, old_receipt, outgoing, send_failed


@pytest.mark.parametrize(
    ("message", "expected"),
    [
        ("a", Outgoing("a", {}, None)),
        (b"\xff", Outgoing(b"\xff", {}, None)),
        ({"body": "a", "headers": {"h": "1"}, "key": "7"}, Outgoing("a", {"h": "1"}, "7")),
    ],
)
def test_the_forms_of_a_message_to_send(message: Any, expected: Outgoing) -> None:
    assert outgoing(message) == expected


@pytest.mark.parametrize(
    ("message", "fault"),
    [
        (1, "a message is a text, bytes or a dict"),
        ({}, "has no body"),
        ({"body": 1}, "a body is a text or bytes"),
        ({"body": "a", "header": {}}, "unknown: header"),
        ({"body": "a", "headers": {"h": 1}}, "headers"),
        ({"body": "a", "key": 7}, "a key is a text"),
    ],
)
def test_what_is_no_message(message: Any, fault: str) -> None:
    with pytest.raises(DriverError) as error:
        outgoing(message)
    assert fault in error.value.message
    assert (error.value.kind, error.value.data) == ("invalid_request", {"sent": False})


def test_a_body_that_is_not_utf_8_stays_bytes() -> None:
    assert body("Grüße".encode()) == "Grüße"
    assert body(b"\xff\x00") == b"\xff\x00"


@pytest.mark.parametrize(
    ("stored", "unknown", "data"),
    [
        ({}, [], {"stored": [], "ids": [], "not_stored": [0, 1, 2], "unknown": [], "sent": False}),
        ({}, [0], {"stored": [], "ids": [], "not_stored": [1, 2], "unknown": [0]}),
        ({2: "c"}, [0], {"stored": [2], "ids": ["c"], "not_stored": [1], "unknown": [0]}),
    ],
)
def test_sent_false_only_when_none_went_out(
    stored: dict[int, str], unknown: list[int], data: dict[str, Any]
) -> None:
    error = send_failed("lost", stored, unknown, 3)
    assert (error.kind, error.data) == ("unavailable", data)


def test_the_kinds() -> None:
    assert not_found("q").kind == "not_found"
    error = old_receipt("r", "s")
    assert (error.kind, error.data) == ("invalid_request", {"old": ["r", "s"]})
