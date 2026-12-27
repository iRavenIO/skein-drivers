# The `forecast` driver

Package `skein-drivers-forecast`, import `skein_drivers_forecast`. It says how a series of numbers goes on. The answer is not one line but quantiles: with the quantile 0.9, nine of ten real values should be below it.

The provider is a model on your own machine: Mistral's Timestral, through [`LocalForecast`](#timestral-on-your-own-machine). Mistral offers no address to call for it. On 22 December 2026 its docs list Timestral as models to download ([the model page](https://docs.mistral.ai/models/timestral), [the list of all pages](https://docs.mistral.ai/llms.txt)). A project can also bring [its own implementation](#your-own-implementation).

## The contract

```python
@dataclass(frozen=True)
class ForecastResult:
    quantiles: dict[float, list[float]]  # quantile -> `horizon` values, one per step
    horizon: int
    model: str                           # what made the forecast


class Forecast(Driver):
    @capability(idempotent=True)
    def forecast(
        self, series, horizon: int, *, covariates=None, quantiles=(0.1, 0.5, 0.9)
    ) -> ForecastResult: ...
```

- `series` is a list of numbers with equal steps in time. An object of lists has several series of one length: the first one is forecast, and the others inform it.
- `covariates` are other numbers that go with the steps, for example a price or a holiday. Each has the length of the series (only the past is known) or that length plus `horizon` (the future is known too).
- `quantiles` go from low to high, between 0 and 1.

`precheck` refuses, before any work and in a fake too: a `horizon` below 1, an empty series, a value that is not a finite number (the message gives its position), series of different lengths, a covariate of a wrong length, and quantiles that are not in order.

## Timestral on your own machine

The model server of [`skein-drivers-local`](local.md#timestral) downloads Timestral, runs it beside the flow, and gives the lines `LocalForecast`. It also runs without a GPU. The project needs no binding:

```toml
# skein.toml
[services.trend]
use = "skein_drivers_local:ModelServer"
runner = "transformers"
model = "mistralai/Timestral-5M"
```

```skein
  BACKGROUND:
    SERVE the forecasting model [trend]

  WHEN the next 14 days of {input.sales} are predicted
    WITH the forecasting model [trend]
    AS [next]
```

The weights of Timestral have a licence with a condition about a company's revenue. Read [The licence of Timestral](local.md#the-licence-of-timestral) before you use them.

## `LocalForecast`

It talks to a server with the API below. A server that runs all the time is a binding:

```toml
[drivers.forecast]
use = "skein_drivers_forecast.local:LocalForecast"
```

| Setting | Default | Meaning |
|---|---|---|
| `base_url` | required | where the server is, for example `http://127.0.0.1:18080` |
| `timeout_s` | `300.0` | how long an answer may take. The service `trend` above sets 600 |

| What happens | Kind |
|---|---|
| nothing answers at the address | `unavailable`, with `sent: false` |
| the connection breaks off, 5xx | `unavailable` |
| no answer in `timeout_s` | `timeout` |
| 401, 403 | `auth` |
| 404 | `not_found` |
| 429 | `rate_limit` |
| another status, such as 400 for a quantile that the model does not have | `invalid_request` |
| an answer without `horizon` finite numbers for each quantile | `invalid_request` |

The log has the model, the horizon and the time, and never the numbers. No proxy is asked. There is no setting for a key.

### The API of a local model

One request, for a server of your own:

```text
POST /v1/forecast
{"series": [1.0, 2.0, 3.0], "horizon": 2, "covariates": {}, "quantiles": [0.1, 0.5, 0.9]}

200
{"quantiles": [0.1, 0.5, 0.9], "values": [[2.9, 3.1], [4.0, 5.0], [5.2, 7.1]], "model": "my-model"}
```

- `series`, `covariates` and `quantiles` are as in the contract. `covariates` is always an object.
- `values` has one list for each quantile, in the order of the request, with `horizon` numbers each.
- An error has another status and the body `{"error": "why"}`.

## Your own implementation

```python
# drivers/repeat.py in your project
from skein_drivers_forecast import Forecast, ForecastResult


class RepeatLast(Forecast):
    """Every coming value is the last one."""

    def forecast(self, series, horizon, *, covariates=None, quantiles=(0.1, 0.5, 0.9)):
        values = next(iter(series.values())) if isinstance(series, dict) else series
        coming = [float(values[-1])] * horizon
        return ForecastResult({q: list(coming) for q in quantiles}, horizon, "repeat-last")
```

```toml
# skein.toml
[drivers.forecast]
use = "drivers.repeat:RepeatLast"
```
