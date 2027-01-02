# The `model` driver

Package `skein-drivers-model`, import `skein_drivers_model`. One contract for chat models, and one implementation per provider. A step written against `Model` runs with OpenAI, Anthropic, Gemini or MiniMax by changing one line of `skein.toml`. The same package holds the `speech` driver ([speech.md](speech.md)).

| Implementation | Install | `use` |
|---|---|---|
| OpenAI, **not tested live** | `skein-drivers-model[openai]` | `skein_drivers_model.openai:OpenAIModel` |
| Anthropic | `skein-drivers-model[anthropic]` | `skein_drivers_model.anthropic:AnthropicModel` |
| Gemini, **not tested live** | `skein-drivers-model[gemini]` | `skein_drivers_model.gemini:GeminiModel` |
| MiniMax | `skein-drivers-model[minimax]` | `skein_drivers_model.minimax:MiniMaxModel` |

"Not tested live" means that nobody has run this version against the real API. Its tests use recorded answers.

The contract has no provider dependency: the package without an extra is enough to plan and to test with fakes. What each provider offers, with the sources, is in [providers.md](providers.md).

## The contract

```python
# skein_drivers_model/contract.py
from dataclasses import dataclass, field
from typing import Any

from skein import Driver, capability


@dataclass(frozen=True)
class Completion:
    text: str                 # the answer as text; for `structured`, the JSON text
    data: Any                 # `structured`: the parsed, checked value; `complete`: None
    model: str                # the model that answered, as the provider reports it
    input_tokens: int         # all input tokens, cached ones included
    output_tokens: int
    stop_reason: str          # "stop", "length", or the provider's own value
    calls: list[ToolCall] = field(default_factory=list)  # the tools the model chose
    left: Left | None = None  # what a gateway leaves the run: `credits` and `calls`; else None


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
        tools: list[dict[str, Any]] | None = None,
    ) -> Completion:
        """Answer a prompt in text."""

    @capability(idempotent=True, answer_schema="schema")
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

    @capability(idempotent=True)
    def embed(self, texts: list[str]) -> Embeddings:
        """One vector per text, in order."""
```

- `history` is earlier turns, oldest first: `{"role": "user" | "assistant", "content": "..."}`. `prompt` is the new user turn.
- `max_tokens=0` and `temperature=None` mean: the binding's setting.
- `images` is the paths of image files that go with the prompt ([Images](#images)). `None` and `[]` mean none.
- **Why `idempotent` and not `read_only`.** A model call changes nothing outside, so retrying it and re-running it on resume is fine: a step that uses only `model` is safe. But a dry run executes only read-only steps, and a model call costs money, so a dry run skips it and uses the step's `dry_outputs`.
- Entry point: `model = "skein_drivers_model.contract:Model"` in `skein.drivers`.

## Features

Not every provider offers everything. Each implementation says what it offers in `features`, a subset of the contract's (core docs/08 · Features):

| Feature | Meaning | OpenAI | Anthropic | Gemini | MiniMax |
|---|---|---|---|---|---|
| `structured` | `structured` answers | yes | yes | yes | yes (one tool call) |
| `images` | `images` on `complete` and `structured` | yes | yes | yes | yes |
| `temperature` | a `temperature` other than `None` | yes | yes | yes | no: fixed at 1 |
| `tools` | `tools` on `complete` | yes | yes | yes | yes |
| `embeddings` | `embed` | yes | no | yes | no |

- A call that needs a feature the implementation lacks raises `DriverError(retryable=False)` before any request, with a message that names the provider and the feature: `minimax does not take a temperature`. Nothing is ignored in silence.
- A step can read the features of its binding: `ctx.drivers.model.features`. `skein lint` checks that every implementation's features are features of its contract (`L027`), and the wiki page lists them per implementation.

## Images

`images` on `complete` and `structured` is a list of paths of image files. The driver reads each file inside the job, finds its type from its first bytes, checks the provider's limits and sends it Base64-encoded, before the prompt text, in the new user turn. The engine never reads them.

| Check, before any request | OpenAI | Anthropic | Gemini | MiniMax |
|---|---|---|---|---|
| type (from the bytes, not the name) | JPEG, PNG, GIF, WebP | JPEG, PNG, GIF, WebP | JPEG, PNG, WebP | JPEG, PNG, GIF, WebP |
| size of one image | no own limit | 10 MB Base64-encoded | no own limit | 10 MB |
| images per call | 1,500 | 600 | 3,600 | 200 |
| all images together, Base64-encoded | 512 MB | 128 MB | 20 MB | 128 MB |

- MB here is 1,000,000 bytes: the stricter reading of the providers' "MB", so the driver never sends what a provider may refuse.
- A file that is missing, is not a type the provider takes, or breaks a limit raises `DriverError(retryable=False)` naming the file and the limit. Limits the driver cannot check without decoding the image (pixel size, aspect ratio, an animated GIF on OpenAI, Anthropic's 100 images for models with a 200k context window) are left to the provider: its `400` is `retryable=False` with the provider's message.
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
- OpenAI and MiniMax: function tools, not strict. Anthropic: `input_schema`. Gemini: function declarations. No tool choice is sent: the model decides.
- Arguments that are not JSON, or do not fit the tool's `parameters`, or a call to a tool that was not offered: `retryable=True`. A tool call in an answer cut at `max_tokens` is `retryable=False`: raise `max_tokens`.
- `stop_reason` is `stop` when the model stopped to call tools (OpenAI's and MiniMax's `tool_calls`, Anthropic's `tool_use`).
- Feature `tools`: OpenAI, Anthropic, Gemini, MiniMax.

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

- Feature `embeddings`: OpenAI and Gemini ([Gemini](#gemini)). Anthropic and MiniMax do not offer embeddings: `embed` raises `DriverError(retryable=False)` "<provider> does not offer embeddings".
- OpenAI: `POST /v1/embeddings` with the setting `embedding_model` (no default; empty fails before any request). `texts` is a list, not one text. At most 2048 texts, none empty, else `retryable=False` before any request.
- Log record `model call` with `capability` `embed`, `texts`, `input_tokens`. The tokens are in the call record.

## Schemas

`structured` takes a JSON Schema subset, the same for every provider:

| Keyword | Allowed |
|---|---|
| `type` | `object`, `array`, `string`, `number`, `integer`, `boolean`; or a list of one of them and `"null"`, for example `["string", "null"]` |
| `properties`, `required` | on objects |
| `items` | on arrays |
| `enum` | on strings; may hold `null` when the type list has `"null"` |
| `minimum`, `maximum` | on numbers and integers; not sent, checked on the answer |
| `minLength`, `maxLength` | on strings; not sent, checked on the answer |
| `description` | anywhere |

The top of the schema is one object, without `null`. Say the limits in the prompt or in a `description` too: the provider does not see the keywords. Anthropic takes at most 16 places with a type list in one schema; more fail before any request.

### Checks before a call

**A check that does not need the provider lives in the contract** ([core docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md#checks-before-a-call)). `Model.precheck` checks the schema and its top, the `name`, the turns of `history`, the `tools` and the texts of `embed`. The core runs it for every provider and for a fake, so a test with a fake fails where the real call would. Limits of one provider (Anthropic's 16, OpenAI's 2048 texts) are in the class of that provider.

### The schema module

`skein_drivers_model.schema` holds `check_schema(schema)` (raises `ValueError` on anything else), `strict(schema)` (adds `additionalProperties: false` and makes every property required, as OpenAI's strict mode needs), `closed(schema)` (adds `additionalProperties: false` to every object and keeps `required` as given, as Anthropic's JSON outputs need), `sendable(schema)` (a copy without the limits; `strict` and `closed` leave them out too), `nullable_count(schema)` and `validate(value, schema) -> list[str]` (the errors, empty when it fits). The driver validates every answer itself, whatever the provider promises.

| Situation | Result |
|---|---|
| a schema outside the subset | `DriverError(retryable=False)` before any request |
| the answer is not JSON, or does not fit the schema | `DriverError(retryable=True, kind="invalid_request")`: the step's retry asks again, the core does not repeat the call by itself |
| the model refused | `ModelRefusal` (kind `refusal`), message includes the refusal text |

## Settings

`config/drivers/<binding>.yaml`; the key from the environment, for example `SKEIN_DRIVERS__MODEL__API_KEY`.

Every binding also has these two:

| Setting | Default | Meaning |
|---|---|---|
| `call_retries` | `3` | the core's own setting: how often one call is tried; `1` turns it off |
| `call_retry_max_wait_s` | `60` | the core's own setting: the longest wait between two tries |

A call that fails with a rate limit, a timeout or an unavailable service is tried again by the core ([core docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md#retries-of-a-call)). **The worst case is call retries × step retries**: 3 × 3 = 9 tries with the defaults.

A repeated call may be billed again: set `call_retries: 1` when that matters more than the answer. An answer that does not fit the schema is not repeated by the core; the step's own retry decides.

### OpenAI

| Setting | Default | Meaning |
|---|---|---|
| `api_key` | none (secret, required) | |
| `model` | none (required) | the model name |
| `base_url` | `""` | another endpoint (a proxy, a compatible server); empty means the SDK default |
| `embedding_model` | `""` | the model of `embed`; empty means no `embed` |
| `profile` | `""` | a known server, which gives `base_url` and `structured_mode` ([below](#profiles)) |
| `structured_mode` | `""` | how `structured` asks: `native`, `tool` or `json` ([below](#structured_mode)); empty means the profile's, else `native` |
| `organization` | `""` | |
| `max_tokens` | `1024` | when the call gives `0` |
| `token_limit` | `""` | the field that carries that limit: `max_tokens` or `max_completion_tokens` ([below](#token_limit)); empty means the profile's, else by `base_url` |
| `temperature` | `None` | when the call gives `None`; `None` sends nothing |
| `timeout_s` | `60.0` | per request |
| `log_prompts` | `false` | log prompt and answer text at debug level |
| `on_unsupported` | `drop` | what to do when the model refuses an optional setting: `drop` or `fail` ([below](#settings-a-model-refuses)) |
| `extra_params` | `{}` | fields sent as given in the body ([below](#extra_params)) |

The OpenAI SDK's own retries are turned off (`max_retries=0`): Skein's retry policy decides. `complete` and `structured` use Chat Completions; `structured` sends `response_format = {"type": "json_schema", "json_schema": {"name": name, "schema": strict(schema), "strict": true}}`.

### Anthropic

The same settings except `organization` and `embedding_model`. `structured` sends `output_config = {"format": {"type": "json_schema", "schema": closed(schema)}}` (in the request body, like `temperature`) and no tools and no `tool_choice`: the newest models refuse a forced tool with a `400`. The answer is the text of the first text block (thinking blocks may come before it); no text block is `retryable=True`. `name` is checked as for every provider but not sent. `complete` with `tools` never sends `tool_choice`: the model decides (`auto`).

### Gemini

Google's Gemini API through the Google Gen AI SDK, **not tested live**. Class `GeminiModel`, extra `gemini`. The settings are `api_key`, `model`, `embedding_model`, `max_tokens`, `temperature`, `timeout_s`, `log_prompts`, `on_unsupported` and `extra_params`, with OpenAI's defaults.

- `structured` sends the schema itself, as `response_json_schema`. A `null` in an `enum` goes as a choice of its own, because Gemini's `enum` takes only texts and numbers.
- `max_tokens` includes the model's thoughts, and so does `output_tokens`. Thoughts are never in `text`. Give a thinking model more than the default of 1024.
- Current models ignore `temperature` without saying so ([providers.md](providers.md#gemini)). The driver sends it, because older models use it.
- A blocked request (`prompt_feedback.block_reason`) and a blocked answer (`finish_reason` such as `SAFETY`) are a `ModelRefusal`. A wrong key is a 400 at Google and `auth` here.
- `embed` sends one content per text. The API gives no token count, so `input_tokens` is 0.

### `structured_mode`

Other servers speak the API of OpenAI or Anthropic without everything in it. `base_url` names such a server, and `structured_mode` says how to ask it for a structured answer:

| Mode | What is sent | When |
|---|---|---|
| `native` | the provider's own structured output, as above | the provider itself, and servers that offer the same |
| `tool` | one tool called `name` with the schema, and a `tool_choice` that forces it; the answer is the arguments of that call | a server with tools but no structured output. Anthropic's newest models refuse a forced tool |
| `json` | the system text ends with "Answer with one JSON object that matches this JSON schema:" and the schema; the answer is the first complete JSON object in the text | a server with neither |

**The driver checks every answer against the schema, in every mode.** An answer without a usable value, or one that does not fit, is `invalid_request` with `retryable=True`. Any other value of the setting is an error before the first request. Anthropic's limit of 16 places that take null counts only in `native`.

### Profiles

`profile` names a known server. It gives `base_url`, `structured_mode` and, for some servers, [`token_limit`](#token_limit) when the binding does not set them itself:

```yaml
# config/drivers/model.yaml
profile: deepseek
model: "<the model name>"
```

<!-- profiles: made by test_profiles.py -->
| Profile | API | `base_url` | `structured_mode` | Notes | Read on |
|---|---|---|---|---|---|
| `deepseek` | openai | `https://api.deepseek.com` | `json` | No JSON schema in response_format. A forced tool fails while the model thinks, which is the default. | [22 December 2026](https://api-docs.deepseek.com/api/create-chat-completion.md) |
| `kimi` | openai | `https://api.moonshot.ai/v1` | `native` | The docs name kimi-k3 and kimi-k3.1-pro as reliable with a JSON schema. | [22 December 2026](https://platform.kimi.ai/docs/guide/response_format.md) |
| `glm` | openai | `https://api.z.ai/api/paas/v4` | `json` | No JSON schema in response_format, and no forced tool. | [22 December 2026](https://docs.z.ai/api-reference/llm/chat-completion.md) |
| `qwen` | openai | set it yourself | `native` | The address has your workspace id: https://&lt;workspace&gt;.ap-southeast-1.maas.aliyuncs.com/compatible-mode/v1 in Singapore. A JSON schema works with the listed models only, many of them without thinking. | [22 December 2026](https://www.alibabacloud.com/help/en/model-studio/qwen-structured-output) |
| `mistral` | openai | `https://api.mistral.ai/v1` | `native` | Mistral adds the schema to the system text itself. | [22 December 2026](https://docs.mistral.ai/inference/conversations/structured-output/custom.md) |
| `openrouter` | openai | `https://openrouter.ai/api/v1` | `native` | Only some models take a JSON schema, and it depends on the provider behind the model. | [22 December 2026](https://openrouter.ai/docs/features/structured-outputs) |
| `together` | openai | `https://api.together.ai/v1` | `native` | Only the models of its list take a JSON schema. | [22 December 2026](https://docs.together.ai/docs/json-mode) |
| `fireworks` | openai | `https://api.fireworks.ai/inference/v1` | `native` | A JSON schema turns the reasoning output off. | [22 December 2026](https://docs.fireworks.ai/structured-responses/structured-response-formatting) |
| `groq` | openai | `https://api.groq.com/openai/v1` | `native` | Only a few models take a strict JSON schema. Use json with the others. | [22 December 2026](https://console.groq.com/docs/structured-outputs) |
| `ollama` | openai | `http://localhost:11434/v1` | `json` | Its page on the OpenAI API does not name json_schema, and a forced tool is not supported. Any text works as the key. | [22 December 2026](https://docs.ollama.com/api/openai-compatibility) |
| `vllm` | openai | `http://localhost:8000/v1` | `native` | Some reasoning models need a server option for a JSON schema while they reason. | [22 December 2026](https://docs.vllm.ai/en/latest/features/structured_outputs.html) |
| `lmstudio` | openai | `http://localhost:1234/v1` | `native` | Small models, below 7B parameters, may not manage a JSON schema. | [22 December 2026](https://lmstudio.ai/docs/developer/openai-compat/structured-output) |
| `odin` | openai | set it yourself | `json` | The address is that of your installation: https://&lt;your Odin&gt;/huginn/v1. Read from Huginn's code: a JSON schema in response_format is refused when an Anthropic or Gemini provider serves the model name. | [28 December 2026](https://github.com/iRavenIO/huginn/blob/main/internal/xlate/chat.go) |
<!-- end of profiles -->

The values come from the servers' own docs on the day in the last column. Nobody has tried them live. A name that is not in the table, a profile for the other class, and a profile without its address are errors before the first request.

### `token_limit`

Chat Completions has two names for the limit of an answer: `max_tokens`, the older one, and `max_completion_tokens`. `token_limit` says which one `OpenAIModel` and `LocalModel` send. The value of the limit does not change: it is the `max_tokens` of the call, else of the settings. Any other value of `token_limit` is an error before the first request. The driver itself sends one of the two, and does not try the other one when a server refuses it. [`extra_params`](#extra_params) can add the other one. `token_limit` is the way to change the name.

Set it when a model refuses `max_tokens` behind an address of your own: a gateway, Azure, or OpenAI behind a proxy.

```yaml
# config/drivers/model.yaml
base_url: "https://gateway.example/v1"  # or Azure, or OpenAI behind your proxy
token_limit: max_completion_tokens
model: "<the model name>"
```

The setting beats the profile. Without both, the driver sends `max_completion_tokens` to OpenAI itself and `max_tokens` when `base_url` is set. A limit in [`extra_params`](#extra_params) under the other name takes the place of the driver's, when a setting or a profile names the field.

A profile names `max_completion_tokens` where the page of the server calls `max_tokens` deprecated, but not for `openrouter`. Nobody has tried this live.

| Profile | Sent | What the page says | Read on |
|---|---|---|---|
| `deepseek` | `max_tokens` | names `max_tokens` only | [28 December 2026](https://api-docs.deepseek.com/api/create-chat-completion.md) |
| `kimi` | `max_completion_tokens` | `max_tokens` is deprecated | [28 December 2026](https://platform.kimi.ai/docs/api/chat.md) |
| `glm` | `max_tokens` | names `max_tokens` only | [28 December 2026](https://docs.z.ai/api-reference/llm/chat-completion.md) |
| `qwen` | `max_tokens` | `max_tokens` will be deprecated; `max_completion_tokens` works with the listed models only. For one of them you can set `token_limit` | [28 December 2026](https://www.alibabacloud.com/help/en/model-studio/qwen-api-via-openai-chat-completions) |
| `mistral` | `max_tokens` | names `max_tokens` only | [28 December 2026](https://docs.mistral.ai/api/endpoint/chat) |
| `openrouter` | `max_tokens` | it depends on the model, so you can set `token_limit`. `max_tokens` is deprecated, but most models in [the list](https://openrouter.ai/api/v1/models) name only that one, and [a provider ignores](https://openrouter.ai/docs/guides/routing/provider-selection.md) a parameter it does not know | [28 December 2026](https://openrouter.ai/docs/api/api-reference/chat/create-a-chat-completion.md) |
| `together` | `max_tokens` | names `max_tokens` only | [28 December 2026](https://docs.together.ai/reference/chat-completions.md) |
| `fireworks` | `max_tokens` | takes both; `max_completion_tokens` is another name for `max_tokens` | [28 December 2026](https://docs.fireworks.ai/api-reference/post-chatcompletions.md) |
| `groq` | `max_completion_tokens` | `max_tokens` is deprecated | [28 December 2026](https://console.groq.com/docs/api-reference) |
| `ollama` | `max_tokens` | takes both | [28 December 2026](https://docs.ollama.com/api/openai-compatibility.md) |
| `vllm` | `max_tokens` | names `max_tokens` only | [28 December 2026](https://docs.vllm.ai/en/latest/serving/online_serving/openai_compatible_server/) |
| `lmstudio` | `max_tokens` | names `max_tokens` only | [28 December 2026](https://lmstudio.ai/docs/developer/openai-compat/chat-completions) |
| `odin` | `max_tokens` | depends on the provider behind the name ([below](#odin)) | [28 December 2026](https://github.com/iRavenIO/huginn/blob/main/internal/driver/openai/driver.go) |

### Odin

[Odin](https://odin.iraven.io) has a model gateway, Huginn. It answers in the form of OpenAI, so `OpenAIModel` reaches it with a `base_url`:

```yaml
# config/drivers/model.yaml
profile: odin
base_url: "https://<your Odin>/huginn/v1"
model: "<a model name of your Odin>"
embedding_model: "<an embedding model name of your Odin>"  # only for embed
```

- **Key.** `api_key` is a key of Odin with the scope `huginn.call`. The driver sends it as `Authorization: Bearer`. The key of the provider stays in Odin. Put the key in the variable `SKEIN_DRIVERS__MODEL__API_KEY`. [The first call](https://odin.iraven.io/docs/first-call/) shows how to get to a first answer: add a provider, add a model with its price, make a name, make a key with `huginn.call`.
- **Model.** `model` and `embedding_model` are names that your Odin has, not names of a provider. The result's `model` is the name you asked for.
- **Structured answers.** The profile uses `json`, which works with every provider behind a name. Huginn passes the body to a provider with the API of OpenAI as it is. For Anthropic and Gemini it translates the body, and refuses a JSON schema in `response_format` ([chat.go](https://github.com/iRavenIO/huginn/blob/main/internal/xlate/chat.go)). Set `native` only when every provider of your name takes a JSON schema in the form of OpenAI. `tool` is translated too, if the model takes a forced tool.
- **Embeddings.** With this profile the driver asks for numbers (`encoding_format: float`). Without it the SDK asks for base64, which Huginn refuses when Gemini serves the name.
- **Token limit.** The driver sends `max_tokens`. OpenAI's current models refuse it: when one of them serves the name, set `token_limit: max_completion_tokens` ([above](#token_limit)). The limit of a step keeps working. The profile does not set it, because Huginn passes the body unchanged to a provider with the API of OpenAI, and such a server may know only `max_tokens`. For Anthropic and Gemini Huginn translates both names.
- **Pictures.** Huginn takes no GIF for Gemini.

What the driver makes of Huginn's errors:

| Situation | Status and code | Kind | Tried again |
|---|---|---|---|
| wrong, revoked or expired key | 401 `invalid_key` | `auth` | no |
| the key has not the scope | 403 `forbidden` | `auth` | no |
| the key is right, but a rule of the organisation refused the call | 403 `rule_refused` | `auth` | no |
| no such model name, or the key may not use it | 404 `name_not_found` | `invalid_request` | no |
| a spending ceiling (budget) is used up | 429 `ceiling_reached` | `rate_limit` | **no** |
| too many calls or tokens a minute, or too many at once | 429 `rate_limited` | `rate_limit` | yes, after `Retry-After` |
| no model can serve the call now | 503 `model_unavailable` | `unavailable` | yes, after `Retry-After` when there is one |
| a model has no price: only an administrator can repair it | 503 `price_missing` | `unavailable` | no |
| Huginn cannot hold the cost of the call now | 503 `meter_unavailable` | `unavailable` | yes |
| every provider failed, or none answered in time | 502 `upstream_error`, 504 `upstream_timeout` | `unavailable` | yes |
| a guard refused the call | 400 `guard_refused` | `refusal` | no |

"Tried again" is what the driver does by itself. Huginn can say otherwise for one call ([below](#what-a-gateway-can-tell-the-driver)).

[Problems](https://odin.iraven.io/docs/problems/) says what to do in Odin about an error. A ceiling is per day, week or month. The error message has the status and the sentence of Huginn. When Huginn says when a ceiling starts again, the message and the `data` of the error have that time.

This was read from Huginn's code on 28 December 2026. It was tried against a stand-in server on the same machine that answers as that code does, and **not against a running Odin**.

### What a gateway can tell the driver

A gateway stands between the driver and the providers, so it knows things that no provider says. A profile with the part `gateway` names the headers for them. Only `odin` has one. With any other profile the driver reads none of these headers and sends none.

| Header of the profile `odin` | What the driver does with it |
|---|---|
| `odin-run-ceiling-left`, `odin-run-calls-left` | puts them into `left` of the answer, as `credits` and `calls`, and into the record of the call as `extra.left`, also for a refusal. One that is not sent is `None` |
| `odin-retry: no` | does not make the call again, whatever the status |
| `odin-retry: after` | makes it again after the seconds of `Retry-After` |
| `odin-retry: yes` | makes it again at once |
| `odin-tried` | puts the number of tries at providers into `data["tried"]` of the error |

- Without `odin-retry` the status decides, as in the table above.
- How often a call is made again stays with `call_retries`.
- A spending ceiling that starts again later than `call_retry_max_wait_s` is not waited for: the call fails at once.

The driver also tells the gateway where the call stands in the trace of the run: `traceparent`, and `odin-trace-id` and `odin-parent-id`, which are the names of Huginn. This needs a core from 0.12.0. Outside a job nothing is sent.

### A server without a key

`LocalModel` (extra `openai`) is `OpenAIModel` for a server that asks for no key, such as a model on your own machine:

```toml
[drivers.model]
use = "skein_drivers_model.openai:LocalModel"
```

```yaml
# config/drivers/model.yaml
profile: ollama
model: "<the model name>"
```

- `api_key` may be absent. The server then gets the text `none` as the key, and never the key in the variable `OPENAI_API_KEY`.
- `base_url` is required, or a profile that has one: this class never talks to OpenAI by mistake.
- Everything else is as in `OpenAIModel`.

The model server of [`skein-drivers-local`](local.md) uses this class. A flow that uses that service needs no binding.

### Settings a model refuses

A class lists in `OPTIONAL` the settings that it sends only when they are set and that a model may refuse:

| Class | `OPTIONAL` |
|---|---|
| `OpenAIModel`, `LocalModel`, `AnthropicModel`, `GeminiModel` | `temperature` |
| `MiniMaxModel` | none |

When a model answers with status 400 and refuses such a setting, the driver sends the request again without it. A refusal is an error whose field (`param`, when the provider says it) or message names the setting as a whole word. A message about a value or a range (`maximum`, `between`, `must be`, `<=` and so on) or about a schema or a property is not a refusal. When the second request succeeds, the driver leaves the setting out in every later call to that model in the run, logs a warning, and puts the name into `dropped` of the call record, so that `skein show` marks the line. With `on_unsupported: fail` the call fails with the provider's message instead.

### `extra_params`

What the driver does not know goes into the body of `complete` and `structured` as it is, after everything else:

```yaml
extra_params:
  top_k: 5
```

A field here replaces one of the driver's with the same name. It is never left out: a provider that refuses it fails the call.

Do not put a secret in `extra_params`. A provider may repeat a value in its error message, and only `api_key` is masked there.

### Probe

`skein config <binding> --probe` shows which way of asking works on a server. `probe()` of the OpenAI and Anthropic classes asks for one small structured answer in each `structured_mode`, and for a text with each optional setting. It returns a row for each: the name, whether it works, the seconds, the kind of error, and the model that answered or what went wrong. The calls are real, and the key is in no text.

### MiniMax

MiniMax's OpenAI-compatible Chat Completions endpoint, through the OpenAI SDK (MiniMax has no SDK of its own; its docs use the OpenAI one). The extra `minimax` installs the OpenAI SDK.

| Setting | Default | Meaning |
|---|---|---|
| `api_key` | none (secret, required) | |
| `model` | none (required) | for example `MiniMax-M4` |
| `base_url` | `https://api.minimax.io/v1` | |
| `max_tokens` | `32768` | when the call gives `0`. Higher than the others: MiniMax's current models always think, and the thinking counts toward the limit |
| `reasoning_effort` | `""` | `low`, `medium`, `high`, `xhigh` or `max`; empty sends nothing (the provider's default) |
| `temperature` | `None` | must stay `None`: MiniMax ignores it, so a value is an error (`DriverError(retryable=False)` on the first call) |
| `timeout_s` | `120.0` | per request |
| `log_prompts` | `false` | |
| `on_unsupported` | `drop` | as for OpenAI |
| `extra_params` | `{}` | fields sent as given in the body ([below](#extra_params)) |

- The token limit goes as `max_completion_tokens`, and `reasoning_split: true` goes in the body, so the thinking stays out of `content` on every model.
- `content` is the answer; `reasoning_content` is dropped (not logged, not returned).
- A body with `base_resp.status_code` other than 0 is an error even with HTTP 200: `1001` is `timeout`, `1002` `rate_limit`, `1000` and `1013` `unavailable`, `1004` `auth`, every other code `invalid_request`. `input_sensitive` or `output_sensitive` with an empty answer is a refusal (`ModelRefusal`).
- `structured`: MiniMax has no `response_format` and no forced tool choice. The driver offers one function tool named `name` with `parameters = schema`, and the system prompt gets the sentence "Answer only by calling the function <name>." (a system message of its own when the call gives none). MiniMax's `finish_reason` `tool_calls` is `stop`. The arguments of that call are the answer, checked like every other answer; no call, or arguments that are not JSON or do not fit, is `retryable=True`.

There is no default model for any provider: model names change, and a run should say which one it used. A missing `model` is plan problem `C003`.

## A model per step

Give the class two bindings, and let a line choose. `extends` takes the key and the other settings from the first binding, so the key is set once:

```toml
# skein.toml
[drivers.model_fast]
use = "skein_drivers_model.anthropic:AnthropicModel"

[drivers.model_smart]
extends = "model_fast"
```

```yaml
# config/drivers/model_fast.yaml
model: "<a cheap model>"
```

```yaml
# config/drivers/model_smart.yaml
model: "<a strong model>"
```

```skein
    THEN draft the reply to {ticket.text}
      WITH the strong model [model_smart]
      AS [draft]
```

- The free text of `WITH` is for the reader; the binding in `[…]` counts. The core finds the driver of the step that it fits.
- A step asks for the driver `model`. A binding called `model` serves every line without `WITH`; with only the two bindings above, every line names one.
- The environment can name the model instead of the file: `SKEIN_DRIVERS__MODEL_SMART__MODEL`.
- A binding's settings are part of the cache key of its lines, so another model means new answers and not cached ones.

## Errors

| Provider error | Kind | `retryable` |
|---|---|---|
| rate limit (429) | `rate_limit` | yes |
| no money left, or a spending or usage limit (429 with a code of the table below) | `rate_limit` | no |
| a gateway without a price for the call (503 `price_missing`) | `unavailable` | no |
| a read timeout, a connection error, 408 | `timeout` | yes |
| server error (5xx), 409, 425 | `unavailable` | yes |
| authentication, permission (401, 403) | `auth` | no |
| every other status (400, 402, 404, 413, 422) and every check before a request | `invalid_request` | no |
| the model refused, the provider blocked the content, or a guard of [Odin](#odin) refused the call | `refusal` | no |
| the answer is not JSON or does not fit (`structured`, tool calls) | `invalid_request` | yes: the step's retry asks again |
| `stop_reason` is `length` on `structured` (the JSON is cut) or on an answer with tool calls | `invalid_request` | no; raise `max_tokens` |
| status 200 with an `error` object | from its code or type: `rate_limit`, `auth`, `unavailable`, else `invalid_request` | as the kind says |
| status 200 without `choices` (Anthropic: `content`), or a body that is text or broken JSON (a web page: check `base_url`) | `invalid_request` | no |

The kinds are the core's ([core docs/08 · Errors](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md#errors)). A `Retry-After` header in seconds becomes `retry_after_s`: the core waits that long before its next try.

These codes say that another try cannot help. The driver goes by the status and the code, never by the words of a message. It reads `code`, `type` and `details.error_code` of the error object. The pages were read on 2026-12-28.

| Server | Status and code | What the message says to do | Page |
|---|---|---|---|
| [Odin](#odin) | 429 `ceiling_reached` | wait, or ask an administrator | [Odin](#odin) |
| [Odin](#odin) | 503 `price_missing` | ask an administrator to set the price | [Odin](#odin) |
| OpenAI | 429 `insufficient_quota`, `credit_balance_exhausted` | add money | [error codes](https://developers.openai.com/api/docs/guides/error-codes) |
| OpenAI | 429 `organization_spend_limit_exceeded`, `project_spend_limit_exceeded`, `api_key_spend_limit_exceeded` | raise the limit, or wait | [error codes](https://developers.openai.com/api/docs/guides/error-codes) |
| OpenAI | 429 `organization_usage_limit_exceeded` | ask the provider for a higher usage limit | [error codes](https://developers.openai.com/api/docs/guides/error-codes) |
| Anthropic | 429 `enforced_spend_limit_reached` | wait for next month, or ask for a higher limit | [rate limits](https://platform.claude.com/docs/en/api/rate-limits) |
| Kimi | 429 `exceeded_current_quota_error` | add money | [errors](https://platform.kimi.ai/docs/api/errors) |
| GLM | 429 `1113` | add money | [codes](https://docs.z.ai/api-reference/api-code) |
| GLM | 429 `1308`, `1310`, `1316` to `1321` | raise the limit, or wait | [codes](https://docs.z.ai/api-reference/api-code) |
| GLM | 429 `1309`, `1314` | renew the plan | [codes](https://docs.z.ai/api-reference/api-code) |
| GLM | 429 `1311` | choose another model, or a plan that has this one | [codes](https://docs.z.ai/api-reference/api-code) |
| GLM | 429 `1315` | use another key | [codes](https://docs.z.ai/api-reference/api-code) |
| Qwen | 429 `PrepaidBillOverdue`, `PostpaidBillOverdue` | pay the overdue bill | [error codes](https://www.alibabacloud.com/help/en/model-studio/error-code) |
| Qwen | 429 `CommodityNotPurchased` | buy the workspace service | [error codes](https://www.alibabacloud.com/help/en/model-studio/error-code) |
| Qwen | 429 `BudgetLimitExceeded` | raise the budget | [error codes](https://www.alibabacloud.com/help/en/model-studio/error-code) |

Model Studio (Qwen) also sends 429 `insufficient_quota`, for tokens a second or a minute ([error codes](https://www.alibabacloud.com/help/en/model-studio/error-code)). With the profile `qwen`, or an address at `aliyuncs.com`, that code is tried again. For a gateway of your own in front of Qwen, set `profile: qwen` with your `base_url` (for `OpenAIModel`, which the profile is for).

Some answers were never tried again, and now also say to pay: status 402 ([Anthropic](https://platform.claude.com/docs/en/api/errors), [DeepSeek](https://api-docs.deepseek.com/quick_start/error_codes), [Mistral](https://docs.mistral.ai/resources/error-glossary), [Together](https://docs.together.ai/docs/error-codes), [Fireworks](https://docs.fireworks.ai/guides/inference-error-codes)), Qwen's 400 `Arrearage`, and the codes 1008, 2053 and 2067 of [MiniMax](https://platform.minimax.io/docs/api-reference/errorcode).

An answer can say when it works again, in `details.resets_at`. A time in the form of RFC 3339 is put into the message and into the `data` of the error as `resets_at`. Any other value is left out of both.

The message always names the provider and the model, and the status code when the status is an error; never the API key or the prompt.

## Log and usage

- One `self.log.info` record per call: `fields` = `provider`, `model`, `capability`, `input_tokens`, `output_tokens`, `duration_ms`, `stop_reason`. With `log_prompts`, one `debug` record with `prompt`, `system` and `text`.
- Usage: each call tells the core its input and output tokens as soon as the provider reports them, also when the answer is a refusal or cannot be used. They are in the call record and in `skein show`; the metrics of the run have them as `input_tokens` and `output_tokens`, and the calls as `driver_calls`.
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

- **Checked before any request** (kind `invalid_request`, in the contract's `precheck`): the schema (the subset above, and an object at the top, because the providers take only that), the `name` (1 to 64 letters, digits, `-` or `_`), and each `history` turn (`user` or `assistant`, with text).
- **Token limit.** OpenAI: `max_completion_tokens` (its current models refuse `max_tokens`); with `base_url` set, `max_tokens`, which compatible servers still expect. [`token_limit`](#token_limit) or a profile can name the other one. Anthropic: `max_tokens`.
- **Temperature.** Sent only when the call or the setting gives one. For Anthropic it goes in the request body (`extra_body`), because the typed `create()` of current SDKs has no such parameter.
- **`stop_reason`.** OpenAI: the choice's `finish_reason` as it is; with `content_filter` a text that was cut short is returned, and an answer without text, or a structured one, is a `refusal`. Anthropic: `end_turn`, `stop_sequence` and `tool_use` give `stop`, `max_tokens` gives `length`, any other value passes through. A refusal (OpenAI's `message.refusal`, Anthropic's `stop_reason` `refusal`) is an error whatever the reason.
- **A structured answer that is not there.** Anthropic without a text block, OpenAI or Anthropic with text that is not JSON, and any answer that does not fit the schema (extra properties included) are `retryable=True`. A cut answer (`length`) is not.
- **Statuses.** Retryable: 429, every 5xx, 408, 409 and 425. Not retryable: every other status, and the codes under [Errors](#errors).
- **Shared code.** `errors.py` builds the errors, `common.py` holds `BaseConfig`, the checks above, the feature check, the log record and the metrics, and `media.py` reads and checks image and audio files, so `openai.py`, `anthropic.py`, `gemini.py` and `minimax.py` only talk to their API.
- **Tests** mock the SDKs' HTTP package (`httpx2`) with `MockTransport`; the tests every provider must pass are written once and run for every provider (`tests/test_providers.py`). A shared test that needs a feature runs only for the providers that have it, and a provider without it has a test that its call fails as described under [Features](#features).

## Not in this package

Agent loops (tool results sent back), streaming answers, files other than images as input (PDF, video), caching of answers. A step that wants caching uses the driver store in a subclass, as in [the core's docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md#state).
