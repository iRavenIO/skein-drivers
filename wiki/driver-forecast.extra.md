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
