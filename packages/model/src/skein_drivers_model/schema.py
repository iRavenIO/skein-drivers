"""The schema subset of `structured`, the same for every provider (docs/model.md · Schemas).

Allowed keywords: `type` (`object`, `array`, `string`, `number`, `integer`, `boolean`, or a
list of one of them and `null`), `properties` and `required` on objects, `items` on arrays,
`enum` on strings, `minimum` and `maximum` on numbers, `minLength` and `maxLength` on strings,
`description` anywhere. Nothing else: no `$ref`, `oneOf`, `pattern`, `format`. The subset is
small enough to check by hand, so there is no `jsonschema` dependency.

The limits (`minimum` and the like) are not sent: not every provider takes them. The driver
checks them on the answer.
"""

from __future__ import annotations

import copy
import math
from typing import Any

TYPES = ("object", "array", "string", "number", "integer", "boolean")
_LIMITS = {  # keyword: (the types it goes with, what it is compared to)
    "minimum": (("number", "integer"), "a number"),
    "maximum": (("number", "integer"), "a number"),
    "minLength": (("string",), "a whole number, 0 or more"),
    "maxLength": (("string",), "a whole number, 0 or more"),
}
_KEYWORDS = {"type", "properties", "required", "items", "enum", "description", *_LIMITS}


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
    kind, nullable = _type(schema)
    if kind not in TYPES:
        raise ValueError(
            f"schema at {path}: type must be one of {', '.join(TYPES)}, or a list of one of "
            f"them and 'null'; got {schema.get('type')!r}"
        )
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
            or not [v for v in values if v is not None]
            or not all(isinstance(v, str) or (v is None and nullable) for v in values)
        ):
            raise ValueError(
                f"schema at {path}: enum must be a non-empty list of text "
                "(and null, when the type allows null)"
            )
    _check_limits(schema, kind, path)


def _type(schema: dict[str, Any]) -> tuple[Any, bool]:
    """The type and whether null is allowed too: `["string", "null"]` is `("string", True)`.
    A list that is anything else is given back as it is."""
    kind = schema.get("type")
    if isinstance(kind, list) and len(kind) == 2 and kind.count("null") == 1:
        other = kind[0] if kind[1] == "null" else kind[1]
        return (other if isinstance(other, str) else None), True
    return (None if isinstance(kind, list) else kind), False


def _check_limits(schema: dict[str, Any], kind: str, path: str) -> None:
    for keyword, (types, what) in _LIMITS.items():
        if keyword not in schema:
            continue
        if kind not in types:
            raise ValueError(f"schema at {path}: {keyword!r} is only for type {' or '.join(types)}")
        limit = schema[keyword]
        numbers = int if types == ("string",) else int | float
        if isinstance(limit, bool) or not isinstance(limit, numbers):
            raise ValueError(f"schema at {path}: {keyword} must be {what}")
        if types == ("string",) and limit < 0:
            raise ValueError(f"schema at {path}: {keyword} must be {what}")


def nullable_count(schema: dict[str, Any]) -> int:
    """How many places of a checked schema take null: a provider may limit them."""
    children = [*schema.get("properties", {}).values()]
    if "items" in schema:
        children.append(schema["items"])
    return int(_type(schema)[1]) + sum(nullable_count(child) for child in children)


def sendable(schema: dict[str, Any]) -> dict[str, Any]:
    """A copy without the limits, which are not sent. The input is not changed."""
    result = copy.deepcopy(schema)
    _drop_limits(result)
    return result


def _drop_limits(node: dict[str, Any]) -> None:
    for keyword in _LIMITS:
        node.pop(keyword, None)
    for child in node.get("properties", {}).values():
        _drop_limits(child)
    if "items" in node:
        _drop_limits(node["items"])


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
    every property becomes required; the limits are left out. The input is not changed."""
    result = sendable(schema)
    _strict(result)
    return result


def _strict(node: dict[str, Any]) -> None:
    kind, _ = _type(node)
    if kind == "object":
        for sub in node.get("properties", {}).values():
            _strict(sub)
        node["required"] = list(node.get("properties", {}))
        node["additionalProperties"] = False
    elif kind == "array" and isinstance(node.get("items"), dict):
        _strict(node["items"])


def closed(schema: dict[str, Any]) -> dict[str, Any]:
    """A copy for Anthropic's JSON outputs: every object gets `additionalProperties: false`,
    which Anthropic requires; `required` stays as given, so optional properties stay
    optional; the limits are left out. The input is not changed."""
    result = sendable(schema)
    _close(result)
    return result


def _close(node: dict[str, Any]) -> None:
    kind, _ = _type(node)
    if kind == "object":
        for sub in node.get("properties", {}).values():
            _close(sub)
        node["additionalProperties"] = False
    elif kind == "array" and isinstance(node.get("items"), dict):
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
    kind, nullable = _type(schema)
    if value is None and nullable:
        if "enum" in schema and None not in schema["enum"]:
            errors.append(f"{path}: expected one of {_choices(schema)}")
        return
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
            errors.append(f"{path}: expected one of {_choices(schema)}")
        else:
            _check_range(
                len(value), schema, ("minLength", "maxLength"), " characters", path, errors
            )
    elif kind == "integer":
        if isinstance(value, bool) or not isinstance(value, int):
            errors.append(f"{path}: expected integer")
        else:
            _check_range(value, schema, ("minimum", "maximum"), "", path, errors)
    elif kind == "number":
        finite = not isinstance(value, float) or math.isfinite(value)  # JSON has no NaN
        if isinstance(value, bool) or not isinstance(value, int | float) or not finite:
            errors.append(f"{path}: expected number")
        else:
            _check_range(value, schema, ("minimum", "maximum"), "", path, errors)
    elif kind == "boolean" and not isinstance(value, bool):
        errors.append(f"{path}: expected boolean")


def _choices(schema: dict[str, Any]) -> str:
    return ", ".join("null" if v is None else repr(v) for v in schema["enum"])


def _check_range(
    size: float,
    schema: dict[str, Any],
    limits: tuple[str, str],
    unit: str,
    path: str,
    errors: list[str],
) -> None:
    low, high = (schema.get(keyword) for keyword in limits)
    if low is not None and size < low:
        errors.append(f"{path}: expected at least {low}{unit}, got {size}")
    if high is not None and size > high:
        errors.append(f"{path}: expected at most {high}{unit}, got {size}")
