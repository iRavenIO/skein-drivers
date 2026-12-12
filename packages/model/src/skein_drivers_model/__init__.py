"""The `model` and `speech` drivers: one contract for chat models, one for speech. It imports no
provider SDK."""

from skein_drivers_model.contract import Completion, Embeddings, Model, ToolCall
from skein_drivers_model.speech import Speech, Spoken, Transcript

SKEIN_INTERFACE = 0
__version__ = "0.1.0"

__all__ = [
    "Completion",
    "Embeddings",
    "Model",
    "SKEIN_INTERFACE",
    "Speech",
    "Spoken",
    "ToolCall",
    "Transcript",
    "__version__",
]
