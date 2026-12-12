# The `model` driver

Package `skein-drivers-model`, import `skein_drivers_model`. One contract for chat models, and one implementation per provider. A step written against `Model` runs with OpenAI, Anthropic or MiniMax by changing one line of `skein.toml`. The same package holds the `speech` driver ([speech.md](speech.md)).

| Implementation | Install | `use` |
|---|---|---|
| OpenAI | `skein-drivers-model[openai]` | `skein_drivers_model.openai:OpenAIModel` |
| Anthropic | `skein-drivers-model[anthropic]` | `skein_drivers_model.anthropic:AnthropicModel` |
| MiniMax | `skein-drivers-model[minimax]` | `skein_drivers_model.minimax:MiniMaxModel` |

The contract has no provider dependency: `pip install skein-drivers-model` alone is enough to plan and to test with fakes. What each provider offers, with the sources, is in [providers.md](providers.md).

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

    # the optional features this contract knows; a fake has them all, an implementation
    # lists the ones its provider offers
    features = frozenset({"structured", "images", "temperature", "tools", "embeddings"})

    @capability(idempotent=True)
    def complete(
        self,
        prompt: str,
        system: str = "",
        history: list[dict[str, str]] | None = None,
        max_tokens: int = 0,
        temperature: float | None = None,
        images: list[str] | None = None,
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
        images: list[str] | None = None,
    ) -> Completion:
        """Answer a prompt with JSON that matches a schema."""
```

- `history` is earlier turns, oldest first: `{"role": "user" | "assistant", "content": "..."}`. `prompt` is the new user turn.
- `max_tokens=0` and `temperature=None` mean: the binding's setting.
- `images` is the paths of image files that go with the prompt ([Images](#images)). `None` and `[]` mean none.
- **Why `idempotent` and not `read_only`.** A model call changes nothing outside, so retrying it and re-running it on resume is fine: a step that uses only `model` is safe. But a dry run executes only read-only steps, and a model call costs money, so a dry run skips it and uses the step's `dry_outputs`.
- Entry point: `model = "skein_drivers_model.contract:Model"` in `skein.drivers`.

## Features

Not every provider offers everything. Each implementation says what it offers in `features`, a subset of the contract's (core docs/08 · Features):

| Feature | Meaning | OpenAI | Anthropic | MiniMax |
|---|---|---|---|---|
| `structured` | `structured` answers | yes | yes | yes (one tool call) |
| `images` | `images` on `complete` and `structured` | yes | yes | yes |
| `temperature` | a `temperature` other than `None` | yes | yes | no: fixed at 1 |
| `tools` | `tools` on `complete` | yes | yes | yes |
| `embeddings` | `embed` | yes | no | no |

- A call that needs a feature the implementation lacks raises `DriverError(retryable=False)` before any request, with a message that names the provider and the feature: `minimax does not take a temperature`. Nothing is ignored in silence.
- A step can read the features of its binding: `ctx.drivers.model.features`. `skein lint` checks that every implementation's features are features of its contract (`L027`), and the wiki page lists them per implementation.

## Images

`images` on `complete` and `structured` is a list of paths of image files. The driver reads each file inside the job, finds its type from its first bytes, checks the provider's limits and sends it Base64-encoded, before the prompt text, in the new user turn. The engine never reads them.

| Check, before any request | OpenAI | Anthropic | MiniMax |
|---|---|---|---|
| type (from the bytes, not the name) | JPEG, PNG, GIF, WebP | JPEG, PNG, GIF, WebP | JPEG, PNG, GIF, WebP |
| size of one image | no own limit | 10 MB Base64-encoded | 10 MB |
| images per call | 1,500 | 600 | 200 |
| all images together, Base64-encoded | 512 MB | 128 MB | 128 MB |

- MB here is 1,000,000 bytes: the stricter reading of the providers' "MB", so the driver never sends what a provider may refuse.
- A file that is missing, is not one of the four types, or breaks a limit raises `DriverError(retryable=False)` naming the file and the limit. Limits the driver cannot check without decoding the image (pixel size, aspect ratio, an animated GIF on OpenAI, Anthropic's 100 images for models with a 200k context window) are left to the provider: its `400` is `retryable=False` with the provider's message.
- `detail` (OpenAI, MiniMax) is not sent: each provider's default applies.
- `history` stays text; images go only with the new prompt.
- The log record of a call with images gets the field `images` (the number of images); a call without images logs what it logged before.

## Tools

`complete(..., tools=[...])` offers the model functions it may call; the answer's `calls` are the calls it chose. One turn: the step decides what to do with the calls. Sending tool results back (an agent loop) is not part of the contract.

```python
@dataclass(frozen=True)
class ToolCall:
    name: str
    arguments: dict[str, Any]

# Completion gets: calls: list[ToolCall] = []   (empty when no tool was called)
```

- A tool is `{"name": ..., "description": ..., "parameters": <schema>}`. `name` as for `structured`; `parameters` in the schema subset, an object at the top; names must differ. Checked before any request (`retryable=False`).
- OpenAI and MiniMax: function tools, not strict. Anthropic: `input_schema`. No tool choice is sent: the model decides.
- Arguments that are not JSON, or do not fit the tool's `parameters`, or a call to a tool that was not offered: `retryable=True`.
- `stop_reason` is `stop` when the model stopped to call tools (OpenAI's and MiniMax's `tool_calls`, Anthropic's `tool_use`).
- Feature `tools`: OpenAI, Anthropic, MiniMax.

## Embeddings

```python
@dataclass(frozen=True)
class Embeddings:
    vectors: list[list[float]]   # one per text, in order
    model: str
    input_tokens: int

class Model(Driver):
    @capability(idempotent=True)
    def embed(self, texts: list[str]) -> Embeddings:
        """One vector per text."""
```

- Feature `embeddings`: OpenAI only. Anthropic and MiniMax do not offer embeddings: `embed` raises `DriverError(retryable=False)` "<provider> does not offer embeddings".
- OpenAI: `POST /v1/embeddings` with the setting `embedding_model` (no default; empty fails before any request). At most 2048 texts, none empty, else `retryable=False` before any request.
- Log record `model call` with `capability` `embed`, `texts`, `input_tokens`; metrics `model_calls`, `model_input_tokens`.

## Schemas

`structured` takes a JSON Schema subset, the same for every provider:

| Keyword | Allowed |
|---|---|
| `type` | `object`, `array`, `string`, `number`, `integer`, `boolean` |
| `properties`, `required` | on objects |
| `items` | on arrays |
| `enum` | on strings |
| `description` | anywhere |

`skein_drivers_model.schema` holds `check_schema(schema)` (raises `ValueError` on anything else), `strict(schema)` (adds `additionalProperties: false` and makes every property required, as OpenAI's strict mode needs), `closed(schema)` (adds `additionalProperties: false` to every object and keeps `required` as given, as Anthropic's JSON outputs need) and `validate(value, schema) -> list[str]` (the errors, empty when it fits). The driver validates every answer itself, whatever the provider promises.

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

The same settings except `base_url` and `organization`. `structured` sends `output_config = {"format": {"type": "json_schema", "schema": closed(schema)}}` (in the request body, like `temperature`) and no tools and no `tool_choice`: the newest models refuse a forced tool with a `400`. The answer is the text of the first text block (thinking blocks may come before it); no text block is `retryable=True`. `name` is checked as for every provider but not sent. `complete` with `tools` never sends `tool_choice`: the model decides (`auto`).

### MiniMax

MiniMax's OpenAI-compatible Chat Completions endpoint, through the OpenAI SDK (MiniMax has no SDK of its own; its docs use the OpenAI one). The extra `minimax` installs the OpenAI SDK.

| Setting | Default | Meaning |
|---|---|---|
| `api_key` | — (secret, required) | |
| `model` | — (required) | for example `MiniMax-M4` |
| `base_url` | `https://api.minimax.io/v1` | |
| `max_tokens` | `32768` | when the call gives `0`. Higher than the others: MiniMax's current models always think, and the thinking counts toward the limit |
| `reasoning_effort` | `""` | `low`, `medium`, `high`, `xhigh` or `max`; empty sends nothing (the provider's default) |
| `temperature` | `None` | must stay `None`: MiniMax ignores it, so a value is an error (`DriverError(retryable=False)` on the first call) |
| `timeout_s` | `120.0` | per request |
| `log_prompts` | `false` | |

- The token limit goes as `max_completion_tokens`, and `reasoning_split: true` goes in the body, so the thinking stays out of `content` on every model.
- `content` is the answer; `reasoning_content` is dropped (not logged, not returned).
- A body with `base_resp.status_code` other than 0 is an error even with HTTP 200: `1000`, `1001`, `1002` and `1013` are `retryable=True`, every other code `retryable=False`. `input_sensitive` or `output_sensitive` with an empty answer is a refusal (`retryable=False`).
- `structured`: MiniMax has no `response_format` and no forced tool choice. The driver offers one function tool named `name` with `parameters = schema`, and the system prompt gets the sentence "Answer only by calling the function <name>." (a system message of its own when the call gives none). MiniMax's `finish_reason` `tool_calls` is `stop`. The arguments of that call are the answer, checked like every other answer; no call, or arguments that are not JSON or do not fit, is `retryable=True`.

There is no default model for any provider: model names change, and a run should say which one it used. A missing `model` is plan problem `C003`.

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
- **A structured answer that is not there.** Anthropic without a text block, OpenAI or Anthropic with text that is not JSON, and any answer that does not fit the schema (extra properties included) are `retryable=True`. A cut answer (`length`) is not.
- **Statuses.** Retryable: 429, every 5xx, 408, 409 and 425. Not retryable: every other status.
- **Shared code.** `errors.py` builds the errors, `common.py` holds `BaseConfig`, the checks above, the feature check, the log record and the metrics, and `media.py` reads and checks image and audio files, so `openai.py`, `anthropic.py` and `minimax.py` only talk to their API.
- **Tests** mock the SDKs' HTTP package (`httpx2`) with `MockTransport`; the tests every provider must pass are written once and run for every provider (`tests/test_providers.py`). A shared test that needs a feature runs only for the providers that have it, and a provider without it has a test that its call fails as described under [Features](#features).

## Not in this package

Agent loops (tool results sent back), streaming answers, files other than images as input (PDF, video), caching of answers. A step that wants caching uses the driver store in a subclass, as in [the core's docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md#state).
