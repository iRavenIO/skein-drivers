"""The Search contract, its fake, and what the core does with a step that uses it (T6.1)."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest
from skein import Skein
from skein.testing import contract_suite, fake

from skein_drivers_search import Passage, Search

FIXTURE = Path(__file__).parent.parent / "fixtures" / "search.yaml"

TestFakeSearch = contract_suite(Search, lambda: fake(Search, from_yaml=FIXTURE))

STEP = '''from skein import Result, then


@then(
    "find the passages about {text} in {index}",
    drivers={"search": ["query"]},
    outputs={"count": int},
)
def find(ctx, text, index):
    """Query an index."""
    return Result(0, outputs={"count": len(ctx.drivers.search.query(index, text))})
'''


@pytest.fixture
def project(tmp_path: Path) -> Path:
    root = tmp_path / "project"
    (root / "steps").mkdir(parents=True)
    (root / "features").mkdir()
    (root / "fixtures").mkdir()
    shutil.copy(FIXTURE, root / "fixtures" / "search.yaml")
    (root / "skein.toml").write_text(
        '[skein]\nfeatures = "features/"\n\n[use]\nsteps = ["steps/"]\n\n'
        '[drivers.search]\nuse = "fake:fixtures/search.yaml"\n'
        'contract = "skein_drivers_search:Search"\n'
    )
    (root / "steps" / "find.py").write_text(STEP)
    (root / "features" / "find.feature").write_text(
        "FEATURE: Find\n\n  SCENARIO: Main\n"
        "    THEN find the passages about refunds in out/search\n"
    )
    return root


def test_the_capabilities_and_their_flags() -> None:
    flags = {c.name: (c.read_only, c.idempotent) for c in Search.contract().capabilities}
    assert flags == {"build": (False, True), "query": (True, True)}


def test_a_step_that_declares_only_search_is_safe(project: Path) -> None:
    plan = Skein(project).plan(project / "features" / "find.feature")
    assert plan.problems == ()
    assert plan.plan is not None and [line.safe for line in plan.plan.lines] == [True]


def test_the_fake_builds_passages_from_the_script() -> None:
    search = fake(Search, from_yaml=FIXTURE)
    hits = search.query("out/search", "refunds", 2)  # type: ignore[attr-defined]
    assert hits == [
        Passage("docs/refunds.md", 0, 120, "Refunds are paid within 14 days.", 2.4),
        Passage("docs/billing.md", 40, 160, "Invoices are sent on the first day.", 1.1),
    ]
    assert search.build(["docs/a.md"], "out") == "out/search"  # type: ignore[attr-defined]


def test_a_passage_is_a_frozen_dataclass() -> None:
    import dataclasses

    value = Passage("a.md", 0, 5, "hello", 1.0)
    assert dataclasses.is_dataclass(value)
    with pytest.raises(dataclasses.FrozenInstanceError):
        value.score = 2.0  # type: ignore[misc]
