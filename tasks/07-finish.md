# Stage 7 · Finish

Result: docs match the code, the three packages at version 0.1.0, tagged.

---

### T7.1 · Docs in sync

Build:
- `docs/files.md`, `docs/model.md` and `docs/search.md` describe exactly what was built; every decision of `docs/DECISIONS.md` is reflected where it applies.
- Each package's `README.md`: install, the `skein.toml` binding, the YAML settings file, the environment variable for a secret, one example step. Under 60 lines.
- The root `README.md`: what is here, how to install each package, how to run the checks, links to the docs.
- `wiki/` regenerated; `wiki/driver-files.extra.md`, `wiki/driver-model.extra.md` and `wiki/driver-search.extra.md` hold a short "how to use" with the `skein.toml` binding and YAML settings, linking to `docs/`.
- `uv run skein catalog` is not affected (drivers are not steps); `uv run skein list drivers` in each test project shows the settings with their docs: check it by hand and paste the output in the report.

Done when:
```console
make check
```

---

### T7.2 · Version 0.1.0

Build:
- `__version__ = "0.1.0"` and `version = "0.1.0"` in the three packages; `uv.lock` updated against public PyPI.
- `CHANGELOG.md` at the root with a 0.1.0 entry per package.
- Tags `files-v0.1.0`, `model-v0.1.0` and `search-v0.1.0`: do not create them; the maintainer tags after review. List them in the report.
- `AGENTS.md`: the state is "built"; the next work is in `../Steps`.

Done when:
```console
make check
```
