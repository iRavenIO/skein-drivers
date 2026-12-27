"""The contract: what a SQL database can do, and the rules that all of them share. No I/O, no
dependency."""

from __future__ import annotations

import base64
import datetime as dt
import math
import uuid
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from decimal import Decimal
from itertools import islice
from typing import Any

from skein import Driver, capability
from skein.sdk.calls import current
from skein.sdk.driver import DriverError


@dataclass(frozen=True)
class Table:
    """The answer of `query`."""

    columns: list[str]
    rows: list[dict[str, Any]]
    truncated: bool  # `limit` cut the rows


class Sql(Driver):
    """Ask a SQL database, and change it. The SQL text is the user's, so the dialect is that of
    the database, and the driver never rewrites it."""

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        # The call record gets the text without the values. An implementation adds the number of
        # rows with `self.usage(rows=...)`.
        call = current(self)
        if call is not None and call.capability == capability:
            call.request = {k: v for k, v in params.items() if k not in ("params", "rows")}
        text = params["text"]
        if not isinstance(text, str) or not text.strip():
            raise refuse("the SQL text is empty")
        if capability == "execute_many":
            rows = params["rows"]
            if not isinstance(rows, list):
                raise refuse(f"rows is a list, not {type(rows).__name__}")
            for number, row in enumerate(rows, 1):
                if not isinstance(row, list | tuple | dict):
                    raise refuse(f"row {number} is not a list and not a dict")
            return
        values = params["params"]
        if values is not None and not isinstance(values, list | dict):
            raise refuse(f"params is a list or a dict, not {type(values).__name__}")
        if capability == "query":
            limit = params["limit"]
            if isinstance(limit, bool) or not isinstance(limit, int) or limit < 0:
                raise refuse(f"limit is a whole number of 0 or more, not {limit!r}")

    @capability(read_only=True)
    def query(self, text: str, params: Any = None, limit: int = 0) -> Table:
        """Ask with one statement. `params` are the values of its markers, a list or a dict.
        With a `limit` above 0 no more rows are given. It cannot change anything."""
        raise NotImplementedError

    @capability(read_only=True)
    def rows(self, text: str, params: Any = None) -> Iterable[dict[str, Any]]:
        """The rows of one statement, one at a time, without loading all of them. It cannot
        change anything."""
        raise NotImplementedError

    @capability()
    def execute(self, text: str, params: Any = None) -> int:
        """Run one statement that may change something. Gives the number of rows that changed,
        0 for a statement that changes no rows."""
        raise NotImplementedError

    @capability()
    def execute_many(self, text: str, rows: list[Any]) -> int:
        """Run one statement for each of the rows, in one transaction where the database has
        them. Gives the number of rows that changed."""
        raise NotImplementedError


def refuse(message: str) -> DriverError:
    """A call that the driver refuses before it sends anything."""
    return DriverError(message, kind="invalid_request", data={"sent": False})


def column_names(columns: Iterable[str]) -> list[str]:
    """The names, which must differ, because a row is a dict and would lose one."""
    names = list(columns)
    seen: set[str] = set()
    for name in names:
        if name in seen:
            raise DriverError(
                f"two columns have the name {name!r}; give one another name with AS",
                kind="invalid_request",
            )
        seen.add(name)
    return names


def table(columns: Iterable[str], records: Iterable[Sequence[Any]], limit: int) -> Table:
    """The answer of `query` from the records of a cursor. It reads at most `limit` + 1."""
    names = column_names(columns)
    found = iter(records)
    rows = [
        dict(zip(names, map(plain, record), strict=True))
        for record in (islice(found, limit) if limit else found)
    ]
    truncated = bool(limit) and len(rows) == limit and next(found, None) is not None
    return Table(names, rows, truncated)


def plain(value: Any) -> Any:
    """A value of a database as JSON has it, by one rule for all databases."""
    if value is None or isinstance(value, bool | int | str):
        return value
    if isinstance(value, float):
        if math.isfinite(value):
            return value
        return "NaN" if math.isnan(value) else "Infinity" if value > 0 else "-Infinity"
    if isinstance(value, Decimal):
        return format(value, "f")
    if isinstance(value, dt.date | dt.time):
        return value.isoformat()
    if isinstance(value, dt.timedelta):
        return _duration(value)
    if isinstance(value, bytes | bytearray | memoryview):
        return base64.b64encode(value).decode("ascii")
    if isinstance(value, uuid.UUID):
        return str(value)
    if isinstance(value, Mapping):
        return {str(key): plain(item) for key, item in value.items()}
    if isinstance(value, list | tuple | set | frozenset):
        return [plain(item) for item in value]
    return str(value)


def _duration(value: dt.timedelta) -> str:
    """A span of time in ISO 8601, in days and seconds."""
    sign = "-" if value < dt.timedelta() else ""
    value = abs(value)
    part = f".{value.microseconds:06d}" if value.microseconds else ""
    return f"{sign}P{value.days}DT{value.seconds}{part}S"
