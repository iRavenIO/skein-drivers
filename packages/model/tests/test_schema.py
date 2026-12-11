"""The schema subset (T4.2)."""

from __future__ import annotations

import copy
from typing import Any

import pytest

from skein_drivers_model.schema import check_schema, require_object, strict, validate

TICKET: dict[str, Any] = {
    "type": "object",
    "description": "A triaged ticket.",
    "properties": {
        "label": {"type": "string", "enum": ["bug", "billing"], "description": "the class"},
        "score": {"type": "number"},
        "count": {"type": "integer"},
        "urgent": {"type": "boolean"},
        "labels": {"type": "array", "items": {"type": "string"}},
        "author": {
            "type": "object",
            "properties": {"name": {"type": "string"}, "tags": {"type": "array", "items": {
                "type": "object", "properties": {"k": {"type": "string"}}}}},
            "required": ["name"],
        },
    },
    "required": ["label", "labels"],
}  # fmt: skip

GOOD: dict[str, Any] = {
    "label": "bug",
    "score": 0.5,
    "count": 3,
    "urgent": False,
    "labels": ["a", "b"],
    "author": {"name": "kim", "tags": [{"k": "v"}]},
}


def test_the_schema_check_accepts_every_allowed_keyword() -> None:
    check_schema(TICKET)
    for kind in ("string", "number", "integer", "boolean"):
        check_schema({"type": kind, "description": "x"})
    check_schema({"type": "array", "items": {"type": "array", "items": {"type": "string"}}})


@pytest.mark.parametrize(
    ("schema", "message"),
    [
        ({"$ref": "#/defs/x"}, "'\\$ref' is not allowed"),
        ({"type": "string", "pattern": "^a"}, "'pattern' is not allowed"),
        ({"type": "string", "format": "email"}, "'format' is not allowed"),
        ({"oneOf": [{"type": "string"}]}, "'oneOf' is not allowed"),
        ({"type": "object", "properties": {"a": {"type": "string"}}, "additionalProperties": True},
         "'additionalProperties' is not allowed"),
        ({"type": "string", "minLength": 1}, "'minLength' is not allowed"),
        ({"type": ["string", "null"]}, "type must be one of"),
        ({"type": "null"}, "type must be one of"),
        ({"description": "no type"}, "type must be one of"),
        ({"type": "string", "description": 5}, "description must be text"),
        ({"type": "string", "properties": {}}, "'properties' is only for type object"),
        ({"type": "object", "items": {"type": "string"}, "properties": {"a": {"type": "string"}}},
         "'items' is only for type array"),
        ({"type": "number", "enum": ["a"]}, "'enum' is only for type string"),
        ({"type": "string", "enum": []}, "non-empty list of text"),
        ({"type": "string", "enum": [1]}, "non-empty list of text"),
        ({"type": "array"}, "an array needs items"),
        ({"type": "object"}, "an object needs properties"),
        ({"type": "object", "properties": {"a": {"type": "string"}}, "required": ["b"]},
         "'b' is required but is not a property"),
        ({"type": "object", "properties": {"a": {"type": "string"}}, "required": "a"},
         "required must be a list of names"),
        ("string", "expected an object"),
    ],
)  # fmt: skip
def test_the_schema_check_refuses_anything_else(schema: Any, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        check_schema(schema)


def test_the_error_names_the_place() -> None:
    schema = {"type": "object", "properties": {"a": {"type": "array", "items": {
        "type": "string", "pattern": "x"}}}}  # fmt: skip
    with pytest.raises(ValueError, match=r"schema at \$\.a\[\]: the keyword 'pattern'"):
        check_schema(schema)


def test_the_top_of_a_provider_schema_must_be_an_object() -> None:
    require_object(TICKET)
    for kind in ("array", "string"):
        with pytest.raises(ValueError, match="must be an object"):
            require_object({"type": kind})


def test_strict_makes_every_property_required_and_closes_every_object() -> None:
    original = copy.deepcopy(TICKET)
    result = strict(TICKET)
    assert original == TICKET  # the input is not changed
    assert result is not TICKET and result["properties"] is not TICKET["properties"]
    assert result["additionalProperties"] is False
    assert result["required"] == list(TICKET["properties"])
    author = result["properties"]["author"]
    assert author["additionalProperties"] is False and author["required"] == ["name", "tags"]
    tag = author["properties"]["tags"]["items"]
    assert tag["additionalProperties"] is False and tag["required"] == ["k"]
    assert "additionalProperties" not in result["properties"]["labels"]


def test_validate_accepts_a_good_value_and_keeps_going_after_the_first_error() -> None:
    assert validate(GOOD, TICKET) == []
    assert validate({"label": "bug", "labels": []}, TICKET) == []  # optional properties
    errors = validate({"label": "spam", "labels": ["a", 3], "count": 1.5, "urgent": "yes"}, TICKET)
    assert errors == [
        "$.label: expected one of 'bug', 'billing'",
        "$.labels[1]: expected string",
        "$.count: expected integer",
        "$.urgent: expected boolean",
    ]


@pytest.mark.parametrize(
    ("value", "schema", "errors"),
    [
        ("x", {"type": "object", "properties": {"a": {"type": "string"}}}, ["$: expected object"]),
        ([], {"type": "object", "properties": {"a": {"type": "string"}}}, ["$: expected object"]),
        ({}, {"type": "array", "items": {"type": "string"}}, ["$: expected array"]),
        (1, {"type": "string"}, ["$: expected string"]),
        (None, {"type": "string"}, ["$: expected string"]),
        ("1", {"type": "number"}, ["$: expected number"]),
        (True, {"type": "number"}, ["$: expected number"]),
        (True, {"type": "integer"}, ["$: expected integer"]),
        (2, {"type": "number"}, []),
        (2.5, {"type": "number"}, []),
        (2, {"type": "integer"}, []),
        (0, {"type": "boolean"}, ["$: expected boolean"]),
        ([["a"], [1]], {"type": "array", "items": {"type": "array", "items": {"type": "string"}}},
         ["$[1][0]: expected string"]),
    ],
)  # fmt: skip
def test_validate_every_kind_of_error(
    value: Any, schema: dict[str, Any], errors: list[str]
) -> None:
    assert validate(value, schema) == errors


def test_validate_names_missing_and_unexpected_properties_and_nested_places() -> None:
    errors = validate({"labels": ["a"], "extra": 1, "author": {"tags": [{"k": 1}]}}, TICKET)
    assert errors == [
        "$.label: required property is missing",
        "$.extra: unexpected property",
        "$.author.name: required property is missing",
        "$.author.tags[0].k: expected string",
    ]
    assert validate("[]", {"type": "array", "items": {"type": "string"}}) == ["$: expected array"]
