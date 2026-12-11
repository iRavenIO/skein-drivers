"""The `search` driver: the passages of a set of documents that best match a text."""

from skein_drivers_search.contract import Passage, Search

SKEIN_INTERFACE = 0
__version__ = "0.1.0"

__all__ = ["Passage", "SKEIN_INTERFACE", "Search", "__version__"]
