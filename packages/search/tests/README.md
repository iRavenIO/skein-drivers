# `packages/search/tests`

The tests of [`skein-drivers-search`](../README.md). They check the contract, its fake and the implementations.

## Contents

| File | What it is |
|---|---|
| [test_contract.py](test_contract.py) | The contract, the fake, and a step that uses it |
| [test_local.py](test_local.py) | `LocalSearch` |
| [test_passages.py](test_passages.py) | Splitting into passages |
| [test_query_under.py](test_query_under.py) | A query limited to a folder |
| [test_feature.py](test_feature.py) | A flow that indexes once and answers five questions |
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
uv run pytest packages/search -q
uv run pytest packages/search -q -k contract     # one file or test
```
