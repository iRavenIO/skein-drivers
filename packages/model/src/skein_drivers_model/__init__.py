"""The model driver."""

from skein_drivers_model.contract import Model
from skein_drivers_model.local import LocalModel

SKEIN_INTERFACE = 0
__version__ = "0.1.0"

__all__ = ["Model", "LocalModel", "SKEIN_INTERFACE", "__version__"]
