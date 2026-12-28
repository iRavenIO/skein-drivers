"""The `forecast` driver: how a series of numbers goes on, with quantiles."""

from skein_drivers_forecast.contract import Forecast, ForecastResult
from skein_drivers_forecast.local import LocalForecast

SKEIN_INTERFACE = 1
__version__ = "0.2.3"

__all__ = ["Forecast", "ForecastResult", "LocalForecast", "SKEIN_INTERFACE", "__version__"]
