"""The notion driver, made from the OpenAPI description of the service."""

from skein_drivers_notion.driver import NotionApi, ScriptedNotion
from skein_drivers_notion.generated import Notion

SKEIN_INTERFACE = 1
__version__ = "0.1.0"

__all__ = ["SKEIN_INTERFACE", "Notion", "NotionApi", "ScriptedNotion", "__version__"]
