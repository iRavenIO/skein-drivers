# Driver `search`

Find the passages of a set of documents that best match a text.

Package `skein-drivers-search` · interface 1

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

## Capabilities

### `build(paths: 'list[str]', out_dir: 'str') -> 'str'`

Split the documents into passages and index them into out_dir. Returns the index path.

- Flags: idempotent
- A step that uses it is safe: yes

### `query(index: 'str', text: 'str', k: 'int' = 5, under: 'str | list[str] | None' = None) -> 'list[Passage]'`

The k passages that best match the text, best first. `under`: only documents in
this folder, or in one of these folders.

- Flags: read-only
- A step that uses it is safe: yes

## Implementations

None in this package.

## Example fake script

```yaml
# A fake script for the Search contract: scripted answers, no I/O.
answers:
  build: out/search
  query:
    - {source: docs/refunds.md, start: 0, stop: 120, text: "Refunds are paid within 14 days.", score: 2.4}
    - {source: docs/billing.md, start: 40, stop: 160, text: "Invoices are sent on the first day.", score: 1.1}
```
