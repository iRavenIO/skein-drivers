<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-model

The `model` driver for Skein asks a chat model of OpenAI, Anthropic, Gemini, MiniMax or your own server.

```skein
FLOW: Label a ticket

  WHEN the ticket {input.text} is labelled
    AS [ticket]
```

```text
$ skein run flows/label.skein --input text="I was charged twice." --driver model=fake:fakes/model.yaml
flows/label.skein  1 line

ok       line 3  the ticket {input.text} is labelled                       6.3 s
         the label is billing

passed   1 line in 6.4 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055213-6af4
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.model]
use = "skein_drivers_model.anthropic:AnthropicModel"
```

`steps/label.py` has the step. The rule `in:` makes the core refuse every other label, whatever the model answers:

```python
from skein import Result, when

SCHEMA = {
    "type": "object",
    "properties": {"label": {"type": "string", "enum": ["bug", "billing", "other"]}},
    "required": ["label"],
}


@when(
    "the ticket {text} is labelled",
    drivers={"model": ["structured"]},
    outputs={"label": "required|in:bug,billing,other"},
)
def label(ctx, text):
    """Ask a model for one of three labels."""
    answer = ctx.drivers.model.structured(f"Label this support ticket: {text}", SCHEMA)
    ctx.log.info("the label is %s", answer.data["label"])
    return Result(0, outputs={"label": answer.data["label"]})
```

`fakes/model.yaml` answers in place of the service, so the flow runs without a key and without cost. To ask the real one, leave out `--driver` and set the key ([Settings](#settings)):

```yaml
answers:
  structured:
    text: '{"label": "billing"}'
    data: {label: billing}
    model: fake
    input_tokens: 12
    output_tokens: 3
    stop_reason: stop
```

## Install

```console
uv add "skein-drivers-model[anthropic] @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/model"
```

In place of `anthropic`: `openai`, `gemini`, `minimax`, or several with commas.

## Settings

```toml
# skein.toml
[drivers.model]
use = "skein_drivers_model.openai:OpenAIModel"
# or skein_drivers_model.anthropic:AnthropicModel, skein_drivers_model.minimax:MiniMaxModel
# or skein_drivers_model.openai:LocalModel, for a server that asks for no key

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
# OpenAI only: base_url, organization, embedding_model. MiniMax only: base_url, reasoning_effort.
```

```yaml
# config/drivers/speech.yaml
model: "gpt-transcribe"     # OpenAI: required. MiniMax: asr-1.0 by default
speak_model: ""             # for speak: gpt-4o-mini-tts (OpenAI) or speech-2.8-hd (MiniMax)
voice: ""                   # for speak, when the call gives none
timeout_s: 300.0
```

The keys are secrets and come only from the environment: `SKEIN_DRIVERS__MODEL__API_KEY`, `SKEIN_DRIVERS__SPEECH__API_KEY`. A binding called `claude` reads `SKEIN_DRIVERS__CLAUDE__API_KEY`.

## The two drivers

The package has two drivers, each with one contract and a class for each provider. The contracts need no package of a provider.

- `model`: chat models. `complete` (with images and tools) and `structured` (with images), for `OpenAIModel`, `AnthropicModel`, `GeminiModel`, `MiniMaxModel`; `embed` for `OpenAIModel` and `GeminiModel` only.
- `speech`: `transcribe` (speech to text) and `speak` (text to speech), for `OpenAISpeech` and `MiniMaxSpeech`. Anthropic has no audio API. OpenAI's text-to-speech endpoint shuts down on 6 January 2027.

A step that uses only `model` or `speech` is safe: the core tries it again, and runs it again on a resume. A dry run skips it and uses its `dry_outputs`.

## Give the model an image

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

`images` takes paths; the driver reads the files inside the job and checks the provider's limits. `ctx.drivers.model.features` says what the bound provider offers (`structured`, `images`, `temperature`, `tools`, `embeddings`); a call that needs a missing feature fails at once with a message that names it.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_model/](src/skein_drivers_model/README.md) | the code |
| [fixtures/](fixtures/README.md) | example answers for a fake of each driver |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`). What a provider needs is in its extra.

## Test it

```console
uv run pytest packages/model -q
```

No test uses the network. Real calls are in the tests marked `live`.

## Not finished

- **The OpenAI and Gemini classes are not tested live**: their tests use recorded answers only.
- There are no streamed answers, and of files a model takes only images ([the whole list](../../docs/model.md#not-in-this-package)).

## Documents

[docs/model.md](../../docs/model.md) and [docs/speech.md](../../docs/speech.md) explain the two drivers in full. [docs/providers.md](../../docs/providers.md) says what each provider offers, with the sources. [driver-model](../../wiki/driver-model.md) and [driver-speech](../../wiki/driver-speech.md) are the generated pages of their capabilities and settings.
