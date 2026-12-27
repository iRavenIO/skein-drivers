# The `decide` driver

Package `skein-drivers-decide`, import `skein_drivers_decide`. A decision model reads a state (a text or a JSON object) and typed questions with fixed options. It returns a probability for every option, not text.

**Not tested live.** There was no key that works for any of these services: on 22 December 2026 TypeSafe refused the one we had (status 401), and the driver reported that as `auth`. `packages/decide/tests/test_live_decide.py` runs with `SKEIN_LIVE_<SERVICE>_KEY` and `SKEIN_LIVE_<SERVICE>_MODEL` in the environment, for example `SKEIN_LIVE_TYPESAFE_KEY`. The request and the answer of each one come from its docs, read on 22 December 2026 (see [Providers](#providers)), and the tests use answers in that form.

## The contract

```python
@dataclass(frozen=True)
class Question:
    type: Literal["choice", "yes_no", "scale"]
    options: tuple[str, ...] = ()           # choice: any order; scale: from low to high
    instructions: str = ""                  # what to decide; empty: the question's name says it
    criteria: dict[str, str] | None = None  # option (or yes, no) -> when it is the answer


@dataclass(frozen=True)
class Answer:
    answer: str              # one of the options, or yes or no
    probs: dict[str, float]  # every option -> its probability; they sum to 1
    confidence: float        # 0 to 1
    calibrated: bool         # whether the probabilities come from a model trained to give them


Decision = dict[str, Answer]  # the question's name -> its answer


class Decide(Driver):
    @capability(idempotent=True)
    def decide(self, state, questions) -> Decision: ...
```

- A mapping with the fields of a `Question` is a question too. **Use a mapping in a step that is tested with a fake**: the core's fake writes every call to a file as JSON and cannot write a `Question`.
- `answer` is the most probable option. Of two equal ones it is the first.
- `probs` are divided by their sum when the provider's numbers do not sum to 1 within 0.000001.
- `confidence` is the provider's own number. When it gives none, as for `yes_no`, it is the probability of the answer.
- One request answers all questions of a call.

`precheck` refuses, before any request and in a fake too: no question, a name that is not 1 to 64 letters, digits, `_` and `-`, a `choice` without 2 to 255 options, a `scale` without 2 to 10, an option twice, an empty option, options for `yes_no`, and criteria for something that is not an option. The limits are the smallest of the providers' limits, so a question works with all of them.

## Settings

```toml
[drivers.decide]
use = "skein_drivers_decide.typesafe:TypeSafeDecide"
```

| Setting | Meaning | Default |
|---|---|---|
| `api_key` | The key, from the environment: `SKEIN_DRIVERS__DECIDE__API_KEY` | none, needed |
| `model` | The model name | none, needed |
| `base_url` | Another address, up to the provider's path | the provider's own |
| `timeout_s` | Seconds before a request gives up | 30 |

## Providers

| Class | Address | Example model | Docs |
|---|---|---|---|
| `typesafe:TypeSafeDecide` | `api.typesafe.ai/v1/systemone` | `jev-latest` | https://docs.typesafe.ai/api/system-one.md |
| `typesafe:OpenRouterDecide` | `openrouter.ai/api/v1/decisions` | `typesafe/jev-1.14` | https://openrouter.ai/docs/guides/features/decisions-v1.md |
| `typesafe:PerplexityDecide` | `api.perplexity.ai/v1/decisions` | `pplx-decider-latest` | https://docs.perplexity.ai/docs/decisions/quickstart |
| `openai:OpenAIDecide` | `api.openai.com/v1/decisions` | `gpt-6-luna` | https://developers.openai.com/docs/guides/decisions |

The first three share one request. OpenAI's differs in two ways: a JSON state is sent as its text, and the criteria of a `yes_no` question are added to its instructions, because the API has no field for them.

There is no fallback to a chat model here. The `classify` step has one, and marks its probabilities `calibrated: false`.

## Errors

| What happens | Kind |
|---|---|
| 401, 403 | `auth` |
| 429 | `rate_limit`, with the wait of `Retry-After` |
| 408, or no answer in `timeout_s` | `timeout` |
| 409, 425, 5xx, no connection | `unavailable` |
| Another status, for example 400 or 402 | `invalid_request` |
| The model refuses one question | `refusal`: the whole call fails, because a decision without an answer to a question is not one |
| An answer without the options that were asked, or without usable probabilities | `invalid_request`, and the step's retry may ask again |

The log has the provider, the model, the number of questions, the tokens and the time. It never has the state, the questions or the key.
