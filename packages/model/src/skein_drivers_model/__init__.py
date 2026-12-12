"""The `model` driver: one contract for chat models. It imports no provider SDK."""

from skein_drivers_model.contract import Completion, Model

SKEIN_INTERFACE = 0
__version__ = "0.1.0"

__all__ = ["Completion", "Model", "SKEIN_INTERFACE", "__version__"]
