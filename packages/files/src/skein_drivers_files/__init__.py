"""The files driver."""

from skein_drivers_files.contract import Files
from skein_drivers_files.local import LocalFiles

SKEIN_INTERFACE = 0
__version__ = "0.1.0"

__all__ = ["Files", "LocalFiles", "SKEIN_INTERFACE", "__version__"]
