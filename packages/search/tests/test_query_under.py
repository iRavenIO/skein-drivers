"""A query under a folder of the sources (T12.4)."""

from __future__ import annotations

from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_search.local import LocalSearch

TEXTS = {
    "data/visa/limits.md": "The card limit is raised after a call. The limit is per card.",
    "data/visa/lost.md": "A lost card is blocked at once.",
    "data/visa2/old.md": "The old card limit no longer applies to a card.",
    "data/mastercard/limits.md": "The card limit of a new card is low.",
    "data/faq.md": "Which card has a limit?",
}
QUESTION = "card limit"


@pytest.fixture
def built(tmp_path: Path) -> tuple[LocalSearch, str]:
    for name, text in TEXTS.items():
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"# {path.stem}\n\n{text}\n", encoding="utf-8")
    search = driver_for_test(LocalSearch, root=tmp_path)
    return search, search.build(sorted(TEXTS), "out")


def test_only_the_folder_in_the_same_order(built: tuple[LocalSearch, str]) -> None:
    search, index = built
    everything = search.query(index, QUESTION, k=20)
    assert len(everything) == len(TEXTS)
    visa = search.query(index, QUESTION, k=20, under="data/visa")
    assert {p.source for p in visa} == {"data/visa/limits.md", "data/visa/lost.md"}
    # The same passages with the same scores: the statistics are those of the whole index.
    assert visa == [p for p in everything if p.source.startswith("data/visa/")]


def test_k_counts_the_passages_of_the_folder(built: tuple[LocalSearch, str]) -> None:
    search, index = built
    for folder in ("data/visa", "data/visa2", "data/mastercard"):
        assert len(search.query(index, QUESTION, k=1, under=folder)) == 1


@pytest.mark.parametrize(
    "under", ["data/visa", "data/visa/", "./data/visa", "./data//visa/", "data/x/../visa"]
)
def test_the_forms_of_a_prefix(built: tuple[LocalSearch, str], under: str) -> None:
    search, index = built
    assert len(search.query(index, QUESTION, k=20, under=under)) == 2


def test_a_list_of_folders(built: tuple[LocalSearch, str]) -> None:
    search, index = built
    found = search.query(index, QUESTION, k=20, under=["data/visa2", "data/mastercard"])
    assert {p.source for p in found} == {"data/visa2/old.md", "data/mastercard/limits.md"}


def test_one_document_and_the_whole_index(built: tuple[LocalSearch, str]) -> None:
    search, index = built
    assert [p.source for p in search.query(index, QUESTION, under="data/faq.md")] == ["data/faq.md"]
    everything = search.query(index, QUESTION, k=20)
    assert search.query(index, QUESTION, k=20, under=".") == everything
    assert search.query(index, QUESTION, k=20, under=None) == everything


def test_nothing_under_the_folder_is_an_empty_answer(built: tuple[LocalSearch, str]) -> None:
    search, index = built
    assert search.query(index, QUESTION, under="data/amex") == []
    assert search.query(index, QUESTION, under=[]) == []


def test_sources_given_with_a_dot(tmp_path: Path) -> None:
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs/a.md").write_text("A card.\n", encoding="utf-8")
    search = driver_for_test(LocalSearch, root=tmp_path)
    index = search.build(["./docs/a.md"], "out")
    assert [p.source for p in search.query(index, "card", under="docs")] == ["./docs/a.md"]


@pytest.mark.parametrize("folder", ["data/visa", "./data/visa/", "absolute"])
def test_sources_given_as_absolute_paths(tmp_path: Path, folder: str) -> None:
    for name in ("data/visa/a.md", "data/visa2/b.md"):
        (tmp_path / name).parent.mkdir(parents=True)
        (tmp_path / name).write_text("A card.\n", encoding="utf-8")
    search = driver_for_test(LocalSearch, root=tmp_path)
    paths = [str(tmp_path / name) for name in ("data/visa/a.md", "data/visa2/b.md")]
    index = search.build(paths, "out")
    under = str(tmp_path / "data/visa") if folder == "absolute" else folder
    assert [p.source for p in search.query(index, "card", under=under)] == paths[:1]
