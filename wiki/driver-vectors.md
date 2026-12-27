# Driver `vectors`

Keep vectors in a file, and find the nearest ones to a vector.

Package `skein-drivers-vectors` · interface 1

## How to use

```toml
# skein.toml
[drivers.vectors]
use = "skein_drivers_vectors.sqlite:SqliteVectors"
```

There is no secret. It needs a Python whose `sqlite3` can load extensions. The contract, filtering, the index and the library: [docs/vectors.md](../docs/vectors.md).

## Capabilities

### `upsert(db: 'str', collection: 'str', ids: 'list[str]', vectors: 'list[list[float]]', metadata: 'list[dict[str, Any]] | None' = None) -> 'None'`

Put the vectors into a collection of the file `db`, one id each. Both are made when
they are missing. An id that is there already gets the new vector and metadata.

- Flags: idempotent
- A step that uses it is safe: yes

### `query(db: 'str', collection: 'str', vector: 'list[float]', k: 'int' = 5, where: 'dict[str, Any] | None' = None) -> 'list[Hit]'`

The `k` nearest vectors, the nearest first. `where` keeps those whose metadata has
these values.

- Flags: idempotent
- A step that uses it is safe: yes

### `delete(db: 'str', collection: 'str', ids: 'list[str]') -> 'None'`

Take these ids out. An id that is not there is no error.

- Flags: idempotent
- A step that uses it is safe: yes

### `count(db: 'str', collection: 'str') -> 'int'`

How many vectors the collection has.

- Flags: read-only
- A step that uses it is safe: yes

## Implementations

### `SqliteVectors`

A SQLite file on the disk of the machine the job runs on.

```toml
[drivers.vectors]
use = "skein_drivers_vectors.sqlite:SqliteVectors"
```

Install: `uv add "skein-drivers-vectors @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/vectors"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `metric` | str | "cosine" | no | How far two vectors are apart: cosine or l2. | `metric` | `SKEIN_DRIVERS__VECTORS__METRIC` |
| `overfetch` | int | 4 | no | With `where`, or a compressed index: fetch this many times k, then choose. | `overfetch` | `SKEIN_DRIVERS__VECTORS__OVERFETCH` |
| `index` | str | "flat" | no | flat: exact. ann: approximate, for many vectors. | `index` | `SKEIN_DRIVERS__VECTORS__INDEX` |
| `nbucket` | int | 64 | no | ann: the number of buckets. | `nbucket` | `SKEIN_DRIVERS__VECTORS__NBUCKET` |
| `quantizer` | str | "opq" | no | ann: how to compress: none, pq, opq or bq. | `quantizer` | `SKEIN_DRIVERS__VECTORS__QUANTIZER` |
| `codesize` | int | 0 | no | ann: bytes of a compressed vector. 0: vec1 decides. | `codesize` | `SKEIN_DRIVERS__VECTORS__CODESIZE` |
| `nprobe` | float | 0.05 | no | ann: the buckets a query reads: a share below 1, a number from 1. | `nprobe` | `SKEIN_DRIVERS__VECTORS__NPROBE` |
| `extension_path` | str | "" | no | A vec1 library built elsewhere. | `extension_path` | `SKEIN_DRIVERS__VECTORS__EXTENSION_PATH` |

## Example fake script

```yaml
# A fake script for the Vectors contract: scripted answers, no I/O.
samples:
  upsert: {db: notes.db, collection: notes, ids: [a], vectors: [[1.0, 0.0]], metadata: [{lang: en}]}
  query: {db: notes.db, collection: notes, vector: [1.0, 0.0], k: 2, where: {lang: en}}
  delete: {db: notes.db, collection: notes, ids: [a]}
  count: {db: notes.db, collection: notes}
answers:
  upsert: null
  query:
    - {id: a, distance: 0.0, metadata: {lang: en}}
    - {id: b, distance: 0.3, metadata: {lang: en}}
  delete: null
  count: 2
```
