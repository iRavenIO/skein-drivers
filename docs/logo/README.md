# docs/logo/

The logo of Skein, for the first line of a README.

| File | For |
|---|---|
| `skein-ink.svg` | a light ground |
| `skein-white.svg` | a dark ground |

Do not edit them: `tests/test_design.py` holds their SHA-256. When the logo changes, replace the files and write their new sums into that test.

A README takes them with a `picture` element, as the [README of this repository](../../README.md) does. Every address is a full one (`https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/...`), so that the pictures also show on PyPI.

```console
uv run pytest tests/test_design.py -q
```
