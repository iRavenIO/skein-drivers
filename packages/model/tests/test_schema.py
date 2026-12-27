"""The schema subset (T4.2)."""

from __future__ import annotations

import copy
from typing import Any

import pytest

from skein_drivers_model.schema import (
    check_schema,
    closed,
    nullable_count,
    require_object,
    sendable,
    strict,
    validate,
)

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
    check_schema({"type": ["string", "null"], "enum": ["a", None], "maxLength": 3})
    check_schema({"type": ["null", "integer"], "minimum": 0, "maximum": 10})
    check_schema({"type": ["object", "null"], "properties": {"a": {"type": "string"}}})


@pytest.mark.parametrize(
    ("schema", "message"),
    [
        ({"$ref": "#/defs/x"}, "'\\$ref' is not allowed"),
        ({"type": "string", "pattern": "^a"}, "'pattern' is not allowed"),
        ({"type": "string", "format": "email"}, "'format' is not allowed"),
        ({"oneOf": [{"type": "string"}]}, "'oneOf' is not allowed"),
        ({"type": "object", "properties": {"a": {"type": "string"}}, "additionalProperties": True},
         "'additionalProperties' is not allowed"),
        ({"type": "string", "multipleOf": 1}, "'multipleOf' is not allowed"),
        ({"type": ["string", "integer"]}, "type must be one of"),
        ({"type": ["string"]}, "type must be one of"),
        ({"type": ["null", "null"]}, "type must be one of"),
        ({"type": ["string", "integer", "null"]}, "type must be one of"),
        ({"type": ["text", "null"]}, "type must be one of"),
        ({"type": "string", "enum": ["a", None]}, "null, when the type allows null"),
        ({"type": ["string", "null"], "enum": [None]}, "non-empty list of text"),
        ({"type": "string", "minimum": 1}, "'minimum' is only for type number or integer"),
        ({"type": "number", "maxLength": 1}, "'maxLength' is only for type string"),
        ({"type": "integer", "maximum": "5"}, "maximum must be a number"),
        ({"type": "integer", "minimum": True}, "minimum must be a number"),
        ({"type": "string", "minLength": -1}, "minLength must be a whole number"),
        ({"type": "string", "maxLength": 1.5}, "maxLength must be a whole number"),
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
        (None, {"type": ["string", "null"]}, []),
        ("a", {"type": ["string", "null"]}, []),
        (1, {"type": ["string", "null"]}, ["$: expected string"]),
        (None, {"type": ["string", "null"], "enum": ["a", None]}, []),
        (None, {"type": ["string", "null"], "enum": ["a"]}, ["$: expected one of 'a'"]),
        ("b", {"type": ["string", "null"], "enum": ["a", None]}, ["$: expected one of 'a', null"]),
        (11, {"type": "integer", "minimum": 0, "maximum": 10}, ["$: expected at most 10, got 11"]),
        (-0.5, {"type": "number", "minimum": 0}, ["$: expected at least 0, got -0.5"]),
        (0, {"type": "integer", "minimum": 0, "maximum": 0}, []),
        ("", {"type": "string", "minLength": 1}, ["$: expected at least 1 characters, got 0"]),
        ("abc", {"type": "string", "maxLength": 2}, ["$: expected at most 2 characters, got 3"]),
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


LIMITED: dict[str, Any] = {
    "type": "object",
    "properties": {
        "score": {"type": "integer", "minimum": 0, "maximum": 10},
        "notes": {
            "type": "array",
            "items": {"type": ["string", "null"], "minLength": 1, "maxLength": 80},
        },
        "who": {
            "type": ["object", "null"],
            "properties": {"age": {"type": "number", "minimum": 0}},
        },
    },
    "required": ["score"],
}


def test_the_limits_are_not_sent() -> None:
    original = copy.deepcopy(LIMITED)
    for made in (sendable(LIMITED), strict(LIMITED), closed(LIMITED)):
        assert not {"minimum", "maximum", "minLength", "maxLength"} & set(str(made).split("'"))
        assert made["properties"]["notes"]["items"]["type"] == ["string", "null"]
    assert original == LIMITED  # the input is not changed
    for made in (strict(LIMITED), closed(LIMITED)):  # a nullable object is closed as well
        assert made["properties"]["who"]["additionalProperties"] is False


def test_the_places_that_take_null_are_counted() -> None:
    assert nullable_count(TICKET) == 0
    assert nullable_count(LIMITED) == 2
