# skein-drivers-model

The `model` driver for Skein: one contract for chat models (`complete`, `structured`) and one implementation per provider, `OpenAIModel` and `AnthropicModel`. The contract needs no provider package.

## Install

```console
pip install "skein-drivers-model[openai]"      # or [anthropic], or both
```

## Bind it

```toml
# skein.toml
[drivers.model]
use = "skein_drivers_model.openai:OpenAIModel"   # or skein_drivers_model.anthropic:AnthropicModel
```

```yaml
# config/drivers/model.yaml
model: "<the model name>"   # required: there is no default
max_tokens: 1024
temperature: null
timeout_s: 60.0
log_prompts: false          # log prompt and answer text at debug level
# OpenAI only: base_url, organization
```

The key is a secret and comes only from the environment: `SKEIN_DRIVERS__MODEL__API_KEY`. A binding called `claude` reads `SKEIN_DRIVERS__CLAUDE__API_KEY`.

## Use it in a step

```python
from skein import Result, then

SCHEMA = {
    "type": "object",
    "properties": {"label": {"type": "string"}},
    "required": ["label"],
}

@then(
    "classify the text {text}",
    drivers={"model": ["structured"]},
    outputs={"label": "required|in:bug,billing,other"},
)
def classify(ctx, text):
    """Classify a text with a model."""
    answer = ctx.drivers.model.structured(f"Classify: {text}", SCHEMA)
    return Result(0, outputs={"label": answer.data["label"]})
```

A step that uses only `model` is safe (retried, re-run on resume) and is skipped by a dry run, which uses its `dry_outputs`. Tests mock the HTTP package of the SDK; real calls are in tests marked `live`.

Specification: [docs/model.md](../../docs/model.md). Wiki: [driver-model](../../wiki/driver-model.md)
