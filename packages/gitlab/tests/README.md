# The tests of `skein-drivers-gitlab`

## Contents

| File | What it is |
|---|---|
| [test_gitlab.py](test_gitlab.py) | The contract suite over the fake, that its project fits its merge request, that `generated.py` is what the generator writes, and that the document counts the operations |
| [test_flags.py](test_flags.py) | The flag of every operation, against GitLab's description |
| [test_driver.py](test_driver.py) | What `driver.py` adds, against a server on this machine |
| [test_triggers.py](test_triggers.py) | The trigger writer `gitlab-ci`: the core's contract suite, the rules of each job, the note about its secrets, and which lines it refuses |
| [test_live.py](test_live.py) | Read-only calls to a GitLab (`live`) |
| [conftest.py](conftest.py) | Finds the server of the tests of `skein-drivers-openapi` |

## Rules here

- No network and no real token. A test that needs GitLab carries the `live` mark and only reads.

## Test

```console
uv run pytest packages/gitlab -q
uv run pytest packages/gitlab -m live -q      # a public project on gitlab.com, or the instance in SKEIN_GITLAB_TEST_URL
```
