"""A feature that indexes documents once and answers five questions from them (T6.4)."""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any

import pytest
from skein import Skein

PROJECT = Path(__file__).parent / "project"
EXPECTED = ["refunds.md", "passwords.md", "warranty.md", "shipping.md", "invoices.md"]
SETTINGS = {"services.log.level": "debug"}


@pytest.fixture
def project(tmp_path: Path) -> Path:
    root = tmp_path / "project"
    shutil.copytree(PROJECT, root, ignore=shutil.ignore_patterns("__pycache__", ".runs"))
    return root


def inputs(root: Path, questions: str = "data/questions.csv") -> dict[str, Any]:
    return {
        "docs": sorted(f"docs/{p.name}" for p in (root / "docs").glob("*.md")),
        "questions": questions,
    }


def start(root: Path, given: dict[str, Any], cache: bool = False) -> Any:
    engine = Skein(root, runs=root.parent / "runs", settings=SETTINGS)
    return engine.run(root / "features" / "retrieve.feature", given, executor="inline", cache=cache)


def calls(run: Any, op: str) -> int:
    return len([r for r in run.log if r.get("driver") == "search" and r["fields"].get("op") == op])


def test_feature_the_best_source_of_each_question(project: Path) -> None:
    run = start(project, inputs(project))
    assert run.status == "passed", run.explain()
    assert [Path(name).name for name in run.outputs("answers")["results"]] == EXPECTED
    assert run.outputs("indexed")["documents"] == 10


def test_feature_the_index_is_built_once_and_queried_five_times(project: Path) -> None:
    run = start(project, inputs(project))
    assert calls(run, "build") == 1
    assert calls(run, "query") == 5
    assert run.context is not None
    assert run.context.metrics["search_queries"] == 5
    assert run.context.metrics["search_passages_indexed"] >= 10


def test_feature_a_second_run_with_the_cache_calls_neither_build_nor_query(
    project: Path,
) -> None:
    first = start(project, inputs(project), cache=True)
    assert first.status == "passed", first.explain()
    assert (calls(first, "build"), calls(first, "query")) == (1, 5)
    second = start(project, inputs(project), cache=True)
    assert second.status == "passed", second.explain()
    assert (calls(second, "build"), calls(second, "query")) == (0, 0)
    assert second.outputs("answers")["results"] == first.outputs("answers")["results"]
    # the six lines of the project's steps are hits; the core's own job that indexes the CSV
    # of questions is not a cacheable step
    ours = [
        r
        for r in second.log
        if r.get("event") == "step.finished" and "_skein_project_" in str(r.get("step_id"))
    ]
    assert len(ours) == 6 and all(r["fields"].get("cached") is True for r in ours)


def test_feature_without_the_cache_every_run_builds_and_queries_again(project: Path) -> None:
    start(project, inputs(project))
    again = start(project, inputs(project))
    assert (calls(again, "build"), calls(again, "query")) == (1, 5)


def test_feature_a_cached_index_serves_new_questions(project: Path) -> None:
    """The cache keeps files, not folders: the index step returns both files of the index, so
    a hit on the index with a question that was never asked still has a whole index."""
    first = start(project, inputs(project), cache=True)
    assert first.status == "passed", first.explain()
    (project / "data" / "other.csv").write_text(
        "id,question\n1,What are the import duties on international parcels?\n"
        "2,Which plan has single sign-on?\n",
        encoding="utf-8",
    )
    second = start(project, inputs(project, "data/other.csv"), cache=True)
    assert second.status == "passed", second.explain()
    assert [Path(name).name for name in second.outputs("answers")["results"]] == [
        "shipping.md",
        "plans.md",
    ]
    assert calls(second, "build") == 0 and calls(second, "query") == 2
