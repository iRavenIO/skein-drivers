"""T8.7: `MiniMaxSpeech` (docs/speech.md · Settings · MiniMax), plain HTTPS on a mocked
transport."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path
from typing import Any

import httpx2 as httpx
import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test

from skein_drivers_model import Transcript
from skein_drivers_model.media import MB, MINIMAX_AUDIO
from skein_drivers_model.minimax import MiniMaxSpeech

KEY = "mm-test-key-0123456789"
Handler = Callable[[httpx.Request], httpx.Response]
MP3 = b"ID3\x04\x00\x00\x00\x00\x00\x00" + b"\x00" * 32
ANSWER = {"text": "Hello, I cannot log in.", "duration": 3.25, "trace_id": "0217852290"}


def make(tmp_path: Path, handler: Handler, **settings: Any) -> Any:
    driver = driver_for_test(
        MiniMaxSpeech,
        root=tmp_path,
        settings=settings,
        environ={"SKEIN_DRIVERS__SPEECH__API_KEY": KEY},
    )
    timeout = driver.config.timeout_s
    transport = httpx.MockTransport(handler)
    driver._http = lambda: httpx.Client(transport=transport, timeout=timeout)  # type: ignore[method-assign]
    return driver


def audio(tmp_path: Path, name: str = "call.mp3", data: bytes = MP3) -> str:
    path = tmp_path / name
    path.write_bytes(data)
    return str(path)


def error_body(status: int, message: str) -> dict[str, Any]:
    return {
        "type": "error",
        "error": {"type": "bad_request_error", "message": message, "http_code": str(status)},
        "request_id": "0217852290",
    }


def test_the_features_and_settings_of_the_docs() -> None:
    assert MiniMaxSpeech.features == frozenset({"transcribe", "segments", "speak"})
    defs = {d.name: d for d in MiniMaxSpeech.settings()}
    assert defs["model"].default == "asr-1.0" and not defs["model"].required
    assert defs["base_url"].default == "https://api.minimax.io"
    assert defs["timeout_s"].default == 300.0 and defs["api_key"].secret


def test_the_request_and_the_answer(tmp_path: Path) -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json=ANSWER)

    result = make(tmp_path, handler).transcribe(audio(tmp_path), language="en")
    assert result == Transcript("Hello, I cannot log in.", "en", 3.25, "asr-1.0")
    [request] = seen
    assert (request.method, str(request.url)) == (
        "POST",
        "https://api.minimax.io/v1/speech_to_text",
    )
    assert request.headers["authorization"] == f"Bearer {KEY}"
    assert request.headers["language"] == "en"
    assert request.headers["content-type"].startswith("multipart/form-data")
    body = request.content
    assert b'name="model"\r\n\r\nasr-1.0' in body
    assert b'name="response_format"\r\n\r\njson' in body
    assert b'name="file"; filename="call.mp3"' in body and MP3 in body


def test_without_a_hint_no_language_header(tmp_path: Path) -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json=ANSWER)

    result = make(tmp_path, handler).transcribe(audio(tmp_path))
    assert "language" not in seen[0].headers and result.language == ""


def never(request: httpx.Request) -> httpx.Response:
    raise AssertionError("no request expected")


def test_a_prompt_fails_before_any_request(tmp_path: Path) -> None:
    with pytest.raises(DriverError, match="minimax does not take a transcription prompt") as e:
        make(tmp_path, never).transcribe(audio(tmp_path), prompt="A support call.")
    assert e.value.retryable is False


def test_the_checks_before_any_request(tmp_path: Path) -> None:
    speech = make(tmp_path, never)
    for path, message in [
        (str(tmp_path / "missing.mp3"), "missing.mp3 is not a file"),
        (audio(tmp_path, "clip.webm"), "clip.webm: minimax takes aac, aiff, flac"),
    ]:
        with pytest.raises(DriverError, match=message) as error:
            speech.transcribe(path)
        assert error.value.retryable is False
    assert MINIMAX_AUDIO.limit == 50 * MB


@pytest.mark.parametrize(
    ("status", "retryable"),
    [(400, False), (401, False), (402, False), (413, False), (422, False), (429, True),
     (500, True), (503, True)],
)  # fmt: skip
def test_status_errors(tmp_path: Path, status: int, retryable: bool) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(status, json=error_body(status, f"failed for {KEY} (2013)"))

    with pytest.raises(DriverError, match=f"minimax asr-1.0: status {status}: failed") as error:
        make(tmp_path, handler).transcribe(audio(tmp_path))
    assert error.value.retryable is retryable and KEY not in str(error.value)


def test_an_error_body_that_is_not_json(tmp_path: Path) -> None:
    with pytest.raises(DriverError, match="status 502: Bad gateway") as error:
        make(tmp_path, lambda r: httpx.Response(502, text="Bad gateway")).transcribe(
            audio(tmp_path)
        )
    assert error.value.retryable is True


def test_an_answer_without_text_cannot_be_used(tmp_path: Path) -> None:
    with pytest.raises(DriverError, match="the answer has no text") as error:
        make(tmp_path, lambda r: httpx.Response(200, json={"duration": 1.0})).transcribe(
            audio(tmp_path)
        )
    assert error.value.retryable is True


def test_a_timeout_and_a_connection_error_can_be_retried(tmp_path: Path) -> None:
    def slow(request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("slow", request=request)

    def down(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError(f"no route {KEY}", request=request)

    with pytest.raises(DriverError, match="timed out") as late:
        make(tmp_path, slow).transcribe(audio(tmp_path))
    with pytest.raises(DriverError, match="connection error") as gone:
        make(tmp_path, down).transcribe(audio(tmp_path))
    assert late.value.retryable and gone.value.retryable and KEY not in str(gone.value)


def test_the_log_record_and_metrics(tmp_path: Path) -> None:
    speech = make(tmp_path, lambda r: httpx.Response(200, json=ANSWER))
    speech.transcribe(audio(tmp_path))
    [record] = speech.log.records
    assert record["fields"]["provider"] == "minimax" and record["fields"]["bytes"] == len(MP3)
    assert speech.metrics.values == {"speech_calls": 1, "speech_audio_seconds": 3.25}


def test_the_real_client_has_the_timeout(tmp_path: Path) -> None:
    driver = driver_for_test(
        MiniMaxSpeech,
        root=tmp_path,
        settings={"timeout_s": 12.0},
        environ={"SKEIN_DRIVERS__SPEECH__API_KEY": KEY},
    )
    with driver._http() as client:
        assert client.timeout.read == 12.0
