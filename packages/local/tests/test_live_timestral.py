"""One forecast with the real Timestral-5M. Deselected by default; run with `-m live` where the
extra `transformers` and the package `timestral` are installed. It downloads the model (21 MB),
under Mistral's licence (docs/local.md · The licence of Timestral)."""

from __future__ import annotations

from importlib.util import find_spec
from pathlib import Path

import pytest
from skein.testing import run_flow
from skein.testing.services import free_port

PROJECT = Path(__file__).parent / "project"

pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(
        find_spec("timestral") is None,
        reason="skein-drivers-local[transformers] and timestral are not installed; "
        "the test would download Timestral-5M (21 MB)",
    ),
]


def test_live_a_flow_forecasts_with_timestral() -> None:
    sales = [100.0 + 10 * (day % 7) for day in range(140)]
    result = run_flow(
        PROJECT / "flows" / "predict.skein",
        {"sales": sales},
        settings={"services.trend.port": free_port()},
        root=PROJECT,
    )
    assert result.status == "passed", result.explain()
    found = result.outputs("next")
    assert found["model"] == "mistralai/Timestral-5M@bdd20cfc15a3"
    assert all(90 < value < 170 for value in found["middle"])
