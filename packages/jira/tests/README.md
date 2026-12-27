# The tests of `skein-drivers-jira`

## Contents

| File | What it is |
|---|---|
| [test_jira.py](test_jira.py) | The contract suite over the fake, that `generated.py` is what the generator writes, and that the document counts the operations |
| [test_flags.py](test_flags.py) | The flag of every operation, against Atlassian's description |
| [test_driver.py](test_driver.py) | What `driver.py` adds, against a server on this machine |
| [test_live.py](test_live.py) | Read-only calls to Jira Cloud (`live`) |
| [conftest.py](conftest.py) | Finds the server of the tests of `skein-drivers-openapi` |

## Rules here

- No network and no real token. A test that needs Jira carries the `live` mark and only reads.

## Test

```console
uv run pytest packages/jira -q
uv run pytest packages/jira -m live -q      # a public site, or the one in SKEIN_JIRA_TEST_URL
```
