"""`ScriptedOpenApi`: the fake of any generated driver (docs/openapi.md · The fake)."""

from __future__ import annotations

import json
import sys
from collections.abc import Mapping
from pathlib import Path
from typing import Any, ClassVar

from skein.sdk.driver import Driver
from skein.sdk.fakes import fake

from skein_drivers_openapi.methods import Generated


class ScriptedOpenApi(Generated):
    """`class ScriptedPets(Pets, ScriptedOpenApi)` answers from `fixtures/<capability>.json`
    and never sends a request. A file holds the answer, or a script as in the core's fakes:
    `{"$sequence": [...]}`, `{"$raise": "message"}`. `calls` has every call.

    `answers` win over the files. With `empty`, a capability without an answer gives None."""

    scripted = True
    recorded: ClassVar[Path | None] = None  # the folder, when it is not the package's own

    def __init__(
        self,
        answers: Mapping[str, Any] | None = None,
        folder: str | Path | None = None,
        empty: bool = False,
    ) -> None:
        super().__init__()
        contract = type(self).contract_class()
        script: dict[str, Any] = {}
        if empty:
            script = dict.fromkeys(found.name for found in contract.contract().capabilities)
        script |= _read(Path(folder) if folder else self.recorded or _beside(contract))
        # The core's own fake answers, so a script means the same here.
        self._fake = fake(contract, answers={**script, **(answers or {})})
        self.calls = self._fake.calls

    def _answer(self, name: str, given: Mapping[str, Any]) -> Any:
        self._fake.store = self.store  # a sequence goes on in the next job
        return getattr(self._fake, name)(**given)


def _beside(contract: type[Driver]) -> Path:
    """The folder `fixtures` of the package: inside it in a wheel, else in the source tree."""
    module = Path(sys.modules[contract.__module__].__file__ or "").parent
    inside = module / "fixtures"
    return inside if inside.is_dir() else module.parent.parent / "fixtures"


def _read(folder: Path) -> dict[str, Any]:
    if not folder.is_dir():
        raise ValueError(f"there is no folder {folder} with recorded answers")
    found = {}
    for path in sorted(folder.glob("*.json")):
        try:
            found[path.stem] = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as error:
            raise ValueError(f"{path} is not JSON: {error}") from None
    return found
