# `packages/http/fixtures`

The answers of a fake of the `http` driver, so a test or a project runs without a service.

## Contents

| File | What it is |
|---|---|
| [http.yaml](http.yaml) | An answer for each capability of `Http` |

## How to use it

In the root of the repository, after `uv sync --all-extras`:

```console
uv run python - <<'EOF'
from skein.testing import fake

from skein_drivers_http import Http

driver = fake(Http, from_yaml="packages/http/fixtures/http.yaml")
print(driver.get("/notes/7"))
EOF
```

It prints `{'id': 7, 'text': 'Bring the book back.'}`. In the test of a step, `fake(Http, answers={...})` takes the answers from the test itself.

## Rules here

- `answers:` maps a capability to its answer. `$sequence` gives one answer after another; `$raise` raises a `DriverError`.
- `skein lint` needs an answer for each capability (`L023`, `L024`).
- No real data and no secrets.
