# tests

The tests of the `agent` driver. They start real programs on this machine, and need no network and no key.

## Contents

| File | What it is |
|---|---|
| [test_contract.py](test_contract.py) | The contract suite, the checks before a call, and `ScriptedAgent` |
| [test_command.py](test_command.py) | `CommandAgent`: its results and failures, a second start with the same key, a stop, a timeout and a lost process |
| `project/` | A small project with a flow, two steps and a program that is the agent |

## Test

```console
uv run pytest packages/agent -q
```
