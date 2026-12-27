<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-white.svg">
  <img src="https://raw.githubusercontent.com/iRavenIO/skein-drivers/main/docs/logo/skein-ink.svg" alt="Skein" width="168">
</picture>

# skein-drivers-forecast

The `forecast` driver for Skein says how a series of numbers goes on, with quantiles.

```skein
FLOW: Forecast the sales

  WHEN the next 2 days after data/sales.txt are forecast
    AS [next]
```

```text
$ skein run flows/sales.skein --driver forecast=fake:fakes/forecast.yaml
flows/sales.skein  1 line

ok       line 3  the next 2 days after data/sales.txt are forecast         1.4 s
         day 1: 4.0, between 3.5 and 4.5
         day 2: 5.0, between 4.0 and 6.0

passed   1 line in 1.4 s
         metrics: driver_calls 1
         see it with: skein show 20261225-055001-99f3
```

## The files of this flow

`skein.toml` names the steps of the project and the driver:

```toml
[use]
steps = ["steps/"]

[drivers.forecast]
use = "skein_drivers_forecast:LocalForecast"
```

`steps/sales.py` has the step:

```python
from skein import File, Result, when


@when(
    "the next {days:int} days after {sales:file} are forecast",
    drivers={"forecast": ["forecast"]},
    outputs={"middle": "required|list"},
)
def forecast_sales(ctx, days, sales: File):
    """The median of the coming days, and the range that holds 8 of 10 cases."""
    series = [float(line) for line in sales.path.read_text().split()]
    quantiles = ctx.drivers.forecast.forecast(series, days).quantiles
    for day in range(days):
        low, middle, high = (quantiles[level][day] for level in (0.1, 0.5, 0.9))
        ctx.log.info("day %d: %.1f, between %.1f and %.1f", day + 1, middle, low, high)
    return Result(0, outputs={"middle": quantiles[0.5]})
```

`data/sales.txt` has the sales of each day:

```text
1.0
2.0
3.0
```

`fakes/forecast.yaml` answers in place of the model, so the flow runs without one:

```yaml
answers:
  forecast:
    quantiles:
      0.1: [3.5, 4.0]
      0.5: [4.0, 5.0]
      0.9: [4.5, 6.0]
    horizon: 2
    model: fake
```

## Install

```console
uv add skein-drivers-forecast
```

## Settings

Write settings in `config/drivers/forecast.yaml`, or as variables such as `SKEIN_DRIVERS__FORECAST__BASE_URL`. Secrets come only from the environment.

| Setting | Default | Meaning |
|---|---|---|
| `base_url` | required | The address of the model server, for example `http://127.0.0.1:18080`. |
| `timeout_s` | 300.0 | Seconds before a request gives up. |

There is no secret. The service of `skein-drivers-local` sets `base_url` itself.

## Methods

| Capability | What it does |
|---|---|
| `forecast(series, horizon, *, covariates=None, quantiles=(0.1, 0.5, 0.9))` | The next `horizon` values with their quantiles. A series is a list of numbers with equal steps in time. With a mapping of several series, the first is forecast and the others inform it. |

## Limits

- There is no class for a service on the internet.
- It was not tested with the real weights of Timestral.

## When it fails

| Message | What to do |
|---|---|
| `base_url is ...; give an address like http://127.0.0.1:18080` | Write an `http` or `https` address. |
| `nothing answers at` | Start the model server, or check `base_url`. |
| `gave no answer in` | Raise `timeout_s`. |
| `other quantiles than those asked for` | The server does not fit this driver. Check which server runs at `base_url`. |

## A model that starts with the run

The service of [`skein-drivers-local`](https://github.com/iRavenIO/skein-drivers/blob/main/packages/local/README.md) starts Timestral, by Mistral, beside the run. It needs no address in the settings, and it brings this package along.

## What is here

| Path | What it is |
|---|---|
| [src/skein_drivers_forecast/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/forecast/src/skein_drivers_forecast/README.md) | the code |
| [fixtures/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/forecast/fixtures/README.md) | example answers for a fake of the driver |
| [tests/](https://github.com/iRavenIO/skein-drivers/blob/main/packages/forecast/tests/README.md) | the tests |

It needs the core (`skein`) only.

## Test it

```console
uv run pytest packages/forecast -q
```

## Not finished

Nothing beyond [Limits](#limits).

## Documents

[docs/forecast.md](https://github.com/iRavenIO/skein-drivers/blob/main/docs/forecast.md) explains the driver in full. [driver-forecast](https://github.com/iRavenIO/skein-drivers/blob/main/wiki/driver-forecast.md) is the generated page of its capabilities and settings.
