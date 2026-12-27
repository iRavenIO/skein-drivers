"""Live calls to the real decision services. Deselected by default; run with `-m live`. Each
service needs `SKEIN_LIVE_<SERVICE>_KEY` and `SKEIN_LIVE_<SERVICE>_MODEL`; without them its
tests are skipped."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_decide import Decide, Question
from skein_drivers_decide.openai import OpenAIDecide
from skein_drivers_decide.typesafe import OpenRouterDecide, PerplexityDecide, TypeSafeDecide

pytestmark = pytest.mark.live
SERVICES = {
    "TYPESAFE": TypeSafeDecide,
    "OPENAI": OpenAIDecide,
    "OPENROUTER": OpenRouterDecide,
    "PERPLEXITY": PerplexityDecide,
}
TICKET = "My card was charged twice this month and I want the money back."


@pytest.fixture(params=list(SERVICES))
def service(request: pytest.FixtureRequest, tmp_path: Path) -> Decide:
    names = [f"SKEIN_LIVE_{request.param}_{part}" for part in ("KEY", "MODEL")]
    key, model = (os.environ.get(name, "") for name in names)
    if not key or not model:
        pytest.skip(f"{' and '.join(names)} not set")
    return driver_for_test(
        SERVICES[request.param],
        root=tmp_path,
        settings={"model": model},
        environ={"SKEIN_DRIVERS__DECIDE__API_KEY": key},
    )


def test_live_every_type_of_question(service: Decide) -> None:
    decision = service.decide(
        TICKET,
        {
            "kind": Question("choice", ("billing", "bug", "praise"), "What is the ticket about?"),
            "refund": Question("yes_no", instructions="Does the customer ask for money back?"),
            "anger": Question("scale", ("calm", "annoyed", "furious"), "How angry is it?"),
        },
    )
    assert decision["kind"].answer == "billing"
    assert decision["refund"].answer == "yes"
    for answer in decision.values():
        assert abs(sum(answer.probs.values()) - 1) < 0.02
