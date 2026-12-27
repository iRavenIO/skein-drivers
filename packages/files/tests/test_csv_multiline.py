"""CSV and TSV records with line breaks in a quoted field (T12.5)."""

from __future__ import annotations

from pathlib import Path

import pytest
from skein.rows import csv_records
from skein.testing import driver_for_test

from skein_drivers_files.local import LocalFiles

NOTE = "first line\nsecond line\nthird, with a comma"
EXPECTED = [
    {"id": "1", "note": "short"},
    {"id": "2", "note": NOTE},
    {"id": "3", "note": ""},
]


def text(delimiter: str) -> str:
    lines = [("id", "note"), ("1", "short"), ("2", f'"{NOTE}"'), ("3", '""')]
    return "".join(delimiter.join(cells) + "\n" for cells in lines)


@pytest.fixture(params=["csv", "tsv"])
def source(request: pytest.FixtureRequest, tmp_path: Path) -> Path:
    path = tmp_path / f"notes.{request.param}"
    path.write_text(text("," if request.param == "csv" else "\t"), encoding="utf-8")
    return path


def test_a_record_with_line_breaks_is_one_item(source: Path) -> None:
    files = driver_for_test(LocalFiles, root=source.parent)
    found = files.index(source.name, "out")
    assert found["count"] == 3
    assert list(files.slice(found, 1, 2)) == [EXPECTED[1]]
    assert list(files.slice(found, 0, 3)) == EXPECTED


def test_every_way_to_read_gives_the_same_records(source: Path) -> None:
    files = driver_for_test(LocalFiles, root=source.parent)
    assert files.read(source.name) == EXPECTED
    assert list(files.rows(source.name)) == EXPECTED
    delimiter = "," if source.suffix == ".csv" else "\t"
    assert list(csv_records(source, delimiter=delimiter)) == EXPECTED


def test_a_byte_order_mark_and_a_line_of_spaces_are_not_data(tmp_path: Path) -> None:
    (tmp_path / "t.csv").write_text("\ufeffid,note\n1,a\n   \n2,b\n", encoding="utf-8")
    files = driver_for_test(LocalFiles, root=tmp_path)
    expected = [{"id": "1", "note": "a"}, {"id": "2", "note": "b"}]
    assert list(files.slice(files.index("t.csv", "out"), 0, 2)) == expected
    assert files.read("t.csv") == expected
    assert list(files.rows("t.csv")) == expected
