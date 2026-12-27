"""The test suite of the contract `Sql` (docs/sql.md · Tests of an implementation)."""

from __future__ import annotations

import dataclasses
import json
import tracemalloc
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import contract_suite

from skein_drivers_sql.contract import Sql

SAMPLES: dict[str, dict[str, Any]] = {"execute_many": {"rows": [[1, "a"]]}}

# What a value must survive as a value of `params`.
HARD = (
    "a \"double\" and a 'single' quote",
    "two\nlines",
    "100% sure?",
    ":name and %s and ?1 and $1",
    "'); DROP TABLE skein_test; --",
)

REFUSALS: tuple[tuple[str, dict[str, Any], str], ...] = (
    ("query", {"text": ""}, "the SQL text is empty"),
    ("rows", {"text": " \n"}, "the SQL text is empty"),
    ("execute", {"text": None}, "the SQL text is empty"),
    ("query", {"text": "SELECT 1", "params": "a"}, "params is a list or a dict"),
    ("rows", {"text": "SELECT 1", "params": 1}, "params is a list or a dict"),
    ("execute", {"text": "SELECT 1", "params": {1}}, "params is a list or a dict"),
    ("query", {"text": "SELECT 1", "limit": -1}, "limit is a whole number"),
    ("execute_many", {"text": "SELECT 1", "rows": {"a": 1}}, "rows is a list"),
    ("execute_many", {"text": "SELECT 1", "rows": [1]}, "row 1 is not a list and not a dict"),
)


@dataclasses.dataclass(frozen=True)
class Statements:
    """The statements of one database, in its own dialect. The table is `skein_test`, with a
    whole number `id`, which is its key, and a text `name`."""

    create: str
    insert: str  # two markers in order: id, name
    named: str | None  # the same with markers by name, if the database has them
    select: str  # id and name, by id
    refused: tuple[str, ...]  # changes that `query` and `rows` must not do
    two: tuple[str, ...]  # two statements in one text, one of which would change the table
    duplicate: str  # two columns with one name
    types: Mapping[str, Any]  # a statement with one column `v`, and its value
    million: str | None  # a million rows with a column `id`, from 1
    broken: str  # an error of syntax
    makes: tuple[str, str]  # makes another table, and reads it
    atomic: bool = True  # whether `execute_many` is one transaction
    drop: str | None = None  # run before `create`, where a table may be left over

    def __post_init__(self) -> None:
        for name, texts in (("refused", self.refused), ("two", self.two), ("makes", self.makes)):
            if not texts or not all(texts):
                raise ValueError(f"{name} is empty, so it would test nothing")


@dataclasses.dataclass(frozen=True)
class Database:
    """One database for one test."""

    driver: Callable[[], Sql]  # a new driver on the same database
    statements: Statements
    # Each arms the driver so that its next `execute` or `execute_many` loses the connection:
    # after the statement went out, and at the commit. A text says why it cannot be done.
    lose_after_statement: Callable[[Sql], None] | str
    lose_at_commit: Callable[[Sql], None] | str

    def __post_init__(self) -> None:
        if "" in (self.lose_after_statement, self.lose_at_commit):
            raise ValueError("say why the connection cannot be broken")


def sql_contract(
    *,
    scripted: Callable[[], Sql] | None = None,
    make: Callable[[Path], Database] | None = None,
) -> type:
    """A test class for the contract. `scripted` gives the fake: the core's contract suite runs
    over it. `make` gets an empty folder and gives a `Database` of a real implementation: the
    rules of the contract run over it.

        TestScripted = sql_contract(scripted=lambda: fake(Sql, from_yaml=FIXTURE))
        TestPostgres = sql_contract(make=database)
    """
    if (scripted is None) == (make is None):
        raise ValueError("give scripted or make")
    if scripted is not None:
        suite: Any = contract_suite(Sql, scripted, samples=SAMPLES)

        @pytest.mark.parametrize(("capability", "params", "message"), REFUSALS)
        def test_what_is_refused(
            self: Any, capability: str, params: dict[str, Any], message: str
        ) -> None:
            _refused(scripted(), capability, params, message)

        def test_the_record_has_the_text_without_the_values(self: Any) -> None:
            driver, records = _recording(scripted())
            driver.query("SELECT ?", ["hidden"])
            driver.execute_many("INSERT", [["hidden"]])
            assert [call.request["text"] for call in records] == ["SELECT ?", "INSERT"]
            assert "hidden" not in json.dumps([call.request for call in records])

        suite.test_what_is_refused = test_what_is_refused
        suite.test_the_record_has_the_text_without_the_values = (
            test_the_record_has_the_text_without_the_values
        )
        return suite  # type: ignore[no-any-return]
    assert make is not None
    return _rules(make)


def _refused(driver: Sql, capability: str, params: dict[str, Any], message: str) -> None:
    with pytest.raises(DriverError) as error:
        getattr(driver, capability)(**params)
    assert message in error.value.message
    assert (error.value.kind, error.value.data.get("sent")) == ("invalid_request", False)


def _recording(driver: Sql) -> tuple[Sql, list[Any]]:
    records: list[Any] = []
    driver.recorder = lambda call, error: records.append(call)
    return driver, records


def _ready(database: Database) -> Sql:
    driver = database.driver()
    if database.statements.drop:
        driver.execute(database.statements.drop)
    driver.execute(database.statements.create)
    return driver


def _names(driver: Sql, database: Database) -> list[Any]:
    return [row["name"] for row in driver.query(database.statements.select).rows]


def _sent(driver: Sql, capability: str, *args: Any) -> DriverError:
    """The error of a call whose statement went out, so it must not say `sent: False`."""
    with pytest.raises(DriverError) as error:
        getattr(driver, capability)(*args)
    assert error.value.data.get("sent") is not False
    return error.value


def _lost(database: Database, lose: Callable[[Sql], None] | str) -> None:
    if isinstance(lose, str):
        pytest.skip(f"the connection cannot be broken: {lose}")
    _ready(database)
    sql = database.statements
    for number, (capability, values) in enumerate(
        (("execute", [1, "a"]), ("execute_many", [[2, "b"]]))
    ):
        driver = database.driver()
        lose(driver)
        error = _sent(driver, capability, sql.insert, values)
        assert error.kind in ("unavailable", "timeout"), number


def _rules(make: Callable[[Path], Database]) -> type:
    class Rules:
        @pytest.fixture
        def database(self, tmp_path: Path) -> Database:
            return make(tmp_path)

        def test_implements_the_contract(self, database: Database) -> None:
            assert type(database.driver()).implements(Sql)

        def test_hard_values_stay_as_they_are(self, database: Database) -> None:
            driver, sql = _ready(database), database.statements
            for number, value in enumerate(HARD):
                assert driver.execute(sql.insert, [number, value]) == 1
            assert _names(driver, database) == list(HARD)
            assert [row["name"] for row in driver.rows(sql.select)] == list(HARD)

        def test_values_by_name(self, database: Database) -> None:
            driver, sql = _ready(database), database.statements
            if sql.named is None:
                pytest.skip("this database has no markers by name")
            driver.execute(sql.named, {"id": 1, "name": HARD[3]})
            assert _names(driver, database) == [HARD[3]]

        def test_execute_many_counts(self, database: Database) -> None:
            driver, sql = _ready(database), database.statements
            assert driver.execute_many(sql.insert, [[1, "a"], [2, "b"]]) == 2
            assert driver.execute_many(sql.insert, []) == 0
            assert _names(driver, database) == ["a", "b"]

        def test_execute_many_is_one_transaction(self, database: Database) -> None:
            driver, sql = _ready(database), database.statements
            if not sql.atomic:
                pytest.skip("this database has no transaction for many rows")
            _sent(driver, "execute_many", sql.insert, [[1, "a"], [1, "the same key"]])
            assert _names(driver, database) == []

        def test_a_duplicate_key(self, database: Database) -> None:
            driver, sql = _ready(database), database.statements
            if not sql.atomic:
                pytest.skip("this database has no key")
            driver.execute(sql.insert, [1, "a"])
            _sent(driver, "execute", sql.insert, [1, "the same key"])

        def test_a_connection_lost_after_the_statement(self, database: Database) -> None:
            _lost(database, database.lose_after_statement)

        def test_a_connection_lost_at_the_commit(self, database: Database) -> None:
            _lost(database, database.lose_at_commit)

        def test_one_bad_row_stores_nothing(self, database: Database) -> None:
            driver, sql = _ready(database), database.statements
            _refused(
                driver,
                "execute_many",
                {"text": sql.insert, "rows": [[1, "a"], 2]},
                "row 2 is not a list",
            )
            assert _names(driver, database) == []

        def test_the_limit_and_the_columns(self, database: Database) -> None:
            driver, sql = _ready(database), database.statements
            empty = driver.query(sql.select)
            assert (empty.columns, empty.rows, empty.truncated) == (["id", "name"], [], False)
            driver.execute_many(sql.insert, [[1, "a"], [2, "b"]])
            cut = driver.query(sql.select, limit=1)
            assert (cut.rows, cut.truncated) == ([{"id": 1, "name": "a"}], True)
            assert driver.query(sql.select, limit=2).truncated is False

        def test_query_and_rows_cannot_change(self, database: Database) -> None:
            driver, sql = _ready(database), database.statements
            driver.execute(sql.insert, [1, "kept"])
            for text in sql.refused:
                with pytest.raises(DriverError):
                    database.driver().query(text)
                with pytest.raises(DriverError):
                    list(database.driver().rows(text))
                assert _names(driver, database) == ["kept"], text

        def test_query_and_rows_make_no_table(self, database: Database) -> None:
            create, read = database.statements.makes
            for capability in ("query", "rows"):
                with pytest.raises(DriverError):
                    list_or_table = getattr(database.driver(), capability)(create)
                    if capability == "rows":
                        list(list_or_table)
                with pytest.raises(DriverError):
                    database.driver().query(read)
            database.driver().execute(create)  # the two statements do what they say
            database.driver().query(read)

        def test_one_statement_for_each_call(self, database: Database) -> None:
            driver, sql = _ready(database), database.statements
            driver.execute(sql.insert, [1, "kept"])
            for text in sql.two:
                for capability in ("query", "rows", "execute", "execute_many"):
                    extra: dict[str, Any] = {"rows": [[]]} if capability == "execute_many" else {}
                    with pytest.raises(DriverError) as error:
                        list_or_value = getattr(database.driver(), capability)(text, **extra)
                        if capability == "rows":
                            list(list_or_value)
                    assert error.value.kind == "invalid_request"
                    assert _names(driver, database) == ["kept"], f"{capability}: {text}"

        def test_two_columns_with_one_name(self, database: Database) -> None:
            for capability in ("query", "rows"):
                with pytest.raises(DriverError) as error:
                    list_or_table = getattr(database.driver(), capability)(
                        database.statements.duplicate
                    )
                    if capability == "rows":
                        list(list_or_table)
                assert error.value.kind == "invalid_request"

        def test_the_types(self, database: Database) -> None:
            driver = database.driver()
            for text, value in database.statements.types.items():
                assert driver.query(text).rows == [{"v": value}], text
                assert list(driver.rows(text)) == [{"v": value}], text

        def test_an_error_of_syntax(self, database: Database) -> None:
            error = _sent(database.driver(), "execute", database.statements.broken)
            assert error.kind == "invalid_request"

        @pytest.mark.parametrize(("capability", "params", "message"), REFUSALS)
        def test_what_is_refused(
            self, database: Database, capability: str, params: dict[str, Any], message: str
        ) -> None:
            _refused(database.driver(), capability, params, message)

        def test_the_record(self, database: Database) -> None:
            _ready(database)
            sql = database.statements
            driver, records = _recording(database.driver())
            driver.execute_many(sql.insert, [[1, "hidden"], [2, "hidden"]])
            driver.execute(sql.insert, [3, "hidden"])
            driver.query(sql.select)
            driver.rows(sql.select)
            assert [call.request["text"] for call in records] == [
                sql.insert,
                sql.insert,
                sql.select,
                sql.select,
            ]
            assert "hidden" not in json.dumps([call.request for call in records])
            assert [call.extra.get("rows") for call in records[:3]] == [2, 1, 3]

        @pytest.mark.slow
        def test_a_million_rows_need_little_memory(self, database: Database) -> None:
            if database.statements.million is None:
                pytest.skip("no statement for a million rows")
            tracemalloc.start()
            try:
                count = total = 0
                for row in database.driver().rows(database.statements.million):
                    count += 1
                    total += row["id"]
                _, peak = tracemalloc.get_traced_memory()
            finally:
                tracemalloc.stop()
            assert (count, total) == (1_000_000, 500_000_500_000)
            assert peak < 20_000_000

    return Rules
