<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../docs/logo/skein-white.svg">
  <img src="../../docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-files

The `files` driver for Skein reads, writes and lists CSV, TSV, JSON, JSONL, YAML and text files.

```skein
FLOW: Copy the rows of a file

  THEN the rows of data/names.csv are copied to out/names.jsonl
    AS [copied]
```

```text
$ skein run flows/copy.skein
flows/copy.skein  1 line

ok       line 3  the rows of data/names.csv are copied                     0.8 s
                 to out/names.jsonl
         [files] files
         3 rows are in out/names.jsonl

passed   1 line in 0.8 s
         metrics: driver_calls 2, files_rows_read 3, files_rows_written 3
         see it with: skein show 20261225-054949-2192
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.files]
use = "skein_drivers_files:LocalFiles"
```

`steps/copy.py` has the step. It holds one row at a time, so the size of the file does not matter:

```python
from skein import Result, then


@then(
    "the rows of {source} are copied to {target}",
    drivers={"files": ["rows", "writer"]},
    outputs={"count": int},
)
def copy_rows(ctx, source, target):
    """Stream the rows of a file into a JSONL file."""
    with ctx.drivers.files.writer(target) as out:
        for row in ctx.drivers.files.rows(source):
            out.write(row)
    ctx.log.info("%d rows are in %s", out.count, target)
    return Result(0, outputs={"count": out.count})
```

`data/names.csv` has the rows:

```text
id,name
1,Ada
2,Grace
3,Linus
```

## Install

```console
uv add "skein-drivers-files @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/files"
```

## Settings

```yaml
# config/drivers/files.yaml
root: "."          # where relative paths start, relative to the project root
encoding: utf-8
snapshot: true     # index makes a snapshot of the file it indexes
```

There is no secret. A setting can also come from the environment, for example `SKEIN_DRIVERS__FILES__ROOT=data`.

## Large files

For a file that is too large to load, use `index`, then `slice` and `read_range` inside the passes of an outline (`PER [part] IN {indexed.rows}` with `IN BATCHES OF n` or `IN CHUNKS OF n MB`).

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_files/](src/skein_drivers_files/README.md) | the code |
| [fixtures/](fixtures/README.md) | example answers for a fake of the driver |
| [tests/](tests/README.md) | the tests |

It needs the core (`skein`), `PyYAML` and `ijson`.

## Test it

```console
uv run pytest packages/files -q
```

## Not finished

- Excel, Parquet and compressed files are not read or written.

## Documents

[docs/files.md](../../docs/files.md) explains the driver in full. [driver-files](../../wiki/driver-files.md) is the generated page of its capabilities and settings.
