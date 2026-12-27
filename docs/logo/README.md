# docs/logo/

The logo of Skein, for the first line of a README.

| File | For |
|---|---|
| `skein-ink.svg` | a light ground |
| `skein-white.svg` | a dark ground |

Both are unchanged copies of the files in `design/iraven/logo/` of the workspace. Do not edit them here: `tests/test_design.py` knows their SHA-256. When the design changes, copy the new files and write their new sums into that test.

A README takes them with a `picture` element, as the [README of this repository](../../README.md) does. In a package the paths begin with `../../docs/logo/`.

```console
uv run pytest tests/test_design.py -q
```
