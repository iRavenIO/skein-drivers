"""The smallest implementation: every coming value is the last one. A project writes its own
like this (docs/forecast.md)."""

from collections.abc import Mapping, Sequence

from skein_drivers_forecast import Forecast, ForecastResult


class RepeatLast(Forecast):
    """Every coming value is the last one."""

    def forecast(
        self,
        series: Sequence[float] | Mapping[str, Sequence[float]],
        horizon: int,
        *,
        covariates: Mapping[str, Sequence[float]] | None = None,
        quantiles: Sequence[float] = (0.1, 0.5, 0.9),
    ) -> ForecastResult:
        values = next(iter(series.values())) if isinstance(series, Mapping) else series
        coming = [float(values[-1])] * horizon
        return ForecastResult({q: list(coming) for q in quantiles}, horizon, "repeat-last")
