# The tests of `skein-drivers-github`

## Contents

| File | What it is |
|---|---|
| [test_github.py](test_github.py) | The contract suite over the fake, that its repository fits its pull request, that `generated.py` is what the generator writes, and that the document counts the operations |
| [test_flags.py](test_flags.py) | The flag of every operation, against GitHub's description |
| [test_driver.py](test_driver.py) | What `driver.py` and `app.py` add, against a server on this machine |
| [test_triggers.py](test_triggers.py) | The trigger writer `github-actions`: the core's contract suite, the events, the secrets and the script of each workflow, and which lines it refuses |
| [test_live.py](test_live.py) | Read-only calls to GitHub itself (`live`) |
| [conftest.py](conftest.py) | Finds the server of the tests of `skein-drivers-openapi` |

## Rules here

- No network and no real token. A test that needs GitHub carries the `live` mark and only reads.
- The key of the GitHub App in the tests is made when they run.

## Test

```console
uv run pytest packages/github -q
uv run pytest packages/github -m live -q      # public repositories; SKEIN_GITHUB_TEST_TOKEN is used when set
```
