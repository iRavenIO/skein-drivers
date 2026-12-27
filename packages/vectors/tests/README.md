# `packages/vectors/tests`

The tests of [`skein-drivers-vectors`](../README.md). They check the contract, its fake and the implementations.

## Contents

| File | What it is |
|---|---|
| [conftest.py](conftest.py) | Skips the real tests where Python cannot load extensions |
| [test_contract.py](test_contract.py) | What the contract refuses |
| [test_needs_vec1.py](test_needs_vec1.py) | A Python that cannot load extensions fails the tests |
| [test_library.py](test_library.py) | The vendored files match their SHA-256 sums; messages when vec1 cannot be used |
| [test_sqlite.py](test_sqlite.py) | `SqliteVectors` with the real extension |
| `project/` | A small Skein project for a flow test |

## Dependencies

- The package under test, `pytest`, and the core's `skein.testing`.
- `make check` runs these tests.

## Rules here

- No network and no real key.
- Use the core's `driver_for_test`, `fake` and `contract_suite`.
- Never weaken or delete a test to make it pass.
- Without a Python that can load extensions the tests fail; `SKEIN_ALLOW_NO_VEC1=1` skips them.
- A skipped test is not a passed one: `uv run pytest packages/vectors -q -rs` says what was skipped.

## Test

```console
uv run pytest packages/vectors -q
uv run pytest packages/vectors -q -k contract     # one file or test
```
