# `skein_drivers_files`

The `files` driver: read, stream, write and list CSV, TSV, JSON, JSONL, YAML and text. This folder is the importable code of the package [`skein-drivers-files`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [__init__.py](__init__.py) | Exports `Files`, `LocalFiles`, `RowWriter`, `batched` |
| [contract.py](contract.py) | `Files`: the capabilities and their flags, `RowWriter`, `batched` |
| [local.py](local.py) | `LocalFiles` and its settings |
| [formats.py](formats.py) | Format detection, and readers and writers on open streams |
| [indexing.py](indexing.py) | Indexes a list file in one read: records, offsets, snapshot, hash |
| [clone.py](clone.py) | A copy-on-write clone of a file, where the file system can make one |
| `py.typed` | Says that the package ships type hints |

## How to use it

Bind `use = "skein_drivers_files:LocalFiles"` in `skein.toml`. Direct use, with a temporary folder:

From the repository root, after `uv sync --all-extras`:

```console
uv run python - <<'EOF'
import tempfile
from pathlib import Path

from skein.testing import driver_for_test

from skein_drivers_files import LocalFiles

with tempfile.TemporaryDirectory() as folder:
    files = driver_for_test(LocalFiles, root=Path(folder), settings={})
    files.write("a.csv", [{"id": "1", "text": "hi"}])
    print(files.read("a.csv"), files.exists("a.csv"))
EOF
```

## Dependencies

- The core (`skein`), `PyYAML` and `ijson`.
- [skein-drivers-s3](../../../s3/README.md) builds on this package: `S3Files` is a subclass of `LocalFiles`.

## Rules here

- Settings of `LocalFiles`: `root`, `encoding`, `snapshot`. There are no secrets.
- Errors are `DriverError` of kind `invalid_request` or `unavailable`.
- The driver has no retry loop. The core retries a failed call ([core docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md#retries-of-a-call)).
- Details: [docs/files.md](../../../../docs/files.md).

## Test

```console
uv run pytest packages/files -q
```
