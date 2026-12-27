# The tests of `skein-drivers-mattermost`

## Contents

| File | What it is |
|---|---|
| [test_driver.py](test_driver.py) | The contract suite over the fake, the flags, and the requests against a server on this machine |
| [test_live.py](test_live.py) | Read-only calls to a real server |

## Rules here

- No network and no real token. A test that needs the service carries the `live` mark.
- Test the flags and what `driver.py` sends.

## Test

Run them with `uv run pytest`, followed by the path of this folder.
