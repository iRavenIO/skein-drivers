# Stage 6 · Finish

Result: docs match the code, both packages at version 0.1.0, tagged.

---

### T6.1 · Docs in sync

Build:
- `docs/files.md` and `docs/model.md` describe exactly what was built; every decision of `docs/DECISIONS.md` is reflected where it applies.
- Each package's `README.md`: install, the `skein.toml` binding, the YAML settings file, the environment variable for a secret, one example step. Under 60 lines.
- The root `README.md`: what is here, how to install each package, how to run the checks, links to the docs.
- `wiki/` regenerated; `wiki/driver-files.extra.md` and `wiki/driver-model.extra.md` hold a short "how to use" with the `skein.toml` binding and YAML settings, linking to `docs/`.
- `uv run skein catalog` is not affected (drivers are not steps); `uv run skein list drivers` in each test project shows the settings with their docs: check it by hand and paste the output in the report.

Done when:
```console
make check
```

---

### T6.2 · Version 0.1.0

Build:
- `__version__ = "0.1.0"` and `version = "0.1.0"` in both packages; `uv.lock` updated against public PyPI.
- `CHANGELOG.md` at the root with a 0.1.0 entry per package.
- Tags `files-v0.1.0` and `model-v0.1.0`, pushed.
- `AGENTS.md`: the state is "built"; the next work is in `../skein-steps`.

Done when:
```console
make check
git tag --list "*-v0.1.0"
```
