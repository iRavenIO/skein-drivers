# `skein_drivers_vectors`

The `vectors` driver: vectors in a SQLite file, and the nearest ones to a vector. This folder is the importable code of the package [`skein-drivers-vectors`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [__init__.py](__init__.py) | Exports `Vectors`, `Hit`, `SqliteVectors` |
| [contract.py](contract.py) | `Vectors`: `upsert`, `query`, `delete`, `count`, and the checks before a call |
| [sqlite.py](sqlite.py) | `SqliteVectors`, its settings, and the loading of vec1 |
| `vec1.dylib`, `vec1.so` or `vec1.dll` | The compiled extension. The build makes it from [vendor/](../../vendor/README.md); git ignores it. |
| `py.typed` | Says that the package ships type hints |

## How to use it

Bind `use = "skein_drivers_vectors:SqliteVectors"` in `skein.toml`. The real driver needs a Python whose `sqlite3` can load extensions. The fake does not:

From the repository root, after `uv sync --all-extras`:

```console
uv run python - <<'EOF'
from skein.testing import fake

from skein_drivers_vectors import Vectors

vectors = fake(Vectors, from_yaml="packages/vectors/fixtures/vectors.yaml")
print(vectors.query("notes.db", "notes", [1.0, 0.0], k=2)[0].id)
EOF
```

## Dependencies

- The core (`skein`), the standard `sqlite3`, and vec1.
- [scripts/recall.py](../../../../scripts/recall.py) imports this package. The vectors come from a step that calls `model.embed`; there is no import of the model package.

## Rules here

- No secrets. Settings include `metric`, `index`, `nbucket`, `nprobe`, `overfetch`, `extension_path`.
- Wrong input is `invalid_request`. A locked or busy database is `unavailable`.
- All capabilities are safe to repeat. The core retries a failed call ([core docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md#retries-of-a-call)).
- Details: [docs/vectors.md](../../../../docs/vectors.md).

## Test

```console
uv run pytest packages/vectors -q
```
