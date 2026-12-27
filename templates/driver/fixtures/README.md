# Fake script

A fake answers from a YAML file, so tests and projects can run without the real service. This folder holds that file for the `Example` contract. `scripts/new.py driver <name>` copies it into `packages/<name>/fixtures/`.

## Contents

| File | What it is |
|---|---|
| `example.yaml` | The answers of `echo`, one after the other. In a copy the file is named after the contract class in lower case. |

## How to use it

From the repository root, after `uv sync --all-extras`. This runs the template itself:

```console
PYTHONPATH=templates/driver/src uv run python - <<'EOF'
from skein.testing import fake

from skein_drivers_example import Example

driver = fake(Example, from_yaml="templates/driver/fixtures/example.yaml")
print(driver.echo("hi"), driver.echo("hi"))
EOF
```

It prints `hello again`.

## Dependencies

- The core's `skein.testing.fake` and `contract_suite` read the file.
- The tests in [../tests](../tests/README.md) and `skein lint` use it.

## Rules here

- `answers:` maps a capability to its answer. `$sequence` gives one answer after another. `$raise` raises a retryable `DriverError`.
- The file is named after the contract class in lower case (`skein lint` rule `L023`).
- Give every capability an answer. Use no real data and no secrets.

## Test

```console
uv run pytest templates/driver -q
uv run skein lint templates/driver
```

In a copy, use `packages/<name>` instead of `templates/driver`.
