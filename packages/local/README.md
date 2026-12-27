<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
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
uv add "skein-drivers-local[ollama]"
```

The runner `transformers` has an extra of its own name.

## Settings

They stand in the table of the service in `skein.toml`, in `config/services/<name>.yaml`, or in variables `SKEIN_SERVICES__<NAME>__<SETTING>`. The service gets only the variables that `env` names, for example `env = ["OLLAMA_HOST", "HF_TOKEN:secret"]`.

| Setting | Default | Meaning |
|---|---|---|
| `runner` | the one that fits `source` | what loads the model. Set `runner` or `source` |
| `model` | required | the name of the model, as its source writes it |
| `revision` | `""` | which version of the model. Empty is the newest one, which can change between two runs. Set it to make a run repeatable |
| `source` | the runner's own | where the model comes from |
| `cache_dir` | the usual folder of the runner | where models are kept: a whole path, or one that starts with `~/`. It must be outside the run store, so that the next run finds the model |
| `port` | `18080` | where the server listens. Two services at the same time need two ports |
| `bind` | `127.0.0.1` | the address it listens on. In a container: `0.0.0.0` |
| `device` | the runner's default | where the model runs |
| `driver` | `{}` | more settings of the driver that talks to the model, such as `max_tokens`. Not `model`, `base_url` or `api_key`: the service gives the first two, and the server wants no key |
| `ollama_host` | `OLLAMA_HOST`, else `127.0.0.1:11434` | for the runner `ollama`: where an Ollama may run already. It wins over the variable, which the service gets only when `env` names it |
| `env` | `[]` | the [variables](https://github.com/iRavenIO/skein-drivers/blob/main/docs/local.md#variables-of-the-environment) that the service gets, by name |

With `bind = "0.0.0.0"` everybody who reaches the port can use the model: the server asks for no key.

## Methods

The package registers no driver. `skein_drivers_local:ModelServer` is a service: it starts a model server with the run, stops it after the run, and binds the driver `model` (runner `ollama`) or `forecast` (runner `transformers`) to it.

## Limits

- The `ollama` address is plain HTTP without a path. Give any other address to the `model` driver as `base_url`.

## When it fails

| Message | What to do |
|---|---|
| `set runner: ...` | Set `runner` to `ollama` or `transformers`. |
| `model is empty` | Set `model`. |
| `runs on this machine but at Ollama` | Choose a model that runs locally. |
| The first start times out | Raise `ready_timeout`: the first start downloads the model. |

## The two runners

| Runner | Models | It also needs |
|---|---|---|
| `ollama` | text and vision | [Ollama](https://ollama.com/download) on the machine that runs the service |
| `transformers` | Timestral, for time series | [Mistral's package](https://github.com/iRavenIO/skein-drivers/blob/main/docs/local.md#timestral) |

The lines of a flow talk to a model through the driver `model` or `forecast`.

This package ships no model: the service downloads it. **The licence of Timestral has a condition about your company's revenue**: read [the licence](https://github.com/iRavenIO/skein-drivers/blob/main/docs/local.md#the-licence-of-timestral) before you use it.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_local/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/local/src/skein_drivers_local/README.md) | the code |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/local/tests/README.md) | the tests |

It needs the core (`skein`) 0.9.2 or newer. What a runner needs is in its extra. `library = true` under `[tool.skein]` in `pyproject.toml` tells `skein lint` that this package registers no driver.

## Test it

```console
uv run pytest packages/local -q
```

## Not finished

- It was not tested with a real Ollama or real model weights.
- `transformers` knows Timestral only.

## Documents

[docs/local.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/local.md) explains the service in full, also [how to try a flow without the model](https://github.com/iRavenIO/skein-drivers/blob/main/docs/local.md#try-a-flow-without-the-model). The package registers no driver, so it has no page in the [wiki](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/Home.md).
