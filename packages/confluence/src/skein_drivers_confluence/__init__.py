"""The confluence driver, made from the OpenAPI description of the service."""

from skein_drivers_confluence.driver import ConfluenceApi, ScriptedConfluence
from skein_drivers_confluence.generated import Confluence

SKEIN_INTERFACE = 1
__version__ = "0.1.0"

__all__ = ["SKEIN_INTERFACE", "Confluence", "ConfluenceApi", "ScriptedConfluence", "__version__"]
