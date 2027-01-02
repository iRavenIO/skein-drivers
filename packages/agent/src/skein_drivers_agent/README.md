# `skein_drivers_agent`

The `agent` driver: start an agent, ask how it stands, answer it, stop it. This folder is the importable code of the package [`skein-drivers-agent`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The exports, with `SKEIN_INTERFACE` and the version |
| [contract.py](contract.py) | `Agent` with its four capabilities, `AgentRun` and `AgentState`, and the checks before a call |
| [forms.py](forms.py) | Compares a result with its form, and loads nothing from outside |
| [scripted.py](scripted.py) | `ScriptedAgent`: the fake, whose runs go as a script says |
| [command.py](command.py) | `CommandAgent`: a program on the machine of the worker |
| [beside.py](beside.py) | The process beside a run, which starts the program and writes how it ended |
| [folder.py](folder.py) | The files of a run, which `command.py` and `beside.py` share |
| `py.typed` | Says that the package ships type hints |

## Rules here

- Nothing in the contract waits. `state` is read only.
- One key starts the program at most once, also after a crash.
- `beside.py` outlives the step. It uses only `folder.py` and the standard library.

[docs/agent.md](../../../../docs/agent.md) describes the contract in full.

## Test

```console
uv run pytest packages/agent -q
```
