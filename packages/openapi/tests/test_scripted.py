"""The fake of a generated driver, and the helper that runs the contract suite over it."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, ClassVar

import pytest
from pets import Pets
from skein import Driver, capability
from skein.sdk.driver import DriverError, DriverStore

from skein_drivers_openapi import ScriptedOpenApi, flags
from skein_drivers_openapi.generate import main
from skein_drivers_openapi.testing import openapi_contract

RECORDED = Path(__file__).parent / "recorded"


class ScriptedPets(Pets, ScriptedOpenApi):
    recorded = RECORDED


# openapi_contract returns a test class; pytest collects it by its name.
TestPets = openapi_contract(ScriptedPets)


def test_it_answers_from_the_files_and_keeps_the_calls() -> None:
    pets: Any = ScriptedPets()
    assert pets.list_pets(tags=["x"]) == [{"id": 1, "name": "Rex"}]
    assert [pets.add_pet({}), pets.add_pet({})] == [{"id": 2}, {"id": 3}]
    assert [name for name, _ in pets.calls] == ["list_pets", "add_pet", "add_pet"]
    assert pets.calls[0][1]["tags"] == ["x"]
    assert pets.scripted is True


def test_an_answer_that_was_not_recorded_is_an_error() -> None:
    with pytest.raises(DriverError, match="get_pet"):
        ScriptedPets().get_pet("1")


def test_answers_of_a_test_win_over_the_files() -> None:
    pets = ScriptedPets(answers={"list_pets": [], "api_get": {"a": 1}, "get_pet": {"$raise": "x"}})
    assert pets.list_pets() == []
    assert pets.api("GET", "/a") == {"a": 1}
    with pytest.raises(DriverError, match="x"):
        pets.get_pet("1")


def test_another_folder(tmp_path: Path) -> None:
    (tmp_path / "get_pet.json").write_text('{"id": 9}')
    assert ScriptedPets(folder=str(tmp_path)).get_pet("9") == {"id": 9}


def test_a_sequence_goes_on_in_the_next_job(tmp_path: Path) -> None:
    found = []
    for _ in range(2):
        pets = ScriptedPets()
        pets.store = DriverStore(tmp_path)
        found.append(pets.add_pet({}))
    assert found == [{"id": 2}, {"id": 3}]


@pytest.mark.parametrize(
    ("name", "text"), [("no_such_thing.json", "1"), ("get_pet.json", "{not json")]
)
def test_a_file_that_is_wrong_says_so(tmp_path: Path, name: str, text: str) -> None:
    (tmp_path / name).write_text(text)
    with pytest.raises(ValueError, match=name.removesuffix(".json")):
        ScriptedPets(folder=tmp_path)


def test_the_files_beside_the_package_are_found(tmp_path: Path) -> None:
    from test_generate import SHELF, load

    assert main([str(SHELF), "--package", str(tmp_path), "--name", "shelf"]) == 0
    (tmp_path / "fixtures" / "books_list.json").write_text(json.dumps([{"title": "Emma"}]))
    source = tmp_path / "src" / "skein_drivers_shelf"
    contract: Any = load(source / "generated.py").Shelf
    scripted: Any = type("ScriptedShelf", (contract, ScriptedOpenApi), {})
    assert scripted().books_list("s", "2026-01-01", "me") == [{"title": "Emma"}]
    # a wheel has the folder inside the package
    (source / "fixtures").mkdir()
    (source / "fixtures" / "books_list.json").write_text("[]")
    assert scripted().books_list("s", "2026-01-01", "me") == []
    suite = openapi_contract(scripted)()
    for name in flags(contract):
        getattr(suite, f"test_{name}")()


def test_the_helper_finds_a_flag_that_does_not_fit_the_method() -> None:
    class Wrong(Driver):
        """A contract somebody changed by hand."""

        operations: ClassVar[dict[str, dict[str, Any]]] = {"add": {"method": "POST", "path": "/"}}

        @capability(idempotent=True)
        def add(self) -> Any:
            """Add."""
            raise NotImplementedError

    class ScriptedWrong(Wrong, ScriptedOpenApi):
        pass

    with pytest.raises(AssertionError):
        openapi_contract(ScriptedWrong)().test_the_flags_follow_from_the_methods()
