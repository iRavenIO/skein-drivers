# `skein_drivers_decide`

The `decide` driver: typed questions about a state, answered with probabilities. This folder is the importable code of the package [`skein-drivers-decide`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [__init__.py](__init__.py) | Exports the contract types; the providers are imported from their own modules |
| [contract.py](contract.py) | `Decide` with the capability `decide`, `Question`, `Answer`, and the checks before a call |
| [http.py](http.py) | `ProviderDecide` and `BaseConfig`: what the providers share (request, errors, probabilities) |
| [logs.py](logs.py) | Keeps secrets of an address out of the log of the HTTP libraries |
| [openai.py](openai.py) | `OpenAIDecide` |
| [typesafe.py](typesafe.py) | `TypeSafeDecide`, `OpenRouterDecide`, `PerplexityDecide` |
| `py.typed` | Says that the package ships type hints |

## How to use it

Bind a provider in `skein.toml`, for example `use = "skein_drivers_decide.typesafe:TypeSafeDecide"`. With a fake, no network is needed:

From the repository root, after `uv sync --all-extras`:

```console
uv run python - <<'EOF'
from skein.testing import fake

from skein_drivers_decide import Decide

decide = fake(Decide, from_yaml="packages/decide/fixtures/decide.yaml")
answers = decide.decide("I was charged twice.", {"kind": {"type": "choice", "options": ["bug", "billing"]}})
print(answers["kind"].answer)
EOF
```

## Dependencies

- The core (`skein`) and, for the providers, `httpx2`.
- No other driver package. No other package imports this one.

## Rules here

- Settings: `api_key` (secret, from the environment), `model` (no default), `base_url`, `timeout_s`.
- The key is removed from error messages.
- Kinds: `auth` (401, 403), `timeout` (408 or no answer), `rate_limit` (429), `unavailable` (409, 425, 5xx, no connection), `invalid_request` (anything else). A refused question is `ModelRefusal`. An answer that cannot be used is `invalid_request` but retryable.
- One request for each try. The core retries a failed call ([core docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md#retries-of-a-call)).

## Test

```console
uv run pytest packages/decide -q
```

## Not finished

The providers are tested against recorded answers only. Nobody has run them against the real services. See [docs/decide.md](../../../../docs/decide.md).
