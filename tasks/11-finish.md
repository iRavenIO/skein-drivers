# Stage 11 · Finish: version 0.2.0 of `skein-drivers-model`

Result: the docs match the code, and `skein-drivers-model` is at version 0.2.0. Tags are made by the maintainer, not here.

---

### T11.1 · Version 0.2.0

Build: `version = "0.2.0"` in `packages/model/pyproject.toml` and `__version__`; CHANGELOG.md: "Unreleased" becomes 0.2.0; README of the package and AGENTS.md say what is there; `tests/test_versions.py` passes.

Done when:
```console
uv run skein docs packages/* --out wiki/ --check
make check
make -C .. check-all
```
