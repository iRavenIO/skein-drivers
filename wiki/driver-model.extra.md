## How to use

```toml
# skein.toml
[drivers.model]
use = "skein_drivers_model.openai:OpenAIModel"     # or skein_drivers_model.anthropic:AnthropicModel
```

```yaml
# config/drivers/model.yaml
model: "<the model name>"
max_tokens: 1024
```

```console
export SKEIN_DRIVERS__MODEL__API_KEY=...     # the key is a secret: only from the environment
```

Schemas, errors, log and metrics: [docs/model.md](../docs/model.md).
