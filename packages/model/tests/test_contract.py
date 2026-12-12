"""The Model contract, its fake, and what the core does with a step that uses it (T4.1)."""

from __future__ import annotations

import dataclasses
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from skein import Skein
from skein.testing import contract_suite, fake, run_feature

from skein_drivers_model import Completion, Model

FIXTURE = Path(__file__).parent.parent / "fixtures" / "model.yaml"

TestFakeModel = contract_suite(Model, lambda: fake(Model, from_yaml=FIXTURE))

STEP = '''from skein import Result, then


@then(
    "ask the model {question}",
    drivers={"model": ["complete"]},
    outputs={"answer": str},
    dry_outputs={"answer": "dry answer"},
)
def ask(ctx, question):
    """Ask the model."""
    return Result(0, outputs={"answer": ctx.drivers.model.complete(question).text})
'''


@pytest.fixture
def project(tmp_path: Path) -> Path:
    root = tmp_path / "project"
    (root / "steps").mkdir(parents=True)
    (root / "features").mkdir()
    (root / "fixtures").mkdir()
    shutil.copy(FIXTURE, root / "fixtures" / "model.yaml")
    (root / "skein.toml").write_text(
        '[skein]\nfeatures = "features/"\n\n[use]\nsteps = ["steps/"]\n\n'
        '[drivers.model]\nuse = "fake:fixtures/model.yaml"\n'
        'contract = "skein_drivers_model:Model"\n'
    )
    (root / "steps" / "ask.py").write_text(STEP)
    (root / "features" / "ask.feature").write_text(
        "FEATURE: Ask\n\n  SCENARIO: Main\n    THEN ask the model hello\n      AS [asked]\n"
    )
    return root


def test_the_capabilities_are_idempotent_and_not_read_only() -> None:
    flags = {c.name: (c.read_only, c.idempotent) for c in Model.contract().capabilities}
    assert flags == {
        "complete": (False, True),
        "structured": (False, True),
        "embed": (False, True),
    }


def test_a_step_that_declares_only_model_is_safe(project: Path) -> None:
    plan = Skein(project).plan(project / "features" / "ask.feature")
    assert plan.problems == ()
    assert plan.plan is not None and [line.safe for line in plan.plan.lines] == [True]


def test_a_dry_run_skips_the_call_and_uses_the_dry_outputs(project: Path) -> None:
    model = fake(Model, from_yaml=FIXTURE)
    feature = project / "features" / "ask.feature"
    run = run_feature(feature, drivers={"model": model}, root=project, dry_run=True)
    assert run.status == "passed", run.explain()
    assert run.outputs("asked")["answer"] == "dry answer"
    assert model.calls == []
    real = run_feature(feature, drivers={"model": model}, root=project)
    assert real.outputs("asked")["answer"] == "Hello from the fake."
    assert [name for name, _ in model.calls] == ["complete"]


def test_the_fake_builds_completions_from_the_script() -> None:
    model = fake(Model, from_yaml=FIXTURE)
    first = model.structured("a", {"type": "object"})  # type: ignore[attr-defined]
    second = model.structured("b", {"type": "object"})  # type: ignore[attr-defined]
    assert isinstance(first, Completion) and isinstance(second, Completion)
    assert (first.data, second.data) == ({"label": "bug"}, {"label": "billing"})
    assert (first.model, first.input_tokens, first.output_tokens, first.stop_reason) == (
        "fake",
        10,
        3,
        "stop",
    )
    done = model.complete("hi")  # type: ignore[attr-defined]
    assert done.text == "Hello from the fake." and done.data is None


def test_completion_is_a_frozen_dataclass() -> None:
    value = Completion("t", None, "m", 1, 2, "stop")
    assert dataclasses.is_dataclass(value)
    with pytest.raises(dataclasses.FrozenInstanceError):
        value.text = "x"  # type: ignore[misc]


def test_the_package_imports_without_a_provider_sdk() -> None:
    code = (
        "import sys\n"
        "sys.modules['openai'] = None\n"
        "sys.modules['anthropic'] = None\n"
        "import skein_drivers_model\n"
        "from skein_drivers_model import Model, Completion\n"
        "assert not [m for m in sys.modules if m.split('.')[0] in ('openai', 'anthropic')"
        " and sys.modules[m] is not None]\n"
        "print('ok')\n"
    )
    done = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert done.returncode == 0 and done.stdout.strip() == "ok", done.stderr
