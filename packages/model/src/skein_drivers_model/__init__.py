"""The `model` and `speech` drivers: one contract for chat models, one for speech. It imports no
provider SDK."""

from skein_drivers_model.contract import Completion, Model
from skein_drivers_model.speech import Speech, Transcript

SKEIN_INTERFACE = 0
__version__ = "0.1.0"

__all__ = ["Completion", "Model", "SKEIN_INTERFACE", "Speech", "Transcript", "__version__"]
