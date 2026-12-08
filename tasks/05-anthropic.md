# Stage 5 · Anthropic

Result: `AnthropicModel`, behind the same contract, passing the same tests as `OpenAIModel`.

This stage has lower priority than everything before it, but it is part of the plan: do it in order, after Stage 4.

Read first: [docs/model.md](../docs/model.md), especially the Anthropic part of [Settings](../docs/model.md#anthropic).

---

### T5.1 · `AnthropicModel`

Build:
- `anthropic.py`: `AnthropicModel(Model)` with `Config(Settings)`: the OpenAI settings without `base_url` and `organization`. `_client()` builds `anthropic.Anthropic(api_key=..., timeout=..., max_retries=0)`.
- `complete`: Messages API; `system` as the `system` parameter; the text of the `text` blocks joined.
- `structured`: one tool named `name` with `input_schema = schema`, `tool_choice = {"type": "tool", "name": name}`; the tool-use block's `input` is the value; `text` is its JSON.
- Errors through `errors.py`; log records and metrics as for OpenAI, with `provider = "anthropic"`.

Details:
- `stop_reason` is the response's `stop_reason` (`end_turn` becomes `stop`, `max_tokens` becomes `length`, `tool_use` becomes `stop`; others pass through).
- Move the provider-independent tests of Stage 4 into a shared, parametrized module so both implementations run them, rather than copying them.

Tests: the shared tests for both providers; Anthropic-specific response shapes; a live test marked `live`, skipped without `SKEIN_DRIVERS__MODEL__API_KEY` and `SKEIN_DRIVERS__MODEL__MODEL` for an Anthropic binding (use a separate binding name `claude` in the live project: `SKEIN_DRIVERS__CLAUDE__…`).

Done when:
```console
uv run pytest packages/model -q
uv run skein lint packages/model
make check
```
