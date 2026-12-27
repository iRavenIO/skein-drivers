# The tests of `skein-drivers-teams`

## Contents

| File | What it is |
|---|---|
| [test_teams.py](test_teams.py) | The contract suite over the fake, the flags, and the driver against a server on this machine: webhook, calls, pages and errors |
| [test_live.py](test_live.py) | One message to a webhook, and the channels of a team (`live`) |
| [conftest.py](conftest.py) | Finds the server of the tests of `skein-drivers-openapi` |

## Rules here

- No network and no real token. A test that needs the service carries the `live` mark and changes nothing.

## Test

```console
uv run pytest packages/teams -q
uv run pytest packages/teams -m live -q      # with the SKEIN_TEAMS_TEST_ variables
```
