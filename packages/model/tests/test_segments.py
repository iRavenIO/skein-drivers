"""Timed segments of a transcription (T12.15)."""

from __future__ import annotations

from pathlib import Path
from typing import Any, cast

import httpx2 as httpx
import openai
import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test, fake

from skein_drivers_model.minimax import MiniMaxSpeech
from skein_drivers_model.openai import OpenAISpeech
from skein_drivers_model.speech import Segment, Speech

ENVIRON = {"SKEIN_DRIVERS__SPEECH__API_KEY": "sk-test-key-0123456789"}
# The shapes of the providers' docs (docs/providers.md).
MINIMAX: dict[str, Any] = {
    "text": "Hello. Hi there.",
    "duration": 12.744,
    "n_speakers": 2,
    "segments": [
        {"id": 0, "start": 0.1, "end": 1.66, "speaker": 0, "text": "Hello."},
        {"id": 1, "start": 2, "end": 6.1, "speaker": 1, "text": " Hi there."},
    ],
    "trace_id": "t",
}
WHISPER: dict[str, Any] = {
    "task": "transcribe",
    "language": "english",
    "duration": 12.744,
    "text": "Hello. Hi there.",
    "segments": [
        {
            "id": n, "seek": 0, "start": start, "end": end, "text": text, "tokens": [1],
            "temperature": 0.0, "avg_logprob": -0.2, "compression_ratio": 1.1,
            "no_speech_prob": 0.01,
        }
        for n, (start, end, text) in enumerate([(0.1, 1.66, " Hello."), (2.0, 6.1, " Hi there.")])
    ],
    "usage": {"type": "duration", "seconds": 13},
}  # fmt: skip
SEGMENTS = (Segment(0.1, 1.66, "Hello."), Segment(2.0, 6.1, "Hi there."))


def audio(tmp_path: Path) -> str:
    path = tmp_path / "call.mp3"
    path.write_bytes(b"ID3" + bytes(64))
    return str(path)


def make(tmp_path: Path, name: str, body: dict[str, Any], sent: list[str], **settings: Any) -> Any:
    def handler(request: httpx.Request) -> httpx.Response:
        sent.append(request.content.decode("latin-1"))
        return httpx.Response(200, json=body)

    transport = httpx.MockTransport(handler)
    if name == "minimax":
        speech: Any = driver_for_test(MiniMaxSpeech, tmp_path, settings, ENVIRON)
        speech._http = lambda: httpx.Client(transport=transport)
        return speech
    given = {"model": "whisper-1", **settings}
    speech = driver_for_test(OpenAISpeech, tmp_path, given, ENVIRON)
    client = openai.OpenAI(
        api_key="k", max_retries=0, http_client=httpx.Client(transport=transport)
    )
    speech._client = lambda: client
    return speech


@pytest.mark.parametrize(("name", "body"), [("minimax", MINIMAX), ("openai", WHISPER)])
def test_segments_when_asked(tmp_path: Path, name: str, body: dict[str, Any]) -> None:
    sent: list[str] = []
    found = make(tmp_path, name, body, sent).transcribe(audio(tmp_path), segments=True)
    assert found.segments == SEGMENTS
    assert found.text == "Hello. Hi there."
    assert found.duration_s == (12.744 if name == "minimax" else 13)
    assert found.language == ("" if name == "minimax" else "english")
    assert "verbose_json" in sent[0]
    assert ("timestamp_granularities" in sent[0]) is (name == "openai")


@pytest.mark.parametrize("name", ["minimax", "openai"])
def test_the_request_is_the_same_without_them(tmp_path: Path, name: str) -> None:
    sent: list[str] = []
    speech = make(tmp_path, name, {"text": "Hello."}, sent)
    assert speech.transcribe(audio(tmp_path)).segments == ()
    assert "verbose_json" not in sent[0] and "timestamp" not in sent[0]


def test_a_model_without_segments_fails_before_the_request(tmp_path: Path) -> None:
    sent: list[str] = []
    speech = make(tmp_path, "openai", {}, sent, model="gpt-transcribe")
    with pytest.raises(DriverError, match="openai gpt-transcribe gives no timed segments") as error:
        speech.transcribe(audio(tmp_path), segments=True)
    assert error.value.kind == "invalid_request" and not sent


def test_segments_that_cannot_be_read(tmp_path: Path) -> None:
    body = {"text": "Hello.", "segments": [{"start": 0.1, "text": "Hello."}]}
    with pytest.raises(DriverError, match="the segments cannot be read"):
        make(tmp_path, "minimax", body, []).transcribe(audio(tmp_path), segments=True)


def test_a_fake_builds_the_segments() -> None:
    script = {
        "transcribe": {
            "text": "Hello.", "language": "en", "duration_s": 2.0, "model": "fake",
            "segments": [{"start_s": 0.1, "end_s": 1.66, "text": "Hello."}],
        }
    }  # fmt: skip
    speech = cast(Speech, fake(Speech, script))
    assert speech.transcribe("x.wav", segments=True).segments == (Segment(0.1, 1.66, "Hello."),)
