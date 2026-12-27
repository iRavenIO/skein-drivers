"""A flow that streams a CSV into JSONL through the `files` driver (T2.4)."""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any

import pytest
from skein import Skein
from skein.storage.journal import Journal
from skein.testing import run_flow

PROJECT = Path(__file__).parent / "project"
ROWS = [
    {"id": "1", "text": "first"},
    {"id": "2", "text": "second, with a comma"},
    {"id": "3", "text": "tröisième"},
]


@pytest.fixture
def project(tmp_path: Path) -> Path:
    root = tmp_path / "project"
    shutil.copytree(PROJECT, root, ignore=shutil.ignore_patterns("__pycache__", ".runs", "out"))
    return root


def written(root: Path) -> list[dict[str, str]]:
    path = root / "out" / "rows.jsonl"
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def run(root: Path) -> Any:
    return run_flow(
        root / "flows" / "copy.skein",
        root=root,
        settings={"drivers.files.root": ".", "services.log.level": "debug"},
    )


def test_feature_streams_the_rows_into_a_jsonl_file(project: Path) -> None:
    result = run(project)
    assert result.status == "passed", result.explain()
    assert written(project) == ROWS
    assert result.outputs("copied") == {"count": 3}


def test_feature_the_run_log_has_the_drivers_records_and_the_metrics_count_rows(
    project: Path,
) -> None:
    result = run(project)
    ours = [r for r in result.log if r.get("driver") == "files"]
    assert {r["fields"]["op"] for r in ours} >= {"rows", "rows.end", "writer", "write"}
    assert next(r for r in ours if r["fields"]["op"] == "rows.end")["fields"]["rows"] == 3
    assert result.context is not None
    assert result.context.metrics == {
        "driver_calls": 2,
        "files_rows_read": 3,
        "files_rows_written": 3,
    }
    assert "tröisième" not in json.dumps(result.log)  # contents are never logged


def test_feature_the_root_setting_moves_every_relative_path(project: Path) -> None:
    (project / "elsewhere").mkdir()
    shutil.move(str(project / "data" / "in.csv"), str(project / "elsewhere" / "data_in.csv"))
    (project / "elsewhere" / "data").mkdir()
    shutil.move(str(project / "elsewhere" / "data_in.csv"), str(project / "elsewhere/data/in.csv"))
    result = run_flow(
        project / "flows" / "copy.skein",
        root=project,
        settings={"drivers.files.root": "elsewhere"},
    )
    assert result.status == "passed", result.explain()
    assert (project / "elsewhere" / "out" / "rows.jsonl").is_file()
    assert not (project / "out").exists()


def test_feature_a_resumed_run_runs_the_safe_step_again_and_writes_the_same_file(
    project: Path,
) -> None:
    skein = Skein(project, runs=project.parent / "runs", settings={"drivers.files.root": "."})
    first = skein.run(project / "flows" / "copy.skein", executor="inline")
    assert first.status == "passed", first.explain()
    before = (project / "out" / "rows.jsonl").read_bytes()
    assert first.dir is not None and first.id is not None
    journal = Journal(first.dir / "journal.jsonl")
    every = list(journal.read())
    keep = next(i for i, r in enumerate(every) if r["type"] == "attempt.started") + 1
    for record in every[keep:]:
        if record["type"] == "attempt.started":
            shutil.rmtree(first.dir / record["job"]["options"]["logdir"], ignore_errors=True)
    logdir = every[keep - 1]["job"]["options"]["logdir"]
    (first.dir / logdir / "result.json").unlink(missing_ok=True)  # the step never finished
    (first.dir / "journal.jsonl").write_text("".join(json.dumps(r) + "\n" for r in every[:keep]))
    (project / "out" / "rows.jsonl").write_text("half a file")  # what an interruption leaves
    again = skein.resume(first.id, executor="inline")
    assert again.status == "passed", again.explain()
    assert (project / "out" / "rows.jsonl").read_bytes() == before
    assert again.outputs("copied") == {"count": 3}
