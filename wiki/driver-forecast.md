# Driver `forecast`

Say how a series of numbers goes on, with quantiles.

Package `skein-drivers-forecast` · interface 1

## How to use

The model server of `skein-drivers-local` runs Mistral's Timestral beside the flow. Its lines then need no binding:

```toml
# skein.toml
[services.trend]
use = "skein_drivers_local:ModelServer"
runner = "transformers"
model = "mistralai/Timestral-5M"
```

How to install it, and the licence of the model: [docs/local.md](../docs/local.md#timestral).

A server that runs all the time, or an implementation of your own, is a binding:

```toml
# skein.toml
[drivers.forecast]
use = "skein_drivers_forecast.local:LocalForecast"
```

The contract and an example: [docs/forecast.md](../docs/forecast.md).

## Capabilities

### `forecast(series: 'Values | Mapping[str, Values]', horizon: 'int', *, covariates: 'Mapping[str, Values] | None' = None, quantiles: 'Sequence[float]' = (0.1, 0.5, 0.9)) -> 'ForecastResult'`

The next `horizon` values of the series. A series is a list of numbers with equal
steps in time. An object has several series of one length: the first one is forecast
and the others inform it.

- Flags: idempotent
- A step that uses it is safe: yes

## Implementations

### `LocalForecast`

Asks a model server, such as the one of `skein-drivers-local`.

```toml
[drivers.forecast]
use = "skein_drivers_forecast.local:LocalForecast"
```

Install: `uv add "skein-drivers-forecast @ git+https://github.com/iRavenIO/skein-drivers#subdirectory=packages/forecast"`

| Setting | Type | Default | Secret | Doc | YAML key | Environment variable |
|---|---|---|---|---|---|---|
| `base_url` | str | required | no | Where the server is, for example http://127.0.0.1:18080. | `base_url` | `SKEIN_DRIVERS__FORECAST__BASE_URL` |
| `timeout_s` | float | 300.0 | no | Seconds before a request gives up. | `timeout_s` | `SKEIN_DRIVERS__FORECAST__TIMEOUT_S` |

## Example fake script

```yaml
# A fake script for the Forecast contract: scripted answers, no I/O.
samples:
  forecast:
    series: [1.0, 2.0, 3.0]
    horizon: 2
    covariates: null
    quantiles: [0.1, 0.5, 0.9]
answers:
  forecast:
    quantiles:
      0.1: [3.5, 4.0]
      0.5: [4.0, 5.0]
      0.9: [4.5, 6.0]
    horizon: 2
    model: fake
```
