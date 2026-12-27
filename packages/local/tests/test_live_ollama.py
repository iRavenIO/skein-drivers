"""A real Ollama and a real model. Deselected by default; run with `-m live` on a machine that has
the command `ollama`. It downloads the model named below (about 271 MB)."""

from __future__ import annotations

import os
import shutil
from pathlib import Path

import pytest
from skein.testing import run_flow
from skein.testing.services import free_port

PROJECT = Path(__file__).parent / "project"
MODEL = os.environ.get("SKEIN_OLLAMA_TEST_MODEL", "smollm2:135m")

pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(
        shutil.which("ollama") is None,
        reason=f"the command ollama is not installed; the test would download {MODEL} (271 MB)",
    ),
]


def test_live_a_flow_asks_a_real_model() -> None:
    result = run_flow(
        PROJECT / "flows" / "ask.skein",
        {"text": "Say hello."},
        settings={
            "services.assistant.model": MODEL,
            "services.assistant.port": free_port(),
        },
        root=PROJECT,
    )
    assert result.status == "passed", result.explain()
    assert result.outputs("answer")["text"].strip()
