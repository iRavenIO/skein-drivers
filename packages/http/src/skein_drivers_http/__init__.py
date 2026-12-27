"""The http driver: requests to any REST API."""

from skein_drivers_http.contract import Http
from skein_drivers_http.driver import HttpApi

SKEIN_INTERFACE = 1
__version__ = "0.1.1"

__all__ = ["Http", "HttpApi", "SKEIN_INTERFACE", "__version__"]
