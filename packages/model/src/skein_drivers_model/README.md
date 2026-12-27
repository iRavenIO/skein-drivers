# `skein_drivers_model`

Two contracts and their providers: `Model` (chat models) and `Speech` (audio to text and back). This folder is the importable code of the package [`skein-drivers-model`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [__init__.py](__init__.py) | Exports the contracts and their types; imports no provider SDK |
| [contract.py](contract.py) | `Model`: `complete`, `structured`, `embed`, and its optional features |
| [speech.py](speech.py) | `Speech`: `transcribe`, `speak` |
| [common.py](common.py) | Settings, logging, usage and checks that the providers share |
| [compatible.py](compatible.py) | Servers that speak the API of OpenAI or Anthropic: profiles and the probe |
| [profiles.yaml](profiles.yaml) | The profiles of those servers, each with its source page and date |
| [schema.py](schema.py) | The JSON schema subset of `structured` |
| [media.py](media.py) | Reads and checks image and audio files before a request |
| [errors.py](errors.py) | Provider errors as `DriverError` |
| [logs.py](logs.py) | Keeps secrets of an address out of the log of the HTTP libraries |
| [openai.py](openai.py) | `OpenAIModel`, `LocalModel` for a server without a key, `OpenAISpeech` |
| [anthropic.py](anthropic.py) | `AnthropicModel` |
| [gemini.py](gemini.py) | `GeminiModel` |
| [minimax.py](minimax.py) | `MiniMaxModel`, `MiniMaxSpeech` |
| `py.typed` | Says that the package ships type hints |

## How to use it

Bind a provider in `skein.toml`, for example `use = "skein_drivers_model.openai:OpenAIModel"`. With fakes:

From the repository root, after `uv sync --all-extras`:

```console
uv run python - <<'EOF'
from skein.testing import fake

from skein_drivers_model import Model, Speech

model = fake(Model, from_yaml="packages/model/fixtures/model.yaml")
print(model.complete("Hello").text)
speech = fake(Speech, from_yaml="packages/model/fixtures/speech.yaml")
print(speech.speak("Hello", "speech.mp3").path)
EOF
```

## Dependencies

- The core (`skein`). Each provider needs its extra: `openai`, `anthropic`, `gemini` or `minimax` (see [pyproject.toml](../../pyproject.toml)).
- No other driver package.

## Rules here

- `api_key` is a secret and comes only from the environment. There is no default `model`.
- `on_unsupported` is `drop` (default) or `fail`: what to do with an optional setting that a model refuses.
- `log_prompts` is off: prompt and answer text is not logged.
- The SDK clients are built to send each request once. The core retries a failed call ([core docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md#retries-of-a-call)).
- Details: [docs/model.md](../../../../docs/model.md), [docs/speech.md](../../../../docs/speech.md).

## Test

```console
uv run pytest packages/model -q
```

## Not finished

There are no live results for OpenAI, and `GeminiModel` has never run against the real API. See [CONTRIBUTING.md](../../../../CONTRIBUTING.md#before-a-release) and [docs/providers.md](../../../../docs/providers.md).
