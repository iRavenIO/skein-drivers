<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-vectors

The `vectors` driver for Skein keeps vectors in a SQLite file and finds the nearest ones to a vector.

```skein
FLOW: Find the nearest note

  GIVEN three notes are kept
    AS [notes]
  THEN the note nearest to the point 0.9, 0.1 is found in {notes.db}
    AS [near]
```

```text
$ skein run flows/notes.skein
flows/notes.skein  2 lines

ok       line 3  three notes are kept                                      0.5 s
         [vectors] vectors
ok       line 5  the note nearest to the point 0.9, 0.1 is found           0.7 s
                 in {notes.db}
         [vectors] vectors
         the nearest note is 'buy bread', at the distance 0.01

passed   2 lines in 1.2 s
         metrics: driver_calls 2
         see it with: skein show 20261225-055412-6ede
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.vectors]
use = "skein_drivers_vectors:SqliteVectors"
```

`steps/notes.py` has the two steps. In a real flow the vectors come from a model that makes embeddings:

```python
from skein import File, Result, given, then

NOTES = {"buy bread": [1.0, 0.0], "call Ada": [0.0, 1.0], "sell the car": [-1.0, 0.0]}


@given("three notes are kept", drivers={"vectors": ["upsert"]}, outputs={"db": File})
def keep(ctx):
    """Put three vectors into a new file."""
    db = ctx.workdir / "notes.db"
    ctx.drivers.vectors.upsert(str(db), "notes", list(NOTES), list(NOTES.values()))
    return Result(0, outputs={"db": File(db)})


@then(
    "the note nearest to the point {x:float}, {y:float} is found in {db:file}",
    drivers={"vectors": ["query"]},
    outputs={"id": "required"},
)
def find(ctx, x, y, db):
    """The id of the nearest vector."""
    [hit] = ctx.drivers.vectors.query(str(db.path), "notes", [x, y], 1)
    ctx.log.info("the nearest note is %r, at the distance %.2f", hit.id, hit.distance)
    return Result(0, outputs={"id": hit.id})
```

## Install

```console
uv add skein-drivers-vectors
```

The install compiles vec1, an extension of SQLite. It needs a C compiler, or a library built elsewhere, and a Python whose `sqlite3` can load extensions.

## Settings

Write settings in `config/drivers/vectors.yaml`, or as variables such as `SKEIN_DRIVERS__VECTORS__METRIC`. Secrets come only from the environment.

| Setting | Default | Meaning |
|---|---|---|
| `metric` | `cosine` | `cosine` or `l2`, the length of the difference. |
| `index` | `flat` | `flat` is exact. `ann` is approximate, for many vectors. |
| `overfetch` | 4 | With `where` or a compressed index: fetch this many times `k`, then choose. |
| `nbucket` | 64 | `ann`: the number of buckets, 0 or 2 to 65536. |
| `quantizer` | `opq` | `ann`: the compression: `none`, `pq`, `opq` or `bq`. |
| `codesize` | 0 | `ann`: bytes of a compressed vector, up to 256. 0: vec1 decides. |
| `nprobe` | 0.05 | `ann`: the buckets a query reads: a share below 1, a number from 1. |
| `extension_path` | empty | A vec1 library that was built elsewhere. |

There is no secret.

## Methods

| Capability | What it does |
|---|---|
| `upsert(db, collection, ids, vectors, metadata=None)` | Puts vectors into the file `db`. The file and the collection are made when missing. A known id gets the new vector and metadata. |
| `query(db, collection, vector, k=5, where=None)` | The `k` nearest vectors, nearest first. `where` keeps those whose metadata has these values. |
| `delete(db, collection, ids)` | Removes ids. An id that is not there is no error. |
| `count(db, collection)` | How many vectors the collection has. Repeatable. |

## Limits

- Vectors are kept in a file. There is no class for a vector server.

## When it fails

| Message | What to do |
|---|---|
| The install fails to compile vec1 | Install a C compiler, or set `extension_path` to a vec1 library. |
| `<setting> is one of ..., not ...` | Use one of the values in the table above. |

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_vectors/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/vectors/src/skein_drivers_vectors/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/vectors/fixtures/README.md) | example answers for a fake of the driver |
| [vendor/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/vectors/vendor/README.md) | the source of vec1 (public domain), and where it came from (`VERSION`) |
| `hatch_build.py` | compiles vec1 at the install |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/vectors/tests/README.md) | the tests |

It needs the core (`skein`) only.

## Test it

```console
uv run pytest packages/vectors -q
```

## Not finished

- There is no store with a server.

## Documents

[docs/vectors.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/vectors.md) explains the driver in full. [driver-vectors](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-vectors.md) is the generated page of its capabilities and settings.
