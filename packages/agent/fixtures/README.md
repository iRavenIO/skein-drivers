# fixtures

Examples for the fakes of the `agent` driver.

## Contents

| File | What it is |
|---|---|
| `agent.yaml` | An answer for each capability of `Agent`, for `skein run --driver agent=fake:<file>` and for the contract suite. Such a fake keeps no runs |
| `runs.yaml` | The states of whole runs, for `ScriptedAgent.from_yaml` |

## Rules here

- `agent.yaml` has the name of the contract class in lower case (`skein lint` rule `L023`), and an answer for every capability.
- No real data and no secrets.

## Test

```console
uv run pytest packages/agent -q
uv run skein lint packages/agent
```
