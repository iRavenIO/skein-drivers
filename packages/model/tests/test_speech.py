"""T8.5: the Speech contract and its fake (docs/speech.md)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from skein.testing import contract_suite, fake

from skein_drivers_model import Speech, Transcript
from skein_drivers_model.common import SpeechConfig

FIXTURE = Path(__file__).parent.parent / "fixtures" / "speech.yaml"

TestFakeSpeech = contract_suite(Speech, lambda: fake(Speech, from_yaml=FIXTURE))


def test_the_contract_of_the_docs() -> None:
    assert Speech.features == frozenset({"transcribe", "prompt", "segments", "speak"})
    definition = Speech.contract()
    transcribe = next(c for c in definition.capabilities if c.name == "transcribe")
    assert transcribe.name == "transcribe"
    assert transcribe.idempotent and not transcribe.read_only


def test_the_fake_answers_a_transcript() -> None:
    speech: Any = fake(Speech, from_yaml=FIXTURE)
    answer = speech.transcribe("call.mp3", language="en")
    assert answer == Transcript("Hello, I cannot log in.", "en", 3.2, "fake")
    asked = {"audio": "call.mp3", "language": "en", "prompt": "", "segments": False}
    assert speech.calls == [("transcribe", asked)]


def test_the_settings_every_provider_shares() -> None:
    from skein.sdk.settings import settings_defs

    defs = {d.name: d for d in settings_defs(SpeechConfig)}
    assert set(defs) == {"api_key", "model", "timeout_s"}
    assert defs["api_key"].secret and defs["timeout_s"].default == 300.0
