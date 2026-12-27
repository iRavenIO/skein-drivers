"""A small `Sql` on Python's `sqlite3`, only to run the contract suite. The real driver is a
task of its own."""

from __future__ import annotations

import sqlite3
from collections.abc import Iterator
from contextlib import closing
from pathlib import Path
from typing import Any

from skein.sdk.driver import DriverError

from skein_drivers_sql import Sql, Table, column_names, plain, refuse, table
from skein_drivers_sql.testing import Database, Statements


class SqliteSql(Sql):
    fault: str | None = None  # where the next change loses the connection

    def __init__(self, path: Path) -> None:
        self.path = path

    def query(self, text: str, params: Any = None, limit: int = 0) -> Table:
        with closing(self._open("ro")) as connection:
            cursor = self._run(connection, text, params)
            found = table(_names(cursor), cursor, limit)
        self.usage(rows=len(found.rows))
        return found

    def rows(self, text: str, params: Any = None) -> Iterator[dict[str, Any]]:
        connection = self._open("ro")
        try:
            cursor = self._run(connection, text, params)
            names = column_names(_names(cursor))
        except BaseException:
            connection.close()
            raise

        def read() -> Iterator[dict[str, Any]]:
            with closing(connection):
                for record in cursor:
                    yield dict(zip(names, map(plain, record), strict=True))

        return read()

    def execute(self, text: str, params: Any = None) -> int:
        with closing(self._open("rwc")) as connection:
            count = max(self._run(connection, text, params).rowcount, 0)
            self._commit(connection)
        self.usage(rows=count)
        return count

    def execute_many(self, text: str, rows: list[Any]) -> int:
        with closing(self._open("rwc")) as connection:
            try:
                count = max(connection.executemany(text, rows).rowcount, 0)
            except sqlite3.Error as error:
                raise _failed(error) from None
            self._commit(connection)
        self.usage(rows=count)
        return count

    def _commit(self, connection: sqlite3.Connection) -> None:
        self._lose("statement")
        connection.commit()
        self._lose("commit")

    def _lose(self, where: str) -> None:
        if self.fault == where:
            raise DriverError("sqlite: the connection is lost", kind="unavailable")

    def _open(self, mode: str) -> sqlite3.Connection:
        return sqlite3.connect(f"{self.path.as_uri()}?mode={mode}", uri=True)

    def _run(self, connection: sqlite3.Connection, text: str, params: Any) -> sqlite3.Cursor:
        try:
            return connection.execute(text, () if params is None else params)
        except sqlite3.Error as error:
            raise _failed(error) from None


def _names(cursor: sqlite3.Cursor) -> list[str]:
    return [column[0] for column in cursor.description or ()]


def _failed(error: sqlite3.Error) -> DriverError:
    if "one statement" in str(error):
        return refuse("one statement for each call")
    return DriverError(f"sqlite: {error}", kind="invalid_request")


MILLION = (
    "WITH RECURSIVE n(id) AS (SELECT 1 UNION ALL SELECT id + 1 FROM n WHERE id < 1000000) "
    "SELECT id FROM n"
)

SQLITE = Statements(
    create="CREATE TABLE skein_test (id INTEGER PRIMARY KEY, name TEXT)",
    insert="INSERT INTO skein_test (id, name) VALUES (?, ?)",
    named="INSERT INTO skein_test (id, name) VALUES (:id, :name)",
    select="SELECT id, name FROM skein_test ORDER BY id",
    refused=(
        "INSERT INTO skein_test (id, name) VALUES (9, 'x')",
        "UPDATE skein_test SET name = 'x'",
        "DELETE FROM skein_test",
        "DROP TABLE skein_test",
        "CREATE TABLE other (id INTEGER)",
    ),
    two=(
        "DELETE FROM skein_test; DELETE FROM skein_test",
        "SELECT 1; DELETE FROM skein_test",
        "COMMIT; DELETE FROM skein_test",
    ),
    duplicate="SELECT 1 AS a, 2 AS a",
    types={"SELECT x'00ff' AS v": "AP8=", "SELECT 9007199254740993 AS v": 9007199254740993},
    million=MILLION,
    broken="SELEC 1",
    makes=("CREATE TABLE skein_other (id INTEGER)", "SELECT id FROM skein_other"),
)


def database(folder: Path, cls: type[SqliteSql] = SqliteSql) -> Database:
    path = folder / "test.db"
    sqlite3.connect(path).close()
    return Database(
        lambda: cls(path),
        SQLITE,
        lose_after_statement=lambda driver: setattr(driver, "fault", "statement"),
        lose_at_commit=lambda driver: setattr(driver, "fault", "commit"),
    )
