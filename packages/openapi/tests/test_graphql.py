"""GraphQL beside the operations of a generated driver (`--graphql`)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from pets import Reply, Service, service
from skein.sdk.driver import DriverError
from skein.testing import driver_for_test
from test_generate import RAW, SHELF, generate, load

from skein_drivers_openapi import OpenApiDriver, ScriptedOpenApi, flags
from skein_drivers_openapi.testing import openapi_contract

READ = "query Book($id: ID!) { book(id: $id) { title } }"
RENAME = "mutation { rename(id: 7) { title } }"


@pytest.fixture
def shelf(tmp_path: Path) -> Any:
    return load(generate(SHELF, tmp_path, "--graphql", "/api/graphql")).Shelf


def real(shelf: Any, root: Path, web: Service) -> Any:
    class ShelfApi(shelf, OpenApiDriver):  # type: ignore[misc]
        pass

    given = {"base_url": web.url, "auth": "none"}
    return driver_for_test(ShelfApi, root=root, settings=given, environ={})


def test_the_contract_gets_two_capabilities(shelf: Any) -> None:
    found = flags(shelf)
    assert found["graphql"] == ""  # it may hold a mutation
    assert found["graphql_read"] == "read_only"
    assert list(found)[-9:] == [*RAW, "graphql", "graphql_read"]


def test_a_contract_without_the_option_has_none(tmp_path: Path) -> None:
    assert not {"graphql", "graphql_read"} & set(flags(load(generate(SHELF, tmp_path)).Shelf))


def test_the_option_is_stored_and_used_again(tmp_path: Path) -> None:
    first = generate(SHELF, tmp_path, "--graphql", "/api/graphql").read_bytes()
    assert "graphql: /api/graphql\n" in (tmp_path / "vendor" / "VERSION").read_text()
    assert generate(SHELF, tmp_path).read_bytes() == first


def test_a_document_goes_to_the_address_of_graphql(shelf: Any, tmp_path: Path) -> None:
    body = json.dumps({"data": {"book": {"title": "Emma"}}})
    with service(lambda asked: Reply(body=body)) as web:
        driver = real(shelf, tmp_path, web)
        assert driver.graphql_read(READ, {"id": "7"}) == {"book": {"title": "Emma"}}
        assert driver.graphql(RENAME) == {"book": {"title": "Emma"}}
    assert [(a.method, a.path) for a in web.asked] == [("POST", "/api/graphql")] * 2
    assert json.loads(web.asked[0].body) == {"query": READ, "variables": {"id": "7"}}
    assert json.loads(web.asked[1].body) == {"query": RENAME}


def test_an_answer_with_errors_is_an_error(shelf: Any, tmp_path: Path) -> None:
    body = json.dumps({"errors": [{"type": "NOT_FOUND", "message": "no such book"}]})
    with (
        service(lambda asked: Reply(body=body)) as web,
        pytest.raises(DriverError, match="no such book") as error,
    ):
        real(shelf, tmp_path, web).graphql_read(READ)
    assert error.value.kind == "not_found"


def test_a_mutation_does_not_pass_through_graphql_read(shelf: Any, tmp_path: Path) -> None:
    class ScriptedShelf(shelf, ScriptedOpenApi):  # type: ignore[misc]
        pass

    with service(lambda asked: Reply()) as web:
        for driver in (real(shelf, tmp_path, web), ScriptedShelf(empty=True)):
            with pytest.raises(DriverError, match="mutation: call graphql,") as error:
                driver.graphql_read(RENAME)
            assert error.value.kind == "invalid_request"
            with pytest.raises(DriverError, match="subscription"):
                driver.graphql("subscription { news }")
    assert web.asked == []


def test_the_fake_passes_the_contract_suite(shelf: Any) -> None:
    class ScriptedShelf(shelf, ScriptedOpenApi):  # type: ignore[misc]
        pass

    suite: Any = openapi_contract(ScriptedShelf)()
    suite.test_the_flags_follow_from_the_methods()
    for name in flags(shelf):
        getattr(suite, f"test_{name}")()
