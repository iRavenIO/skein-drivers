"""The linear driver: issues and comments of Linear."""

from skein_drivers_linear.contract import Linear
from skein_drivers_linear.driver import LinearApi, ScriptedLinear

SKEIN_INTERFACE = 1
__version__ = "0.1.2"

__all__ = ["SKEIN_INTERFACE", "Linear", "LinearApi", "ScriptedLinear", "__version__"]
