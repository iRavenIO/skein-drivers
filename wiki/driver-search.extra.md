## How to use

```toml
# skein.toml
[drivers.search]
use = "skein_drivers_search.local:LocalSearch"
```

```yaml
# config/drivers/search.yaml
passage_chars: 1200
extensions: [".md", ".txt"]
```

There is no secret. Passages, the index and the query: [docs/search.md](../docs/search.md).
