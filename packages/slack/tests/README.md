# The tests of `skein-drivers-slack`

## Contents

| File | What it is |
|---|---|
| [test_slack.py](test_slack.py) | The contract suite over the fake, the flags, and the driver against a server on this machine: calls, pages, errors and uploads |
| [test_live.py](test_live.py) | Read-only calls to Slack (`live`) |
| [conftest.py](conftest.py) | Finds the server of the tests of `skein-drivers-openapi` |

## Rules here

- No network and no real token. A test that needs Slack carries the `live` mark and changes nothing.

## Test

```console
uv run pytest packages/slack -q
uv run pytest packages/slack -m live -q      # with SKEIN_SLACK_TEST_TOKEN also a workspace of yours
```
