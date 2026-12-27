# `skein_drivers_shell`

The importable code of [`skein-drivers-shell`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | The names a project uses |
| [contract.py](contract.py) | `Shell`: `run` and `read`, and the check of the arguments |
| [local.py](local.py) | `LocalShell`: its settings, the lists, the environment, the start and the stop |
| [masking.py](masking.py) | Hides secrets in an output, also at the place where it was cut |
| `py.typed` | Says that the package ships type hints |

## Rules here

- Never start a command through a shell, and never build one text from the arguments.
- A command that is not in the list does not start. There are no patterns.
- No argument goes into an error, a log line or a call record.
- The command stays in the process group of the worker, so the executor can stop it.

## Test

```console
uv run pytest packages/shell -q
```

See [docs/shell.md](../../../../docs/shell.md).
