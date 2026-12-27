# Driver `model`

Ask a chat model.

Package `skein-drivers-model` · interface 1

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

## Capabilities

### `complete(prompt: 'str', system: 'str' = '', history: 'list[dict[str, str]] | None' = None, max_tokens: 'int' = 0, temperature: 'float | None' = None, images: 'list[str] | None' = None, tools: 'list[dict[str, Any]] | None' = None) -> 'Completion'`

Answer a prompt in text. `images`: paths of image files that go with the prompt.
`tools`: functions the model may call, `{name, description, parameters}`; the calls it
chose are in `calls`.

- Flags: idempotent
- A step that uses it is safe: yes

### `structured(prompt: 'str', schema: 'dict[str, Any]', system: 'str' = '', name: 'str' = 'result', max_tokens: 'int' = 0, images: 'list[str] | None' = None) -> 'Completion'`

Answer a prompt with JSON that matches a schema. `images`: paths of image files.

- Flags: idempotent
- A step that uses it is safe: yes

### `embed(texts: 'list[str]') -> 'Embeddings'`

One vector per text, in order. Only some providers offer it (feature `embeddings`).

- Flags: idempotent
- A step that uses it is safe: yes

## Implementations

Features this contract knows: `embeddings`, `images`, `structured`, `temperature`, `tools`

None in this package.

## Example fake script

```yaml
# A fake script for the Model contract: scripted answers, no I/O.
answers:
  complete:
    text: "Hello from the fake."
    data: null
    model: fake
    input_tokens: 10
    output_tokens: 5
    stop_reason: stop
  structured:
    $sequence:
      - {text: '{"label": "bug"}', data: {label: bug}, model: fake, input_tokens: 10, output_tokens: 3, stop_reason: stop}
      - {text: '{"label": "billing"}', data: {label: billing}, model: fake, input_tokens: 12, output_tokens: 3, stop_reason: stop}
  embed:
    vectors: [[0.1, 0.2, 0.3], [0.4, 0.5, 0.6]]
    model: fake
    input_tokens: 4
# Parameters the contract's checks accept, for the contract suite and `skein lint`.
samples:
  complete:
    history: [{role: user, content: text}]
    tools: [{name: weather, parameters: {type: object, properties: {city: {type: string}}}}]
  structured:
    schema: {type: object, properties: {label: {type: string}}, required: [label]}
```
