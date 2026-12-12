# Changelog

Every package has its own version; this repository tags them as `files-v0.1.0`, `model-v0.1.0`, `model-v0.2.0` and `search-v0.1.0`. All are built for the core's version 0.2.1 (interface 0); `skein-drivers-model` 0.2.0 needs the core's `Driver.features` (core commit `ae71127`, after 0.2.1).

## 0.2.0

### skein-drivers-model 0.2.0

- Features: `Model.features` and `Speech.features` list the optional features; each implementation lists the ones its provider offers, and a call that needs a missing one fails before any request (core: `Driver.features`, lint rule `L027`).
- Images as input: `images` (paths of image files) on `complete` and `structured`, for OpenAI, Anthropic and MiniMax. Type from the bytes, the providers' limits checked before any request.
- `MiniMaxModel`: MiniMax's chat models through its OpenAI-compatible endpoint: text, structured answers (one tool call) and images; no temperature.
- The `speech` driver: `Speech.transcribe` with `OpenAISpeech` and `MiniMaxSpeech`.
- Tool calling: `tools` on `complete` and `Completion.calls` (`ToolCall`), for OpenAI, Anthropic and MiniMax. One turn; no tool results go back.
- Embeddings: `Model.embed` (`Embeddings`), OpenAI only (setting `embedding_model`); Anthropic and MiniMax fail with "does not offer embeddings".
- Text to speech: `Speech.speak` (`Spoken`), for OpenAI (its endpoint shuts down on 2027-01-06) and MiniMax; settings `speak_model` and `voice`.
- New extra `minimax`.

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
