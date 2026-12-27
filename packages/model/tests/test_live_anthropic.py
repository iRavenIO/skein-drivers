"""Live calls to the real Anthropic API. Deselected by default; run with `-m live` and the
variables `SKEIN_DRIVERS__CLAUDE__API_KEY` and `SKEIN_DRIVERS__CLAUDE__MODEL` set (the binding
is called `claude`, so that it can live beside an OpenAI binding called `model`)."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_model.anthropic import AnthropicModel

pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(
        not (
            os.environ.get("SKEIN_DRIVERS__CLAUDE__API_KEY")
            and os.environ.get("SKEIN_DRIVERS__CLAUDE__MODEL")
        ),
        reason="SKEIN_DRIVERS__CLAUDE__API_KEY and SKEIN_DRIVERS__CLAUDE__MODEL are not set",
    ),
]


def driver(tmp_path: Path) -> AnthropicModel:
    # The helper reads a driver's settings at `drivers.model`: give it the `claude` ones.
    environ = {
        name.replace("__CLAUDE__", "__MODEL__"): value
        for name, value in os.environ.items()
        if name.startswith("SKEIN_DRIVERS__CLAUDE__")
    }
    return driver_for_test(AnthropicModel, root=tmp_path, environ=environ)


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
