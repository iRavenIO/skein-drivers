"""Live calls to the real OpenAI API. Deselected by default; run with `-m live` and the
variables `SKEIN_DRIVERS__MODEL__API_KEY` and `SKEIN_DRIVERS__MODEL__MODEL` set."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_model.openai import OpenAIModel

pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(
        not (
            os.environ.get("SKEIN_DRIVERS__MODEL__API_KEY")
            and os.environ.get("SKEIN_DRIVERS__MODEL__MODEL")
        ),
        reason="SKEIN_DRIVERS__MODEL__API_KEY and SKEIN_DRIVERS__MODEL__MODEL are not set",
    ),
]


def driver(tmp_path: Path) -> OpenAIModel:
    return driver_for_test(
        OpenAIModel,
        root=tmp_path,
        environ={
            name: value
            for name, value in os.environ.items()
            if name.startswith("SKEIN_DRIVERS__MODEL__")
        },
    )


def test_live_complete(tmp_path: Path) -> None:
    answer = driver(tmp_path).complete("Reply with the single word: ready", max_tokens=200)
    assert answer.text.strip() and answer.input_tokens > 0 and answer.output_tokens > 0


def test_live_structured(tmp_path: Path) -> None:
    schema = {
        "type": "object",
        "properties": {"label": {"type": "string", "enum": ["bug", "billing"]}},
        "required": ["label"],
    }
    answer = driver(tmp_path).structured(
        "Classify: my invoice shows the wrong amount.", schema, max_tokens=200
    )
    assert answer.data["label"] in ("bug", "billing")
