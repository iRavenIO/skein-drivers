"""`Speech.speak` for OpenAI and MiniMax (docs/speech.md · Text to speech)."""

from __future__ import annotations

import json
import os
import threading
from collections.abc import Callable
from pathlib import Path
from typing import Any, cast

import httpx2 as httpx
import openai
import pytest
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test, fake

from skein_drivers_model import Speech, Spoken
from skein_drivers_model.common import ProviderSpeech
from skein_drivers_model.minimax import MiniMaxSpeech
from skein_drivers_model.openai import OpenAISpeech

KEY = "sk-test-key-0123456789"
AUDIO = b"ID3\x04\x00\x00\x00\x00\x00\x00" + bytes(range(64))
Handler = Callable[[httpx.Request], httpx.Response]


def openai_speech(tmp_path: Path, handler: Handler, **settings: Any) -> Any:
    driver: Any = driver_for_test(
        OpenAISpeech,
        root=tmp_path,
        settings={"model": "gpt-transcribe", "speak_model": "gpt-4o-mini-tts", **settings},
        environ={"SKEIN_DRIVERS__SPEECH__API_KEY": KEY},
    )
    http = httpx.Client(transport=httpx.MockTransport(handler))
    client = openai.OpenAI(api_key=KEY, max_retries=0, http_client=http)
    driver._client = lambda: client
    return driver


def minimax_speech(tmp_path: Path, handler: Handler, **settings: Any) -> Any:
    driver: Any = driver_for_test(
        MiniMaxSpeech,
        root=tmp_path,
        settings={"speak_model": "speech-2.8-hd", **settings},
        environ={"SKEIN_DRIVERS__SPEECH__API_KEY": KEY},
    )
    transport = httpx.MockTransport(handler)
    driver._http = lambda: httpx.Client(transport=transport)
    return driver


def minimax_answer(audio: bytes = AUDIO, code: int = 0) -> dict[str, Any]:
    return {
        "data": {"audio": audio.hex(), "status": 2},
        "extra_info": {"audio_format": "mp3", "usage_characters": 11},
        "trace_id": "0217",
        "base_resp": {"status_code": code, "status_msg": "success" if not code else "failed"},
    }


def never(request: httpx.Request) -> httpx.Response:
    raise AssertionError("no request expected")


def test_the_contract_and_the_features() -> None:
    assert Speech.features == frozenset({"transcribe", "prompt", "segments", "speak"})
    assert "speak" in OpenAISpeech.features and "speak" in MiniMaxSpeech.features
    flags = {c.name: (c.read_only, c.idempotent) for c in Speech.contract().capabilities}
    assert flags == {"transcribe": (False, True), "speak": (False, True)}


def test_openai_speaks_into_the_file(tmp_path: Path) -> None:
    sent: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        sent.append(json.loads(request.content))
        assert request.url.path == "/v1/audio/speech"
        return httpx.Response(200, content=AUDIO, headers={"content-type": "audio/mpeg"})

    out = tmp_path / "out"
    out.mkdir()
    target = out / "hello.mp3"
    spoken = openai_speech(tmp_path, handler).speak("Hello there", str(target), voice="coral")
    assert spoken == Spoken(str(target), len(AUDIO), "mp3", "gpt-4o-mini-tts")
    assert target.read_bytes() == AUDIO
    assert sent == [
        {
            "model": "gpt-4o-mini-tts",
            "input": "Hello there",
            "voice": "coral",
            "response_format": "mp3",
        }
    ]
    assert [p.name for p in out.iterdir()] == ["hello.mp3"]  # no temporary file is left


def test_openai_the_voice_setting_and_a_format(tmp_path: Path) -> None:
    sent: list[dict[str, Any]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        sent.append(json.loads(request.content))
        return httpx.Response(200, content=AUDIO)

    speech = openai_speech(tmp_path, handler, voice="marin")
    speech.speak("Hi", str(tmp_path / "hi.wav"), format="wav")
    assert (sent[0]["voice"], sent[0]["response_format"]) == ("marin", "wav")


@pytest.mark.parametrize(
    ("call", "message"),
    [
        ({"text": "Hi", "voice": ""}, "a voice"),
        ({"text": "Hi", "voice": "robot"}, "the voice robot: openai takes alloy, ash"),
        ({"text": "Hi", "voice": "coral", "format": "ogg"}, "the format ogg: openai takes aac"),
        ({"text": "", "voice": "coral"}, "no text"),
        ({"text": "x" * 4097, "voice": "coral"}, "4097 characters; openai takes at most 4096"),
    ],
)
def test_openai_checks_before_any_request(
    tmp_path: Path, call: dict[str, Any], message: str
) -> None:
    with pytest.raises(DriverError, match=message) as error:
        openai_speech(tmp_path, never).speak(target=str(tmp_path / "x.mp3"), **call)
    assert error.value.retryable is False


def test_openai_needs_the_speak_model(tmp_path: Path) -> None:
    with pytest.raises(DriverError, match="set speak_model") as error:
        openai_speech(tmp_path, never, speak_model="").speak("Hi", str(tmp_path / "x.mp3"), "coral")
    assert error.value.retryable is False


def test_4096_characters_are_allowed(tmp_path: Path) -> None:
    speech = openai_speech(tmp_path, lambda r: httpx.Response(200, content=AUDIO))
    assert speech.speak("x" * 4096, str(tmp_path / "x.mp3"), "coral").bytes == len(AUDIO)


def test_a_missing_folder_fails_before_any_request(tmp_path: Path) -> None:
    target = tmp_path / "nowhere" / "x.mp3"
    with pytest.raises(DriverError, match="the folder of .*x.mp3 does not exist") as error:
        openai_speech(tmp_path, never).speak("Hi", str(target), "coral")
    assert error.value.retryable is False


def test_a_failed_call_leaves_no_file(tmp_path: Path) -> None:
    out = tmp_path / "out"
    out.mkdir()
    target = out / "x.mp3"
    target.write_bytes(b"old")

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(500, json={"error": {"message": "boom", "type": "x"}})

    with pytest.raises(DriverError, match="status 500") as error:
        openai_speech(tmp_path, handler).speak("Hi", str(target), "coral")
    assert error.value.retryable is True
    assert target.read_bytes() == b"old" and [p.name for p in out.iterdir()] == ["x.mp3"]


def test_minimax_speaks_into_the_file(tmp_path: Path) -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json=minimax_answer())

    target = tmp_path / "hello.mp3"
    speech = minimax_speech(tmp_path, handler)
    spoken = speech.speak("Hello there", str(target), voice="English_expressive_narrator")
    assert spoken == Spoken(str(target), len(AUDIO), "mp3", "speech-2.8-hd")
    assert target.read_bytes() == AUDIO
    [request] = seen
    assert str(request.url) == "https://api.minimax.io/v1/t2a_v2"
    assert request.headers["authorization"] == f"Bearer {KEY}"
    assert json.loads(request.content) == {
        "model": "speech-2.8-hd",
        "text": "Hello there",
        "stream": False,
        "output_format": "hex",
        "voice_setting": {"voice_id": "English_expressive_narrator"},
        "audio_setting": {"format": "mp3"},
    }


@pytest.mark.parametrize(
    ("call", "message"),
    [
        ({"text": "Hi", "voice": ""}, "a voice"),
        ({"text": "Hi", "voice": "v", "format": "aac"}, "the format aac: minimax takes flac, mp3"),
        ({"text": "x" * 10_000, "voice": "v"}, "10000 characters; minimax takes at most 9999"),
    ],
)
def test_minimax_checks_before_any_request(
    tmp_path: Path, call: dict[str, Any], message: str
) -> None:
    with pytest.raises(DriverError, match=message) as error:
        minimax_speech(tmp_path, never).speak(target=str(tmp_path / "x.mp3"), **call)
    assert error.value.retryable is False


@pytest.mark.parametrize(("code", "retryable"), [(1002, True), (1004, False), (2013, False)])
def test_minimax_a_base_resp_error(tmp_path: Path, code: int, retryable: bool) -> None:
    speech = minimax_speech(tmp_path, lambda r: httpx.Response(200, json=minimax_answer(code=code)))
    with pytest.raises(DriverError, match=f"status {code}") as error:
        speech.speak("Hi", str(tmp_path / "x.mp3"), "v")
    assert error.value.retryable is retryable
    assert not (tmp_path / "x.mp3").exists()


def test_minimax_an_answer_without_audio_can_be_retried(tmp_path: Path) -> None:
    body = minimax_answer()
    body["data"] = None
    speech = minimax_speech(tmp_path, lambda r: httpx.Response(200, json=body))
    with pytest.raises(DriverError, match="no audio") as error:
        speech.speak("Hi", str(tmp_path / "x.mp3"), "v")
    assert error.value.retryable is True


def test_the_log_record_and_metrics(tmp_path: Path) -> None:
    speech = minimax_speech(tmp_path, lambda r: httpx.Response(200, json=minimax_answer()))
    speech.speak("Hello there", str(tmp_path / "x.mp3"), "v")
    [record] = speech.log.records
    fields = record["fields"]
    assert (fields["capability"], fields["characters"], fields["bytes"]) == (
        "speak",
        11,
        len(AUDIO),
    )
    assert speech.metrics.values == {"speech_calls": 1, "speech_characters": 11}


def test_a_fake_speaks_from_the_script() -> None:
    script = Path(__file__).parent.parent / "fixtures" / "speech.yaml"
    speech: Any = fake(Speech, from_yaml=script)
    assert isinstance(speech.speak("Hi", "hi.mp3"), Spoken)


def test_two_threads_write_one_target(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Both have written their part before either puts it in place."""
    both, replace, failed = threading.Barrier(2), os.replace, []

    def together(source: str, target: str) -> None:
        both.wait(5)
        replace(source, target)

    def write() -> None:
        try:
            ProviderSpeech._write(cast(Any, None), str(tmp_path / "a.mp3"), b"sound")
        except OSError as error:
            failed.append(error)

    monkeypatch.setattr(os, "replace", together)
    threads = [threading.Thread(target=write) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert failed == [] and (tmp_path / "a.mp3").read_bytes() == b"sound"
