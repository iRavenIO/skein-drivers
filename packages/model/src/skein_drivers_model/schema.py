"""The schema subset of `structured`, the same for every provider (docs/model.md · Schemas).

Allowed keywords: `type` (`object`, `array`, `string`, `number`, `integer`, `boolean`),
`properties` and `required` on objects, `items` on arrays, `enum` on strings, `description`
anywhere. Nothing else: no `$ref`, `oneOf`, `pattern`, `format`. The subset is small enough to
check by hand, so there is no `jsonschema` dependency.
"""

from __future__ import annotations

import copy
from typing import Any

TYPES = ("object", "array", "string", "number", "integer", "boolean")
_KEYWORDS = {"type", "properties", "required", "items", "enum", "description"}


def check_schema(schema: Any, path: str = "$") -> None:
    """Raise `ValueError` when `schema` uses anything outside the subset. The message names
    the place and the keyword."""
    if not isinstance(schema, dict):
        raise ValueError(f"schema at {path}: expected an object, got {_name(schema)}")
    for keyword in schema:
        if keyword not in _KEYWORDS:
            raise ValueError(
                f"schema at {path}: the keyword {keyword!r} is not allowed "
                f"(allowed: {', '.join(sorted(_KEYWORDS))})"
            )
    kind = schema.get("type")
    if kind not in TYPES:
        raise ValueError(f"schema at {path}: type must be one of {', '.join(TYPES)}, got {kind!r}")
    if "description" in schema and not isinstance(schema["description"], str):
        raise ValueError(f"schema at {path}: description must be text")
    for keyword, owner in (
        ("properties", "object"),
        ("required", "object"),
        ("items", "array"),
        ("enum", "string"),
    ):
        if keyword in schema and kind != owner:
            raise ValueError(f"schema at {path}: {keyword!r} is only for type {owner}")
    if kind == "object":
        _check_object(schema, path)
    elif kind == "array":
        if "items" not in schema:
            raise ValueError(f"schema at {path}: an array needs items")
        check_schema(schema["items"], f"{path}[]")
    elif "enum" in schema:
        values = schema["enum"]
        if (
            not isinstance(values, list)
            or not values
            or not all(isinstance(v, str) for v in values)
        ):
            raise ValueError(f"schema at {path}: enum must be a non-empty list of text")


def _check_object(schema: dict[str, Any], path: str) -> None:
    properties = schema.get("properties")
    if not isinstance(properties, dict) or not properties:
        raise ValueError(f"schema at {path}: an object needs properties")
    for name, sub in properties.items():
        check_schema(sub, f"{path}.{name}")
    required = schema.get("required", [])
    if not isinstance(required, list) or not all(isinstance(name, str) for name in required):
        raise ValueError(f"schema at {path}: required must be a list of names")
    for name in required:
        if name not in properties:
            raise ValueError(f"schema at {path}: {name!r} is required but is not a property")


def require_object(schema: dict[str, Any]) -> None:
    """Raise `ValueError` unless the schema is an object: the providers take only that at
    the top (OpenAI's `json_schema`, Anthropic's `input_schema`)."""
    if schema.get("type") != "object":
        raise ValueError(
            f"schema at $: the top of the schema must be an object, got {schema.get('type')!r}"
        )


def strict(schema: dict[str, Any]) -> dict[str, Any]:
    """A copy for OpenAI's strict mode: every object gets `additionalProperties: false` and
    every property becomes required. The input is not changed."""
    result = copy.deepcopy(schema)
    _strict(result)
    return result


def _strict(node: dict[str, Any]) -> None:
    if node.get("type") == "object":
        for sub in node.get("properties", {}).values():
            _strict(sub)
        node["required"] = list(node.get("properties", {}))
        node["additionalProperties"] = False
    elif node.get("type") == "array" and isinstance(node.get("items"), dict):
        _strict(node["items"])


def closed(schema: dict[str, Any]) -> dict[str, Any]:
    """A copy for Anthropic's JSON outputs: every object gets `additionalProperties: false`,
    which Anthropic requires; `required` stays as given, so optional properties stay
    optional. The input is not changed."""
    result = copy.deepcopy(schema)
    _close(result)
    return result


def _close(node: dict[str, Any]) -> None:
    if node.get("type") == "object":
        for sub in node.get("properties", {}).values():
            _close(sub)
        node["additionalProperties"] = False
    elif node.get("type") == "array" and isinstance(node.get("items"), dict):
        _close(node["items"])


def validate(value: Any, schema: dict[str, Any]) -> list[str]:
    """The errors of `value` against `schema`, each with its place: `$.labels[2]: expected
    string`. Empty when it fits. An object may hold only the schema's properties."""
    errors: list[str] = []
    _validate(value, schema, "$", errors)
    return errors


def _name(value: Any) -> str:
    return "nothing" if value is None else type(value).__name__


def _validate(value: Any, schema: dict[str, Any], path: str, errors: list[str]) -> None:
    kind = schema.get("type")
    if kind == "object":
        if not isinstance(value, dict):
            errors.append(f"{path}: expected object")
            return
        properties = schema.get("properties", {})
        for name in schema.get("required", []):
            if name not in value:
                errors.append(f"{path}.{name}: required property is missing")
        for name, item in value.items():
            if name not in properties:
                errors.append(f"{path}.{name}: unexpected property")
            else:
                _validate(item, properties[name], f"{path}.{name}", errors)
    elif kind == "array":
        if not isinstance(value, list):
            errors.append(f"{path}: expected array")
            return
        for position, item in enumerate(value):
            _validate(item, schema.get("items", {}), f"{path}[{position}]", errors)
    elif kind == "string":
        if not isinstance(value, str):
            errors.append(f"{path}: expected string")
        elif "enum" in schema and value not in schema["enum"]:
            allowed = ", ".join(repr(v) for v in schema["enum"])
            errors.append(f"{path}: expected one of {allowed}")
    elif kind == "integer":
        if isinstance(value, bool) or not isinstance(value, int):
            errors.append(f"{path}: expected integer")
    elif kind == "number":
        if isinstance(value, bool) or not isinstance(value, int | float):
            errors.append(f"{path}: expected number")
    elif kind == "boolean" and not isinstance(value, bool):
        errors.append(f"{path}: expected boolean")
