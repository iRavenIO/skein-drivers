# `packages/email/fixtures`

The answers of a fake of the `email` driver, so a test or a project runs without a mail server.

## Contents

| File | What it is |
|---|---|
| [email.yaml](email.yaml) | An answer for each capability of `Email` |

## How to use it

In the root of the repository, after `uv sync --all-extras`:

```console
uv run python - <<'EOF'
from skein.testing import fake

from skein_drivers_email import Email

driver = fake(Email, from_yaml="packages/email/fixtures/email.yaml")
print(driver.send("ann@example.com", "Hello", "How are you?"))
EOF
```

It prints `{'id': '<20261223.1@example.com>'}`. In the test of a step, `fake(Email, answers={...})` takes the answers from the test itself.

## Rules here

- `answers:` maps a capability to its answer. `$sequence` gives one answer after another; `$raise` raises a `DriverError`.
- `samples:` gives the contract suite addresses that the contract accepts.
- `skein lint` needs an answer for each capability (`L023`, `L024`).
- No real data and no secrets.
