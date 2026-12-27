from __future__ import annotations

import datetime as dt
import math
import uuid
from decimal import Decimal
from typing import Any

import pytest
from skein.sdk.driver import DriverError

from skein_drivers_sql import column_names, plain, table


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (None, None),
        (True, True),
        (2**70, 2**70),
        (1.5, 1.5),
        (math.inf, "Infinity"),
        (-math.inf, "-Infinity"),
        (math.nan, "NaN"),
        ("a", "a"),
        (Decimal("1.10"), "1.10"),
        (Decimal("1E+3"), "1000"),
        (dt.date(2026, 12, 25), "2026-12-25"),
        (dt.time(8, 30), "08:30:00"),
        (dt.datetime(2026, 12, 25, 8, 30, tzinfo=dt.UTC), "2026-12-25T08:30:00+00:00"),
        (dt.timedelta(days=1, seconds=1.5), "P1DT1.500000S"),
        (-dt.timedelta(seconds=2), "-P0DT2S"),
        (b"\x00\xff", "AP8="),
        (memoryview(b"a"), "YQ=="),
        (uuid.UUID(int=1), "00000000-0000-0000-0000-000000000001"),
        ([Decimal("1"), (b"a",)], ["1", ["YQ=="]]),
        ({"a": dt.date(2026, 1, 1)}, {"a": "2026-01-01"}),
    ],
)
def test_one_rule_for_the_types_that_json_does_not_have(value: Any, expected: Any) -> None:
    assert plain(value) == expected


def test_two_columns_with_one_name_are_an_error() -> None:
    with pytest.raises(DriverError) as error:
        column_names(["a", "b", "a"])
    assert "'a'" in error.value.message
    assert error.value.kind == "invalid_request"


@pytest.mark.parametrize(
    ("limit", "rows", "truncated"), [(0, 3, False), (2, 2, True), (3, 3, False)]
)
def test_the_limit(limit: int, rows: int, truncated: bool) -> None:
    records = iter([(1,), (2,), (3,)])
    found = table(["id"], records, limit)
    assert (len(found.rows), found.truncated, found.columns) == (rows, truncated, ["id"])
