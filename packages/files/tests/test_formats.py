"""The formats, on open streams (T2.2)."""

from __future__ import annotations

import io
import json
import tracemalloc
from pathlib import Path
from typing import Any

import pytest

from skein_drivers_files.formats import (
    FormatError,
    ItemWriter,
    detect,
    iter_items,
    iter_json_items,
    read_all,
    write_all,
)

ROWS = [{"id": "1", "text": 'é, "quoted"'}, {"id": "2", "text": "日本語"}]


def written(format: str, data: Any) -> str:
    out = io.StringIO()
    write_all(format, data, out)
    return out.getvalue()


def test_format_is_taken_from_the_extension_and_a_given_format_wins() -> None:
    names = {
        "a.csv": "csv", "a.TSV": "tsv", "a.json": "json", "a.jsonl": "jsonl",
        "a.ndjson": "jsonl", "a.yaml": "yaml", "a.yml": "yaml", "a.md": "text", "a": "text",
    }  # fmt: skip
    for name, expected in names.items():
        assert detect(name) == expected
    assert detect("a.csv", "tsv") == "tsv"
    with pytest.raises(FormatError, match="unknown format"):
        detect("a.csv", "parquet")


@pytest.mark.parametrize("format", ["csv", "tsv"])
def test_format_csv_and_tsv_round_trip_with_unicode_and_quotes(format: str) -> None:
    text = written(format, ROWS)
    assert read_all(format, io.StringIO(text)) == ROWS
    assert list(iter_items(format, io.StringIO(text))) == ROWS


def test_format_csv_columns_follow_the_first_appearance_and_a_missing_key_is_empty() -> None:
    text = written("csv", [{"a": 1, "b": 2}, {"c": 3, "a": None}])
    assert text == "a,b,c\n1,2,\n,,3\n"
    assert written("csv", []) == ""


def test_format_csv_values_stay_text_and_short_rows_are_padded() -> None:
    rows = read_all("csv", io.StringIO("a,b\n1,2\n\n3\n"))
    assert rows == [{"a": "1", "b": "2"}, {"a": "3", "b": ""}]


def test_format_csv_errors_name_the_line() -> None:
    with pytest.raises(FormatError) as many:
        read_all("csv", io.StringIO("a,b\n1,2\n1,2,3\n"))
    assert many.value.line == 3
    with pytest.raises(FormatError) as bad:
        read_all("csv", io.StringIO('a,b\n1,"open\n'))
    assert bad.value.line is not None
    with pytest.raises(FormatError, match="list of dicts"):
        written("csv", [1, 2])


def test_format_json_whole_value_and_errors() -> None:
    value = {"a": [1, 2.5, None], "t": "日本語"}
    text = written("json", value)
    assert "日本語" in text and read_all("json", io.StringIO(text)) == value
    with pytest.raises(FormatError) as error:
        read_all("json", io.StringIO('{"a":\n 1,\n oops}'))
    assert error.value.line == 3
    with pytest.raises(FormatError, match="does not fit JSON"):
        written("json", {"a": object()})


def test_format_json_items_stream_under_a_prefix() -> None:
    top = io.BytesIO(b'[{"a": 1.5}, {"a": "x"}, 3]')
    assert list(iter_json_items(top)) == [{"a": 1.5}, {"a": "x"}, 3]
    nested = io.BytesIO(json.dumps({"meta": 1, "data": {"rows": [{"n": 1}, {"n": 2}]}}).encode())
    assert list(iter_json_items(nested, "data.rows.item")) == [{"n": 1}, {"n": 2}]
    assert list(iter_json_items(io.BytesIO(b"[]"))) == []


def test_format_json_items_need_an_array_at_the_prefix() -> None:
    with pytest.raises(FormatError, match="no array"):
        list(iter_json_items(io.BytesIO(b'{"a": 1}')))
    with pytest.raises(FormatError, match="no array"):
        list(iter_json_items(io.BytesIO(b'{"data": {"x": 1}}'), "data.item"))
    with pytest.raises(FormatError, match="not valid JSON"):
        list(iter_json_items(io.BytesIO(b"[1, 2")))


def test_format_json_items_honour_the_encoding() -> None:
    data = json.dumps(["é", "日本語"], ensure_ascii=False).encode("utf-16")
    assert list(iter_json_items(io.BytesIO(data), encoding="utf-16")) == ["é", "日本語"]
    for text, encoding in ((b'["\xff"]', "utf-8"), ('["é"]'.encode("latin-1"), "utf-16")):
        with pytest.raises(FormatError, match="not valid JSON|cannot decode"):
            list(iter_json_items(io.BytesIO(text), encoding=encoding))


def test_format_a_50_mb_json_array_is_streamed(tmp_path: Path) -> None:
    path = tmp_path / "big.json"
    with path.open("w", encoding="utf-8") as out:
        out.write("[")
        for k in range(300_000):
            out.write(("," if k else "") + json.dumps({"id": k, "text": "x" * 150}))
        out.write("]")
    assert path.stat().st_size > 50_000_000
    tracemalloc.start()
    try:
        before = tracemalloc.get_traced_memory()[0]
        count = 0
        with path.open("rb") as stream:
            for item in iter_json_items(stream):
                count += item["id"] >= 0
        peak = tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()
    assert count == 300_000
    assert peak - before < 50 * 1024 * 1024


def test_format_jsonl_skips_blank_lines_and_names_a_broken_line() -> None:
    text = '{"a": 1}\n\n{"a": "é"}\n'
    assert read_all("jsonl", io.StringIO(text)) == [{"a": 1}, {"a": "é"}]
    assert written("jsonl", [{"a": "é"}, 2]) == '{"a": "é"}\n2\n'
    with pytest.raises(FormatError) as error:
        list(iter_items("jsonl", io.StringIO('{"a": 1}\n\n{broken\n')))
    assert error.value.line == 3
    with pytest.raises(FormatError, match="takes a list"):
        written("jsonl", {"a": 1})


def test_format_yaml_is_loaded_whole_and_items_need_a_list() -> None:
    value = {"b": 1, "a": ["é", {"x": None}]}
    text = written("yaml", value)
    assert text.index("b:") < text.index("a:") and "é" in text
    assert read_all("yaml", io.StringIO(text)) == value
    assert list(iter_items("yaml", io.StringIO("- 1\n- {a: 2}\n"))) == [1, {"a": 2}]
    with pytest.raises(FormatError, match="expected a list"):
        list(iter_items("yaml", io.StringIO("a: 1\n")))
    with pytest.raises(FormatError) as error:
        read_all("yaml", io.StringIO("a: [1,\nb: }"))
    assert error.value.line is not None
    with pytest.raises(FormatError, match="does not fit YAML"):
        written("yaml", {"a": object()})


def test_format_text_with_and_without_a_final_newline() -> None:
    assert read_all("text", io.StringIO("a\nb")) == "a\nb"
    assert list(iter_items("text", io.StringIO("a\r\nb\n\nc"))) == ["a", "b", "", "c"]
    assert written("text", "no newline") == "no newline"
    assert written("text", ["a", "é"]) == "a\né\n"
    with pytest.raises(FormatError, match="string or a list of lines"):
        written("text", [1])


def test_format_writers_stream_items_in_every_format_that_has_one() -> None:
    cases = {
        "jsonl": '{"a": 1}\n{"b": "é"}\n',
        "json": '[\n{"a": 1},\n{"b": "é"}\n]\n',
        "csv": "a,b\n1,\n,é\n",
        "tsv": "a\tb\n1\t\n\té\n",
    }
    for format, expected in cases.items():
        out = io.StringIO()
        writer = ItemWriter(format, out)
        writer.write({"a": 1})
        writer.write({"b": "é"})
        writer.finish()
        assert out.getvalue() == expected and writer.count == 2
    out = io.StringIO()
    text = ItemWriter("text", out)
    text.write("x")
    text.write("y")
    text.finish()
    assert out.getvalue() == "x\ny\n"


def test_format_empty_writers_and_their_errors() -> None:
    for format, expected in {"json": "[\n]\n", "csv": "", "jsonl": "", "text": ""}.items():
        out = io.StringIO()
        ItemWriter(format, out).finish()
        assert out.getvalue() == expected
    with pytest.raises(FormatError, match="no writer"):
        ItemWriter("yaml", io.StringIO())
    with pytest.raises(FormatError, match="takes dicts"):
        ItemWriter("csv", io.StringIO()).write(1)
    with pytest.raises(FormatError, match="lines"):
        ItemWriter("text", io.StringIO()).write(1)
    with pytest.raises(FormatError, match="does not fit JSON"):
        ItemWriter("jsonl", io.StringIO()).write(object())


def test_format_a_csv_writer_round_trips_through_the_reader() -> None:
    out = io.StringIO()
    writer = ItemWriter("csv", out)
    for row in ROWS:
        writer.write(row)
    writer.finish()
    assert read_all("csv", io.StringIO(out.getvalue())) == ROWS
