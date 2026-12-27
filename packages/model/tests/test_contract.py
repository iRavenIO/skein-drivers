"""The Model contract, its fake, and what the core does with a step that uses it (T4.1)."""

from __future__ import annotations

import dataclasses
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest
from skein import Skein
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test, fake, run_flow

from skein_drivers_model import Completion, Model
from skein_drivers_model.anthropic import AnthropicModel

FIXTURE = Path(__file__).parent.parent / "fixtures" / "model.yaml"

SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {"label": {"type": "string"}},
    "required": ["label"],
}

TestFakeModel = contract_suite(Model, lambda: fake(Model, from_yaml=FIXTURE), samples=FIXTURE)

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
    (root / "flows").mkdir()
    (root / "fixtures").mkdir()
    shutil.copy(FIXTURE, root / "fixtures" / "model.yaml")
    (root / "skein.toml").write_text(
        '[skein]\nflows = "flows/"\n\n[use]\nsteps = ["steps/"]\n\n'
        '[drivers.model]\nuse = "fake:fixtures/model.yaml"\n'
        'contract = "skein_drivers_model:Model"\n'
    )
    (root / "steps" / "ask.py").write_text(STEP)
    (root / "flows" / "ask.skein").write_text(
        "FLOW: Ask\n\n  SCENARIO: Main\n    THEN ask the model hello\n      AS [asked]\n"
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
    plan = Skein(project).plan(project / "flows" / "ask.skein")
    assert plan.problems == ()
    assert plan.plan is not None and [line.safe for line in plan.plan.lines] == [True]


def test_a_dry_run_skips_the_call_and_uses_the_dry_outputs(project: Path) -> None:
    model = fake(Model, from_yaml=FIXTURE)
    feature = project / "flows" / "ask.skein"
    run = run_flow(feature, drivers={"model": model}, root=project, dry_run=True)
    assert run.status == "passed", run.explain()
    assert run.outputs("asked")["answer"] == "dry answer"
    assert model.calls == []
    real = run_flow(feature, drivers={"model": model}, root=project)
    assert real.outputs("asked")["answer"] == "Hello from the fake."
    assert [name for name, _ in model.calls] == ["complete"]


def test_the_fake_builds_completions_from_the_script() -> None:
    model = fake(Model, from_yaml=FIXTURE)
    first = model.structured("a", SCHEMA)  # type: ignore[attr-defined]
    second = model.structured("b", SCHEMA)  # type: ignore[attr-defined]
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


# ---- the checks before a call (T12.2) -------------------------------------------------------

BAD_CALLS: list[tuple[str, dict[str, Any], str]] = [
    ("structured", {"schema": {**SCHEMA, "format": "x"}}, "keyword 'format' is not allowed"),
    ("structured", {"schema": {"type": "string"}}, "the top of the schema must be an object"),
    ("structured", {"schema": SCHEMA, "name": "has space"}, "the name 'has space' must be"),
    ("complete", {"history": [{"role": "system", "content": "no"}]}, "history takes turns"),
    ("complete", {"tools": [{"name": "weather"}]}, "the tool 'weather' has no parameters"),
]


@pytest.mark.parametrize(("capability", "given", "message"), BAD_CALLS)
def test_a_fake_refuses_what_the_provider_class_refuses(
    tmp_path: Path, capability: str, given: dict[str, Any], message: str
) -> None:
    scripted = fake(Model, from_yaml=FIXTURE)
    real = driver_for_test(
        AnthropicModel,
        root=tmp_path,
        settings={"model": "m"},
        environ={"SKEIN_DRIVERS__MODEL__API_KEY": "sk-test"},
    )
    real._client = None  # type: ignore[assignment, method-assign]  # a request would fail
    errors = []
    for driver in (scripted, real):
        with pytest.raises(DriverError, match=message) as error:
            getattr(driver, capability)("a prompt", **given)
        assert error.value.kind == "invalid_request"
        errors.append(str(error.value))
    assert errors[0] == errors[1]
    assert scripted.calls == []


def test_a_fake_refuses_empty_texts() -> None:
    scripted = fake(Model, from_yaml=FIXTURE)
    for texts in ([], ["a", ""]):
        with pytest.raises(DriverError, match="text"):
            scripted.embed(texts)  # type: ignore[attr-defined]


def test_a_scripted_answer_must_fit_the_schema() -> None:
    scripted = fake(Model, from_yaml=FIXTURE)
    schema = {**SCHEMA, "properties": {"label": {"type": "string", "enum": ["other"]}}}
    with pytest.raises(DriverError, match="does not match its schema"):
        scripted.structured("a", schema)  # type: ignore[attr-defined]
