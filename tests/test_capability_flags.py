"""What may be repeated: the core tries a call again only when its capability says it is safe
(core docs/08 · Retries of a call)."""

from __future__ import annotations

from skein import Driver

from skein_drivers_files import Files
from skein_drivers_model import Model, Speech
from skein_drivers_search import Search


def flags(contract: type[Driver]) -> dict[str, str]:
    return {
        c.name: "read_only" if c.read_only else "idempotent" if c.idempotent else "once"
        for c in contract.contract().capabilities
    }


def test_the_flags_of_every_capability() -> None:
    assert flags(Files) == {
        "read": "read_only",
        "rows": "read_only",
        "exists": "read_only",
        "list": "read_only",
        "write": "idempotent",
        "writer": "idempotent",
        "index": "idempotent",
        "slice": "read_only",
        "read_range": "read_only",
    }
    assert flags(Search) == {"build": "idempotent", "query": "read_only"}
    assert flags(Model) == dict.fromkeys(("complete", "structured", "embed"), "idempotent")
    assert flags(Speech) == dict.fromkeys(("transcribe", "speak"), "idempotent")
