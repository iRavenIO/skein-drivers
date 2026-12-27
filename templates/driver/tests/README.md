# Driver tests

The tests of one driver. In `templates/driver` they are the pattern that `scripts/new.py driver <name>` copies to `packages/<name>/tests/`.

## Contents

| File | What it is |
|---|---|
| [conftest.py](conftest.py) | A fixture that gives a driver with its settings and services set, as the core does before a call |
| `test_example.py` (in a copy: `test_<name>.py`) | The contract suite on the fake, and tests of the implementation |

## Dependencies

- The package under test, `pytest`, and the core's `skein.testing`.
- The fake reads the script in [../fixtures](../fixtures/README.md).
- `make check` runs these tests.

## Rules here

- No network and no real key. A test that needs a real service carries the `live` mark.
- The fake must pass `contract_suite`.
- Test every capability, each error and whether it is retryable, and the settings.

## Test

```console
uv run pytest templates/driver -q
```

In a copy, use `packages/<name>` instead of `templates/driver`.
