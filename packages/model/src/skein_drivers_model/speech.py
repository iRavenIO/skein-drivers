"""The contract of the `speech` driver: audio to text and text to audio (docs/speech.md). No I/O,
no provider SDK."""

from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar

from skein import Driver, capability


@dataclass(frozen=True)
class Transcript:
    """The text of the speech in one audio file."""

    text: str  # what was said
    language: str  # the language the provider found or was given; "" when unknown
    duration_s: float  # the length of the audio in seconds; 0.0 when the provider does not say
    model: str  # the model that answered


@dataclass(frozen=True)
class Spoken:
    """The audio file `speak` wrote."""

    path: str  # the file written
    bytes: int
    format: str
    model: str


class Speech(Driver):
    """Turn speech into text, and text into speech."""

    # The optional features this contract knows (docs/speech.md · Features). A fake has them
    # all; each implementation lists the ones its provider offers.
    features: ClassVar[frozenset[str]] = frozenset({"transcribe", "prompt", "speak"})

    @capability(idempotent=True)
    def transcribe(self, audio: str, language: str = "", prompt: str = "") -> Transcript:
        """The text of the speech in an audio file. `audio`: the path of the file; `language`:
        a hint such as `en`, empty to let the provider find it; `prompt`: context for the
        provider (names, terms), where it takes one."""
        raise NotImplementedError

    @capability(idempotent=True)
    def speak(self, text: str, target: str, voice: str = "", format: str = "mp3") -> Spoken:
        """Say a text and write the audio to `target` (its folder must exist). `voice`: empty
        means the binding's setting; `format`: the audio format, such as mp3 or wav."""
        raise NotImplementedError
