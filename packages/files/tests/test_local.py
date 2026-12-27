"""LocalFiles (T2.3)."""

from __future__ import annotations

import gc
import json
import os
import stat
import tempfile
from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test

from skein_drivers_files import Files, LocalFiles


def make_driver(folder: Path, /, **settings: Any) -> LocalFiles:
    return driver_for_test(LocalFiles, root=folder, settings=settings)


def _suite_driver() -> LocalFiles:
    folder = Path(tempfile.mkdtemp())
    (folder / "text").write_text("one\ntwo\n", encoding="utf-8")
    return make_driver(folder)


_Suite = contract_suite(Files, _suite_driver)


class TestLocalFilesContract(_Suite):  # type: ignore[valid-type, misc]
    def test_write(self) -> None:
        # The suite calls `write(path="text", data=None, format="text")`: None is not text,
        # so the call is refused (see test_write_refuses_data_that_does_not_fit). Skipped here.
        pytest.skip("the suite's sample data is None, which no format accepts")

    # The suite's sample arguments are `{}` for a dict and "text" for a path: no `Rows` or
    # `Chunk`, and an `out_dir` that is a file. These three are tested in test_index.py,
    # test_slice.py and test_read_range.py.
    def test_index(self) -> None:
        pytest.skip("a sample path is not a folder to write a snapshot into")

    def test_slice(self) -> None:
        pytest.skip("the suite's sample `rows` is {}: not the fields of a Rows")

    def test_read_range(self) -> None:
        pytest.skip("the suite's sample `chunk` is {}: not the fields of a Chunk")


def names(folder: Path) -> list[str]:
    """What is in the folder, without the driver's own state folder."""
    return sorted(p.name for p in folder.iterdir() if p.name != ".state")


def lines(path: Path) -> list[str]:
    return path.read_text(encoding="utf-8").splitlines()


# ---- read, rows ---------------------------------------------------------------------------


def test_read_every_format(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    (tmp_path / "a.csv").write_text("id,t\n1,é\n2,b\n", encoding="utf-8")
    (tmp_path / "a.tsv").write_text("id\tt\n1\tx y\n", encoding="utf-8")
    (tmp_path / "a.json").write_text('{"k": [1, 2]}', encoding="utf-8")
    (tmp_path / "a.jsonl").write_text('{"a": 1}\n\n{"a": 2}\n', encoding="utf-8")
    (tmp_path / "a.yaml").write_text("k: [1, 2]\n", encoding="utf-8")
    (tmp_path / "a.txt").write_text("hello\nworld", encoding="utf-8")
    assert files.read("a.csv") == [{"id": "1", "t": "é"}, {"id": "2", "t": "b"}]
    assert files.read("a.tsv") == [{"id": "1", "t": "x y"}]
    assert files.read("a.json") == {"k": [1, 2]}
    assert files.read("a.jsonl") == [{"a": 1}, {"a": 2}]
    assert files.read("a.yaml") == {"k": [1, 2]}
    assert files.read("a.txt") == "hello\nworld"


def test_a_given_format_wins_over_the_extension(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    (tmp_path / "data.dat").write_text('{"a": 1}\n', encoding="utf-8")
    assert files.read("data.dat", "jsonl") == [{"a": 1}]
    assert files.read("data.dat") == '{"a": 1}\n'


def test_rows_stream_with_start_and_limit(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    (tmp_path / "n.csv").write_text("n\n" + "".join(f"{k}\n" for k in range(10)), encoding="utf-8")
    assert [r["n"] for r in files.rows("n.csv")] == [str(k) for k in range(10)]
    assert [r["n"] for r in files.rows("n.csv", start=3, limit=2)] == ["3", "4"]
    assert [r["n"] for r in files.rows("n.csv", start=8)] == ["8", "9"]
    assert list(files.rows("n.csv", start=20)) == []


def test_rows_of_json_use_at_and_other_formats(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    (tmp_path / "d.json").write_text(json.dumps({"data": [{"a": 1}, {"a": 2}]}), encoding="utf-8")
    assert list(files.rows("d.json", at="data.item")) == [{"a": 1}, {"a": 2}]
    (tmp_path / "l.yaml").write_text("- 1\n- 2\n", encoding="utf-8")
    assert list(files.rows("l.yaml")) == [1, 2]
    (tmp_path / "t.txt").write_text("a\r\nb\n", encoding="utf-8")
    assert list(files.rows("t.txt")) == ["a", "b"]
    (tmp_path / "j.jsonl").write_text('{"a": 1}\n{"a": 2}\n', encoding="utf-8")
    assert list(files.rows("j.jsonl", limit=1)) == [{"a": 1}]


def test_rows_open_the_file_when_iteration_starts_and_close_it_on_break(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    generator = iter(files.rows("later.csv"))  # no error yet: nothing is opened
    (tmp_path / "later.csv").write_text("n\n1\n2\n3\n", encoding="utf-8")
    assert next(generator) == {"n": "1"}
    generator.close()  # type: ignore[attr-defined]
    records = [r["fields"] for r in files.log.records if r["fields"].get("op") == "rows.end"]  # type: ignore[union-attr]
    assert records == [{"op": "rows.end", "path": "later.csv", "format": "csv", "rows": 1}]


def test_exists_and_list(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    for name in ("a/x.csv", "a/b/y.csv", "a/b/z.txt", "c.csv"):
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text("n\n", encoding="utf-8")
    assert files.exists("c.csv") and not files.exists("nope.csv") and not files.exists("a")
    assert files.list("**/*.csv") == ["a/b/y.csv", "a/x.csv", "c.csv"]
    assert files.list("a/*") == ["a/x.csv"]  # files only, no folders
    assert files.list("*.nothing") == []
    absolute = files.list(str(tmp_path / "a" / "**" / "*.csv"))
    assert absolute == ["a/b/y.csv", "a/x.csv"]  # inside the root: relative to it


def test_list_outside_the_root_gives_absolute_paths(tmp_path: Path) -> None:
    other = tmp_path / "other"
    other.mkdir()
    (other / "f.txt").write_text("x", encoding="utf-8")
    files = make_driver(tmp_path / "project", root="inside")
    assert files.list(str(other / "*.txt")) == [(other / "f.txt").as_posix()]


# ---- paths and settings -------------------------------------------------------------------


def test_the_root_setting_is_relative_to_the_project_root(tmp_path: Path) -> None:
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "in.txt").write_text("hi", encoding="utf-8")
    files = make_driver(tmp_path, root="data")
    assert files.read("in.txt") == "hi"
    assert files.write("out/o.txt", "x") == "out/o.txt"
    assert (tmp_path / "data" / "out" / "o.txt").read_text() == "x"
    assert files.list("**/*.txt") == ["in.txt", "out/o.txt"]


def test_absolute_paths_are_accepted(tmp_path: Path) -> None:
    files = make_driver(tmp_path / "project", root="elsewhere")
    target = tmp_path / "abs" / "deep" / "f.json"
    assert files.write(str(target), {"a": 1}) == str(target)
    assert files.read(str(target)) == {"a": 1}
    assert files.exists(str(target))


def test_the_encoding_setting_applies_to_every_text_format(tmp_path: Path) -> None:
    files = make_driver(tmp_path, encoding="latin-1")
    (tmp_path / "l.txt").write_bytes("café".encode("latin-1"))
    assert files.read("l.txt") == "café"
    files.write("w.csv", [{"a": "é"}])
    assert (tmp_path / "w.csv").read_bytes() == b"a\n\xe9\n"
    (tmp_path / "j.json").write_bytes(json.dumps(["é"], ensure_ascii=False).encode("latin-1"))
    assert list(files.rows("j.json")) == ["é"]


# ---- write and writer ---------------------------------------------------------------------


def test_write_every_format_round_trips(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    table = [{"id": "1", "t": "é"}, {"id": "2", "t": "日本語"}]
    for name in ("o.csv", "o.tsv", "o.jsonl", "o.json"):
        assert files.write(f"out/{name}", table) == f"out/{name}"
        assert files.read(f"out/{name}") == table
    files.write("out/o.yaml", {"b": 1, "a": [1]})
    assert files.read("out/o.yaml") == {"b": 1, "a": [1]}
    assert lines(tmp_path / "out" / "o.yaml") == ["b: 1", "a:", "- 1"]
    files.write("out/o.txt", ["a", "b"])
    assert (tmp_path / "out" / "o.txt").read_text() == "a\nb\n"
    assert not [p for p in (tmp_path / "out").iterdir() if p.name.endswith(".tmp")]


def test_write_is_idempotent_and_replaces_atomically(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    files.write("f.json", {"v": 1})
    first = (tmp_path / "f.json").read_bytes()
    files.write("f.json", {"v": 1})
    assert (tmp_path / "f.json").read_bytes() == first
    with pytest.raises(DriverError):
        files.write("f.csv", "not a table")
    files.write("f.csv", [{"a": 1}])
    with pytest.raises(DriverError):
        files.write("f.csv", [1])
    assert (tmp_path / "f.csv").read_text() == "a\n1\n"  # the old file is unchanged
    assert [n for n in names(tmp_path) if n.endswith(".tmp")] == []


def test_write_refuses_data_that_does_not_fit(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    for target, data in (("a.txt", None), ("a.csv", {"a": 1}), ("a.jsonl", {"a": 1})):
        with pytest.raises(DriverError) as error:
            files.write(target, data)
        assert error.value.retryable is False
    assert names(tmp_path) == []


def test_the_writer_replaces_the_file_when_the_block_ends(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "in.csv").write_text("id,t\n1,a\n2,b\n", encoding="utf-8")
    with files.writer("out/rows.jsonl") as out:
        for row in files.rows("data/in.csv"):
            out.write({"id": row["id"]})
        assert not (tmp_path / "out" / "rows.jsonl").exists()
        assert out.count == 2
    assert lines(tmp_path / "out" / "rows.jsonl") == ['{"id": "1"}', '{"id": "2"}']
    assert [p.name for p in (tmp_path / "out").iterdir()] == ["rows.jsonl"]
    with files.writer("out/t.csv") as out:
        out.write_many([{"a": 1}, {"b": 2}])
    assert files.read("out/t.csv") == [{"a": "1", "b": ""}, {"a": "", "b": "2"}]
    with files.writer("out/a.json") as out:
        out.write_many([1, {"x": "é"}])
    assert files.read("out/a.json") == [1, {"x": "é"}]


def test_the_writer_keeps_the_old_file_on_an_exception(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    files.write("f.jsonl", [{"old": 1}])
    with pytest.raises(RuntimeError), files.writer("f.jsonl") as out:
        out.write({"new": 1})
        raise RuntimeError("stop")
    assert files.read("f.jsonl") == [{"old": 1}]
    assert names(tmp_path) == ["f.jsonl"]


def test_a_writer_that_is_never_closed_leaves_nothing_behind(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    writer = files.writer("never.jsonl")
    writer.write({"a": 1})
    assert len(names(tmp_path)) == 1  # the temporary file
    del writer
    gc.collect()
    assert names(tmp_path) == []


def test_the_writer_refuses_yaml_bad_items_and_use_after_close(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    with pytest.raises(DriverError, match="no writer") as error:
        files.writer("x.yaml")
    assert error.value.retryable is False
    assert names(tmp_path) == []
    out = files.writer("c.csv")
    with pytest.raises(DriverError) as bad:
        out.write(1)
    assert bad.value.retryable is False
    out.write({"a": 1})
    out.close()
    out.close()  # closing twice is harmless
    with pytest.raises(DriverError, match="closed"):
        out.write({"a": 2})
    assert files.read("c.csv") == [{"a": "1"}]


# ---- errors -------------------------------------------------------------------------------


def test_errors_say_whether_trying_again_can_help(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    (tmp_path / "dir").mkdir()
    (tmp_path / "bad.json").write_text("{oops", encoding="utf-8")
    (tmp_path / "bad.jsonl").write_text('{"a": 1}\n{oops\n', encoding="utf-8")
    (tmp_path / "bin.txt").write_bytes(b"\xff\xfe\x00")
    for call in (
        lambda: files.read("missing.txt"),
        lambda: files.read("dir"),
        lambda: files.read("bad.json"),
        lambda: files.read("bad.jsonl"),
        lambda: files.read("bin.txt"),
        lambda: list(files.rows("missing.csv")),
        lambda: list(files.rows("bad.jsonl")),
        lambda: files.read("x.csv", "parquet"),
        lambda: files.read(""),
        lambda: files.list(""),
    ):
        with pytest.raises(DriverError) as error:
            call()
        assert error.value.retryable is False, error.value.message
    with pytest.raises(DriverError, match="line 2"):
        files.read("bad.jsonl")


def test_any_other_os_error_is_retryable(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    (tmp_path / "locked").mkdir()
    (tmp_path / "locked").chmod(0o500)
    try:
        with pytest.raises(DriverError) as error:
            files.write("locked/f.txt", "x")
    finally:
        (tmp_path / "locked").chmod(0o700)
    assert error.value.retryable is True


# ---- log and metrics ----------------------------------------------------------------------


def test_log_records_carry_the_driver_and_fields_and_never_the_content(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    files.write("secret.csv", [{"password": "hunter2"}])
    files.read("secret.csv")
    list(files.rows("secret.csv"))
    with files.writer("o.jsonl") as out:
        out.write({"password": "hunter2"})
    records = files.log.records  # type: ignore[union-attr]
    assert all(r["driver"] == "files" and r["level"] == "debug" for r in records)
    ops = [r["fields"]["op"] for r in records]
    assert ops == ["write", "read", "rows", "rows.end", "writer", "write"]
    assert records[0]["fields"] == {"op": "write", "path": "secret.csv", "format": "csv",
                                    "rows": 1, "bytes": 17}  # fmt: skip
    assert records[3]["fields"]["rows"] == 1
    assert "hunter2" not in json.dumps(records)


def test_metrics_count_rows_as_they_are_read_and_written(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    files.write("n.csv", [{"n": k} for k in range(10)])
    with files.writer("o.jsonl") as out:
        for row in files.rows("n.csv", limit=3):
            out.write(row)
    stopped = iter(files.rows("n.csv"))
    next(stopped)
    next(stopped)
    values = files.metrics.values  # type: ignore[union-attr]
    assert values == {"files_rows_written": 13, "files_rows_read": 5}


def test_a_csv_row_of_spaces_in_one_column_is_refused(tmp_path: Path) -> None:
    files = make_driver(tmp_path)

    def by_row() -> None:
        with files.writer("b.csv") as writer:
            writer.write({"a": "  "})

    for call in (lambda: files.write("a.csv", [{"a": "  "}]), by_row):
        with pytest.raises(DriverError, match="only spaces") as error:
            call()
        assert (error.value.kind, error.value.retryable) == ("invalid_request", False)
    files.write("c.csv", [{"a": "  ", "b": ""}, {"a": "", "b": ""}])
    assert len(files.read("c.csv")) == 2


def test_a_writer_refuses_text_it_cannot_encode(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    with pytest.raises(DriverError) as error, files.writer("a.jsonl") as writer:
        writer.write("\ud800")
    assert (error.value.kind, error.value.retryable) == ("invalid_request", False)


def test_jsonl_with_a_byte_order_mark(tmp_path: Path) -> None:
    (tmp_path / "a.jsonl").write_bytes(b'\xef\xbb\xbf{"n": 1}\n')
    files = make_driver(tmp_path)
    assert files.read("a.jsonl") == [{"n": 1}] == list(files.rows("a.jsonl"))


def test_a_new_file_has_the_mode_of_the_umask(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    previous = os.umask(0o027)
    try:
        files.write("a.txt", "x")
        with files.writer("b.txt") as writer:
            writer.write("x")
        (tmp_path / "s.jsonl").write_text("1\n", encoding="utf-8")
        files.index("s.jsonl", "idx")
    finally:
        os.umask(previous)
    for name in ("a.txt", "b.txt", "idx/s.jsonl.idx"):
        assert stat.S_IMODE((tmp_path / name).stat().st_mode) == 0o640, name


def test_a_replaced_file_keeps_its_mode_and_a_link_its_target(tmp_path: Path) -> None:
    files = make_driver(tmp_path)
    (tmp_path / "real.txt").write_text("old", encoding="utf-8")
    (tmp_path / "real.txt").chmod(0o604)
    (tmp_path / "link.txt").symlink_to("real.txt")
    files.write("link.txt", "new")
    with files.writer("link.txt") as writer:
        writer.write("newer")
    assert (tmp_path / "link.txt").is_symlink()
    assert (tmp_path / "real.txt").read_text(encoding="utf-8") == "newer\n"
    assert stat.S_IMODE((tmp_path / "real.txt").stat().st_mode) == 0o604


def test_list_with_a_trailing_double_star_gives_the_files(tmp_path: Path) -> None:
    (tmp_path / "g" / "b").mkdir(parents=True)
    (tmp_path / "g" / "a").write_text("x", encoding="utf-8")
    (tmp_path / "g" / "b" / "c").write_text("x", encoding="utf-8")
    assert make_driver(tmp_path).list("g/**") == ["g/a", "g/b/c"]
