# The tests of `skein-drivers-bookshop`

## Contents

| File | What it is |
|---|---|
| [test_bookshop.py](test_bookshop.py) | The contract suite over the fake, and that `generated.py` is what the generator writes |
| [test_flags.py](test_flags.py) | The table of every capability and its flag |

## Rules here

- No network and no real token. A test that needs the service carries the `live` mark.
- Test what `driver.py` adds to the generated part.

## Test

Run them with `uv run pytest`, followed by the path of this folder.
