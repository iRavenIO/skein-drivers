"""The sentry driver, made from the OpenAPI description of the service."""

from skein_drivers_sentry.driver import ScriptedSentry, SentryApi
from skein_drivers_sentry.generated import Sentry

SKEIN_INTERFACE = 1
__version__ = "0.1.2"

__all__ = ["SKEIN_INTERFACE", "Sentry", "SentryApi", "ScriptedSentry", "__version__"]
