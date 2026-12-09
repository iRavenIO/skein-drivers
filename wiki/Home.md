# skein-drivers wiki

This folder holds one page per driver: `driver-<name>.md`. The pages are **generated** by `skein docs` from the code: edit the code (docstrings, settings docs, fixtures), then run

```console
uv run skein docs packages/* --out wiki/
```

CI fails when a page is out of date. A hand-written addition to a page goes in `driver-<name>.extra.md`.

No driver is built yet; this page is replaced by the generated index when the first one is.

| Driver | Package | Status |
|---|---|---|
| `files` | `skein-drivers-files` | planned: [docs/files.md](../docs/files.md) |
| `model` | `skein-drivers-model` | planned: [docs/model.md](../docs/model.md) |
| `search` | `skein-drivers-search` | planned: [docs/search.md](../docs/search.md) |

How to add a driver: [CONTRIBUTING.md](../CONTRIBUTING.md).
