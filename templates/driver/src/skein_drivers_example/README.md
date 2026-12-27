# `skein_drivers_example`

The importable code of one driver: a contract (what it can do) and an implementation (how). In `templates/driver` it is the pattern that `scripts/new.py driver <name>` copies to `packages/<name>/`. It echoes text back.

## Contents

| File | What it is |
|---|---|
| [\_\_init\_\_.py](__init__.py) | Exports `Example` and `LocalExample`, with `SKEIN_INTERFACE` and the version |
| [contract.py](contract.py) | `Example`: the capability `echo`, read-only, with no I/O |
| [local.py](local.py) | `LocalExample`: the setting `prefix`, a debug log line and a metric |
| `py.typed` | Says that the package ships type hints |

## How to use it

From the repository root, after `uv sync --all-extras`. This runs the template itself:

```console
PYTHONPATH=templates/driver/src uv run python - <<'EOF'
import tempfile

from skein.testing import driver_for_test

from skein_drivers_example import LocalExample

with tempfile.TemporaryDirectory() as folder:
    driver = driver_for_test(LocalExample, root=folder, settings={"prefix": "> "})
    print(driver.echo("hi"))
EOF
```

It prints `> hi`. To make a new driver from it:

```console
uv run python scripts/new.py driver slack
```

## Dependencies

- The core (`skein`) only.
- [scripts/new.py](../../../../scripts/new.py) copies the template. No package imports it.

## Rules here

- The contract has no I/O and imports only `skein` and the standard library.
- Flags say what may be repeated: `@capability(read_only=True)`, `@capability(idempotent=True)`, or `@capability()`.
- Settings go in a nested `Config` with a `doc` for each field. Secrets use `setting(secret=True)`.
- Raise `DriverError` with a `kind`. Empty text is `invalid_request` here, so it is not tried again.
- A driver writes no retry loop and calls no other driver.

See [CONTRIBUTING.md](../../../../CONTRIBUTING.md) for all steps.

## Test

```console
uv run pytest templates/driver -q
```

In a copy, use `packages/<name>` instead of `templates/driver`.
