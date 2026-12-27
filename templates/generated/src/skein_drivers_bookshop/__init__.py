"""The bookshop driver, made from the OpenAPI description of the service."""

from skein_drivers_bookshop.driver import BookshopApi, ScriptedBookshop
from skein_drivers_bookshop.generated import Bookshop

SKEIN_INTERFACE = 1
__version__ = "0.1.0"

__all__ = ["SKEIN_INTERFACE", "Bookshop", "BookshopApi", "ScriptedBookshop", "__version__"]
