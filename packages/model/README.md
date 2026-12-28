<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add "skein-drivers-model[anthropic]"
```

In place of `anthropic`: `openai`, `gemini`, `minimax`, or several with commas.

## Settings

Name the class in `skein.toml`, and write the settings in `config/drivers/model.yaml` or `speech.yaml`.

```toml
# skein.toml
[drivers.model]
use = "skein_drivers_model.openai:OpenAIModel"

[drivers.speech]
use = "skein_drivers_model.openai:OpenAISpeech"
```

The classes of `model` are `openai:OpenAIModel`, `openai:LocalModel` (a server that asks for no key), `anthropic:AnthropicModel`, `gemini:GeminiModel` and `minimax:MiniMaxModel`, all under `skein_drivers_model.`. Those of `speech` are `openai:OpenAISpeech` and `minimax:MiniMaxSpeech`.

Settings of `model`:

| Setting | Default | Meaning |
|---|---|---|
| `api_key` (secret) | required; optional for `LocalModel` | `SKEIN_DRIVERS__MODEL__API_KEY`. |
| `model` | required | The model name. |
| `max_tokens` | 1024; MiniMax 32768 | Tokens of an answer, when the call gives 0. |
| `temperature` | none | Sent only when set. MiniMax refuses it. |
| `timeout_s` | 60.0; MiniMax 120.0 | Seconds before a request gives up. |
| `log_prompts` | `false` | Log prompts and answers at debug level. |
| `on_unsupported` | `drop` | `drop` leaves out an optional setting that the model refuses. `fail` raises its error. |
| `extra_params` | `{}` | Added to the body of each request. |
| `base_url` | empty; MiniMax `https://api.minimax.io/v1` | Another endpoint. OpenAI, local, Anthropic and MiniMax. |
| `profile` | empty | A known server: sets `base_url`, `structured_mode` and for some the `token_limit`. OpenAI, local and Anthropic. |
| `structured_mode` | empty | `native`, `tool` or `json`. Empty: that of the profile, else `native`. OpenAI, local and Anthropic. |
| `token_limit` | empty | `max_tokens` or `max_completion_tokens`. Empty: that of the profile, else by `base_url`. OpenAI and local. |
| `organization` | empty | OpenAI and local. |
| `embedding_model` | empty | The model of `embed`. OpenAI, local and Gemini. |
| `reasoning_effort` | empty | MiniMax: `low`, `medium`, `high`, `xhigh` or `max`. |

Settings of `speech`:

| Setting | Default | Meaning |
|---|---|---|
| `api_key` (secret) | required | `SKEIN_DRIVERS__SPEECH__API_KEY`. |
| `model` | OpenAI: required; MiniMax `asr-1.0` | The transcription model. |
| `speak_model` | empty | The model of `speak`, for example `gpt-4o-mini-tts` or `speech-2.8-hd`. Empty: no `speak`. |
| `voice` | empty | The voice when the call gives none. |
| `timeout_s` | 300.0 | Seconds before a request gives up. |
| `base_url` | empty; MiniMax `https://api.minimax.io` | Another endpoint. |
| `organization` | empty | OpenAI only. |

A binding called `claude` reads `SKEIN_DRIVERS__CLAUDE__API_KEY`.

## Methods

| Capability | What it does |
|---|---|
| `complete(prompt, system="", history=None, max_tokens=0, temperature=None, images=None, tools=None)` | Answers in text. `images` are file paths. `tools` are functions that the model may call, as `{name, description, parameters}`; the chosen calls are in `calls`. |
| `structured(prompt, schema, system="", name="result", max_tokens=0, images=None)` | Answers with JSON that matches the schema. |
| `embed(texts)` | One vector per text. `OpenAIModel`, `LocalModel` and `GeminiModel`, with `embedding_model` set. |
| `transcribe(audio, language="", prompt="", segments=False)` | `speech`: the text of an audio file. |
| `speak(text, target, voice="", format="mp3")` | `speech`: writes spoken audio to `target`, whose folder must exist. |

The core may repeat all of them, and a dry run skips them and uses the `dry_outputs` of the step. `ctx.drivers.model.features` says what the provider offers (`structured`, `images`, `temperature`, `tools`, `embeddings`). A call that needs a missing feature fails at once.

## Limits

- OpenAI's text-to-speech endpoint shuts down on 6 January 2027.

## When it fails

| Message | What to do |
|---|---|
| `does not take <setting>` | Remove the setting, or keep `on_unsupported: drop`. |
| `the answer was cut at max_tokens` | Raise `max_tokens`. |
| `the answer is not from the API` | Check `base_url`. |
| `set embedding_model` | Set `embedding_model` to call `embed`. |
| `unknown profile` | Use a profile that the message lists. |
| `connection error`, `the request timed out` | Check the network and `base_url`, or raise `timeout_s`. |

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
| [src/skein_drivers_model/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/model/src/skein_drivers_model/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/model/fixtures/README.md) | example answers for a fake of each driver |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/model/tests/README.md) | the tests |

It needs the core (`skein`). What a provider needs is in its extra.

## Test it

```console
uv run pytest packages/model -q
```

No test uses the network. Real calls are in the tests marked `live`.

## Not finished

- The OpenAI and Gemini classes are tested with recorded answers only.
- There are no streamed answers. Of files, a model takes only images ([the whole list](https://github.com/iRavenIO/skein-drivers/blob/main/docs/model.md#not-in-this-package)).
- Anthropic has no audio API.

## Documents

[docs/model.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/model.md) and [docs/speech.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/speech.md) explain the two drivers in full. [docs/providers.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/providers.md) says what each provider offers, with the sources. [driver-model](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-model.md) and [driver-speech](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-speech.md) are the generated pages of their capabilities and settings.
