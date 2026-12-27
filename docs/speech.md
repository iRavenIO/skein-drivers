# The `speech` driver

Package `skein-drivers-model` (the same package as [`model`](model.md)), import `skein_drivers_model.speech`. One contract for speech: audio to text (`transcribe`) and text to audio (`speak`). One implementation per provider that offers it. What each provider offers, with the sources, is in [providers.md](providers.md).

| Implementation | Install | `use` |
|---|---|---|
| OpenAI | `skein-drivers-model[openai]` | `skein_drivers_model.openai:OpenAISpeech` |
| MiniMax | `skein-drivers-model[minimax]` | `skein_drivers_model.minimax:MiniMaxSpeech` |

Anthropic offers no audio API, so there is no Anthropic implementation.

## The contract

```python
# skein_drivers_model/speech.py
from dataclasses import dataclass

from skein import Driver, capability


@dataclass(frozen=True)
class Segment:
    start_s: float
    end_s: float
    text: str


@dataclass(frozen=True)
class Transcript:
    text: str                 # what was said
    language: str             # the language the provider found or was given; "" when unknown
    duration_s: float         # the length of the audio in seconds; 0.0 when the provider does not say
    model: str                # the model that answered
    segments: tuple[Segment, ...] = ()  # in order of time, when the call asked for them


class Speech(Driver):
    """Turn speech into text."""

    features = frozenset({"transcribe", "prompt", "segments", "speak"})

    @capability(idempotent=True)
    def transcribe(
        self, audio: str, language: str = "", prompt: str = "", segments: bool = False
    ) -> Transcript:
        """The text of the speech in an audio file."""

    @capability(idempotent=True)
    def speak(self, text: str, target: str, voice: str = "", format: str = "mp3") -> Spoken:
        """Say a text; the audio is written to `target`."""


@dataclass(frozen=True)
class Spoken:
    path: str                 # the file written
    bytes: int
    format: str
    model: str
```

- `speak` writes `target` itself, by atomic replacement (a temporary file in the same folder, then a rename), so a failed call leaves no partial file. Its folder must exist. **Why `idempotent`:** the same text to the same file twice gives the same file; a retry is fine.
- `voice` empty means the binding's `voice` setting; with neither, `speak` fails before any request. `format` is the audio format, checked against the provider's list.

- `audio` is the path of an audio file. The driver reads it inside the job; the engine never does.
- `language` is a hint: a language code such as `en`. Empty means the provider finds the language.
- `prompt` is context for the provider (names, terms, the subject). Feature `prompt`.
- `segments=True` also gives the parts of the speech with their times, in seconds. Feature `segments`. An answer with text but without parts is `invalid_request`, `retryable=True`.
- **Why `idempotent`.** As for `model`: nothing outside changes, a retry is fine, a dry run skips it (it costs money) and uses the step's `dry_outputs`.
- Entry point: `speech = "skein_drivers_model.speech:Speech"` in `skein.drivers`. A project binds it as `[drivers.speech]`; the key comes from `SKEIN_DRIVERS__SPEECH__API_KEY`.

## Features

| Feature | Meaning | OpenAI | MiniMax |
|---|---|---|---|
| `transcribe` | `transcribe` | yes | yes |
| `prompt` | a `prompt` that is not empty | yes | no |
| `segments` | `segments=True` | only with the model `whisper-1`, which OpenAI shuts down on 26 February 2027 | yes, by sentence |
| `speak` | `speak` | yes (deprecated endpoint, until 6 January 2027) | yes |

A call that needs a feature the implementation lacks raises `DriverError(retryable=False)` before any request: `minimax does not take a transcription prompt`.

With OpenAI and another model than `whisper-1`, `segments=True` fails in the same way: `openai gpt-transcribe gives no timed segments`. `Transcript.language` is then the hint, else the name that `whisper-1` gives, such as `english`.

## Checks before any request

| Check | OpenAI | MiniMax |
|---|---|---|
| format, from the file's extension | `flac`, `mp3`, `mp4`, `mpeg`, `mpga`, `m4a`, `ogg`, `wav`, `webm` | `wav`, `aiff`, `flac`, `m4a`, `mp3`, `aac`, `opus`, `ogg` |
| size | 25 MB | 50 MB |
| length | not checked | at most 500 seconds: not checked by the driver (it would need to decode the audio); the provider's `400` is `retryable=False` |

MB is 1,000,000 bytes, as for images. A missing file, another extension or a larger file raises `DriverError(retryable=False)` naming the file and the limit.

## Settings

`config/drivers/<binding>.yaml`; the key from the environment, for example `SKEIN_DRIVERS__SPEECH__API_KEY`.

`call_retries` and `call_retry_max_wait_s` work as for [`model`](model.md#settings).

### OpenAI

| Setting | Default | Meaning |
|---|---|---|
| `api_key` | none (secret, required) | |
| `model` | none (required) | for example `gpt-transcribe` |
| `base_url` | `""` | another endpoint; empty means the SDK default |
| `organization` | `""` | |
| `timeout_s` | `300.0` | per request: a long recording takes a while |

- `POST /v1/audio/transcriptions` through the SDK, `response_format` `json` (`verbose_json` with segments), the SDK's retries off.
- The language hint: `languages: [language]` for current models; `language` for the models OpenAI lists as deprecated (`whisper-1`, `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, `gpt-4o-transcribe-diarize`), which do not take `languages`. Never both.
- `Transcript.language`: the first code in the answer's `languages`, else the hint, else `""`. `duration_s`: the answer's `usage.seconds` when its `usage.type` is `duration`, else `0.0`.

### MiniMax

| Setting | Default | Meaning |
|---|---|---|
| `api_key` | none (secret, required) | |
| `model` | `asr-1.0` | the only model MiniMax lists |
| `base_url` | `https://api.minimax.io` | |
| `timeout_s` | `300.0` | per request |

- Plain HTTPS with `httpx2` (the HTTP package the OpenAI SDK already installs; MiniMax has no SDK): `POST <base_url>/v1/speech_to_text`, multipart with `model` and `file`, `response_format` `json`, or `verbose_json` with segments; the language hint as the `language` header.
- `Transcript.language` is the hint (MiniMax does not report one); `duration_s` is the answer's `duration`.

## Text to speech

| | OpenAI | MiniMax |
|---|---|---|
| request | `POST /v1/audio/speech` through the SDK: `model`, `input`, `voice`, `response_format` | `POST <base_url>/v1/t2a_v2`, JSON: `model`, `text`, `stream: false`, `output_format: hex`, `voice_setting.voice_id`, `audio_setting.format` |
| setting `speak_model` | no default; required to speak (for example `gpt-4o-mini-tts`) | no default; required to speak (for example `speech-2.8-hd`) |
| setting `voice` | `""`; one of the 13 voices of providers.md | `""`; any voice id (system or cloned) |
| text | 1 to 4096 characters | 1 to 9,999 characters |
| formats | `mp3`, `opus`, `aac`, `flac`, `wav`, `pcm` | `mp3`, `pcm`, `flac`, `wav`, `pcmu_raw`, `pcmu_wav`, `opus` |
| the audio | the body of the answer | `data.audio`, hexadecimal; `base_resp` errors as for `MiniMaxModel` |

- Every check above fails before any request (`retryable=False`).
- **OpenAI's endpoint is deprecated**: its models shut down on 6 January 2027, and the replacement works only through the Realtime API. After that date `OpenAISpeech.speak` gets the provider's error. Moving to the Realtime API is not planned.
- Log record `speech call` with `capability` `speak`, `characters`, `bytes`; metrics `speech_calls`, `speech_characters`.

## Errors

As for `model` ([model.md · Errors](model.md#errors)): the same kinds. 408, 409, 425, 429 and every 5xx, timeouts and connection errors can be retried; every other status cannot, MiniMax's `402` (balance), `413` (too large) and `422` (sensitive content) included. The message names the provider, the model and the status, never the key.

## Log and metrics

- One `self.log.info` record per call: `provider`, `model`, `capability`, `bytes` (of the audio), `duration_s`, `duration_ms` (of the request).
- Metrics: `speech_calls` +1, `speech_audio_seconds` (the `duration_s` of the answer).

## Fakes

`fixtures/speech.yaml` scripts `transcribe`; a scripted answer is a mapping with the fields of `Transcript`.

```yaml
answers:
  transcribe: {text: "Hello, I cannot log in.", language: en, duration_s: 3.2, model: fake}
```

## Not in this driver

Streaming and live audio, speaker labels, timestamps of single words, translation, subtitles, voice cloning, the Realtime API.
