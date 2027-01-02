# The `agent` driver

A flow hands a piece of work to an agent: "review this change", "write the fix". The flow says what it wants, and the settings of the project say who does it. An agent can take an hour, so nothing here waits: a step starts the agent and ends, and a `WAIT` step looks from time to time how it stands.

The package is [skein-drivers-agent](../packages/agent/README.md). Its README has a flow that runs.

## The contract

| Capability | Kind | What it does |
|---|---|---|
| `start` | the same key gives the same run | starts a run and gives `AgentRun(id, provider)` |
| `state` | read only | gives an `AgentState` |
| `answer` | changes things | answers the open question of a run that waits |
| `stop` | safe to repeat | ends the run |

`state` is read only, so the `check` of a `WAIT` step may call it.

### What `start` takes

| Parameter | Meaning |
|---|---|
| `task` | The work, as a text. |
| `key` | A text of at most 200 characters. Use `ctx.idempotency_key`: then a step that is tried again finds the run that it has started. The first task of a key counts, and a later one is not read. |
| `form` | The JSON schema of the result. It has the type `object`, and nothing outside it is loaded. |
| `tools` | The names of what the agent may use. |
| `profile` | A name that the provider knows, such as that of a model with its settings. |
| `ceiling` | The most that the run may cost, in the unit of the provider. |
| `place` | What the agent may read and write: `{"read": ["src/"], "write": ["src/fix/"]}`. |

### What `state` gives

| Member | Meaning |
|---|---|
| `status` | `running`, `waiting`, `done`, `failed` or `stopped`. `ended` is true for the last three. |
| `outcome` | For a run that is `done` and had a form: `form`, or `cannot` if the agent had no result. |
| `result` | The text of the agent. With `form` it is the value, compared with the form. With `cannot` it is `{"reason": ..., "missing": [...]}`. |
| `cost`, `unit` | What the run has cost so far. |
| `read` | `level`, the lowest level of trust of what the agent has read, and `places`, where it has read. The provider chooses the words. |
| `failure` | For a run that has failed: `reason`, a short word, and `message`. |
| `question` | For a run that waits: `id`, `text` and `link`, the page where a person answers. |

`cannot` is a result and no failure: the agent did its work and says that there is nothing to hand in. A flow can branch on it without reading a text.

A result that does not fit its form is never given to the flow. The run is then `failed` with the reason `form_not_met`.

### Features

Not every agent can do everything. An implementation lists what it has in `features`, and a call that needs another one is refused by name before anything is sent.

| Feature | What it stands for |
|---|---|
| `form`, `tools`, `ceiling`, `place` | the parameter of `start` with this name |
| `answer` | the run can ask, and `answer` answers it |
| `wake` | the provider can tell when a run has ended. The core cannot use this yet |

## `CommandAgent`: a program is the agent

It starts a program on the machine of the worker. So any harness that has a command line can do the work, and no service is needed.

**What the program reads.** One JSON document on its standard input, with the members `id`, `task`, `form`, `tools`, `profile`, `ceiling` and `place`. What was not given is `null`. The program runs in the folder of the project.

**What the program writes.** One JSON document on its standard output, and then it ends with the code 0:

```json
{"result": {"verdict": "good"}, "cost": 12, "unit": "credits", "read": {"level": "project", "places": ["src/"]}}
```

Every member may be missing. To say that there is no result, it writes `"outcome": "cannot"` and `"result": {"reason": "...", "missing": ["..."]}`. To say that it has failed, it writes `"failure": {"reason": "...", "message": "..."}`. Messages for a person belong on the standard error.

**What the program has to understand.** `understands` in the settings lists what the program does with more than a task. A call with a `ceiling` is refused as long as `ceiling` is not in that list, because a ceiling that nobody holds is worse than none.

### The reasons of a failure

| Reason | What happened |
|---|---|
| `exit` | The program ended with another code than 0. The message has the end of its standard error. |
| `no_result` | The output is no JSON document, has other members, or is longer than `max_output`. |
| `form_not_met` | The result does not fit the form. |
| `timeout` | The program ran longer than `timeout` and was stopped. |
| `not_started` | The system could not start the program. |
| `lost` | The process beside the run is gone. Nobody knows how the program ended. |

A program can give reasons of its own.

### Where a run lives

Each run has a folder in `folder`, `.skein/agents` if the settings say nothing. Its name follows from the key. `start` makes it and starts a small process beside the run. That process starts the program, waits for it and writes how it ended. So the run goes on when the step is over, and `state` works from every later job that sees the same folder.

- Only the user of the worker can read the folder. It holds the task and the result, and no value of a variable unless the program writes one.
- **One key starts the program at most once**, also when several jobs start it at the same moment.
- If `start` broke off before the program began, the next `start` with the key begins it.
- If the process beside the run dies, the run is `failed` with the reason `lost`, and the program is not started again: nobody knows what it has done. The program itself may still run, and `stop` no longer reaches it.
- `stop` ends the program and everything that it has started, first politely and after 5 seconds by force.
- With an executor that takes away the container after each job, the run ends with the container. Use such an executor only with an agent that is a service.

## `ScriptedAgent`: the fake

For the tests of a flow. It keeps its runs in memory, so give the object to `run_flow`:

```python
agent = ScriptedAgent([
    [{"status": "running"}, {"status": "done", "result": {"verdict": "good"}}],
])
run = run_flow("flows/review.skein", drivers={"agent": agent})
```

- There is one list of states for each run, in the order of the starts. The last list serves every later run.
- Each ask gives the next state. The last one stays, and `waiting` stays until `answer` is called.
- A state without a `cost` costs 1 for each ask.
- `ScriptedAgent.from_yaml(path)` reads the lists from `runs` in a file. [fixtures/runs.yaml](../packages/agent/fixtures/runs.yaml) is an example.

For `skein run --driver agent=fake:<file>` write the answers as for every other driver. Such a fake keeps no runs.
