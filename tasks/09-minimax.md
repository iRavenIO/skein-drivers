# Stage 9 · MiniMax: structured answers

Result: `MiniMaxModel` gives structured answers, so every step that uses `model` runs on MiniMax.

Read first: [docs/model.md](../docs/model.md) (Settings · MiniMax), [docs/providers.md](../docs/providers.md) (MiniMax).

---

### T9.1 · `structured` on MiniMax

Read: model.md · Settings · MiniMax (`structured`).

Build:
- One function tool named `name` with `parameters = schema` and a description; no `tool_choice` (MiniMax takes only `auto`). The system prompt gets one more sentence: answer by calling the tool `name`.
- The arguments of the first call to `name` are the answer (JSON text), checked by `_structured_answer`; no call is `retryable=True`.
- `features = {"structured", "images"}`.

Tests: MiniMax now runs the shared `structured` tests; its own tests for a tool call, no tool call, arguments that are not JSON, a call to another tool name, a cut answer (`length`).

Done when:
```console
uv run pytest packages/model -q
make check
```

### T9.2 · A live test, docs

Build: a live `structured` test for MiniMax (skipped without `SKEIN_DRIVERS__MINIMAX__…`); model.md's feature table says yes for MiniMax `structured`; the wiki.

Done when:
```console
uv run skein docs packages/* --out wiki/ --check
make check
make -C .. check-all
```
