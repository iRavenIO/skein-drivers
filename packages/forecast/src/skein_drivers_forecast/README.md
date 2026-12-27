# `skein_drivers_forecast`

The `forecast` driver: how a series of numbers goes on, with quantiles. This folder is the importable code of the package [`skein-drivers-forecast`](../../README.md).

## Contents

| File | What it is |
|---|---|
| [__init__.py](__init__.py) | Exports `Forecast`, `ForecastResult` and `LocalForecast` |
| [contract.py](contract.py) | `Forecast` with the capability `forecast`, and the checks before a call |
| [local.py](local.py) | `LocalForecast`: asks a model server over HTTP, and checks its answer |
| `py.typed` | Says that the package ships type hints |

## How to use it

The service of [`skein-drivers-local`](../../../local/README.md) gives a flow `LocalForecast`. A project can also write its own implementation of `Forecast` and bind it in `skein.toml`. With a fake:

From the repository root, after `uv sync --all-extras`:

```console
uv run python - <<'EOF'
from skein.testing import fake

from skein_drivers_forecast import Forecast

forecast = fake(Forecast, from_yaml="packages/forecast/fixtures/forecast.yaml")
print(forecast.forecast([1.0, 2.0, 3.0], 2).quantiles[0.5])
EOF
```

## Dependencies

- The core (`skein`) only.
- No other package imports this one. `skein-drivers-local` names `LocalForecast` as the driver of its service.

## Rules here

- No settings and no secrets in the contract.
- A wrong horizon, series, covariate or quantile list is a `DriverError` of kind `invalid_request`, raised before the call.
- The capability is idempotent. The core retries a failed call ([core docs/08](https://github.com/iRavenIO/Skein/blob/main/docs/08-drivers.md#retries-of-a-call)).
- Details: [docs/forecast.md](../../../../docs/forecast.md).

## Test

```console
uv run pytest packages/forecast -q
```

## Not finished

`LocalForecast` was not tried with a real model, only with servers of the tests.
