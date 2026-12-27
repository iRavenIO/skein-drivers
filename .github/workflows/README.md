# `.github/workflows`

The GitHub Actions workflow of this repository. It runs only when someone starts it by hand (`workflow_dispatch`). The gate is `make check` here, and `make check-all` in the workspace, on the Mac.

## Contents

| File | What it is |
|---|---|
| [ci.yml](ci.yml) | The workflow `ci`, job `check`, on Python 3.11 and 3.12: `uv sync --all-extras --frozen`, `ruff check`, `ruff format --check`, `mypy packages/*/src`, `pytest -m "not live"`, `skein lint`, and `skein docs --check` for the wiki. |

## How to use it

Start the workflow on the Actions page of the repository. To run the wider set of checks on your machine:

```console
make check
```

## Dependencies

- It checks out this repository into `Drivers/` and the core, `iRavenIO/Skein`, into `Core/`.
- It uses the [Makefile](../../Makefile) commands in spelled-out form, not `make check` itself.
- [../ci.next.yml](../ci.next.yml) is the next version of `ci.yml`. Its last step runs `make check`.

## Rules here

- `--frozen`: the job fails rather than change `uv.lock`.
- No step gets a provider key, and tests marked `live` are left out.
- Every step after the checkout is skipped while there is no `packages/*/pyproject.toml`.
- A push that changes a workflow file needs a GitHub login with the `workflow` scope. See [docs/DECISIONS.md](../../docs/DECISIONS.md) (T1.2).

## Test

A test checks that the next workflow is valid YAML and runs `make check`:

```console
uv run pytest tests/test_new_driver.py -q
```

## Not finished

`ci.next.yml` is not installed. Until it is, the workflow does not run `mypy` on `templates/*/src` or on the tests, which `make check` does. To install it: `mv .github/ci.next.yml .github/workflows/ci.yml`, then commit and push.
