"""An example driver: the template for new drivers."""

from skein_drivers_example.contract import Example
from skein_drivers_example.local import LocalExample

SKEIN_INTERFACE = 0
__version__ = "0.1.0"

__all__ = ["Example", "LocalExample", "SKEIN_INTERFACE", "__version__"]
