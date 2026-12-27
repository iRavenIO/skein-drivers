"""T8.6: `OpenAISpeech` (docs/speech.md · Settings · OpenAI), on a mocked transport."""

from __future__ import annotations

import re
from collections.abc import Callable
from pathlib import Path
from typing import Any

import httpx2 as httpx
import openai
import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_model import Transcript
from skein_drivers_model.media import MB, OPENAI_AUDIO, load_audio
from skein_drivers_model.openai import OpenAISpeech

KEY = "sk-test-key-0123456789"
Handler = Callable[[httpx.Request], httpx.Response]
WAV = b"RIFF\x24\x00\x00\x00WAVEfmt " + b"\x00" * 24


def make(tmp_path: Path, handler: Handler, **settings: Any) -> Any:
    driver = driver_for_test(
        OpenAISpeech,
        root=tmp_path,
        settings={"model": "gpt-transcribe", **settings},
        environ={"SKEIN_DRIVERS__SPEECH__API_KEY": KEY},
    )
    http = httpx.Client(transport=httpx.MockTransport(handler))
    client = openai.OpenAI(api_key=KEY, max_retries=0, http_client=http)
    driver._client = lambda: client  # type: ignore[method-assign]
    return driver


def audio(tmp_path: Path, name: str = "call.wav", data: bytes = WAV) -> str:
    path = tmp_path / name
    path.write_bytes(data)
    return str(path)


def fields(request: httpx.Request) -> dict[str, list[str]]:
    """The text fields of a multipart body, by name; the file as its file name."""
    body = request.content.decode("latin-1")
    found: dict[str, list[str]] = {}
    for part in body.split("--" + request.headers["content-type"].split("boundary=")[1]):
        match = re.search(r'name="([^"]+)"(?:; filename="([^"]+)")?\r\n(?:[^\r]+\r\n)*\r\n', part)
        if not match:
            continue
        value = match.group(2) or part[match.end() :].removesuffix("\r\n")
        found.setdefault(match.group(1), []).append(value)
    return found


def answer(body: dict[str, Any]) -> Handler:
    return lambda request: httpx.Response(200, json=body)


def test_the_features_of_the_docs() -> None:
    assert OpenAISpeech.features == frozenset({"transcribe", "prompt", "segments", "speak"})


def test_a_transcription_with_a_hint_and_a_prompt(tmp_path: Path) -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json={"text": "Bonjour.", "languages": [{"code": "fr"}]})

    speech = make(tmp_path, handler)
    result = speech.transcribe(audio(tmp_path), language="fr", prompt="A support call.")
    assert result == Transcript("Bonjour.", "fr", 0.0, "gpt-transcribe")
    [request] = seen
    assert request.url.path == "/v1/audio/transcriptions"
    sent = fields(request)
    assert sent["model"] == ["gpt-transcribe"] and sent["file"] == ["call.wav"]
    assert sent["response_format"] == ["json"] and sent["prompt"] == ["A support call."]
    assert sent["languages[]"] == ["fr"] and "language" not in sent


def test_a_deprecated_model_gets_the_singular_language(tmp_path: Path) -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json={"text": "Hello."})

    make(tmp_path, handler, model="whisper-1").transcribe(audio(tmp_path), language="en")
    sent = fields(seen[0])
    assert sent["language"] == ["en"] and "languages[]" not in sent


def test_no_hint_and_no_prompt_send_neither(tmp_path: Path) -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json={"text": "Hi.", "languages": []})

    result = make(tmp_path, handler).transcribe(audio(tmp_path))
    sent = fields(seen[0])
    assert not {"language", "languages[]", "prompt"} & set(sent)
    assert result.language == ""  # no hint, nothing found


def test_the_hint_is_the_language_when_none_is_reported(tmp_path: Path) -> None:
    speech = make(tmp_path, answer({"text": "Hallo."}))
    assert speech.transcribe(audio(tmp_path), language="de").language == "de"


def test_the_duration_comes_from_usage(tmp_path: Path) -> None:
    body = {"text": "Hi.", "usage": {"type": "duration", "seconds": 4.5}}
    assert make(tmp_path, answer(body)).transcribe(audio(tmp_path)).duration_s == 4.5
    tokens = {"type": "tokens", "input_tokens": 3, "output_tokens": 2, "total_tokens": 5}
    body = {"text": "Hi.", "usage": tokens}
    speech = make(tmp_path, answer(body))
    calls: list[Any] = []
    speech.recorder = lambda call, error: calls.append(call)
    assert speech.transcribe(audio(tmp_path)).duration_s == 0.0
    assert [(call.input_tokens, call.output_tokens) for call in calls] == [(3, 2)]


def never(request: httpx.Request) -> httpx.Response:
    raise AssertionError("no request expected")


def test_the_checks_before_any_request(tmp_path: Path) -> None:
    speech = make(tmp_path, never)
    cases = [
        (str(tmp_path / "missing.mp3"), "missing.mp3 is not a file"),
        (audio(tmp_path, "notes.txt", b"text"), "notes.txt: openai takes flac, m4a, mp3"),
        (audio(tmp_path, "song.aiff"), "song.aiff: openai takes"),
    ]
    for path, message in cases:
        with pytest.raises(DriverError, match=message) as error:
            speech.transcribe(path)
        assert error.value.retryable is False


def test_the_size_at_its_edge(tmp_path: Path) -> None:
    assert OPENAI_AUDIO.limit == 25 * MB
    exact = audio(tmp_path, "exact.mp3", b"\x00" * 100)
    over = audio(tmp_path, "over.mp3", b"\x00" * 101)
    small = OPENAI_AUDIO.__class__(formats=OPENAI_AUDIO.formats, limit=100)
    assert load_audio(exact, small, "openai").data == b"\x00" * 100
    with pytest.raises(DriverError, match="over.mp3 is 101 bytes; openai takes at most 100"):
        load_audio(over, small, "openai")


def test_the_extension_is_read_in_any_letter_case(tmp_path: Path) -> None:
    assert load_audio(audio(tmp_path, "CALL.MP3"), OPENAI_AUDIO, "openai").name == "CALL.MP3"


@pytest.mark.parametrize(
    ("status", "retryable"), [(429, True), (500, True), (400, False), (401, False)]
)
def test_status_errors(tmp_path: Path, status: int, retryable: bool) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(status, json={"error": {"message": f"bad {KEY}", "type": "x"}})

    with pytest.raises(DriverError, match=f"openai gpt-transcribe: status {status}") as error:
        make(tmp_path, handler).transcribe(audio(tmp_path))
    assert error.value.retryable is retryable and KEY not in str(error.value)


def test_a_timeout_can_be_retried(tmp_path: Path) -> None:
    def slow(request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("slow", request=request)

    with pytest.raises(DriverError, match="timed out") as error:
        make(tmp_path, slow).transcribe(audio(tmp_path))
    assert error.value.retryable is True


def test_the_log_record_and_metrics(tmp_path: Path) -> None:
    body = {"text": "Hi.", "usage": {"type": "duration", "seconds": 2.0}}
    speech = make(tmp_path, answer(body))
    speech.transcribe(audio(tmp_path))
    speech.transcribe(audio(tmp_path))
    [first, _] = speech.log.records
    assert set(first["fields"]) == {
        "provider", "model", "capability", "bytes", "duration_s", "duration_ms",
    }  # fmt: skip
    assert first["fields"]["bytes"] == len(WAV) and first["fields"]["provider"] == "openai"
    assert speech.metrics.values == {"speech_calls": 2, "speech_audio_seconds": 4.0}


def test_the_real_client_does_not_retry(tmp_path: Path) -> None:
    real = driver_for_test(
        OpenAISpeech,
        root=tmp_path,
        settings={"model": "m", "timeout_s": 9.0},
        environ={"SKEIN_DRIVERS__SPEECH__API_KEY": KEY},
    )._client()
    assert real.max_retries == 0 and real.timeout == 9.0
