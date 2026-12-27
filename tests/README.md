# `tests`

Tests of the repository as a whole: rules that hold across packages. Tests of one driver are in `packages/<p>/tests`.

## Contents

| File | What it is |
|---|---|
| [test_capability_flags.py](test_capability_flags.py) | The `read_only` and `idempotent` flags of the capabilities, which decide what may be tried again |
| [test_design.py](test_design.py) | The logo files are those of the design; no file holds a colour, another picture or a font, and a Mermaid diagram has the class lines of the design. No code writes an escape code or asks for a terminal: that is the core's `skein.look` |
| [test_error_kinds.py](test_error_kinds.py) | Every `DriverError(...)` in `packages/*/src` and `templates/*/src` names its kind |
| [test_install_sources.py](test_install_sources.py) | Every uv source is a workspace member or a repository of `iRavenIO` on GitHub |
| [test_lock_file.py](test_lock_file.py) | `uv.lock` points only at public PyPI or `iRavenIO` repositories |
| [test_new_driver.py](test_new_driver.py) | `scripts/new.py` makes a package that lints and passes its tests; `.github/workflows/ci.yml` runs `make check` |
| [test_new_generated_driver.py](test_new_generated_driver.py) | `scripts/new.py --generated` makes a package that lints and passes its tests; the example of `docs/openapi.md` runs |
| [test_readmes.py](test_readmes.py) | The README of the repository and of each package begins with the logo, one sentence, a flow and its output; the flow runs and gives that output. Every package has the same headings in one order |
| [test_versions.py](test_versions.py) | Package metadata, modules, `uv.lock` and `CHANGELOG.md` agree about versions and the interface; only a package that imports something new of core 0.10.0 asks for it |

## Dependencies

- The tests import the driver packages and the core (`skein`), and read `pyproject.toml`, `uv.lock` and `CHANGELOG.md`.
- `make check` runs them as part of `pytest`.

## Rules here

- No network and no keys.
- When a capability, a package or a version changes on purpose, change the table in the matching test in the same commit. Do not remove a check to make it pass.

## Test

```console
uv run pytest tests -q
```
