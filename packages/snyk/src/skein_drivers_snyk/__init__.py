"""The snyk driver, made from the OpenAPI description of the service."""

from skein_drivers_snyk.driver import ScriptedSnyk, SnykApi
from skein_drivers_snyk.generated import Snyk

SKEIN_INTERFACE = 1
__version__ = "0.1.2"

__all__ = ["SKEIN_INTERFACE", "Snyk", "SnykApi", "ScriptedSnyk", "__version__"]
