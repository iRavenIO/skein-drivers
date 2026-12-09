# Stage 1 · Setup

Result: `uv sync` and `make check` work on an empty workspace with two installable packages, and CI runs the same check.

Read first: [docs/layout.md](../docs/layout.md), [CONTRIBUTING.md](../CONTRIBUTING.md), `templates/driver/`, `../Core/docs/18-interface-and-packages.md`, `../Core/docs/08-drivers.md`, `../Core/docs/17-settings-and-services.md`, `../Core/docs/13-project-structure.md#a-step-or-driver-package`.

---

### T1.1 · The workspace

Build:
- Root `pyproject.toml`: a uv workspace with members `packages/*`; `[tool.uv.sources] skein = { path = "../Core", editable = true }`; dev dependencies `pytest`, `ruff`, `mypy`, `types-PyYAML`; ruff (line length 100, rules `E F I UP B SIM`), mypy (strict on `skein_drivers_*`), pytest (`-m "not live"`, marker `live`).
- `packages/files` and `packages/model`, each created with `uv run python scripts/new.py driver files` and `... driver model`, then: dependencies and extras as in docs/layout.md, `version = "0.1.0"` stays (it is released at the end of Stage 7; nothing is published before).
- `Makefile` with `check` exactly as in docs/layout.md, including `skein lint` and `skein docs --check`.
- `wiki/` regenerated with `skein docs`; `Home.md` becomes the generated index.
- `docs/DECISIONS.md` with the heading "Decisions made during implementation" and an empty table.
- `uv.lock` against public PyPI; `tests/test_lock_file.py` at the root, the same check as the core's (`registry` is pypi.org, file URLs on files.pythonhosted.org, path sources allowed).

Details:
- `templates/driver` must pass `make check` before anything else: it is the first thing to fix if the core's API differs from what the template assumes (record it in `docs/DECISIONS.md`).
- Until T2.1 and T4.1, the two packages keep the template's `echo` capability under their new names. T2.1 and T4.1 replace it. The `search` package is created in T6.1, from the same template.

Done when:
```console
uv sync --all-extras
make check
uv run python -c "import skein_drivers_files, skein_drivers_model"
```

---

### T1.2 · CI

Read: [docs/layout.md · The core as a dependency](../docs/layout.md#the-core-as-a-dependency), `.github/workflows/ci.yml`.

The workflow exists already. Build:
- Make it run exactly the commands of `make check` (it may call `make check` instead of repeating them, if `make` is available on the runner).
- `scripts/new.py` gets a test in `tests/test_new_driver.py`: create a package in `tmp_path` from a copy of the repository layout, then `skein lint` it, then `pytest` it.

Done when:
```console
make check
```
and the workflow file passes `uv run python -c "import yaml,sys; yaml.safe_load(open('.github/workflows/ci.yml'))"`. Whether CI is green on GitHub is reported in the task report.
