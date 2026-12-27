<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-local

This package runs a model on your own machine beside a run of Skein: it starts with the run and stops with it.

```skein
FLOW: Ask a model on this machine

  BACKGROUND:
    SERVE the model of this machine [assistant]

  WHEN the question {input.text} is answered
    WITH the model of this machine [assistant]
    AS [answer]
```

```text
$ skein run flows/ask.skein --input text="Is it warm?" --driver assistant=fake:fakes/assistant.yaml
flows/ask.skein  1 line

ok       line 6  the question {input.text} is answered                     0.9 s
         Yes.

passed   1 line in 0.9 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055126-f688
```

## The files of this flow

`skein.toml` names the steps of the project and the service:

```toml
[use]
steps = ["steps/"]

[services.assistant]
use = "skein_drivers_local:ModelServer"
ready_timeout = "30 min"     # the first start downloads the model
runner = "ollama"
model = "gemma4"
```

`steps/ask.py` has the step. It asks the driver `model` and does not know where the model runs:

```python
from skein import Result, when


@when(
    "the question {text} is answered",
    drivers={"model": ["complete"]},
    outputs={"text": "required"},
)
def answer_question(ctx, text):
    """The answer of the model."""
    answer = ctx.drivers.model.complete(text)
    ctx.log.info("%s", answer.text)
    return Result(0, outputs={"text": answer.text})
```

`fakes/assistant.yaml` takes the place of the service: nothing starts and nothing is downloaded. Leave out `--driver` to run the real model:

```yaml
answers:
  complete: {text: "Yes.", data: null, model: fake, input_tokens: 4, output_tokens: 2, stop_reason: stop}
```

## Install

```console
uv add "skein-drivers-local[ollama] @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/local"
```

The runner `transformers` has an extra of its own name.

## Settings

They stand in `skein.toml`, as above, or in `config/services/<name>.yaml`. The service gets only the variables that its setting `env` names, for example `env = ["OLLAMA_HOST", "HF_TOKEN:secret"]` ([more](../../docs/local.md#variables-of-the-environment)). All settings: [the table](../../docs/local.md#settings).

## The two runners

| Runner | Models | It also needs |
|---|---|---|
| `ollama` | text and vision | [Ollama](https://ollama.com/download) on the machine that runs the service |
| `transformers` | Timestral, for time series | [Mistral's package](../../docs/local.md#timestral) |

The lines of a flow talk to a model through the driver `model` or `forecast`.

This package ships no model: the service downloads it. **The licence of Timestral has a condition about your company's revenue**: read [the licence](../../docs/local.md#the-licence-of-timestral) before you use it.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_local/](src/skein_drivers_local/README.md) | the code |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`) 0.9.2 or newer. What a runner needs is in its extra. `library = true` under `[tool.skein]` in `pyproject.toml` tells `skein lint` that this package registers no driver.

## Test it

```console
uv run pytest packages/local -q
```

## Not finished

- No real Ollama and no real weights were tried: the tests use stand-ins and a tiny model.
- `transformers` knows Timestral only.

## Documents

[docs/local.md](../../docs/local.md) explains the service in full, also [how to try a flow without the model](../../docs/local.md#try-a-flow-without-the-model). The package registers no driver, so it has no page in the [wiki](../../wiki/Home.md).
