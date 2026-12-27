from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, fake, run_flow

from skein_drivers_decide import Decide, Question

HERE = Path(__file__).parent
FIXTURE = HERE.parent / "fixtures" / "decide.yaml"

# contract_suite returns a test class; pytest collects it by its name.
TestFakeDecide = contract_suite(Decide, lambda: fake(Decide, from_yaml=FIXTURE), samples=FIXTURE)


@pytest.mark.parametrize(
    ("questions", "message"),
    [
        ({}, "at least one question"),
        ({"a b": Question("yes_no")}, "a name is 1 to 64 letters"),
        ({"q": Question("maybe")}, "type is choice, yes_no or scale, not 'maybe'"),  # type: ignore[arg-type]
        ({"q": Question("choice", ("one",))}, "choice needs 2 to 255 options"),
        ({"q": Question("scale", tuple("abcdefghijk"))}, "scale needs 2 to 10 options"),
        ({"q": Question("choice", ("a", "b", "a"))}, "an option appears twice"),
        ({"q": Question("choice", ("a", " "))}, "an option is a text that is not empty"),
        ({"q": Question("yes_no", ("yes", "no"))}, "yes_no takes no options"),
        ({"q": Question("choice", ("a", "b"), criteria={"c": "x"})}, "criteria for 'c'"),
        ({"q": {"type": "yes_no", "option": []}}, "unknown field 'option'"),
        ({"q": {"options": ["a", "b"]}}, "it has no type"),
        ({"q": "is it?"}, "give a Question, not str"),
    ],
)
def test_what_the_contract_refuses(questions: Any, message: str) -> None:
    with pytest.raises(DriverError) as error:
        fake(Decide, from_yaml=FIXTURE).decide("state", questions)  # type: ignore[attr-defined]
    assert message in error.value.message
    assert (error.value.kind, error.value.retryable) == ("invalid_request", False)


def test_a_feature_runs_on_the_fake() -> None:
    result = run_flow(
        HERE / "project" / "flows" / "triage.skein",
        {"text": "charged twice"},
        drivers={"decide": fake(Decide, from_yaml=FIXTURE)},
        root=HERE / "project",
    )
    assert result.status == "passed", result.explain()
    assert result.outputs("ticket") == {"kind": "billing", "confidence": 0.9}
