"""Features over large sources: an outline over indexed rows, and one over byte chunks (T3.5)."""

from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path
from typing import Any

import pytest
from skein import Skein
from skein.storage.journal import Journal

PROJECT = Path(__file__).parent / "project"
MB = 1024**2
SETTINGS = {"drivers.files.root": "."}


@pytest.fixture
def project(tmp_path: Path) -> Path:
    root = tmp_path / "project"
    shutil.copytree(PROJECT, root, ignore=shutil.ignore_patterns("__pycache__", ".runs", "out"))
    return root


def skein(root: Path) -> Skein:
    return Skein(root, runs=root.parent / "runs", settings=SETTINGS)


def make_json(root: Path, rows: int = 100_000) -> None:
    with (root / "data" / "big.json").open("w", encoding="utf-8") as out:
        out.write(f'{{"meta": {{"rows": {rows}}}, "data": [')
        for k in range(rows):
            out.write(("," if k else "") + json.dumps({"id": k, "text": f"row {k} é"}))
        out.write("]}")


def make_video(root: Path, size: int = 20 * MB) -> bytes:
    data = b"".join(hashlib.sha256(str(k).encode()).digest() for k in range(size // 32 + 1))[:size]
    (root / "data" / "talk.bin").write_bytes(data)
    return data


def interrupt_after(run: Any, finished: int) -> int:
    """Cut the journal after the `finished`-th finished attempt, as if the engine stopped."""
    journal = Journal(run.dir / "journal.jsonl")
    every = list(journal.read())
    seen, keep = 0, len(every)
    for position, record in enumerate(every):
        if record["type"] == "attempt.finished":
            seen += 1
            if seen == finished:
                keep = position + 1
                break
    for record in every[keep:]:
        if record["type"] == "attempt.started":
            shutil.rmtree(run.dir / record["job"]["options"]["logdir"], ignore_errors=True)
    (run.dir / "journal.jsonl").write_text("".join(json.dumps(r) + "\n" for r in every[:keep]))
    assert keep < len(every), "the run was not cut: nothing is left to resume"
    return len([r for r in every[keep:] if r["type"] == "attempt.finished"])


def pass_counts(run: Any) -> list[int]:
    """The number in the file each pass of `Count part` returned."""
    files = run.outputs("counted")["results"]
    return [int((run.dir / value["$file"]).read_text()) for value in files]


def test_large_an_outline_counts_every_row_of_a_json_file_once(project: Path) -> None:
    make_json(project)
    run = skein(project).run(project / "features" / "large.feature", executor="inline")
    assert run.status == "passed", run.explain()
    indexed = run.outputs("indexed")["rows"]
    assert indexed["count"] == 100_000 and indexed["format"] == "jsonl"
    assert indexed["sha256"] == hashlib.sha256((project / "data/big.json").read_bytes()).hexdigest()
    outputs = run.outputs("counted")
    assert (outputs["failed"], outputs["rejected"]) == (0, None)
    counts = pass_counts(run)
    assert counts == [10_000] * 10 and sum(counts) == 100_000  # one pass per 10 000 rows
    passes = [r for r in run.log if r.get("event") == "pass.finished"]
    assert [r["fields"]["status"] for r in passes] == ["passed"] * 10


def test_large_every_pass_reads_its_own_rows(project: Path) -> None:
    make_json(project, rows=25_000)
    run = skein(project).run(project / "features" / "large.feature", executor="inline")
    assert run.status == "passed", run.explain()
    assert pass_counts(run) == [10_000, 10_000, 5_000]  # the last batch is partial
    assert run.dir is not None
    steps = sorted((run.dir / "steps").glob("*-batch/attempt-1/result.json"))
    spans = [json.loads(p.read_text())["outputs"]["span"] for p in steps]
    assert spans == ["0-9999", "10000-19999", "20000-24999"]  # no row twice, none missed


def test_large_a_crash_in_the_middle_and_a_resume_give_the_same_result(project: Path) -> None:
    make_json(project, rows=40_000)
    engine = skein(project)
    first = engine.run(project / "features" / "large.feature", executor="inline")
    assert first.status == "passed", first.explain()
    expected = pass_counts(first)
    assert first.dir is not None and first.id is not None
    left = interrupt_after(first, finished=3)  # the index job and two passes are done
    assert left >= 2  # two passes were still to run
    again = engine.resume(first.id, executor="inline")
    assert again.status == "passed", again.explain()
    assert pass_counts(again) == expected == [10_000] * 4
    assert again.outputs("indexed")["rows"] == first.outputs("indexed")["rows"]


def test_large_chunks_are_hashed_by_read_range_and_cover_the_file(project: Path) -> None:
    data = make_video(project)
    run = skein(project).run(
        project / "features" / "chunks.feature",
        {"video": "data/talk.bin"},
        executor="inline",
    )
    assert run.status == "passed", run.explain()
    hashes = run.outputs("hashed")["results"]
    expected = [
        hashlib.sha256(data[k : k + 4 * MB]).hexdigest() for k in range(0, len(data), 4 * MB)
    ]
    assert len(hashes) == 5 and hashes == expected
    assert run.dir is not None
    lengths = [
        json.loads(p.read_text())["outputs"]["length"]
        for p in sorted((run.dir / "steps").glob("*-part/attempt-1/result.json"))
    ]
    assert lengths == [4 * MB] * 5 and sum(lengths) == len(data)


def test_large_chunks_of_a_file_that_is_not_a_multiple_of_the_chunk(project: Path) -> None:
    data = make_video(project, size=9 * MB + 123)
    run = skein(project).run(
        project / "features" / "chunks.feature",
        {"video": "data/talk.bin"},
        executor="inline",
    )
    assert run.status == "passed", run.explain()
    expected = [
        hashlib.sha256(data[k : k + 4 * MB]).hexdigest() for k in range(0, len(data), 4 * MB)
    ]
    assert run.outputs("hashed")["results"] == expected and len(expected) == 3


def test_large_a_crash_while_hashing_chunks_and_a_resume_give_the_same_hashes(
    project: Path,
) -> None:
    make_video(project)
    engine = skein(project)
    inputs = {"video": "data/talk.bin"}
    first = engine.run(project / "features" / "chunks.feature", inputs, executor="inline")
    assert first.status == "passed", first.explain()
    assert first.id is not None
    assert interrupt_after(first, finished=2) >= 3  # the chunks after the first were left
    again = engine.resume(first.id, executor="inline")
    assert again.status == "passed", again.explain()
    assert again.outputs("hashed")["results"] == first.outputs("hashed")["results"]
