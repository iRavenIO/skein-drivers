"""The suite must not let these implementations through."""

from __future__ import annotations

import dataclasses
import itertools
import sqlite3
from collections.abc import Callable
from contextlib import closing
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from sql_caught import caught
from sqlite_sql import SQLITE, SqliteSql, database

from skein_drivers_sql import Table
from skein_drivers_sql.testing import sql_contract


class AlwaysNotSent(SqliteSql):
    """Says `sent: False` for every error, also after the statement went out."""

    def execute(self, text: str, params: Any = None) -> int:
        try:
            return super().execute(text, params)
        except DriverError as error:
            error.data["sent"] = False
            raise

    def execute_many(self, text: str, rows: list[Any]) -> int:
        try:
            return super().execute_many(text, rows)
        except DriverError as error:
            error.data["sent"] = False
            raise


class MakesThenFails(SqliteSql):
    """`query` creates a table and then raises."""

    def query(self, text: str, params: Any = None, limit: int = 0) -> Table:
        self._make(text)
        return super().query(text, params, limit)

    def rows(self, text: str, params: Any = None) -> Any:
        self._make(text)
        return super().rows(text, params)

    def _make(self, text: str) -> None:
        if text.startswith("CREATE"):
            with closing(sqlite3.connect(self.path)) as connection, connection:
                connection.execute(text.replace("TABLE ", "TABLE IF NOT EXISTS "))
            raise DriverError("too late", kind="invalid_request")


def run(cls: type[SqliteSql], folder: Path) -> set[str]:
    numbers = itertools.count()

    def make(tmp: Path) -> Any:
        return database(tmp, cls)

    def fresh() -> Any:
        tmp = folder / str(next(numbers))
        tmp.mkdir()
        return make(tmp)

    suite: Callable[..., type] = sql_contract
    return caught(suite(make=make), fresh)


def test_the_right_one_passes(tmp_path: Path) -> None:
    assert run(SqliteSql, tmp_path) == set()


def test_sent_false_after_the_statement_went_out(tmp_path: Path) -> None:
    assert run(AlwaysNotSent, tmp_path) >= {
        "test_an_error_of_syntax",
        "test_a_duplicate_key",
        "test_a_connection_lost_after_the_statement",
        "test_a_connection_lost_at_the_commit",
    }


def test_a_query_that_makes_a_table_and_then_fails(tmp_path: Path) -> None:
    assert "test_query_and_rows_make_no_table" in run(MakesThenFails, tmp_path)


@pytest.mark.parametrize("change", [{"refused": ()}, {"two": ()}, {"makes": ("", "")}])
def test_statements_that_would_test_nothing(change: dict[str, Any]) -> None:
    with pytest.raises(ValueError, match="test nothing"):
        dataclasses.replace(SQLITE, **change)


def test_a_reason_is_shown_when_the_connection_cannot_be_broken(tmp_path: Path) -> None:
    given = dataclasses.replace(database(tmp_path), lose_at_commit="no commit here")
    suite = sql_contract(make=lambda folder: given)
    with pytest.raises(pytest.skip.Exception, match="no commit here"):
        suite().test_a_connection_lost_at_the_commit(given)
