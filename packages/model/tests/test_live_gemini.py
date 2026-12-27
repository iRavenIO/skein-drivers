"""Live calls to the real Gemini API. Deselected by default; run with `-m live` and the
variables `SKEIN_DRIVERS__GEMINI__API_KEY` and `SKEIN_DRIVERS__GEMINI__MODEL` set."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
from skein.testing import driver_for_test

from skein_drivers_model.gemini import GeminiModel

NEEDED = ("SKEIN_DRIVERS__GEMINI__API_KEY", "SKEIN_DRIVERS__GEMINI__MODEL")
pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(
        not all(os.environ.get(name) for name in NEEDED), reason=f"{' and '.join(NEEDED)} not set"
    ),
]


def driver(folder: Path) -> GeminiModel:
    environ = {
        name.replace("__GEMINI__", "__MODEL__"): value
        for name, value in os.environ.items()
        if name.startswith("SKEIN_DRIVERS__GEMINI__")
    }
    return driver_for_test(GeminiModel, root=folder, environ=environ)


def test_live_complete(tmp_path: Path) -> None:
    answer = driver(tmp_path).complete("Reply with the single word: ready")
    assert answer.text.strip() and answer.input_tokens > 0


def test_live_structured(tmp_path: Path) -> None:
    schema = {
        "type": "object",
        "properties": {"label": {"type": ["string", "null"], "enum": ["bug", "billing", None]}},
        "required": ["label"],
    }
    answer = driver(tmp_path).structured("Classify: my invoice is wrong.", schema)
    assert answer.data["label"] in ("bug", "billing", None)
