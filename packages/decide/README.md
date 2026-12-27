<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-decide

The `decide` driver for Skein asks a decision model typed questions and gets a probability for every option.

```skein
FLOW: Sort a ticket

  WHEN the kind of {input.text} is decided
    AS [ticket]
```

```text
$ skein run flows/triage.skein --input text="I was charged twice." --driver decide=fake:fakes/decide.yaml
flows/triage.skein  1 line

ok       line 3  the kind of {input.text} is decided                       2.1 s
         billing, with the probability 0.90

passed   1 line in 2.1 s
         metrics: driver_calls 1
         see it with: skein show 20261225-054903-827f
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.decide]
use = "skein_drivers_decide.typesafe:TypeSafeDecide"
```

`steps/triage.py` has the step:

```python
from skein import Result, when

QUESTION = {
    "type": "choice",
    "options": ["bug", "billing"],
    "instructions": "What is the ticket about?",
}


@when(
    "the kind of {text} is decided",
    drivers={"decide": ["decide"]},
    outputs={"kind": "required|in:bug,billing", "probability": float},
)
def triage(ctx, text):
    """Decide between a bug and billing."""
    kind = ctx.drivers.decide.decide(text, {"kind": QUESTION})["kind"]
    probability = kind.probs[kind.answer]
    ctx.log.info("%s, with the probability %.2f", kind.answer, probability)
    return Result(0, outputs={"kind": kind.answer, "probability": probability})
```

`fakes/decide.yaml` answers in place of the service, so the flow runs without a key and without cost. To ask the real one, leave out `--driver` and set the key ([Settings](#settings)):

```yaml
answers:
  decide:
    kind: {answer: billing, probs: {bug: 0.1, billing: 0.9}, confidence: 0.9, calibrated: true}
```

## Install

```console
uv add skein-drivers-decide
```

## Settings

`use` names the class of a service, and `model` one of its models:

| Service | `use` |
|---|---|
| TypeSafe | `skein_drivers_decide.typesafe:TypeSafeDecide` |
| OpenRouter | `skein_drivers_decide.typesafe:OpenRouterDecide` |
| Perplexity | `skein_drivers_decide.typesafe:PerplexityDecide` |
| OpenAI | `skein_drivers_decide.openai:OpenAIDecide` |

Write settings in `config/drivers/decide.yaml`, or as variables such as `SKEIN_DRIVERS__DECIDE__TIMEOUT_S`. Secrets come only from the environment.

| Setting | Default | Meaning |
|---|---|---|
| `api_key` (secret) | required | The key of the service: `SKEIN_DRIVERS__DECIDE__API_KEY`. |
| `model` | required | The model name. |
| `base_url` | empty | Another address. Empty: the address of the service. |
| `timeout_s` | 30.0 | Seconds before a request gives up. |

## Methods

| Capability | What it does |
|---|---|
| `decide(state, questions)` | Answers every question about `state` (a text or an object), by the name of the question. A mapping with the fields of a `Question` is a question too. |

## Limits

- It has not been tested against a live service.

## When it fails

| Message | What to do |
|---|---|
| `status 401` | Check the key. |
| `the request timed out` | Raise `timeout_s`. |
| `has no usable probabilities` | The model answered in another form. Choose a model that the service offers for decisions. |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_decide/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/decide/src/skein_drivers_decide/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/decide/fixtures/README.md) | example answers for a fake of the driver |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/decide/tests/README.md) | the tests |

It needs the core (`skein`) and `httpx2`.

## Test it

```console
uv run pytest packages/decide -q
```

## Not finished

Nothing beyond [Limits](#limits).

## Documents

[docs/decide.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/decide.md) explains the driver in full. [driver-decide](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-decide.md) is the generated page of its capabilities and settings.
