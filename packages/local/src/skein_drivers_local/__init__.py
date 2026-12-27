"""A model server that runs beside a run, for models on your own machine (docs/local.md)."""

from skein_drivers_local.runner import Runner
from skein_drivers_local.server import ModelServer

SKEIN_INTERFACE = 1
__version__ = "0.1.1"

__all__ = ["ModelServer", "Runner", "SKEIN_INTERFACE", "__version__"]
