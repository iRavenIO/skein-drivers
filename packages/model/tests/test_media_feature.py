"""T8.8: a feature that sends an image to `model` and a recording to `speech`, on fakes and on
OpenAIModel with a mocked API. The engine passes paths; the drivers read the files in the job."""

from __future__ import annotations

import base64
import json
import shutil
from pathlib import Path
from typing import Any

import httpx2 as httpx
import openai
import pytest
from skein.testing import driver_for_test, fake, run_feature

from skein_drivers_model import Model, Speech
from skein_drivers_model.minimax import MiniMaxModel
from skein_drivers_model.openai import OpenAIModel

PROJECT = Path(__file__).parent / "project"
FIXTURES = Path(__file__).parent.parent / "fixtures"
INPUTS = {"photo": "media/red-square.png", "call": "media/silence.wav"}


@pytest.fixture
def project(tmp_path: Path) -> Path:
    root = tmp_path / "project"
    shutil.copytree(PROJECT, root, ignore=shutil.ignore_patterns("__pycache__", ".runs"))
    return root


def run(root: Path, model: Any, speech: Any) -> Any:
    return run_feature(
        root / "features" / "look-and-listen.feature",
        INPUTS,
        drivers={"model": model, "speech": speech},
        root=root,
    )


def test_the_feature_runs_on_fakes(project: Path) -> None:
    model: Any = fake(Model, from_yaml=FIXTURES / "model.yaml")
    speech: Any = fake(Speech, from_yaml=FIXTURES / "speech.yaml")
    result = run(project, model, speech)
    assert result.status == "passed", result.explain()
    assert result.outputs("described") == {"description": "Hello from the fake.", "images": True}
    assert result.outputs("heard") == {"text": "Hello, I cannot log in.", "seconds": 3.2}
    [(_, described)] = [c for c in model.calls if c[0] == "complete"]
    assert [Path(p).name for p in described["images"]] == ["red-square.png"]
    [(_, heard)] = [c for c in speech.calls if c[0] == "transcribe"]
    assert Path(heard["audio"]).name == "silence.wav" and heard["language"] == "en"


def chat_answer(text: str) -> dict[str, Any]:
    return {
        "id": "x",
        "object": "chat.completion",
        "created": 1,
        "model": "m",
        "choices": [
            {"index": 0, "message": {"role": "assistant", "content": text}, "finish_reason": "stop"}
        ],
        "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2},
    }


@pytest.mark.parametrize("implementation", [OpenAIModel, MiniMaxModel])
def test_the_image_reaches_the_provider_from_the_job(project: Path, implementation: Any) -> None:
    sent: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        sent.append(json.loads(request.content))
        return httpx.Response(200, json=chat_answer("A red square."))

    model = driver_for_test(
        implementation,
        root=project,
        settings={"model": "m"},
        environ={"SKEIN_DRIVERS__MODEL__API_KEY": "k"},
    )
    client = openai.OpenAI(
        api_key="k", max_retries=0, http_client=httpx.Client(transport=httpx.MockTransport(handler))
    )
    model._client = lambda: client
    speech: Any = fake(Speech, from_yaml=FIXTURES / "speech.yaml")
    result = run(project, model, speech)
    assert result.status == "passed", result.explain()
    assert result.outputs("described")["description"] == "A red square."
    image, text = sent[0]["messages"][-1]["content"]
    png = (PROJECT / "media" / "red-square.png").read_bytes()
    assert image["image_url"]["url"] == "data:image/png;base64," + base64.b64encode(png).decode()
    assert text == {"type": "text", "text": "Describe this image in one sentence."}
