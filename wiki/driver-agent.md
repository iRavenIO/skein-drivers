# Driver `agent`

Hand a piece of work to an agent, and come back for the result.

Package `skein-drivers-agent` · interface 1

## Capabilities

### `start(task: 'str', key: 'str', *, form: 'dict[str, Any] | None' = None, tools: 'list[str] | None' = None, profile: 'str | None' = None, ceiling: 'float | None' = None, place: 'dict[str, list[str]] | None' = None) -> 'AgentRun'`

Start a run and come back at once. The same key gives the run that is there.
`form`: the JSON schema of the result. `tools`: what the agent may use. `profile`: a
name that the provider knows. `ceiling`: the most the run may cost, in the provider's
unit. `place`: what it may read and write, `{"read": [...], "write": [...]}`.

- Flags: idempotent
- A step that uses it is safe: yes

### `state(id: 'str') -> 'AgentState'`

How the run stands now. It waits for nothing.

- Flags: read-only
- A step that uses it is safe: yes

### `answer(id: 'str', text: 'str') -> 'None'`

Answer the open question of a run that waits.

- Flags: neither
- A step that uses it is safe: no

### `stop(id: 'str') -> 'None'`

End the run. A run that has ended stays as it is.

- Flags: idempotent
- A step that uses it is safe: yes

## Implementations

Features this contract knows: `answer`, `ceiling`, `form`, `place`, `tools`, `wake`

### `CommandAgent`

Starts a program that reads the task as JSON and writes its result as JSON.

```toml
[drivers.agent]
use = "skein_drivers_agent.command:CommandAgent"
```

Install: `uv add skein-drivers-agent`

Features: `ceiling`, `form`, `place`, `tools`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `command` | list[str] | required | no | The program and its arguments, without a shell. | `command` | `SKEIN_DRIVERS__AGENT__COMMAND` |
| `understands` | list[str] | [] | no | What the program does with more than a task: form, tools, ceiling, place. | `understands` | `SKEIN_DRIVERS__AGENT__UNDERSTANDS` |
| `profiles` | list[str] | [] | no | The profiles that the program knows. | `profiles` | `SKEIN_DRIVERS__AGENT__PROFILES` |
| `folder` | str | ".skein/agents" | no | Where the runs are kept. A later job has to find it there. | `folder` | `SKEIN_DRIVERS__AGENT__FOLDER` |
| `env` | list[str] | ["PATH", "HOME"] | no | The variables the program gets, by name; NAME:secret is masked in the output. | `env` | `SKEIN_DRIVERS__AGENT__ENV` |
| `timeout` | float | 3600.0 | no | Seconds before the program is stopped. | `timeout` | `SKEIN_DRIVERS__AGENT__TIMEOUT` |
| `max_output` | int | 10000000 | no | The most bytes that a result may have. | `max_output` | `SKEIN_DRIVERS__AGENT__MAX_OUTPUT` |

### `ScriptedAgent`

Runs that go as a script says, for the tests of a flow.

`runs` has one list of states for each run, in the order of the starts; the last list
serves every later one. Each ask of `state` gives the next state. The last one stays, and
`waiting` stays until an answer comes. Without a cost in the script, each ask costs 1.

```toml
[drivers.agent]
use = "skein_drivers_agent.scripted:ScriptedAgent"
```

Install: `uv add skein-drivers-agent`

Features: `answer`, `ceiling`, `form`, `place`, `tools`, `wake`

No settings.

## Example fake script

```yaml
# A fake script for the Agent contract: scripted answers, no I/O. `ScriptedAgent` is the fake that
# also keeps its runs, counts their cost and checks a form.
samples:
  start:
    task: "Review the change."
    key: "k-1"
    form: {type: object, properties: {verdict: {type: string}}}
    tools: ["git"]
    profile: "review"
    ceiling: 5
    place: {read: ["src/"]}
  state: {id: "run-1"}
  answer: {id: "run-1", text: "main"}
  stop: {id: "run-1"}
answers:
  start: {id: "run-1", provider: "scripted"}
  state:
    $sequence:
      - {status: "running", cost: 1, unit: "asks"}
      - {status: "done", result: "The change is good.", cost: 2, unit: "asks"}
  answer: null
  stop: null
```
