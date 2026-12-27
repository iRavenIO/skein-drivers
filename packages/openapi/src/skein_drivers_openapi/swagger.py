"""A Swagger 2.0 description in the shape of 3.0, so that one reader makes the contract.

Only what that reader looks at is turned. `definitions`, `parameters` and `responses` stay
where they are, so every `$ref` still finds its target. The file in `vendor/` is not touched.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

METHODS = ("get", "put", "post", "delete", "options", "head", "patch")
JSON, MULTIPART = "application/json", "multipart/form-data"
URLENCODED = "application/x-www-form-urlencoded"
STYLES = {"multi": "form", "ssv": "spaceDelimited", "pipes": "pipeDelimited", "csv": "form"}
SCHEMA = ("type", "format", "items", "enum")
# Why an operation cannot be generated; the generator says it unless the operation is left out.
PROBLEM = "x-skein-problem"
Resolve = Callable[[Any], dict[str, Any]]


def upgrade(given: dict[str, Any], resolve: Resolve) -> dict[str, Any]:
    paths = {
        path: _item(resolve(item), given, resolve)
        # Microsoft writes operations that share a path under `x-ms-paths`, with a `?` in the key.
        for path, item in [
            *(given.get("paths") or {}).items(),
            *(given.get("x-ms-paths") or {}).items(),
        ]
        if str(path).startswith("/")
    }
    return {**given, "openapi": "3.0.3", "servers": _servers(given), "paths": paths}


def _servers(given: dict[str, Any]) -> list[dict[str, str]]:
    host, schemes = given.get("host"), given.get("schemes") or ["https"]
    if not host:
        return []
    scheme = "https" if "https" in schemes else schemes[0]
    return [{"url": f"{scheme}://{host}{given.get('basePath') or ''}"}]


def _item(item: dict[str, Any], given: dict[str, Any], resolve: Resolve) -> dict[str, Any]:
    shared = item.get("parameters") or []
    return {
        method: _operation(shared, item[method] or {}, given, resolve)
        for method in METHODS
        if method in item
    }


def _operation(
    shared: list[Any], operation: dict[str, Any], given: dict[str, Any], resolve: Resolve
) -> dict[str, Any]:
    found: dict[tuple[str, str], dict[str, Any]] = {}
    for raw in [*shared, *(operation.get("parameters") or [])]:
        parameter = resolve(raw)
        found[(str(parameter.get("in")), str(parameter.get("name")))] = parameter
    consumes = operation.get("consumes") or given.get("consumes") or []
    produces = operation.get("produces") or given.get("produces") or [JSON]
    out = {key: value for key, value in operation.items() if key != "parameters"}
    out["parameters"] = [
        _parameter(p) for (where, _), p in found.items() if where not in ("body", "formData")
    ]
    body = next((p for (where, _), p in found.items() if where == "body"), None)
    form = [p for (where, _), p in found.items() if where == "formData"]
    if body is not None:
        content = {media: {"schema": body.get("schema")} for media in consumes or [JSON]}
        out["requestBody"] = {"required": body.get("required"), "content": content}
    elif form:
        file = any(p.get("type") == "file" for p in form)
        multipart = file or (MULTIPART in consumes and URLENCODED not in consumes)
        out["requestBody"] = {
            "required": any(p.get("required") for p in form),
            "content": {MULTIPART if multipart else URLENCODED: {"schema": {"type": "object"}}},
        }
    out["responses"] = {
        status: _response(resolve(response), produces)
        for status, response in (operation.get("responses") or {}).items()
    }
    tabs = [
        name for (where, name), p in found.items() if where in ("query", "formData") and _tab(p)
    ]
    if tabs:
        out[PROBLEM] = f"{tabs[0]} has collectionFormat tsv, which the runtime cannot write"
    return out


def _tab(parameter: dict[str, Any]) -> bool:
    return parameter.get("collectionFormat") == "tsv"


def _parameter(parameter: dict[str, Any]) -> dict[str, Any]:
    out = {key: parameter.get(key) for key in ("name", "in", "required")}
    schema = {key: parameter[key] for key in SCHEMA if key in parameter}
    if schema:
        out["schema"] = schema
    if parameter.get("in") == "query" and parameter.get("type") == "array":
        written = parameter.get("collectionFormat", "csv")
        out["style"] = STYLES.get(written, "form")
        out["explode"] = written == "multi"
    return out


def _response(response: dict[str, Any], produces: list[str]) -> dict[str, Any]:
    if "schema" not in response:
        return {}
    return {"content": {media: {"schema": response["schema"]} for media in produces}}
