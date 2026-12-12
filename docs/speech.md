# The `speech` driver

Package `skein-drivers-model` (the same package as [`model`](model.md)), import `skein_drivers_model.speech`. One contract for speech: audio to text now, text to audio in Stage 10. One implementation per provider that offers it. What each provider offers, with the sources, is in [providers.md](providers.md).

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
class Transcript:
    text: str                 # what was said
    language: str             # the language the provider found or was given; "" when unknown
    duration_s: float         # the length of the audio in seconds; 0.0 when the provider does not say
    model: str                # the model that answered


class Speech(Driver):
    """Turn speech into text."""

    features = frozenset({"transcribe", "prompt"})

    @capability(idempotent=True)
    def transcribe(self, audio: str, language: str = "", prompt: str = "") -> Transcript:
        """The text of the speech in an audio file."""
```

- `audio` is the path of an audio file. The driver reads it inside the job; the engine never does.
- `language` is a hint: a language code such as `en`. Empty means the provider finds the language.
- `prompt` is context for the provider (names, terms, the subject). Feature `prompt`.
- **Why `idempotent`.** As for `model`: nothing outside changes, a retry is fine, a dry run skips it (it costs money) and uses the step's `dry_outputs`.
- Entry point: `speech = "skein_drivers_model.speech:Speech"` in `skein.drivers`. A project binds it as `[drivers.speech]`; the key comes from `SKEIN_DRIVERS__SPEECH__API_KEY`.

## Features

| Feature | Meaning | OpenAI | MiniMax |
|---|---|---|---|
| `transcribe` | `transcribe` | yes | yes |
| `prompt` | a `prompt` that is not empty | yes | no |

A call that needs a feature the implementation lacks raises `DriverError(retryable=False)` before any request: `minimax does not take a transcription prompt`.

## Checks before any request

| Check | OpenAI | MiniMax |
|---|---|---|
| format, from the file's extension | `flac`, `mp3`, `mp4`, `mpeg`, `mpga`, `m4a`, `ogg`, `wav`, `webm` | `wav`, `aiff`, `flac`, `m4a`, `mp3`, `aac`, `opus`, `ogg` |
| size | 25 MB | 50 MB |
| length | not checked | at most 500 seconds: not checked by the driver (it would need to decode the audio); the provider's `400` is `retryable=False` |

MB is 1,000,000 bytes, as for images. A missing file, another extension or a larger file raises `DriverError(retryable=False)` naming the file and the limit.

## Settings

`config/drivers/<binding>.yaml`; the key from the environment, for example `SKEIN_DRIVERS__SPEECH__API_KEY`.

### OpenAI

| Setting | Default | Meaning |
|---|---|---|
| `api_key` | — (secret, required) | |
| `model` | — (required) | for example `gpt-transcribe` |
| `base_url` | `""` | another endpoint; empty means the SDK default |
| `organization` | `""` | |
| `timeout_s` | `300.0` | per request: a long recording takes a while |

- `POST /v1/audio/transcriptions` through the SDK, `response_format` `json`, the SDK's retries off.
- The language hint: `languages: [language]` for current models; `language` for the models OpenAI lists as deprecated (`whisper-1`, `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, `gpt-4o-transcribe-diarize`), which do not take `languages`. Never both.
- `Transcript.language`: the first code in the answer's `languages`, else the hint, else `""`. `duration_s`: the answer's `usage.seconds` when its `usage.type` is `duration`, else `0.0`.

### MiniMax

| Setting | Default | Meaning |
|---|---|---|
| `api_key` | — (secret, required) | |
| `model` | `asr-1.0` | the only model MiniMax lists |
| `base_url` | `https://api.minimax.io` | |
| `timeout_s` | `300.0` | per request |

- Plain HTTPS with `httpx2` (the HTTP package the OpenAI SDK already installs; MiniMax has no SDK): `POST <base_url>/v1/speech_to_text`, multipart with `model` and `file`, `response_format` `json`; the language hint as the `language` header.
- `Transcript.language` is the hint (MiniMax does not report one); `duration_s` is the answer's `duration`.

## Errors

As for `model` ([model.md · Errors](model.md#errors)): 408, 409, 425, 429 and every 5xx, timeouts and connection errors are `retryable=True`; every other status is `retryable=False`, MiniMax's `402` (balance), `413` (too large) and `422` (sensitive content) included. The message names the provider, the model and the status, never the key.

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

Streaming and live audio, speaker labels and timestamps, translation, subtitles. Text to speech comes in Stage 10.
