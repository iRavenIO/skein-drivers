"""What a gateway in front of the providers tells its caller, and what it is told. The names of
the headers stand in the profile; without one nothing is read or sent (docs/model.md · What a
gateway can tell the driver). It imports no provider SDK."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from skein.sdk.driver import RETRYABLE_KINDS, DriverError, ModelRefusal

from skein_drivers_model.contract import Left
from skein_drivers_model.errors import seconds


class Gateway:
    """The part `gateway` of a profile."""

    def __init__(self, names: Mapping[str, Any]) -> None:
        self.names = names

    def sent(self, trace: Any) -> dict[str, str]:
        """The headers that join the call to the trace of the run. `trace` is that of the core,
        None outside a job."""
        if trace is None:
            return {}
        return {name: str(getattr(trace, part)) for name, part in self.names["trace"].items()}

    def left(self, headers: Mapping[str, str]) -> Left | None:
        """What is left of the run's ceiling, or None when the gateway names none."""
        credits, calls = (_number(headers.get(self.names[n])) for n in ("credits", "calls"))
        return None if credits is None and calls is None else Left(credits, calls)

    def advise(self, error: DriverError, headers: Mapping[str, str], longest: float) -> None:
        """Let the gateway decide whether the call is made again: it knows what it has tried.
        `longest` is the longest wait of the core between two tries."""
        tried = _number(headers.get(self.names["tried"]))
        if tried is not None:
            error.data["tried"] = tried
        retry = headers.get(self.names["retry"])
        if retry == "no":
            error.retryable, error.retry_after_s = False, None
        elif retry in ("yes", "after") and not isinstance(error, ModelRefusal):
            wait = 0.0 if retry == "yes" else seconds(headers.get("retry-after"))
            if not error.retryable and (wait or 0.0) > longest:
                return  # such as a ceiling that ends in an hour: the tries would be over by then
            error.retryable, error.retry_after_s = True, wait
            if error.kind not in RETRYABLE_KINDS:  # the core repeats only these
                error.kind = "unavailable"


def _number(text: str | None) -> int | None:
    text = (text or "").strip()
    return int(text) if text.isascii() and text.isdigit() and len(text) < 20 else None
