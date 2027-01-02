"""The `model` and `speech` drivers: one contract for chat models, one for speech. It imports no
provider SDK."""

from skein_drivers_model.contract import Completion, Embeddings, Model, ToolCall
from skein_drivers_model.speech import Segment, Speech, Spoken, Transcript

SKEIN_INTERFACE = 1
__version__ = "0.6.0"

__all__ = [
    "Completion",
    "Embeddings",
    "Model",
    "SKEIN_INTERFACE",
    "Segment",
    "Speech",
    "Spoken",
    "ToolCall",
    "Transcript",
    "__version__",
]
