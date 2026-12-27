# `packages/shell/fixtures`

The answers of a fake of the `shell` driver, so a test or a project runs without starting a command.

## Contents

| File | What it is |
|---|---|
| [shell.yaml](shell.yaml) | An answer for each capability of `Shell` |

## How to use it

In the root of the repository, after `uv sync --all-extras`:

```console
uv run python - <<'EOF'
from skein.testing import fake

from skein_drivers_shell import Shell

driver = fake(Shell, from_yaml="packages/shell/fixtures/shell.yaml")
print(driver.read("git", ["branch", "--show-current"]))
EOF
```

It prints `{'code': 0, 'stdout': 'main\n', 'stderr': ''}`. In the test of a step, `fake(Shell, answers={...})` takes the answers from the test itself.

## Rules here

- `answers:` maps a capability to its answer. `$sequence` gives one answer after another; `$raise` raises a `DriverError`.
- `skein lint` needs an answer for each capability (`L023`, `L024`).
- No real data and no secrets.
