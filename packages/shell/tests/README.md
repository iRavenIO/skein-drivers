# `packages/shell/tests`

The tests of [`skein-drivers-shell`](../README.md).

## Contents

| File | What it is |
|---|---|
| [test_shell.py](test_shell.py) | The contract suite on the fake, the flags, the lists, arguments, environment, output, secrets and time limits |

## Rules here

- The commands are real: a script that a fixture writes in the folder of the test runs Python code.
- No test changes anything outside its own folder.
- No real secret.

## Test

```console
uv run pytest packages/shell -q
```
