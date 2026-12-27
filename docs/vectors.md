# The `vectors` driver

Package `skein-drivers-vectors`, import `skein_drivers_vectors`. It keeps vectors in a SQLite file and finds the nearest ones to a vector. The vectors come from the `embed` of the `model` driver, called by a step.

## The contract

```python
@dataclass(frozen=True)
class Hit:
    id: str
    distance: float      # smaller is nearer
    metadata: dict


class Vectors(Driver):
    def upsert(self, db, collection, ids, vectors, metadata=None) -> None: ...
    def query(self, db, collection, vector, k=5, where=None) -> list[Hit]: ...
    def delete(self, db, collection, ids) -> None: ...
    def count(self, db, collection) -> int: ...
```

- `db` is the path of the file, relative to the project. A step gives it as a `File` output, so the cache and `export` work.
- A file holds any number of collections. `upsert` makes the file and the collection when they are missing. The first `upsert` fixes the number of values of every vector.
- An id that is there already gets the new vector and the new metadata. All calls are safe to repeat.
- One `upsert` is one transaction: all of it is stored, or nothing. Jobs that write to one file wait for each other, up to 30 seconds; after that the error has the kind `unavailable` and is retryable, also when `precheck` meets the busy file.

`precheck` refuses a wrong collection name, an id that is empty or appears twice, lists of different lengths, vectors of different lengths, a value that is not a finite number, a collection name that starts with `sqlite_` or ends in `_vec`, a number in `where` that is not finite or has more than 64 bits, metadata that is not JSON, and a `k` below 1. `SqliteVectors` also refuses a vector whose length or metric differs from the collection in the file, and a vector of zeros with `cosine`.

## `where`: filtering

`where={"lang": "en", "done": True}` keeps the vectors whose metadata has all these values. A value is a text, a number, `true`, `false` or `null`.

**The filter works after the search.** The driver fetches `k × overfetch` vectors, keeps those that fit, and returns the first `k`. With a rare value this can give fewer than `k` hits although there are more in the file. The driver then logs a warning. Raise `overfetch`, or put the groups into collections of their own.

## Exact or approximate

| `index` | What it does | Use it for |
|---|---|---|
| `flat` (default) | Compares with every vector: the result is exact | Up to some thousands of vectors, or when the result must be exact |
| `ann` | Reads only the nearest of `nbucket` groups, with compressed vectors: **the result is approximate** | More vectors than that |

An `ann` collection first works like `flat`. As soon as it has 100 vectors for each bucket, and at least 512, the `upsert` that reaches this number trains the index. This can take long for many buckets and long vectors. Later vectors go into the same index; it is not trained again. To train on new data, make a new collection.

A query reads `nprobe` of the buckets only, so a trained index can give fewer than `k` hits although the collection has more. The driver then logs a warning that names `nprobe`.

Compressed vectors give rough distances. The driver fetches `k × overfetch` of them and sorts by the real distances, so `distance` is always the real one.

## Settings

```toml
[drivers.vectors]
use = "skein_drivers_vectors.sqlite:SqliteVectors"
```

| Setting | Meaning | Default |
|---|---|---|
| `metric` | `cosine` (0 the same direction, 2 the opposite) or `l2` (the length of the difference). A collection keeps the metric it was made with | `cosine` |
| `overfetch` | How many times `k` to fetch, with `where` or a trained index | 4 |
| `index` | `flat` or `ann` | `flat` |
| `nbucket` | `ann`: the number of buckets, 0 or 2 to 65536 | 64 |
| `quantizer` | `ann`: `none`, `pq`, `opq` or `bq` | `opq` |
| `codesize` | `ann`: bytes of a compressed vector, up to 256. 0: vec1 decides | 0 |
| `nprobe` | `ann`: the buckets a query reads, as a share (below 1) or a number (from 1). More is slower and better | 0.05 |
| `extension_path` | A vec1 library built elsewhere | empty: the one built at install |

The options of the index are vec1's own: [user manual](https://sqlite.org/vec1doc.html), [reference](https://sqlite.org/vec1ref.html), read on 22 December 2026.

## The library

The search is done by [vec1](https://sqlite.org/vec1), an extension by the makers of SQLite. The package has its source at a fixed version (0.8, from SQLite 3.55.0; the checksums are in `vendor/VERSION`) and compiles it when it is installed. On x86-64 the library has two builds of the code and chooses on the machine it runs on, so it also works without AVX2. Two things are needed:

1. **A Python whose `sqlite3` can load extensions.** Python from uv, Homebrew and most Linux systems can. Python from python.org for macOS cannot. Test it: `python -c "import sqlite3; sqlite3.Connection.enable_load_extension"` prints nothing when it can.
2. **The library.** The install needs a C compiler (`cc`, or the one in `CC`). Without one, the package installs and the driver says what is missing at first use. Compile it elsewhere and set `extension_path`, or install a compiler and install the package again. On Windows, build `vec1.dll` as vec1's page says and set `extension_path`.

vec1 is in the public domain ([SQLite's copyright page](https://sqlite.org/copyright.html), and the notice at the top of `vec1.c`), which is compatible with this repository's Apache-2.0.

## Recall

Recall says how many of the real nearest neighbours a search finds. `make recall` measures it: 2,000 random vectors in 20 groups, 100 questions, compared with an exact search in plain Python. The result of a release is in [CHANGELOG.md](../CHANGELOG.md). Measure with your own vectors before you choose the options of an `ann` index.

## Tests

The tests that need the real extension **fail** when Python cannot load it, so `make check` cannot pass without them. The usual cause on macOS is an interpreter from python.org. This repository sets `python-preference = "only-managed"` under `[tool.uv]`, so uv uses its own Python, which can. An environment made before that setting keeps its old Python. Make it again:

```console
uv venv --clear --python-preference only-managed
uv sync --all-extras
```

Where no such Python is possible, `SKEIN_ALLOW_NO_VEC1=1` skips these tests instead.
