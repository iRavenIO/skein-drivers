<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-agent

The `agent` driver for Skein hands a piece of work to an agent, and comes back for the result.

```skein
FLOW: Review a text

  THEN an agent reviews data/letter.txt
    AS [asked]
  WAIT for the agent {asked.id}
    AS [review]
```

```text
$ skein run flows/review.skein
flows/review.skein  2 lines

ok       line 3  an agent reviews data/letter.txt                          0.7 s
ok       line 5  WAIT for the agent {asked.id}                             0.2 s
         good, after 6 words

passed   2 lines in 0.9 s
         metrics: driver_calls 2
         see it with: skein show 20270102-022225-0b22
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.agent]
use = "skein_drivers_agent:CommandAgent"
```

`config/drivers/agent.yaml` names the program that is the agent, and says that it takes a form:

```yaml
command: [python3, programs/review.py]
understands: [form]
```

`programs/review.py` is the smallest agent. It reads the task as JSON and writes its result as JSON. In your project it would call a harness or a model:

```python
import json
import sys

asked = json.load(sys.stdin)
words = len(asked["task"].split())
json.dump({"result": {"verdict": "good", "words": words}, "cost": 1, "unit": "calls"}, sys.stdout)
```

`steps/agent.py` has the two steps. The first one starts the agent and ends at once, and the second one looks how it stands:

```python
from skein import File, Result, then, wait

FORM = {
    "type": "object",
    "properties": {"verdict": {"enum": ["good", "bad"]}, "words": {"type": "integer"}},
    "required": ["verdict", "words"],
}


@then(
    "an agent reviews {text:file}",
    drivers={"agent": ["start"]},
    outputs={"id": "required"},
)
def start_agent(ctx, text: File):
    """Start the agent and go on at once."""
    run = ctx.drivers.agent.start(text.path.read_text(), ctx.idempotency_key, form=FORM)
    return Result(0, outputs={"id": run.id})


@wait(
    "for the agent {id}",
    drivers={"agent": ["state"]},
    outputs={"verdict": "required"},
    poll="1s",
    timeout="2h",
)
def wait_for_agent(ctx, id):
    """Look how the agent stands, until it has ended."""
    state = ctx.drivers.agent.state(id)
    if not state.ended:
        return False
    if state.status != "done":
        return Result.fail(state.failure.message if state.failure else "it was stopped")
    if state.outcome == "cannot":
        return Result.fail(state.result["reason"])
    ctx.log.info("%s, after %d words", state.result["verdict"], state.result["words"])
    return Result(0, outputs={"verdict": state.result["verdict"]})
```

`data/letter.txt` is the text:

```text
Dear Ada, the plans are ready.
```

## Install

```console
uv add skein-drivers-agent
```

## Settings

Write the settings of `CommandAgent` in `config/drivers/agent.yaml`, or as variables such as `SKEIN_DRIVERS__AGENT__TIMEOUT`.

| Setting | Default | Meaning |
|---|---|---|
| `command` | required | The program and its arguments. No shell reads them. |
| `understands` | `[]` | What the program does with more than a task: `form`, `tools`, `ceiling`, `place`. A call that uses another one is refused. |
| `profiles` | `[]` | The profiles that the program knows. |
| `folder` | `.skein/agents` | Where the runs are kept. A later job has to find it there. |
| `env` | `[PATH, HOME]` | The variables that the program gets, by name. `NAME:secret` is masked in the output. |
| `timeout` | 3600.0 | Seconds before the program is stopped. |
| `max_output` | 10000000 | The most bytes that a result may have. |

`ScriptedAgent` has no settings.

## Classes

| Class | What it is |
|---|---|
| `Agent` | The contract. Every agent that a flow can use keeps it. |
| `CommandAgent` | A program on the machine of the worker is the agent. |
| `ScriptedAgent` | The fake for tests. Its runs go as a script says. |

## Methods

| Capability | What it does |
|---|---|
| `start(task, key, *, form=None, tools=None, profile=None, ceiling=None, place=None)` | Starts a run and comes back at once. The same `key` gives the run that is there. |
| `state(id)` | How the run stands: `status`, `outcome`, `result`, `cost`, `unit`, `read`, `failure` and `question`. It waits for nothing. |
| `answer(id, text)` | Answers the open question of a run that waits. `CommandAgent` has no questions and refuses it. |
| `stop(id)` | Ends the run. A run that has ended stays as it is. |

[docs/agent.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/agent.md) describes each parameter, what the program reads and writes, and what happens after a crash.

## Limits

- `CommandAgent` needs Linux or macOS.
- The program runs on the machine of the worker. If that machine or its container goes away, the run is `failed` with the reason `lost`, and the program is never started a second time.
- The folders of old runs stay. Delete them when you no longer need their results.

## When it fails

| Message | What to do |
|---|---|
| `is not in the setting understands of this binding` | Add the word to `understands` if the program handles it. Otherwise leave the parameter out. |
| `is not in the setting profiles of this binding` | Add the profile to `profiles`. |
| `there is no program ... on PATH` | Install the program, or write its absolute path in `command`. |
| `there is no run` | Check that `folder` is the same place for every job. |
| `the output is no JSON document` | Let the program write one JSON document on its standard output, and everything else on its standard error. |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_agent/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/agent/src/skein_drivers_agent/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/agent/fixtures/README.md) | example answers for the fakes of the driver |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/agent/tests/README.md) | the tests |

It needs the core (`skein`), `PyYAML` and `jsonschema`.

## Test it

```console
uv run pytest packages/agent -q
```

## Not finished

- The core has no wait yet that an answer ends, so `state` is asked again and again.
- There is no implementation for a service. One lives with its product.

## Documents

[docs/agent.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/agent.md) explains the driver in full. [driver-agent](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-agent.md) is its page in the wiki.

