# Stage 10 · Tool calling, embeddings, text to speech

Result: the rest of what at least one of the three providers offers and Skein can use: tool calling on `Model`, embeddings on `Model`, and `speak` on `Speech`. Nothing beyond these three without asking first.

Read first: [docs/providers.md](../docs/providers.md). Each task starts by reading the provider pages it names and writing the facts it relies on into providers.md (source and date), then the contract into model.md or speech.md, before any code.

---

### T10.1 · Tool calling

Read: OpenAI function calling, Anthropic tool use, MiniMax tool use (providers.md · sources).

Build:
- `complete(..., tools: list[dict[str, Any]] | None = None)`: each tool `{name, description, parameters}` (parameters in the schema subset of model.md). `Completion` gets `calls: list[ToolCall]` (default empty) with `ToolCall(name: str, arguments: dict[str, Any])`.
- One turn: the model chooses tools and their arguments; the step decides what to do with them. Sending tool results back (an agent loop) is not part of it.
- Feature `tools`: OpenAI, Anthropic, MiniMax.

Tests: the shared provider tests for tools (the request shape per provider, calls read back, arguments that are not JSON are `retryable=True`); old fakes and old `Completion` mappings still build.

Done when:
```console
uv run pytest packages/model -q
make check
```

### T10.2 · Embeddings

Read: OpenAI embeddings (providers.md · sources).

Build: a capability `embed(texts: list[str]) -> Embeddings` on `Model` (`Embeddings(vectors: list[list[float]], model: str, input_tokens: int)`), `idempotent`. Feature `embeddings`: OpenAI only; Anthropic and MiniMax raise "<provider> does not offer embeddings". A setting `embedding_model` (no default) for OpenAI.

Tests: the request and the answer in order; the batch limit; the two providers without it fail before any request; the fake.

Done when:
```console
uv run pytest packages/model -q
uv run skein lint packages/model
make check
```

### T10.3 · Text to speech

Read: OpenAI text to speech, MiniMax synchronous text to speech over HTTP (providers.md · sources).

Build: a capability `speak(text: str, target: str, voice: str = "", format: str = "mp3") -> Spoken` on `Speech` (`Spoken(path: str, bytes: int, format: str, model: str)`), `idempotent` (the same text to the same file twice gives the same file). Feature `speak`: OpenAI (on its deprecated endpoint, until 2027-01-06) and MiniMax. The driver writes `target` itself, by atomic replacement. Settings `speak_model` and `voice` per provider (docs/speech.md · Text to speech).

Tests: the request per provider, the file written, a voice or format the provider does not list fails before any request, errors; the fake.

Done when:
```console
uv run pytest packages/model -q
uv run skein lint packages/model
make check
```

### T10.4 · Live tests, docs

Build: live tests for each new feature and provider (marked `live`, not run); model.md, speech.md, providers.md and the wiki in sync.

Done when:
```console
uv run skein docs packages/* --out wiki/ --check
make check
make -C .. check-all
```
