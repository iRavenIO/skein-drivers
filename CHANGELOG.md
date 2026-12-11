# Changelog

Every package has its own version; this repository tags them as `files-v0.1.0`, `model-v0.1.0` and `search-v0.1.0`. All three are built for the core's version 0.2.1 (interface 0).

## 0.1.0

### skein-drivers-files 0.1.0

- The `Files` contract: `read`, `rows`, `exists`, `list`, `write`, `writer`, and for large sources `index`, `slice` and `read_range`.
- `LocalFiles`: CSV, TSV, JSON (streamed with `ijson`), JSONL, YAML and text; atomic writes; settings `root`, `encoding` and `snapshot`.
- Large sources: `index` reads a list file once (record finder, offsets, copy-on-write clone or copy while reading, SHA-256), writes the core's offsets format and returns the fields of `Rows`; `slice` and `read_range` read by seeking. Memory stays flat (2.4 GB indexed with a peak of 8 MB).
- `batched` for Python 3.11.

### skein-drivers-model 0.1.0

- The `Model` contract: `complete` and `structured`, and `Completion`.
- The schema subset of `structured` (`check_schema`, `strict`, `validate`).
- `OpenAIModel` (Chat Completions) and `AnthropicModel` (Messages API, a forced tool for `structured`); error mapping to `DriverError(retryable=...)`; log records and metrics per call. The contract imports no provider SDK.

### skein-drivers-search 0.1.0

- The `Search` contract: `build` and `query`, and `Passage`.
- `LocalSearch`: passages (paragraphs, headings, sentence cuts), BM25 over words, an index of two files, no dependency beyond the core.

### Repository

- A uv workspace, `make check` (ruff, mypy, tests without network, `skein lint`, `skein docs --check`), the template and `scripts/new.py`.
- Needs the core's pull request that lets a fake build `list[Passage]` (iRavenIO/Skein #9).
