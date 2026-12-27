"""The `graphql` driver: what a document holds, and requests to a server on this machine."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from failures import WAYS, Outcome, broken, outcome
from pets import Answer, Reply, service
from skein.sdk.driver import DriverError
from skein.testing import contract_suite, driver_for_test, fake

from skein_drivers_graphql import GraphQL, GraphQLApi
from skein_drivers_openapi import flags

FIXTURE = Path(__file__).parents[1] / "fixtures" / "graphql.yaml"
TOKEN = "token-of-the-test"
BOOK = "{ book(id: 7) { title } }"
RENAME = "mutation { rename(id: 7) { title } }"

# contract_suite returns a test class; pytest collects it by its name.
TestFakeGraphQL = contract_suite(GraphQL, lambda: fake(GraphQL, from_yaml=FIXTURE), samples=FIXTURE)


def make(root: Path, url: str, **settings: Any) -> GraphQLApi:
    environ = {"SKEIN_DRIVERS__GRAPHQL__TOKEN": TOKEN}
    given = {"base_url": url, **settings}
    return driver_for_test(GraphQLApi, root=root, settings=given, environ=environ)


def always(status: int = 200, body: Any = None, **headers: str) -> Answer:
    found = {"Content-Type": "application/json"} | headers
    return lambda asked: Reply(status, json.dumps(body), found)


def test_the_flag_of_every_capability() -> None:
    # A wrong flag makes the core repeat a call that must not be repeated.
    assert flags(GraphQL) == {"query": "read_only", "mutate": ""}


# ---- the document -------------------------------------------------------------------------


@pytest.mark.parametrize(
    "document",
    [
        RENAME,
        "mutation Rename($id: ID!) { rename(id: $id) { title } }",
        "\ufeffmutation{rename{title}}",
        "query A { a } mutation B { b }",
        "query A { a }mutation B { b }",
        "fragment F on Book { title } mutation { rename { ...F } }",
        "# { a }\nmutation { b }",
        "# a comment ends at this kind of line end too\rmutation { b }",
        'query A { a(text: "}") } mutation B { b }',
        'query A { a(text: """ \\""" } """) } mutation B { b }',
        'query A { a(text: "\\"") } mutation B { b }',
        'query A { a(text: "") { x } } mutation B { b }',
        "query A($x: In = {y: 1}) { a } mutation B { b }",
        "query mutation { a } mutation B { b }",
        "subscription { news }",
        "query A { a } subscription B { b }",
    ],
)
def test_a_query_with_a_mutation_is_refused_before_a_request(tmp_path: Path, document: str) -> None:
    with service(always()) as web:
        for driver in (make(tmp_path, web.url), fake(GraphQL, from_yaml=FIXTURE)):
            with pytest.raises(DriverError) as error:
                driver.query(document)  # type: ignore[attr-defined]
            assert error.value.kind == "invalid_request"
    assert web.asked == []


@pytest.mark.parametrize(
    "document",
    [
        BOOK,
        "query { book { title } }",
        "query mutation { book { title } }",
        "query A { mutation { subscription } }",
        "query A { a(mutation: 1) @mutation }",
        "# mutation { a }\n{ book }",
        '{ book(text: "mutation { a }") { title } }',
        '{ book(text: """\nmutation { "a" }\n""") { title } }',
        "query A @live(x: {y: [1]}) { ...F } fragment F on Book { title }",
        "query A { a } query B { b }",
    ],
)
def test_a_query_without_a_mutation_is_sent(tmp_path: Path, document: str) -> None:
    with service(always(body={"data": {"x": 1}})) as web:
        assert make(tmp_path, web.url).query(document) == {"x": 1}
    assert json.loads(web.asked[0].body) == {"query": document}


@pytest.mark.parametrize(
    ("document", "message"),
    [
        ("", "holds no operation"),
        ("fragment F on Book { title }", "holds no operation"),
        ("{ book", "a bracket is not closed"),
        ("{ book } }", "a bracket is not opened"),
        ('{ book(text: "x) }', "a text is not closed"),
        ("type Book { title: String }", "'type'"),
    ],
)
def test_a_document_that_cannot_be_read_is_refused(
    tmp_path: Path, document: str, message: str
) -> None:
    driver = make(tmp_path, "https://api.example/graphql")
    for call in (driver.query, driver.mutate):
        with pytest.raises(DriverError) as error:
            call(document)
        assert error.value.kind == "invalid_request"
        assert message in error.value.message


def test_a_subscription_is_refused_by_mutate_too(tmp_path: Path) -> None:
    with pytest.raises(DriverError, match="subscription"):
        make(tmp_path, "https://api.example/graphql").mutate("subscription { news }")


# ---- the request --------------------------------------------------------------------------


def test_the_request(tmp_path: Path) -> None:
    with service(always(body={"data": {"rename": {"title": "The Whale"}}})) as web:
        driver = make(tmp_path, web.url + "/graphql")
        assert driver.mutate(RENAME, {"id": 7}) == {"rename": {"title": "The Whale"}}
    asked = web.asked[0]
    assert (asked.method, asked.path) == ("POST", "/graphql")
    assert json.loads(asked.body) == {"query": RENAME, "variables": {"id": 7}}
    assert asked.headers["authorization"] == f"Bearer {TOKEN}"
    assert asked.headers["user-agent"].startswith("skein-drivers-graphql/")


def test_only_a_query_is_repeated(tmp_path: Path) -> None:
    with service(always(503, None, **{"Retry-After": "0"})) as web:
        driver = make(tmp_path, web.url)
        driver.call_retries = 2
        with pytest.raises(DriverError):
            driver.query(BOOK)
        assert len(web.asked) == 2
        with pytest.raises(DriverError):
            driver.mutate(RENAME)
    assert len(web.asked) == 3


def test_there_is_no_raw_call(tmp_path: Path) -> None:
    with pytest.raises(DriverError, match="no method here"):
        make(tmp_path, "https://api.example/graphql").api("GET", "/x")


# ---- the errors ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("error", "kind"),
    [
        ({"message": "no such field"}, "invalid_request"),
        ({"message": "x", "extensions": {"code": "GRAPHQL_VALIDATION_FAILED"}}, "invalid_request"),
        ({"message": "x", "extensions": {"code": "UNAUTHENTICATED"}}, "auth"),
        ({"message": "x", "extensions": {"code": "FORBIDDEN"}}, "auth"),
        ({"message": "x", "type": "FORBIDDEN"}, "auth"),
        ({"message": "x", "type": "RATE_LIMITED"}, "rate_limit"),
        ({"message": "x", "extensions": {"code": "THROTTLED"}}, "rate_limit"),
        ({"message": "x", "extensions": {"code": "INTERNAL_SERVER_ERROR"}}, "unavailable"),
        ({"message": "x", "type": "NOT_FOUND"}, "not_found"),
        ({"message": "x", "extensions": {"code": 5}, "type": ["odd"]}, "invalid_request"),
        ("only a text", "invalid_request"),
    ],
)
def test_an_error_in_an_answer_with_status_200(tmp_path: Path, error: Any, kind: str) -> None:
    with service(always(body={"errors": [error]})) as web, pytest.raises(DriverError) as found:
        make(tmp_path, web.url).query(BOOK)
    assert type(found.value) is DriverError
    assert found.value.kind == kind
    assert found.value.data == {"status": 200, "errors": [error]}


def test_the_message_and_the_part_that_was_answered(tmp_path: Path) -> None:
    errors = [
        {"message": f"no book for {TOKEN}", "path": ["book", 0]},
        {"message": "no shelf"},
    ]
    body = {"errors": errors, "data": {"book": None, "shop": 1}}
    with service(always(body=body)) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).query(BOOK)
    assert "no book for ***; no shelf" in error.value.message
    assert error.value.data["data"] == {"book": None, "shop": 1}


def test_a_rate_limit_says_how_long_to_wait(tmp_path: Path) -> None:
    body = {"errors": [{"message": "slow down", "type": "RATE_LIMITED"}]}
    with (
        service(always(200, body, **{"Retry-After": "7"})) as web,
        pytest.raises(DriverError) as error,
    ):
        make(tmp_path, web.url).query(BOOK)
    assert error.value.retry_after_s == 7


def test_errors_that_are_empty_are_none(tmp_path: Path) -> None:
    with service(always(body={"data": {"x": 1}, "errors": []})) as web:
        assert make(tmp_path, web.url).query(BOOK) == {"x": 1}


def test_a_status_that_is_an_error(tmp_path: Path) -> None:
    with service(always(401, {"message": "bad token"})) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).query(BOOK)
    assert (error.value.kind, error.value.data) == ("auth", {"status": 401})


@pytest.mark.parametrize("body", [[], {}, {"message": "hello"}, None, "text"])
def test_an_answer_that_is_not_graphql(tmp_path: Path, body: Any) -> None:
    with service(always(body=body)) as web, pytest.raises(DriverError) as error:
        make(tmp_path, web.url).query(BOOK)
    assert error.value.kind == "unavailable"
    assert "not a GraphQL answer" in error.value.message


def test_a_service_without_a_token(tmp_path: Path) -> None:
    with service(always(body={"data": {}})) as web:
        given = {"base_url": web.url, "auth": "none"}
        driver = driver_for_test(GraphQLApi, root=tmp_path, settings=given, environ={})
        driver.query(BOOK)
        with pytest.raises(ValueError, match="needs a token"):  # forgotten, and not meant
            driver_for_test(GraphQLApi, root=tmp_path, settings={"base_url": web.url}, environ={})
    [asked] = web.asked
    assert "authorization" not in asked.headers


# ---- which failures say that nothing was sent --------------------------------------------


@pytest.mark.parametrize("way", WAYS)
def test_a_change_that_fails(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, way: str) -> None:
    with broken(way, monkeypatch) as settings:
        driver = make(tmp_path, settings.pop("base_url"), **settings)
        assert outcome(lambda: driver.mutate(RENAME)) == WAYS[way]


@pytest.mark.parametrize(
    ("call", "says"),
    [
        (lambda api: api.mutate("rename"), ("invalid_request", True)),
        (lambda api: api.mutate("subscription { books }"), ("invalid_request", True)),
        (lambda api: api.query(RENAME), ("invalid_request", True)),
    ],
)
def test_a_document_that_is_refused(tmp_path: Path, call: Any, says: Outcome) -> None:
    with service(always(body={"data": {}})) as web:
        assert outcome(lambda: call(make(tmp_path, web.url))) == says
    assert web.asked == []


@pytest.mark.parametrize(
    ("body", "kind"),
    [
        ({"errors": [{"extensions": {"code": "INTERNAL_SERVER_ERROR"}}]}, "unavailable"),
        ({"errors": [{"extensions": {"code": "TIMEOUT"}}]}, "timeout"),
        ({"hello": 1}, "unavailable"),
    ],
)
def test_after_an_answer_nobody_knows(tmp_path: Path, body: Any, kind: str) -> None:
    with service(always(body=body)) as web:
        assert outcome(lambda: make(tmp_path, web.url).mutate(RENAME)) == (kind, False)
