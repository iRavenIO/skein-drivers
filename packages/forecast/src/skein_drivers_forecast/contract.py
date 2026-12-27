"""The contract: what the `forecast` driver can do. No I/O, no dependency."""

from __future__ import annotations

import math
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from typing import Any

from skein import Driver, capability
from skein.sdk.driver import DriverError

Values = Sequence[float]


@dataclass(frozen=True)
class ForecastResult:
    """The forecast of one series."""

    quantiles: dict[float, list[float]]  # quantile -> `horizon` values, one per step
    horizon: int
    model: str  # what made the forecast


class Forecast(Driver):
    """Say how a series of numbers goes on, with quantiles."""

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        if capability != "forecast":
            return
        horizon = params["horizon"]
        if isinstance(horizon, bool) or not isinstance(horizon, int) or horizon < 1:
            raise _refuse(f"horizon is a whole number of 1 or more, not {horizon!r}")
        series = params["series"]
        length = _check_series("series", series)
        covariates = params["covariates"]
        if covariates is not None:
            if not isinstance(covariates, Mapping):
                raise _refuse("covariates is an object: name -> numbers")
            for name, values in covariates.items():
                found = _numbers(f"covariate {name}", values)
                if found not in (length, length + horizon):
                    raise _refuse(
                        f"covariate {name} has {found} values; it needs {length} (the past) "
                        f"or {length + horizon} (the past and the horizon)"
                    )
        given = params["quantiles"]
        quantiles = list(given) if isinstance(given, Iterable) else []
        if not quantiles or not all(_finite(q) and 0 < q < 1 for q in quantiles):
            raise _refuse("quantiles are numbers between 0 and 1")
        if any(a >= b for a, b in zip(quantiles, quantiles[1:], strict=False)):
            raise _refuse("quantiles go from low to high, each one once")

    @capability(idempotent=True)
    def forecast(
        self,
        series: Values | Mapping[str, Values],
        horizon: int,
        *,
        covariates: Mapping[str, Values] | None = None,
        quantiles: Sequence[float] = (0.1, 0.5, 0.9),
    ) -> ForecastResult:
        """The next `horizon` values of the series. A series is a list of numbers with equal
        steps in time. An object has several series of one length: the first one is forecast
        and the others inform it."""
        raise NotImplementedError


def _check_series(name: str, series: Any) -> int:
    """How many values the series has. Several series have the same number."""
    if not isinstance(series, Mapping):
        return _numbers(name, series)
    lengths = {_numbers(f"{name} {key}", values) for key, values in series.items()}
    if len(lengths) != 1:
        raise _refuse(f"{name}: " + ("it is empty" if not lengths else "not all of one length"))
    return lengths.pop()


def _numbers(name: str, values: Any) -> int:
    if not isinstance(values, Sequence) or isinstance(values, str | bytes):
        raise _refuse(f"{name} is a list of numbers")
    if not values:
        raise _refuse(f"{name} is empty")
    for position, value in enumerate(values):
        if not _finite(value):
            raise _refuse(f"{name}: value {position} is {value!r}, not a finite number")
    return len(values)


def _finite(value: Any) -> bool:
    if not isinstance(value, int | float) or isinstance(value, bool):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:  # a whole number too large for a float
        return False


def _refuse(message: str) -> DriverError:
    return DriverError(message, kind="invalid_request")
