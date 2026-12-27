# `packages/forecast/tests`

The tests of [`skein-drivers-forecast`](../README.md). They check the contract, its fake and the implementations.

## Contents

| File | What it is |
|---|---|
| [test_contract.py](test_contract.py) | What the contract refuses and takes, a flow on the fake, and an implementation of a project's own |
| [test_local_forecast.py](test_local_forecast.py) | `LocalForecast` against a server of the test: the contract suite, the request, every kind of error, answers that are no forecast |
| `project/` | The Skein project of that flow |

## Dependencies

- The package under test, `pytest`, and the core's `skein.testing`.
- `make check` runs these tests.

## Rules here

- No network and no real key.
- Use the core's `driver_for_test`, `fake` and `contract_suite`.
- Never weaken or delete a test to make it pass.

## Test

```console
uv run pytest packages/forecast -q
uv run pytest packages/forecast -q -k contract     # one file or test
```
