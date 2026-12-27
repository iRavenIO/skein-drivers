"""Several descriptions in one contract, a query parameter that the driver sends, the headers of a
page, and the media type of a `+json` body."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from pets import PetsApi, Reply, service
from skein.testing import driver_for_test

from skein_drivers_openapi import Page, Paging
from skein_drivers_openapi.driver import _content
from skein_drivers_openapi.generate import main


def description(title: str, operation: str, path: str) -> dict[str, Any]:
    version = {"name": "api-version", "in": "query", "required": True, "type": "string"}
    return {
        "swagger": "2.0",
        "info": {"title": title, "version": "1"},
        "host": "api.example.com",
        "schemes": ["https"],
        "paths": {path: {"get": {"operationId": operation, "parameters": [version]}}},
    }


def generate(tmp_path: Path, *extra: str) -> int:
    for name, operation in (("one", "listOnes"), ("two", "listTwos")):
        text = json.dumps(description(name, operation, f"/{name}"))
        (tmp_path / f"{name}.json").write_text(text)
    files = [str(tmp_path / "one.json"), str(tmp_path / "two.json")]
    given = [*files, "--package", str(tmp_path / "made"), "--name", "both", *extra]
    return main(given)


def test_one_contract_from_two_descriptions(tmp_path: Path) -> None:
    urls = ["--url", "https://a.example/one.json", "--url", "https://a.example/two.json"]
    assert generate(tmp_path, "--query", "api-version", "--fetched", "2026-12-25", *urls) == 0
    made = tmp_path / "made"
    source = (made / "src" / "skein_drivers_both" / "generated.py").read_text()
    assert "def list_ones(self)" in source and "def list_twos(self)" in source
    assert "api-version" not in source
    version = (made / "vendor" / "VERSION").read_text()
    assert version.count("file: ") == version.count("sha256: ") == 2
    assert "url: https://a.example/two.json" in version and "query: api-version" in version
    # Made again from `vendor/` alone, it is the same.
    again = [str(made / "vendor" / "one.json"), str(made / "vendor" / "two.json")]
    assert main([*again, "--package", str(made), "--name", "both"]) == 0
    assert (made / "src" / "skein_drivers_both" / "generated.py").read_text() == source
    assert (made / "vendor" / "VERSION").read_text() == version


def test_a_query_that_no_operation_has_is_refused(tmp_path: Path) -> None:
    assert generate(tmp_path, "--query", "nothing") == 1


def test_a_paging_sees_the_headers_of_a_page(tmp_path: Path) -> None:
    seen: list[str] = []

    @dataclass(frozen=True, kw_only=True)
    class ByHeader(Paging):
        def after(self, page: Page) -> str | dict[str, Any] | None:
            seen.append(page.headers.get("x-next", ""))
            return None

    class Driver(PetsApi):
        def _paging_of(self, name: str, given: Any) -> Paging:
            return ByHeader()

    reply = Reply(200, "[]", {"Content-Type": "application/json", "X-Next": "more"})
    with service(lambda asked: reply) as web:
        settings = {"base_url": web.url, "auth": "none"}
        driver_for_test(Driver, root=tmp_path, settings=settings, environ={}).list_pets()
    assert seen == ["more"]


def test_a_json_body_of_its_own_media_type_says_it(tmp_path: Path) -> None:
    class Driver(PetsApi):
        operations = PetsApi.operations | {
            "add_pet": PetsApi.operations["add_pet"] | {"body": "application/json-patch+json"}
        }

    with service(lambda asked: Reply(200, "{}", {"Content-Type": "application/json"})) as web:
        settings = {"base_url": web.url, "auth": "none"}
        driver_for_test(Driver, root=tmp_path, settings=settings, environ={}).add_pet({})
    assert web.asked[0].headers["content-type"] == "application/json-patch+json"
    assert _content({}, "application/json") == {"json": {}}


def test_a_query_of_any_style_is_left_out(tmp_path: Path) -> None:
    given = description("one", "listOnes", "/one")
    given["paths"]["/one"]["get"]["parameters"][0] |= {"type": "array", "items": {"type": "string"}}
    (tmp_path / "one.json").write_text(json.dumps(given))
    command = [str(tmp_path / "one.json"), "--package", str(tmp_path / "made"), "--name", "one"]
    assert main([*command, "--query", "api-version"]) == 0
    made = tmp_path / "made" / "src" / "skein_drivers_one" / "generated.py"
    assert "api-version" not in made.read_text()


def test_the_paths_of_microsoft_beside_the_others(tmp_path: Path) -> None:
    given = description("one", "listOnes", "/one")
    given["x-ms-paths"] = {
        "/one?all={all}": {
            "get": {
                "operationId": "allOnes",
                "parameters": [{"name": "all", "in": "query", "required": True, "type": "boolean"}],
            }
        }
    }
    (tmp_path / "one.json").write_text(json.dumps(given))
    command = [str(tmp_path / "one.json"), "--package", str(tmp_path / "made"), "--name", "one"]
    assert main(command) == 0
    made = (tmp_path / "made" / "src" / "skein_drivers_one" / "generated.py").read_text()
    assert (
        "def all_ones(self, all: bool)" in made and '"path": "/one"' in made and "?all" not in made
    )
