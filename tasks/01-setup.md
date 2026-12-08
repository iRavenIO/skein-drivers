# Stage 1 · Setup

Result: `uv sync` and `make check` work on an empty workspace with two installable packages, and CI runs the same check.

Read first: [docs/layout.md](../docs/layout.md), `../Skein/docs/08-drivers.md`, `../Skein/docs/17-settings-and-services.md`, `../Skein/docs/13-project-structure.md#a-step-or-driver-package`.

---

### T1.1 · The workspace

Build:
- Root `pyproject.toml`: a uv workspace with members `packages/*`; `[tool.uv.sources] skein = { path = "../Skein", editable = true }`; dev dependencies `pytest`, `ruff`, `mypy`, `types-PyYAML`; ruff (line length 100, rules `E F I UP B SIM`), mypy (strict on `skein_drivers_*`), pytest (`-m "not live"`, marker `live`).
- `packages/files` and `packages/model`: `pyproject.toml` (hatchling, `src/` layout, dependencies and extras as in docs/layout.md, entry points in `skein.drivers`), `README.md` of three lines, `src/<package>/__init__.py` with `__version__ = "0.1.0.dev0"`, `py.typed`, `tests/test_import.py`.
- `Makefile` with `check` exactly as in docs/layout.md.
- `docs/DECISIONS.md` with the heading "Decisions made during implementation" and an empty table.
- `uv.lock` against public PyPI; `tests/test_lock_file.py` at the root, the same check as the core's (`registry` is pypi.org, file URLs on files.pythonhosted.org, path sources allowed).

Details:
- The entry points name contracts that do not exist yet: create `contract.py` in each package with the contract class and no capabilities, a docstring only, so imports work. T2.1 and T3.1 fill them.

Done when:
```console
uv sync --all-extras
make check
uv run python -c "import skein_drivers_files, skein_drivers_model"
```

---

### T1.2 · CI

Read: [docs/layout.md · The core as a dependency](../docs/layout.md#the-core-as-a-dependency).

Build:
- `.github/workflows/ci.yml`: on push and pull request; Python 3.11 and 3.12; check out this repository at `skein-drivers` and `iRavenIO/Skein` at `Skein` (token `secrets.SKEIN_REPO_TOKEN`); install uv; `uv sync --all-extras --frozen`; `make check`.
- A first step that fails with "set the repository secret SKEIN_REPO_TOKEN (read access to iRavenIO/Skein)" when the secret is empty.

Done when:
```console
make check
```
and the workflow file passes `uv run python -c "import yaml,sys; yaml.safe_load(open('.github/workflows/ci.yml'))"`. Whether CI is green on GitHub is reported in the task report, not required.
