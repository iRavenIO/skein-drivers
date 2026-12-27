"""Arguments that a tool wants as headers (`x-mcp-header`). The values are those of the
specification of 2026-07-28."""

from __future__ import annotations

from typing import Any

import pytest

from skein_drivers_mcp.headers import encoded, mirrored


@pytest.mark.parametrize(
    ("value", "header"),
    [
        ("us-west1", "us-west1"),
        ("", ""),
        ("a b\tc", "a b\tc"),
        ("Hello, 世界", "=?base64?SGVsbG8sIOS4lueVjA==?="),
        (" padded ", "=?base64?IHBhZGRlZCA=?="),
        ("line1\nline2", "=?base64?bGluZTEKbGluZTI=?="),
        ("=?base64?literal?=", "=?base64?PT9iYXNlNjQ/bGl0ZXJhbD89?="),
        (42, "42"),
        (-7, "-7"),
        (True, "true"),
        (False, "false"),
    ],
)
def test_a_value_in_a_header(value: Any, header: str) -> None:
    assert encoded(value) == header


@pytest.mark.parametrize("value", [1.5, [1], {"a": 1}, 2**53, -(2**53)])
def test_a_value_that_no_header_holds(value: Any) -> None:
    with pytest.raises(ValueError):
        encoded(value)


def prop(name: Any = "Region", kind: Any = "string") -> dict[str, Any]:
    return {"type": kind, "x-mcp-header": name}


def test_where_the_headers_are() -> None:
    schema = {
        "type": "object",
        "properties": {
            "x-mcp-header": {"type": "string"},  # a property with this name is no annotation
            "a": prop("A"),
            "b": {"type": "object", "properties": {"c": prop("C", "integer")}},
            "d": {"enum": [{"x-mcp-header": 1}], "default": {"x-mcp-header": 1}},
            "e": prop("E", ["boolean", "null"]),
        },
    }
    assert mirrored(schema) == {("a",): "A", ("b", "c"): "C", ("e",): "E"}
    assert mirrored({}) == {}


@pytest.mark.parametrize(
    "schema",
    [
        prop(),
        {"properties": {"a": prop("")}},
        {"properties": {"a": prop("A B")}},
        {"properties": {"a": prop("A\r\nB")}},
        {"properties": {"a": prop(1)}},
        {"properties": {"a": prop("A", "number")}},
        {"properties": {"a": prop("A", "object")}},
        {"properties": {"a": {"x-mcp-header": "A"}}},
        {"properties": {"a": prop("Same"), "b": prop("sAME")}},
        {"properties": {"a": {"type": "array", "items": prop()}}},
        {"properties": {"a": {"items": {"properties": {"b": prop()}}}}},
        {"anyOf": [{"properties": {"a": prop()}}]},
        {"if": {"properties": {"a": prop()}}},
        {"$defs": {"a": prop()}},
        {"additionalProperties": prop()},
    ],
)
def test_a_header_that_is_not_allowed(schema: dict[str, Any]) -> None:
    with pytest.raises(ValueError):
        mirrored(schema)
