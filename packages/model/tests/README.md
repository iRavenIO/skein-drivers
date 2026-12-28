# `packages/model/tests`

The tests of [`skein-drivers-model`](../README.md). They check the contract, its fake and the implementations.

## Contents

| File | What it is |
|---|---|
| [conftest.py](conftest.py) | One adapter for each provider, with a mocked transport |
| [test_providers.py](test_providers.py) | The tests every `Model` provider must pass |
| [test_contract.py](test_contract.py) | `Model` and its fake |
| [test_speech.py](test_speech.py) | `Speech` and its fake |
| [test_openai.py](test_openai.py) | `OpenAIModel` only |
| [test_local_model.py](test_local_model.py) | `LocalModel`: no key, and never OpenAI by mistake |
| [test_anthropic.py](test_anthropic.py) | `AnthropicModel` only |
| [test_gemini.py](test_gemini.py) | `GeminiModel` only |
| [test_minimax.py](test_minimax.py) | `MiniMaxModel` only |
| [test_openai_speech.py](test_openai_speech.py) | `OpenAISpeech` |
| [test_minimax_speech.py](test_minimax_speech.py) | `MiniMaxSpeech` |
| [test_segments.py](test_segments.py) | Timed segments of a transcription |
| [test_speak.py](test_speak.py) | Text to speech |
| [test_media.py](test_media.py) | Image checks before a request |
| [test_media_feature.py](test_media_feature.py) | A flow with an image and a recording |
| [test_embeddings.py](test_embeddings.py) | `Model.embed` |
| [test_errors.py](test_errors.py) | The kind of every provider error |
| [test_logs.py](test_logs.py) | What the log of the HTTP libraries says |
| [test_features.py](test_features.py) | Which optional features each implementation offers |
| [test_feature.py](test_feature.py) | A flow that classifies a text |
| [test_schema.py](test_schema.py) | The schema subset |
| [test_structured_modes.py](test_structured_modes.py) | Ways to ask for a structured answer, and the Anthropic address |
| [test_profiles.py](test_profiles.py) | Profiles of compatible servers |
| [test_odin.py](test_odin.py) | The profile `odin`, against a stand-in for Odin on this machine |
| [test_probe.py](test_probe.py) | The probe |
| [test_two_bindings.py](test_two_bindings.py) | Two bindings of one class |
| [test_unsupported.py](test_unsupported.py) | Refused settings, `extra_params`, usage |
| [test_live_openai.py](test_live_openai.py) | Live, OpenAI |
| [test_live_anthropic.py](test_live_anthropic.py) | Live, Anthropic |
| [test_live_gemini.py](test_live_gemini.py) | Live, Gemini |
| [test_live_media.py](test_live_media.py) | Live, images and audio |
| `responses/` | Recorded provider answers (test data) |
| `project/` | The Skein project that the flow tests run |

## Dependencies

- The package under test, `pytest`, and the core's `skein.testing`.
- `make check` runs these tests.

## Rules here

- No network and no real key.
- Use the core's `driver_for_test`, `fake` and `contract_suite`.
- Never weaken or delete a test to make it pass.
- A live test carries the `live` mark and is skipped without its variables. Load keys into the environment; never write them to a file.

## Test

```console
uv run pytest packages/model -q
uv run pytest packages/model -q -k contract     # one file or test
```

Live tests call the real APIs and cost money. They are off by default:

```console
uv run pytest packages/model -m live -q -rs
```

| Tests | Variables |
|---|---|
| OpenAI | `SKEIN_DRIVERS__MODEL__API_KEY`, `SKEIN_DRIVERS__MODEL__MODEL` |
| Anthropic | `SKEIN_DRIVERS__CLAUDE__API_KEY`, `SKEIN_DRIVERS__CLAUDE__MODEL` |
| Gemini | `SKEIN_DRIVERS__GEMINI__API_KEY`, `SKEIN_DRIVERS__GEMINI__MODEL` |
| Images, audio, embeddings | listed at the top of [test_live_media.py](test_live_media.py) |
