"""Swagger 2.0 and OpenAPI 3.2: the same generator, the same contract."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from skein import Driver
from test_generate import DESCRIPTIONS, generate, load

from skein_drivers_openapi import flags
from skein_drivers_openapi.description import read
from skein_drivers_openapi.generate import main

OLD, SAME = DESCRIPTIONS / "depot.swagger.yaml", DESCRIPTIONS / "depot.yaml"
NEW = DESCRIPTIONS / "depot-3.2.yaml"
UNKNOWN = ("--skip", "purgeCrates", "--skip", "askAll")


def test_swagger_2_gives_the_bytes_of_the_same_service_in_3_0(tmp_path: Path) -> None:
    old = generate(OLD, tmp_path / "old", name="depot")
    same = generate(SAME, tmp_path / "same", name="depot")
    assert old.read_bytes() == same.read_bytes()
    found: type[Driver] = load(old).Depot
    assert found.server == "https://depot.example/api/v1"  # type: ignore[attr-defined]
    assert (tmp_path / "old" / "vendor" / OLD.name).read_bytes() == OLD.read_bytes()


def test_the_methods_of_3_2_and_the_flag_of_query(tmp_path: Path) -> None:
    path = generate(NEW, tmp_path, *UNKNOWN, name="depot")
    found = load(path).Depot
    assert found.operations["search_crates"]["method"] == "QUERY"
    # Only GET and HEAD are read_only (docs/DECISIONS.md), whatever the standard says of QUERY.
    assert flags(found)["search_crates"] == ""
    assert "body: dict[str, Any]) -> Any:" in path.read_text()


def test_media_types_behind_a_reference_are_read(tmp_path: Path) -> None:
    operations = {one.id: one for one in read(NEW.read_bytes()).operations}
    assert operations["searchCrates"].answer == []
    assert operations["searchCrates"].arguments[0].hint == "dict[str, Any]"


@pytest.mark.parametrize(
    ("skip", "named"),
    [(("askAll",), "PURGE"), (("purgeCrates",), "querystring")],
)
def test_what_the_runtime_cannot_send_is_refused_by_name(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], skip: tuple[str, ...], named: str
) -> None:
    command = [str(NEW), "--package", str(tmp_path), "--name", "depot", "--skip", *skip]
    assert main(command) == 1
    said = "".join(capsys.readouterr())
    assert named in said and "/" in said and "--skip" in said
    assert not list(tmp_path.iterdir())


@pytest.mark.parametrize(
    "given",
    [{"openapi": "4.0.0"}, {"openapi": "3.3.0"}, {"swagger": "1.2"}, {"swagger": "3.0"}],
)
def test_a_version_that_is_still_unknown(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], given: dict[str, str]
) -> None:
    path = tmp_path / "other.json"
    path.write_text(json.dumps(given | {"paths": {"/a": {"get": {}}}}))
    assert main([str(path), "--package", str(tmp_path / "out"), "--name", "other"]) == 1
    assert "Swagger 2.0" in "".join(capsys.readouterr())


def test_a_tab_between_values_is_refused(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    path = tmp_path / "tabs.yaml"
    path.write_text(OLD.read_text().replace("collectionFormat: ssv", "collectionFormat: tsv"))
    assert main([str(path), "--package", str(tmp_path / "out"), "--name", "tabs"]) == 1
    assert "tsv" in "".join(capsys.readouterr())
