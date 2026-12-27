"""The flags, written by a person."""

from __future__ import annotations

from skein.sdk.driver import capability_flags

from skein_drivers_sql import Sql

FLAGS = {  # (read_only, idempotent); the core counts a read as safe to repeat
    "query": (True, True),
    "rows": (True, True),
    "execute": (False, False),
    "execute_many": (False, False),
}


def test_the_flag_of_every_capability() -> None:
    names = [item.name for item in Sql.contract().capabilities]
    assert sorted(names) == sorted(FLAGS)
    assert {name: capability_flags(Sql, name) for name in names} == FLAGS
