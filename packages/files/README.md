# skein-drivers-files

The `files` driver for Skein: read, stream, write and list CSV, TSV, JSON, JSONL, YAML and text files, and index large list files for outlines. Implementation: `LocalFiles`.

## Install

```console
pip install skein-drivers-files
```

## Bind it

```toml
# skein.toml
[drivers.files]
use = "skein_drivers_files:LocalFiles"
```

```yaml
# config/drivers/files.yaml
root: "."          # where relative paths start, relative to the project root
encoding: utf-8
snapshot: true     # index makes a snapshot of the file it indexes
```

There is no secret. A setting can also come from the environment, for example `SKEIN_DRIVERS__FILES__ROOT=data`.

## Use it in a step

```python
from skein import Result, then

@then(
    "copy the rows of {source} to {target}",
    drivers={"files": ["rows", "writer"]},
    outputs={"count": int},
)
def copy_rows(ctx, source, target):
    """Stream the rows of a file into a JSONL file."""
    with ctx.drivers.files.writer(target) as out:
        for row in ctx.drivers.files.rows(source):
            out.write(row)
    return Result(0, outputs={"count": out.count})
```

For files too large to load: `index`, then `slice` and `read_range` inside the passes of an outline (`PER [part] IN {indexed.rows}` with `IN BATCHES OF n` or `IN CHUNKS OF n MB`).

Specification: [docs/files.md](../../docs/files.md). Wiki: [driver-files](../../wiki/driver-files.md)
