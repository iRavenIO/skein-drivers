# skein-drivers-model

Two drivers for Skein, each with one contract and one implementation per provider. The contracts need no provider package.

- `model`: chat models. `complete` and `structured`, with images as input. `OpenAIModel`, `AnthropicModel`, `MiniMaxModel`.
- `speech`: speech to text. `transcribe`. `OpenAISpeech`, `MiniMaxSpeech` (Anthropic has no audio API).

What each provider offers, with the sources: [docs/providers.md](../../docs/providers.md).

## Install

```console
pip install "skein-drivers-model[openai]"      # or [anthropic], [minimax], or several
```

## Bind it

```toml
# skein.toml
[drivers.model]
use = "skein_drivers_model.openai:OpenAIModel"
# or skein_drivers_model.anthropic:AnthropicModel, skein_drivers_model.minimax:MiniMaxModel

[drivers.speech]
use = "skein_drivers_model.openai:OpenAISpeech"   # or skein_drivers_model.minimax:MiniMaxSpeech
```

```yaml
# config/drivers/model.yaml
model: "<the model name>"   # required: there is no default
max_tokens: 1024            # MiniMax: 32768
temperature: null           # MiniMax: must stay null
timeout_s: 60.0             # MiniMax: 120.0
log_prompts: false          # log prompt and answer text at debug level
# OpenAI only: base_url, organization. MiniMax only: base_url, reasoning_effort.
```

```yaml
# config/drivers/speech.yaml
model: "gpt-transcribe"     # OpenAI: required. MiniMax: asr-1.0 by default
timeout_s: 300.0
```

The keys are secrets and come only from the environment: `SKEIN_DRIVERS__MODEL__API_KEY`, `SKEIN_DRIVERS__SPEECH__API_KEY`. A binding called `claude` reads `SKEIN_DRIVERS__CLAUDE__API_KEY`.

## Use it in a step

```python
from skein import File, Result, when

@when(
    "describe the image {image:file}",
    drivers={"model": ["complete"]},
    outputs={"description": "required|text"},
)
def describe(ctx, image: File):
    """Describe an image with a model."""
    answer = ctx.drivers.model.complete("Describe this image.", images=[str(image.path)])
    return Result(0, outputs={"description": answer.text})
```

`images` takes paths; the driver reads the files inside the job and checks the provider's limits. `ctx.drivers.model.features` says what the bound provider offers (`structured`, `images`, `temperature`); a call that needs a missing feature fails at once with a message that names it.

A step that uses only `model` or `speech` is safe (retried, re-run on resume) and is skipped by a dry run, which uses its `dry_outputs`. Tests mock the HTTP package; real calls are in tests marked `live`.

Specification: [docs/model.md](../../docs/model.md), [docs/speech.md](../../docs/speech.md). Wiki: [driver-model](../../wiki/driver-model.md), [driver-speech](../../wiki/driver-speech.md)
