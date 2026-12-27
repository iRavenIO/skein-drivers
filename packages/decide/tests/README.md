# `packages/decide/tests`

The tests of [`skein-drivers-decide`](../README.md). They check the contract, its fake and the implementations.

## Contents

| File | What it is |
|---|---|
| [test_contract.py](test_contract.py) | What the contract refuses, and a flow on the fake |
| [test_providers.py](test_providers.py) | Every provider class against recorded answers |
| [test_live_decide.py](test_live_decide.py) | One question of every type to a real service; runs only with `-m live` and a key |
| `project/` | A small Skein project that the flow test runs |

## Dependencies

- The package under test, `pytest`, and the core's `skein.testing`.
- `make check` runs these tests.

## Rules here

- No network and no real key, except in `test_live_decide.py`.
- Use the core's `driver_for_test`, `fake` and `contract_suite`.
- Never weaken or delete a test to make it pass.

## Test

```console
uv run pytest packages/decide -q
uv run pytest packages/decide -q -k contract     # one file or test
```
