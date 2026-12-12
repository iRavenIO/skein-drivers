# The `model` driver

Package `skein-drivers-model`, import `skein_drivers_model`. One contract for chat models, and one implementation per provider. A step written against `Model` runs with OpenAI or Anthropic by changing one line of `skein.toml`.

| Implementation | Install | `use` |
|---|---|---|
| OpenAI | `skein-drivers-model[openai]` | `skein_drivers_model.openai:OpenAIModel` |
| Anthropic (after OpenAI) | `skein-drivers-model[anthropic]` | `skein_drivers_model.anthropic:AnthropicModel` |

The contract has no provider dependency: `pip install skein-drivers-model` alone is enough to plan and to test with fakes.

## The contract

```python
# skein_drivers_model/contract.py
from dataclasses import dataclass
from typing import Any

from skein import Driver, capability


@dataclass(frozen=True)
class Completion:
    text: str                 # the answer as text; for `structured`, the JSON text
    data: Any                 # `structured`: the parsed, checked value; `complete`: None
    model: str                # the model that answered, as the provider reports it
    input_tokens: int
    output_tokens: int
    stop_reason: str          # "stop", "length", or the provider's own value


class Model(Driver):
    """Ask a chat model."""

    @capability(idempotent=True)
    def complete(
        self,
        prompt: str,
        system: str = "",
        history: list[dict[str, str]] | None = None,
        max_tokens: int = 0,
        temperature: float | None = None,
    ) -> Completion:
        """Answer a prompt in text."""

    @capability(idempotent=True)
    def structured(
        self,
        prompt: str,
        schema: dict[str, Any],
        system: str = "",
        name: str = "result",
        max_tokens: int = 0,
    ) -> Completion:
        """Answer a prompt with JSON that matches a schema."""
```

- `history` is earlier turns, oldest first: `{"role": "user" | "assistant", "content": "..."}`. `prompt` is the new user turn.
- `max_tokens=0` and `temperature=None` mean: the binding's setting.
- **Why `idempotent` and not `read_only`.** A model call changes nothing outside, so retrying it and re-running it on resume is fine: a step that uses only `model` is safe. But a dry run executes only read-only steps, and a model call costs money, so a dry run skips it and uses the step's `dry_outputs`.
- Entry point: `model = "skein_drivers_model.contract:Model"` in `skein.drivers`.

## Schemas

`structured` takes a JSON Schema subset, the same for every provider:

| Keyword | Allowed |
|---|---|
| `type` | `object`, `array`, `string`, `number`, `integer`, `boolean` |
| `properties`, `required` | on objects |
| `items` | on arrays |
| `enum` | on strings |
| `description` | anywhere |

`skein_drivers_model.schema` holds `check_schema(schema)` (raises `ValueError` on anything else), `strict(schema)` (adds `additionalProperties: false` and makes every property required, as OpenAI's strict mode needs) and `validate(value, schema) -> list[str]` (the errors, empty when it fits). The driver validates every answer itself, whatever the provider promises.

| Situation | Result |
|---|---|
| a schema outside the subset | `DriverError(retryable=False)` before any request |
| the answer is not JSON, or does not fit the schema | `DriverError(retryable=True)`: the step's retry asks again |
| the model refused | `DriverError(retryable=False)`, message includes the refusal text |

## Settings

`config/drivers/<binding>.yaml`; the key from the environment, for example `SKEIN_DRIVERS__MODEL__API_KEY`.

### OpenAI

| Setting | Default | Meaning |
|---|---|---|
| `api_key` | — (secret, required) | |
| `model` | — (required) | the model name |
| `base_url` | `""` | another endpoint (a proxy, a compatible server); empty means the SDK default |
| `organization` | `""` | |
| `max_tokens` | `1024` | when the call gives `0` |
| `temperature` | `None` | when the call gives `None`; `None` sends nothing |
| `timeout_s` | `60.0` | per request |
| `log_prompts` | `false` | log prompt and answer text at debug level |

The OpenAI SDK's own retries are turned off (`max_retries=0`): Skein's retry policy decides. `complete` and `structured` use Chat Completions; `structured` sends `response_format = {"type": "json_schema", "json_schema": {"name": name, "schema": strict(schema), "strict": true}}`.

### Anthropic

The same settings except `base_url` and `organization`. `structured` forces one tool named `name` with `input_schema = schema` (`tool_choice = {"type": "tool", "name": name}`) and reads its input as the answer.

There is no default model for either provider: model names change, and a run should say which one it used. A missing `model` is plan problem `C003`.

## Errors

| Provider error | `DriverError` |
|---|---|
| rate limit (429), server error (5xx), timeout, connection error | `retryable=True` |
| authentication, permission, not found, bad request (400, 401, 403, 404, 422) | `retryable=False` |
| `stop_reason` is `length` on `structured` (the JSON is cut) | `retryable=False`; raise `max_tokens` |

The message always names the provider, the model and the status code; never the API key or the prompt.

## Log and metrics

- One `self.log.info` record per call: `fields` = `provider`, `model`, `capability`, `input_tokens`, `output_tokens`, `duration_ms`, `stop_reason`. With `log_prompts`, one `debug` record with `prompt`, `system` and `text`.
- Metrics per call: `model_calls` +1, `model_input_tokens`, `model_output_tokens`.
- No cost metric: prices change and differ per account.

## Fakes

`fixtures/model.yaml` scripts `complete` and `structured`. A scripted answer is a mapping with the fields of `Completion`; the fake builds the dataclass from it.

```yaml
answers:
  structured:
    $sequence:
      - {text: '{"label": "bug"}', data: {label: bug}, model: fake, input_tokens: 10, output_tokens: 3, stop_reason: stop}
      - {text: '{"label": "billing"}', data: {label: billing}, model: fake, input_tokens: 12, output_tokens: 3, stop_reason: stop}
```

The core's `fake()` already builds a dataclass return value from a mapping.

## Details of the implementation

- **Checked before any request** (`DriverError(retryable=False)`): the schema (the subset above, and an object at the top, because both providers take only that), the `name` (1 to 64 letters, digits, `-` or `_`), and each `history` turn (`user` or `assistant`, with text).
- **Token limit.** OpenAI: `max_completion_tokens` (its current models refuse `max_tokens`); with `base_url` set, `max_tokens`, which compatible servers still expect. Anthropic: `max_tokens`.
- **Temperature.** Sent only when the call or the setting gives one. For Anthropic it goes in the request body (`extra_body`), because the typed `create()` of current SDKs has no such parameter.
- **`stop_reason`.** OpenAI: the choice's `finish_reason` as it is. Anthropic: `end_turn`, `stop_sequence` and `tool_use` give `stop`, `max_tokens` gives `length`, any other value passes through. A refusal (OpenAI's `message.refusal`, Anthropic's `stop_reason` `refusal`) is an error whatever the reason.
- **A structured answer that is not there.** Anthropic without the forced tool call, OpenAI with text that is not JSON, and any answer that does not fit the schema (extra properties included) are `retryable=True`. A cut answer (`length`) is not.
- **Statuses.** Retryable: 429, every 5xx, 408, 409 and 425. Not retryable: every other status.
- **Shared code.** `errors.py` builds the errors, and `common.py` holds `BaseConfig`, the checks above, the log record and the metrics, so `openai.py` and `anthropic.py` only talk to their SDK.
- **Tests** mock the SDKs' HTTP package (`httpx2`) with `MockTransport`; the tests every provider must pass are written once and run for both (`tests/test_providers.py`).

## Not in this package

Tool calling and agent loops, streaming answers, images and files as input, embeddings, caching of answers. A step that wants caching uses the driver store in a subclass, as in [the core's docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md#state).
