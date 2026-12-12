"""Live calls with images and audio to the real APIs (T8.8), and MiniMax's structured answer
(T9.2). Deselected by default; run with
`-m live`. Each test is skipped unless the variables of its binding are set:

| Test | Variables |
|---|---|
| OpenAI images | `SKEIN_DRIVERS__MODEL__API_KEY`, `SKEIN_DRIVERS__MODEL__MODEL` |
| Anthropic images | `SKEIN_DRIVERS__CLAUDE__API_KEY`, `SKEIN_DRIVERS__CLAUDE__MODEL` |
| MiniMax images | `SKEIN_DRIVERS__MINIMAX__API_KEY`, `SKEIN_DRIVERS__MINIMAX__MODEL` |
| OpenAI speech | `SKEIN_DRIVERS__SPEECH__API_KEY`, `SKEIN_DRIVERS__SPEECH__MODEL` |
| MiniMax speech | `SKEIN_DRIVERS__MINIMAX_SPEECH__API_KEY` |
| tool calls | as images, per provider |
| OpenAI embeddings | as OpenAI images, and `SKEIN_DRIVERS__MODEL__EMBEDDING_MODEL` |
| OpenAI speak | as OpenAI speech, and `SKEIN_DRIVERS__SPEECH__SPEAK_MODEL`, `..._VOICE` |
| MiniMax speak | `SKEIN_DRIVERS__MINIMAX_SPEECH__API_KEY`, `..._SPEAK_MODEL`, `..._VOICE` |
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pytest
from skein.testing import driver_for_test

from skein_drivers_model.anthropic import AnthropicModel
from skein_drivers_model.minimax import MiniMaxModel, MiniMaxSpeech
from skein_drivers_model.openai import OpenAIModel, OpenAISpeech

MEDIA = Path(__file__).parent / "project" / "media"
pytestmark = pytest.mark.live


def binding(tmp_path: Path, cls: type, prefix: str, target: str, needed: list[str]) -> Any:
    """A driver whose settings come from `SKEIN_DRIVERS__<prefix>__*`, given to it as its own
    binding's variables (`SKEIN_DRIVERS__<target>__*`); skipped without the needed ones."""
    missing = [n for n in needed if not os.environ.get(f"SKEIN_DRIVERS__{prefix}__{n}")]
    if missing:
        pytest.skip(f"SKEIN_DRIVERS__{prefix}__{', '.join(missing)} not set")
    environ = {
        name.replace(f"__{prefix}__", f"__{target}__"): value
        for name, value in os.environ.items()
        if name.startswith(f"SKEIN_DRIVERS__{prefix}__")
    }
    return driver_for_test(cls, root=tmp_path, environ=environ)


@pytest.mark.parametrize(
    ("cls", "prefix"),
    [(OpenAIModel, "MODEL"), (AnthropicModel, "CLAUDE"), (MiniMaxModel, "MINIMAX")],
)
def test_live_an_image(tmp_path: Path, cls: type, prefix: str) -> None:
    model = binding(tmp_path, cls, prefix, "MODEL", ["API_KEY", "MODEL"])
    answer = model.complete(
        "What colour is this square? Answer with one word.",
        images=[str(MEDIA / "red-square.png")],
        max_tokens=0,
    )
    assert "red" in answer.text.lower()


@pytest.mark.parametrize(
    ("cls", "prefix", "needed"),
    [
        (OpenAISpeech, "SPEECH", ["API_KEY", "MODEL"]),
        (MiniMaxSpeech, "MINIMAX_SPEECH", ["API_KEY"]),
    ],
)
def test_live_a_transcription(tmp_path: Path, cls: type, prefix: str, needed: list[str]) -> None:
    speech = binding(tmp_path, cls, prefix, "SPEECH", needed)
    result = speech.transcribe(str(MEDIA / "silence.wav"), language="en")
    assert isinstance(result.text, str) and result.model


def test_live_a_structured_answer_on_minimax(tmp_path: Path) -> None:
    model = binding(tmp_path, MiniMaxModel, "MINIMAX", "MODEL", ["API_KEY", "MODEL"])
    schema = {
        "type": "object",
        "properties": {"label": {"type": "string", "enum": ["bug", "billing"]}},
        "required": ["label"],
    }
    answer = model.structured("Classify: my invoice shows the wrong amount.", schema)
    assert answer.data["label"] in ("bug", "billing")


# ---- Stage 10: tools, embeddings, text to speech --------------------------------------------

WEATHER = {
    "name": "weather",
    "description": "The current weather in a city.",
    "parameters": {
        "type": "object",
        "properties": {"city": {"type": "string"}},
        "required": ["city"],
    },
}


@pytest.mark.parametrize(
    ("cls", "prefix"),
    [(OpenAIModel, "MODEL"), (AnthropicModel, "CLAUDE"), (MiniMaxModel, "MINIMAX")],
)
def test_live_a_tool_call(tmp_path: Path, cls: type, prefix: str) -> None:
    model = binding(tmp_path, cls, prefix, "MODEL", ["API_KEY", "MODEL"])
    answer = model.complete("What is the weather in Paris? Use the tool.", tools=[WEATHER])
    assert [call.name for call in answer.calls] == ["weather"]
    assert "paris" in answer.calls[0].arguments["city"].lower()


def test_live_embeddings_on_openai(tmp_path: Path) -> None:
    model = binding(
        tmp_path, OpenAIModel, "MODEL", "MODEL", ["API_KEY", "MODEL", "EMBEDDING_MODEL"]
    )
    answer = model.embed(["a cat", "a dog"])
    assert len(answer.vectors) == 2 and len(answer.vectors[0]) > 0


@pytest.mark.parametrize(
    ("cls", "prefix", "needed"),
    [
        (OpenAISpeech, "SPEECH", ["API_KEY", "MODEL", "SPEAK_MODEL", "VOICE"]),
        (MiniMaxSpeech, "MINIMAX_SPEECH", ["API_KEY", "SPEAK_MODEL", "VOICE"]),
    ],
)
def test_live_speak(tmp_path: Path, cls: type, prefix: str, needed: list[str]) -> None:
    speech = binding(tmp_path, cls, prefix, "SPEECH", needed)
    out = tmp_path / "out"
    out.mkdir()
    spoken = speech.speak("Hello from Skein.", str(out / "hello.mp3"))
    assert spoken.bytes > 0 and (out / "hello.mp3").stat().st_size == spoken.bytes
