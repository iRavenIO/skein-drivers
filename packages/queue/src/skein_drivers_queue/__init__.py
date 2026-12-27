"""The `queue` contract: send messages, take those that are there, and confirm them."""

from skein_drivers_queue.contract import (
    Message,
    Outgoing,
    Queue,
    body,
    not_found,
    old_receipt,
    outgoing,
    refuse,
    send_failed,
)

SKEIN_INTERFACE = 1
__version__ = "0.1.1"

__all__ = [
    "SKEIN_INTERFACE",
    "Message",
    "Outgoing",
    "Queue",
    "__version__",
    "body",
    "not_found",
    "old_receipt",
    "outgoing",
    "refuse",
    "send_failed",
]
