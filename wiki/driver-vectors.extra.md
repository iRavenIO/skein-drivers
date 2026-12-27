## How to use

```toml
# skein.toml
[drivers.vectors]
use = "skein_drivers_vectors.sqlite:SqliteVectors"
```

There is no secret. It needs a Python whose `sqlite3` can load extensions. The contract, filtering, the index and the library: [docs/vectors.md](../docs/vectors.md).
