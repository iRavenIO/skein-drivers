# `packages/mcp/fixtures`

The answers of a fake of the `mcp` driver, so a test or a project runs without a server.

## Contents

| File | What it is |
|---|---|
| [mcp.yaml](mcp.yaml) | An answer for each capability of `Mcp` |

## How to use it

In the root of the repository, after `uv sync --all-extras`:

```console
uv run python - <<'PY'
from skein.testing import fake

from skein_drivers_mcp import Mcp

driver = fake(Mcp, from_yaml="packages/mcp/fixtures/mcp.yaml")
print(driver.call_read("get_weather", {"city": "Paris"})["data"])
PY
```

It prints `{'temperature': 21}`. In the test of a step, `fake(Mcp, answers={...})` takes the answers from the test itself.

## Rules here

- `answers:` maps a capability to its answer. `$sequence` gives one answer after another; `$raise` raises a `DriverError`.
- The fake does not know which tools are read-only, so `call_read` answers for any name.
- `skein lint` needs an answer for each capability (`L023`, `L024`).
- No real data and no secrets.
