# Stage 4 · The `Model` contract and OpenAI

Result: `skein_drivers_model` with the provider-free contract, schema helpers, error mapping, and `OpenAIModel`, tested against a mocked HTTP API.

Read first: [docs/model.md](../docs/model.md) completely, `../Core/docs/08-drivers.md`, `../Core/docs/17-settings-and-services.md`, `../Core/docs/06-kinds.md` (dry run and safe steps).

---

### T4.1 · The contract, `Completion` and the fake

Build:
- `contract.py`: `Completion` and `Model` exactly as in docs/model.md.
- `fixtures/model.yaml`: answers for `complete` and `structured`.
- `__init__.py` exports `Model` and `Completion`, keeps `SKEIN_INTERFACE = 0`, and imports no provider SDK.
- The template's `echo`, `LocalModel` and fixture are replaced. Until T4.3 the package has no implementation; `L021` has nothing to check.

Tests: capabilities and flags (`idempotent`, not `read_only`); a step that declares only `model` is safe (plan a one-line feature and check the plan); a dry run skips it; the fake builds `Completion` from the script; `import skein_drivers_model` works with neither SDK installed (run in a subprocess with `sys.modules` blocking `openai` and `anthropic`).

Done when:
```console
uv run pytest packages/model -q
uv run skein lint packages/model
make check
```

---

### T4.2 · Schemas

Read: [docs/model.md · Schemas](../docs/model.md#schemas).

Build: `schema.py`: `check_schema`, `strict`, `validate`.

Details:
- `validate` returns paths with each error: `$.labels[2]: expected string`.
- `strict` does not change the input; it returns a copy.
- No `jsonschema` dependency: the subset is small enough to check by hand.

Tests: every keyword; nested objects and arrays; every kind of error; `strict` on nested objects; `check_schema` rejects `$ref`, `oneOf`, `pattern`, `format`.

Done when:
```console
uv run pytest packages/model -q -k schema
uv run skein lint packages/model
make check
```

---

### T4.3 · `OpenAIModel`

Read: [docs/model.md · Settings](../docs/model.md#settings), [Errors](../docs/model.md#errors), [Log and metrics](../docs/model.md#log-and-metrics).

Build:
- `errors.py`: `from_status(provider, model, status, message) -> DriverError` and the timeout and connection cases, shared by providers.
- `openai.py`: `OpenAIModel(Model)` with `Config(Settings)` as in the docs; `_client()` builds `openai.OpenAI(api_key=..., base_url=... or None, organization=... or None, timeout=..., max_retries=0)`; tests replace it.
- `complete` and `structured` as in the docs, with log records and metrics.

Details:
- `structured` checks the schema before the request, parses `message.content` as JSON, validates it, and puts the value in `data`. A `message.refusal` is a non-retryable error.
- `stop_reason` is the choice's `finish_reason`; `length` on `structured` is non-retryable.
- `model` in `Completion` is the response's `model`.
- Use `openai.OpenAI(http_client=httpx.Client(transport=httpx.MockTransport(handler)))` in tests. Keep recorded response bodies in `packages/model/tests/responses/` as JSON files written by hand from the API reference.

Tests: a text answer; a structured answer; an answer that is not JSON; one that does not fit; a refusal; each error row (429, 500, 400, 401, timeout, connection); settings from `settings=` and from the environment (`SKEIN_DRIVERS__MODEL__API_KEY`); the key never appears in a log record, an error message or the run folder; log records and metrics; `log_prompts`.

Done when:
```console
uv run pytest packages/model -q -k openai
uv run skein lint packages/model
make check
```

---

### T4.4 · A feature that uses it, and a live test

Build:
- `packages/model/tests/project/`: a project with one step that classifies a text with `structured` into one of a list of labels, and a feature that runs it, in the language of core 0.2.1. The step declares its output with a rule (`"label": "required|in:…"`) so a test shows the core rejecting an answer outside the list.
- A feature test on `OpenAIModel` with the mocked transport, through `run_feature(..., drivers={"model": ...})` (an `OpenAIModel` whose `_client` is replaced).
- `tests/test_live_openai.py`, marked `live`: one `complete` and one `structured` call against the real API, skipped unless `SKEIN_DRIVERS__MODEL__API_KEY` and `SKEIN_DRIVERS__MODEL__MODEL` are set.

Tests: the output label; the run metrics include `model_calls` and tokens; a 429 then a 200 is retried by Skein (two attempts in the run folder) and passes.

Done when:
```console
uv run pytest packages/model -q
uv run skein lint packages/model
make check
```
The live test is run once by hand if a key is available, and the report says whether it was.
