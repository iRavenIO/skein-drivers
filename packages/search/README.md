# skein-drivers-search

The `search` driver for Skein: the passages of a set of documents that best match a text.

- `Search` (the contract): `build(paths, out_dir)` indexes documents, `query(index, text, k)` gives the best passages.
- `LocalSearch`: BM25 over words, no dependency beyond the core, for corpora of up to a few hundred megabytes. Settings: `passage_chars`, `extensions`, `encoding`.

```toml
# skein.toml
[drivers.search]
use = "skein_drivers_search.local:LocalSearch"
```

An example project, with ten documents, an index built once and five questions answered by an outline, is in `tests/project/`.

Specification: [docs/search.md](../../docs/search.md). Wiki: [driver-search](../../wiki/driver-search.md)
