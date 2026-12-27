"""`--header`: a header that the driver sends itself, so no capability asks for it."""

from pathlib import Path

from skein_drivers_openapi.generate import main

DESCRIPTION = """
openapi: 3.0.3
info: {title: Pets, version: "1"}
paths:
  /pets:
    get:
      operationId: listPets
      parameters:
        - {name: Pets-Version, in: header, required: true, schema: {type: string}}
        - {name: kind, in: query, schema: {type: string}}
      responses: {"200": {description: ok}}
"""


def made(root: Path, *more: str) -> tuple[int, str, str]:
    file = root / "openapi.yaml"
    file.write_text(DESCRIPTION, encoding="utf-8")
    status = main([str(file), "--package", str(root), "--name", "pets", *more])
    if status:
        return status, "", ""
    source = root / "src" / "skein_drivers_pets" / "generated.py"
    return 0, source.read_text(), (root / "vendor" / "VERSION").read_text()


def test_the_header_is_no_argument(tmp_path: Path) -> None:
    status, source, version = made(tmp_path, "--header", "pets-version")
    assert status == 0
    assert "pets_version" not in source and "Pets-Version" not in source
    assert "kind" in source
    assert "header: pets-version\n" in version
    # The choice is used again when the option is not given.
    assert made(tmp_path)[1] == source


def test_without_the_option_it_is_one(tmp_path: Path) -> None:
    status, source, version = made(tmp_path)
    assert "pets_version: str" in source and "header:" not in version


def test_a_header_that_no_operation_has_is_refused(tmp_path: Path) -> None:
    assert made(tmp_path, "--header", "Other")[0] == 1
